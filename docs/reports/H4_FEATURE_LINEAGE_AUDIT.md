# Đối chiếu biến V2–H3 với lần chạy H4

Đối chiếu theo **tên cột chính xác**, không chạy lại notebook. Các cột gần nghĩa nhưng khác tên hoặc khác phép biến đổi chưa được tính là trùng. Ví dụ, Baseline V2 dùng `trx_30d_log1p_event_count`, trong khi H4 khóa `raw_trx_30_count`. Hai tên này biểu diễn số giao dịch theo hai thang đo khác nhau.

| Bộ nguồn | Số tên | Vào PI Champion | Qua shadow Champion | Có trong lock Champion nhưng vắng PI | Vắng cả PI và lock Champion | Giữ ở B1 | Giữ ở Champion |
|---|---:|---:|---:|---:|---:|---:|---:|
| Baseline V2 | 14 | 0 | 0 | 0 | 14 | 0 | 0 |
| FE-v2 | 120 | 25 | 6 | 0 | 95 | 0 | 0 |
| H3 FE150 | 150 | 28 | 7 | 0 | 122 | 0 | 0 |
| H3 Rolling OOT | 324 | 118 | 15 | 130 | 76 | 34 | 211 |

## Cách đọc

- H3 Rolling là hợp của 10 danh sách thực tế từ hai tháng OOT và năm fold mỗi tháng. Nhật ký Drive của hai tháng ghi cấu hình nhóm interactions và trx. Số trong cột H3 Rolling là số trong 10 checkpoint có biến đó.
- “Có trước Spearman, không vào PI” nghĩa là tên có trong pool thô đã lọc calendar-proxy mà Champion dùng khi quay về B0, nhưng không xuất hiện trong PI của Champion. Champion và B1 chạy lọc tương quan riêng. Một cột có thể bị bỏ ở vòng PI của Champion và vẫn xuất hiện trong bộ 211 biến thô của Champion cuối.
- “Không thấy trong PI hoặc lock” chưa phân biệt được biến không được dựng, đổi tên, bị lọc thiếu/hằng/trùng, calendar-proxy, Spearman hoặc có trong một pool trung gian không lưu. Không coi đây là bằng chứng biến chưa được đưa vào.
- Shadow Champion dùng ngưỡng PI 0.0010955069454943456. Chỉ nhóm dialog qua cổng tháng 07. Cấu hình K=9 bị loại ở vòng K tháng 07, nên Champion dùng lại 211 biến thô. B1 khóa 34 biến. Cột shadow B1 chỉ có giá trị khi cột xuất hiện trong log PI B1.

## Từng tên biến

| Biến | Baseline V2 | FE-v2 | H3 FE150 | H3 Rolling /10 | Trạng thái PI Champion | ΔAP PI Champion | Shadow B1 | Khóa B1 | Khóa Champion |
|---|---|---|---|---:|---|---:|---|---|---|
| active_sources_30d_count |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| all_min_days_since_last_event |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| cold_start |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| cross_source_active_count_90d |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| cross_source_active_count_all |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| dialog_14d_event_count |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| dialog_30d_active_days |  | ✓ |  |  | Không thấy trong PI hoặc lock |  |  |  |  |
| dialog_30d_days_since_first_event |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| dialog_30d_days_since_last_event |  | ✓ |  |  | Không thấy trong PI hoặc lock |  |  |  |  |
| dialog_30d_event_count |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| dialog_30d_log1p_event_count |  | ✓ |  |  | Không thấy trong PI hoặc lock |  |  |  |  |
| dialog_7d_event_count |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| dialog_90d_active_days |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| dialog_90d_days_since_first_event |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| dialog_90d_days_since_last_event | ✓ |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| dialog_90d_event_count | ✓ | ✓ |  |  | Không thấy trong PI hoặc lock |  |  |  |  |
| dialog_90d_has_event | ✓ |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| dialog_active_months_all |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| dialog_all_active_days |  | ✓ |  |  | Không thấy trong PI hoặc lock |  |  |  |  |
| dialog_all_days_since_first_event |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| dialog_all_has_event |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| dialog_all_log1p_event_count |  | ✓ |  |  | Không thấy trong PI hoặc lock |  |  |  |  |
| dialog_burst_7d_vs_30d |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| dialog_first_activated_30d |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| dialog_inter_gap_mean_90d |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| dialog_prev_cal_month_has_event |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| dialog_recency_exp_14d |  |  | ✓ |  | Qua shadow | 1.7368e-3 |  |  |  |
| dialog_recency_exp_45d |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| dialog_recency_x_prior_recency |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| dialog_share_30d_of_90d |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| dlg_emb_within_std_90d |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| dlg_l2_drift_90d_all |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| dlg_norm_90d |  | ✓ |  |  | Không thấy trong PI hoặc lock |  |  |  |  |
| dlg_norm_ratio_90d_all |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| dlg_pca_90d_0 |  | ✓ | ✓ |  | Không qua shadow | 0.0000e+0 |  |  |  |
| dlg_pca_90d_1 |  | ✓ | ✓ |  | Không qua shadow | 0.0000e+0 |  |  |  |
| dlg_pca_90d_2 |  |  | ✓ |  | Không qua shadow | -3.5519e-5 |  |  |  |
| dlg_pca_90d_3 |  | ✓ | ✓ |  | Không qua shadow | 0.0000e+0 |  |  |  |
| dlg_pca_90d_4 |  | ✓ | ✓ |  | Không qua shadow | 0.0000e+0 |  |  |  |
| dlg_pca_90d_6 |  | ✓ | ✓ |  | Không qua shadow | 1.0236e-3 |  |  |  |
| dlg_pca_90d_7 |  | ✓ | ✓ |  | Không qua shadow | 0.0000e+0 |  |  |  |
| dlg_pca_all_1 |  | ✓ | ✓ |  | Không qua shadow | 0.0000e+0 |  |  |  |
| dlg_pca_all_10 |  | ✓ |  |  | Không qua shadow | 1.3530e-4 |  |  |  |
| dlg_pca_all_11 |  | ✓ |  |  | Qua shadow | 1.1145e-3 |  |  |  |
| dlg_pca_all_12 |  | ✓ | ✓ |  | Không qua shadow | 0.0000e+0 |  |  |  |
| dlg_pca_all_13 |  | ✓ | ✓ |  | Không qua shadow | 2.7570e-4 |  |  |  |
| dlg_pca_all_14 |  | ✓ | ✓ |  | Không qua shadow | 5.5331e-6 |  |  |  |
| dlg_pca_all_15 |  | ✓ | ✓ |  | Qua shadow | 1.3218e-3 |  |  |  |
| dlg_pca_all_2 |  | ✓ | ✓ |  | Không qua shadow | 0.0000e+0 |  |  |  |
| dlg_pca_all_3 |  | ✓ | ✓ |  | Không qua shadow | 6.7631e-4 |  |  |  |
| dlg_pca_all_4 |  | ✓ | ✓ |  | Không qua shadow | 1.3168e-4 |  |  |  |
| dlg_pca_all_5 |  | ✓ | ✓ |  | Không qua shadow | 1.0552e-3 |  |  |  |
| dlg_pca_all_6 |  | ✓ | ✓ |  | Không qua shadow | 0.0000e+0 |  |  |  |
| dlg_pca_all_7 |  | ✓ |  |  | Không qua shadow | 9.4446e-4 |  |  |  |
| dlg_pca_all_8 |  | ✓ | ✓ |  | Qua shadow | 1.4006e-3 |  |  |  |
| dlg_pca_all_9 |  | ✓ | ✓ |  | Không qua shadow | 0.0000e+0 |  |  |  |
| geo_30d_active_days |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| geo_30d_days_since_first_event |  | ✓ |  |  | Không thấy trong PI hoặc lock |  |  |  |  |
| geo_30d_days_since_last_event |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| geo_30d_event_count |  | ✓ |  |  | Không thấy trong PI hoặc lock |  |  |  |  |
| geo_30d_geohash_4_nunique |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| geo_30d_geohash_5_nunique |  | ✓ |  |  | Không thấy trong PI hoặc lock |  |  |  |  |
| geo_30d_geohash_6_nunique |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| geo_30d_gh6_per_gh4 |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| geo_30d_has_event |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| geo_30d_log1p_event_count |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| geo_30d_new_gh6_count |  |  | ✓ |  | Không qua shadow | -4.7823e-5 |  |  |  |
| geo_30d_top_geohash_6_share |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| geo_30d_x_dialog_30d |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| geo_90d_active_days |  | ✓ |  |  | Không thấy trong PI hoặc lock |  |  |  |  |
| geo_90d_days_since_first_event |  | ✓ |  |  | Không thấy trong PI hoặc lock |  |  |  |  |
| geo_90d_days_since_last_event | ✓ |  |  |  | Không thấy trong PI hoặc lock |  |  |  |  |
| geo_90d_event_count | ✓ | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| geo_90d_geohash_5_nunique |  | ✓ |  |  | Không thấy trong PI hoặc lock |  |  |  |  |
| geo_90d_geohash_6_nunique |  | ✓ |  |  | Không thấy trong PI hoặc lock |  |  |  |  |
| geo_90d_gh4_entropy |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| geo_90d_gh5_entropy |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| geo_90d_gh6_entropy |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| geo_90d_has_event | ✓ |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| geo_90d_log1p_event_count |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| geo_90d_top_geohash_6_share |  | ✓ |  |  | Không thấy trong PI hoặc lock |  |  |  |  |
| geo_all_days_since_first_event |  | ✓ |  |  | Không thấy trong PI hoặc lock |  |  |  |  |
| geo_all_days_since_last_event |  | ✓ |  |  | Không thấy trong PI hoặc lock |  |  |  |  |
| geo_all_event_count |  | ✓ |  |  | Không thấy trong PI hoặc lock |  |  |  |  |
| geo_all_geohash_5_nunique |  | ✓ |  |  | Không thấy trong PI hoặc lock |  |  |  |  |
| geo_all_geohash_6_nunique |  | ✓ |  |  | Không thấy trong PI hoặc lock |  |  |  |  |
| geo_all_gh6_entropy |  | ✓ |  |  | Không thấy trong PI hoặc lock |  |  |  |  |
| geo_all_gh6_per_gh4 |  | ✓ |  |  | Không thấy trong PI hoặc lock |  |  |  |  |
| geo_all_top_geohash_6_share |  | ✓ |  |  | Không thấy trong PI hoặc lock |  |  |  |  |
| geo_all_top_gh5_share |  | ✓ |  |  | Không thấy trong PI hoặc lock |  |  |  |  |
| geo_events_per_active_day_90d |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| geo_inter_gap_mean_90d |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| geo_recency_exp_14d |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| geo_share_30d_of_90d |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| is_silent_trx_90d_active_dlg |  | ✓ |  |  | Không thấy trong PI hoặc lock |  |  |  |  |
| obs_age_days_geo |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| prior_1m_bought_any |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| prior_3m_buy_months |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| prior_6m_total_products |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| prior_all_bought_any |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| prior_all_bought_p3 |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| prior_all_bought_p4 |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| prior_all_buy_months |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| prior_all_distinct_products |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| prior_buy_rate_per_obs_mo |  |  | ✓ |  | Qua shadow | 2.3318e-3 |  |  |  |
| prior_months_since_last_buy |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| prior_p4_rate |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| raw_dialog_14_count |  |  |  | 10 | Qua shadow | 1.1658e-3 | Qua | ✓ | ✓ |
| raw_dialog_14_days |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_dialog_14_recency |  |  |  | 10 | Có trước Spearman, không vào PI |  | Loại |  | ✓ |
| raw_dialog_14_tenure |  |  |  | 10 | Không qua shadow | 1.0655e-3 | Loại |  | ✓ |
| raw_dialog_180_count |  |  |  | 10 | Không qua shadow | -3.1922e-4 | Loại |  | ✓ |
| raw_dialog_180_days |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_dialog_180_recency |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_dialog_180_tenure |  |  |  | 10 | Không qua shadow | 4.3758e-5 | Loại |  | ✓ |
| raw_dialog_30_count |  |  |  | 10 | Không qua shadow | -2.0345e-3 | Loại |  | ✓ |
| raw_dialog_30_days |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_dialog_30_recency |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_dialog_30_tenure |  |  |  | 10 | Không qua shadow | -1.3548e-3 | Loại |  | ✓ |
| raw_dialog_60_count |  |  |  | 10 | Qua shadow | 1.4231e-3 | Loại |  | ✓ |
| raw_dialog_60_days |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_dialog_60_recency |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_dialog_60_tenure |  |  |  | 10 | Không qua shadow | 0.0000e+0 | Loại |  | ✓ |
| raw_dialog_7_count |  |  |  | 10 | Không qua shadow | 6.8463e-5 | Loại |  | ✓ |
| raw_dialog_7_days |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_dialog_7_recency |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_dialog_7_tenure |  |  |  | 10 | Không qua shadow | -1.0774e-4 | Loại |  | ✓ |
| raw_dialog_90_count |  |  |  | 10 | Không qua shadow | -3.6967e-4 | Qua | ✓ | ✓ |
| raw_dialog_90_days |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_dialog_90_recency |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_dialog_90_tenure |  |  |  | 10 | Không qua shadow | 0.0000e+0 | Loại |  | ✓ |
| raw_dialog_all_count |  |  |  | 10 | Có trước Spearman, không vào PI |  | Loại |  | ✓ |
| raw_dialog_all_days |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_dialog_all_recency |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_dialog_all_tenure |  |  |  | 10 | Không qua shadow | 1.0332e-3 | Loại |  | ✓ |
| raw_geo_14_count |  |  |  | 10 | Không qua shadow | 0.0000e+0 | Loại |  | ✓ |
| raw_geo_14_days |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_geo_14_geohash_4_unique |  |  |  | 10 | Không qua shadow | 0.0000e+0 | Loại |  | ✓ |
| raw_geo_14_geohash_5_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_geo_14_geohash_6_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_geo_14_recency |  |  |  | 10 | Không qua shadow | 0.0000e+0 | Loại |  | ✓ |
| raw_geo_14_tenure |  |  |  | 10 | Không qua shadow | 0.0000e+0 | Loại |  | ✓ |
| raw_geo_180_count |  |  |  | 10 | Có trước Spearman, không vào PI |  | Loại |  | ✓ |
| raw_geo_180_days |  |  |  | 10 | Không qua shadow | 0.0000e+0 |  |  | ✓ |
| raw_geo_180_geohash_4_unique |  |  |  | 10 | Không qua shadow | 0.0000e+0 | Loại |  | ✓ |
| raw_geo_180_geohash_5_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_geo_180_geohash_6_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_geo_180_recency |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_geo_180_tenure |  |  |  | 10 | Không qua shadow | 0.0000e+0 | Loại |  | ✓ |
| raw_geo_30_count |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_geo_30_days |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_geo_30_geohash_4_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_geo_30_geohash_5_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  | Qua | ✓ | ✓ |
| raw_geo_30_geohash_6_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_geo_30_recency |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_geo_30_tenure |  |  |  | 10 | Không qua shadow | 1.7655e-4 | Loại |  | ✓ |
| raw_geo_60_count |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_geo_60_days |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_geo_60_geohash_4_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_geo_60_geohash_5_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_geo_60_geohash_6_unique |  |  |  | 10 | Không qua shadow | 0.0000e+0 |  |  | ✓ |
| raw_geo_60_recency |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_geo_60_tenure |  |  |  | 10 | Không qua shadow | 6.5769e-5 | Loại |  | ✓ |
| raw_geo_7_count |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_geo_7_days |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_geo_7_geohash_4_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_geo_7_geohash_5_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_geo_7_geohash_6_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_geo_7_recency |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_geo_7_tenure |  |  |  | 10 | Không qua shadow | 0.0000e+0 | Loại |  | ✓ |
| raw_geo_90_count |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_geo_90_days |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_geo_90_geohash_4_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_geo_90_geohash_5_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_geo_90_geohash_6_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_geo_90_recency |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_geo_90_tenure |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_geo_all_count |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| raw_geo_all_days |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| raw_geo_all_geohash_4_unique |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| raw_geo_all_geohash_5_unique |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| raw_geo_all_geohash_6_unique |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| raw_geo_all_recency |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| raw_geo_all_tenure |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| raw_prior_observed |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| raw_prior_p1_1m |  |  |  | 10 | Có trước Spearman, không vào PI |  | Qua | ✓ | ✓ |
| raw_prior_p1_2m |  |  |  | 10 | Có trước Spearman, không vào PI |  | Qua | ✓ | ✓ |
| raw_prior_p1_3m |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| raw_prior_p1_6m |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| raw_prior_p1_ever |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_prior_p1_first_recency |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_prior_p1_lag2 |  |  |  | 10 | Không qua shadow | 0.0000e+0 | Loại |  | ✓ |
| raw_prior_p1_lag3 |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| raw_prior_p1_lag6 |  |  |  | 5 | Không thấy trong PI hoặc lock |  |  |  |  |
| raw_prior_p1_recency |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_prior_p2_1m |  |  |  | 10 | Có trước Spearman, không vào PI |  | Loại |  | ✓ |
| raw_prior_p2_2m |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_prior_p2_3m |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| raw_prior_p2_6m |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| raw_prior_p2_ever |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_prior_p2_first_recency |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| raw_prior_p2_lag2 |  |  |  | 10 | Không qua shadow | 0.0000e+0 | Loại |  | ✓ |
| raw_prior_p2_lag3 |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| raw_prior_p2_lag6 |  |  |  | 5 | Không thấy trong PI hoặc lock |  |  |  |  |
| raw_prior_p2_recency |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| raw_prior_p3_1m |  |  |  | 10 | Có trước Spearman, không vào PI |  | Loại |  | ✓ |
| raw_prior_p3_2m |  |  |  | 10 | Có trước Spearman, không vào PI |  | Qua | ✓ | ✓ |
| raw_prior_p3_3m |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| raw_prior_p3_6m |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| raw_prior_p3_ever |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_prior_p3_first_recency |  |  |  | 10 | Không qua shadow | 7.8756e-4 | Qua | ✓ | ✓ |
| raw_prior_p3_lag2 |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_prior_p3_lag3 |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| raw_prior_p3_lag6 |  |  |  | 5 | Không thấy trong PI hoặc lock |  |  |  |  |
| raw_prior_p3_recency |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_prior_p4_1m |  |  |  | 10 | Có trước Spearman, không vào PI |  | Qua | ✓ | ✓ |
| raw_prior_p4_2m |  |  |  | 10 | Có trước Spearman, không vào PI |  | Qua | ✓ | ✓ |
| raw_prior_p4_3m |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| raw_prior_p4_6m |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| raw_prior_p4_ever |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_prior_p4_first_recency |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_prior_p4_lag2 |  |  |  | 10 | Không qua shadow | 8.8792e-5 | Loại |  | ✓ |
| raw_prior_p4_lag3 |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| raw_prior_p4_lag6 |  |  |  | 5 | Không thấy trong PI hoặc lock |  |  |  |  |
| raw_prior_p4_recency |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_14_count |  |  |  | 10 | Không qua shadow | 6.8986e-4 | Qua | ✓ | ✓ |
| raw_trx_14_currency11_avg |  |  |  | 10 | Không qua shadow | 0.0000e+0 | Loại |  | ✓ |
| raw_trx_14_currency11_max |  |  |  | 10 | Qua shadow | 1.9672e-3 | Qua | ✓ | ✓ |
| raw_trx_14_currency11_std |  |  |  | 10 | Không qua shadow | 0.0000e+0 | Loại |  | ✓ |
| raw_trx_14_currency11_sum |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_14_currency_unique |  |  |  | 10 | Không qua shadow | 0.0000e+0 | Loại |  | ✓ |
| raw_trx_14_days |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_14_dst_type11_unique |  |  |  | 10 | Không qua shadow | -2.2652e-4 | Qua | ✓ | ✓ |
| raw_trx_14_dst_type12_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_14_event_subtype_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_14_event_type_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_14_recency |  |  |  | 10 | Không qua shadow | 0.0000e+0 | Loại |  | ✓ |
| raw_trx_14_src_type11_unique |  |  |  | 10 | Không qua shadow | -7.0937e-4 | Loại |  | ✓ |
| raw_trx_14_src_type12_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_14_src_type21_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_14_src_type31_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_14_tenure |  |  |  | 10 | Không qua shadow | 5.2722e-4 | Qua | ✓ | ✓ |
| raw_trx_180_count |  |  |  | 10 | Không qua shadow | -1.1156e-3 | Qua | ✓ | ✓ |
| raw_trx_180_currency11_avg |  |  |  | 10 | Không qua shadow | -4.8981e-3 | Qua | ✓ | ✓ |
| raw_trx_180_currency11_max |  |  |  | 10 | Không qua shadow | 0.0000e+0 | Qua | ✓ | ✓ |
| raw_trx_180_currency11_std |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_180_currency11_sum |  |  |  | 10 | Không qua shadow | 5.0792e-4 | Loại |  | ✓ |
| raw_trx_180_currency_unique |  |  |  | 10 | Qua shadow | 1.1808e-3 | Loại |  | ✓ |
| raw_trx_180_days |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_180_dst_type11_unique |  |  |  | 10 | Không qua shadow | -3.7500e-3 | Loại |  | ✓ |
| raw_trx_180_dst_type12_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_180_event_subtype_unique |  |  |  | 10 | Qua shadow | 1.1989e-3 | Qua | ✓ | ✓ |
| raw_trx_180_event_type_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_180_recency |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_180_src_type11_unique |  |  |  | 10 | Không qua shadow | 4.0627e-4 | Qua | ✓ | ✓ |
| raw_trx_180_src_type12_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_180_src_type21_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_180_src_type31_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_180_tenure |  |  |  | 10 | Không qua shadow | 0.0000e+0 | Loại |  | ✓ |
| raw_trx_30_count |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_30_currency11_avg |  |  |  | 10 | Không qua shadow | 0.0000e+0 | Loại |  | ✓ |
| raw_trx_30_currency11_max |  |  |  | 10 | Không qua shadow | -4.3355e-4 | Loại |  | ✓ |
| raw_trx_30_currency11_std |  |  |  | 10 | Không qua shadow | 0.0000e+0 | Loại |  | ✓ |
| raw_trx_30_currency11_sum |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_30_currency_unique |  |  |  | 10 | Không qua shadow | -6.4564e-5 | Loại |  | ✓ |
| raw_trx_30_days |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_30_dst_type11_unique |  |  |  | 10 | Không qua shadow | -3.8867e-3 | Qua | ✓ | ✓ |
| raw_trx_30_dst_type12_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_30_event_subtype_unique |  |  |  | 10 | Không qua shadow | -1.6736e-3 | Qua | ✓ | ✓ |
| raw_trx_30_event_type_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_30_recency |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_30_src_type11_unique |  |  |  | 10 | Không qua shadow | -1.4273e-3 | Loại |  | ✓ |
| raw_trx_30_src_type12_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_30_src_type21_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_30_src_type31_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_30_tenure |  |  |  | 10 | Không qua shadow | 0.0000e+0 | Loại |  | ✓ |
| raw_trx_60_count |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_60_currency11_avg |  |  |  | 10 | Không qua shadow | 0.0000e+0 | Qua | ✓ | ✓ |
| raw_trx_60_currency11_max |  |  |  | 10 | Không qua shadow | -1.6172e-4 | Qua | ✓ | ✓ |
| raw_trx_60_currency11_std |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_60_currency11_sum |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_60_currency_unique |  |  |  | 10 | Không qua shadow | 1.1267e-5 | Loại |  | ✓ |
| raw_trx_60_days |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_60_dst_type11_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_60_dst_type12_unique |  |  |  | 10 | Không qua shadow | -3.6265e-3 | Qua | ✓ | ✓ |
| raw_trx_60_event_subtype_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_60_event_type_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_60_recency |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_60_src_type11_unique |  |  |  | 10 | Không qua shadow | -4.5163e-3 | Qua | ✓ | ✓ |
| raw_trx_60_src_type12_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_60_src_type21_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_60_src_type31_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_60_tenure |  |  |  | 10 | Không qua shadow | -2.6631e-4 | Loại |  | ✓ |
| raw_trx_7_count |  |  |  | 10 | Không qua shadow | -2.9369e-4 | Loại |  | ✓ |
| raw_trx_7_currency11_avg |  |  |  | 10 | Không qua shadow | -7.7430e-4 | Loại |  | ✓ |
| raw_trx_7_currency11_max |  |  |  | 10 | Không qua shadow | 0.0000e+0 | Loại |  | ✓ |
| raw_trx_7_currency11_std |  |  |  | 10 | Không qua shadow | 0.0000e+0 | Loại |  | ✓ |
| raw_trx_7_currency11_sum |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_7_currency_unique |  |  |  | 10 | Không qua shadow | 0.0000e+0 | Loại |  | ✓ |
| raw_trx_7_days |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_7_dst_type11_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_7_dst_type12_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_7_event_subtype_unique |  |  |  | 10 | Qua shadow | 1.7169e-3 | Qua | ✓ | ✓ |
| raw_trx_7_event_type_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_7_recency |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_7_src_type11_unique |  |  |  | 10 | Không qua shadow | 3.2374e-5 | Loại |  | ✓ |
| raw_trx_7_src_type12_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_7_src_type21_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_7_src_type31_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_7_tenure |  |  |  | 10 | Không qua shadow | -6.7676e-4 | Qua | ✓ | ✓ |
| raw_trx_90_count |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_90_currency11_avg |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_90_currency11_max |  |  |  | 10 | Không qua shadow | 0.0000e+0 | Loại |  | ✓ |
| raw_trx_90_currency11_std |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_90_currency11_sum |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_90_currency_unique |  |  |  | 10 | Không qua shadow | 6.9428e-5 | Loại |  | ✓ |
| raw_trx_90_days |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_90_dst_type11_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_90_dst_type12_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_90_event_subtype_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_90_event_type_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_90_recency |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_90_src_type11_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_90_src_type12_unique |  |  |  | 10 | Không qua shadow | -1.0941e-4 | Qua | ✓ | ✓ |
| raw_trx_90_src_type21_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_90_src_type31_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_90_tenure |  |  |  | 10 | Không qua shadow | 0.0000e+0 | Loại |  | ✓ |
| raw_trx_all_count |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_all_currency11_avg |  |  |  | 10 | Không qua shadow | 5.1340e-4 | Qua | ✓ | ✓ |
| raw_trx_all_currency11_max |  |  |  | 10 | Không qua shadow | -4.9719e-4 | Loại |  | ✓ |
| raw_trx_all_currency11_std |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_all_currency11_sum |  |  |  | 10 | Qua shadow | 2.4000e-3 | Qua | ✓ | ✓ |
| raw_trx_all_currency_unique |  |  |  | 10 | Qua shadow | 2.9285e-3 | Qua | ✓ | ✓ |
| raw_trx_all_days |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_all_dst_type11_unique |  |  |  | 10 | Không qua shadow | 1.9297e-4 | Qua | ✓ | ✓ |
| raw_trx_all_dst_type12_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_all_event_subtype_unique |  |  |  | 10 | Không qua shadow | -1.8206e-3 | Qua | ✓ | ✓ |
| raw_trx_all_event_type_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_all_recency |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_all_src_type11_unique |  |  |  | 10 | Không qua shadow | 6.5315e-4 | Loại |  | ✓ |
| raw_trx_all_src_type12_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_all_src_type21_unique |  |  |  | 10 | Có trước Spearman, không vào PI |  |  |  | ✓ |
| raw_trx_all_src_type31_unique |  |  |  | 10 | Không qua shadow | -3.4794e-4 | Qua | ✓ | ✓ |
| raw_trx_all_tenure |  |  |  | 10 | Không qua shadow | -4.3055e-3 | Qua | ✓ | ✓ |
| source_bitmask_30d |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| source_bitmask_90d |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_30d_active_days |  | ✓ |  |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_30d_days_since_first_event |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_30d_days_since_last_event | ✓ |  |  |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_30d_dst_type11_nunique |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_30d_dst_type12_nunique |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_30d_event_count |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_30d_event_type_nunique |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_30d_event_type_top_share |  | ✓ |  |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_30d_has_foreign |  | ✓ |  |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_30d_log1p_event_count | ✓ | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_30d_log1p_main_amount_abs_sum | ✓ | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_30d_main_amount_max |  | ✓ |  |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_30d_main_amount_median |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_30d_main_amount_signed_log_mean |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_30d_new_dst12_count |  | ✓ | ✓ | 10 | Qua shadow | 2.0411e-3 |  |  |  |
| trx_30d_new_event_subtype_count |  | ✓ | ✓ | 10 | Qua shadow | 2.6630e-3 |  |  |  |
| trx_30d_rate_vs_tenure |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_30d_src_type11_nunique |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_30d_src_type21_nunique |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_90d_days_since_first_event |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_90d_days_since_last_event | ✓ |  |  |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_90d_dst_type11_nunique |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_90d_dst_type12_nunique |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_90d_dst_type12_top_share |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_90d_event_subtype_entropy |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_90d_event_subtype_nunique |  | ✓ |  |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_90d_event_subtype_top_share |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_90d_event_type_nunique |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_90d_foreign_count |  | ✓ |  |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_90d_foreign_fraction |  | ✓ |  |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_90d_log1p_event_count | ✓ |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_90d_log1p_main_amount_abs_sum | ✓ |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_90d_log_max_minus_med |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_90d_main_amount_max |  | ✓ |  |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_90d_main_amount_median |  | ✓ |  |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_90d_main_amount_signed_log_mean |  | ✓ |  |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_90d_main_count |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_90d_src_type11_nunique |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_90d_src_type12_nunique |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_90d_src_type21_nunique |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_active_day_density_30d |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_active_day_density_90d |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_all_active_days |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_all_currency_nunique |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_all_days_since_first_event | ✓ | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_all_days_since_first_event_cap365 |  |  | ✓ | 10 | Không qua shadow | 3.0779e-4 |  |  |  |
| trx_all_days_since_last_event |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_all_dst11_missing_frac |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_all_dst_type11_nunique |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_all_dst_type12_nunique |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_all_dst_type12_top_share |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_all_event_subtype_nunique |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_all_event_type_entropy |  | ✓ | ✓ | 10 | Qua shadow | 1.8353e-3 |  |  |  |
| trx_all_event_type_nunique |  | ✓ |  |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_all_event_type_top_share |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_all_foreign_count |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_all_foreign_fraction |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_all_foreign_log1p_amt |  | ✓ |  |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_all_has_event | ✓ |  |  |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_all_has_foreign |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_all_log1p_event_count |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_all_log1p_main_amount_abs_sum |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_all_log_max_minus_med |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_all_main_amount_max |  | ✓ |  |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_all_main_amount_median |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_all_main_amount_signed_log_mean |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_all_src11_missing_frac |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_all_src_type11_nunique |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_all_src_type12_nunique |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_all_src_type12_top_share |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_all_src_type21_nunique |  | ✓ |  |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_all_src_type31_nunique |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_amt_share_30d_of_90d |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_avg_gap |  |  |  | 10 | Không qua shadow | -6.6715e-5 |  |  |  |
| trx_bursts |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_currency_30_entropy |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_currency_30_top_share |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_currency_90_entropy |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_currency_90_top_share |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_daytime_share |  |  |  | 10 | Không qua shadow | -1.8595e-4 |  |  |  |
| trx_dormant_days_gap |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_dst_type11_30_entropy |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_dst_type11_30_top_share |  |  |  | 10 | Không qua shadow | 0.0000e+0 |  |  |  |
| trx_dst_type11_90_entropy |  |  |  | 10 | Qua shadow | 1.7861e-3 |  |  |  |
| trx_dst_type11_90_top_share |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_dst_type12_30_entropy |  |  |  | 10 | Không qua shadow | 9.2054e-4 |  |  |  |
| trx_dst_type12_30_top_share |  |  |  | 10 | Không qua shadow | 0.0000e+0 |  |  |  |
| trx_dst_type12_90_entropy |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_dst_type12_90_top_share |  |  |  | 10 | Không qua shadow | -3.3450e-3 |  |  |  |
| trx_event_subtype_30_entropy |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_event_subtype_30_top_share |  |  |  | 10 | Không qua shadow | 0.0000e+0 |  |  |  |
| trx_event_subtype_90_entropy |  |  |  | 10 | Không qua shadow | -5.3114e-5 |  |  |  |
| trx_event_subtype_90_top_share |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_event_type_30_entropy |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_event_type_30_top_share |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_event_type_90_entropy |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_event_type_90_top_share |  |  |  | 10 | Không qua shadow | 1.0590e-3 |  |  |  |
| trx_first_activated_30d |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_rate_per_30d_tenure |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_regime_100p |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_regime_10_99 |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_regime_1_9 |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_share_30d_of_90d |  | ✓ | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_share_90d_of_all |  | ✓ | ✓ | 10 | Không qua shadow | 2.0713e-4 |  |  |  |
| trx_src_type11_30_entropy |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_src_type11_30_top_share |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_src_type11_90_entropy |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_src_type11_90_top_share |  |  |  | 10 | Không qua shadow | -7.6265e-4 |  |  |  |
| trx_src_type11_dst_type11_30_entropy |  |  |  | 10 | Không qua shadow | -3.9769e-3 |  |  |  |
| trx_src_type11_dst_type11_30_top_share |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_src_type11_dst_type11_90_entropy |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_src_type11_dst_type11_90_top_share |  |  |  | 10 | Không qua shadow | 1.0903e-4 |  |  |  |
| trx_src_type11_dst_type12_30_entropy |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_src_type11_dst_type12_30_top_share |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_src_type11_dst_type12_90_entropy |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_src_type11_dst_type12_90_top_share |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_src_type12_30_entropy |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_src_type12_30_top_share |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_src_type12_90_entropy |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_src_type12_90_top_share |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_src_type12_dst_type11_30_entropy |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_src_type12_dst_type11_30_top_share |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_src_type12_dst_type11_90_entropy |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_src_type12_dst_type11_90_top_share |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_src_type12_dst_type12_30_entropy |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_src_type12_dst_type12_30_top_share |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_src_type12_dst_type12_90_entropy |  |  |  | 10 | Qua shadow | 1.2959e-3 |  |  |  |
| trx_src_type12_dst_type12_90_top_share |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_src_type21_30_entropy |  |  |  | 10 | Không qua shadow | -1.1332e-3 |  |  |  |
| trx_src_type21_30_top_share |  |  |  | 10 | Không qua shadow | -5.0455e-4 |  |  |  |
| trx_src_type21_90_entropy |  |  |  | 10 | Không qua shadow | -2.1533e-4 |  |  |  |
| trx_src_type21_90_top_share |  |  |  | 10 | Qua shadow | 1.1624e-3 |  |  |  |
| trx_src_type21_dst_type11_30_entropy |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_src_type21_dst_type11_30_top_share |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_src_type21_dst_type11_90_entropy |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_src_type21_dst_type11_90_top_share |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_src_type21_dst_type12_30_entropy |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_src_type21_dst_type12_30_top_share |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_src_type21_dst_type12_90_entropy |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_src_type21_dst_type12_90_top_share |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_src_type31_30_entropy |  |  |  | 10 | Qua shadow | 1.3762e-3 |  |  |  |
| trx_src_type31_30_top_share |  |  |  | 10 | Không qua shadow | -6.3610e-4 |  |  |  |
| trx_src_type31_90_entropy |  |  |  | 10 | Không qua shadow | 5.2362e-4 |  |  |  |
| trx_src_type31_90_top_share |  |  |  | 10 | Không qua shadow | 6.0174e-4 |  |  |  |
| trx_src_type31_dst_type11_30_entropy |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_src_type31_dst_type11_30_top_share |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_src_type31_dst_type11_90_entropy |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_src_type31_dst_type11_90_top_share |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_src_type31_dst_type12_30_entropy |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_src_type31_dst_type12_30_top_share |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_src_type31_dst_type12_90_entropy |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_src_type31_dst_type12_90_top_share |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_tenure_frac_of_obs |  |  | ✓ | 10 | Không qua shadow | 8.0191e-4 |  |  |  |
| trx_to_geo_log_ratio_all |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_transition_rate |  |  |  | 10 | Không qua shadow | 0.0000e+0 |  |  |  |
| trx_tx_per_active_day_30d |  | ✓ |  |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_tx_per_active_day_all |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| trx_weekend_share |  |  |  | 10 | Không qua shadow | 0.0000e+0 |  |  |  |
| x_cross_source_change |  |  |  | 10 | Không qua shadow | 0.0000e+0 |  |  |  |
| x_dialog_30_share_90 |  |  |  | 10 | Không thấy trong PI hoặc lock |  |  |  |  |
| x_geo_30_share_90 |  |  |  | 10 | Không qua shadow | 0.0000e+0 |  |  |  |
| x_geo_dlg |  |  |  | 10 | Không qua shadow | -3.7669e-3 |  |  |  |
| x_geo_shift_prior |  |  |  | 10 | Không qua shadow | 3.8964e-4 |  |  |  |
| x_no_trx_has_dialog |  |  |  | 10 | Không qua shadow | 3.0807e-4 |  |  |  |
| x_trx_30_share_90 |  |  |  | 10 | Không qua shadow | 0.0000e+0 |  |  |  |
| x_trx_return |  |  |  | 10 | Không qua shadow | 0.0000e+0 |  |  |  |
| zero_trx_90d_x_dialog_30d |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| zero_trx_all_x_dialog_30d |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |
| zero_trx_x_geo_30d |  |  | ✓ |  | Không thấy trong PI hoặc lock |  |  |  |  |

## Nguồn

- [Baseline V2, cấu hình raw_TGD_14](https://github.com/AnhQun18/Propensity/blob/main/configs/baseline_v2_evaluation_spec.json)
- [FE-v2, danh sách khóa](https://drive.google.com/file/d/1kAOpp2-5BRU5UszKAYZExqDCEmYzPeXm/view?usp=drivesdk)
- [H3 FE150, danh sách khóa](https://github.com/AnhQun18/Propensity/blob/main/outputs/h3_propensity/metrics/fe_h3_150_locked.json)
- [H3 Rolling, checkpoint OOT](https://drive.google.com/drive/folders/1ZukyDMyS3Dryo7LGXvvS7F0lU3d8o2gZ)
- [H4, cấu hình khóa và nhật ký](https://drive.google.com/drive/folders/1o3qxm-nhZ2FdZrL9B-z8bNH8Tv0SzED2)
