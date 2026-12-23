---
name: dashboard-template
description: Dựng dashboard HTML tiếng Việt (đơn vị tỷ đồng) cho người ra quyết định từ một phân tích mới. Chọn block chart theo câu hỏi kinh doanh, viết spec JSON, rồi build ra một file HTML có nhúng sẵn ECharts nên mở được không cần mạng, có chế độ sáng/tối. Dùng khi người dùng muốn trình bày kết quả phân tích thành dashboard hoặc trang báo cáo trực quan, hoặc khi họ nhắc tới template/skill dashboard.
---

# Dashboard template

Mỗi phân tích mới cho ra **một file HTML gọn**, đọc từ trên xuống theo thứ tự: kết luận → bằng chứng → chi tiết. Phần giao diện, màu, định dạng số và chế độ sáng/tối đã có sẵn trong `assets/template.html`. Việc của Claude là **nghĩ thông điệp, chọn block, viết spec JSON đúng**.

## Nguyên tắc cố định

- Người xem là người ra quyết định. Trang phải trả lời được 3 câu: chuyện gì xảy ra, vì sao, cần làm gì.
- **Thông điệp chính tối đa 3 dòng**: kết quả có số → nguyên nhân chính → đề xuất/quyết định cần.
- **Tiêu đề mỗi chart là kết luận có số**, không phải tên chart.
- **Nhận xét tối đa 1 dòng** dạng "Vấn đề: … Lý do: …". Diễn giải dài, giả định và định nghĩa đưa vào `details` (mặc định thu gọn). Dashboard cũ từng rối mắt vì quá nhiều chữ, nên quy tắc này không có ngoại lệ.
- Chỉ tô màu điểm cần nói, còn lại để xám. Nhãn ghi thẳng trên chart, hạn chế legend.
- Đơn vị mặc định là tỷ đồng. Số hiển thị kiểu Việt Nam (48,2 và 1.234): template tự định dạng, spec chỉ chứa số thô.
- Tối đa 5 KPI và 5–6 block. Block nào không chứng minh cho thông điệp thì bỏ.
- **Không đưa dữ liệu cấp khách hàng** (tên, CIF, số thẻ, số điện thoại) vào spec. Toàn bộ dữ liệu nằm trong file HTML và đi theo file khi được chia sẻ. Chỉ dùng số tổng hợp.
- Dashboard cần bộ lọc thì làm theo quy ước E10 trong `references/chart-rules.md` (bấm chọn một mục, Ctrl/⌘ chọn nhiều).

## Quy trình

1. **Hiểu yêu cầu trước khi dựng.** Cần rõ 4 điều:
   - câu hỏi hoặc quyết định mà dashboard phục vụ
   - kỳ phân tích và mốc so sánh (kỳ trước, kế hoạch, cùng kỳ)
   - nguồn số liệu
   - người xem
   
   Thiếu thì hỏi một lần, tối đa 3 câu. Đủ rồi thì làm luôn.
2. **Tính số bằng code** (SQL/Python), không tính nhẩm. Giữ bảng số đã tính để đối chiếu.
3. **Kiểm tra trước khi gọi tên nguyên nhân** của một biến động: xem `references/chart-rules.md` phần C (mùa vụ/Tết, sự kiện một lần, biến động toàn thị trường, khuyến mãi kéo cầu, đổi định nghĩa hoặc phương pháp phân bổ, kỳ chưa đủ dữ liệu, nhiễu).
4. **Viết thông điệp chính trước**, rồi mới chọn block theo bảng ở `references/blocks.md` mục 1. Mỗi block chứng minh một ý của thông điệp.
5. **Viết spec JSON** theo `references/blocks.md`. Lưu spec cạnh file kết quả, vd `dashboards/2026-11-loi-nhuan-the/spec.json`.
6. **Build**:
   ```
   python "<thư mục skill>/scripts/build_dashboard.py" spec.json -o loi-nhuan-the-T11.html
   ```
   Sửa hết các dòng `LỖI`. Đọc các dòng `Cảnh báo` và sửa nếu hợp lý (nhận xét quá dài, quá nhiều block, tô màu quá nhiều…).
7. **Tự kiểm (bắt buộc)**:
   - Mọi con số khớp nhau giữa thông điệp, KPI, tiêu đề chart và dữ liệu chart. Đối chiếu bằng code nếu được.
   - Mở file xem (trình duyệt, hoặc chụp màn hình nếu có công cụ): không có chữ đè, nhãn bị cắt hay dòng "Lỗi block".
   - Rà lại theo checklist ở `references/chart-rules.md` phần D.
8. **Bàn giao**: đường dẫn file HTML + 1–2 câu kết luận chính. Không kể lại các bước đã làm.

**Sửa dashboard cũ**: sửa `spec.json` rồi build lại. Không sửa trực tiếp file HTML đã build.

## Môi trường

- **Claude Code trên máy công ty** (Windows, không ra mạng ngoài): file HTML mở thẳng bằng trình duyệt. ECharts 6.1.0 đã nhúng sẵn nên không cần cài gì. Script chỉ dùng thư viện chuẩn của Python.
- **Claude.ai** (có công cụ Artifact): build trong workspace, rồi publish file HTML thành artifact (hoặc gửi file cho người dùng).
- Trang có nút **Tự động / Sáng / Tối**. Mặc định theo cài đặt của máy, và trang nhớ lựa chọn của người xem.
- `--cdn` tạo file nhẹ, tải ECharts từ mạng. Chỉ dùng khi chắc chắn máy người xem có internet.

## Chart chưa có trong thư viện

Làm theo `references/new-block.md`:
1. Dựng nháp bằng block `echarts`.
2. Hỏi người dùng có muốn thêm chart đó vào thư viện không.
3. **Chỉ sửa template/thư viện khi đã được duyệt.**

## Tài liệu kèm theo

| File | Khi nào đọc |
|---|---|
| `references/blocks.md` | Luôn đọc trước khi viết spec: chọn block, các trường, ví dụ |
| `references/chart-rules.md` | Khi chọn dạng chart, viết tiêu đề/nhận xét, và khi tự kiểm |
| `references/new-block.md` | Khi cần một chart chưa có |
| `references/bao-cao-chartosaur.md` | Chỉ khi cần tra nguồn hoặc chi tiết của một rule (báo cáo gốc, dài) |
| `examples/loi-nhuan-the-tin-dung.json` | Mẫu một dashboard hoàn chỉnh (waterfall, trend, quadrant) |
| `examples/thu-vien-block.json` | Mẫu cấu hình của mọi block |

## Hướng phát triển (chưa làm)

Dashboard đọc dữ liệu trực tiếp từ Databricks qua ODBC: cần thêm một server Python nhỏ chạy truy vấn rồi trả spec JSON cho template. Template hiện tại không cần sửa gì cho việc này.
