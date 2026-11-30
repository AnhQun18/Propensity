"""Build a Vietnamese, 16:9 process presentation from the H3 report."""
from pathlib import Path
import re
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, Table, TableStyle
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor, white
from reportlab.lib.utils import ImageReader

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'output/pdf/H3_PROPENSITY_QUY_TRINH.pdf'
OUT.parent.mkdir(parents=True, exist_ok=True)
pdfmetrics.registerFont(TTFont('Segoe', 'C:/Windows/Fonts/segoeui.ttf'))
pdfmetrics.registerFont(TTFont('SegoeBold', 'C:/Windows/Fonts/segoeuib.ttf'))
pdfmetrics.registerFontFamily('Segoe', normal='Segoe', bold='SegoeBold')
W,H=960,540
NAVY='#112A43'; TEAL='#008B8B'; INK='#253B50'
c=canvas.Canvas(str(OUT),pagesize=(W,H))
c.setTitle('Propensity H=3 - Quy trình thực hiện và kết quả')
c.setAuthor('VSF')
pages=[]
def para(text,x,y,w,size=19,color=INK,bold=False):
    p=Paragraph(text,ParagraphStyle('p',fontName='SegoeBold' if bold else 'Segoe',fontSize=size,leading=size*1.38,textColor=HexColor(color)))
    _,h=p.wrap(w,500)
    p.drawOn(c,x,y-h)
    return y-h
def begin(title,section='QUY TRÌNH THỰC HIỆN'):
    c.setFillColor(HexColor('#F6F8FA')); c.rect(0,0,W,H,fill=1,stroke=0)
    c.setFillColor(HexColor(TEAL)); c.rect(40,H-48,34,4,fill=1,stroke=0)
    para(section,88,H-32,810,11,TEAL,True)
    para(title,40,H-68,880,28,NAVY,True)
    pages.append(title)
def end(note='Nguồn: H3_PROPENSITY_REPORT.md, 27/11/2026'):
    c.setStrokeColor(HexColor('#D7E0E7')); c.line(40,36,920,36)
    para(note,40,27,830,9,'#657789')
    para(f'{len(pages):02}',884,28,40,11,TEAL,True)
    c.showPage()
def slide(title,items,section='QUY TRÌNH THỰC HIỆN',note=None):
    begin(title,section); y=414
    for head,body in items:
        y=para(head,42,y,870,19,TEAL,True)-7
        y=para(body,42,y,862,17)-20
    assert y>=44,(title,y)
    end(note or 'Nguồn: H3_PROPENSITY_REPORT.md, 27/11/2026')
def table(title,headers,rows,widths=None,note=None,size=14):
    begin(title,'KẾT QUẢ VÀ BẰNG CHỨNG')
    widths=widths or [880/len(headers)]*len(headers)
    sty=ParagraphStyle('cell',fontName='Segoe',fontSize=size,leading=size*1.3,textColor=HexColor(INK))
    def cell(t): return Paragraph(str(t),sty)
    data=[[cell('<b>'+str(v)+'</b>') for v in headers]]+[[cell(v) for v in row] for row in rows]
    t=Table(data,colWidths=widths)
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),HexColor('#DCEDEC')),('ROWBACKGROUNDS',(0,1),(-1,-1),[white,HexColor('#EDF2F6')]),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),10),('RIGHTPADDING',(0,0),(-1,-1),10),('TOPPADDING',(0,0),(-1,-1),10),('BOTTOMPADDING',(0,0),(-1,-1),10)]))
    _,h=t.wrap(880,380); assert h<370,(title,h)
    t.drawOn(c,40,414-h)
    if note: para(note,42,414-h-15,870,13)
    end()
def figure(title,name,caption):
    begin(title,'BIỂU ĐỒ TỪ BÁO CÁO')
    img=ImageReader(str(ROOT/'outputs/h3_propensity/figures'/name)); iw,ih=img.getSize()
    scale=min(880/iw,330/ih); dw,dh=iw*scale,ih*scale
    c.drawImage(img,40+(880-dw)/2,85+(330-dh)/2,dw,dh)
    para(caption,40,75,880,13)
    end()

slide('Dự đoán xu hướng mua sản phẩm ngân hàng',[
('Propensity H=3', 'Quy trình từ thiết kế mục tiêu, chuẩn bị dữ liệu và kiểm soát rò rỉ đến chọn mô hình và đề xuất triển khai.'),
('100.224 khách hàng · 3 nguồn hành vi', 'TRX, GEO và DIALOG kết hợp lịch sử mua đã đóng trước thời điểm dự đoán.'),
('Kết quả nổi bật trên OOT 2022-11', 'M5: ROC-AUC 0,7756 và Lift@5% 5,01x. B5: PR-AUC 0,08844 và Lift@1% 8,31x.')], 'BÁO CÁO DỰ ÁN · 27/11/2026')
slide('Toàn bộ công việc theo một quy trình thống nhất',[
('01–03. Thiết kế và xây dựng dữ liệu', 'Chốt bài toán H=3. Quy định cutoff, chia khách hàng và lịch train/validation/OOT. Tổng hợp dữ liệu lịch sử.'),
('04–06. Xây mốc so sánh và cải tiến', 'Huấn luyện 5 baseline. Kiểm chứng 6 nhóm cảnh báo. Chuyển phát hiện EDA thành đặc trưng mới.'),
('07–09. Khóa cấu hình và đánh giá', 'Chọn 150 biến, tuning và khóa ensemble trên Val. Chấm OOT, bootstrap và kiểm tra độ ổn định. Đề xuất vận hành.')])
slide('01. Chốt mục tiêu dự đoán tại đầu mỗi tháng',[
('Nhãn H=3', 'y_h3(s) = max(y_any[s], y_any[s+1], y_any[s+2]). Dương tính khi mua ít nhất một trong bốn sản phẩm trong ba tháng.'),
('Snapshot trượt một tháng', 'Mỗi dòng tương ứng một khách hàng tại cutoff s = ngày 01 lúc 00:00 theo giờ Moscow (UTC+3).'),
('Ví dụ OOT tháng 11/2022', 'Dùng thông tin sẵn có trước 01/11/2022 để dự đoán mua trong 11/2022, 12/2022 và 01/2023.')])
table('02. Xác định phạm vi dữ liệu đầu vào',['Nguồn','Quy mô','Bắt đầu lịch sử'],[
['Nhãn khách hàng','100.224 khách × 12 tháng = 1.202.688 khách–tháng','02/2022–01/2023'],
['TRX','38.764.930 sự kiện giao dịch','01/2021'],['GEO','66.295.724 sự kiện vị trí','12/2021'],['DIALOG','217.205 sự kiện hội thoại','02/2021']], [220,440,220], 'Dùng toàn bộ lịch sử trước cutoff. Không đồng nhất tuổi quan sát giữa các nguồn.')
slide('03. Áp dụng quy tắc dữ liệu đúng thời điểm',[
('Sự kiện phải có trước cutoff', 'Chuyển event_time_utc sang MSK (+3 giờ), sau đó lọc cứng event_time_msk &lt; cutoff. Không dùng sự kiện tại hoặc sau cutoff.'),
('Lịch sử mua prior_* chỉ dùng nhãn đã đóng', 'Dùng nhãn một tháng t ≤ s−1 khi nhãn sẵn sàng. Ở 02/2022, prior_months_observed = 0 và tỷ lệ/recency giữ NaN.'),
('Tách khách hàng trong từng lượt đánh giá', '5-fold Out-of-Client: train trên fold khác k, dự đoán khách hàng fold k. PCA cũng fit riêng trong tập train của fold.')])
table('04. Thiết kế lịch đánh giá và embargo hai tháng',['Kỳ đánh giá','Tháng snapshot train','Phạm vi'],[
['Val 05/2022','02/2022','Lượt trượt 1'],['Val 06/2022','02–03/2022','Lượt trượt 2'],['Val 07/2022','02–04/2022','Lượt trượt 3'],['Val 08/2022','02–05/2022','Lượt trượt 4'],['Locked OOT 11/2022','02–08/2022','100.224 khách, 2.173 dương']], [230,300,350], 'Snapshot 09–10/2022 có nhãn chạm OOT nên cách ly. Điều kiện: tháng train + 2 &lt; tháng đánh giá.',14)
slide('05. Xây dựng snapshot và kiểm tra ràng buộc',[
('Stage 1: bổ sung dữ liệu và nhãn', 'Build delta tháng 02, 03 cùng y_h3 và prior_* bằng DuckDB local: 201,4 giây.'),
('Quy mô đánh giá', 'Validation 05–08/2022 có 400.896 dòng. OOT 11/2022 có tỷ lệ dương 2,168%, Top-1% chọn K = 1.003 khách.'),
('Kiểm tra tự động', 'Báo cáo ghi nhận 4/4 unit test chống rò rỉ đạt yêu cầu trong tests/test_h3_leakage_guards.py. Khóa feature, tham số và blend trên Val trước khi chấm OOT.')])
table('06. Tạo năm baseline trên cùng bộ 50 biến',['Mô hình','Vai trò','Seeds'],[
['B1: Rule Prior + RFM','Mốc quy tắc nghiệp vụ','1'],['B2: Logistic Regression','Mốc tuyến tính L2, chuẩn hóa float32','1'],['B3: LightGBM','Mốc cây phi tuyến trên CPU','3'],['B4: XGBoost GPU','Đối chiếu họ cây hist trên T4','3'],['B5: CatBoost GPU','Mốc cây đối xứng trên T4','3']], [310,470,100], 'Bộ chung: 13 prior_* + 9 DIALOG + 20 TRX + 7 GEO + 1 cold_start.')
table('07. Kết quả baseline xác lập mốc cần vượt',['Model','Val PR-AUC','OOT PR-AUC','OOT Lift@1%','OOT ROC-AUC'],[
['B1','0,06794','0,06197','5,61x','0,7002'],['B2','0,07652','0,07547','6,71x','0,7613'],['B3','0,07674','0,08398','7,96x','0,7702'],['B4','0,07641','0,08454','8,09x','0,7699'],['B5','0,07834','0,08844','8,31x','0,7703']], note='B5 so với B2: PR-AUC +17,2% và Lift@1% +23,7%, p_holm &lt; 0,001.')
slide('08. Kiểm chứng DIALOG, độ trễ nhãn và overlap',[
('V1. DIALOG gần cutoff', 'PR-AUC tham chiếu 0,07851. Trễ 7/14 ngày còn 0,07605/0,07628. Bỏ DIALOG còn 0,07507. Kết quả ủng hộ giữ tín hiệu hành vi.'),
('V2a. Nhãn prior_* có sẵn muộn', 'Trễ một tháng: PR-AUC 0,07547, Lift@1% 4,38x. Bỏ prior_*: 0,07124 và 4,10x. Cần xác nhận SLA nhãn trước triển khai.'),
('V2b. Nhãn H=3 chồng lấn', 'Đánh giá 08/2022: rolling step=1 đạt PR-AUC 0,08431, non-overlap 02/05 đạt 0,08669. Thử nghiệm này không cho thấy rolling làm tăng điểm giả.')])
slide('09. Kiểm chứng múi giờ, tenure và GEO drift',[
('V3. UTC so với MSK', 'Hai bản TRX-RFM cùng PR-AUC 0,05807. Lift@1% lần lượt 3,18x và 3,20x. Ảnh hưởng biên múi giờ rất nhỏ trong thử nghiệm.'),
('V4. Lịch sử TRX bị cắt bên trái', 'Chặn tenure tại 365 ngày nâng PR-AUC lên 0,07935 và Lift@1% 5,09x. Đưa cap365 vào Stage 2.'),
('V5. GEO bắt đầu muộn và nhóm đặc biệt', 'Bỏ geohash thô đạt PR-AUC 0,07910. Nhóm không TRX 90 ngày nhưng có DIALOG 30 ngày: n=1.733, tỷ lệ mua H=3 là 11,66%. Tạo tuổi quan sát và tương tác.')])
slide('10. Kiểm tra nhãn xáo trộn để tìm dấu hiệu rò rỉ',[
('V6. Các phép kiểm tra', 'Xáo nhãn train trên Val/OOT, xáo nhãn đánh giá OOT và kiểm tra mô hình M3 với 150 biến.'),
('Kết quả quay về gần ngẫu nhiên', 'ROC-AUC trong khoảng 0,4929–0,5141. Khi xáo nhãn đánh giá OOT: PR-AUC 0,02125, Lift@1% 0,97x, gần tỷ lệ nền 0,02168.'),
('Cách diễn giải', 'Các kiểm tra chưa phát hiện bằng chứng rò rỉ trong các kịch bản đã thử. Kết quả này không phải bảo đảm tuyệt đối cho mọi rủi ro dữ liệu hoặc hệ thống production.')])
figure('Tổng hợp kiểm chứng các cảnh báo','03_warnings_verification_panel.png','Đọc cùng các slide 08–10. Các phép thử có tập biến và lịch đánh giá khác nhau.')
slide('11. Chuyển phát hiện EDA thành thiết kế đặc trưng',[
('DIALOG và tương tác đa nguồn', 'DIALOG gần là tín hiệu mạnh. Nhóm 0-TRX × DIALOG có tỷ lệ mua cao. Tạo recency, burst, embedding và các cờ tương tác.'),
('TRX phi tuyến và đuôi amount dài', 'Tỷ lệ mua theo mức TRX 0 / 1–9 / 10–99 / ≥100: 1,41% / 0,76% / 0,59% / 1,48%. Tạo regime, log và thước đo đa dạng.'),
('Nguồn có thời gian bắt đầu khác nhau', 'Chuẩn hóa theo tuổi quan sát, bổ sung cap365, entropy và novelty GEO. Các tỷ lệ EDA gốc và tỷ lệ H=3 thuộc bối cảnh nhãn khác nhau, cần đọc riêng.')])
slide('12. Engineering DIALOG và embedding theo fold',[
('Độ mới và cường độ hội thoại', 'Count 7/14 ngày, có hội thoại tháng lịch trước, số tháng active. Recency exp(−d/14), exp(−d/45), burst 7d/30d và 30d/90d.'),
('Nhịp hội thoại', 'Mean, std, max khoảng cách giữa sự kiện trong 90 ngày giúp mô tả mức độ đều đặn và các đợt hoạt động.'),
('Ngữ nghĩa và độ trôi', 'PCA trên embedding 90d và toàn lịch sử, within-std, norm ratio và L2 drift. Fit PCA chỉ trên train của từng fold để tránh dùng dữ liệu đánh giá.')])
slide('13. Engineering GEO và TRX từ hành vi thực tế',[
('GEO: đa dạng, mới lạ và mật độ', 'Shannon entropy geohash 4/5/6 trong 30/90 ngày. Count geohash mới, gh6/gh4, recency exp, khoảng cách sự kiện và events/active-day.'),
('TRX: chế độ hoạt động và đuôi phân phối', 'Cờ regime 0, 1–9, 10–99, ≥100 giao dịch. Log max trừ log median, tỷ lệ ngoại tệ và số currency giúp giảm ảnh hưởng đuôi cực dài.'),
('TRX: thay đổi và tính đa dạng', 'Event subtype/destination mới trong 30 ngày, entropy loại giao dịch, tỷ trọng giao dịch 90d trên toàn lịch sử và dormant-days gap.')])
slide('14. Engineering tuổi quan sát và tương tác',[
('Tuổi quan sát và tenure', 'obs_age_days_trx/geo/dlg, trx_tenure_frac_of_obs, trx_all_days_since_first_event_cap365.'),
('Tương tác đa nguồn', 'zero_trx_90d_x_dialog_30d, zero_trx_all_x_dialog_30d, zero_trx_x_geo_30d, geo_30d_x_dialog_30d và source_bitmask_30d/90d.'),
('Prior theo mức độ quan sát', 'prior_buy_rate_per_obs_mo, tỷ lệ p1…p4, prior_recency_exp và dialog_recency_x_prior_recency. Kết quả: 123 biến mới/mở rộng, 272 ứng viên trên 801.792 dòng.')])
slide('15. Chọn 150 biến chỉ bằng Validation',[
('Lọc ứng viên', 'Loại biến hằng số, biến thiếu &gt;99,95% và prior_delay1m_*. Kho ban đầu có 239 biến bảng và 33 biến embedding.'),
('Xếp hạng đồng thuận và khử trùng lặp', 'Kết hợp XGBoost Gain, CatBoost Importance và Val Permutation Drop theo PR-AUC/Lift@1%. Với |Spearman r| &gt;0,96, giữ biến có hạng tốt hơn.'),
('Khóa danh sách', 'Giữ 18 biến neo EDA/Prior, bổ sung đến đủ 150: 129 biến bảng và 21 biến embedding (19 PCA, norm ratio, L2 drift). Thời gian 559 giây.')])
figure('Các đặc trưng dẫn đầu thứ hạng trên Val','04_top_eda_features_importance.png','TRX về tỷ trọng, recency, đa dạng và tenure dẫn đầu. DIALOG recency và prior rate bổ sung tín hiệu.')
table('16. Tuning cấu hình trên Val 07–08/2022',['Mô hình','Cấu hình tốt nhất trong grid','PR-AUC / Lift@1%'],[
['CatBoost','depth=6, l2=30, lr=0,03, spw=3, iterations=1200, early stopping=80','0,08523 / 5,77x'],
['XGBoost','depth=5, child_weight=60, lambda=25, alpha=5, colsample=0,7, subsample=0,8, lr=0,03, spw=1','0,08274 / 5,30x']], [170,510,200], '12 cấu hình: 6 CatBoost + 6 XGBoost, 826,5 giây. Điểm grid trên 07–08 không so trực tiếp với trung bình Val 05–08.',15)
slide('17. Khóa ensemble trước khi mở OOT',[
('Tìm trọng số trên Validation', 'Thử lưới 48 tổ hợp trọng số với seed 42. Chọn phối hợp xác suất (prob) và lưu locked_ensemble_weights.json.'),
('M5_final_blend_150', '0,50 × CatBoost_150 + 0,30 × LightGBM_150 + 0,20 × XGBoost_150.'),
('Đánh giá kết quả cuối', 'Bảng tổng hợp dùng Val 05–08/2022 và OOT 11/2022. M3, M4, M5 dùng 3 seeds. Sau khi khóa, OOT dùng để đánh giá và đối chiếu thống kê.')])
figure('18. Theo dõi chất lượng qua các tháng Validation','01_val_rolling_curve_baselines_vs_fe150.png','M5 đạt Val PR-AUC 0,08175, Lift@1% 5,03x và ROC-AUC 0,7370 khi tổng hợp 05–08/2022.')
table('19. Tổng hợp kết quả Stage 2 so với B5',['Model','Val PR','OOT PR','OOT Lift@1%','OOT ROC','LogLoss'],[
['B5: CB-50','0,07834','0,08844','8,31x','0,7703','0,09410'],['M1: LR-150','0,07899','0,07683','6,02x','0,7641','0,09446'],['M2: LGBM-150','0,08117','0,08385','8,00x','0,7747','0,09392'],['M3: XGB-150','0,07898','0,08008','7,20x','0,7720','0,09410'],['M4: CB-150','0,08102','0,08615','8,05x','0,7744','0,12082'],['M5: Blend-150','0,08175','0,08597','7,92x','0,7756','0,10428'],['M6: No prior','0,07727','0,07295','5,98x','0,7629','0,09518']], [220,132,132,132,132,132], 'M4/M5 dùng trọng số lớp nên cần đánh giá hiệu chuẩn. LogLoss thấp hơn là tốt hơn.',13)
figure('20. Đối chiếu OOT và khoảng tin cậy 95%','02_oot_test_2022_11_model_comparison_ci.png','B5 dẫn PR-AUC và Lift@1% về điểm số. M5 dẫn ROC-AUC trong bảng tổng hợp.')
table('21. Kiểm định chênh lệch bằng bootstrap theo khách',['Cặp so sánh','Δ PR-AUC / p_holm','Δ Lift@1% / p_holm','Δ ROC-AUC / p'],[
['M5 so với B2','+0,01050 / &lt;0,001','+1,21x / 0,066','+0,01429 / &lt;0,001'],['M5 so với B5','−0,00247 / 0,708','−0,38x / 0,636','+0,00531 / &lt;0,001'],['M4 so với B5','−0,00230 / 0,708','−0,26x / 0,636','+0,00415 / &lt;0,001'],['M3 so với M6','+0,00712 / &lt;0,001','+1,23x / &lt;0,001','+0,00909 / &lt;0,001']], [220,220,220,220], '1.000 paired client-cluster bootstrap, hiệu chỉnh Holm-Bonferroni. M5 so B2 chưa đạt ý nghĩa 5% về Lift@1% sau hiệu chỉnh.',13)
table('22. Độ ổn định OOT của M5 theo năm fold',['Fold','Khách / dương','PR-AUC','ROC-AUC','Lift@1%','Lift@5%'],[
['0','20.328 / 457','0,09663','0,7724','9,16x','4,99x'],['1','19.902 / 414','0,07751','0,7726','5,77x','5,45x'],['2','19.917 / 453','0,09654','0,7779','9,01x','5,21x'],['3','20.017 / 433','0,08990','0,7851','7,82x','5,54x'],['4','20.060 / 416','0,08019','0,7712','8,16x','4,23x']], [80,240,140,140,140,140], 'Seed 42. ROC-AUC ổn định hơn Lift@1%. Fold 1 có Lift@1% thấp nhất, cần theo dõi biến động nhóm đuôi.')
table('23. Quy đổi chất lượng xếp hạng sang quy mô chọn',['Ngân sách chọn','Mô hình và Lift OOT','Diễn giải'],[
['Top 0,5%','M5: 9,62x','Precision xấp xỉ 20,9%'],['Top 1%','B5: 8,31x; M5: 7,92x','B5 khoảng 181 người mua / 1.003 khách'],['Top 5%','M5: 5,01x; B5: 4,94x','M5 bao phủ khoảng 25,1% người mua']], [190,300,390], 'Precision ≈ Lift × tỷ lệ nền 2,168%. Đây là khả năng tìm người mua trong dữ liệu lịch sử, chưa đo tác động tăng thêm của chiến dịch.',16)
table('24. Thời gian thực thi và tối ưu tài nguyên',['Công việc','Môi trường','Thời gian'],[
['Stage 1 delta','Local DuckDB','201,4s (~3,4 phút)'],['Stage 2 feature engineering','Local DuckDB','703,2s (~11,7 phút)'],['Feature selection / tuning grid','Colab T4','559,0s / 826,5s'],['M1 Logistic Regression','CPU, float32 in-place','153,5s (~2,6 phút)'],['M2 LightGBM','2 vCPU, max_bin=127, colsample=0,4','1.808,2s (~30,1 phút)'],['M3 XGBoost / M4 CatBoost','GPU T4, mỗi seed','551–566s / 634–641s']], [310,340,230], 'LightGBM hơi vượt mục tiêu 30 phút. Các thời gian mô hình gồm Val + OOT cho một seed.',13)
slide('25. Chọn mô hình theo phạm vi chiến dịch',[
('M5 cho xếp hạng toàn hệ thống và Top-5%', 'ROC-AUC 0,7756, Lift@5% 5,01x. Cải thiện ROC-AUC có ý nghĩa so với B5. PR-AUC/Lift@1% chưa khác biệt có ý nghĩa.'),
('B5 làm challenger gọn cho Top-1%', '50 biến, OOT PR-AUC 0,08844 và Lift@1% 8,31x. Ít biến hơn giúp đơn giản hóa pipeline, nhưng cần đo trực tiếp độ trễ và chi phí vận hành.'),
('Giới hạn bằng chứng', 'Locked OOT hiện có một tháng snapshot. Khác biệt nhỏ về Lift@0,5%/5% chưa có kiểm định riêng trong báo cáo. Chưa có thử nghiệm uplift hoặc A/B thực tế.')])
slide('26. Điều kiện triển khai và công việc tiếp theo',[
('Xác nhận thời điểm sẵn sàng dữ liệu', 'Kiểm tra SLA nhãn prior_* trước ngày 01. Nếu trễ, dùng biến thể prior_delay_1m và đánh giá lại theo dữ liệu thực tế.'),
('Hiệu chuẩn xác suất trên dữ liệu phù hợp', 'Thử Platt/Isotonic cho M4/M5 rồi đánh giá lại LogLoss và calibration. Nếu đổi scale_pos_weight về 1, cần huấn luyện và kiểm định lại.'),
('Duy trì quy tắc retrain và giám sát', 'Giữ embargo hai tháng với H=3. Theo dõi chất lượng theo tháng, drift và Top-k. Xác nhận hiệu quả kinh doanh qua thử nghiệm có đối chứng trước khi mở rộng.')])
slide('27. Hồ sơ để tái lập và bàn giao',[
('Thiết kế và dữ liệu', 'configs/h3_propensity_spec.json; src/scripts/build_h3_stage1_delta.py; src/scripts/build_h3_stage2_eda_fe.py; tests/test_h3_leakage_guards.py.'),
('Huấn luyện và cấu hình đã khóa', 'run_h3_colab_stage1_baselines_and_verify.py; run_h3_colab_stage2_fe150_and_final.py; fe_h3_150_locked.json; locked_ensemble_weights.json.'),
('Nguồn kết quả', 'H3_PROPENSITY_REPORT.md; outputs/h3_propensity/metrics/; outputs/h3_propensity/figures/. Slide trình bày lại số liệu đã báo cáo, không chạy lại huấn luyện.')])
c.save()
print(f'Created {OUT}, {len(pages)} slides')
# Structural QA and contact sheets for visual review.
from pypdf import PdfReader
from PIL import Image, ImageOps, ImageDraw
import pypdfium2 as pdfium
reader=PdfReader(str(OUT)); assert len(reader.pages)==len(pages)
qa=ROOT/'tmp/pdfs/h3_process_review'; qa.mkdir(parents=True,exist_ok=True)
doc=pdfium.PdfDocument(str(OUT))
for start in range(0,len(pages),9):
    sheet=Image.new('RGB',(1440,870),'#dce1e6')
    for idx in range(start,min(start+9,len(pages))):
        im=doc[idx].render(scale=0.5).to_pil().convert('RGB')
        sheet.paste(im,((idx-start)%3*480,(idx-start)//3*290))
    sheet.save(qa/f'contact_{start//9+1}.png')
for idx in [0,5,22,24,27]:
    doc[idx].render(scale=1.3).to_pil().save(qa/f'slide_{idx+1:02}.png')
print('QA: page count, text layout bounds, and render complete')
