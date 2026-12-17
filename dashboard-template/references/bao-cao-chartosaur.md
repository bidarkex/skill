# Biến nguyên tắc Chartosaur thành rule dashboard ngân hàng

Toàn bộ hệ nguyên tắc của Chartosaur gói lại được thành **12 rule chung và 45 rule theo nhóm chart**. Phần lõi gồm: tiêu đề nói kết luận, nền xám với một màu nhấn, nhãn gắn thẳng vào dữ liệu, trục trung thực, mỗi màu chỉ mang một nghĩa, các panel nhỏ dùng chung thang đo, thêm mốc tóm tắt (median, tổng, đường net), và một checklist 7 điểm phải chạy trước khi giải thích bất kỳ cú sụt nào. Blog chartosaur.com có **33 bài (24/3/2025 – 29/10/2026)**, nhưng **không bài nào dùng khuôn "Show the data → Show the X"**. Trang chủ, trang Community và trang giới thiệu Playbook trả phí cũng không có. Loạt bài học này nhiều khả năng nằm trên Instagram hoặc trong Playbook, và đợt nghiên cứu không truy cập được cả hai. Vì vậy 17 ảnh Chartosaur người dùng cung cấp là nguồn thứ hai không thể thiếu. Trong 17 ảnh, 5 bài học có bài blog tương ứng gần như trực tiếp (totals, meaning, span, each trend, Likert phân kỳ) và 6 bài chỉ khớp một phần. 6 bài còn lại (range, time, shortfall, recovery, difference, confidence) không có dấu vết nào trên blog, mà lại đúng là những kỹ thuật chuỗi thời gian một dashboard theo dõi P&L thẻ và vay tín chấp cần nhất. Chartosaur không có ví dụ ngân hàng nào và không nhắc đến ECharts lần nào. Do đó mọi phần áp dụng cho ngân hàng và mọi gợi ý code trong báo cáo đều là suy luận, được gắn nhãn riêng. Các chủ đề Chartosaur bỏ ngỏ (waterfall/bridge P&L, bullet chart, thang màu heatmap, ngưỡng chia góc phần tư, định dạng số tiếng Việt) được bổ sung bằng đề xuất ghi rõ "ngoài Chartosaur".

## Blog có 33 bài nhưng không bài nào theo khuôn "Show the X"

Ba nhóm nghiên cứu độc lập dựng lại danh mục và cùng đi đến **33 bài, chia trên 5 trang chỉ mục**. Bài về Redfin (9/5/2026) bị sót khỏi bản cache của trang 2 và được tìm lại bằng cách tìm kiếm giới hạn trong tên miền ([Redfin](https://www.chartosaur.com/blog/redfin-best-time-to-buy-a-home)). Tag trên blog chỉ là chữ, không có link; blog cũng không có trang lưu trữ hay RSS ([Blog](https://www.chartosaur.com/blog), [trang 5](https://www.chartosaur.com/blog?page=5)). Nội dung được đọc qua bản tóm tắt văn bản, nên **hình trong bài không đọc được**. Những chi tiết chỉ có trong ảnh (màu chính xác, vị trí nhãn) có thể bị sót. Trang chủ chỉ hiện 3 bài mới nhất và không có ví dụ trước/sau nào ([Trang chủ](https://www.chartosaur.com/)). Trang Community chỉ là form đăng ký nhận checklist 21 bước miễn phí ([Community](https://www.chartosaur.com/community)). Playbook "Present with Data" là sản phẩm mua một lần, các bài bị khoá. Mục lục có những bài liên quan trực tiếp như 1.1 Pick the Right Chart, 1.5 A Case for Tables, 1.6 Guide the Eye, 1.7 Small Multiples, 3.7 Power Titles và 3.10 Color Palettes, nhưng không bài nào đặt tên kiểu "Show the X" ([Playbook](https://www.chartosaur.com/playbook)).

Nơi khả dĩ nhất của loạt "Show the X" là Instagram. Một trang thống kê bên thứ ba ghi tài khoản @chartosaur có **khoảng 259 nghìn người theo dõi và 139 bài đăng** ([instastatistics](https://instastatistics.com/tl-ph/chartosaur)). Chính blog cũng nhúng một ảnh giải thích "đường neo" lấy từ Instagram của Chartosaur ([Social Trust](https://www.chartosaur.com/blog/social-trust-anchored-bar)) và dẫn sang một reel so sánh pie với waffle ([Waffling](https://www.chartosaur.com/blog/waffling-ai-citations)). Swipefile còn ghi lại một bài Instagram ngày 26/2/2026 nhá hàng phần mổ xẻ các chart gây hiểu lầm ([Swipefile](https://swipefile.com/chart-tricks-exposed-real-case-breakdowns)), chỉ hai ngày sau khi blog đăng bài "Controlling the Narrative" ([Misleading](https://www.chartosaur.com/blog/misleading-news-charts-case-studies)). Sự trùng thời điểm này gợi ý Instagram được dùng để dẫn người đọc về blog. Suy luận "loạt bài nằm trên Instagram hoặc Playbook" vẫn **chưa được kiểm chứng**. Báo cáo không quy các bài học trong ảnh cho blog.

Báo cáo dùng ba nhãn nguồn, tách bạch nhau. **[Blog]** là rule rút từ văn bản bài blog, có link. **"Ảnh Chartosaur người dùng cung cấp" (Ảnh 1–17)** là 17 ảnh bài học mang logo Chartosaur người dùng gửi trực tiếp. Người điều phối đã xem các ảnh này rồi mô tả lại; người viết báo cáo không trực tiếp xem ảnh, nên chi tiết thị giác trong các rule lấy từ ảnh là thông tin gián tiếp. **[Suy luận]** gồm phần áp dụng cho ngân hàng và các đề xuất bổ sung của người tổng hợp. Về ECharts, Chartosaur chỉ nêu Excel, seaborn/Matplotlib GridSpec, R (ComplexHeatmap, ggplot2 + patchwork) và Plotly ([Heatmap](https://www.chartosaur.com/blog/heatmap-marginal-plots)). Trong đợt nghiên cứu, những option sau đã được đối chiếu với tài liệu và gắn **(KC)**:

| Option ECharts đã đối chiếu (KC) | Nguồn đối chiếu |
|---|---|
| Series line: `endLabel`, `labelLayout`, `step`, `connectNulls`, `showSymbol`, `stack` | [tài liệu series-line](https://apache.googlesource.com/echarts-website/+/20b26077c7369ecb01fe7d15a28005e82add1087/en/documents/option-parts/option.series-line.js) |
| `labelLayout.hideOverlap`, `labelLayout.moveOverlap` | [tài liệu labelLayout](https://apache.googlesource.com/echarts-doc/+/8f4578dde2478a6e6f1c4aaafff99eb8d928a4ca/en/option/partial/label-layout.md) |
| ECharts 6: `jitter` + `jitterOverlap` (`false` = beeswarm), hệ toạ độ matrix, trục gãy, custom series đăng ký động (violin, contour, bar range, line range), theme mặc định mới | [ghi chú phát hành v6](https://echarts.apache.org/handbook/en/basics/release-note/v6-feature) |
| `markArea`: chỉ xác nhận có trang test | [trang test markArea](https://apache.googlesource.com/echarts/+/refs/heads/next/test/markArea.html) |

Mọi option khác trong báo cáo gắn **†**, nghĩa là **chưa kiểm chứng** và cần đối chiếu với tài liệu option chính thức trước khi đưa vào skill.

| Ảnh | Bài học trong ảnh (theo mô tả) | Có trên blog? | Bằng chứng blog gần nhất | Rule |
|---|---|---|---|---|
| 1 | Show the range: đường median đậm + dải min–max, nhãn ở mép phải | Không | Bài NYT cũng gọi đó là "spaghetti" nhưng chữa bằng cách tô vài đường và để xám phần còn lại ([NYT](https://www.chartosaur.com/blog/nyt-birth-rate-chart-visual-hierarchy-done-right)) | T02 |
| 2 | Show the time: đặt điểm theo ngày thật | Không | Bài về làm mượt nhấn mạnh dữ liệu là các phép đo rời rạc ([Smoothing](https://www.chartosaur.com/blog/clean-striking-chart-smoothing-slip)) | T03 |
| 3 | Show each trend: small multiples, mỗi ô tô một chuỗi | Có (biến thể) | Small multiples cùng thang, ô tổng màu đậm ([Social media](https://www.chartosaur.com/blog/social-use-small-multiples)) | T05 |
| 4 | Show the pitch: chấm vị trí trên sân | Một phần | Bố cục sân, đấu trường hợp với dữ liệu thể thao; dạng hình tượng dành cho công chúng ([Shape](https://www.chartosaur.com/blog/charts-that-take-the-shape-of-the-data)) | Q05 |
| 5 | Show the people: lưới 10×10, "1 trên 100" | Một phần | Waffle thay cho pie ([Waffling](https://www.chartosaur.com/blog/waffling-ai-citations)) | P05 |
| 6 | Show the shortfall: vùng hụt so với kế hoạch | Không | Dashboard phải hiện rõ mục tiêu ([Dashboards](https://www.chartosaur.com/blog/dashboards-dal-framework)) | T06 |
| 7 | Show the recovery: vùng sụt + số ngày hồi phục | Không | Không có | T07 |
| 8 | Show the point: Likert phân kỳ quanh trục giữa | Có (biến thể) | Cột neo giữa ([Social Trust](https://www.chartosaur.com/blog/social-trust-anchored-bar)); tách "không biết" ra ngoài thang ([Likert](https://www.chartosaur.com/blog/likert-scale-responses)) | P03 |
| 9 | Show the difference: tô vùng giữa hai đường | Không | Bài về làm mượt có xét hai đường cắt nhau nhưng không tô vùng ([Smoothing](https://www.chartosaur.com/blog/clean-striking-chart-smoothing-slip)) | T08 |
| 10 | Show its confidence: dải tin cậy lồng nhau | Không | Không có | T09 |
| 11 | Show the point: target nét đứt, tô màu cột vượt | Một phần | Tô màu nhóm cần chú ý, để xám phần còn lại ([Look Beyond](https://www.chartosaur.com/blog/look-beyond-the-bar-chart)); chỉ dùng màu cho cảnh báo ([Dashboards](https://www.chartosaur.com/blog/dashboards-dal-framework)) | S02 |
| 12 | Show the point: phần vượt/hụt kèm nhãn +/− | Một phần | Tô màu trên/dưới chuẩn che mất độ lớn chênh lệch ([Redfin](https://www.chartosaur.com/blog/redfin-best-time-to-buy-a-home)) | S03 |
| 13 | Show the span: dumbbell | Có | Dumbbell của The Economist ([Two Charts](https://www.chartosaur.com/blog/two-charts-blood-lead-learning)) | S05 |
| 14 | Show the reason: dải dọc + nguyên nhân | Một phần | Chú thích ngắn về lý do con số quan trọng ([Dashboards](https://www.chartosaur.com/blog/dashboards-dal-framework)); sự cố mất dữ liệu đo ([Reacting](https://www.chartosaur.com/blog/reacting-before-reading)) | A05 |
| 15 | Show the seasons: chồng các năm lên một trục | Một phần (chỉ lời văn) | So với cùng kỳ năm trước ([Reacting](https://www.chartosaur.com/blog/reacting-before-reading)) | T10 |
| 16 | Show the meaning: đặt tên 4 góc phần tư | Có | Nhãn góc phần tư trên bubble chart ([Bubble](https://www.chartosaur.com/blog/app-addictiveness-stickiness)) | Q01 |
| 17 | Show the totals: biên tổng trên và phải | Có | Biên tổng cho heatmap ([Heatmap](https://www.chartosaur.com/blog/heatmap-marginal-plots)) | H01 |

Hai ảnh cho thấy Chartosaur có hai cách chữa khác nhau cho cùng một lỗi "spaghetti". Blog tô vài đường trọng tâm và để xám phần còn lại. Ảnh 1 bỏ hẳn danh tính từng đường, chỉ giữ lại tâm và biên độ. Hai cách này không mâu thuẫn mà trả lời hai câu hỏi khác nhau. Skill cần một luật chọn giữa chúng (xem T01, T02, T05).

## Mười hai rule chung áp cho mọi chart trên dashboard

Mỗi rule có 5 trường: **Tình huống**, **Cách vẽ**, **Tránh**, **Ngân hàng** và **ECharts**. Trường Ngân hàng luôn là suy luận vì Chartosaur không có ví dụ ngân hàng. Mã rule (G, T, S, P, Q, D, H, B, A) để skill tham chiếu chéo.

#### G01. Tiêu đề là kết luận bảo vệ được; phụ đề ghi thước đo, đơn vị, kỳ và phạm vi
**Nguồn:** [Blog] ([WaPo](https://www.chartosaur.com/blog/washington-post-music-nostalgia-chart), [Same Data](https://www.chartosaur.com/blog/same-data-different-story), [Two Charts](https://www.chartosaur.com/blog/two-charts-blood-lead-learning)).

**Tình huống:** mọi chart định hướng trên dashboard điều hành.

**Cách vẽ:**
- Tiêu đề là một câu khẳng định, đọc xong người xem biết nên rút ra điều gì.
- Phụ đề ghi đang đo cái gì so với cái gì, để người xem tự kiểm chứng được.
- Trước khi chốt tiêu đề, viết thử câu ngược lại. Nếu câu ngược cũng đứng được thì tiêu đề mới là một lựa chọn, chưa phải kết luận.
- Chất vấn lý do cửa sổ thời gian bắt đầu và kết thúc ở đúng chỗ đó.

**Tránh:**
- Tiêu đề nói vượt quá con số. Mọi số đều đúng mà tiêu đề vẫn có thể gây hiểu lầm.
- Cắt cửa sổ thời gian cho khớp câu chuyện.
- Dùng tiêu đề mô tả ("Lợi nhuận theo tháng") cho chart định hướng.

**Ngân hàng:**
- Ví dụ tiêu đề (số minh hoạ): "PBT thẻ tín dụng tăng 12% so với cùng kỳ nhưng hụt 8% kế hoạch lũy kế".
- Ví dụ phụ đề: "Lợi nhuận trước thuế · tỷ đồng · T1–T11/2026 · toàn hàng".
- Skill phải kiểm tra con số trong tiêu đề tính được từ chính dữ liệu đang vẽ, trong đúng cửa sổ đã ghi.

**ECharts:** `title.text`/`subtext` †. Nên đặt tiêu đề bằng HTML ngoài canvas để tiếng Việt xuống dòng tự nhiên.

#### G02. Mỗi chart một nhiệm vụ: định hướng hoặc tra cứu
**Nguồn:** [Blog] ([Two Charts](https://www.chartosaur.com/blog/two-charts-blood-lead-learning), [Bubble](https://www.chartosaur.com/blog/app-addictiveness-stickiness)).

**Tình huống:** cùng một bộ dữ liệu phục vụ cả lãnh đạo, cần nhìn ra chiều hướng, và chuyên viên, cần tra giá trị.

**Cách vẽ:**
- Chart định hướng: lược bớt chi tiết, tiêu đề kết luận, cách mã hoá giống nhau ở mọi dòng.
- Chart tra cứu: có giá trị chính xác, tiêu đề mô tả, ghi chú phương pháp.
- Tác giả xếp bubble chart nhiều lớp mã hoá vào nhóm chart khám phá.

**Tránh:** ép một chart làm cả hai việc. Kết quả thường là chart không ai dùng.

**Ngân hàng:**
- Trang chính chỉ chứa chart định hướng.
- Bảng chi tiết và ghi chú phương pháp phân bổ P&L (khoá phân bổ, FTP) để ở tab drill-down hoặc phụ lục.

**ECharts:** giá trị chính xác đưa vào tooltip †. Bảng tra cứu làm bằng HTML `<table>`, không vẽ trong canvas.

#### G03. Nền xám, một màu nhấn; làm mờ dữ liệu bối cảnh nhưng không làm mờ chữ
**Nguồn:**
- [Blog] ([NYT](https://www.chartosaur.com/blog/nyt-birth-rate-chart-visual-hierarchy-done-right), [Look Beyond](https://www.chartosaur.com/blog/look-beyond-the-bar-chart), [WaPo](https://www.chartosaur.com/blog/washington-post-music-nostalgia-chart), [Bubble](https://www.chartosaur.com/blog/app-addictiveness-stickiness), [Dashboards](https://www.chartosaur.com/blog/dashboards-dal-framework)).
- Ảnh Chartosaur người dùng cung cấp (Ảnh 3, 11, 15, 17).

**Tình huống:** mọi chart có từ hai nhóm hoặc hai chuỗi trở lên.

**Cách vẽ:**
- Chỉ tô màu đối tượng mà tiêu đề nhắc tới. Phần còn lại để xám làm bối cảnh.
- Mắt tách vùng màu khỏi vùng xám trước khi kịp đọc chữ.
- Điểm dữ liệu thô để mờ, nằm dưới một đường xu hướng đậm.
- Màu dành cho thông tin quan trọng hoặc cảnh báo.

**Tránh:**
- Nhấn mạnh mà không giải thích. Một đường xám bị vẽ dày bất thường từng khiến chính tác giả bối rối.
- Chọn chuỗi để tô theo thiên kiến.
- Làm mờ chữ giải thích. Tác giả chê nhãn góc phần tư nhạt đến mức không ai thấy.
- Quy tắc nhất quán từ hai bài: làm mờ dữ liệu, không làm mờ chữ.

**Ngân hàng:** độ mờ khoảng 30–40% cho dữ liệu bối cảnh là đề xuất, không phải con số của Chartosaur.

**ECharts:** `itemStyle.color` theo từng điểm †, `itemStyle.opacity` †, `lineStyle.width` †.

#### G04. Gắn nhãn trực tiếp; nếu buộc có chú giải thì đặt trước dữ liệu
**Nguồn:**
- [Blog] ([NYT](https://www.chartosaur.com/blog/nyt-birth-rate-chart-visual-hierarchy-done-right), [Redfin](https://www.chartosaur.com/blog/redfin-best-time-to-buy-a-home), [Mental health](https://www.chartosaur.com/blog/mental-health-age-of-onset), [Bubble](https://www.chartosaur.com/blog/app-addictiveness-stickiness)).
- Ảnh Chartosaur người dùng cung cấp (Ảnh 1, 15).

**Tình huống:** chart có từ hai chuỗi trở lên.

**Cách vẽ:**
- Đặt nhãn ngay ở đầu hoặc cuối đường. Cách này còn giúp người mù màu đọc được chart.
- Nếu buộc có chú giải, đặt ngay dưới tiêu đề hoặc trong ô trên-trái, nơi mắt bắt đầu đọc.
- Chú giải cho các lớp mã hoá phụ (viền, kích thước) phải nằm trên chart, không giấu ở chú thích cuối trang.

**Tránh:** legend tách rời khiến mắt phải đi qua đi lại; nhãn chồng lên nhau.

**Ngân hàng:** nhãn cuối đường ghi tên kèm giá trị kỳ cuối, ví dụ "Thẻ TD · 1.234 tỷ".

**ECharts:**
- `endLabel` (KC).
- `labelLayout.moveOverlap: 'shiftY'` và `hideOverlap` (KC).
- `legend.show: false` †.
- Nới `grid.right` khoảng 100–140 px để chứa nhãn †.

#### G05. Trục và phép so sánh phải trung thực
**Nguồn:** [Blog] ([Misleading](https://www.chartosaur.com/blog/misleading-news-charts-case-studies), [AI chart sin](https://www.chartosaur.com/blog/another-ai-model-another-chart-sin), [Same Data](https://www.chartosaur.com/blog/same-data-different-story)).

**Tình huống:** mọi phép so sánh độ lớn.

**Cách vẽ:**
- Cột bắt đầu từ 0.
- Đường lưới cách đều và khớp với nhãn trục.
- Chỉ so các kết quả cùng điều kiện, cùng cửa sổ.
- Xem cửa sổ dài hơn trước khi tin một câu chuyện ngắn hạn.

**Tránh (các case trên blog):**
- Trục 80,2–81,8 triệu tấn khiến mức tăng khoảng 1,1% trông như bùng nổ.
- 8 đường lưới đặt không đều trên trục 0–70 thổi phồng khoảng cách.
- So hai điểm benchmark chạy ở hai thiết lập khác nhau.
- Cột mới cao gần gấp đôi cột cũ trong khi mức cải thiện thật chỉ 8,6%.

Blog không nói khi nào trục không bắt đầu từ 0 là chấp nhận được.

**Ngân hàng:**
- Cột P&L (tỷ đồng) luôn bắt đầu từ 0.
- Biến động nhỏ của tỷ lệ (NIM, biên lợi nhuận, tỷ lệ kích hoạt) vẽ bằng chấm hoặc đường, hoặc in thẳng mức chênh.
- Không so kỳ dài khác nhau, hay P&L tính theo hai khoá phân bổ, khi chưa có ghi chú.

**ECharts:**
- `yAxis.min: 0` cho chart cột †.
- Để ECharts tự tính `interval`, lưới sẽ đều †.
- Trục gãy của ECharts 6 (KC) dùng được cho ngoại lai, với điều kiện chỗ gãy hiện rõ.

#### G06. Không dùng hai trục tung
**Nguồn:** [Blog] ([Misleading](https://www.chartosaur.com/blog/misleading-news-charts-case-studies)).

**Tình huống:** muốn đặt hai đại lượng lên cùng một chart để "thấy tương quan".

**Cách vẽ:**
- Cùng đơn vị thì dùng một trục chung.
- Khác đơn vị thì có ba cách: hai panel xếp dọc dùng chung trục x; quy cả hai về chỉ số 100 trên một trục; hoặc vẽ scatter (Q02).

**Tránh:** case trên blog là chart chi tiêu quân sự đặt Mỹ trên trục 400–1.000 tỷ USD còn các nước khác trên trục 0–300 tỷ USD. Đường của Mỹ trông ngang hàng các nước khác dù thực tế cao gấp 3–4 lần. Người chọn hai thang đo quyết định người xem thấy quan hệ gì.

**Ngân hàng:**
- Không đặt doanh số chi tiêu (tỷ đồng) với số thẻ hoạt động, hay lợi nhuận với khối lượng, trên hai trục.
- Ngoại lệ có kiểm soát là Pareto: in % lũy kế thành nhãn thay vì mở trục thứ hai.

**ECharts:** mỗi `grid` chỉ có một `yAxis`. Hai panel thì dùng hai `grid` cùng dữ liệu trục x †.

#### G07. Không 3D, không chart hình tượng hay hoạt ảnh trong dashboard ra quyết định
**Nguồn:** [Blog] ([3D blocks](https://www.chartosaur.com/blog/3d-blocks-to-scatter-voronoi), [Fragging](https://www.chartosaur.com/blog/fragging-beautiful-3d-look-cs2), [Shape](https://www.chartosaur.com/blog/charts-that-take-the-shape-of-the-data), [Citi Bike](https://www.chartosaur.com/blog/citibike-viz-time-lapse)).

**Tình huống:** muốn chart "bắt mắt".

**Cách vẽ:**
- Dùng vị trí trên mặt phẳng 2D (cột, scatter) thay cho khối 3D.
- Chỉ dùng dạng hình tượng khi chính bố cục giải thích con số.
- 3D và hoạt ảnh chỉ để thu hút, không để ra quyết định.

**Tránh:**
- Khối 3D khiến người xem so thể tích thay vì chiều cao. Trong ví dụ trên blog, khối của Ấn Độ cao nhưng mỏng, khối của Canada thấp nhưng rộng, nên Canada trông lớn hơn dù GDP thấp hơn.
- Tác giả cho rằng dạng hình tượng hợp với công chúng hơn là với lãnh đạo cần hiểu nhanh.

**Ngân hàng:**
- Không dùng cột hình thẻ, chồng đồng xu hay pie 3D.
- Ảnh 4 (Show the pitch) và Ảnh 5 (Show the people) chỉ dùng có điều kiện (Q05, P05).

**ECharts:**
- Không dùng echarts-gl.
- Bản tĩnh tắt hoạt ảnh trang trí bằng `animation: false` †.

#### G08. Mỗi màu chỉ mang một nghĩa trên toàn dashboard
**Nguồn:** [Blog] ([Two panel](https://www.chartosaur.com/blog/two-panel-chart-design-color-choices), [Mental health](https://www.chartosaur.com/blog/mental-health-age-of-onset), [Spain](https://www.chartosaur.com/blog/spain-fiscal-profiles-by-age)).

**Tình huống:** dashboard nhiều panel với nhiều chiều phân loại.

**Cách vẽ:**
- Hai chỗ chỉ dùng chung màu khi cùng một danh mục.
- Panel theo chiều phân loại khác thì dùng bảng màu khác. Nếu bắt buộc dùng chung bảng màu thì tách thành hai hình riêng.
- Mỗi nhóm một màu, dùng cho cả tiêu đề, viền và đường.
- Dùng họ màu để thể hiện chiều hướng, sắc độ trong họ để thể hiện danh mục con.

**Tránh:**
- Trong hình của IEA, màu đỏ là xe động cơ đốt trong ở panel trái nhưng là Trung Quốc ở panel phải. Mắt tự nối hai khối đỏ với nhau dù chú giải ghi đúng.
- Dùng lại màu sản phẩm cho vùng hoặc kênh.

**Ngân hàng:**
- Mỗi sản phẩm một màu cố định: thẻ tín dụng, thẻ ghi nợ, vay tín chấp.
- Kế hoạch luôn là nét đứt màu xám.
- Đỏ chỉ dành cho kết quả bất lợi.
- Quy ước "xanh tăng, đỏ giảm" của bảng điện chứng khoán Việt Nam là kiến thức chung, chưa có nguồn trong đợt nghiên cứu. Cần đối chiếu với chuẩn màu nội bộ.

**ECharts:**
- Dùng chung một object `COLOR` cho mọi chart.
- ECharts 6 đã đổi theme mặc định (KC), nên luôn khai báo `color` tường minh.

#### G09. Small multiples phải dùng chung thang đo
**Nguồn:** [Blog] ([Social media](https://www.chartosaur.com/blog/social-use-small-multiples), [Mental health](https://www.chartosaur.com/blog/mental-health-age-of-onset), [Redfin](https://www.chartosaur.com/blog/redfin-best-time-to-buy-a-home)).

**Tình huống:** nhiều ô nhỏ, mỗi ô một chuỗi hoặc một nhóm.

**Cách vẽ:** mọi ô dùng cùng min/max trục, để hai độ dốc bằng nhau nghĩa là hai mức thay đổi bằng nhau.

**Tránh:** để mỗi ô tự co giãn trục. Chart của Redfin bị phê vì hai panel dùng thang khác nhau (khoảng 0,6–1,2 và 0,0–2,0), làm panel dưới trông kịch tính hơn thực tế.

**Ngân hàng:** khi các sản phẩm chênh nhau hàng chục lần về quy mô, đừng bỏ thang chung. Hãy đổi sang chỉ số trên đơn vị (trên mỗi thẻ hoạt động, % dư nợ) hoặc quy về chỉ số 100.

**ECharts:** tính min/max toàn cục trong JS rồi gán cùng `yAxis.min/max` cho mọi `grid` †.

#### G10. Giữ thứ tự có nghĩa; tiêu chí sắp xếp phải khớp thông điệp
**Nguồn:** [Blog] ([Heatmap](https://www.chartosaur.com/blog/heatmap-marginal-plots), [Likert](https://www.chartosaur.com/blog/likert-scale-responses), [Look Beyond](https://www.chartosaur.com/blog/look-beyond-the-bar-chart)).

**Tình huống:** chart có trục danh mục cần sắp xếp.

**Cách vẽ:**
- Giữ thứ tự thời gian, thứ tự nhóm và thứ tự thang đo. Chỉ sắp xếp bên trong từng nhóm.
- Chính tác giả từng băn khoăn lẽ ra nên sắp theo % thay vì theo số lượng. Bài học: tiêu chí sắp xếp chính là đại lượng mà tiêu đề nói tới.

**Tránh:** sắp xếp các cột thời gian theo giá trị.

**Ngân hàng:**
- Tháng theo thứ tự thời gian; sản phẩm theo nhóm (thẻ tín dụng, thẻ ghi nợ, vay tín chấp).
- Xếp hạng chi nhánh theo tỷ lệ khi thông điệp nói về mức độ phổ biến, theo số tuyệt đối khi thông điệp nói về quy mô.

**ECharts:** sắp xếp trong JS trước khi gọi `setOption`, hoặc dùng `dataset.transform` kiểu `sort` †.

#### G11. Thêm mốc tóm tắt cho chart dày đặc
**Nguồn:**
- [Blog] ([Look Beyond](https://www.chartosaur.com/blog/look-beyond-the-bar-chart), [Mental health](https://www.chartosaur.com/blog/mental-health-age-of-onset), [Heatmap](https://www.chartosaur.com/blog/heatmap-marginal-plots), [Spain](https://www.chartosaur.com/blog/spain-fiscal-profiles-by-age), [WaPo](https://www.chartosaur.com/blog/washington-post-music-nostalgia-chart)).
- Ảnh Chartosaur người dùng cung cấp (Ảnh 1, 6, 17).

**Tình huống:** chart có nhiều điểm, nhiều ô hoặc nhiều thành phần.

**Cách vẽ:** chọn mốc theo loại chart:
- Phân phối: median.
- Đường mật độ: đỉnh và median.
- Heatmap: tổng ở biên.
- Cột chồng hai chiều: đường net.
- Scatter: trung bình trượt.

**Tránh:** bắt người xem tự cộng trừ.

**Ngân hàng:** mỗi chart dày đặc có ít nhất một mốc, ví dụ median chi tiêu mỗi thẻ, tổng tháng, PBT net hay đường kế hoạch.

**ECharts:** `markLine` kiểu `median`/`average` †, `markPoint` kiểu `max`/`min` †, hoặc thêm một series phụ tính sẵn.

#### G12. Dashboard gọn, có bối cảnh, theo luồng công việc; chi tiết hiện khi cần
**Nguồn:** [Blog] ([Dashboards](https://www.chartosaur.com/blog/dashboards-dal-framework), [NBC](https://www.chartosaur.com/blog/us-grocery-price-tracker), [3D blocks](https://www.chartosaur.com/blog/3d-blocks-to-scatter-voronoi)).

**Tình huống:** thiết kế cả trang dashboard.

**Cách vẽ:**
- Bỏ viền, trang trí và nhãn thừa; dùng khoảng trắng để dẫn mắt.
- KPI cấp cao đặt trước, chi tiết đặt sau.
- Nhóm nội dung theo cách người dùng làm việc, không theo nguồn dữ liệu.
- So mỗi chỉ số với lịch sử, với ngành hoặc đối thủ, và với mục tiêu. Thêm chú thích ngắn vì sao con số quan trọng.
- Giá trị chính xác hiện khi rê chuột; trục hiện khi cần; tooltip thay cho hàng chục nhãn chồng nhau.

**Checklist trước khi phát hành:**
- Thông tin chính có rõ ngay không?
- Mỗi phần tử có dẫn tới hành động không?
- Đã đủ bối cảnh chưa?
- Bố cục có dễ hiểu không?
- Trang có gọn và tập trung không?

**Tránh:** màu ồn ào, nội dung trùng lặp, con số thiếu bối cảnh, mỗi trang một phong cách.

**Ngân hàng:**
- Chia tab theo vùng quyết định (Thẻ tín dụng, Thẻ ghi nợ, Vay tín chấp, Kênh), không theo bảng nguồn.
- Hàng đầu là KPI so với kế hoạch và so với cùng kỳ.

**ECharts:** `tooltip.trigger: 'axis'` †; `axisPointer.link` để đồng bộ nhiều grid †.

## Bốn mươi lăm rule theo tám nhóm chart

### Thời gian: sáu kỹ thuật cần nhất chỉ có trong ảnh

Nhóm thời gian là nơi hai nguồn bổ sung cho nhau rõ nhất. Blog cung cấp kỷ luật: không làm mượt, cửa sổ trung thực, đánh dấu kỳ thiếu dữ liệu. Ảnh cung cấp kỹ thuật: dải biên độ, vùng hụt, vùng sụt, dải tin cậy. Khi có quá nhiều đường, skill cần một luật chọn. Blog không so sánh ba cách này; luật dưới đây là suy luận:

| Câu chuyện của chart | Rule áp dụng |
|---|---|
| Xoay quanh vài chuỗi cụ thể | T01 |
| Hình dạng riêng của từng chuỗi đều quan trọng, hoặc các đường chồng nhau quá dày | T05 |
| Chỉ cần tâm và biên độ của cả nhóm | T02 |

#### T01. Tô vài đường, để xám phần còn lại
**Nguồn:** [Blog] ([NYT](https://www.chartosaur.com/blog/nyt-birth-rate-chart-visual-hierarchy-done-right)).

**Tình huống:** có từ 5 chuỗi trở lên, nhưng câu chuyện chỉ xoay quanh 1–3 chuỗi.

**Cách vẽ:**
- Chuỗi trọng tâm có màu và nét dày hơn; chuỗi còn lại xám, mảnh.
- Nhãn đặt ngay trên đường.
- Ví dụ trên blog: chart của NYT có hơn 15 vùng nhưng chỉ tô màu 6 nước.

**Tránh:**
- Nhấn mạnh mà không giải thích.
- Chọn chuỗi để tô theo thiên kiến.

**Ngân hàng:**
- Đường vintage DPD30+ theo tháng giải ngân vay tín chấp: tô 2–3 cohort mới nhất và cohort đang xem xét.
- NPL theo chi nhánh: chỉ tô các chi nhánh ngoại lai.

**ECharts:**
- Chuỗi nền: `lineStyle` xám, `width: 1` †; `showSymbol: false` (KC).
- Chuỗi chính: `width` 2,5–3 †.
- `endLabel` (KC); `emphasis.focus: 'series'` †.

#### T02. Show the range: đường median và dải min–max
**Nguồn:** ảnh Chartosaur người dùng cung cấp (Ảnh 1). Blog không có bài tương ứng.

**Tình huống:** hàng chục chuỗi cùng loại, danh tính từng chuỗi không quan trọng.

**Cách vẽ:**
- Một đường median đậm.
- Một dải min–max tô nhạt.
- Nhãn max, median, min đặt ở mép phải.

**Tránh:**
- Dùng khi có một chuỗi là nhân vật chính. Trường hợp đó chuyển sang T01.
- Để một ngoại lai kéo dãn dải. Khi đó dùng P10–P90 và ghi rõ trên chart (ngoài Chartosaur).
- Để người xem nhầm dải này với dải tin cậy (T09). Ghi chú rõ đây là biên độ.

**Ngân hàng:**
- Chi tiêu bình quân mỗi thẻ của hơn 50 chi nhánh.
- Đường doanh số theo ngày trong tháng của 12 tháng trước, dùng làm "vùng bình thường" để đánh giá tháng hiện tại (phục vụ phép kiểm "nhiễu" trong checklist).

**ECharts:**
- Hai series cùng `stack` (KC): series dưới là min với `areaStyle` có opacity 0 †; series trên là (max − min) với `areaStyle` nhạt †.
- Median vẽ bằng một series line đậm; nhãn dùng `endLabel` (KC).

#### T03. Show the time: đặt điểm theo ngày thật
**Nguồn:** ảnh Chartosaur người dùng cung cấp (Ảnh 2). Rule blog gần nhất: dữ liệu là các phép đo rời rạc ([Smoothing](https://www.chartosaur.com/blog/clean-striking-chart-smoothing-slip)).

**Tình huống:** các quan sát cách nhau không đều, như sự kiện, ngày đổi giá, tháng thiếu dữ liệu.

**Cách vẽ:** dùng trục thời gian liên tục, để khoảng cách giữa các điểm phản ánh đúng khoảng thời gian thật.

**Tránh:**
- Dùng trục danh mục: mọi điểm bị dàn đều, làm méo nhịp thời gian.
- Nối đường qua khoảng trống, tức là tự bịa ra giá trị.

**Ngân hàng:** các lần điều chỉnh lãi suất hoặc phí thẻ, ngày chạy chiến dịch, số liệu chỉ có ở ngày làm việc (không có cuối tuần, kỳ nghỉ Tết).

**ECharts:** `xAxis.type: 'time'` với dữ liệu dạng `[ngày, giá trị]` †; `connectNulls: false` (KC); `showSymbol: true` (KC).

#### T04. Không làm mượt dữ liệu rời rạc
**Nguồn:** [Blog] ([Smoothing](https://www.chartosaur.com/blog/clean-striking-chart-smoothing-slip)).

**Tình huống:** chuỗi theo tháng hoặc theo quý.

**Cách vẽ:** nối các điểm bằng đoạn thẳng. Đại lượng thay đổi theo bậc (biểu phí, lãi suất, chính sách hạn mức) thì vẽ đường bậc thang.

**Tránh:** đường cong mượt, vì nó ngụ ý dữ liệu chảy liên tục và có thể gợi ra những biến động chưa từng xảy ra.

**Ngân hàng:** P&L tháng, tỷ lệ NPL, dữ liệu quý.

**ECharts:** `smooth: false` † (nhiều khả năng là mặc định); `step: 'end'` (KC).

#### T05. Show each trend: small multiples
**Nguồn:**
- Ảnh Chartosaur người dùng cung cấp (Ảnh 3).
- [Blog] ([Social media](https://www.chartosaur.com/blog/social-use-small-multiples), [Mental health](https://www.chartosaur.com/blog/mental-health-age-of-onset)).

**Tình huống:** 3–8 chuỗi rối vào nhau, mà hình dạng riêng của từng chuỗi đều đáng xem.

**Cách vẽ:** hai biến thể, đều dùng chung thang ở mọi ô:
- Ảnh 3: mỗi ô tô màu một chuỗi, các chuỗi còn lại để xám làm nền ngay trong ô đó.
- Blog: các ô thành phần màu nhạt, cộng một ô tổng màu đậm để đọc trước.

**Tránh:** mỗi ô một thang (G09); chia quá nhiều ô.

**Ngân hàng:** PBT tháng theo sản phẩm, đặt ô "Toàn danh mục" màu đậm ở vị trí đầu tiên.

**ECharts:**
- Mảng `grid`, `xAxis`, `yAxis` liên kết bằng `gridIndex` †.
- Mỗi ô vẽ mọi chuỗi màu xám cộng một chuỗi có màu.
- Cùng `min/max` cho mọi ô.

#### T06. Show the shortfall: tô phần hụt so với kế hoạch
**Nguồn:** ảnh Chartosaur người dùng cung cấp (Ảnh 6). Rule blog gần nhất: mục tiêu phải hiện rõ ([Dashboards](https://www.chartosaur.com/blog/dashboards-dal-framework)).

**Tình huống:** theo dõi thực tế so với kế hoạch qua thời gian.

**Cách vẽ:**
- Kế hoạch là nét đứt màu xám; thực tế là nét liền.
- Tô vùng giữa hai đường ở những chỗ thực tế thấp hơn kế hoạch.
- Mũi tên và nhãn mức hụt đặt ở kỳ cuối.

**Tránh:**
- So số lũy kế với kế hoạch cả năm. Kế hoạch phải được phân bổ theo tháng.
- Kỳ chưa đủ dữ liệu tạo ra phần hụt giả (xem T12).
- Chỉ ghi % mà không ghi số tỷ đồng.

**Ngân hàng:** PBT lũy kế từ đầu năm so với kế hoạch lũy kế; số thẻ phát hành mới; giải ngân vay tín chấp. Nhãn mẫu (số minh hoạ): "−12 tỷ (−8%) so với KH".

**ECharts:**
- Kế hoạch: `lineStyle.type: 'dashed'` †.
- Vùng hụt: một series `min(TT, KH)` trong suốt, cộng một series `max(KH − TT, 0)` có `areaStyle` đỏ nhạt, hai series cùng `stack` (KC).
- Tắt tooltip của các series phụ †.

#### T07. Show the recovery: vùng sụt dưới đỉnh cũ và thời gian hồi phục
**Nguồn:** ảnh Chartosaur người dùng cung cấp (Ảnh 7). Blog không có bài tương ứng.

**Tình huống:** chuỗi có các cú sụt, và câu hỏi là mất bao lâu để quay lại đỉnh cũ.

**Cách vẽ:**
- Vẽ đường đỉnh lũy kế (running max) bằng nét đứt.
- Tô vùng giữa đường đỉnh và đường thực tế ở những chỗ thực tế thấp hơn.
- Ghi số ngày hồi phục trên từng vùng.

**Tránh:**
- Áp dụng cho chuỗi có mùa vụ mạnh khi chưa khử mùa vụ. Nếu không, mọi tháng sau Tết đều thành "cú sụt".
- Đếm ngày không nhất quán: lúc theo ngày lịch, lúc theo ngày làm việc.
- Bỏ trống vùng chưa hồi phục. Phải ghi rõ "chưa hồi phục sau N ngày".

**Ngân hàng:** doanh số chi tiêu thẻ sau sự cố hệ thống hoặc sau chuyển đổi danh mục thẻ; dư nợ sau một đợt siết tín dụng.

**ECharts:**
- Tính running max trong JS.
- Vùng sụt: series thực tế trong suốt, cộng series (đỉnh − thực tế) có `areaStyle`, hai series cùng `stack` (KC).
- Nhãn số ngày: `markPoint` †.

#### T08. Show the difference: tô vùng giữa hai đường, màu theo bên đang dẫn
**Nguồn:** ảnh Chartosaur người dùng cung cấp (Ảnh 9). Blog có bàn một chart hai đường cắt nhau nhưng không tô vùng ([Smoothing](https://www.chartosaur.com/blog/clean-striking-chart-smoothing-slip)).

**Tình huống:** hai đường cắt nhau, và câu hỏi là bên nào đang dẫn, dẫn bao nhiêu.

**Cách vẽ:** tô vùng giữa hai đường; màu của vùng đổi theo đường đang nằm trên.

**Tránh:**
- Tô vùng chỉ dựa trên các điểm dữ liệu. Khi hai đường cắt nhau giữa hai kỳ, màu sẽ sai. Cần chèn thêm điểm giao nội suy.
- Dùng màu trùng với màu sản phẩm (G08).

**Ngân hàng:** thu nhập so với chi phí; số thẻ mở mới so với số thẻ đóng; chi tiêu của ngân hàng so với thị trường (cùng quy về chỉ số 100).

**ECharts:**
- Mỗi chiều chênh lệch một cặp series cùng `stack` (KC): series nền trong suốt cộng phần chênh có màu.
- Điểm giao chèn vào giữa hai kỳ cần trục `time` hoặc `value` †.

#### T09. Show its confidence: dự báo đi kèm dải tin cậy
**Nguồn:** ảnh Chartosaur người dùng cung cấp (Ảnh 10). Blog không có bài tương ứng.

**Tình huống:** đường dự báo nối tiếp số liệu thực tế.

**Cách vẽ:**
- Dự báo vẽ nét đứt, nối liền từ điểm thực tế cuối cùng.
- Hai dải tin cậy lồng nhau: dải trong đậm, dải ngoài nhạt.

**Tránh:**
- Dự báo không có dải, tạo cảm giác chính xác giả.
- Không ghi mức tin cậy. Ảnh không nói dùng mức nào, nên skill phải tự quy định, ví dụ 80% và 95% (ngoài Chartosaur).
- Không có ranh giới rõ giữa thực tế và dự báo.

**Ngân hàng:** dự báo PBT cả năm, dư nợ vay tín chấp cuối năm.

**ECharts:**
- Mỗi dải gồm một series cận dưới trong suốt và một series (cận trên − cận dưới) có `areaStyle`, cùng `stack` (KC).
- `markLine` tại kỳ thực tế cuối †.

#### T10. Show the seasons: chồng các năm lên một trục trong năm
**Nguồn:**
- Ảnh Chartosaur người dùng cung cấp (Ảnh 15).
- [Blog] chỉ có lời văn: hãy so với cùng kỳ năm trước, đừng so với mùa liền kề ([Reacting](https://www.chartosaur.com/blog/reacting-before-reading)).

**Tình huống:** chuỗi nhiều năm vẽ nối liền, khó so sánh cùng kỳ.

**Cách vẽ:**
- Đặt các năm lên cùng một trục từ đầu đến cuối năm.
- Chỉ tô màu năm gốc và năm hiện tại; các năm khác để xám.
- Nhãn năm đặt trực tiếp ở cuối đường.

**Tránh:** so tháng này với tháng trước khi chuỗi có mùa vụ.

**Ngân hàng:**
- Tết âm lịch rơi vào ngày dương lịch khác nhau mỗi năm. Nên dựng trục theo số ngày hoặc số tuần tính từ mùng 1 Tết, hoặc gộp tháng 1 và tháng 2.
- Các tháng cũng chênh nhau về số ngày làm việc.

**ECharts:** mỗi năm một series; `endLabel` hiện tên năm (KC); `markLine` đánh dấu mốc Tết †.

#### T11. Cửa sổ thời gian trung thực và phép thử tiêu đề ngược
**Nguồn:** [Blog] ([Same Data](https://www.chartosaur.com/blog/same-data-different-story), [Misleading](https://www.chartosaur.com/blog/misleading-news-charts-case-studies)).

**Tình huống:** chọn khoảng thời gian để hiển thị.

**Cách vẽ:**
- Ghi cửa sổ thời gian trong phụ đề.
- Xem cửa sổ dài trước, rồi so nhiều khoảng khác nhau.

**Tránh:**
- Cùng một chuỗi giá có thể kể ba câu chuyện tuỳ điểm bắt đầu: suy giảm kéo dài, phục hồi tạm thời, hoặc tăng trưởng đều.
- Chart "trái đất đã ngừng ấm lên" bắt đầu ngay cạnh đỉnh El Niño cuối thập niên 1990.

**Ngân hàng:**
- Bắt đầu chuỗi NPL ngay sau đỉnh Tết, hay chuỗi lợi nhuận từ đáy, là cách chế tạo ra "sự cải thiện".
- Cửa sổ mặc định đề xuất: 24–36 tháng gần nhất, kèm lũy kế từ đầu năm so với cùng kỳ.

**ECharts:** nếu dùng `dataZoom` †, mở chart ở cửa sổ mặc định đầy đủ.

#### T12. Đánh dấu kỳ chưa đủ dữ liệu
**Nguồn:** [Blog] ([Reacting](https://www.chartosaur.com/blog/reacting-before-reading)).

**Tình huống:** kỳ cuối của chart vẫn đang chạy.

**Cách vẽ:**
- Kỳ cuối vẽ khác đi (nét đứt hoặc sọc) và gắn nhãn "chưa đủ kỳ".
- Lý do: dữ liệu mới nhất có thể chưa về đủ. Trong ví dụ trên blog, chuyển đổi ghi nhận muộn làm khoảng 48 giờ cuối thấp giả.

**Tránh:** đưa kỳ dở dang vào đường xu hướng.

**Ngân hàng:**
- Giao dịch thẻ ghi sổ sau 1–2 ngày (T+1/T+2).
- Dự phòng và trích trước hạch toán vào cuối tháng.
- Vì vậy tháng đang chạy luôn trông yếu hơn thực tế.

**ECharts:** đoạn cuối tách thành series riêng dùng `lineStyle.type: 'dashed'` †; cột kỳ dở dùng `itemStyle.decal` †.

### So sánh, xếp hạng, so với mục tiêu: in chênh lệch, đừng chỉ tô màu

Blog và ảnh thống nhất ở một điểm. Tô màu vượt/hụt chỉ giúp mắt định hướng. Màu nhị phân che mất độ xa so với chuẩn ([Redfin](https://www.chartosaur.com/blog/redfin-best-time-to-buy-a-home)), nên mọi chart so với mục tiêu phải in chênh lệch có dấu. Ảnh 12 làm đúng điều này với các nhãn +7/+16 và −12/−7.

#### S01. Đặt các giá trị cần so sát nhau trên một trục chung
**Nguồn:** [Blog] ([China solar](https://www.chartosaur.com/blog/china-comparison-tax)).

**Tình huống:** tiêu đề nêu một so sánh trực diện, kiểu "A gấp đôi B".

**Cách vẽ:**
- Mỗi kỳ một cặp cột đứng cạnh nhau, nhãn kỳ đặt giữa cặp.
- Một trục y chung, nhãn giá trị in trên cột.

**Tránh:** đặt hai chuỗi cần so thành hai cụm cách xa nhau. Người đọc phải dò qua khoảng trống và nhớ số; slug của bài gọi cái giá này là "thuế so sánh".

**Ngân hàng:** thực tế so với kế hoạch theo quý; ngân hàng so với thị trường theo năm.

**ECharts:** hai series `bar` trên cùng trục danh mục; `barGap` nhỏ †; `label.position: 'top'` †.

#### S02. Show the point: tô màu cột vượt mục tiêu, phần còn lại để xám
**Nguồn:**
- Ảnh Chartosaur người dùng cung cấp (Ảnh 11).
- Rule blog gần nhất: tô nhóm cần chú ý ([Look Beyond](https://www.chartosaur.com/blog/look-beyond-the-bar-chart)); chỉ dùng màu cho cảnh báo ([Dashboards](https://www.chartosaur.com/blog/dashboards-dal-framework)).

**Tình huống:** nhiều cột cùng so với một mục tiêu chung.

**Cách vẽ:**
- Đường mục tiêu vẽ nét đứt.
- Cột vượt mục tiêu tô màu nhấn; cột dưới mục tiêu để xám.

**Tránh:**
- Tô nhóm không được tiêu đề nhắc tới. Nếu tiêu đề nói về các kênh hụt thì tô kênh hụt (G03).
- Chỉ dùng màu nhị phân. In kèm % đạt kế hoạch.

**Ngân hàng:** PBT theo kênh (chi nhánh, telesales, digital, đối tác/DSA) so với kế hoạch. Nhãn dạng "thực tế · % KH".

**ECharts:** `itemStyle.color` theo điều kiện †; `markLine` tại mức mục tiêu, nét đứt, nhãn "Kế hoạch" †.

#### S03. Show the point: phần vượt và phần hụt có nhãn +/−
**Nguồn:** ảnh Chartosaur người dùng cung cấp (Ảnh 12). Rule blog gần nhất: màu nhị phân che độ lớn chênh lệch ([Redfin](https://www.chartosaur.com/blog/redfin-best-time-to-buy-a-home)).

**Tình huống:** cần thấy mỗi đơn vị vượt hoặc hụt mục tiêu bao nhiêu.

**Cách vẽ:**
- Phần nền màu xám, chạy tới mức mục tiêu hoặc tới mức thực tế nếu thực tế thấp hơn.
- Phần vượt tô xanh kèm nhãn "+7".
- Phần hụt tô đỏ kèm nhãn "−12".

**Tránh:** dùng đỏ hoặc xanh trùng với màu sản phẩm.

**Ngân hàng:** mức đạt kế hoạch lợi nhuận theo sản phẩm hoặc chi nhánh, nhãn ghi tỷ đồng có dấu.

**ECharts:**
- Ba series cùng `stack` (KC): nền `min(TT, KH)`, phần vượt `max(TT − KH, 0)`, phần hụt `max(KH − TT, 0)`.
- Phần hụt nên tô nhạt hoặc chỉ vẽ viền, vì đó là phần còn thiếu, không phải phần đã đạt.
- In giá trị có dấu bằng `label.formatter` †.

#### S04. Cột phân kỳ quanh một đường neo, kèm dòng tóm tắt
**Nguồn:** [Blog] ([Social Trust](https://www.chartosaur.com/blog/social-trust-anchored-bar)).

**Tình huống:** mỗi dòng có hai phía, hoặc có một chênh lệch có dấu.

**Cách vẽ:**
- Đường neo dọc ở giữa: giá trị âm sang trái, giá trị dương sang phải.
- Thêm các dòng tóm tắt (median của nhóm) ở trên cùng.
- Tiêu đề là một câu nêu kết quả.
- Người chỉ đọc tiêu đề và các dòng tóm tắt vẫn nắm được câu chuyện chính.

**Tránh:**
- Tiêu đề cường điệu, dễ khiến người đọc hoài nghi.
- Thêm kiểu cách khi cấu trúc chart đã tự nói đủ.

**Ngân hàng:**
- Chênh lệch so với kế hoạch theo kênh, sắp xếp theo mức chênh, dòng "Toàn hàng" ở trên cùng.
- Tiêu đề mẫu (minh hoạ): "Telesales và DSA chiếm phần lớn mức hụt quý 4".

**ECharts:** `bar` ngang với giá trị có dấu; `markLine` tại `xAxis: 0` †; `axisLabel.rich` để in đậm dòng tóm tắt †.

#### S05. Show the span: dumbbell cho khoảng cách giữa hai giá trị
**Nguồn:**
- Ảnh Chartosaur người dùng cung cấp (Ảnh 13).
- [Blog] ([Two Charts](https://www.chartosaur.com/blog/two-charts-blood-lead-learning)).

**Tình huống:** nhiều dòng, mỗi dòng có cặp trước/sau, kế hoạch/thực tế hoặc năm trước/năm nay.

**Cách vẽ:**
- Hai chấm nối bằng một thanh mảnh, nhãn đặt ở hai đầu.
- Mã hoá giống nhau ở mọi dòng. Bản của The Economist dùng màu nhạt cho giá trị hiện tại và màu đậm cho giá trị mô phỏng; nhờ mọi dòng mã hoá như nhau, sự dịch chuyển chung hiện ra như một hình mẫu.

**Tránh:** dùng dumbbell khi thông điệp là so độ lớn trực diện giữa 2–4 đối tượng. Trường hợp đó dùng cặp cột (S01).

**Ngân hàng:** phí thường niên hoặc lãi suất trước và sau điều chỉnh; tỷ lệ kích hoạt năm trước so với năm nay theo kênh.

**ECharts:**
- Series `custom` với `renderItem` †.
- Hoặc: một series nền trong suốt cộng một thanh mảnh, cùng `stack` (KC), thêm hai series `scatter` † cho hai đầu.
- ECharts 6 có custom series "bar range" (KC).

#### S06. Xếp hạng theo một tỷ số có ý nghĩa
**Nguồn:** [Blog] ([3D blocks](https://www.chartosaur.com/blog/3d-blocks-to-scatter-voronoi)).

**Tình huống:** các đơn vị chênh nhau về quy mô, và câu hỏi là về hiệu quả.

**Cách vẽ:** cột ngang đã sắp xếp của tỷ số, giữ đủ mọi đơn vị trên chart.

**Tránh:** xếp hạng theo tổng thô. Cũng cần ghi trong phụ đề rằng câu hỏi đã chuyển từ quy mô sang hiệu quả.

**Ngân hàng:** lợi nhuận trên mỗi thẻ hoạt động, NII trên mỗi FTE, chi phí trên mỗi thẻ mới.

**ECharts:** `bar` ngang, sắp xếp sẵn trong JS; giá trị tuyệt đối hiện trong tooltip †.

#### S07. So với chuẩn: ghi chữ lên đường tham chiếu, in khoảng cách
**Nguồn:** [Blog] ([Redfin](https://www.chartosaur.com/blog/redfin-best-time-to-buy-a-home)).

**Tình huống:** nhiều đơn vị so với mức trung bình của mạng lưới.

**Cách vẽ:**
- Quy về chỉ số, với 1,0 là trung bình, và ghi chữ "trung bình" ngay trên đường đó.
- Đặt chú giải ngay dưới tiêu đề.
- Dùng mũi tên chỉ chiều tốt và chiều xấu.

**Tránh:** chỉ tô trên/dưới bằng màu nhị phân. Nghĩa của màu còn phụ thuộc vào góc nhìn của người làm chart.

**Ngân hàng:** chi nhánh so với trung bình toàn hàng về tỷ lệ kích hoạt hoặc tỷ lệ nợ quá hạn.

**ECharts:** `markLine` tại `yAxis: 1`, nhãn "Trung bình" †.

#### S08. Mức độ tập trung: nêu tỷ trọng lũy kế; thang log phải có nút chuyển
**Nguồn:** [Blog] ([Journey](https://www.chartosaur.com/blog/visualizing-my-journey)).

**Tình huống:** vài phần tử chiếm phần lớn tổng.

**Cách vẽ:**
- Mở đầu bằng con số tập trung. Ví dụ trên blog: 70% người theo dõi đến từ 5 trong 72 bài đăng.
- Dùng thang log để vài ngoại lai không đè bẹp phần còn lại, kèm nút chuyển về thang tuyến tính.
- Cho người xem tự kéo ngưỡng bằng thanh trượt.

**Tránh:** đặt thang log làm mặc định cho lãnh đạo.

**Ngân hàng:** "Top 5 chi nhánh tạo x% lợi nhuận vay tín chấp".

**ECharts:** dùng `setOption` để đổi `yAxis.type` giữa `'value'` và `'log'` †.

### Cơ cấu và tỷ trọng: không phá thứ tự thang đo, luôn kèm tổng

#### P01. Cột chồng ngang, nhãn % trong đoạn, cột tổng bên phải
**Nguồn:** [Blog] ([Online gambling](https://www.chartosaur.com/blog/online-gambling-casinos-dominate-the-revenue-game), [Waffling](https://www.chartosaur.com/blog/waffling-ai-citations)).

**Tình huống:** cơ cấu của vài đơn vị.

**Cách vẽ:**
- Đoạn đậm và đoạn nhạt để danh mục chính nổi lên mà không cần legend.
- Nhãn % đặt trong đoạn.
- Một cột tổng bên phải để khôi phục quy mô mà % che mất.
- Sắp xếp theo tỷ trọng chính. Ví dụ trên blog: casino chiếm 86% ở West Virginia và 44% ở Delaware.
- Ghi chú các điểm khác biệt khiến số liệu khó so sánh.

**Tránh:** dùng pie hoặc donut để so cơ cấu giữa các nhóm, vì các lát pie rất khó so với nhau.

**Ngân hàng:** cơ cấu thu nhập theo sản phẩm và kênh, kèm cột "Tổng, tỷ đồng".

**ECharts:** `bar` ngang cùng `stack` (KC); `label.position: 'inside'` †; cột tổng đặt trong một `grid` hẹp thứ hai †.

#### P02. Tách câu trả lời nằm ngoài thang đo khỏi cột chồng có thứ tự
**Nguồn:** [Blog] ([Likert](https://www.chartosaur.com/blog/likert-scale-responses)).

**Tình huống:** một thang có thứ bậc nhưng có thêm lựa chọn "không biết" hoặc "không áp dụng".

**Cách vẽ:**
- Cột chồng 100% chỉ chứa các mức có thứ tự.
- "Không biết" tách thành một cột riêng bên cạnh. Bản phác của tác giả tô cột này màu tím.

**Tránh:** đặt "không biết" ngay sau "rất không thích". Trong khảo sát 3.008 cử tri trên blog, cách xếp đó khiến "không biết" trông như một mức tiêu cực hơn nữa.

**Ngân hàng:**
- Hạng rủi ro A–E: "chưa có điểm tín dụng / hồ sơ mỏng" tách thành cột riêng.
- NPS: "chưa sử dụng" tách riêng.
- Nhóm nợ đã tái cơ cấu hoặc đã xoá nợ không xếp vào chuỗi DPD.

**ECharts:** cột "không xác định" đặt trong `grid` thứ hai, dùng chung danh mục trục y †.

#### P03. Show the point: Likert phân kỳ quanh một trục giữa
**Nguồn:**
- Ảnh Chartosaur người dùng cung cấp (Ảnh 8).
- [Blog] ([Social Trust](https://www.chartosaur.com/blog/social-trust-anchored-bar), [Likert](https://www.chartosaur.com/blog/likert-scale-responses)).

**Tình huống:** thang 4–5 mức chạy từ tiêu cực đến tích cực.

**Cách vẽ:** các mức tiêu cực xếp sang trái, các mức tích cực sang phải, tính từ một trục giữa. Màu chuyển từ đỏ sang xanh.

**Tránh:**
- Cột 100% xếp chồng thẳng, khiến người xem phải so các đoạn nằm lơ lửng.
- Cả blog lẫn ảnh đều không nói đặt mức trung lập ở đâu. Đề xuất (ngoài Chartosaur): chia đôi mức trung lập ra hai bên trục.

**Ngân hàng:** mức hài lòng (CSAT) với ứng dụng thẻ; khảo sát đội bán về chính sách thưởng.

**ECharts:**
- Các mức tiêu cực nhập giá trị âm, chung `stack` (KC).
- Dùng `axisLabel.formatter` để trục hiển thị trị tuyệt đối †.

#### P04. Dòng vào, dòng ra quanh mốc 0, cộng đường net
**Nguồn:** [Blog] ([Spain](https://www.chartosaur.com/blog/spain-fiscal-profiles-by-age)).

**Tình huống:** các thành phần cộng và trừ cùng tạo ra một kết quả ròng.

**Cách vẽ:**
- Dòng vào xếp chồng trên mốc 0, dùng họ màu xanh dương.
- Dòng ra xếp chồng dưới mốc 0, dùng họ màu đỏ.
- Danh mục con dùng sắc độ nhạt hơn trong cùng họ màu.
- Một đường net màu đen.

**Vì sao hiệu quả:**
- Mốc 0 chia rõ nhóm đóng góp ròng và nhóm nhận ròng.
- Đường net làm thay người xem phép trừ.
- Tác giả nói cách tô này khớp với thói quen tô màu báo cáo tài chính. Đây là rule duy nhất Chartosaur tự liên hệ với tài chính.

**Tránh:**
- Xếp chồng số thô cùng một chiều.
- Quên rằng nghĩa của màu phụ thuộc góc nhìn: chart trên blog nhìn từ phía chính phủ.

**Ngân hàng:**
- Trên mốc 0: thu nhập lãi thuần, phí, interchange.
- Dưới mốc 0: chi phí vốn, dự phòng, chi phí hoạt động, chi phí thưởng và hoàn tiền.
- Đường PBT màu đen.

**ECharts:**
- Các thành phần cùng `stack` (KC).
- Phần dương và phần âm được chồng riêng nhờ `stackStrategy: 'samesign'`, nhiều khả năng là mặc định †.
- Đường net đặt `z` cao hơn các cột †.

#### P05. Show the people: lưới 10×10 thay cho cột % hay pie
**Nguồn:**
- Ảnh Chartosaur người dùng cung cấp (Ảnh 5).
- [Blog] ([Waffling](https://www.chartosaur.com/blog/waffling-ai-citations), [Shape](https://www.chartosaur.com/blog/charts-that-take-the-shape-of-the-data)).

**Tình huống:** truyền đạt "bao nhiêu trên 100" cho người không quen đọc tỷ lệ.

**Cách vẽ:** lưới 10×10 biểu tượng, ghi rõ "1 trên 100" và "3 trên 100".

**Tránh:**
- Đặt trong thân dashboard. Blog cho rằng dạng hình tượng dành cho công chúng hơn là cho lãnh đạo.
- Dùng cho tỷ lệ dưới 1%, vì lưới 100 ô không thể hiện được.

**Ngân hàng:** "3 trên 100 khoản vay tín chấp quá hạn từ 30 ngày", dùng cho slide báo cáo HĐQT.

**ECharts:** `scatter` 10×10 với `symbol: 'rect'` †, hoặc `pictorialBar` với `symbolRepeat` †.

### Quan hệ và ma trận: đặt tên góc phần tư bằng ngôn ngữ kinh doanh

#### Q01. Show the meaning: tô màu và đặt tên bốn góc phần tư
**Nguồn:**
- Ảnh Chartosaur người dùng cung cấp (Ảnh 16).
- [Blog] ([Bubble](https://www.chartosaur.com/blog/app-addictiveness-stickiness)).

**Tình huống:** scatter hai chỉ số, mỗi vùng trên chart cần một hành động khác nhau.

**Cách vẽ:**
- Ảnh: tô bốn góc và đặt tên (Quick wins, Major projects, Fill-ins, Avoid).
- Blog: tên góc ghép nghĩa của cả hai trục, đủ tương phản để nhìn thấy.

**Tránh:**
- Nhãn mờ như hình chìm, đúng lỗi blog đã chê.
- Không nêu ngưỡng chia góc. Cả hai nguồn đều không nói cách chọn ngưỡng; xem phần khoảng trống.

**Ngân hàng:**
- Trục X: khối lượng bán mới. Trục Y: biên lợi nhuận đã điều chỉnh rủi ro.
- Tên bốn góc: "Quy mô lớn – Biên cao", "Ngách sinh lời", "Bẫy quy mô", "Cần xem xét".

**ECharts:** đường chia góc bằng `markLine` nét đứt †; tô góc bằng `markArea` (KC: có tồn tại), nhãn đặt ở góc ngoài †.

#### Q02. Scatter bình thường, làm đúng từng chi tiết
**Nguồn:** [Blog] ([WaPo](https://www.chartosaur.com/blog/washington-post-music-nostalgia-chart)).

**Tình huống:** quan hệ giữa hai biến liên tục, nhiều điểm.

**Cách vẽ:**
- Tiêu đề là kết luận.
- Điểm thô để mờ; đường xu hướng đậm, gắn nhãn trực tiếp.
- 1–2 chú thích đặt ngay chỗ đường đi lên và đi xuống.
- Trục y ghi theo nghĩa (lên trên là thích hơn).
- Trục x tách thành "năm trước khi sinh" và "tuổi" thay vì dùng số âm.

**Tránh:** tìm đến loại chart lạ. Chart này hay nhờ cách ghi nhãn, không nhờ hình thức.

**Ngân hàng:** hạn mức tín dụng so với tỷ lệ sử dụng hạn mức; đường median theo từng khoảng hạn mức.

**ECharts:** `itemStyle.opacity` khoảng 0,3 †; đường median có `endLabel` (KC).

#### Q03. Bubble chart nhiều lớp mã hoá là chart khám phá, không phải chart điều hành
**Nguồn:** [Blog] ([Bubble](https://www.chartosaur.com/blog/app-addictiveness-stickiness)).

**Tình huống:** muốn chồng thêm kích thước, màu và viền lên một scatter.

**Cách vẽ:**
- Dashboard điều hành chỉ giữ trục x, trục y và một màu nhấn.
- Thêm kích thước khi nó làm thay đổi quyết định, và khi đó phải có chú giải kích thước.

**Tránh:** dồn 5 lớp mã hoá vào một chart, khiến người xem phải đọc chú thích cuối trang trước. Một chỉ số tự đặt ra phải được định nghĩa ngay trên chart.

**Ngân hàng:** kích thước bong bóng là đóng góp P&L (tỷ đồng), chỉ dùng khi thật cần.

**ECharts:** `symbolSize: v => Math.sqrt(v[2]) * k` để diện tích tỷ lệ với giá trị †.

#### Q04. Điểm quá dày thì gom vào ô lục giác
**Nguồn:** [Blog] ([Hexagons](https://www.chartosaur.com/blog/tiktok-algorithm-washington-post)).

**Tình huống:** hàng nghìn điểm trở lên. Ví dụ trên blog có khoảng 121.000 video.

**Cách vẽ:** gom điểm vào các ô lục giác. Lục giác lát kín mặt phẳng và có 6 ô láng giềng cách đều, nên mật độ trông không bị lệch theo hướng nào. Ô vuông làm mật độ trông thiên theo trục.

**Tránh:** vẽ điểm thô khi điểm đã quá dày.

**Ngân hàng:** scatter cấp tài khoản, như hạn mức so với chi tiêu.

**ECharts:**
- Không có series hexbin sẵn: dùng series `custom` vẽ đa giác tính sẵn †.
- Phương án dự phòng: `heatmap` ô vuông †.

#### Q05. Show the pitch: đặt dữ liệu vào bối cảnh không gian
**Nguồn:**
- Ảnh Chartosaur người dùng cung cấp (Ảnh 4).
- [Blog] ([Shape](https://www.chartosaur.com/blog/charts-that-take-the-shape-of-the-data), [Isochrones](https://www.chartosaur.com/blog/isochrones-time-based-mapping)).

**Tình huống:** vị trí chính là câu trả lời.

**Cách vẽ:**
- Ảnh: chấm vị trí trên sân bóng; chấm đặc là vào, chấm rỗng là trượt.
- Blog: sơ đồ khoang máy bay rõ hơn một lưới A1/A2/A3, vì người xem nhận ra ngay đâu là ghế giữa, đâu là ghế cửa sổ.
- Bản đồ phải dùng đơn vị khớp với quyết định (phút di chuyển, không phải km) và công bố các giả định.

**Tránh:** dùng dạng hình tượng khi bố cục không giải thích được gì.

**Ngân hàng:**
- Chỉ vẽ bản đồ khi địa lý là câu hỏi.
- Từ 1/7/2025, Việt Nam còn 34 tỉnh, thành ([VnExpress](https://e.vnexpress.net/news/news/politics/lawmakers-approve-mergers-to-reduce-vietnam-s-cities-and-provinces-to-34-4897886.html)). Số liệu lịch sử theo 63 tỉnh phải quy đổi trước khi so sánh.
- Nếu địa lý không phải câu hỏi, dùng cột ngang theo vùng.

**ECharts:** `echarts.registerMap` với GeoJSON nhúng trong file †.

### Phân phối: cho thấy cả đám đông, rồi gắn median

#### D01. Strip plot: tổng thể màu xám, nhóm cần chú ý màu nhấn, có median, ngoại lai gom ở mép
**Nguồn:** [Blog] ([Look Beyond](https://www.chartosaur.com/blog/look-beyond-the-bar-chart)).

**Tình huống:** so phân phối giữa các nhóm, thay vì chỉ so một con số trung bình.

**Cách vẽ:**
- Mỗi đơn vị là một chấm. Nhóm cần chú ý tô đỏ, phần còn lại để xám.
- Mỗi hàng có một vạch median.
- Bên phải mỗi hàng ghi số lượng và tỷ lệ %.
- Các ngoại lai rất lớn gom vào một dải ở mép trục.

**Vì sao hiệu quả:** trong ví dụ trên blog, hai tỉnh có median gần như bằng nhau (737 và 738) nhưng tỷ lệ trường siêu nhỏ chênh hẳn (13% so với 7%). Một cột trung bình sẽ giấu mất điều này.

**Tránh:** để vài ngoại lai kéo dãn cả trục.

**Ngân hàng:** chi tiêu tháng của mỗi thẻ hoạt động theo sản phẩm, gom phần đuôi vào nhóm "≥ X triệu".

**ECharts:**
- ECharts 6: `jitter` kết hợp `jitterOverlap: true` (KC).
- ECharts 5: tự tính độ lệch ngẫu nhiên trong JS.

#### D02. Beeswarm so với chỉ số chuẩn 1,0
**Nguồn:** [Blog] ([Redfin](https://www.chartosaur.com/blog/redfin-best-time-to-buy-a-home)).

**Tình huống:** nhiều đơn vị so với mức trung bình.

**Cách vẽ:**
- Ghi chữ "trung bình" ngay trên đường 1,0.
- Dùng một ghi chú chung "mỗi chấm là một đơn vị" thay cho nhãn từng chấm.
- Đặt chú giải dưới tiêu đề.

**Tránh:** để các panel dùng thang khác nhau.

**Ngân hàng:** tỷ lệ kích hoạt của từng chi nhánh so với trung bình mạng lưới.

**ECharts:** ECharts 6 dùng `jitterOverlap: false` để ra beeswarm (KC). Tài liệu chưa nói loại trục nào được hỗ trợ.

#### D03. Small multiples đường mật độ, nhóm theo hình mẫu, gắn đỉnh và median
**Nguồn:** [Blog] ([Mental health](https://www.chartosaur.com/blog/mental-health-age-of-onset)).

**Tình huống:** so hình dạng phân phối của nhiều nhóm. Ví dụ trên blog: 9 rối loạn, tổng hợp từ 192 nghiên cứu.

**Cách vẽ:**
- Xếp các ô thành hàng theo hình mẫu; mỗi hàng một màu.
- Mọi ô dùng chung trục x.
- Đánh dấu cả đỉnh và median, có nhãn số.
- Chú giải đặt trong ô trên-trái.

**Vì sao hiệu quả:** bốn đường cùng có đỉnh ở tuổi 20 nhưng median lần lượt là 22, 27, 30 và 33. Chỉ nhìn đỉnh thì không phân biệt được.

**Tránh:** để người xem đọc chiều cao đường thành số người. Mọi đường có diện tích bằng nhau; đỉnh cao chỉ nghĩa là phân phối tập trung hơn. Ghi chú điều này ngay trên chart.

**Ngân hàng:** số ngày từ lúc phát hành thẻ đến giao dịch đầu tiên, theo từng kênh.

**ECharts:**
- Đường mật độ (KDE) tính sẵn, vẽ bằng `line` có `areaStyle` †.
- `markLine` cho median, `markPoint` cho đỉnh †.
- ECharts 6 có custom series violin (KC).

#### D04. Histogram: bắt đầu bằng quy tắc Freedman–Diaconis, rồi chỉnh bằng mắt
**Nguồn:** [Blog] ([Histogram](https://www.chartosaur.com/blog/histogram-bins-freedman-diaconis)).

**Tình huống:** phân phối của một biến liên tục.

**Cách vẽ:**
- Độ rộng bin h = 2·IQR / n^(1/3).
- Sau đó chỉnh bằng mắt để cân bằng giữa nhiễu và hình dạng.

**Tránh** dùng quy tắc này khi:
- Mẫu rất nhỏ.
- Có rất nhiều giá trị trùng nhau, khiến IQR bằng 0.
- Phân phối có đuôi dài và thưa.
- Phân phối có nhiều đỉnh.

**Ngân hàng:**
- Số tiền khoản vay tín chấp và hạn mức thẻ thường dồn vào các mức chuẩn, làm IQR co lại.
- Làm tròn bin về bước 5 hoặc 10 triệu đồng.
- Tách theo sản phẩm trước khi chia bin.

**ECharts:** tính bin sẵn trong SQL rồi vẽ `bar` với `barCategoryGap: '0%'` †.

### Heatmap và cohort: thêm biên tổng, không đảo trục thời gian

#### H01. Show the totals: biên tổng ở phía trên và bên phải
**Nguồn:**
- Ảnh Chartosaur người dùng cung cấp (Ảnh 17).
- [Blog] ([Heatmap](https://www.chartosaur.com/blog/heatmap-marginal-plots)).

**Tình huống:** heatmap đơn vị × thời gian, cần biết hàng nào, cột nào lớn nhất tính tổng.

**Cách vẽ:**
- Phía trên: tổng của từng cột, giữ nguyên thứ tự thời gian.
- Bên phải: tổng của từng hàng, tô màu theo nhóm.
- Ảnh 17 tô đậm tháng tốt nhất và đơn vị dẫn đầu, phần còn lại để xám.

**Vì sao cần:** trong ví dụ trên blog, tuần 37 tệ hơn tuần 12 khi tính tổng, dù tuần 12 có những ô sẫm màu hơn.

**Tránh:** sắp xếp các cột theo tổng, làm hỏng trật tự thời gian.

**Ngân hàng:** P&L sản phẩm × tháng. Biên trên là P&L toàn danh mục mỗi tháng; biên phải là lũy kế từ đầu năm của từng sản phẩm.

**ECharts:**
- Ba `grid` căn thẳng hàng nhau †.
- `visualMap` chỉ áp lên heatmap qua `seriesIndex: 0` †.
- Hệ toạ độ matrix của ECharts 6 (KC) có thể giúp dựng bố cục này.

#### H02. Heatmap cohort: biên phải là mẫu số, không cộng dồn tỷ lệ
**Nguồn:** suy luận mở rộng từ [Blog] ([Heatmap](https://www.chartosaur.com/blog/heatmap-marginal-plots)). Bài gốc chỉ bàn tổng của số đếm.

**Tình huống:** mỗi ô là một tỷ lệ, theo cohort × số tháng trên sổ (MOB).

**Cách vẽ:**
- Biên phải là quy mô cohort.
- Biên trên là tỷ lệ bình quân gia quyền.

**Tránh:** cộng các tỷ lệ lại với nhau.

**Ngân hàng:** tỷ lệ kích hoạt theo tháng phát hành; DPD30+ theo vintage giải ngân.

**ECharts:** dựng như H01, biên trên là tỷ lệ gia quyền tính sẵn †.

#### H03. Heatmap ngày × giờ dạng small multiples, mỗi ô một câu kết luận
**Nguồn:** [Blog] ([Sun heatmap](https://www.chartosaur.com/blog/daylight-heatmaps-sun-intensity)).

**Tình huống:** hình mẫu thay đổi theo chu kỳ và theo nơi.

**Cách vẽ:** mỗi nơi một heatmap, bảng màu hai đầu dễ đọc, mỗi ô kèm một chú thích ngắn nêu điều đáng chú ý.

**Tránh:** để mỗi ô một thang màu. Blog không bàn chuyện này; skill nên bắt buộc dùng chung thang.

**Ngân hàng:** chi tiêu thẻ hoặc rút tiền ATM theo thứ trong tuần × giờ.

**ECharts:** một `visualMap` dùng chung, `min/max` cố định †.

### Bảng và KPI: sparkline chỉ cho thấy hướng, con số mới cho thấy độ lớn

#### B01. Sparkline luôn đi kèm con số
**Nguồn:** [Blog] ([NBC](https://www.chartosaur.com/blog/us-grocery-price-tracker)).

**Tình huống:** bảng nhiều chỉ tiêu, mỗi dòng có một xu hướng thu nhỏ.

**Cách vẽ:**
- Đặt sparkline cạnh tên chỉ tiêu, kèm giá trị hiện tại và mức thay đổi.
- Rê chuột để xem giá trị; trục chỉ hiện khi người xem cần.

**Tránh:**
- Sparkline không có thang đo: người xem thấy hướng đi nhưng không biết thay đổi lớn cỡ nào.
- Viết "giảm mạnh" mà không kèm con số để kiểm chứng.

**Ngân hàng:** bảng KPI theo sản phẩm, mỗi dòng có:
- Sparkline 12–24 tháng.
- Giá trị hiện tại.
- Chênh lệch so với kế hoạch và so với cùng kỳ.

**ECharts:**
- Mỗi sparkline là một instance nhỏ: ẩn trục †, `tooltip.trigger: 'axis'` †.
- Hoặc dùng SVG nội tuyến cho nhẹ.

#### B02. Bảng tra cứu tách riêng khỏi chart định hướng
**Nguồn:** [Blog] ([Two Charts](https://www.chartosaur.com/blog/two-charts-blood-lead-learning), [F1](https://www.chartosaur.com/blog/f1-2025-championship-win-scenarios)).

**Tình huống:** người dùng cần tra số chính xác.

**Cách vẽ:**
- Một bảng riêng, có giá trị chính xác và ghi chú phương pháp.
- Bài F1 dựng một chart tra cứu cho 6.840 kịch bản. Bằng chứng từ bài này còn mỏng.
- Bài "A Case for Tables" trong Playbook bị khoá, không đọc được.

**Tránh:** in số chính xác lên mọi điểm của chart định hướng.

**Ngân hàng:** tab phụ lục chứa P&L chi tiết theo từng dòng và khoá phân bổ.

**ECharts:** dùng HTML `<table>`, không vẽ bảng trong canvas.

#### B03. Hàng KPI đầu trang: so với kế hoạch và cùng kỳ, chỉ tô màu khi vi phạm ngưỡng
**Nguồn:** [Blog] ([Dashboards](https://www.chartosaur.com/blog/dashboards-dal-framework)).

**Tình huống:** hàng ô KPI ở đầu dashboard.

**Cách vẽ:** mỗi ô có giá trị, so sánh với kế hoạch và cùng kỳ, và cho thấy rõ trạng thái (đúng hướng, vượt, nguy hiểm).

**Tránh:** con số đứng một mình không có bối cảnh; tô màu tất cả các ô.

**Ngân hàng:**
- Ví dụ (số minh hoạ): "PBT lũy kế 1.234 tỷ · 92% KH · +12% so với cùng kỳ".
- Chỉ tô đỏ khi chạm ngưỡng cảnh báo đã thống nhất.

**ECharts:** ô KPI làm bằng HTML/CSS; sparkline theo B01.

### Chú thích: đặt lời giải thích ở chỗ mắt đang nhìn

#### A01. Chú thích đặt cạnh dữ liệu, tại chỗ đường đổi hướng
**Nguồn:** [Blog] ([WaPo](https://www.chartosaur.com/blog/washington-post-music-nostalgia-chart), [Dashboards](https://www.chartosaur.com/blog/dashboards-dal-framework)).

**Tình huống:** chart có một điểm cần giải nghĩa.

**Cách vẽ:** 1–2 chú thích đặt ngay trên đoạn đi lên và đoạn đi xuống, nói ngắn gọn vì sao con số đáng chú ý.

**Tránh:** đẩy lời giải thích xuống chân trang.

**Ngân hàng:** dòng "vấn đề – nguyên nhân" của skill đặt cạnh điểm dữ liệu liên quan.

**ECharts:** `markPoint` có `label` †.

#### A02. Một ghi chú chung thay cho nhãn từng điểm
**Nguồn:** [Blog] ([Redfin](https://www.chartosaur.com/blog/redfin-best-time-to-buy-a-home)).

**Tình huống:** hàng trăm chấm cùng loại.

**Cách vẽ:**
- Một câu chung, ví dụ "mỗi chấm là một chi nhánh".
- Chỉ gắn nhãn cho các điểm được tô màu.
- Các điểm còn lại xem qua tooltip.

**Tránh:** gắn nhãn cho mọi điểm.

**Ngân hàng:** "Mỗi chấm = một chi nhánh; màu = trên hoặc dưới trung bình toàn hàng".

**ECharts:** `labelLayout.hideOverlap: true` (KC).

#### A03. Ghi trục bằng chữ có nghĩa, tránh số âm
**Nguồn:** [Blog] ([WaPo](https://www.chartosaur.com/blog/washington-post-music-nostalgia-chart)).

**Tình huống:** trục có mốc 0 ở giữa, hoặc chiều tốt/xấu không hiển nhiên.

**Cách vẽ:** chia trục thành hai đoạn có tên riêng; ghi rõ chiều của trục.

**Tránh:** bắt người xem tự diễn giải số âm.

**Ngân hàng:**
- Trục thời gian: "tháng trước khi ra mắt" và "tháng trên sổ (MOB)".
- Trục tỷ lệ nợ xấu: ghi "cao hơn = xấu hơn".

**ECharts:** dùng `axisLabel.formatter` để đổi số âm thành chữ †.

#### A04. Định nghĩa chỉ số tự đặt ngay trên chart
**Nguồn:** [Blog] ([Bubble](https://www.chartosaur.com/blog/app-addictiveness-stickiness)).

**Tình huống:** chart dùng chỉ số nội bộ hoặc chỉ số tự đặt.

**Cách vẽ:** một dòng định nghĩa đặt ở phụ đề.

**Tránh:** giấu định nghĩa ở chú thích cuối trang.

**Ngân hàng:**
- Ví dụ: "Thẻ hoạt động = có ít nhất 1 giao dịch tài chính trong 30 ngày".
- Định nghĩa trên chỉ là minh hoạ. Phải lấy theo từ điển dữ liệu nội bộ.

**ECharts:** phụ đề làm bằng HTML.

#### A05. Show the reason: dải dọc kèm nguyên nhân
**Nguồn:**
- Ảnh Chartosaur người dùng cung cấp (Ảnh 14).
- [Blog] ([Dashboards](https://www.chartosaur.com/blog/dashboards-dal-framework), [Reacting](https://www.chartosaur.com/blog/reacting-before-reading)).

**Tình huống:** một cú sụt hoặc cú nhảy đã xác định được nguyên nhân.

**Cách vẽ:**
- Dải dọc tô nhạt phủ đúng khoảng thời gian, kèm nhãn nguyên nhân ngắn. Ví dụ trong ảnh: "Data Outage".
- Sự kiện chỉ kéo dài một ngày thì dùng một đường dọc.

**Tránh:**
- Gắn nguyên nhân khi chưa chạy checklist ở phần sau.
- Tô dải đậm đến mức lấn át dữ liệu.

**Ngân hàng:** sự cố hệ thống; thời gian chạy chiến dịch; ngày đổi định nghĩa hoặc khoá phân bổ; kỳ nghỉ Tết.

**ECharts:** `markArea` (KC: có tồn tại), cấu hình `label` †; `markLine` cho sự kiện một ngày †.

## Hai mươi lăm câu hỏi kinh doanh, mỗi câu một dạng chart

Bảng dưới đây hoàn toàn là suy luận áp dụng. Chartosaur không có ví dụ ngân hàng nào. Mối liên hệ tài chính duy nhất trên blog là nhận xét rằng cách tô màu dòng vào và dòng ra giống cách tô báo cáo tài chính ([Spain](https://www.chartosaur.com/blog/spain-fiscal-profiles-by-age)). Skill có thể dùng bảng này làm bộ định tuyến: xác định câu hỏi, chọn dạng chart, rồi áp các rule ở cột thứ ba cùng toàn bộ rule chung G01–G12.

| Câu hỏi của người ra quyết định | Dạng chart | Rule | Thiết lập bắt buộc |
|---|---|---|---|
| Lợi nhuận theo kênh đã đạt kế hoạch chưa? | Cột ngang sắp theo % đạt; đường KH nét đứt; phần vượt/hụt có dấu | S02, S03, G05 | Chỉ tô nhóm tiêu đề nhắc tới; nhãn "thực tế · % KH" |
| Kênh nào gây ra phần hụt? | Cột phân kỳ quanh 0; dòng "Toàn hàng" trên cùng | S04, G01 | Sắp theo mức chênh; tiêu đề nêu tên kênh chính |
| Lũy kế năm có theo kịp kế hoạch? | Đường thực tế và đường KH nét đứt; tô vùng hụt | T06, T12 | KH phân bổ theo tháng; kỳ dở dang vẽ nét đứt |
| Tháng này giảm có đáng lo không? | Chồng các năm lên trục trong năm, kèm dải "vùng bình thường" | T10, T02, checklist | Căn theo mốc Tết; so với cùng kỳ |
| Doanh số đã hồi phục sau sự cố hoặc sau chuyển đổi danh mục chưa? | Đường đỉnh nét đứt, vùng sụt, số ngày hồi phục | T07, A05 | Khử mùa vụ trước |
| Thu nhập, chi phí và lãi ròng theo sản phẩm ra sao? | Cột chồng hai chiều quanh 0, cộng đường PBT | P04, G08 | Họ xanh trên 0, họ đỏ dưới 0 |
| Vì sao lợi nhuận lệch so với kỳ trước hoặc so với KH? | Waterfall (cầu nối P&L) | E1 (khoảng trống), P04 | Sắp theo cấu trúc P&L, không theo độ lớn |
| Cơ cấu thu nhập theo sản phẩm, theo kênh? | Cột chồng ngang, % trong đoạn, cột tổng bên phải | P01, G08 | Không dùng pie |
| Đổi phí hoặc lãi suất tác động thế nào? | Dumbbell trước → sau | S05 | Màu nhạt = trước, màu đậm = sau, giống nhau mọi dòng |
| Kênh nào vừa có quy mô vừa có biên lợi nhuận? | Scatter bốn góc phần tư có tên | Q01, Q03 | Ghi ngưỡng chia trong phụ đề |
| Mức sử dụng có tăng theo hạn mức không? | Scatter mờ, đường median theo khoảng; dùng hexbin nếu điểm quá dày | Q02, Q04 | Chú thích tại điểm gãy |
| Đơn vị nào hiệu quả nhất? | Cột ngang xếp hạng theo tỷ số | S06 | Phụ đề nói rõ "đo hiệu quả" |
| Chi tiêu mỗi thẻ phân bố ra sao? | Strip plot hoặc beeswarm, có median | D01, D02 | Gom phần đuôi; tô nhóm cần chú ý |
| Thẻ mới kích hoạt nhanh hay chậm? | Small multiples đường mật độ hoặc histogram | D03, D04 | Chung trục; ghi chú "đỉnh cao ≠ nhiều người hơn" |
| Cohort mới có tốt hơn cohort cũ không? | Heatmap cohort có biên, hoặc đường vintage tô vài cohort | H02, T01 | Không cộng tỷ lệ |
| Tháng nào, kênh nào đóng góp nhiều nhất? | Heatmap có biên tổng | H01 | Không sắp xếp lại trục thời gian |
| Khách dùng thẻ, rút tiền vào lúc nào? | Heatmap thứ × giờ dạng small multiples | H03 | Mỗi ô một câu kết luận |
| Nợ quá hạn phổ biến đến mức nào? (dùng cho HĐQT) | Lưới 10×10 | P05 | Chỉ đặt ở slide tóm tắt |
| Khách hàng đánh giá dịch vụ thẻ thế nào? | Likert phân kỳ, kèm cột "chưa dùng" riêng | P03, P02 | Chia đôi mức trung lập |
| Xu hướng của hơn 50 chi nhánh? | Median và dải biên độ, hoặc tô vài chi nhánh | T02, T01 | Ghi chú "dải là biên độ, không phải dải tin cậy" |
| Xu hướng của 3 sản phẩm có quy mô khác nhau? | Small multiples, dùng chỉ số trên đơn vị | T05, G09 | Ô tổng màu đậm đặt đầu tiên |
| Cuối năm sẽ đạt bao nhiêu? | Dự báo nét đứt, dải tin cậy lồng nhau | T09, T06 | Ghi rõ mức tin cậy |
| Mức thâm nhập thẻ theo địa bàn? | Bản đồ 34 tỉnh/thành, hoặc cột ngang theo vùng | Q05 | Quy đổi số liệu lịch sử từ 63 về 34 đơn vị |
| Lợi nhuận tập trung vào đâu? | Tỷ trọng lũy kế, cột xếp hạng | S08 | Chỉ dùng thang log khi có nút chuyển |
| Tình hình chung hôm nay thế nào? | Hàng KPI kèm sparkline | B03, B01 | Có chênh lệch so với KH và so với cùng kỳ |

## Mười phép kiểm trước khi gán nguyên nhân cho một biến động

Bài "Reacting before reading" kể chuyện tỷ lệ chuyển đổi giảm 14% trong một tuần, và cả tổ chức lập tức họp hành, bàn chuyện thiết kế lại phễu bán hàng. Tác giả đưa ra 7 lời giải thích bình thường cần loại trừ trước. Nếu một trong số đó đúng, mọi hành động nội bộ đều lãng phí hoặc gây hại, ví dụ cắt ngân sách của một kênh đang chạy tốt chỉ vì cách đo thay đổi ([Reacting](https://www.chartosaur.com/blog/reacting-before-reading)). Bảng dưới đây giữ nguyên 7 phép kiểm của blog, chuyển ngữ cảnh sang thẻ và vay tín chấp, rồi thêm 3 phép kiểm suy luận. Skill nên chạy đủ 10 phép trước khi viết dòng "vấn đề – nguyên nhân". Phép nào cho kết quả dương thì phải hiện lên chart bằng đúng rule ở cột thứ tư.

| # | Phép kiểm | Câu hỏi cụ thể cho dữ liệu thẻ và vay tín chấp | Nếu đúng, thể hiện trên chart bằng | Nguồn |
|---|---|---|---|---|
| 1 | Mùa vụ | Đã so với cùng kỳ năm trước, căn theo Tết âm lịch, thay vì so với tháng liền trước chưa? | Chồng các năm (T10) | [Blog]; phần Tết là suy luận |
| 2 | Nhiễu | Biến động có nằm trong vùng bình thường của N kỳ gần nhất không? Một tuần chưa làm nên xu hướng. | Dải biên độ (T02) | [Blog] |
| 3 | Sự kiện một lần | Có sự cố switch, core hay pipeline dữ liệu không? Có khoản hoàn tiền hoặc chargeback lớn, hoàn nhập dự phòng một lần, hay một khách hàng lớn rời đi không? | Dải sự kiện (A05) | [Blog]; ví dụ là suy luận |
| 4 | Biến động toàn thị trường | Cả ngành có biến động giống vậy không, chẳng hạn do chính sách của NHNN hay hạn mức tăng trưởng tín dụng? | Đường thị trường, hoặc quy ngân hàng và thị trường về chỉ số 100 | [Blog]; ví dụ là suy luận |
| 5 | Cầu bị kéo về sớm | Có chiến dịch trả góp 0%, hoàn tiền hay hạn chót nào kéo giao dịch về trước không? | Tô thời gian chiến dịch; đánh giá gộp cả chiến dịch lẫn giai đoạn ngay sau | [Blog] |
| 6 | Đổi cách đo | Định nghĩa "thẻ hoạt động", quy tắc phân loại nợ, ánh xạ sản phẩm, khoá phân bổ, FTP hay ranh giới hành chính có thay đổi không? | Mốc "đổi phương pháp" trên trục; tính lại số liệu lịch sử nếu được | [Blog]; ranh giới hành chính: [VnExpress](https://e.vnexpress.net/news/news/politics/lawmakers-approve-mergers-to-reduce-vietnam-s-cities-and-provinces-to-34-4897886.html) |
| 7 | Dữ liệu chưa đủ | Kỳ cuối có còn dở dang không (giao dịch ghi sổ sau 1–2 ngày, dự phòng trích cuối tháng)? | Nét đứt và nhãn "chưa đủ kỳ" (T12); so lũy kế tháng với cùng số ngày của kỳ trước | [Blog] |
| 8 | Hiệu ứng cơ cấu | Tỷ lệ chung giảm có phải chỉ vì cơ cấu dịch sang nhóm có tỷ lệ thấp, trong khi từng nhóm không đổi? | Small multiples theo nhóm (T05) đặt cạnh chỉ số tổng | Suy luận |
| 9 | Lịch | Số ngày làm việc và ngày lễ của hai kỳ có khác nhau không? | Chuẩn hoá theo ngày làm việc | Suy luận |
| 10 | Khung kể chuyện | Tiêu đề ngược lại có đứng được không? Cửa sổ có bắt đầu đúng ở một đỉnh bất thường không? | Ghi cửa sổ trong phụ đề; xem cửa sổ dài hơn (T11) | [Blog] ([Same Data](https://www.chartosaur.com/blog/same-data-different-story)) |

Đề xuất cho skill (suy luận): chỉ ghi "nguyên nhân" khi ít nhất một phép kiểm được dữ liệu xác nhận. Nếu không có phép nào được xác nhận, ghi "chưa xác định nguyên nhân, đang theo dõi".

## Chartosaur bỏ ngỏ waterfall, bullet chart, thang màu và ngưỡng góc phần tư

Trong 33 bài, không bài nào bàn waterfall, bullet chart hay donut. Cũng không có kỹ thuật riêng cho cột so với mục tiêu. Hình gần nhất với bridge P&L là cột chồng hai chiều kèm đường net ([Spain](https://www.chartosaur.com/blog/spain-fiscal-profiles-by-age)). Các bài về heatmap không nói gì về thang màu, nhãn trong ô, an toàn cho người mù màu hay cách vẽ ô thiếu dữ liệu ([Heatmap](https://www.chartosaur.com/blog/heatmap-marginal-plots)). Bài bubble chart không nói cách chọn ngưỡng chia góc phần tư ([Bubble](https://www.chartosaur.com/blog/app-addictiveness-stickiness)). Blog cũng không nói khi nào trục của chart đường được phép không bắt đầu từ 0 ([Misleading](https://www.chartosaur.com/blog/misleading-news-charts-case-studies)). Bản demo "Baseline Sensitivity" của Playbook có lẽ bàn chuyện này nhưng bị khoá ([Playbook](https://www.chartosaur.com/playbook)). Mốc định lượng duy nhất về mật độ điểm là: vài trăm điểm vẽ riêng vẫn ổn, còn ở quy mô khoảng 121.000 điểm thì phải gom bin ([Hexagons](https://www.chartosaur.com/blog/tiktok-algorithm-washington-post)). Bảng dưới đây lấp các khoảng trống bằng đề xuất **ngoài Chartosaur**, thiết kế bám theo các rule đã có.

| Mã | Khoảng trống | Đề xuất (ngoài Chartosaur) | Bám rule | Gợi ý ECharts |
|---|---|---|---|---|
| E1 | Waterfall / bridge P&L | Cột đầu và cột cuối vẽ từ 0. Bước tăng dùng màu "dòng vào", bước giảm dùng màu "dòng ra". Thứ tự các bước theo cấu trúc P&L (lãi thuần → phí → interchange → chi phí vốn → dự phòng → chi phí hoạt động → thưởng), không theo độ lớn. Nhãn tỷ đồng có dấu. | P04, G05, G08, G10 | Series nền trong suốt cộng series tăng và series giảm, cùng `stack` (KC). Nền `itemStyle.color: 'transparent'` †, tắt tooltip của nền † |
| E2 | Bullet chart | Thanh thực tế hẹp vẽ đè lên thanh kế hoạch rộng màu nhạt, hoặc dùng vạch kế hoạch. Dải nền xám thể hiện ngưỡng kém / đạt / tốt. | S02, S03, B03 | Chồng cột bằng `barGap: '-100%'` †; vạch mục tiêu là `scatter` với `symbol: 'rect'` † |
| E3 | Thang màu heatmap | Số không âm: thang tuần tự một màu. Số có dấu (P&L, chênh lệch KH): thang phân kỳ với tâm tại 0, min/max đối xứng. Cho lãnh đạo: 5–7 bậc rời rạc. Ô thiếu dữ liệu: màu riêng hoặc sọc. | G08, H01 | `visualMap` kiểu `piecewise` †, `min: -M, max: M` † |
| E4 | Ngưỡng chia góc phần tư | Thứ tự ưu tiên: ngưỡng kinh doanh (KH, biên tối thiểu), rồi median, rồi trung bình. Ghi ngưỡng trong phụ đề và giữ cố định qua các kỳ. | Q01, G01 | `markLine` † |
| E5 | Trục không bắt đầu từ 0 | Chấp nhận cho chart đường hoặc chấm của tỷ lệ, khi trục được ghi rõ. Chart cột luôn bắt đầu từ 0. | G05 | `yAxis.scale: true` cho line † |
| E6 | Định dạng số tiếng Việt | "1.234,5 tỷ"; đơn vị ghi ở phụ đề. Cần xác nhận chuẩn nội bộ. | G01 | `Intl.NumberFormat('vi-VN')` trong `formatter` (JavaScript chuẩn) |
| E7 | Tham số của các kỹ thuật chỉ có trong ảnh | Dải biên độ: P10–P90 khi có ít nhất 20 chuỗi. Dải tin cậy: 80% và 95%. Thời gian hồi phục: đếm ngày lịch, hồi phục nghĩa là chạm 100% đỉnh cũ. | T02, T07, T09 | Như các rule gốc |
| E8 | Box plot, violin, ECDF; cỡ chữ; số chart mỗi trang; số chuỗi tối đa được tô | Tạm đặt: tô tối đa 3 chuỗi; dùng violin của ECharts 6 khi cần; cỡ chữ và mật độ trang để người dùng quyết định. | G03, G12 | Custom series violin của ECharts 6 (KC) |

Khoảng trống cuối cùng nằm ở chính nguồn. Mọi rule lấy từ ảnh đều dựa trên mô tả gián tiếp của người điều phối. Người viết skill nên tự xem lại 17 ảnh để chốt màu sắc và vị trí nhãn trước khi đưa vào code.

## Kết luận

Đóng góp thật của Chartosaur không nằm ở danh mục loại chart mà ở một thứ tự quyết định cố định. Trước hết chọn nhiệm vụ của chart (định hướng hay tra cứu), rồi chọn mốc tham chiếu (0, kế hoạch, trung bình hay cùng kỳ), tạo tương phản bằng nền xám và một màu nhấn, gắn nhãn ngay tại chỗ, và cuối cùng kiểm tra độ trung thực của trục và cửa sổ thời gian. Xếp 17 ảnh cạnh nhau sẽ thấy chúng là cùng một thao tác: mỗi ảnh thêm vào dữ liệu thô đúng một mốc tham chiếu còn thiếu, có thể là biên độ, thời gian thật, kế hoạch, đỉnh cũ, đường còn lại, độ bất định, nguyên nhân, mùa vụ, ý nghĩa của vùng hay tổng. Vì vậy skill có thể gói cả thư viện vào một siêu-rule: **không chart nào được xuất bản khi chưa hiện mốc tham chiếu của nó**. Mỗi kỹ thuật "Show the X" chỉ là một cách vẽ mốc đó cho một loại câu hỏi, và bảng ánh xạ ở trên chính là bảng chọn cách vẽ.

Với dashboard P&L thẻ và vay tín chấp, giá trị cao nhất lại nằm ở 6 bài học không có trên blog (shortfall, recovery, difference, confidence, range, time). Cả 6 mới chỉ được định nghĩa ở mức hình thức, nên skill phải tự chốt tham số thành quy ước nội bộ (E7) và ghi quy ước đó lên chart. Trước khi đóng gói skill còn ba việc: đối chiếu mọi option ECharts gắn † với tài liệu chính thức; ghim phiên bản ECharts, vì jitter và beeswarm chỉ có từ bản 6 và theme mặc định đã đổi; và xác nhận chuẩn màu nội bộ cùng định dạng số với người dùng. Nếu cần lấp tiếp các khoảng trống về tiêu đề, bảng màu và trục, các chương Power Titles, Color Palettes và A Case for Tables trong Playbook là nguồn kế tiếp đáng cân nhắc, dù đây mới là suy luận từ mục lục vì nội dung chưa đọc được.

