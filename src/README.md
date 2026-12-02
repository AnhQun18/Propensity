# Mã nguồn (`src/`)

Thư mục `src/` tổ chức toàn bộ mã nguồn core, cấu hình và bộ kiểm thử của dự án thành **3 nhóm rõ ràng**:
1. **5 package độc lập cho Đọc dữ liệu, Thống kê mô tả & EDA** — sẵn sàng tái sử dụng độc lập.
2. **Mã nguồn bài toán MBD-mini** — chuẩn bị dữ liệu, mô hình Baseline v1/v2, pipeline `H=3` và các script phục vụ báo cáo.
3. **Cấu hình (`configs/`) & Kiểm thử tự động (`tests/`)**.

---

## A. 5 Package độc lập cho Đọc, Thống kê mô tả & EDA

Mỗi package hỗ trợ đa định dạng đầu vào (Parquet/Hive, CSV/TSV, JSON/JSONL, Feather/IPC, ORC, Excel, SQLite, DuckDB, DataFrame/Arrow) và hỗ trợ import trực tiếp (`from src.<package> import ...` hoặc `pip install -e .`).

| Bước | Package | Nhiệm vụ | Tài liệu |
| :-: | :--- | :--- | :--- |
| **1. Đọc & Kiểm kê** | `data_io/` | Đọc/ghi đa định dạng (10+ format), streaming batch, kiểm kê song song, băm fingerprint bất biến, `RunManifest` & `DuckDBSession` | [`data_io/README.md`](data_io/README.md) |
| **2. Thống kê mô tả** | `data_profiler/` | `describe_table` + engine quét 1-pass out-of-core bằng SQLite (`OnlineMoments`, `UniformSample`, quantiles, `PrimaryCodeGrouper`) | [`data_profiler/README.md`](data_profiler/README.md) |
| **3. EDA Chất lượng** | `data_audit/` | Kiểm toán đồng thiếu (`joint co-missingness`), ngoại lai đơn biến & trong nhóm (`log-MAD`), độ phủ thời gian đa nguồn, kiểm tra khóa nối | [`data_audit/README.md`](data_audit/README.md) |
| **4. EDA Nâng cao** | `eda_advanced/` | Tương quan, Cramér's V, VIF, quét tín hiệu target (IV/WoE/AUC/KS), Drift (PSI/KS/Wasserstein/JS), cluster bootstrap CI, event study, Shift-Share | [`eda_advanced/README.md`](eda_advanced/README.md) |
| **5. Biểu đồ & Báo cáo EDA** | `eda_report/` | Xuất báo cáo Markdown/CSV/JSON + Mermaid ERD chặn rò rỉ cột định danh, biểu đồ EDA headless & `SlideBuilder` PDF 16:9 | [`eda_report/README.md`](eda_report/README.md) |

---

## B. Mã nguồn bài toán MBD-mini

| Vị trí | Vai trò |
| --- | --- |
| `propensity_data/` | Thư viện chuẩn bị dữ liệu trước cutoff, khóa schema, hợp nhất bảng và CLI cho MBD-mini |
| `propensity_model/` | Pipeline huấn luyện & đánh giá mô hình Baseline v1 (Top-50 & Full-252) |
| `baseline_v2/` | Thư viện thực thi giao thức Baseline v2 (`Protocol B` Rolling theo tháng × OOC, SHA-256 spec lock, chẩn đoán) |
| `h3_pipeline/` | Thư viện cho bài toán `H=3`: chống rò rỉ embargo 2 tháng, ánh xạ nhãn `y_h3`, chọn biến trên Val & tuning GPU |
| `mbd_mini_eda/` | Package thống kê mô tả nền tảng và cờ `currency` cho MBD-mini |
| `audit_mbd_inventory.py`, `audit_mbd_join_questions.py` | Kiểm kê dữ liệu, ERD và khóa nối (Báo cáo 1) |
| `audit_mbd_temporal_coverage.py`, `audit_mbd_full_history_missingness.py` | Độ phủ thời gian các nguồn & thiếu log toàn lịch sử (Báo cáo 1) |
| `audit_any_product_cohorts.py` | Kiểm tra nhãn `y_any` và cohort (Báo cáo 1) |
| [`scripts/`](scripts/README.md) | Các script chạy EDA, chuẩn bị đặc trưng, kiểm định, mô hình hóa và xuất bản trình bày |

---

## C. Cấu hình & Kiểm thử

| Vị trí | Vai trò |
| --- | --- |
| `configs/` | Các file đặc tả JSON (`propensity_processing.json`, `baseline_top50.json`, `baseline_full252.json`, `baseline_v2_evaluation_spec.json`, `fe_v1_evaluation_spec.json`, `h3_propensity_spec.json`, `mbd_mini_eda.json`) |
| `tests/` | Bộ kiểm thử tự động `unittest` cho toàn bộ package, guard chống rò rỉ `H=3` và đồng bộ notebook (`python -m unittest discover -s src/tests`) |
