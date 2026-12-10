# Báo cáo điểm yếu và cải thiện v1 · `2A202603049-TranGiaHuy`

- **Nguồn Vòng 1:** `ket-qua/audit_log_r1.csv` (`28` dòng lỗi), `ket-qua/audit_report_r1.json` (`235` hộp sau lượt `T`).
- **Nguồn Vòng 2:** `ket-qua/audit_log_r2.csv` (`6` dòng lỗi), `ket-qua/audit_report_r2.json` (`234` hộp sau lượt `T`), `ket-qua/schedule_r2.csv` (giữ nguyên tác giả và frame, đổi chỗ `K1 ↔ K2`).
- **Cổng QC Vòng 2:** Chạy `ket-qua/checks.py` trước khi chuyền mọi lượt; tác giả đã xử lý toàn bộ `4` cờ thực phát sinh từ bản `v0` (`#6570`, `#6791`, `#6726`, `#6753`), chỉ giữ lại `2` cờ miễn trừ địa hình đã xác minh (`s04f01 #6743, #6816` theo `DX-03`).

## Bảng 1 · Mã lỗi × tác giả Vòng 2 (`nguon_loi = T` từ `audit_report_r2.json`)

| Tác giả (Phần việc / Số hộp) | `E1` | `E2` | `E3` | `E4` | `E5` | `E6` | `E7` | `E8` | Tổng V2 | Mật độ V2 (lỗi/10 hộp) | So với V1 (lỗi/10 hộp) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :---: |
| `TA` (`L1`, 53 hộp) | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | **1** | **0.19** | `1.15 → 0.19` (`-83.5%`) |
| `TB` (`L2`, 77 hộp) | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | **2** | **0.26** | `0.52 → 0.26` (`-50.0%`) |
| `TC` (`L3`, 104 hộp) | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | **3** | **0.29** | `0.09 → 0.29` *(do siết `DX-04` trong `≤30 m`)* |
| **Tổng** (`234` hộp) | **0** | **0** | **5** | **0** | **0** | **0** | **0** | **1** | **6** | **0.26** | `0.47 → 0.26` (`-44.7%`) |

## Bảng 2 · Lỗi bị bỏ lọt & gây thêm × người kiểm `K1` Vòng 2 (`luot = 3`)

| Người kiểm `K1` V2 (Phần việc mới / Số hộp) | `E1` | `E2` | `E3` | `E4` | `E8` | Bỏ lọt V2 | Gây thêm (`K1`) | Mật độ bỏ lọt V2 (lỗi/10 hộp) | So với V1 (lỗi/10 hộp) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :---: |
| `TC` (đổi sang kiểm `L1`, 53 hộp) | 0 | 0 | 0 | 0 | 0 | **0** | **0** | **0.00** | `0.39 → 0.00` (`-100%`) |
| `TA` (đổi sang kiểm `L2`, 77 hộp) | 0 | 0 | 0 | 0 | 1 | **1** | **0** | **0.13** | `0.10 → 0.13` *(gây thêm giảm `2 → 0`)* |
| `TB` (đổi sang kiểm `L3`, 104 hộp) | 0 | 0 | 1 | 0 | 0 | **1** | **0** | **0.10** | `0.19 → 0.10` *(gây thêm giảm `1 → 0`)* |
| **Tổng** (`234` hộp) | **0** | **0** | **1** | **0** | **1** | **2** | **0** | **0.09** | `0.21 → 0.09` (`-57.1%`) |

## Bảng 3 · Đánh giá mức đạt mục tiêu cải thiện Vòng 2 (theo Rubric 7 điểm)

Công thức chuẩn hóa: $\text{Tỷ lệ đạt} = \operatorname{clip}\!\left(\frac{\text{V2} - \text{V1}}{\text{Mục tiêu} - \text{V1}},\, 0,\, 1\right)$ đo trên cùng định nghĩa và đơn vị (`lỗi / 10 hộp`).

| Vai | Chỉ số đã chốt trước V2 | Số V1 | Mục tiêu V2 | Số V2 | Tỷ lệ đạt mục tiêu | Ghi chú đổi vai / bối cảnh đo |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| `TA` | Mật độ lỗi tác giả trên `L1` (`lỗi/10 hộp`) | `1.15` (`6/52`) | `0.20` | `0.19` (`1/53`) | **100.0%** (`1.000`) | Giữ nguyên `L1` (+1 hộp do 2 Bus thêm ở V1, xóa 1 hộp), `0` ca gây thêm `E3` khi làm K1 ở `L2`. |
| `TB` | Mật độ lỗi tác giả trên `L2` (`lỗi/10 hộp`) | `0.52` (`4/77`) | `0.13` | `0.26` (`2/77`) | **66.7%** (`0.667`) | Giữ nguyên `L2` (`77` hộp); lỗi `E2` giảm `3 → 0` (`-100%`), còn 1 ca `E3` (`DX-04`) và 1 ca `E8` nhẹ. |
| `TC` | Mật độ lỗi `E2` bỏ lọt khi làm `K1` (`lỗi/10 hộp`) | `0.39` (`3/77`) | `0.00` | `0.00` (`0/53`) | **100.0%** (`1.000`) | Đổi phần việc `K1` từ `L2` (`77` hộp) sang `L1` (`53` hộp) theo `schedule_r2.csv`; `0` lỗi bỏ lọt ở cả `E2` lẫn toàn bộ mã lỗi. |
| **Trung bình** | — | — | — | — | **88.9%** (`0.889`) | Điểm cải thiện tương ứng theo rubric: `7 × 0.889 = 6.22 / 7.0`. |

## 3 kết luận có số sau Vòng 2

1. **Tổng số lỗi phát hiện qua dây chuyền giảm `78.6%` (`28 → 6` dòng lỗi)** và lỗi nghiêm trọng (`E1`, `E2`, `E4`, `E5`, `E6`) giảm xuống **`0` ca** nhờ cổng QC `checks.py` chặn trước 4 ca `R_ROOF_GAP` / `R_CLASS_SIZE` ngay từ lượt tác giả.
2. **Lỗi do người kiểm `K1` gây thêm giảm từ `3 → 0` ca (`-100%`)** sau khi áp dụng `DX-01` (dịch nguyên khối hộp ở Side view thay vì kéo riêng cạnh đáy).
3. **5/6 lỗi còn lại ở Vòng 2 (`83.3%`) là lỗi tinh chỉnh kích thước `E3` theo tiêu chuẩn siết chặt `DX-04` trong `≤ 30 m`** (chủ yếu ở `Bus` và `Cyclist` dư khoảng trống nóc `0.33–0.51 m`), cho thấy bước tiếp theo nên mở rộng `R_ROOF_GAP` sang lớp `Bus` và hạ ngưỡng khoảng trống nóc trong `≤ 30 m` xuống `0.30 m`.

## Lưu ý

Báo cáo dùng để đánh giá hiệu quả quy trình và hành động cải thiện giữa hai vòng, không dùng để xếp hạng cá nhân.
