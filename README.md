# MBD-mini — Dự đoán xu hướng mua sản phẩm

Dự án xếp hạng khách hàng theo khả năng mua ít nhất một trong bốn sản phẩm ngân hàng, dựa trên lịch sử mua, giao dịch (`TRX`), vị trí (`GEO`) và hội thoại (`DIALOG`). MBD-mini có **100.224 khách hàng** và **12 tháng nhãn**, từ 02/2022 đến 01/2023. Hai chân trời dự báo chính là một tháng (`H=1`) và ba tháng (`H=3`).

## Bắt đầu từ đâu

- **Xem bản trình bày.** Bộ All MBD mini gồm 28 slide, từ khám phá dữ liệu đến kết quả H=3 và phụ lục kiểm chứng H=1. Mở HTML trong trình duyệt và bấm **G** để xem mục lục. [Bản trình bày HTML](docs/presentations/index.html) · [Canva](https://canva.link/yq4zss72ntwfh2v)
- **Chuẩn bị thuyết trình.** Tài liệu có lời thoại theo từng slide, nhịp gợi ý 12 phút, câu chuyển và phần hỏi đáp. [Hướng dẫn thuyết trình](docs/presentations/HUONG_DAN_THUYET_TRINH_MBD_MINI.md)
- **Xem dữ liệu và kết quả.** Bắt đầu bằng Notebook 00 để xem các bảng, Notebook 01 để đọc EDA và Notebook 17 để xem kết quả H=3. [Xem mẫu dữ liệu](notebooks/00_data_preview_head5.ipynb) · [EDA tổng hợp](notebooks/01_eda_full.ipynb) · [Notebook 17](notebooks/models/17_h3_burnin1_from_nb16_colab.ipynb)

## Kết quả H=3 trong bộ slide chính

Tại mốc dự báo `T`, nhãn H=3 ghi nhận khách mua trong ít nhất một tháng thuộc `T`, `T+1` và `T+2`. Đặc trưng hành vi chỉ dùng sự kiện trước 00:00 ngày đầu tháng `T` theo giờ Moscow (UTC+3). Notebook 17 dùng 02/2022 để tạo lịch sử nhãn ban đầu, chọn cấu hình qua ba mốc Validation 06–08/2022 rồi khóa cấu hình trước khi chấm Test ở mốc 11/2022. Kỳ Test dự báo cửa sổ 11/2022–01/2023 cho toàn bộ 100.224 khách, trong đó 2.173 khách mua. Cùng một khách có thể xuất hiện ở các mốc Train và Test khác nhau. [Notebook 17](notebooks/models/17_h3_burnin1_from_nb16_colab.ipynb) · [Đặc tả lịch đánh giá](src/configs/h3_burnin1_oot_spec.json)

| Mô hình | PR-AUC · 112 → 224 biến | Lift@1% · 112 → 224 biến |
| --- | ---: | ---: |
| LightGBM | 0,07878 → 0,08843 | 7,36× → 8,65× |
| CatBoost | 0,08029 → 0,09175 | 7,13× → 8,78× |

PR-AUC đánh giá chất lượng xếp hạng với nhãn mua hiếm. Lift@1% là tỷ lệ mua của nhóm 1% khách có điểm cao nhất chia cho tỷ lệ mua toàn tệp ở cùng mốc. Trong kỳ Test này, top 1% của CatBoost với 224 biến có tỷ lệ mua 19,04%, so với 2,17% toàn tệp. [Kết quả Test trên slide](docs/presentations/index.html#slide-21)

## Các thử nghiệm trước

- **H=1 từ baseline đến update.** Notebook 16 lưu kết quả Test theo tháng và các kiểm tra bổ sung dùng trong phụ lục slide. [Notebook 16](notebooks/models/16_h1_baseline_to_update_colab.ipynb)
- **H=3 và H=4 Wide Rolling.** Các thử nghiệm ở Notebook 14–15 có giao thức và kỳ đánh giá riêng. [Báo cáo H=3](docs/reports/H3_WIDE_ROLLING_REPORT.md) · [Báo cáo H=4](docs/reports/H4_ROLLING_REPORT.md) · [Slide Wide Rolling](docs/presentations/h3-wide-rolling.html)
- **Baseline và phân tích đóng góp đặc trưng.** Danh mục tài liệu tập hợp Baseline v1/v2, FE-v1, các bộ slide thành phần và kiểm toán dữ liệu. [Tài liệu dự án](docs/README.md)

## Cấu trúc dự án

| Đường dẫn | Nội dung |
| --- | --- |
| [`notebooks/`](notebooks/README.md) | Xem trước dữ liệu, EDA, chuẩn bị và hợp nhất dữ liệu |
| [`notebooks/models/`](notebooks/models/) | Notebook 08–17 cho baseline, kiểm chứng và thực nghiệm mô hình |
| [`docs/`](docs/README.md) | Từ điển dữ liệu, đặc tả, báo cáo, bộ slide và hướng dẫn thuyết trình |
| [`src/`](src/README.md) | Mã Python, cấu hình, script và kiểm thử |
| [`sample_data/`](sample_data/README.md) | Dữ liệu Parquet mẫu phân tầng của 1.000 khách hàng |
| `data/` | Dữ liệu gốc và dữ liệu xử lý trên máy, được Git bỏ qua |

## Cài đặt và kiểm tra trên Windows

Dùng **Python 3.11 trở lên** để cài DuckDB cho luồng chuẩn bị dữ liệu và mô hình. Chạy từ thư mục gốc dự án. Để tái lập trên toàn bộ dữ liệu, đặt dữ liệu gốc tại `data/MBD-mini/` theo cấu trúc được mô tả trong tài liệu. [Mô tả tập dữ liệu](docs/DATASETS.md) · [Nguồn MBD-mini](https://huggingface.co/datasets/ai-lab/MBD-mini)

```powershell
python -m venv .venv
.venv/Scripts/python.exe -m pip install -e ".[eda,prepare,model,notebook]"
.venv/Scripts/python.exe -m unittest discover -s src/tests
.venv/Scripts/python.exe src/scripts/sync_preparation_notebook.py --check
```
