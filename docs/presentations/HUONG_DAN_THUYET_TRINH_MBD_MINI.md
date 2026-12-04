# Hướng dẫn thuyết trình All MBD mini

Bài trình bày giải thích cách dùng lịch sử mua, giao dịch, vị trí và hội thoại để xếp hạng 100.224 khách hàng theo khả năng mua ít nhất một trong bốn sản phẩm trong ba tháng tới. Trên Test tháng 11/2022, bộ 224 biến cải thiện PR-AUC và Lift@1% ở cả LightGBM lẫn CatBoost so với bộ 112 biến.

**Nhịp gợi ý cho 12 phút** — 1 phút giới thiệu và mô tả dữ liệu (trang 1–3), 3 phút phân tích khám phá (4–13), 4 phút giải thích mô hình (14–20), 4 phút trình bày kết quả và kết luận (21–25). Trang 26–28 dùng khi trao đổi. Mỗi liên kết bên dưới mở đúng trang theo thứ tự trong [bộ slide All MBD mini](index.html).

## Dữ liệu và câu hỏi kinh doanh

1. **Mở đầu.** “Nếu chỉ có thể tiếp cận khoảng 1% tệp khách hàng trong kỳ này, chúng ta nên ưu tiên ai? Em xây dựng mô hình để xếp hạng theo khả năng mua ít nhất một trong bốn sản phẩm trong ba tháng tới.” [Slide mở đầu](index.html#slide-1)
2. **Tổng quan dữ liệu.** “MBD-mini có 100.224 khách hàng. TARGETS ghi nhận nhãn mua theo khách–tháng. TRX, GEO và DIALOG cung cấp lịch sử hành vi, nối qua `client_id`.” [Tổng quan dữ liệu](index.html#slide-2)
3. **Khung thời gian và độ phủ.** “TRX phủ 98,50% khách, GEO 72,41% và DIALOG 46,22% trên toàn bộ lịch sử. Độ phủ tại từng mốc dự báo phụ thuộc vào phần lịch sử đã quan sát được trước mốc đó.” [Khung thời gian và độ phủ](index.html#slide-3)

## Phân tích khám phá

4. **Số tháng có mua.** “Trong 12 tháng có nhãn, 10.411 khách đã mua ít nhất một lần. Trong số này, 8.496 khách, khoảng 81,6%, chỉ có đúng một tháng mua. Vì vậy, em xem cả lịch sử mua và các tín hiệu từ khách chưa từng mua trong dữ liệu.” [Lượng khách mua và số tháng mua](index.html#slide-5)
5. **Tỷ lệ mua và chỉ số.** “Nhãn H=1 thường chỉ có khoảng 1% ca mua mỗi tháng. H=3 tính khách có mua ở bất cứ tháng nào trong cửa sổ ba tháng. PR-AUC cho biết chất lượng xếp hạng trên lớp mua hiếm. Lift@1% cho biết tỷ lệ mua trong 1% khách điểm cao nhất gấp bao nhiêu lần tỷ lệ mua toàn tệp tại cùng mốc.” [Tỷ lệ mua hàng theo tháng](index.html#slide-metrics)
6. **Mua lại và bán chéo.** “Trong số khách mua tháng 01/2023, 42,4% đã từng mua ở một tháng trước đó và 5,2% mua ngay tháng liền trước. Ma trận bên cạnh đọc theo hàng là sản phẩm đã mua và theo cột là sản phẩm mua tháng tới.” [Tỷ lệ quay lại mua hàng và bán chéo](index.html#slide-4)
7. **RFM.** “Nhóm mua có trung vị 0,74 ngày kể từ giao dịch gần nhất, so với 2,70 ngày ở nhóm không mua. Số giao dịch tháng trước lần lượt là 20 và 6. Monetary dùng `amount` của mã tiền tệ 11.” [RFM theo nhóm mua và không mua](index.html#slide-6)
8. **Tần suất, thâm niên và đà giao dịch.** “Ở nhóm có tần suất cao nhất, tỷ lệ mua là 2,44% với khách có lịch sử 1–6 tháng và 1,84% với khách có lịch sử từ 13 tháng. Đà giao dịch bổ sung góc nhìn bằng cách so hoạt động tháng vừa rồi với lịch sử của chính khách đó.” [Frequency, Tenure và Momentum](index.html#slide-11)
9. **Loại giao dịch mới.** “Nhóm phát sinh từ hai loại giao dịch mới trong tháng trước có tỷ lệ mua 5,55%, so với mức chung 1,14%, nhưng chỉ chiếm 2,3% quan sát. Đây là một nhóm nhỏ có tín hiệu đáng chú ý.” [Đa dạng loại giao dịch](index.html#slide-13)
10. **GEO.** “Số vùng GEO cao hơn đi cùng tỷ lệ mua cao hơn trên cả ba cấp Geohash. Mức lift cao nhất được hiển thị là 1,35×, nên em xem GEO là tín hiệu bổ trợ.” [Số vùng GEO và tỷ lệ mua](index.html#slide-7)
11. **Giờ hội thoại.** “Dữ liệu gốc ghi theo UTC. Em quy đổi sang giờ Moscow, UTC+3, để đọc nhịp hoạt động và xác định ranh giới tháng nhất quán.” [Thời điểm tương tác hội thoại](index.html#slide-8)
12. **Khách chưa có giao dịch.** “Trong 84.670 quan sát khách–tháng chưa có TRX trước cutoff, nhóm có DIALOG tháng trước chiếm 3,4% và có tỷ lệ mua tháng tới 9,41%. Nhóm chưa có log nào trước cutoff có tỷ lệ mua 0,96%.” [Nhóm không có giao dịch](index.html#slide-9)
13. **DIALOG theo nhóm TRX.** “Với khách chưa từng mua và có 1–9 TRX, tỷ lệ mua là 0,20% khi thiếu hội thoại tháng trước và 3,35% khi có hội thoại. Đây là tương quan quan sát được. Một phần hội thoại có thể phản ánh nhu cầu đã hình thành hoặc bước xác nhận đơn.” [Hội thoại theo nhóm TRX](index.html#slide-10)

**Câu chuyển.** “Các biểu đồ vừa rồi chủ yếu mô tả khả năng mua trong một tháng. Tiếp theo, em dùng các tín hiệu có sẵn trước cutoff để dự báo trong cửa sổ ba tháng và kiểm tra theo đúng thứ tự thời gian.”

## Thiết kế mô hình và chọn cấu hình

14. **Chia dữ liệu H=3.** “Tại mốc T, đầu vào chỉ dùng thông tin có trước 00:00 ngày đầu tháng theo giờ Moscow. Nhãn H=3 là có ít nhất một lần mua trong T, T+1 hoặc T+2. Tháng 02/2022 cung cấp lịch sử nhãn ban đầu. Em chọn cấu hình trên các mốc 06–08/2022, khóa cấu hình rồi chấm Test ở mốc 11/2022, với cửa sổ nhãn đến hết 01/2023.” [Cách chia Train, Validation và Test](index.html#slide-split-oot)
15. **Bốn baseline.** “Tỷ lệ mua nền cho cùng một điểm với mọi khách. Luật RFM đưa ra một cách xếp hạng dễ giải thích. CatBoost-b và LightGBM-b cho biết hai họ mô hình học được thêm gì từ cùng bộ 112 biến.” [Các baseline và lý do lựa chọn](index.html#slide-baseline-intro)
16. **112 biến cơ bản.** “Baseline có 72 biến TRX, 24 GEO, 8 DIALOG và 8 biến lịch sử mua. Một ví dụ là các thống kê giao dịch theo cửa sổ 30, 90 và 180 ngày trước cutoff.” [Các biến cơ bản](index.html#slide-14)
17. **Kết quả baseline.** “Trung bình qua ba mốc Validation, LightGBM-b đạt PR-AUC 0,07688 và Lift@1% 4,45×. Luật RFM đạt 0,05310 và 3,21×. Đây là mốc để đánh giá giá trị của biến bổ sung.” [So sánh baseline](index.html#slide-15)
18. **Bốn nhóm biến bổ sung.** “U1 mở rộng lịch sử mua theo từng sản phẩm. U2 thêm các cửa sổ hành vi ngắn, thâm niên và độ gần hội thoại. U3 thử tín hiệu từ EDA và tương tác đa nguồn. U4 thử biểu diễn nội dung hội thoại từ embedding.” [Nhóm biến nâng cao](index.html#slide-18)
19. **Từ ứng viên đến 224 biến.** “Trên mẫu train tháng 03–05, em lọc biến thưa, hằng số, biến đại diện cho tháng và biến gần trùng. Sau bước lọc có 341 ứng viên tính cả 112 biến BASE. Khi thêm từng khối trên Validation, PR-AUC tăng với U1 và U2, nên cấu hình cuối giữ 32 biến U1 và 80 biến U2. U3 và U4 làm PR-AUC giảm nhẹ trong phép thử này.” [Từ sàng lọc đến tập 224 biến](index.html#slide-19)
20. **Kết quả theo từng mốc Validation.** “Kết quả tốt nhất thay đổi theo tháng. CatBoost-u có PR-AUC cao nhất trong ba cấu hình hiển thị ở tháng 07. LightGBM-u dẫn đầu tháng 08 với PR-AUC 0,08772 và Lift@1% 5,51×.” [So sánh qua từng mốc Validation](index.html#slide-20)

**Câu chuyển.** “Sau khi khóa bộ biến và cấu hình bằng Validation, em chấm trên mốc tháng 11 để xem phần cải thiện có giữ được ngoài thời gian hay không.”

## Kết quả và kết luận

21. **Kết quả Locked OOT.** “Trong 100.224 khách được chấm tại mốc tháng 11, có 2.173 khách mua trong ba tháng, tương đương 2,17%. Với LightGBM, PR-AUC tăng từ 0,07878 lên 0,08843 và Lift@1% từ 7,36× lên 8,65×. Với CatBoost, hai chỉ số tăng từ 0,08029 lên 0,09175 và từ 7,13× lên 8,78×. Trong top 1% của CatBoost-u, khoảng 19,04% khách thực sự mua.” [Update trên Test 11/2022](index.html#slide-21)
22. **Xếp hạng và hiệu chỉnh xác suất.** “Khi chia điểm của từng mô hình thành năm nhóm, tỷ lệ mua thực tế tăng từ khoảng 0,4% ở nhóm thấp nhất lên 6,4% ở nhóm cao nhất. Ở nhóm cao nhất, điểm dự báo trung bình khoảng 7,7%. Mô hình phân tầng được khách, đồng thời xác suất dự báo còn cao hơn mức quan sát.” [Xác suất dự báo và tỷ lệ mua thực tế](index.html#slide-pred-actual)
23. **Đọc TreeSHAP.** “Mỗi chấm là một khách trong mẫu giải thích của LightGBM-u. Vị trí ngang cho biết biến đẩy điểm lên hay xuống. Các hàng được xếp theo độ lớn đóng góp tuyệt đối trung bình. Ba tín hiệu dễ đọc là độ gần giao dịch, thâm niên và độ gần hội thoại.” [TreeSHAP của LightGBM-u](index.html#slide-24)
24. **Đóng góp của DIALOG.** “Em bỏ các cột có nguồn gốc DIALOG khỏi danh sách biến đã chốt và huấn luyện lại với cấu hình đã khóa. PR-AUC của cả hai mô hình tăng khoảng 0,001 khi có DIALOG, với khoảng tin cậy 95% của chênh lệch còn chứa 0. Lift@1% tăng ở LightGBM-u và giảm nhẹ ở CatBoost-u. Kết quả đo phần đóng góp của DIALOG trong cấu hình này.” [So sánh có và không có DIALOG](index.html#slide-no-dialog)
25. **Chốt bài.** “Bộ 224 biến cải thiện xếp hạng trong kỳ Test tháng 11. Để dùng xác suất cho kế hoạch kinh doanh, bước tiếp theo là hiệu chỉnh trên Validation. Để đo thêm bao nhiêu khách mua nhờ chiến dịch, cần A/B test có nhóm đối chứng.” [Hướng phát triển](index.html#slide-25)

## Phụ lục khi được hỏi

26. **Xáo nhãn.** Trong thử nghiệm H=1 của Notebook 16, ROC-AUC sau khi xáo nhãn train hoặc nhãn đánh giá đều về gần 0,50. Dùng kết quả như một kiểm tra tính hợp lý của thử nghiệm H=1. [Xáo nhãn](index.html#slide-27)
27. **Độ trễ DIALOG.** Trong thử nghiệm H=1, PR-AUC giảm từ 0,04205 xuống 0,03315 khi lùi mốc lấy DIALOG từ 0 đến 14 ngày. Kết quả mô tả độ nhạy của mô hình với tín hiệu hội thoại gần cutoff. [Độ trễ DIALOG](index.html#slide-16)
28. **Kết quả theo nhóm khách.** Notebook 16 gộp ba mốc Test H=1 và tính Top 1% trong từng nhóm. Với nhóm 0 TRX nhưng có DIALOG trong 90 ngày, PR-AUC tăng trong khi Lift@1% giảm. Nhóm này chỉ có 55 lượt mua. [Hiệu năng theo nhóm khách](index.html#slide-22)

## Câu hỏi thường gặp

**Lift 8,78× có nghĩa là gọi điện giúp tăng doanh số 8,78 lần?** Lift so sánh 19,04% tỷ lệ mua quan sát được trong top 1% của CatBoost-u với khoảng 2,17% toàn tệp Test. Để đo phần tăng do gọi điện, cần so sánh với nhóm đối chứng trong chiến dịch.

**Vì sao train đến tháng 08 mà Test bắt đầu tháng 11?** Nhãn của mốc train 08/2022 dùng dữ liệu mua 08–10/2022. Test tại mốc 11/2022 dùng cửa sổ nhãn 11/2022–01/2023. Tháng 09 và 10 được bỏ qua với vai trò mốc dự báo trong lượt Test này.

**Kết quả OOT có nói được gì về khách hoàn toàn mới?** OOT ở Notebook 17 kiểm tra một kỳ tương lai trên toàn bộ tệp. Một khách có thể xuất hiện ở cả train lẫn test tại các mốc khác nhau. Hiệu năng trên khách hoàn toàn mới cần một thiết kế đánh giá giữ riêng khách hàng.

**Nếu triển khai ở nơi thiếu hẳn DIALOG thì sao?** Phép thử hiện tại giữ quy trình chọn biến và cấu hình của mô hình đầy đủ. Để ước tính hiệu năng khi nguồn DIALOG vắng ngay từ đầu, cần chạy lại chọn biến, tinh chỉnh và huấn luyện chỉ với các nguồn còn có thể sử dụng.

## Tài liệu đối chiếu

- [Notebook 17 — H=3 và Locked OOT tháng 11/2022](../../notebooks/models/17_h3_burnin1_from_nb16_colab.ipynb)
- [Notebook 16 — H=1 và các kiểm tra trong phụ lục](../../notebooks/models/16_h1_baseline_to_update_colab.ipynb)
