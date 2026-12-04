# Báo Cáo Kỹ Thuật Toàn Diện — H=3 Kho Biến Rộng & Hai Test Rolling (`LABELS_READY_NEXT_MONTH = True`, `lag = 0`)

## Kết quả H3 Baselines (175 biến & 211 biến B0 H4) & Đối chiếu với H4 · 01/12/2026

Lượt chạy [`notebooks/models/14_h3_wide_rolling_colab.ipynb`](../../notebooks/models/14_h3_wide_rolling_colab.ipynb) (commit `c7fb30c`, GPU Tesla T4, run `c90657c932fdf55e2bea`) đánh giá **7 cấu hình** trên cùng giao thức `LABELS_READY_NEXT_MONTH = True` (`lag = 0`), 5 fold tách khách, `seed = 42`, `400` cây (`depth = 6`, `lr = 0,05`, `l2 = 20`):
- **Bộ 175 biến H3 (`BASELINE_COLUMNS`):** `119` biến `raw_trx_*` + `28` biến `raw_geo_*` (cửa sổ `7/14/30/180/all`) + `28` biến `raw_dialog_*` — **không có** `22` biến `raw_prior_p1..p4_*` và `14` biến `raw_geo_60/90_*`.
- **Bộ 211 biến B0 H4 (`H4_B0_COLUMNS`):** toàn bộ `175` biến trên + `22` `raw_prior_p1..p4_*` + `14` `raw_geo_60/90_*`.
- **`rule` (2 biến):** cộng rank phần trăm `raw_trx_30_count` và `raw_dialog_30_count` (khác `B0_rule` H4 có dùng `prior`).

[Nguồn CSV trích xuất](../../outputs/h3_wide_rolling/baselines_175/) (`baseline_val_metrics.csv`, `baseline_oot_2022-10.csv`, `baseline_oot_2022-11.csv`).

### 1. Validation `05–07/2022` (từng tháng & trung bình 3 tháng)

> **Lưu ý phương pháp:** Các mô hình H3 mới dùng `400` cây trên Val; các dòng đối chiếu H4 (`B0_xgb`, `B0_cat`, `B1 K=34`) trên Val dùng `200` cây (theo `notebooks/15_h4_wide_rolling_colab.ipynb`).

| Nhánh | Mô hình | Số biến | `PR-AUC` (`05 / 06 / 07`) | **Val `PR-AUC` TB** | **Val `Lift@1%` TB** | **Val `ROC-AUC` TB** | Val `LogLoss` TB |
|---|---|---:| :---: | :---: | :---: | :---: | :---: |
| H3 mới | `rule` | 2 | `0,05652 / 0,05926 / 0,05754` | `0,05777` | `3,268×` | `0,63311` | `0,97301` |
| H3 mới | `xgb` | 175 | `0,06951 / 0,07310 / 0,07028` | `0,07096` | `3,740×` | `0,71634` | `0,12763` |
| H3 mới | `cat` | 175 | `0,06992 / 0,07672 / 0,07295` | `0,07320` | `4,113×` | `0,71885` | `0,12790` |
| H3 mới | `lgb` | 175 | `0,06995 / 0,07415 / 0,07184` | `0,07198` | `3,920×` | `0,71722` | `0,12757` |
| H3 mới | `logreg` | 175 | `0,06316 / 0,07516 / 0,07243` | `0,07025` | `4,030×` | `0,70665` | `0,12880` |
| H3 mới | `lgb_211` | 211 | `0,06995 / 0,07707 / 0,07709` | `0,07470` | `4,258×` | `0,71938` | **`0,12720`** |
| H3 mới | `logreg_211` | 211 | `0,06452 / 0,08348 / 0,07769` | `0,07523` | `4,576×` | `0,70945` | `0,12829` |
| H4 (`200v`) | `B0_rule` | 211 | `0,06957 / 0,07154 / 0,06426` | `0,06846` | `4,533×` | `0,64611` | `0,96898` |
| H4 (`200v`) | `B0_xgb` | 211 | `0,06953 / 0,07587 / 0,07269` | `0,07270` | `3,955×` | `0,71905` | `0,12736` |
| H4 (`200v`) | `B0_cat` | 211 | `0,06958 / 0,08325 / 0,07975` | **`0,07753`** | **`4,580×`** | **`0,72336`** | `0,14908` |
| H4 (`200v`) | `B1 K=34` | 34 | — | `0,07662` | `4,507×` | — | — |

### 2. OOT `10/2022` & `11/2022` (cùng 400 cây, cùng lịch fit `02–07` / `02–08`, cùng 5 fold & seed 42)

| Kỳ OOT | Nhánh | Mô hình | Số biến | `PR-AUC` | `Precision@1%` | `Lift@1%` | `ROC-AUC` | `LogLoss` | `Brier` |
|---|---|---|---:| :---: | :---: | :---: | :---: | :---: | :---: |
| `2022-10` | H3 mới | `rule` | 2 | `0,04891` | `9,37%` | `3,965×` | `0,64932` | `0,97638` | `0,32552` |
| `2022-10` | H3 mới | `logreg` | 175 | `0,06733` | `12,26%` | `5,188×` | `0,74922` | `0,10315` | `0,02277` |
| `2022-10` | H3 mới | `cat` | 175 | `0,07213` | `14,16%` | `5,990×` | `0,75332` | `0,10267` | `0,02259` |
| `2022-10` | H3 mới | `lgb` | 175 | `0,07501` | `13,96%` | `5,905×` | `0,75789` | `0,10213` | `0,02256` |
| `2022-10` | H3 mới | `xgb` | 175 | `0,07555` | `14,66%` | `6,200×` | `0,75805` | `0,10209` | `0,02255` |
| `2022-10` | H3 mới | `logreg_211` | 211 | `0,07264` | `12,06%` | `5,104×` | `0,75692` | `0,10278` | `0,02286` |
| `2022-10` | H3 mới | **`lgb_211`** | **211** | **`0,08212`** | **`15,75%`** | **`6,664×`** | **`0,76688`** | **`0,10118`** | **`0,02246`** |
| `2022-10` | H4 | `B1` | 34 | `0,07616` | `14,86%` | `6,285×` | `0,75714` | `0,10214` | `0,02255` |
| `2022-10` | H4 | `B0` | 211 | `0,07928` | `15,65%` | `6,622×` | `0,76358` | `0,10173` | `0,02250` |
| `2022-10` | H4 | `Champion` *(fallback B0)* | 211 | `0,07907` | `15,75%` | `6,664×` | `0,76357` | `0,10174` | `0,02250` |
| `2022-10` | H3 Parallel | `CatBoost thô rộng` | 233 | `0,07958` | `15,55%` | `6,580×` | `0,76490` | `0,10156` | `0,02247` |
| `2022-10` | H3 Parallel | **`Mô hình chốt (TRX+Tương tác)`** | **320** | **`0,08313`** | **`16,15%`** | **`6,833×`** | **`0,76767`** | **`0,10125`** | **`0,02242`** |
| `2022-11` | H3 mới | `rule` | 2 | `0,04860` | `8,77%` | `4,047×` | `0,67560` | `0,97512` | `0,32503` |
| `2022-11` | H3 mới | `logreg` | 175 | `0,06437` | `11,37%` | `5,242×` | `0,74779` | `0,09642` | `0,02091` |
| `2022-11` | H3 mới | `xgb` | 175 | `0,06746` | `12,26%` | `5,656×` | `0,75499` | `0,09604` | `0,02084` |
| `2022-11` | H3 mới | `lgb` | 175 | `0,06889` | `13,26%` | `6,116×` | `0,75536` | `0,09599` | `0,02082` |
| `2022-11` | H3 mới | `cat` | 175 | `0,06987` | `13,86%` | `6,392×` | `0,75347` | `0,09606` | `0,02078` |
| `2022-11` | H3 mới | `logreg_211` | 211 | `0,07445` | `14,16%` | `6,530×` | `0,75931` | `0,09548` | `0,02090` |
| `2022-11` | H3 mới | `lgb_211` | 211 | `0,08105` | `15,95%` | `7,358×` | **`0,76940`** | **`0,09451`** | `0,02066` |
| `2022-11` | H4 | `B1` | 34 | `0,07706` | `15,85%` | `7,312×` | `0,75895` | `0,09531` | `0,02069` |
| `2022-11` | H4 | `B0` | 211 | `0,08574` | `17,35%` | `8,001×` | `0,76783` | `0,09465` | `0,02060` |
| `2022-11` | H4 | `Champion` *(fallback B0)* | 211 | `0,08424` | `17,05%` | `7,863×` | `0,76784` | `0,09468` | `0,02061` |
| `2022-11` | H3 Parallel | `CatBoost thô rộng` | 233 | `0,08676` | `17,85%` | `8,231×` | `0,76960` | `0,09433` | `0,02056` |
| `2022-11` | H3 Parallel | **`Mô hình chốt (TRX+Tương tác)`** | **324** | **`0,08796`** | **`18,74%`** | **`8,645×`** | **`0,77141`** | **`0,09423`** | **`0,02055`** |

### 3. Tổng hợp nhận xét chính (H3 vs H4)
1. **Tác động của 36 biến `raw_prior_p1..p4_*` + `raw_geo_60/90_*`:** Bổ sung 36 biến này vào bộ 175 biến giúp `lgb_211` tăng vọt **`+0,00711` PR-AUC** ở T10 (`0,07501 → 0,08212`) và **`+0,01216` PR-AUC** ở T11 (`0,06889 → 0,08105`), đồng thời `logreg_211` tăng `+0,00531` (T10) và `+0,01008` (T11).
2. **Đối đầu trực tiếp trên cùng bộ 211 biến B0 H4:**
   - **OOT `10/2022`:** `lgb_211` (`0,08212` PR-AUC, `6,664×` Lift@1%) **vượt** `H4 B0` (`0,07928` / `6,622×`) và `H4 Champion` (`0,07907` / `6,664×`).
   - **OOT `11/2022`:** `H4 B0` (`0,08574` PR-AUC, `8,001×` Lift@1%) **vượt** `lgb_211` (`0,08105` / `7,358×`) ở xếp hạng đầu bảng, trong khi `lgb_211` nhỉnh hơn về `ROC-AUC` (`0,76940` vs `0,76783`) và `LogLoss` (`0,09451` vs `0,09465`).
   - `logreg_211` đạt điểm cao bất ngờ trên Val (`0,07523` TB) nhưng tụt rõ khi ra OOT (`0,07264` T10, `0,07445` T11).
3. **Bộ 175 biến H3 so với `H4 B1` (34 biến):** Dù `H4 B1` chỉ dùng `34` biến, do giữ được các biến `raw_prior_*`, `B1` vẫn vượt toàn bộ 5 mô hình 175 biến của H3 ở cả T10 (`0,07616` vs tối đa `0,07555` của `xgb`) và T11 (`0,07706` vs tối đa `0,06987` của `cat`).
4. **So với `Mô hình chốt` H3 Parallel (TRX nâng cao + Tương tác):** `Mô hình chốt` (`0,08313 / 6,833×` T10; `0,08796 / 8,645×` T11) vẫn giữ vị trí cao nhất toàn bộ các lượt chạy trên cả hai kỳ OOT.

## Kết quả Locked Test chạy song song · 29/11/2026

Lượt chạy `45b6100b68dd2614e370` dùng cùng cấu hình khóa `328fd0e3603d311356a6` cho hai kỳ. CatBoost dùng 400 cây, depth 6, seed 42 và 5 fold tách khách. Mô hình chốt thêm nhóm **TRX nâng cao và tương tác** vào bộ thô rộng và dùng **toàn bộ biến sau lọc** (`k=None`). Test 10 fit các snapshot **02–07/2022**, Test 11 fit riêng các snapshot **02–08/2022**. Hai nhánh của mỗi mô hình dùng cùng lịch train, khách hàng, fold và seed.

| Kỳ | Mô hình | PR-AUC | Precision@1% | Lift@1% | ROC-AUC | LogLoss | Brier |
|---|---|---|---|---|---|---|---|
| 2022-10 | CatBoost thô rộng | 0,07958 | 15,55% | 6,580× | 0,76490 | 0,10156 | 0,02247 |
| 2022-10 | Mô hình chốt | 0,08313 | 16,15% | 6,833× | 0,76767 | 0,10125 | 0,02242 |
| 2022-10 | CatBoost thô rộng (bỏ DIALOG) | 0,07331 | 13,76% | 5,821× | 0,75557 | 0,10238 | 0,02255 |
| 2022-10 | Mô hình chốt (bỏ DIALOG) | 0,07739 | 15,45% | 6,538× | 0,75931 | 0,10201 | 0,02250 |
| 2022-11 | CatBoost thô rộng | 0,08676 | 17,85% | 8,231× | 0,76960 | 0,09433 | 0,02056 |
| 2022-11 | Mô hình chốt | 0,08796 | 18,74% | 8,645× | 0,77141 | 0,09423 | 0,02055 |
| 2022-11 | CatBoost thô rộng (bỏ DIALOG) | 0,08279 | 17,35% | 8,001× | 0,76194 | 0,09499 | 0,02061 |
| 2022-11 | Mô hình chốt (bỏ DIALOG) | 0,08345 | 17,05% | 7,863× | 0,76572 | 0,09479 | 0,02060 |

### Phạm vi của cấu hình khóa

Cấu hình khóa xác định nhóm biến ứng viên, quy tắc lọc, `K` và siêu tham số. Mỗi kỳ và mỗi fold vẫn xác định lại danh sách cột từ tập train. Notebook loại các cột thiếu trên 99,95%, cột không có biến thiên và cột trùng chính xác. Với cấu hình có `K`, notebook xếp hạng các cột còn lại trên tập train của lượt fit và giữ tối đa `K` cột. Các cột `raw_prior_*` có thể thay đổi mức độ quan sát theo độ dài lịch sử. Các cặp `src×dst` trong notebook dùng danh sách trường mã định trước để tính thống kê, nên không có cơ sở quy chênh lệch số cột cho từ điển cặp học trên train.

Trong hai lượt Locked Test ở trên, trung vị số cột qua 5 fold lần lượt là **233 và 237** cho CatboostB, **320 và 324** cho CatboostV2. Mốc **190** của CatboostB trên Val 05–07 là thống kê gộp qua các lượt fit. Hai mốc **280 và 302** ở phần lịch sử lần lượt là Full khi xác nhận trên Val 05–07 và Full khi sàng lọc riêng Val 07 cho nhóm `geo + trx`. Chênh lệch giữa các kỳ có thể phản ánh cả dữ liệu train và danh sách cột sau lọc. Mỗi bước lọc và xếp hạng được thực hiện trên train của fold.

Để đo riêng ảnh hưởng của dữ liệu train, có thể chạy thêm một thử nghiệm với danh sách tên cột khóa trên Validation trước khi mở tập đánh giá. Chọn cột theo độ ổn định giữa các mốc Val và seed, sau đó dùng đúng thứ tự cột ở mọi lượt fit của từng cấu hình. Với CatBoost, giữ các cột chưa có dữ liệu ở mốc sớm dưới dạng `NaN` và bỏ bước lọc lại sau khi khóa. Khi đó số biến sẽ cố định qua các kỳ và fold **trong từng cấu hình**. Các cấu hình dùng nhóm biến khác nhau vẫn có thể có số cột khác nhau. Nếu báo cáo điểm của chính các mốc Val dùng để chọn danh sách, cần ghi đó là kết quả phát triển hoặc dùng một tập Validation riêng để đánh giá.

### Chọn nhóm biến và K trên Val

TRX nâng cao và tương tác qua cổng Val 07. Purchase, GEO, DIALOG recency, embedding chiếu ngẫu nhiên và DIALOG PCA bị loại. K=100 và Full qua vòng sàng lọc. Khi xác nhận trên Val 05–07 với 400 cây, **Full đạt PR-AUC 0,07935 và Lift@1% 4,816×**, so với **0,07834 và 4,622×** ở K=100, và **0,07770 và 4,676×** ở đối chứng Thô Rộng.

### Bootstrap ghép cặp theo khách hàng

Mỗi khoảng tin cậy 95% dùng 1.000 lượt lấy mẫu. Chênh lệch tính theo mô hình thứ hai trừ mô hình thứ nhất.

| Kỳ | So sánh | Δ PR-AUC | KTC 95% |
|---|---|---|---|
| 2022-10 | Thô rộng → Chốt | +0,00354 | [+0,00140, +0,00609] |
| 2022-10 | Thô rộng → Thô rộng (bỏ DIALOG) | −0,00628 | [−0,00996, −0,00318] |
| 2022-10 | Chốt → Chốt (bỏ DIALOG) | −0,00573 | [−0,00941, −0,00249] |
| 2022-11 | Thô rộng → Chốt | +0,00120 | [−0,00149, +0,00417] |
| 2022-11 | Thô rộng → Thô rộng (bỏ DIALOG) | −0,00397 | [−0,00843, +0,00007] |
| 2022-11 | Chốt → Chốt (bỏ DIALOG) | −0,00451 | [−0,00881, −0,00033] |

- **Mô hình chốt** tăng PR-AUC **0,00354** ở tháng 10, với khoảng tin cậy nằm trên 0. Tháng 11 tăng **0,00120**, với khoảng tin cậy chứa 0. Các khoảng tin cậy của chênh lệch Lift@1% giữa mô hình chốt và đối chứng đều chứa 0.
- **Bỏ DIALOG trong mô hình chốt** giảm PR-AUC **0,00573** và **0,00451**. Cả hai khoảng tin cậy nằm dưới 0. Với Thô Rộng, khoảng tin cậy tháng 10 nằm dưới 0 và tháng 11 chứa 0. DIALOG cải thiện khả năng xếp hạng giao dịch ghi nhận trong dữ liệu. Giá trị đối với khách chưa chốt tại cutoff vẫn cần đánh giá theo trạng thái CRM hoặc nghiệp vụ.
- Kết quả dùng một seed. Các khoảng bootstrap phản ánh biến thiên theo mẫu khách trong lượt này.

[Nguồn CSV và cấu hình khóa](../../outputs/h3_wide_rolling/parallel_test/) · [Kết quả gốc trên Drive](https://drive.google.com/drive/folders/1ZukyDMyS3Dryo7LGXvvS7F0lU3d8o2gZ)

## Kết quả lịch sử · lượt fit chung cho hai kỳ test

Các phần dưới đây mô tả lượt chạy `9200c98`. Điểm và cấu hình chốt của lượt song song nằm ở phần trên.


**Ngày hoàn thành:** 29/11/2026  
**Notebook thực thi:** [notebooks/models/14_h3_wide_rolling_colab.ipynb](../../notebooks/models/14_h3_wide_rolling_colab.ipynb) (commit `9200c98`, Google Colab **GPU NVIDIA L4**)

**Phạm vi dữ liệu:** `ai-lab/MBD-mini` — **100.224 khách hàng duy nhất** (`client_split` 5 fold tách khách), 12 tháng nhãn (`2022-02` → `2023-01`), toàn bộ lịch sử trước cutoff Moscow (`UTC+3`) từ `TRX`, `GEO`, `DIALOG` và `TARGETS`.  
**Kế toán phiên chạy hoàn chỉnh:** `53` lần gọi đánh giá · `26` cấu hình mô hình duy nhất · `440` lượt fit thực tế · `395` checkpoint dự đoán theo fold đã lưu trên Google Drive (`5e89f2e611e549ae6a8a/8beefc05edf5aeadc29a/700a5debd5e2107dc33d`) · tổng thời gian tính toán trên L4 **~2 giờ 05 phút**.

---

## 1. Tóm Tắt Điều Hành (Executive Summary)

1. **Tác động đột phá của SLA nhãn đúng hạn (`lag = 0`, 3 tháng Val `05–07`, 6 snapshot train Test `02–07`):**
   - So với kịch bản bảo thủ lùi nhãn 1 tháng (`lag = 1`, `df773d1`), việc có sẵn nhãn tháng trước kịp cutoff (`LABELS_READY_NEXT_MONTH = True`) giúp hiệu năng trên hai kỳ Locked Test tăng vọt:
     - **Test `10/2022` (`base_rate = 2,364%`):** `PR-AUC` tăng từ `0,07586` lên **`0,08041` (`+6,0%`)**, `Lift@1%` tăng từ `6,20×` lên **`6,68×`** (`Precision@1% = 15,79%`).
     - **Test `11/2022` (`base_rate = 2,168%`, dùng lại nguyên model Test 10 không retrain):** `PR-AUC` tăng từ `0,07419` lên **`0,08367` (`+12,8%`)**, `Lift@1%` tăng từ `7,14×` lên **`8,29×`** (`Precision@1% = 17,98%`, tương đương **~180 người mua / 1.003 khách Top-1%**, tiệm cận mốc Stage 1 `8,31×` dù không retrain trên tháng `08/2022`).

2. **Kết quả trung thực giữa Mô hình chốt (`geo + trx`, `K = 250`) và CatBoost thô rộng (`233` biến):**
   - Trên Validation `05–07/2022` (3 seed `42, 142, 242`), mô hình chốt (`CatBoost`, `groups = ['geo', 'trx']`, `K = 250`) thắng đối chứng thô rộng (`190` biến) ở cả 3/3 seed về `PR-AUC` (`0,07793` vs `0,07745`, `+0,00048`).
   - Tuy nhiên, khi mở hai **Locked Test (`10/2022` & `11/2022`)** và chạy **1.000 lượt Paired Client-Cluster Bootstrap** trên xác suất trung bình 3 seed:
     - **Test `10/2022`:** `Δ PR-AUC = -0,00022` (`95% CI [-0,00140, +0,00106]`), `Δ Lift@1% = 0,000×` (`[-0,506, +0,592]`), `Δ ROC-AUC = -0,00054` (`[-0,00147, +0,00037]`) → **Hòa thống kê**.
     - **Test `11/2022`:** `Δ PR-AUC = +0,00016` (`95% CI [-0,00154, +0,00182]`), `Δ Lift@1% = +0,184×` (`[-0,421, +0,712]`), `Δ ROC-AUC = -0,00043` (`[-0,00150, +0,00046]`) → **Hòa thống kê**.
   - **Kết luận triển khai:** Khi đã có nhãn `prior_*` đúng hạn (`lag = 0`) và 6 snapshot train (`02–07`), **CatBoost thô rộng (`233` biến `raw_*`) đã bão hòa gần trọn tín hiệu dự báo** (`PR-AUC 0,08041 / 0,08367`, `Lift@1% 6,68× / 8,29×`, `LogLoss 0,10146 / 0,09489`). Việc bổ sung nhóm `geo + trx` nâng cao (`K = 250`) không tạo khác biệt có ý nghĩa thống kê trên Test — do đó **khuyến nghị ưu tiên `CatBoost Thô Rộng (233 biến)` cho Production ở chế độ `lag = 0`** để giữ pipeline đơn giản, bền vững và không phải tính các bảng entropy/cặp `src×dst` tốn kém.

---

## 2. Giao Thức Thời Gian & Chống Rò Rỉ (`LABELS_READY_NEXT_MONTH = True`, `lag = 0`)

- **Đơn vị dự báo:** 100.224 khách hàng tại `YYYY-MM-01 00:00:00 MSK` (`UTC+3`), mục tiêu $y_{h3}(s) = \max(y_{\text{any}}[s], y_{\text{any}}[s+1], y_{\text{any}}[s+2])$, tách cứng **5 fold theo `client_id`** (`0%` trùng khách giữa train và eval).
- **Toàn bộ cửa sổ nhãn Val (`05..09/2022`) tách rời hoàn toàn hai kỳ Locked Test (`10/2022` & `11/2022`):**

| Giai đoạn / Mốc | Snapshot train hợp lệ | Cửa sổ nhãn H=3 | Tỷ lệ dương (`base_rate`) | Ghi chú |
| :--- | :--- | :--- | :---: | :--- |
| `Val 05/2022` | `02/2022` (1 snapshot) | `05–07/2022` | `2,999%` | Bật lại nhờ `lag = 0` (`02–04` đóng xong trước `01/05`) |
| `Val 06/2022` | `02–03/2022` (2 snapshot) | `06–08/2022` | `3,060%` | Bắt đầu có lịch sử `prior_*` từ snapshot `03` |
| `Val 07/2022` | `02–04/2022` (3 snapshot) | `07–09/2022` | `2,917%` | Đủ 2 tháng lịch sử `prior_*` để chạy trọn bộ 11 kiểm chứng |
| **`Test 10/2022`** | **`02–07/2022` (6 snapshot)** | **`10–12/2022`** | **`2,364%`** | Fit 1 lần duy nhất sau khi khóa cấu hình |
| **`Test 11/2022`** | *(Dùng lại 5 model Test 10)* | **`11/2022–01/2023`** | **`2,168%`** | Cập nhật đặc trưng trước `01/11/2022`, không retrain |

---

## 3. Kết Quả 5 Baselines Trên Validation (`05–07/2022`, 190 Biến Thô, Seed 42)

| Mô hình | `PR-AUC` (`05` / `06` / `07`) | **Val `PR-AUC` TB** | `Lift@1%` (`05` / `06` / `07`) | **Val `Lift@1%` TB** | **Val `ROC-AUC` TB** | Val `LogLoss` TB | Val `Brier` TB |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `baseline_rule` | `0,06957 / 0,07154 / 0,06426` | `0,06846` | `4,887 / 4,952 / 3,759` | `4,533×` | `0,64611` | — | — |
| `baseline_logreg` | `0,06352 / 0,08178 / 0,07628` | `0,07386` | `3,690 / 4,887 / 4,955` | `4,511×` | `0,70481` | `0,12940` | `0,02920` |
| `baseline_lgb` | `0,07012 / 0,07860 / 0,07675` | `0,07516` | `4,089 / 3,942 / 4,511` | `4,181×` | `0,72166` | **`0,12708`** | **`0,02889`** |
| `baseline_xgb` | `0,07069 / 0,07566 / 0,07238` | `0,07291` | `4,155 / 3,844 / 4,033` | `4,011×` | `0,71881` | `0,12732` | `0,02892` |
| **`baseline_cat`** | **`0,07068 / 0,08227 / 0,07955`** | **`0,07750`** | **`4,222 / 5,017 / 5,365`** | **`4,868×`** | **`0,72269`** | `0,12781` | `0,02901` |

**Nhận xét:** **`baseline_cat` dẫn đầu tuyệt đối trên cả 3 chỉ số xếp hạng** (`PR-AUC = 0,07750`, `Lift@1% = 4,868×`, `ROC-AUC = 0,72269`), vượt LightGBM `+0,00234` PR-AUC & `+0,69×` Lift@1%, và vượt XGBoost `+0,00459` PR-AUC & `+0,86×` Lift@1%. Khi thêm lịch sử `prior_*` ở `06–07/2022`, hiệu năng của CatBoost nhảy rõ từ `0,07068` (`05/2022`) lên `0,08227` (`06/2022`) và `0,07955` (`07/2022`, `Lift@1% = 5,365×`).

---

## 4. Toàn Bộ 11 Kiểm Chứng Kỹ Thuật Trên Val `07/2022` (`Cell 05`)

Mọi phép thử chạy trên cùng mốc `2022-07` (`fit_months = 02, 03, 04`), đối chiếu với **`cat_tho_rong_screen`** (`212` biến, `PR-AUC = 0,07955`, `Lift@1% = 5,365×`, `ROC-AUC = 0,73474`, `LogLoss = 0,12402`):

| Phép kiểm chứng | Biến | `PR-AUC` | `Δ PR-AUC` | `Lift@1%` | `ROC-AUC` | `LogLoss` | Kết luận |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **`cat_tho_rong_screen` (Tham chiếu)** | **212** | **`0,07955`** | `—` | **`5,365×`** | **`0,73474`** | `0,12402` | Đối chứng chuẩn Moscow (`UTC+3`, `lag = 0`) |
| `audit_utc` | 212 | `0,07942` | `-0,00013` | `5,092×` | `0,73528` | `0,12399` | Chênh lệch PR-AUC cực nhỏ (`-0,00013`); MSK tốt hơn ở Lift@1% (`+0,27×`). |
| `audit_lag7` (DIALOG trễ 7d) | 208 | `0,07726` | `-0,00229` | `5,024×` | `0,73024` | `0,12441` | Giảm đều khi lùi cửa sổ DIALOG → tín hiệu cận cutoff có giá trị thật. |
| `audit_lag14` (DIALOG trễ 14d) | 204 | `0,07476` | `-0,00479` | `4,613×` | `0,72789` | `0,12432` | Tiếp tục giảm mạnh cả PR-AUC lẫn Lift@1%. |
| `audit_no_dialog` | 184 | `0,07599` | `-0,00356` | `4,819×` | `0,72720` | `0,12381` | Bỏ toàn bộ DIALOG làm mất `-0,00356` PR-AUC và `-0,00754` ROC-AUC. |
| **`audit_prior_delay` (nhãn trễ 1m)** | **197** | **`0,07575`** | **`-0,00380`** | **`4,511×`** | `0,73203` | `0,12443` | **Định lượng trực tiếp tổn thất `lag = 1`: `-4,8%` PR-AUC & `-0,85×` Lift@1%.** |
| **`audit_no_prior` (bỏ `prior_*`)** | **189** | **`0,07216`** | **`-0,00739`** | **`3,998×`** | `0,72848` | `0,12463` | **Bỏ toàn bộ `prior_*` làm tụt `-9,3%` PR-AUC & `-1,37×` Lift@1%.** |
| `audit_step3` (chỉ 1 snapshot `04`) | 213 | `0,07667` | `-0,00288` | `4,477×` | `0,73526` | `0,12393` | Mất 2/3 dữ liệu train nên giảm PR-AUC & Lift@1%, nhưng `ROC-AUC` vẫn giữ `0,735`. |
| `audit_no_geo` | 170 | `0,07941` | `-0,00014` | `5,194×` | `0,73329` | `0,12414` | Bỏ GEO giảm nhẹ `Lift@1%` (`-0,17×`) và `ROC-AUC` (`-0,0015`). |
| `audit_cap_tenure` (chặn 365d) | 212 | **`0,07985`** | **`+0,00030`** | `5,331×` | `0,73470` | `0,12424` | Chặn trần tenure 365 ngày nhích nhẹ `+0,00030` PR-AUC. |
| **`audit_shuffle` (xáo nhãn train)** | 212 | `0,03372` | `-0,04583` | `1,333×` | **`0,51808`** | `0,13391` | Xấp xỉ ngẫu nhiên sau khi xáo nhãn train. |
| **`audit_shuffle_eval` (xáo nhãn eval)** | 212 | **`0,02971`** | `-0,04984` | **`1,230×`** | **`0,50719`** | `0,14612` | `ROC-AUC ≈ 0,507`, `PR-AUC` khớp tỷ lệ nền `0,02917` → điểm gần mức ngẫu nhiên. |

**GEO drift (`geo_drift.csv`, `02–04 & 07/2022`):** `missing` của `raw_geo_90_recency` giảm dần từ `40,10%` (`02/2022`) → `38,00%` (`03/2022`) → `36,81%` (`04/2022`) → `36,57%` (`07/2022`), với `p90` tăng từ `4,36` lên `41,55` ngày (`04/2022`) rồi ổn định ở `20,56` ngày (`07/2022`).

---

## 5. Sàng Lọc Nhóm Biến, Chọn `K = 250` Theo 1-SE & Tuning (`Cell 06–07`)

### 5.1. Sàng lọc cả 5 nhóm biến nâng cao trên Val `07/2022`
*(Khác với lượt `lag = 1`, lần này cả 5 nhóm — bao gồm `purchase` — đều được kiểm định đầy đủ trên Val.)*

| Nhóm nâng cao | Tổng số biến | Val `07/2022` `PR-AUC` | `Lift@1%` | Permutation `ΔPR-AUC` | Permutation `ΔLift@1%` | Quyết định |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Đối chứng (`raw_*` thuần) | 212 | `0,07955` | `5,365×` | — | — | Tham chiếu |
| **`group_geo`** *(entropy/chuyển vùng/giờ-thứ)* | **229** | **`0,08030`** | **`5,468×`** | `+0,000287` | **`+0,342×`** | **GIỮ** |
| **`group_trx`** *(entropy, `src×dst`, gap/burst)* | **285** | **`0,07967`** | `5,229×` | `+0,000748` | `0,000×` | **GIỮ** |
| `group_interactions` *(tương tác đa nguồn)* | 220 | `0,07962` | `5,058×` | `+0,001585` | `-0,137×` | **LOẠI** (tụt `Lift@1%` >5% so với `5,365×`) |
| `group_embedding` *(98 biến `dlg_emb_*`)* | 310 | `0,07939` | `5,092×` | `+0,000621` | `-0,103×` | **LOẠI** (`PR-AUC` & `Lift@1%` thua đối chứng) |
| `group_purchase` *(tỷ lệ/đồng mua nâng cao)* | 223 | `0,07828` | `4,887×` | `+0,003351` | `+0,342×` | **LOẠI** (thua `raw_prior_*` sẵn có trong `raw_*`) |

### 5.2. Quét `K`, Xác nhận trên đủ 3 tháng Val (`05–07`) & Quy tắc 1-SE
- **Sàng lọc `07/2022` trên `['geo', 'trx']`:** `k_100` (`0,07790`) và `k_150` (`0,07727`) bị loại; **`k_250`** (`0,08040`, `5,263×`) và **`k_None`** (`302` biến, `0,08040`, `5,229×`) vượt cổng.
- **Xác nhận trên đủ Val `05–07/2022`:**
  - `confirm_None_False` (`280` biến): `PR-AUC = 0,07806`, `Lift@1% = 4,669×`
  - **`confirm_250_False` (`250` biến):** `PR-AUC = 0,07792`, `Lift@1% = 4,736×`
- **Quy tắc 1-SE Bootstrap (200 lượt):** **`K = 250`** nằm trong 1 sai số chuẩn so với `Full (280v)` (`Δ = 0,00014`) và có `Lift@1%` cao hơn → **ưu tiên `K = 250`**.

### 5.3. Tuning 12 cấu hình → Xác nhận Top-3 & Kiểm tra đa seed trên Val (`Cell 07`)
- Trong 12 biến thể tuning (`cat`, `lgb`, `xgb` × `(200, d5)` và `(800, d6)` trên `K=250` và `Full`), Top 3 xác nhận trên Val `05–07` đều là CatBoost:
  - `verify_cat_800_6` (`280v`): `0,07785 / 4,545×` → **LOẠI** (tụt `Lift@1%` >5% so với `4,868×`).
  - `verify_cat_200_5` (`280v`): `0,07769 / 4,713×` → vượt `baseline_cat` nhưng **thua `confirm_250_False` (`0,07792 / 4,736×`)**.
  - `verify_cat_200_5` (`250v`): `0,07746 / 4,768×` → **LOẠI** (thua `baseline_cat` `0,07750`).
- **Cấu hình được khóa (`id = a656248e2b418e7e2dfd`):** `CatBoost(trees=400, depth=6)`, `groups = ['geo', 'trx']`, **`K = 250`**.
- **Độ ổn định 3 seed trên Val `05–07/2022`:**
  - `CatBoost thô rộng` (`190v`): seed 42 `0,07750`, seed 142 `0,07749`, seed 242 `0,07737` → **TB `0,07745` / `Lift@1% = 4,721×`**.
  - `Mô hình chốt` (`250v`): seed 42 `0,07792`, seed 142 `0,07761`, seed 242 `0,07826` → **TB `0,07793` (`+0,00048`, thắng 3/3 seed) / `Lift@1% = 4,698×`**.

---

## 6. Kết Quả Hai Locked Test Rolling (`10/2022` & `11/2022`) & Kiểm Định Bootstrap (`Cell 08–09`)

Cả hai mô hình được **fit 1 lần duy nhất** trên **6 snapshot `02–07/2022`** (5 fold tách khách × 3 seed `42, 142, 242`), sau đó chấm điểm cho cả `10/2022` và `11/2022`.

### 6.1. Bảng tổng hợp trung bình 3 seed trên hai mốc Test
| Mô hình | Số biến | Mốc Test | `base_rate` | **`PR-AUC`** | **`Precision@1%`** | **`Lift@1%`** | **`ROC-AUC`** | **`LogLoss`** | **`Brier`** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **CatBoost thô rộng (`reference`)** | **233** | **`10/2022`** | `2,364%` | **`0,08041`** | **`15,79%`** | **`6,678×`** | **`0,76572`** | **`0,10146`** | **`0,02246`** |
| Mô hình chốt (`chosen`, `K=250`) | 250 | `10/2022` | `2,364%` | `0,08009` | `15,72%` | `6,650×` | `0,76503` | `0,10155` | `0,02247` |
| **CatBoost thô rộng (`reference`)** | **233** | **`11/2022`** | `2,168%` | **`0,08367`** | **`17,98%`** | **`8,293×`** | **`0,76774`** | **`0,09489`** | **`0,02061`** |
| Mô hình chốt (`chosen`, `K=250`) | 250 | `11/2022` | `2,168%` | `0,08358` | `17,88%` | `8,247×` | `0,76716` | `0,09496` | `0,02062` |

### 6.2. Chi tiết từng seed (`42, 142, 242`)
| Mốc Test | Seed | `ref` `PR-AUC` | `chosen` `PR-AUC` | `ref` `Lift@1%` | `chosen` `Lift@1%` | `ref` `ROC-AUC` | `chosen` `ROC-AUC` | `ref` `LogLoss` | `chosen` `LogLoss` |
| :---: | :-: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `10/2022` | `42` | **`0,08149`** | `0,08008` | `6,918×` | **`7,128×`** | **`0,76603`** | `0,76532` | **`0,10139`** | `0,10150` |
| `10/2022` | `142` | `0,07997` | **`0,08027`** | **`6,664×`** | `6,200×` | **`0,76545`** | `0,76446` | **`0,10151`** | `0,10158` |
| `10/2022` | `242` | `0,07978` | **`0,07992`** | `6,454×` | **`6,622×`** | **`0,76568`** | `0,76532` | **`0,10150`** | `0,10155` |
| `11/2022` | `42` | `0,08406` | **`0,08443`** | **`8,461×`** | `8,323×` | **`0,76839`** | `0,76716` | **`0,09480`** | `0,09492` |
| `11/2022` | `142` | `0,08324` | **`0,08365`** | `8,139×` | **`8,415×`** | `0,76676` | **`0,76720`** | `0,09499` | **`0,09496`** |
| `11/2022` | `242` | **`0,08370`** | `0,08265` | **`8,277×`** | `8,001×` | **`0,76807`** | `0,76711` | **`0,09487`** | `0,09501` |

### 6.3. Kiểm định Paired Client-Cluster Bootstrap (1.000 lượt trên xác suất trung bình 3 seed)
| Mốc Test | Chỉ số | Chênh lệch (`chosen - reference`) | Khoảng tin cậy 95% (`[2,5%, 97,5%]`) | Kết luận thống kê |
| :---: | :--- | :---: | :---: | :--- |
| `10/2022` | `PR-AUC` | `-0,00022` | `[-0,00140, +0,00106]` | **Hòa thống kê** (CI chứa 0) |
| `10/2022` | `Lift@1%` | `0,00000×` | `[-0,50576, +0,59231]` | **Hòa tuyệt đối** |
| `10/2022` | `ROC-AUC` | `-0,00054` | `[-0,00147, +0,00037]` | **Hòa thống kê** |
| `11/2022` | `PR-AUC` | `+0,00016` | `[-0,00154, +0,00182]` | **Hòa thống kê** |
| `11/2022` | `Lift@1%` | `+0,18394×` | `[-0,42110, +0,71175]` | **Hòa thống kê** |
| `11/2022` | `ROC-AUC` | `-0,00043` | `[-0,00150, +0,00046]` | **Hòa thống kê** |

### 6.4. Xu hướng tỷ lệ khách mua theo tháng (`y_any`, 02/2022 → 01/2023)
![Xu hướng tỷ lệ khách mua theo tháng y_any](../../outputs/h3_wide_rolling/figures/colab_cell18_fig1.png)

Dù tỷ lệ nền giảm về cuối năm (`2,364%` ở `10/2022` → `2,168%` ở `11/2022`), nhóm **Top 1% (`1.003` khách)** của `CatBoost thô rộng (233v)` đạt **`Precision@1% = 15,79%` (~158 người mua)** ở `10/2022` và **`17,98%` (~180 người mua)** ở `11/2022`.

---

## 7. Đối Chiếu Tổng Thể Ba Cấu Hình (`lag = 1` vs `lag = 0` vs Stage 1 B5) & Khuyến Nghị

| Cấu hình / Giao thức | SLA nhãn | Snapshot train Test | Số biến | Test `10/2022` (`PR-AUC` / `Lift@1%`) | Test `11/2022` (`PR-AUC` / `Lift@1%` / `ROC-AUC`) | LogLoss `11/2022` |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: |
| Wide Rolling `lag=1` — Thô rộng (`df773d1`) | `lag = 1` | `02–06` (5 snap, đóng băng) | 220 | `0,07586` / `6,20×` | `0,07419` / `7,14×` / `0,7593` | `0,09632` |
| Wide Rolling `lag=1` — Chốt `trx+inter` (`df773d1`) | `lag = 1` | `02–06` (5 snap, đóng băng) | 150 | **`0,07764`** / `6,59×` *(CI > 0)* | `0,07572` / `7,13×` / `0,7599` | `0,09618` |
| **Wide Rolling `lag=0` — Thô rộng (`9200c98`)** | **`lag = 0`** | **`02–07` (6 snap, đóng băng)** | **233** | **`0,08041` / `6,68×`** | **`0,08367` / `8,29×` / `0,7677`** | **`0,09489`** |
| Wide Rolling `lag=0` — Chốt `geo+trx` (`9200c98`) | `lag = 0` | `02–07` (6 snap, đóng băng) | 250 | `0,08009` / `6,65×` *(Hòa)* | `0,08358` / `8,25×` / `0,7672` | `0,09496` |
| Stage 1 `B5_catboost_gpu_top50` ([H3_PROPENSITY_REPORT.md](H3_PROPENSITY_REPORT.md)) | `lag = 0` | `02–08` (7 snap, retrain riêng) | 50 | — | `0,08844` / `8,31×` / `0,7703` | `0,09410` |

### Khuyến nghị triển khai rút ra từ toàn bộ thực nghiệm
1. **Nếu hệ thống đảm bảo chốt nhãn trước ngày 01 (`lag = 0`):** Chọn **`CatBoost Thô Rộng (233 biến)`** (hoặc phiên bản rút gọn `Top-50` kết hợp retrain hàng tháng như Stage 1 B5). Lý do: đạt **`Lift@1% = 8,29×` (~180 người mua / 1.003 khách)**, `PR-AUC = 0,08367`, `LogLoss = 0,09489` trên `11/2022` mà **không cần tốn chi phí kỹ thuật để tính các bảng entropy/top_share/`src×dst`/embedding** (vì thực nghiệm xác nhận chúng không tạo khác biệt thống kê khi đã có `raw_prior_*` đầy đủ).
2. **Nếu hệ thống thực tế chốt nhãn trễ 1 tháng (`lag = 1`):** Dùng cấu hình **`CatBoost K = 150 (raw + trx + interactions)`** vì nhóm `trx` nâng cao giúp bù đắp phần nào sự thiếu hụt của `prior_*` (`+0,00203` PR-AUC có ý nghĩa thống kê 95% trên `10/2022`).
3. **Ưu tiên số 1 cho vận hành:** Đảm bảo **SLA dữ liệu nhãn `lag = 0`** (`+12,8%` PR-AUC và `+1,15×` Lift@1% ở `11/2022` so với `lag = 1`) và **retrain hàng tháng** (thêm snapshot `08/2022` giúp tiến tới `0,0884` PR-AUC), đi kèm A/B test có đối chứng để đo uplift thực tế của chiến dịch.
