# Rule chart cho dashboard

Nguồn: Chartosaur (33 bài blog từ 3/2025 đến 10/2026, cộng 17 ảnh bài học "Show the data → Show the X" do người dùng cung cấp) và các quy ước bổ sung cho ngân hàng. Mỗi rule có mã. Báo cáo gốc đầy đủ, có link nguồn: `bao-cao-chartosaur.md`. Chỉ cần mở báo cáo gốc khi muốn tra nguồn hoặc chi tiết của một rule.

## Siêu-rule

**Không chart nào được xuất bản khi chưa hiện mốc tham chiếu của nó.** Mốc tham chiếu có thể là 0, kế hoạch, kỳ trước hoặc cùng kỳ, trung bình, đỉnh cũ, biên độ bình thường hoặc độ bất định. Mỗi kỹ thuật "Show the X" chỉ là một cách vẽ mốc đó cho một loại câu hỏi.

## A. Rule chung (mọi chart)

| Mã | Rule | Áp vào template |
|---|---|---|
| G01 | Tiêu đề là **kết luận có số, bảo vệ được**. Phép thử: viết câu ngược lại; nếu câu ngược cũng đứng được thì tiêu đề chưa phải kết luận. Thước đo, đơn vị, kỳ, phạm vi ghi ở phụ đề. | `title`; `subtitle` của block khi đơn vị/kỳ khác trang |
| G02 | Mỗi chart một nhiệm vụ: **định hướng** (trang chính) hoặc **tra cứu** (bảng, `details`). Không ép một chart làm cả hai. | Số chính xác để trong tooltip hoặc `table` cuối trang |
| G03 | Nền xám, **một màu nhấn** cho đúng đối tượng tiêu đề nhắc tới. Làm mờ dữ liệu nền, **không làm mờ chữ**. | `highlight` (tối đa 2–3) |
| G04 | Nhãn gắn trực tiếp ở đầu/cuối đường. Legend chỉ khi buộc phải có, đặt ngay dưới tiêu đề. | Template đã làm sẵn |
| G05 | Trục trung thực: **cột luôn bắt đầu từ 0**; lưới cách đều; chỉ so các kỳ cùng độ dài, cùng điều kiện, cùng khoá phân bổ. | Đường/chấm của tỷ lệ được phép không bắt đầu từ 0 |
| G06 | **Không dùng 2 trục y.** Khác đơn vị thì tách 2 chart, quy cả hai về chỉ số 100, hoặc dùng scatter. | Không có tuỳ chọn 2 trục |
| G07 | Không 3D, không pie/donut, không chart hình tượng hay hoạt ảnh trên dashboard ra quyết định. | `iconarray` chỉ dùng cho slide tóm tắt/HĐQT |
| G08 | **Mỗi màu một nghĩa trên toàn trang**: kế hoạch = nét đứt xám; đỏ = bất lợi; xanh lá = thuận lợi; xanh dương = chỉ số chính/thu nhập. Không dùng lại màu sản phẩm cho kênh. | Bảng màu cố định trong template |
| G09 | Small multiples **dùng chung thang đo**. Quy mô chênh nhau hàng chục lần thì đổi sang chỉ số trên đơn vị (mỗi thẻ, % dư nợ) hoặc chỉ số 100. | `small_multiples` mặc định chung thang |
| G10 | Giữ thứ tự có nghĩa (thời gian, thang đo, nhóm sản phẩm). Xếp hạng theo **đúng đại lượng tiêu đề nói tới**: tỷ lệ khi nói hiệu quả, số tuyệt đối khi nói quy mô. | `sort` chỉ dùng cho xếp hạng |
| G11 | Chart dày thì thêm **mốc tóm tắt**: median, tổng, đường net, kế hoạch. | `band`, `totals`, `net`, `plan`, `target` |
| G12 | Trang gọn: KPI trước, chi tiết sau. Mỗi chỉ số có bối cảnh (so với KH, cùng kỳ, lịch sử). Trang nhất quán một phong cách. | Bố cục template |

Quy ước riêng của người dùng (bắt buộc):
- Thông điệp chính tối đa 3 dòng.
- Mỗi chart tối đa 1 dòng "Vấn đề – Lý do"; diễn giải dài để trong `details`.
- Tối đa 5 KPI và 5–6 block.
- Đơn vị tỷ đồng, số định dạng kiểu Việt Nam.
- Không đưa dữ liệu cấp khách hàng vào dashboard.

## B. Rule theo nhóm chart

### Thời gian (T)

| Mã | Khi nào | Cách làm | Tránh |
|---|---|---|---|
| T01 | ≥5 chuỗi nhưng câu chuyện chỉ quanh 1–3 chuỗi | `lines` + `highlight` | Tô theo thiên kiến; tô mà không nói vì sao |
| T02 | Hàng chục chuỗi cùng loại, không chuỗi nào là nhân vật chính | `lines` + `band` (dưới 20 chuỗi dùng min–max, từ 20 chuỗi dùng P10–P90) | Nhầm với dải tin cậy: ghi rõ "biên độ" |
| T03 | Quan sát cách nhau không đều (ngày đổi giá, chiến dịch) | `xType: "time"`, giá trị thiếu để `null` | Dàn đều mọi điểm; nối qua khoảng trống |
| T04 | Chuỗi tháng/quý | Nối bằng đoạn thẳng (template mặc định). Biểu phí, lãi suất đổi theo bậc thì dùng `echarts` với `step` | Đường cong làm mượt |
| T05 | 3–12 chuỗi rối nhau, hình dạng từng chuỗi đều quan trọng | `small_multiples` + ô `total` đặt đầu | Mỗi ô một thang |
| T06 | Thực tế so với kế hoạch theo thời gian | `trend` + `plan`: vùng hụt/vượt tô màu, nhãn ghi cả tỷ và % | So luỹ kế với KH cả năm (KH phải phân bổ theo tháng); quên kỳ dở dang |
| T07 | Câu hỏi "mất bao lâu để hồi phục?" | `trend` + `recovery`: vùng sụt dưới đỉnh cũ, ghi số kỳ hồi phục | Áp lên chuỗi mùa vụ mạnh khi chưa khử mùa vụ (tháng sau Tết thành "cú sụt") |
| T08 | Hai chỉ số cắt nhau (thu nhập vs chi phí, mở mới vs đóng) | `lines` + `fillBetween` | Dùng màu trùng màu sản phẩm |
| T09 | Dự báo | `trend` + `forecast`: nét đứt nối từ điểm thực tế cuối, dải 80% (trong) và 95% (ngoài), ghi mức tin cậy | Dự báo không có dải |
| T10 | So cùng kỳ khi chuỗi có mùa vụ | `lines`: x = T1..T12, mỗi năm một chuỗi, tô năm gốc + năm hiện tại | So với tháng liền trước. Tết rơi vào tháng khác nhau mỗi năm: gộp T1+T2 hoặc căn theo mùng 1 Tết |
| T11 | Chọn cửa sổ thời gian | Mặc định 24–36 tháng; ghi cửa sổ ở phụ đề | Bắt đầu ngay sau một đỉnh/đáy để "tạo" xu hướng |
| T12 | Kỳ cuối chưa đủ dữ liệu (giao dịch ghi sổ T+1/T+2, dự phòng trích cuối tháng) | `trend` + `partial: true`: đoạn cuối nét đứt, nhãn "chưa đủ kỳ" | Đưa kỳ dở dang vào kết luận xu hướng |

### So sánh, xếp hạng, so với mục tiêu (S)

Tô màu vượt/hụt chỉ giúp mắt định hướng. **Luôn in chênh lệch có dấu** (+1,4 / −2,9 tỷ), vì màu nhị phân che mất độ lớn.

| Mã | Khi nào | Cách làm |
|---|---|---|
| S01 | So trực diện 2 giá trị theo từng kỳ | Đặt 2 cột sát nhau trên một trục chung (nếu cần: `echarts`), hoặc `bar` có `target` |
| S02 | Nhiều đơn vị so với một mục tiêu chung | `bar` + `target` + `style: "highlight"`: đường mục tiêu nét đứt, cột đạt tô màu, cột chưa đạt xám. Tô đúng nhóm tiêu đề nhắc tới |
| S03 | Cần thấy mỗi đơn vị vượt/hụt bao nhiêu | `bar` + `target` (kiểu `gap`): nền xám, phần vượt xanh, phần hụt đỏ, nhãn ± |
| S04 | Chênh lệch có dấu theo đơn vị | `bar` với giá trị âm/dương (số âm tự tô đỏ). Thêm dòng "Toàn hàng" để làm mốc. Sắp theo mức chênh |
| S05 | Trước/sau, năm trước/năm nay cho nhiều đơn vị | `dumbbell`. Chỉ có 2–4 đối tượng thì dùng cặp cột |
| S06 | Đơn vị chênh nhau về quy mô, câu hỏi là hiệu quả | Xếp hạng theo tỷ số (LN/thẻ active, chi phí/thẻ mới), ghi "đo hiệu quả" ở phụ đề |
| S07 | So với trung bình mạng lưới | Quy về chỉ số (trung bình = 1,0 hoặc 100): `bar` + `target: 1`, `targetName: "Trung bình"` |
| S08 | Vài phần tử chiếm phần lớn tổng | Nêu tỷ trọng luỹ kế ngay trong tiêu đề ("Top 5 chi nhánh tạo 62% LN"). Không dùng thang log làm mặc định |

### Cơ cấu, tỷ trọng (P)

| Mã | Khi nào | Cách làm |
|---|---|---|
| P01 | Cơ cấu của vài đơn vị/kỳ | `stacked` (+ `percent`); nhãn % trong đoạn; có tổng. **Không dùng pie** |
| P02 | Thang có thứ bậc kèm "không biết / chưa có điểm / không áp dụng" | Tách mục đó ra khỏi thanh (ghi riêng). Nợ tái cơ cấu/xoá nợ không xếp vào chuỗi DPD |
| P03 | Thang 4–5 mức từ xấu đến tốt (khảo sát, CSAT) | `diverging`: xấu sang trái, tốt sang phải, mức trung lập chia đôi |
| P04 | Thu nhập và chi phí tạo ra lãi ròng | `stacked` có số âm: thu nhập (họ xanh dương) trên 0, chi phí (họ đỏ) dưới 0, đường ròng màu đen |
| P05 | "Bao nhiêu trên 100" cho người không quen % | `iconarray`. Chỉ dùng cho slide tóm tắt; tỷ lệ dưới 1% thì dùng `per: 1000` |

### Quan hệ, ma trận (Q)

| Mã | Khi nào | Cách làm |
|---|---|---|
| Q01 | Mỗi vùng trên scatter cần một hành động khác nhau | `quadrant`: **đặt tên 4 vùng bằng ngôn ngữ kinh doanh** ("Bẫy quy mô", "Ngách sinh lời"), nhãn đủ đậm. Ngưỡng chia ưu tiên theo thứ tự: ngưỡng kinh doanh (KH, hurdle) → median → trung bình; ghi ngưỡng ở phụ đề và giữ cố định qua các kỳ |
| Q02 | Quan hệ 2 biến liên tục, nhiều điểm | Điểm mờ + đường median theo khoảng, 1–2 chú thích tại chỗ đổi hướng (`echarts`) |
| Q03 | Muốn thêm kích thước/màu/viền | Dashboard điều hành chỉ giữ x, y và một màu nhấn. Thêm `size` khi nó đổi quyết định, và phải ghi `sizeLabel` |
| Q04 | Hàng nghìn điểm (cấp tài khoản) | Gom thành ô (`heatmap`), không vẽ điểm thô |
| Q05 | Địa lý chính là câu hỏi | Bản đồ dùng 34 tỉnh/thành (từ 1/7/2025); số liệu cũ theo 63 tỉnh phải quy đổi trước khi so. Địa lý không phải câu hỏi thì dùng cột theo vùng |

### Phân phối (D): chưa có block riêng, dựng bằng `echarts`

| Mã | Khi nào | Cách làm |
|---|---|---|
| D01 | So phân phối giữa các nhóm thay vì chỉ so trung bình | Strip plot: mỗi đơn vị một chấm, tổng thể xám, nhóm cần chú ý tô màu, vạch median từng hàng; gom phần đuôi ở mép trục |
| D02 | Nhiều đơn vị so với mức trung bình | Beeswarm quanh mốc 1,0 (ECharts 6: `jitter`) + một ghi chú chung "mỗi chấm là một chi nhánh" |
| D03 | So hình dạng phân phối giữa các nhóm | Small multiples đường mật độ chung trục x, đánh dấu đỉnh và median; ghi chú "đỉnh cao ≠ nhiều khách hơn" |
| D04 | Histogram | Độ rộng bin khởi điểm = 2·IQR/n^(1/3), sau đó làm tròn về bước 5 hoặc 10 triệu đồng; tách theo sản phẩm trước khi chia bin |

### Heatmap, cohort (H)

| Mã | Khi nào | Cách làm |
|---|---|---|
| H01 | Đơn vị × thời gian, cần biết hàng/cột lớn nhất | `heatmap` + `totals: "sum"`: tổng ở biên trên và biên phải, tô đậm mức cao nhất. **Không sắp lại trục thời gian** |
| H02 | Cohort × MOB (tỷ lệ) | `totals: false`; biên phải là quy mô cohort (`rowTotals`), biên trên nếu có là tỷ lệ bình quân gia quyền (`colTotals`). **Không cộng tỷ lệ** |
| H03 | Nhiều heatmap cạnh nhau | Dùng chung một thang màu |

### Bảng, KPI (B)

| Mã | Khi nào | Cách làm |
|---|---|---|
| B01 | Xu hướng thu nhỏ | Sparkline phải đi kèm con số hiện tại và mức thay đổi (KPI `spark`) |
| B02 | Cần tra số chính xác | `table` riêng, đặt sau các chart định hướng |
| B03 | Hàng KPI đầu trang | So với KH **và** cùng kỳ (`delta`, `delta2`). Chỉ tô đỏ khi thật sự bất lợi |

### Chú thích (A)

| Mã | Rule |
|---|---|
| A01 | Lời giải thích đặt cạnh dữ liệu, tại chỗ đường đổi hướng, không đẩy xuống chân trang |
| A02 | Hàng trăm chấm cùng loại: một ghi chú chung, chỉ gắn nhãn điểm được tô màu |
| A03 | Trục có chiều tốt/xấu không hiển nhiên thì ghi bằng chữ ("cao hơn = xấu hơn"), không bắt người xem tự đọc số âm |
| A04 | Chỉ số tự định nghĩa (thẻ active, biên lifetime…) thì định nghĩa ngay ở phụ đề hoặc `details`, theo từ điển dữ liệu nội bộ |
| A05 | Sự kiện đã xác định nguyên nhân: tô dải dọc nhạt hoặc kẻ vạch (`events`). **Chỉ gắn nguyên nhân sau khi đã qua phần C** |

## C. Mười phép kiểm trước khi gọi tên nguyên nhân

Chạy đủ 10 phép trước khi viết dòng "Lý do". Phép nào đúng thì phải hiện lên chart theo cột cuối.

| # | Phép kiểm | Câu hỏi với dữ liệu thẻ / vay tín chấp | Nếu đúng, thể hiện bằng |
|---|---|---|---|
| 1 | Mùa vụ | Đã so với cùng kỳ năm trước (căn theo Tết) chưa, hay mới so với tháng liền trước? | T10 |
| 2 | Nhiễu | Biến động có nằm trong vùng bình thường của N kỳ gần nhất không? | T02 |
| 3 | Sự kiện một lần | Có sự cố hệ thống, chargeback lớn, hoàn nhập dự phòng, khách lớn rời đi không? | A05 |
| 4 | Toàn thị trường | Cả ngành có biến động tương tự không (chính sách NHNN, hạn mức tín dụng)? | Đường thị trường hoặc chỉ số 100 |
| 5 | Cầu bị kéo sớm | Có chiến dịch trả góp 0%, hoàn tiền, hạn chót nào kéo giao dịch về trước không? | Tô thời gian chiến dịch; đánh giá gộp chiến dịch + giai đoạn ngay sau |
| 6 | Đổi cách đo | Định nghĩa thẻ active, phân loại nợ, ánh xạ sản phẩm, khoá phân bổ, FTP, ranh giới tỉnh có đổi không? | Mốc "đổi phương pháp"; tính lại số cũ nếu được |
| 7 | Dữ liệu chưa đủ | Kỳ cuối còn dở dang không? | T12; so luỹ kế cùng số ngày của kỳ trước |
| 8 | Hiệu ứng cơ cấu | Tỷ lệ chung đổi chỉ vì cơ cấu dịch chuyển trong khi từng nhóm không đổi? | T05 đặt cạnh chỉ số tổng |
| 9 | Lịch | Hai kỳ có khác số ngày làm việc/ngày lễ không? | Chuẩn hoá theo ngày làm việc |
| 10 | Khung kể chuyện | Tiêu đề ngược lại có đứng được không? Cửa sổ có bắt đầu ở một điểm bất thường không? | T11 |

**Chỉ ghi "Lý do" khi ít nhất một phép kiểm được dữ liệu xác nhận.** Không có phép nào được xác nhận thì ghi "Lý do: chưa xác định, đang theo dõi".

## D. Checklist trước khi bàn giao

- [ ] Thông điệp tối đa 3 dòng; mọi con số khớp với KPI và chart.
- [ ] Mỗi chart có tiêu đề là kết luận có số và qua được phép thử tiêu đề ngược (G01).
- [ ] Mỗi chart hiện mốc tham chiếu của nó (siêu-rule).
- [ ] Mỗi chart tối đa 1 dòng nhận xét; không có đoạn văn giải thích trên trang chính.
- [ ] Tô màu tối đa 2–3 đối tượng; màu giữ cùng nghĩa trên toàn trang (G03, G08).
- [ ] Cột bắt đầu từ 0; không có 2 trục y; không 3D/pie (G05–G07).
- [ ] Trục thời gian giữ thứ tự tự nhiên; kỳ dở dang đã được đánh dấu (T12).
- [ ] Đơn vị, kỳ, phạm vi ghi rõ ở phụ đề trang hoặc block.
- [ ] Số liệu giả thì đã bật `sample: true`.
- [ ] Không có dữ liệu cấp khách hàng.
- [ ] Đã mở file xem: không chữ đè, không nhãn bị cắt, đọc được ở cả chế độ sáng và tối.

## E. Quy ước tự đặt (Chartosaur không bàn tới)

| Mã | Chủ đề | Quy ước |
|---|---|---|
| E1 | Waterfall / cầu P&L | Cột đầu, cột cuối đứng từ 0. Các bước xếp theo cấu trúc P&L, không theo độ lớn: thu lãi thuần → phí → interchange → chi phí vốn → dự phòng/rủi ro → opex → thưởng/hoàn tiền. Tối đa 8 bước, nhãn tỷ đồng có dấu |
| E2 | Bullet chart | Chưa có trong thư viện; khi cần thì dựng bằng `echarts` (thanh thực tế hẹp trên thanh KH rộng nhạt) |
| E3 | Thang màu heatmap | Số không âm: một màu nhạt → đậm (`seq`). Số có dấu: đỏ ↔ xanh, tâm tại 0, đối xứng (`div`) |
| E4 | Ngưỡng góc phần tư | Ngưỡng kinh doanh → median → trung bình; ghi ngưỡng và giữ cố định qua các kỳ |
| E5 | Trục không từ 0 | Chấp nhận cho đường/chấm của tỷ lệ hoặc số dao động hẹp ở mức cao. Cột luôn từ 0 |
| E6 | Định dạng số | 1.234,5; dấu trừ "−"; đơn vị ở phụ đề. Cần xác nhận lại với chuẩn nội bộ |
| E7 | Tham số mặc định | Dải biên độ: P10–P90 khi có từ 20 chuỗi, ít hơn thì min–max. Dải dự báo: 80% và 95%. Hồi phục: chạm lại 100% đỉnh cũ, đếm theo kỳ của trục |
| E9 | Mã hoá so với baseline | Chỉ cho `bar` có `target` và `trend` có `plan`: phần thuận lợi = chevron xanh nối đuôi theo chiều tăng; phần bất lợi = rỗng, viền nét đứt đỏ. Các chart khác giữ màu đặc |
| E8 | Màu tăng/giảm | Xanh lá = thuận lợi, đỏ = bất lợi, tính theo hướng tốt của chỉ số (`good`), không theo dấu. Cần đối chiếu với chuẩn màu nội bộ của ngân hàng |
| E10 | Bộ lọc (kiểu Power BI) | Mặc định "Tất cả". Bấm một mục: chỉ hiện mục đó; bấm lại: về "Tất cả". Ctrl (Mac: ⌘) + bấm: thêm/bớt mục; bỏ hết thì về "Tất cả". Ghi một dòng hướng dẫn và số bản ghi đang tính. Tỷ lệ, bình quân tính lại từ số lượng và tổng, không lấy trung bình của trung bình. Tiêu đề kết luận không đổi theo lọc thì ghi rõ phạm vi ("Toàn bộ …"). Thư viện chưa có sẵn bộ lọc chung: khi cần thì dựng theo quy ước này và `new-block.md` |
