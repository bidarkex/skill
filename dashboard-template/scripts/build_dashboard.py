#!/usr/bin/env python3
"""Dựng file dashboard HTML độc lập từ một file spec JSON.

Cách dùng:
    python build_dashboard.py spec.json                 # ghi spec.html cạnh file spec
    python build_dashboard.py spec.json -o bao-cao.html
    python build_dashboard.py spec.json --check         # chỉ kiểm tra spec, không ghi file
    python build_dashboard.py spec.json --cdn           # tải ECharts từ CDN thay vì nhúng (file nhẹ, cần mạng)

Mặc định thư viện ECharts được nhúng thẳng vào file, nên file mở được trên máy không có mạng.
Chỉ dùng thư viện chuẩn của Python.
"""
import argparse
import re
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parent / "assets"
TEMPLATE = ASSETS / "template.html"
ECHARTS = ASSETS / "echarts.min.js"
CDN = "https://cdn.jsdelivr.net/npm/echarts@6.1.0/dist/echarts.min.js"

# Phải khớp với các block có trong assets/template.html
REQUIRED = {
    "waterfall": ["start", "steps"],
    "trend": ["x", "actual"],
    "lines": ["x", "series"],
    "small_multiples": ["x", "series"],
    "bar": ["categories", "values"],
    "dumbbell": ["categories", "from", "to"],
    "diverging": ["categories", "levels", "values"],
    "quadrant": ["points"],
    "heatmap": ["rows", "cols", "values"],
    "stacked": ["x", "series"],
    "iconarray": ["items"],
    "table": ["columns", "rows"],
    "echarts": ["option"],
}


def _num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def validate(spec):
    """Trả về (lỗi, cảnh báo). Lỗi chặn việc build; cảnh báo chỉ nhắc."""
    errors, warns = [], []
    if not isinstance(spec, dict):
        return ["Spec phải là một object JSON."], []
    if not spec.get("title"):
        errors.append("Thiếu 'title' của dashboard.")
    msg = spec.get("message") or []
    if len(msg) > 3:
        warns.append(f"Thông điệp chính có {len(msg)} dòng; nên tối đa 3 (kết quả – nguyên nhân – đề xuất).")
    for i, k in enumerate(spec.get("kpis") or []):
        if "label" not in k or "value" not in k:
            errors.append(f"KPI #{i + 1} cần 'label' và 'value'.")
    if len(spec.get("kpis") or []) > 5:
        warns.append("Quá 5 KPI; giữ 3–5 chỉ số quan trọng nhất.")
    blocks = spec.get("blocks") or []
    if not blocks:
        warns.append("Chưa có block biểu đồ nào.")
    if len(blocks) > 6:
        warns.append(f"Có {len(blocks)} block; nên tối đa 5–6 để người xem không bị quá tải.")

    for i, b in enumerate(blocks):
        tag = f"Block #{i + 1} ({b.get('type', '?')})"
        t = b.get("type")
        if t not in REQUIRED:
            errors.append(f"{tag}: loại block chưa có trong thư viện. Dùng 'echarts' (chart mới) hoặc thêm block theo references/new-block.md.")
            continue
        for f in REQUIRED[t]:
            if f not in b:
                errors.append(f"{tag}: thiếu trường '{f}'.")
        if not b.get("title"):
            warns.append(f"{tag}: thiếu tiêu đề. Tiêu đề phải là kết luận, có số.")
        note = (b.get("issue") or "") + (b.get("reason") or "")
        if len(note) > 160:
            warns.append(f"{tag}: dòng Vấn đề – Lý do dài {len(note)} ký tự; rút gọn còn 1 dòng.")
        if len(b.get("highlight") or []) > 3:
            warns.append(f"{tag}: tô màu quá 3 đối tượng; chỉ tô những điểm cần nói.")
        if any(f not in b for f in REQUIRED[t]):
            continue
        try:
            _check_block(t, b, tag, errors, warns)
        except (TypeError, KeyError, ValueError) as e:  # cấu trúc sai kiểu
            errors.append(f"{tag}: cấu trúc dữ liệu không đúng ({e}).")
    return errors, warns


def _same_len(tag, name, arr, n, errors):
    if arr is not None and len(arr) != n:
        errors.append(f"{tag}: '{name}' có {len(arr)} phần tử, cần {n} (bằng số mốc).")


def _check_block(t, b, tag, errors, warns):
    if t == "waterfall":
        run = b["start"]["value"]
        n = 0
        for s in b["steps"]:
            label, v, sub = (s + [None, None])[:3] if isinstance(s, list) else (s.get("label"), s.get("value"), s.get("subtotal"))
            if sub:
                continue
            if not _num(v):
                errors.append(f"{tag}: bước '{label}' thiếu giá trị số.")
                return
            run += v
            n += 1
        if n > 8:
            warns.append(f"{tag}: {n} bước; gộp các khoản nhỏ thành 'Khác' để còn tối đa 8.")
        end = b.get("end") or {}
        if _num(end.get("value")) and abs(end["value"] - run) > 0.05:
            errors.append(f"{tag}: số đầu + các bước = {run:.2f} nhưng 'end.value' = {end['value']}. Kiểm tra lại số.")
    elif t == "trend":
        n = len(b["x"])
        _same_len(tag, "actual", b["actual"], n, errors)
        _same_len(tag, "plan", b.get("plan"), n, errors)
        f = b.get("forecast") or {}
        for k in ("data", "lower", "upper", "lower2", "upper2"):
            _same_len(tag, f"forecast.{k}", f.get(k), n, errors)
    elif t in ("lines", "small_multiples", "stacked"):
        n = len(b["x"])
        for s in b["series"]:
            _same_len(tag, f"series '{s.get('name')}'", s.get("data"), n, errors)
        if t == "stacked" and len(b["series"]) > 5:
            warns.append(f"{tag}: {len(b['series'])} thành phần; gộp bớt thành 'Khác' (tối đa 5).")
        if t == "lines" and not b.get("band") and len(b["series"]) > 3 and not b.get("highlight"):
            warns.append(f"{tag}: nhiều đường mà không chọn 'highlight'; chỉ tô 1–3 đường cần nói.")
    elif t == "bar":
        _same_len(tag, "values", b["values"], len(b["categories"]), errors)
        if isinstance(b.get("target"), list):
            _same_len(tag, "target", b["target"], len(b["categories"]), errors)
    elif t == "dumbbell":
        n = len(b["categories"])
        _same_len(tag, "from", b["from"], n, errors)
        _same_len(tag, "to", b["to"], n, errors)
    elif t == "diverging":
        _same_len(tag, "values", b["values"], len(b["categories"]), errors)
        for r in b["values"]:
            _same_len(tag, "một dòng values", r, len(b["levels"]), errors)
    elif t == "quadrant":
        for p in b["points"]:
            if not (_num(p.get("x")) and _num(p.get("y")) and p.get("name")):
                errors.append(f"{tag}: mỗi điểm cần 'name', 'x', 'y' là số.")
                break
        if not b.get("quadrants"):
            warns.append(f"{tag}: chưa đặt tên 4 vùng (quadrants); tên vùng là thông điệp của chart.")
        ins = b.get("inputs") or []
        keys = set()
        for i in ins:
            if not (i.get("key") and i.get("label") and _num(i.get("value"))):
                errors.append(f"{tag}: mỗi ô nhập cần 'key', 'label', 'value' là số.")
                break
            if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", str(i["key"])):
                errors.append(f"{tag}: key ô nhập '{i['key']}' chỉ được gồm chữ, số, gạch dưới.")
            keys.add(i["key"])
        if len(ins) > 5:
            warns.append(f"{tag}: có {len(ins)} ô nhập; nên tối đa 4–5 giả định chính.")
        for f, allowed in (("ySplitExpr", keys), ("xSplitExpr", keys), ("labelExpr", keys | {"x", "y"})):
            e = b.get(f)
            if not e:
                continue
            if not re.fullmatch(r"[A-Za-z0-9_ .+\-*/()]*", e):
                errors.append(f"{tag}: {f} chỉ được dùng tên biến, số, + - * / và ngoặc.")
            unk = set(re.findall(r"[A-Za-z_][A-Za-z0-9_]*", e)) - allowed
            if unk:
                errors.append(f"{tag}: {f} dùng biến chưa khai báo: {', '.join(sorted(unk))}.")
        if (b.get("ySplitExpr") or b.get("xSplitExpr") or b.get("labelExpr")) and not ins:
            warns.append(f"{tag}: có công thức nhưng không có ô nhập (inputs).")
    elif t == "heatmap":
        _same_len(tag, "values", b["values"], len(b["rows"]), errors)
        for r in b["values"]:
            _same_len(tag, "một dòng values", r, len(b["cols"]), errors)
        _same_len(tag, "rowTotals", b.get("rowTotals"), len(b["rows"]), errors)
        _same_len(tag, "colTotals", b.get("colTotals"), len(b["cols"]), errors)
        if b.get("totals", "sum") == "sum" and b.get("format") == "pct" and not b.get("colTotals"):
            warns.append(f"{tag}: đang cộng các ô tỷ lệ (%). Dùng totals 'avg', hoặc đưa sẵn rowTotals/colTotals.")
    elif t == "table":
        keys = {c.get("key") for c in b["columns"]}
        if None in keys:
            errors.append(f"{tag}: mỗi cột cần 'key'.")
        if len(b["rows"]) > 15:
            warns.append(f"{tag}: bảng {len(b['rows'])} dòng; dashboard chỉ nên giữ top 10–15, phần còn lại để file chi tiết.")


def build(spec, use_cdn=False):
    html = TEMPLATE.read_text(encoding="utf-8")
    data = json.dumps(spec, ensure_ascii=False, indent=1)
    data = data.replace("</", "<\\/").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
    if "/*SPEC*/null" not in html or "<!--ECHARTS-->" not in html:
        raise SystemExit("Template bị sửa mất chỗ đánh dấu /*SPEC*/null hoặc <!--ECHARTS-->.")
    html = html.replace("/*SPEC*/null", data, 1)
    if use_cdn:
        lib = f'<script src="{CDN}"></script>'
    else:
        lib = "<script>\n" + ECHARTS.read_text(encoding="utf-8") + "\n</script>"
    return html.replace("<!--ECHARTS-->", lib, 1)


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    ap = argparse.ArgumentParser(description="Dựng dashboard HTML từ spec JSON.")
    ap.add_argument("spec", help="đường dẫn file spec .json")
    ap.add_argument("-o", "--out", help="file HTML đầu ra (mặc định: cùng tên với spec)")
    ap.add_argument("--check", action="store_true", help="chỉ kiểm tra spec")
    ap.add_argument("--cdn", action="store_true", help="dùng ECharts từ CDN thay vì nhúng")
    a = ap.parse_args()

    src = Path(a.spec)
    try:
        spec = json.loads(src.read_text(encoding="utf-8-sig"))
    except json.JSONDecodeError as e:
        print(f"LỖI: spec không phải JSON hợp lệ: {e}")
        return 2
    errors, warns = validate(spec)
    for w in warns:
        print("Cảnh báo:", w)
    for e in errors:
        print("LỖI:", e)
    if errors:
        print(f"Dừng: {len(errors)} lỗi cần sửa.")
        return 1
    if a.check:
        print("Spec hợp lệ.")
        return 0
    out = Path(a.out) if a.out else src.with_suffix(".html")
    out.write_text(build(spec, a.cdn), encoding="utf-8")
    print(f"Đã ghi {out} ({out.stat().st_size / 1024:.0f} KB).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
