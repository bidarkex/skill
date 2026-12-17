# Thêm chart mới vào thư viện

Thư viện có 3 tầng:

1. **Rule chung** (`chart-rules.md`, phần A): cố định, chart nào cũng phải theo.
2. **Block có sẵn** (`blocks.md`): đã có code và rule riêng.
3. **Chart mới**: Claude được ứng biến, nhưng vẫn phải theo tầng 1. **Chỉ đưa vào tầng 2 khi người dùng đã duyệt.**

## Bước 1: Kiểm tra lại block có sẵn

Phần lớn nhu cầu "chart mới" thật ra chỉ là một tuỳ chọn của block có sẵn:

| Nhu cầu | Đã có sẵn |
|---|---|
| Mùa vụ chồng năm | `lines` + `highlight` |
| Dải min–max | `lines` + `band` |
| Chênh lệch 2 đường | `lines` + `fillBetween` |
| So mục tiêu từng mục | `bar` + `target` |
| Tổng phụ trong cầu P&L | `waterfall` + `subtotal` |
| Dự báo + dải tin cậy | `trend` + `forecast` |

Chỉ khi không tuỳ chọn nào trả lời được câu hỏi mới làm tiếp bước 2.

## Bước 2: Dựng bản nháp bằng block `echarts`

- Viết `option` ECharts bằng JSON, dùng token màu (`$accent`, `$muted`, `$negkey`…) để chart tự đổi theo chế độ sáng/tối.
- Theo đủ rule chung: tiêu đề là kết luận, chỉ tô màu điểm cần nói, nhãn ghi thẳng trên chart, trục trung thực, không 3D, không 2 trục y.
- JSON không chứa được hàm JS. Nếu cần định dạng số kiểu Việt Nam trên nhãn, hãy đưa sẵn chuỗi đã định dạng vào `name` của điểm dữ liệu, hoặc dùng template chuỗi của ECharts (`"{b}"`, `"{c}"`).
- Build ra file, mở lên xem (cả chế độ sáng lẫn tối) rồi mới đưa người dùng.

## Bước 3: Xin duyệt

Hỏi người dùng đúng một câu: *"Chart [tên] chưa có trong thư viện. Bạn có muốn thêm vào thư viện để lần sau dùng lại không?"* Kèm 1 dòng mô tả chart dùng cho câu hỏi kinh doanh nào.

Nếu người dùng không duyệt: giữ block `echarts` trong spec của dashboard đó, không sửa thư viện.

## Bước 4: Đưa vào thư viện (sau khi được duyệt)

1. `assets/template.html`: thêm `R.<ten_block> = {chart(b, ctx) {...}}`, hoặc `{html(b) {...}}` nếu là HTML thuần. Viết theo mẫu các block có sẵn:
   - bắt đầu bằng `base()`; trục dùng `ax()`, màu lấy bằng `css('accent')`
   - số định dạng bằng `nf()` / `sg()`; chuỗi trong tooltip bọc `esc()`
   - nếu chiều cao phụ thuộc dữ liệu thì thêm hàm `h(b, w)`.
2. `scripts/build_dashboard.py`: thêm loại block vào `REQUIRED` (các trường bắt buộc), thêm kiểm tra độ dài mảng trong `_check_block` nếu cần.
3. `references/blocks.md`: thêm một dòng vào bảng "Chọn block theo câu hỏi", một mục mô tả trường kèm ví dụ, và một dòng vào "Nhật ký thư viện".
4. `references/chart-rules.md`: nếu chart mang theo rule riêng, thêm vào phần B.
5. `examples/thu-vien-block.json`: thêm một block mẫu với dữ liệu minh hoạ.
6. Build `examples/thu-vien-block.json`, mở xem ở màn hình rộng và hẹp, chế độ sáng và tối. Không có block nào báo "Lỗi block".

Không đổi tên hay xoá trường của block cũ: các spec cũ phải vẫn build được.
