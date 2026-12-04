# Mục Kiểm Chứng Độc Lập: Loại Bỏ Hoàn Toàn `DIALOG` (No-Dialog Ablation Protocol)

Đây là thiết kế đề xuất cho các thí nghiệm ablation. Các mốc Test bên dưới thuộc phạm vi đề xuất này. Lịch đánh giá đã khóa của Notebook 17 nằm trong [đặc tả H=3 OOT](../../src/configs/h3_burnin1_oot_spec.json).

## 1. Câu hỏi cốt lõi: Cắt bỏ `DIALOG` có bị ảnh hưởng bởi mô hình đã fit với `DIALOG` không?

**Có — nếu cắt sai thời điểm.** Cần phân biệt rõ 3 mức độ:

| Mức độ cắt `DIALOG` | Cách thực hiện | Có bị ảnh hưởng bởi mô hình đã fit với `DIALOG` không? | Đánh giá khoa học |
| :--- | :--- | :--- | :--- |
| **1. Cắt/Che lúc suy luận (Inference Masking)** | Dùng model đã train có `DIALOG`, gán `NaN`/`0` cho các cột `dialog_*`, `dlg_*` lúc test | **Bị ảnh hưởng NẶNG.** Các nhánh cây, chuẩn hóa, OOC Calibrator và trọng số ensemble vẫn đang kỳ vọng tín hiệu `DIALOG`. | **CẤM dùng** để kết luận hiệu năng khi thiếu `DIALOG` (chỉ dùng để đo độ nhạy/permutation importance). |
| **2. Cắt cột rồi Retrain trên tập biến đã khóa (Fixed-Pool Retrain)** | Bỏ `dialog_*`/`dlg_*` khỏi danh sách biến đã chọn (`top50` hoặc `K*`), rồi **fit lại từ đầu** GBDT + Calibrator trên `(fold != k)` | **Không bị ảnh hưởng bởi trọng số mô hình cũ**, *nhưng* **vẫn bị ảnh hưởng gián tiếp bởi Feature Selection cũ** (Spearman & `K*` đã phân bổ slot dựa trên sự tồn tại của `DIALOG`). | Dùng làm **Tier A** (đo đóng góp cận biên của `DIALOG` khi giữ cố định các biến còn lại — như `no_dialog` 41 biến trong `run_h3_colab_stage1_baselines_and_verify.py`). |
| **3. Loại bỏ ngay từ Bước 0 (Full From-Scratch No-Dialog)** | Xóa toàn bộ `dialog_*`, `dlg_*`, `all_min_days_since_last_event` (biến ghép chứa dialog) và `ptls/dialog` **trước Feature Selection** | **0% ảnh hưởng.** Toàn bộ Spearman, Permutation Importance, $K^*$, OOF Target Encoding, GBDT, Calibrator và trọng số blend đều tự tối ưu lại trên `[prior_* + TRX + GEO]`. | **BẮT BUỘC (Tier B)** để kiểm chứng độc lập năng lực thật của hệ thống khi hoàn toàn không có dữ liệu `DIALOG`. |

---

## 2. Quy Trình Kiểm Chứng Độc Lập Đề Xuất (Áp Dụng Cho Mọi Vòng Tối Ưu)

1. **Loại sạch nguồn `DIALOG` ngay từ đầu pipeline:**
   - Bỏ toàn bộ cột bắt đầu bằng `dialog_`, `dlg_`, mọi biến tương tác có chứa `dialog`/`dlg` (như `all_min_days_since_last_event`, `source_bitmask_*` nếu mã hóa dialog), và nhánh `ptls/dialog`.
2. **Chạy lại trọn vẹn chuỗi chọn lọc & huấn luyện trên `val_schedule` / `dev_val`:**
   - Chạy lại lọc phương sai + `Spearman |r| > 0.94` + Permutation Importance + sweep động $K^*_{\text{no\_dlg}}$ (cho phép các biến `TRX` / `GEO` / `prior_*` thay thế vào chỗ trống của `DIALOG`).
   - Fit lại từ đầu toàn bộ OOF encoders, mô hình GBDT (`3 seeds × 5 folds`), OOC Calibrator và trọng số Ensemble.
3. **Đo lường & đối chiếu công bằng trên tập Test (`2022-08` và `2022-11`):**
   - **Tổng thể:** `PR-AUC`, `Lift@1%`, `ROC-AUC`, `LogLoss`, `ECE` kèm `1,000×` Paired Client-Cluster Bootstrap (`Full Model` vs `Independent No-Dialog Model`).
   - **Slice trọng tâm `trx_all_zero`:** Kiểm tra xem khi mất `DIALOG`, nhóm khách hàng chưa có giao dịch `TRX` giữ lại được bao nhiêu sức dự báo từ `prior_*` và `GEO`.
   - **Shuffled-Label Sanity:** Xác nhận `ROC-AUC = 0.50 ± 0.015` trên ma trận không có `DIALOG`.
