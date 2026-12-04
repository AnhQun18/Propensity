# Tài liệu dự án (`docs/`)

## Bản trình bày

- **All MBD mini** gồm 28 slide về dữ liệu, phân tích khám phá, kết quả H=3 và phụ lục kiểm chứng H=1. [Bản HTML chính](presentations/index.html) · [Hướng dẫn thuyết trình](presentations/HUONG_DAN_THUYET_TRINH_MBD_MINI.md) · [Bản PDF lưu trữ](presentations/All%20MBD%20mini.pdf)
- **Các bộ slide thành phần.** [Understanding Data](presentations/understanding-data.html) · [Deep Insights](presentations/deep-insights.html) · [H3 Wide Rolling](presentations/h3-wide-rolling.html)

## 1. Dữ liệu & Chuẩn bị dữ liệu
- [`dict/mbd_mini.md`](dict/mbd_mini.md): Từ điển dữ liệu MBD-mini — tài liệu tham chiếu chính về schema, khóa nối và nhãn.
- [`DATASETS.md`](DATASETS.md): Nguồn dữ liệu, định nghĩa bài toán `any-product`, quy ước múi giờ Moscow và giới hạn diễn giải.
- [`propensity_data_preparation.md`](propensity_data_preparation.md): Quy trình chuẩn bị dữ liệu trước cutoff (`propensity_data`) và [`preprocessing_fixes_20261110.md`](preprocessing_fixes_20261110.md).

## 2. Báo cáo mô hình hóa & Kiểm toán ([`reports/`](reports/))
- [Notebook 17](../notebooks/models/17_h3_burnin1_from_nb16_colab.ipynb) và [đặc tả H=3 OOT](../src/configs/h3_burnin1_oot_spec.json) ghi lại lịch đánh giá và kết quả của bộ slide chính.
- [Đề xuất kiểm chứng độc lập khi bỏ `DIALOG`](reports/no_dialog_independent_verification.md) mô tả cách chạy lại bước chọn biến và huấn luyện với các nguồn dữ liệu còn lại.
- [`reports/H3_WIDE_ROLLING_REPORT.md`](reports/H3_WIDE_ROLLING_REPORT.md): Báo cáo kỹ thuật toàn diện `H=3 Wide Rolling` & đối chiếu `H3 175v` vs `H4 211v`.
- [`reports/H4_ROLLING_REPORT.md`](reports/H4_ROLLING_REPORT.md): Kết quả thực nghiệm `H4 rolling` (211 biến `B0`, 34 biến `B1`, OOT tháng 10–11, SHAP).
- [`reports/H4_FEATURE_LINEAGE_AUDIT.md`](reports/H4_FEATURE_LINEAGE_AUDIT.md): Đối chiếu phả hệ đặc trưng từ `V2–H3` sang `H4`.
- [`reports/H3_PROPENSITY_REPORT.md`](reports/H3_PROPENSITY_REPORT.md): Tái thiết kế bài toán `H=3` (Stage 1 Top-50, kiểm chứng 6 cảnh báo, Stage 2 FE-150).
- [`reports/BASELINE_V2.md`](reports/BASELINE_V2.md): Báo cáo chi tiết Baseline v2 (`Protocol B` Rolling theo tháng × OOC).
- [`reports/BASELINE_V1_VS_V2_DIFF.md`](reports/BASELINE_V1_VS_V2_DIFF.md): Đối chiếu kiến trúc và kết quả Baseline v1 vs Baseline v2.
- [`reports/BASELINE.md`](reports/BASELINE.md): Báo cáo hệ thống Baseline v1 chuẩn Moscow (`UTC+3`).
- [`reports/FE_V1_ABLATION_REPORT.md`](reports/FE_V1_ABLATION_REPORT.md): Báo cáo đánh giá đóng góp nguồn dữ liệu, họ mô hình và `FE-v1`.

## 3. Đặc tả đóng băng & Đối soát EDA
- [`BASELINE_V2_FROZEN_SPEC.md`](BASELINE_V2_FROZEN_SPEC.md): Đặc tả đóng băng Baseline v2 (khóa SHA-256 cùng `src/configs/baseline_v2_evaluation_spec.json`).
- [`FE_V1_FROZEN_SPEC.md`](FE_V1_FROZEN_SPEC.md): Đặc tả đóng băng tiền thực nghiệm `FE-v1` (khóa SHA-256 cùng `src/configs/fe_v1_evaluation_spec.json`).
- [`eda_insights_checklist_20261119.md`](eda_insights_checklist_20261119.md): Tổng hợp insight & checklist EDA chuẩn Moscow.
- [`eda_two_lists_audit_20261118.md`](eda_two_lists_audit_20261118.md): Đối soát phạm vi EDA theo quy ước hiện hành và phân biệt kết quả cũ.
- [`mbd_mini_eda_audit.md`](mbd_mini_eda_audit.md) & [`mbd_mini_eda_validation.json`](mbd_mini_eda_validation.json): Kiểm kê gói EDA nền và mẫu `1.000` khách tại `sample_data/mbd_mini/`.

## 4. Bằng chứng kiểm tra dữ liệu & Bảng EDA nền đang sử dụng
- `mbd_inventory/`, `mbd_temporal_coverage/`, `propensity_feasibility/`, `mbd_comparison/`: Bằng chứng kiểm kê khóa nối, độ phủ thời gian, tính khả thi và đối chiếu MBD vs MBD-mini.
- [`report/`](report/), [`mbd_mini_eda/`](mbd_mini_eda/) và [`deliverables/`](deliverables/) lưu bảng và hình EDA về nhãn, độ phủ, chất lượng dữ liệu và giá trị giao dịch.
