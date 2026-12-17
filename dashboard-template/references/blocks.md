# Thư viện block

Mỗi dashboard được dựng từ một file spec JSON. Trang có các **phần cố định** (tiêu đề, thông điệp chính, KPI, chi tiết, nguồn) và các **block chart**, chọn theo câu hỏi cần trả lời. Mẫu đầy đủ của mọi block nằm trong `examples/thu-vien-block.json`. Mẫu một dashboard thật nằm trong `examples/loi-nhuan-the-tin-dung.json`.

## 1. Chọn block theo câu hỏi

| Câu hỏi của người ra quyết định | Block | Ghi chú |
|---|---|---|
| Vì sao LN/chi phí kỳ này khác kỳ trước hoặc khác KH? | `waterfall` | Tối đa 8 bước, gộp khoản nhỏ vào "Khác" |
| Chỉ số chính đang đi đâu, có bám KH/mục tiêu không? | `trend` | Tô vùng hụt/vượt KH, đánh dấu sự kiện |
| Sắp tới sẽ ra sao? | `trend` + `forecast` | Dự báo nét đứt + dải tin cậy |
| Mất bao lâu để hồi phục sau một cú sụt? | `trend` + `recovery` | Vùng sụt dưới đỉnh cũ, ghi số kỳ hồi phục |
| Kỳ cuối chưa chốt số (T+1, T+2, trích cuối tháng)? | `trend` + `partial` | Đoạn cuối nét đứt, nhãn "chưa đủ kỳ" |
| Năm nay khác các năm trước theo mùa vụ (Tết…) thế nào? | `lines`, x = T1..T12, mỗi năm một chuỗi | `highlight` năm gốc + năm hiện tại |
| Nhiều đối tượng cùng chỉ số: ai khác thường? | `lines` + `highlight` | Tô 1–3 đường, còn lại xám |
| Nhiều chuỗi cùng loại (đợt campaign, cohort): mức chung? | `lines` + `band: true` | Trung vị + dải thấp nhất–cao nhất |
| Hai chỉ số cắt nhau (thu nhập vs chi phí)? | `lines` + `fillBetween` | Tô vùng chênh, màu theo bên đang cao hơn |
| Xu hướng riêng của từng kênh/sản phẩm (4–12 đối tượng)? | `small_multiples` | Cùng thang đo, có ô tổng |
| Kênh/sản phẩm nào đạt/hụt KH? | `bar` có `target` | Kiểu `gap`: tô phần vượt/hụt |
| Chi nhánh nào trên/dưới trung bình mạng lưới? | `bar` có `target: 1` (chỉ số) | `targetName: "Trung bình"` |
| Xếp hạng, ai dẫn đầu? | `bar` + `sort` + `highlight` | Ngang khi nhiều mục hoặc nhãn dài |
| Trước/sau một thay đổi chính sách, theo từng đối tượng? | `dumbbell` | `good` để tô hướng tốt/xấu |
| Phân bố đánh giá tốt–xấu (khảo sát, nhóm nợ)? | `diverging` | Mức xấu sang trái, tốt sang phải |
| Kênh/sản phẩm nằm ở đâu trên 2 tiêu chí (volume × biên)? | `quadrant` | Bắt buộc đặt tên 4 vùng |
| Ngưỡng hoà vốn đổi thế nào khi đổi giả định (FTP, chi phí, phí)? | `quadrant` + `inputs` | Ngưỡng tính bằng `ySplitExpr` |
| Ma trận 2 chiều (kênh × tháng, cohort × MOB)? | `heatmap` | Tổng ở biên; cohort thì `totals: false` |
| Cơ cấu thu nhập – chi phí – lãi ròng theo kỳ? | `stacked` có số âm | Thu nhập trên 0, chi phí dưới 0, đường ròng |
| Cơ cấu/tỷ trọng thay đổi thế nào? | `stacked` (+ `percent: true`) | Tối đa 5 thành phần |
| Tỷ lệ nhỏ (nợ quá hạn, gian lận) cho người không quen số %? | `iconarray` | "x trên 100" |
| Cần tra số chính xác? | `table` | Tối đa 10–15 dòng |
| Không block nào hợp? | `echarts` | Chart mới, xem `new-block.md` |

## 2. Spec tổng

```json
{
  "title": "Lợi nhuận thẻ tín dụng – Tháng 11/2026",
  "subtitle": "So với tháng 10/2026 và kế hoạch năm · Đơn vị: tỷ đồng",
  "unit": "tỷ", "decimals": 1, "sample": false,
  "message": ["Kết quả + con số", "Nguyên nhân chính", "Đề xuất/quyết định cần"],
  "kpis": [],
  "blocks": [],
  "details": [["Thuật ngữ", "Định nghĩa / giả định"]],
  "source": "Nguồn: Databricks – bảng ... · cập nhật 30/11/2026",
  "editor": false
}
```

- `message`: tối đa 3 dòng (kết quả, nguyên nhân, đề xuất). Bỏ trống thì khung thông điệp tự ẩn.
- `unit`, `decimals`: mặc định cho cả trang; block hoặc KPI có thể đặt riêng.
- `sample: true` hiện nhãn "Dữ liệu minh hoạ". Bắt buộc bật khi số liệu là giả.
- `details`: định nghĩa, giả định, phương pháp. Mặc định thu gọn, không làm rối trang.
- `editor: true` hiện ô sửa JSON ở cuối trang. Chỉ bật khi đang thử, tắt khi trình bày.

### KPI

```json
{"label": "LNTT tháng", "value": 48.2, "unit": "tỷ", "delta": -12.0, "vs": "vs T10", "good": "up"}
```

| Trường | Ý nghĩa |
|---|---|
| `label`, `value`, `unit` | Tên, giá trị, đơn vị hiển thị |
| `decimals` | Số chữ số thập phân (mặc định theo trang) |
| `signed` | `true` để hiện dấu + / − trước giá trị (vd chênh lệch %) |
| `delta`, `deltaUnit`, `deltaDecimals` | Thay đổi so với mốc; đơn vị riêng ("%", "đ.p.", "tỷ") |
| `vs` | Mốc so sánh: "vs T10", "so với KH", "vs cùng kỳ" |
| `good` | `up` (tăng là tốt), `down` (giảm là tốt: chi phí, nợ xấu), `none` |
| `delta2`, `vs2`, `deltaUnit2` | Mốc so sánh thứ hai (vd vừa so KH vừa so cùng kỳ) |
| `spark` | Mảng giá trị 6–24 kỳ, vẽ sparkline dưới con số |
| `note` | Một dòng phụ nhỏ (dùng hạn chế) |

Mũi tên ▲/▼ và màu xanh/đỏ được tính tự động từ dấu của `delta` và `good`, nên KPI chi phí tăng sẽ hiện màu đỏ.

## 3. Trường chung của mọi block

| Trường | Ý nghĩa |
|---|---|
| `type` | Loại block (bên dưới) |
| `title` | **Kết luận có số**, không phải tên chart. Vd "LNTT giảm 12,0 tỷ do chi phí rủi ro", không viết "Biểu đồ LNTT" |
| `subtitle` | Một dòng nhỏ: thước đo · đơn vị · kỳ · phạm vi, hoặc định nghĩa chỉ số tự đặt. Chỉ dùng khi khác phụ đề trang |
| `issue`, `reason` | Một dòng "Vấn đề: … Lý do: …". Bỏ hẳn nếu tiêu đề đã đủ |
| `size` | `full` (mặc định) hoặc `half` (2 block half đứng cạnh nhau trên màn hình rộng) |
| `height` | Chiều cao px nếu muốn ghi đè |
| `unit`, `decimals` | Ghi đè đơn vị / số lẻ của trang |
| `highlight` | Tên các đối tượng cần tô màu (tối đa 2–3); còn lại để xám |

## 4. Từng block

### `waterfall`: cầu nối giữa hai mức
```json
{"type": "waterfall", "title": "...",
 "start": {"label": "LNTT T10", "value": 60.2}, "end": {"label": "LNTT T11", "value": 48.2},
 "steps": [["Thu lãi", 8.5], ["Chi phí rủi ro", -9.5], {"label": "Thu nhập thuần", "subtotal": true}],
 "highlight": ["Chi phí rủi ro"]}
```
- `steps`: `[nhãn, giá trị]` hoặc `{label, value}`. Phần tử `{label, subtotal: true}` chèn cột tổng phụ tại vị trí đó.
- `end.value` không bắt buộc. Nếu có, script build sẽ kiểm tra `start + tổng các bước = end` và báo lỗi khi lệch.
- Màu: tăng xanh lá, giảm đỏ nhạt, các khoản trong `highlight` tô đậm, cột tổng xám đậm.

### `trend`: chỉ số theo thời gian so với KH/mục tiêu
```json
{"type": "trend", "title": "...", "x": ["T1", "T2", "..."], "actual": [58, 59],
 "plan": [62, 62], "target": 65, "good": "up",
 "events": [{"from": "T7", "to": "T8", "label": "Siết hạn mức"}, {"from": "T3", "label": "Ra mắt gói mới"}],
 "forecast": {"data": [null, null, 60, 61], "lower": [], "upper": [], "lower2": [], "upper2": []}}
```
- `xType: "time"` khi `x` là ngày (`"2026-03-01"`): khoảng cách theo thời gian thật, nhãn dạng T3, 2026…
- `plan`: đường KH nét đứt. Vùng chênh vẽ chính xác tới điểm cắt: đoạn thuận lợi tô chevron xanh hướng lên, đoạn bất lợi để rỗng và KH đổi sang nét đứt đỏ (`gap: false` để tắt). Nhãn cuối đường ghi mức hụt/vượt và %.
- `good: "down"` cho chỉ số càng thấp càng tốt (chi phí, nợ xấu): màu hụt/vượt sẽ đảo lại.
- `events`: có `to` thì tô một dải, không có `to` thì kẻ một vạch dọc.
- `forecast.data`: để `null` ở các kỳ đã có thực tế. `lower`/`upper` là dải tin cậy trong (vd 80%), `lower2`/`upper2` là dải ngoài (vd 95%).
- `partial: true`: kỳ cuối chưa đủ dữ liệu. Đoạn cuối vẽ nét đứt, nhãn "chưa đủ kỳ" (đổi chữ bằng `partialLabel`).
- `recovery: true`: tô vùng sụt dưới đỉnh cũ (đỉnh vẽ nét đứt) và ghi số kỳ để quay lại đỉnh, hoặc "chưa hồi phục sau N kỳ". `periodName` là tên kỳ ("tháng", "tuần"). `recoveryMin` là độ sâu tối thiểu so với đỉnh để tính một đợt (mặc định 0,01 = 1%). Khử mùa vụ trước khi dùng.
- `actualName`, `planName`, `targetName`, `forecastName` để đổi nhãn. `yMin` để cố định đáy trục. Mặc định trục không bắt đầu từ 0 khi dữ liệu dao động hẹp ở mức cao.

### `lines`: nhiều chuỗi
```json
{"type": "lines", "title": "...", "x": ["T1", "..."],
 "series": [{"name": "2025", "data": []}, {"name": "2026", "data": []}],
 "highlight": ["2022", "2026"], "band": false, "fillBetween": ["Thu nhập lãi", "Chi phí vốn"]}
```
- Mặc định: tô màu các chuỗi trong `highlight` (tối đa 3, nhãn ghi ở cuối đường), các chuỗi khác xám mảnh.
- `band: true`: thay các chuỗi bằng đường trung vị + dải biên độ. Dưới 20 chuỗi dùng thấp nhất–cao nhất, từ 20 chuỗi trở lên tự chuyển sang P10–P90 (ép bằng `band: "p10p90"`). Thêm `showSeries: true` để vẫn vẽ các chuỗi xám mờ phía sau.
- `fillBetween: [A, B]`: tô vùng chênh giữa 2 chuỗi, màu theo chuỗi đang cao hơn.
- Mùa vụ: `x` = T1..T12, mỗi năm một chuỗi, `highlight` năm gốc và năm hiện tại.

### `small_multiples`: mỗi đối tượng một ô nhỏ
```json
{"type": "small_multiples", "title": "...", "x": [],
 "series": [{"name": "Chi nhánh", "data": []}], "total": {"name": "Toàn hàng", "data": []}, "columns": 4}
```
- Mọi ô dùng chung thang đo (`sameScale: false` để tắt). Ô `total` đứng đầu, vẽ màu đậm và có thang đo riêng.
- Hợp với 4–12 đối tượng. Ít hơn thì dùng `lines`.

### `bar`: so sánh, xếp hạng, so với mục tiêu
```json
{"type": "bar", "title": "...", "categories": ["A", "B"], "values": [12.4, 6.1],
 "target": [11, 9], "targetName": "KH", "style": "gap", "sort": "desc", "highlight": ["B"], "good": "up"}
```
- Có `target` (một số hoặc mảng theo từng mục): mặc định `style: "gap"`. Phần đạt tới mục tiêu để xám, phần thuận lợi là nền xanh nhạt với chevron đặc nối đuôi theo chiều tăng, phần bất lợi là khung nét đứt đỏ để rỗng (phần còn thiếu), kèm nhãn ±.
- `style: "highlight"` + `target`: cột đạt mục tiêu tô màu nhấn, cột chưa đạt để xám, kẻ đường mục tiêu.
- Không có `target`: tô các mục trong `highlight`, còn lại xám. Không `highlight` thì một màu; số âm tô đỏ.
- Tự chuyển sang thanh ngang khi có hơn 6 mục hoặc nhãn dài (ép bằng `horizontal`).

### `dumbbell`: trước → sau
```json
{"type": "dumbbell", "title": "...", "categories": [], "from": [], "to": [],
 "fromName": "Trước (Q2)", "toName": "Sau (Q3)", "good": "up", "sort": "delta"}
```
- Chấm xám là "trước", chấm xanh là "sau". Thanh nối tô xanh lá/đỏ theo `good`.
- `sort`: `desc` (theo giá trị sau) hoặc `delta` (theo mức thay đổi).

### `diverging`: thang đánh giá tốt–xấu
```json
{"type": "diverging", "title": "...", "categories": [], "levels": ["Rất không hài lòng", "...", "Rất hài lòng"],
 "neutral": 2, "values": [[4, 9, 20, 45, 22]]}
```
- `values`: mỗi dòng theo thứ tự `levels`, tự quy về % (`normalize: false` để giữ nguyên).
- `neutral`: vị trí mức trung lập, được chia đôi hai bên trục. Không có mức trung lập thì dùng `negative` (số mức xấu).
- Mức "Không biết/Không trả lời" nên tách ra ngoài chart (ghi ở `details` hoặc một bảng nhỏ), không xếp vào thanh.

### `quadrant`: ma trận 4 vùng
```json
{"type": "quadrant", "title": "...", "xLabel": "Thẻ mới (nghìn)", "yLabel": "Biên LN (%)",
 "xSplit": 30, "ySplit": 4, "quadrants": {"tl": "Đẩy mạnh", "tr": "Mở rộng", "bl": "Cân nhắc cắt", "br": "Tối ưu chi phí"},
 "tones": {"tl": "neutral", "tr": "good", "bl": "bad", "br": "warn"},
 "points": [{"name": "Telesales", "x": 42, "y": -2.5, "size": 510}],
 "highlight": ["Telesales"], "highlightTone": "bad", "sizeLabel": "Dư nợ (tỷ)"}
```
- `xSplit`/`ySplit`: ngưỡng có ý nghĩa kinh doanh (hurdle rate, KH, trung bình ngành). Bỏ trống thì dùng trung vị, khi đó phải ghi rõ trong `details`.
- `size`: tuỳ chọn, vẽ dạng bong bóng (diện tích tỉ lệ với giá trị).
- `tones`: `good` / `bad` / `warn` / `neutral` / `none` cho màu nền từng vùng.

**Ô nhập giả định (kịch bản what-if).** Dùng khi ngưỡng chia phụ thuộc giả định người xem muốn thử (giá vốn FTP, chi phí acquisition, phí…). Đổi số trong ô thì chart vẽ lại ngay, không cần build lại.
```json
{"type": "quadrant", "...": "...",
 "inputs": [{"key": "ftp", "label": "Chênh FTP CASA", "unit": "%/năm", "value": 3.0, "step": 0.1},
            {"key": "acq", "label": "Chi phí acquisition/thẻ", "unit": "nghìn đ", "value": 45, "step": 5}],
 "ySplitExpr": "(acq + 40 - 25) / (ftp * 10)", "ySplitLabel": "Hoà vốn",
 "labelExpr": "y * ftp * 10 + 25 - acq - 40", "labelDecimals": 0, "labelUnit": ""}
```
- `inputs`: tối đa 4–5 ô. `key` chỉ gồm chữ, số, gạch dưới; `value` là giá trị mặc định.
- `ySplitExpr` / `xSplitExpr`: công thức tính ngưỡng chia từ các `key`. Ghi đè `ySplit` / `xSplit` (vẫn nên đặt `ySplit` bằng giá trị mặc định để đọc spec dễ hơn).
- `ySplitLabel`: nhãn in trên đường ngưỡng ngang kèm giá trị, vd "Hoà vốn 2,0".
- `labelExpr`: số in cạnh tên mỗi điểm, dùng được `x`, `y` của điểm và các `key`. `labelDecimals`, `labelUnit` để định dạng.
- Công thức chỉ được dùng tên biến, số, `+ - * /` và ngoặc; script build báo lỗi nếu dùng biến chưa khai báo.
- KPI và thông điệp chính **không** đổi theo ô nhập: tính theo giá trị mặc định, và ghi rõ điều này trong `details`.

### `heatmap`: ma trận 2 chiều
```json
{"type": "heatmap", "title": "...", "rows": [], "cols": [], "values": [[]],
 "totals": "sum", "scale": "seq", "format": "pct", "labels": true}
```
- `totals`: `sum` hoặc `avg` hiện thanh tổng ở biên trên (theo cột) và biên phải (theo hàng), tô đậm mức cao nhất. `false` để tắt. **Cohort × MOB phải dùng `false`**, vì cohort cũ có nhiều MOB hơn nên tổng/trung bình bị lệch.
- `rowTotals` / `colTotals`: tự đưa giá trị biên thay cho tổng tự tính, vd quy mô cohort (nghìn thẻ) ở biên phải, tỷ lệ bình quân gia quyền ở biên trên. Đặt tên bằng `rowTotalsName` / `colTotalsName`, định dạng bằng `rowFormat` / `colFormat` (`num` | `pct`) và `totalsDecimals`.
- `scale`: `seq` (một màu, nhạt → đậm) hoặc `div` (đỏ ↔ xanh quanh 0, cho chênh lệch so KH).
- Giữ thứ tự tự nhiên của hàng/cột (tháng, MOB). Không sắp lại theo giá trị.

### `stacked`: cơ cấu theo kỳ
```json
{"type": "stacked", "title": "...", "x": ["Q1/26", "Q2/26"],
 "series": [{"name": "Thu lãi", "data": [140, 146]}, {"name": "Chi phí rủi ro", "data": [-48, -50]}],
 "netName": "LNTT", "percent": false}
```
- Có chuỗi âm sẽ chuyển sang kiểu P&L: thu nhập (xanh dương) chồng trên 0, chi phí (đỏ) chồng dưới 0, thêm đường lãi/lỗ ròng (`net: false` để tắt).
- Không có số âm: cột chồng thường, có nhãn tổng trên đầu cột. `percent: true` để vẽ cột 100%.
- Tối đa 5 thành phần; các khoản nhỏ gộp vào "Khác".

### `iconarray`: "x trên 100"
```json
{"type": "iconarray", "title": "...", "tone": "bad", "per": 100,
 "items": [{"label": "Vay tín chấp", "rate": 0.051, "note": "nợ quá hạn 30+"}]}
```
- `rate` là tỷ lệ dạng số thập phân (0,051 = 5,1%). `per: 1000` khi tỷ lệ dưới 1%.

### `table`: bảng chi tiết gọn
```json
{"type": "table", "title": "...",
 "columns": [{"key": "kenh", "label": "Kênh"}, {"key": "ln", "label": "LNTT (tỷ)", "type": "num", "decimals": 1},
             {"key": "bien", "label": "Biên", "type": "pct"}, {"key": "d", "label": "Δ vs KH", "type": "delta", "good": "up"}],
 "rows": [{"kenh": "Telesales", "ln": 6.1, "bien": -2.5, "d": -2.9}],
 "totalRow": {"kenh": "Tổng", "ln": 43.2}, "highlight": ["Telesales"]}
```
- `type`: `text` (mặc định), `num`, `pct` (giá trị đã là %), `delta` (có dấu và màu theo `good`). `suffix` để thêm đơn vị sau số delta.
- `highlight` so khớp với giá trị cột đầu tiên.

### `echarts`: chart mới (chưa có trong thư viện)
```json
{"type": "echarts", "title": "...", "height": 320,
 "option": {"series": [{"type": "funnel", "data": [{"name": "Đăng ký", "value": 100, "itemStyle": {"color": "$muted"}}]}]}}
```
- `option` là option ECharts thuần, viết bằng JSON (không có hàm JS).
- Màu viết dạng token để tự đổi theo chế độ sáng/tối: `$accent $c2 $c3 $c4 $c5 $muted $total $ink $ink2 $line $axis $card $good $bad $pos $poskey $neg $negkey $warn`.
- Quy trình đưa vào thư viện: `new-block.md`.

## 5. Nhật ký thư viện

- v2 (12/2026): `quadrant` có ô nhập giả định (`inputs`, `ySplitExpr`, `xSplitExpr`, `labelExpr`). Sửa lỗi `heatmap` với `format: "num"` lấy nhầm số thập phân của biên cho các ô.
- v1 (12/2026): waterfall, trend (kế hoạch, mục tiêu, sự kiện, dự báo, hồi phục, kỳ dở dang), lines, small_multiples, bar, dumbbell, diverging, quadrant, heatmap, stacked, iconarray, table, echarts. KPI có sparkline và mốc so sánh thứ hai.
