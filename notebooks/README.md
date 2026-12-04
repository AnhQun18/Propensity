# Notebook của dự án

Chọn kernel Python của `.venv` khi mở notebook trên máy. Hướng dẫn cài đặt và vị trí dữ liệu nằm ở [README của dự án](../README.md#cài-đặt-và-kiểm-tra-trên-windows).

## Khám phá và chuẩn bị dữ liệu

| Notebook | Nội dung |
| --- | --- |
| [00 · Xem trước dữ liệu](00_data_preview_head5.ipynb) | Xem nhanh cấu trúc và năm dòng đầu của các bảng MBD-mini |
| [01 · EDA tổng hợp](01_eda_full.ipynb) | Khám phá nhãn mua, TRX, GEO, DIALOG và các tín hiệu đa nguồn |
| [06 · Chuẩn bị dữ liệu](06_data_processing.ipynb) | Xử lý dữ liệu và dựng đặc trưng theo mốc dự báo |
| [07 · Hợp nhất dữ liệu](07_merge_processed.ipynb) | Hợp nhất các bảng đã xử lý |

## Thực nghiệm mô hình

| Notebook | Nội dung |
| --- | --- |
| [08 · Top-50](models/08_baseline_top50.ipynb) | Baseline tinh gọn cho H=1 và H=3 |
| [09 · Full-252](models/09_baseline_full252.ipynb) | So sánh các nhóm biến và đóng góp của biến ngoài Top-50 |
| [10 · Benchmark](models/10_baseline_benchmark_suite.ipynb) | So sánh baseline từ luật đến mô hình và kiểm tra tách khách OOC |
| [11 · Baseline v2](models/11_baseline_v2_colab.ipynb) | Đánh giá H=1 cuốn chiếu theo tháng với 5 fold tách khách |
| [12 · FE-v2](models/12_fe_v2_and_verification_colab.ipynb) | Kiểm chứng và thử nghiệm đặc trưng FE-v2 |
| [13 · H=3 Stages 1–2](models/13_h3_propensity_full_colab.ipynb) | Baseline Top-50, kiểm toán và thử nghiệm FE-150 |
| [14 · H=3 Wide Rolling](models/14_h3_wide_rolling_colab.ipynb) | Đánh giá theo mốc cuốn chiếu và hai mốc Test tháng 10–11 |
| [15 · H=4 Wide Rolling](models/15_h4_wide_rolling_colab.ipynb) | Thử nghiệm chân trời bốn tháng và đối chiếu đặc trưng với H=3 |
| [16 · H=1 Baseline và Update](models/16_h1_baseline_to_update_colab.ipynb) | Xây baseline, chọn biến, kiểm thử ngoài thời gian và phân tích theo nhóm |
| [17 · H=3 OOT](models/17_h3_burnin1_from_nb16_colab.ipynb) | Burn-in tháng 02, Validation tháng 06–08 và Locked OOT tháng 11/2022 trên toàn bộ tệp |

Notebook 17 là nguồn kết quả H=3 trong bộ slide All MBD mini. Notebook 16 cung cấp các kiểm tra H=1 trong phụ lục. [Bộ slide](../docs/presentations/index.html) · [Hướng dẫn thuyết trình](../docs/presentations/HUONG_DAN_THUYET_TRINH_MBD_MINI.md)

## Kiểm tra đồng bộ notebook chuẩn bị dữ liệu

Chạy từ thư mục gốc để kiểm tra mã nguồn nhúng trong notebook 06 và 07.

```powershell
.venv/Scripts/python.exe src/scripts/sync_preparation_notebook.py --check
```
