# Script phục vụ Báo cáo, Chuẩn bị dữ liệu & Mô hình hóa (`src/scripts/`)

## 1. Báo cáo 1 — Understanding Data (`presentations/MBD MINI UNDERSTANDING DATA.pdf` & `All MBD mini.pdf`)
- `analyze_dataset_eda.py`: Tạo `customer_month_snapshots.parquet` và bảng tổng hợp cho Báo cáo 1.
- `check_trans_count_target_history.py`: Kiểm chứng `diff_trans_date` NaN gắn với `trans_count = 0`.
- `audit_trx_nulls.py`, `audit_trx_outliers.py`: Kiểm tra chất lượng, cặp null và ngoại lai lớn nhất TRX.
- `extend_eda_geo_population.py`, `plot_geo_g4_concentration.py`: Đa dạng ô `geohash_4` & tỷ lệ tập trung ô chính `70,6%`.
- `analyze_full_population_temporal_eda.py`: Dựng panel `all_customer_months.parquet` & bảng trước/sau tháng mua theo giờ Moscow.
- `plot_geo_purchase_event_study.py`: Biểu đồ GEO & DIALOG quanh tháng mua.
- `plot_dialog_label_date_transition.py`: Biểu đồ GEO & DIALOG quanh ngày ghi nhận nhãn `±30 ngày` Moscow.
- `plot_source_presence_target.py`: Tỷ lệ mua theo sự có mặt nguồn GEO / DIALOG ở tháng `T-1` kèm CI bootstrap.

*(Các script vẽ biểu đồ lẻ cho TRX, GEO, DIALOG nằm trong `outputs/trx_charts/`, `outputs/geo_charts/`, `outputs/dialog_charts/`, `outputs/repeat_purchase_review/` và được gọi trực tiếp từ notebooks `01`–`04`.)*

## 2. Báo cáo 2 — Deep Insights (`presentations/MBD_MINI_DEEP_INSIGHTS_DECK.pdf` & `All MBD mini.pdf`)
- `complete_eda_figures_moscow.py`, `extend_eda_monthly_features.py`: Tạo hồ sơ hàng tháng `event_type_monthly_profiles.parquet` và `geohash_4_monthly_profiles.parquet`.
- `audit_insights_checklist.py`: Đối soát raw, tạo `segment_cards.csv` và `monthly_segment_cards.csv`.
- `explore_geo_trx_deep.py`: Kiểm định `event_type` mới/đa dạng, `trx_surge_ratio`, `geohash_4` mobility và ma trận `TRX × GEO`.
- `build_clean_presentation.py`: Xuất 8 slide PNG và `presentations/MBD_MINI_DEEP_INSIGHTS_DECK.pdf`.

## 3. Baseline (`H=1`), Kiểm định & Feature Engineering (`FE-v1` / `FE-v2`)
- `build_moscow_features.py`: Xây dựng bảng đặc trưng chuẩn giờ Moscow (`UTC+3`).
- `run_baseline_ladder.py`, `run_moscow_ladder.py`: Chạy bậc thang baseline đa tầng.
- `run_fe_v1_ablation.py`: Thực nghiệm ablation `FE-v1` đa seed theo đặc tả đóng băng.
- `run_baseline_v2.py`: CLI thực thi Baseline v2 (`Protocol B` Rolling OOC).
- `build_fe_v2_candidates.py`, `run_fe_v2_pipeline.py`: Xây dựng ứng viên và chạy pipeline `FE-v2` (`<= 120` biến).
- `verify_group1_dialog_eda.py`, `verify_group1_models_fast.py`, `verify_group2_utc_and_pi.py`, `verify_group3_fast_stats.py`, `verify_group3_multiseed.py`: Bộ kiểm chứng kỹ thuật cho DIALOG, múi giờ, slice và đa seed.

## 4. Mô hình Propensity `H=3` & Bản trình bày Wide Rolling
- `build_h3_stage1_delta.py`, `build_h3_stage2_eda_fe.py`: Đóng gói đặc trưng delta cho Stage 1 và Stage 2 `H=3`.
- `run_h3_colab_stage1_baselines_and_verify.py`, `run_h3_colab_stage2_fe150_and_final.py`: Thực thi Stage 1 (5 baseline + 6 cảnh báo) và Stage 2 (FE-150) trên Colab GPU.
- `compute_h3_m4_shap.py`: Tính TreeSHAP trên tập Locked OOT `2022-11` (`pres_03_m4_shap_beeswarm.png`).
- `generate_h3_report_and_figures.py`: Xuất hình ảnh và báo cáo `docs/reports/H3_PROPENSITY_REPORT.md`.
- `build_h3_wide_rolling_presentation.py`, `build_h3_wide_rolling_pptx.py`: Xuất `presentations/H3_WIDE_ROLLING_PRESENTATION.pdf` và `presentations/H3_WIDE_ROLLING_PRESENTATION_CANVA.pptx`.

## 5. Tạo & Đồng bộ Notebook / Kiểm tra Dữ liệu
- `build_report_notebooks.py`, `build_baseline_notebooks.py`, `build_benchmark_notebook.py`, `build_baseline_v2_colab_notebook.py`: Sinh các notebook báo cáo & baseline.
- `sync_preparation_notebook.py`: Kiểm tra/đồng bộ mã thư viện nhúng trong `notebooks/06_data_processing.ipynb` và `notebooks/07_merge_processed.ipynb`.
- `validate_prepared_data.py`: Kiểm tra đầu ra của quy trình chuẩn bị dữ liệu.
