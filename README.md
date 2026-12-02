# MBD-mini: Khám phá Dữ liệu, Phân tích Chuyên sâu & Mô hình Propensity Đa phương thức

LINK CANVA: [PROPENSITY](https://canva.link/yq4zss72ntwfh2v)

Repository tổng hợp toàn bộ quy trình nghiên cứu bài toán **Propensity đa phương thức** (`TRX`, `GEO`, `DIALOG`) trên bộ dữ liệu ngân hàng **MBD-mini** (`100.224` khách hàng × `12` tháng nhãn `02/2022–01/2023`), bao gồm: EDA hiểu dữ liệu, phân tích chuyên sâu, chuẩn bị dữ liệu chống rò rỉ theo giờ Moscow (`UTC+3`), hệ thống Baseline (`H=1` & `H=3`) và mô hình chốt **Wide Rolling (`H3 175v` & `H4 211v`)**.

## Báo cáo & Bản trình bày chính

### Bản trình bày (`presentations/`)
- **[`All MBD mini.pdf`](presentations/All%20MBD%20mini.pdf)** & **[`All MBD mini.html`](presentations/All%20MBD%20mini.html)** *(26 slides — bản tổng hợp chính thức)*: Gồm 4 phần liên mạch:
  1. Hiểu dữ liệu (*Understanding Data*)
  2. Phát hiện chuyên sâu (*Deep Insights*)
  3. Mô hình `H=3 Wide Rolling` & cập nhật `H4 (211 biến)`
  4. Phụ lục đối chiếu OOT (`H3 175v` vs `H4 211v`)
- Bộ deck thành phần:
  - [`MBD_MINI_UNDERSTANDING_DATA_SELECTED.pdf`](presentations/MBD_MINI_UNDERSTANDING_DATA_SELECTED.pdf) / [`understanding-data.html`](presentations/understanding-data.html) *(và bản đầy đủ 24 slides [`MBD MINI UNDERSTANDING DATA.pdf`](presentations/MBD%20MINI%20UNDERSTANDING%20DATA.pdf))*
  - [`MBD_MINI_DEEP_INSIGHTS_CANVA_6.pdf`](presentations/MBD_MINI_DEEP_INSIGHTS_CANVA_6.pdf) / [`deep-insights.html`](presentations/deep-insights.html) *(và bản đầy đủ 8 slides [`MBD_MINI_DEEP_INSIGHTS_DECK.pdf`](presentations/MBD_MINI_DEEP_INSIGHTS_DECK.pdf))*
  - [`H3_WIDE_ROLLING_PRESENTATION.pdf`](presentations/H3_WIDE_ROLLING_PRESENTATION.pdf) / [`H3_WIDE_ROLLING_PRESENTATION_CANVA.pptx`](presentations/H3_WIDE_ROLLING_PRESENTATION_CANVA.pptx) / [`h3-wide-rolling.html`](presentations/h3-wide-rolling.html)

### Báo cáo kỹ thuật (`docs/reports/`)
- **[`H3_WIDE_ROLLING_REPORT.md`](docs/reports/H3_WIDE_ROLLING_REPORT.md)**: Báo cáo kỹ thuật toàn diện `H=3 Wide Rolling`, locked test song song `10/2022–11/2022` và đối chiếu `H3 175v` vs `H4 211v`.
- **[`H4_ROLLING_REPORT.md`](docs/reports/H4_ROLLING_REPORT.md)** & **[`H4_FEATURE_LINEAGE_AUDIT.md`](docs/reports/H4_FEATURE_LINEAGE_AUDIT.md)**: Báo cáo thực nghiệm `H4 rolling` (211 biến `B0`, 34 biến `B1`, SHAP) và đối chiếu phả hệ đặc trưng từ `V2–H3` sang `H4`.
- **[`H3_PROPENSITY_REPORT.md`](docs/reports/H3_PROPENSITY_REPORT.md)**: Tái thiết kế bài toán `H=3` (Stage 1 Top-50, 6 kiểm chứng cảnh báo, Stage 2 FE-150).
- **[`BASELINE_V2.md`](docs/reports/BASELINE_V2.md)**, **[`BASELINE.md`](docs/reports/BASELINE.md)**, **[`BASELINE_V1_VS_V2_DIFF.md`](docs/reports/BASELINE_V1_VS_V2_DIFF.md)** & **[`FE_V1_ABLATION_REPORT.md`](docs/reports/FE_V1_ABLATION_REPORT.md)**: Hệ thống Baseline `H=1` chuẩn Moscow (`Protocol A` & `Protocol B` Rolling OOC) và ablation `FE-v1`.

## Cấu trúc thư mục

| Đường dẫn | Vai trò |
| --- | --- |
| [`docs/`](docs/README.md) | Tài liệu dự án: từ điển dữ liệu ([`dict/mbd_mini.md`](docs/dict/mbd_mini.md)), mô tả tập dữ liệu ([`DATASETS.md`](docs/DATASETS.md)), đặc tả đóng băng (`*_FROZEN_SPEC.md`), báo cáo kỹ thuật ([`docs/reports/`](docs/reports/)) và bảng/hình EDA nền |
| [`notebooks/`](notebooks/README.md) | **15 notebook** đầy đủ từ EDA báo cáo (`01`–`05`), chuẩn bị & hợp nhất dữ liệu (`06`–`07`), Baseline `H=1`/`H=3` (`08`–`13`) đến `H3`/`H4` Wide Rolling trên Colab (`14`–`15`) |
| [`src/`](src/README.md) | Mã nguồn core: 5 package EDA tái sử dụng (`data_io`, `data_profiler`, `data_audit`, `eda_advanced`, `eda_report`), thư viện bài toán MBD-mini (`mbd_mini_eda`, `propensity_data`, `propensity_model`, `baseline_v2`, `h3_pipeline`), [`src/scripts/`](src/scripts/README.md), [`src/configs/`](src/configs/) và bộ kiểm thử [`src/tests/`](src/tests/) |
| [`sample_data/`](sample_data/README.md) | Dữ liệu Parquet mẫu phân tầng của `1.000` khách hàng (`seed=42`) để xem nhanh cấu trúc MBD-mini |
| [`presentations/`](presentations/) | Bộ bản trình bày PDF, HTML và PPTX Canva chính thức |
| [`outputs/`](outputs/) | Kết quả thực nghiệm, bảng metrics, biểu đồ và artifact phục vụ báo cáo |
| `data/` | Dữ liệu cục bộ (Git-ignored): bộ gốc `data/MBD-mini/` và bảng hợp nhất `data/processed/` |
| [`pyproject.toml`](pyproject.toml) | Khai báo Python, package, CLI và toàn bộ dependency |
| [`README.md`](README.md) | Tài liệu mô tả tổng quan repository |

## Cài đặt & Kiểm thử

Yêu cầu Python 3.10+ (Python 3.11+ cho DuckDB). Để chạy trên toàn bộ dữ liệu gốc, đặt bộ [ai-lab/MBD-mini](https://huggingface.co/datasets/ai-lab/MBD-mini) tại `data/MBD-mini/`.

```powershell
python -m venv .venv
.venv/Scripts/python.exe -m pip install -e ".[eda,prepare,model,notebook,presentation]"
.venv/Scripts/python.exe -m unittest discover -s src/tests
.venv/Scripts/python.exe src/scripts/sync_preparation_notebook.py --check
```

## Quy ước nghiên cứu chính

Mọi phân tích chuyên sâu và mô hình hóa sử dụng toàn bộ `100.224` khách hàng và mốc cutoff `00:00` ngày mùng 1 tháng nhãn theo giờ Moscow (`Europe/Moscow`, `UTC+3`), đặc trưng chỉ lấy sự kiện nghiêm ngặt trước cutoff (`event_time_msk < cutoff_msk`). Với bài toán `H=3` (`y_h3`), áp dụng chia 5-fold tách khách (`Out-of-Client`) kết hợp embargo 2 tháng giữa các kỳ huấn luyện và tập kiểm định ngoài thời gian (`Locked OOT Test`).
