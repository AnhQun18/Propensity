# Báo cáo H4 rolling

Lần chạy `8847d3c4a78b4b7f90b6` đã xuất bảng Val, kết quả OOT tháng 10–11, CI ghép cặp và ảnh SHAP tháng 11 fold 0. Ảnh SHAP được ghi lúc 02:33 ngày 01/12/2026, giờ Việt Nam. [Thư mục kết quả](https://drive.google.com/drive/folders/1o3qxm-nhZ2FdZrL9B-z8bNH8Tv0SzED2)

## Kết luận

Champion dùng phương án dự phòng về pool biến thô. Cấu hình OOT của Champion và B0 có cùng 211 tên biến theo cùng thứ tự và không có nhóm FE. B1 dùng 34 biến thô đã chọn. Vì vậy, chênh lệch Champion–B0 trong lần chạy này không đo tác động của FE. [Nhật ký thí nghiệm](https://drive.google.com/file/d/1LpQKkVrGxxBy6PtmKom4im3U7Imi9jwb/view)

## Validation tháng 05–07

| Mô hình | Số biến | PR-AUC trung bình | Lift@1% trung bình |
|---|---:|---:|---:|
| B0 CatBoost | 211 | 0.077527 | 4.580 |
| B1 K=10 | 10 | 0.069227 | 4.099 |
| B1 K=25 | 25 | 0.072686 | 4.714 |
| B1 K=34 | 34 | 0.076623 | 4.507 |

Val dùng để chọn cấu hình. Nhật ký CSV lưu trung bình của ba tháng cho các dòng trên.

## Kết quả OOT

| Tháng | Mô hình | PR-AUC | Lift@1% | ROC-AUC |
|---|---|---:|---:|---:|
| 10/2022 | B0 | 0.079278 | 6.622 | 0.763579 |
| 10/2022 | B1 | 0.076159 | 6.285 | 0.757142 |
| 10/2022 | Champion | 0.079070 | 6.664 | 0.763572 |
| 11/2022 | B0 | 0.085741 | 8.001 | 0.767833 |
| 11/2022 | B1 | 0.077064 | 7.312 | 0.758947 |
| 11/2022 | Champion | 0.084241 | 7.863 | 0.767837 |

| Chênh lệch PR-AUC | Tháng 10, CI 95% | Tháng 11, CI 95% |
|---|---:|---:|
| Champion − B0 | −0.000207 [−0.000521, +0.000106] | −0.001500 [−0.002314, −0.000565] |
| Champion − B1 | +0.002911 [−0.000182, +0.005735] | +0.007176 [+0.003226, +0.011791] |
| Champion bỏ DIALOG − Champion | −0.006520 [−0.009699, −0.003483] | −0.003452 [−0.007832, +0.000577] |

B0 có PR-AUC quan sát cao nhất trong cả hai tháng. Champion vượt B1 rõ hơn ở tháng 11. Hai cửa sổ nhãn H=3 chồng nhau hai tháng, nên đây là bằng chứng từ hai kỳ gần nhau. [Bảng OOT](https://drive.google.com/file/d/1QPeicHy2v2TEHY8VCnn0A6pvRSxFTbPM/view) · [CI bootstrap](https://drive.google.com/file/d/1_6sW2pt1q3ksYFpdXrieDbSuXgl0q8Lg/view)

Ảnh SHAP giải thích dự đoán của Champion trên mẫu tháng 11, fold 0. [Biểu đồ SHAP](https://drive.google.com/file/d/1yeJncVfYqcQ_YNu7KO2iucsJ9wIYy5Yp/view)

## Đối chiếu với lượt chạy H3 Baselines mới (01/12/2026)

Lượt chạy H3 mới ([`notebooks/models/14_h3_wide_rolling_colab.ipynb`](../../notebooks/models/14_h3_wide_rolling_colab.ipynb), commit `c7fb30c`, 400 cây, 5 fold, `seed = 42`, [CSV trích xuất](../../outputs/h3_wide_rolling/baselines_175/)) cho phép đối chiếu trực tiếp H4 (`B0`, `B1`, `Champion`) với bộ 175 biến H3 (không có `raw_prior_*` và `raw_geo_60/90_*`) và hai mô hình trên chính bộ 211 biến `B0` của H4 (`lgb_211`, `logreg_211`).

| Tháng | Nhánh | Mô hình | Số biến | PR-AUC | Lift@1% | ROC-AUC | LogLoss |
|---|---|---|---:|---:|---:|---:|---:|
| 10/2022 | H4 | B0 | 211 | 0.07928 | 6.622 | 0.76358 | 0.10173 |
| 10/2022 | H4 | B1 | 34 | 0.07616 | 6.285 | 0.75714 | 0.10214 |
| 10/2022 | H4 | Champion | 211 | 0.07907 | 6.664 | 0.76357 | 0.10174 |
| 10/2022 | H3 mới | lgb_211 | 211 | **0.08212** | **6.664** | **0.76688** | **0.10118** |
| 10/2022 | H3 mới | logreg_211 | 211 | 0.07264 | 5.104 | 0.75692 | 0.10278 |
| 10/2022 | H3 mới | xgb (175v) | 175 | 0.07555 | 6.200 | 0.75805 | 0.10209 |
| 10/2022 | H3 mới | lgb (175v) | 175 | 0.07501 | 5.905 | 0.75789 | 0.10213 |
| 10/2022 | H3 mới | cat (175v) | 175 | 0.07213 | 5.990 | 0.75332 | 0.10267 |
| 11/2022 | H4 | B0 | 211 | **0.08574** | **8.001** | 0.76783 | 0.09465 |
| 11/2022 | H4 | B1 | 34 | 0.07706 | 7.312 | 0.75895 | 0.09531 |
| 11/2022 | H4 | Champion | 211 | 0.08424 | 7.863 | 0.76784 | 0.09468 |
| 11/2022 | H3 mới | lgb_211 | 211 | 0.08105 | 7.358 | **0.76940** | **0.09451** |
| 11/2022 | H3 mới | logreg_211 | 211 | 0.07445 | 6.530 | 0.75931 | 0.09548 |
| 11/2022 | H3 mới | cat (175v) | 175 | 0.06987 | 6.392 | 0.75347 | 0.09606 |
| 11/2022 | H3 mới | lgb (175v) | 175 | 0.06889 | 6.116 | 0.75536 | 0.09599 |
| 11/2022 | H3 mới | xgb (175v) | 175 | 0.06746 | 5.656 | 0.75499 | 0.09604 |

- Trên cùng bộ `211` biến `B0`, `lgb_211` thắng `H4 B0` và `Champion` ở tháng 10 (`0.08212` vs `0.07928`), còn tháng 11 `H4 B0` dẫn đầu về `PR-AUC` (`0.08574` vs `0.08105`) và `Lift@1%` (`8.001×` vs `7.358×`), trong khi `lgb_211` nhỉnh hơn về `ROC-AUC` (`0.76940`) và `LogLoss` (`0.09451`).
- Toàn bộ các mô hình 175 biến của H3 đều thấp hơn `H4 B1` (34 biến) ở cả hai kỳ OOT do thiếu 22 biến `raw_prior_*`. Chi tiết đầy đủ xem tại [H3_WIDE_ROLLING_REPORT.md](H3_WIDE_ROLLING_REPORT.md).
