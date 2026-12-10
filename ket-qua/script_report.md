# Báo cáo Sprint Script · Day 24 (`2A202603049-TranGiaHuy`)

- **Script đánh giá:** `ket-qua/checks.py` (8 luật: 3 luật starter + 5 luật tự viết)
- **Nguồn đối chiếu Vòng 1:** `ket-qua/script_eval_r1.json`, `ket-qua/flags_eval_r1.csv`, `ket-qua/audit_log_r1.csv` trên 6 snapshot trước kiểm (`r1_L1..L3_T.csv` cho lượt 2 và `r1_L1..L3_K1.csv` cho lượt 3).

## 1. Tổng quan số đo Vòng 1

| Chỉ số | Giá trị | Tử số / Mẫu số | Ghi chú |
| --- | ---: | :---: | --- |
| Dòng audit đối chiếu được (`audit_so_duoc`) | **26** | `26 / 28` | `2` dòng ngoài mẫu đều là `E5` (vật thiếu chưa có hộp trong `r1_L1_T.csv`: `#6822`, `#6825`) |
| Tổng cờ duy nhất theo `(snapshot, frame, id, ma_loi)` | **40** | — | Sau khi tinh chỉnh `R_CENTER_SHIFT` giảm từ `143` cờ xuống `40` cờ |
| Số cờ khớp nhật ký (`khop`) | **20** | — | — |
| **Recall tổng** | **76.9%** (`0.769`) | `20 / 26` | Bắt tốt `E2` (100%), `E4` (100%), `E3` (60%) |
| **Precision tối thiểu** | **50.0%** (`0.500`) | `20 / 40` | Là cận dưới vì một số cờ không khớp audit là lỗi thật K1/K2 bỏ sót |

## 2. Kết quả theo mã lỗi (`theo_ma_loi`)

| Mã lỗi | Audit (`mẫu số recall`) | Cờ (`mẫu số precision`) | Khớp (`tử số`) | Recall | Precision tối thiểu | Lý do / Giải thích |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| `E1` | 2 | 0 | 0 | `0.0%` (`0/2`) | `null` (`0/0`) | Cả 2 ca audit (`#6531`, `#6614`) đều là **ngược đầu 180°**; PCA 2D chỉ phát hiện lệch trục `30°–90°`, không phân biệt đầu/đuôi thiếu camera. |
| `E2` | 15 | 25 | 15 | `100.0%` (`15/15`) | `60.0%` (`15/25`) | Bắt đủ 100% lỗi đáy; 10 cờ không khớp gồm 2 lỗi K1 bỏ sót (`#6785`, `#6718` ở bản `_T`), 3 hộp xóa (`#6471`, `#6685`, `#6711`) và 5 lượt cờ nhầm địa hình vỉa hè/lề cao (`#6788`, `#6743`, `#6816`). |
| `E3` | 5 | 8 | 3 | `60.0%` (`3/5`) | `37.5%` (`3/8`) | Bắt được `#6778`, `#6781`, `#6709`; 2 ca chưa khớp là `#6531` (`h=1.79m`) và `#6706` (`h=2.04m`, `roof_gap=0.31m < 0.35m`). Cờ mới phát hiện thêm `s01f58 #6570` (`h=2.17m`) và `s03f53 #6726` (`roof_gap=0.45m`). |
| `E4` | 1 | 6 | 1 | `100.0%` (`1/1`) | `16.7%` (`1/6`) | Bắt trúng `#6781` (`Car → Truck`); cờ mới phát hiện thêm `s02f40 #6791` (`w=2.37m`) và `s04f30 #6753` (`w=2.34m`) cần kiểm lại ở vòng 2. |
| `E6` | 3 | 1 | 1 | `33.3%` (`1/3`) | `100.0%` (`1/1`) | Bắt trúng hộp ma 2 điểm `#6711`; 2 hộp xóa khác (`#6471`: 46 điểm, `#6685`: 28 điểm) đều có >5 điểm nên `R_PTS` không gắn cờ. |
| `E7` | 0 | 0 | 0 | `null` (`0/0`) | `null` (`0/0`) | Không có dòng audit `E7` và không có hộp nào vượt ngưỡng tràn biên bất đối xứng ở vòng 1. |

## 3. Kết quả theo từng luật (`8` luật trong `ket-qua/checks.py`)

| Luật | Nguồn | Mã lỗi | Cờ | Khớp | Precision tối thiểu | Mô tả cơ chế |
| --- | --- | :---: | ---: | ---: | ---: | --- |
| `R_DAY` | Starter | `E2` | 25 | 15 | `60.0%` (`15/25`) | So sánh đáy hộp `z - h/2` với `ground_z` (phân vị 5% vòng ±4 m), ngưỡng `> 0.30 m`. |
| `R_SIZE` | Starter | `E3` | 2 | 2 | `100.0%` (`2/2`) | Kiểm tra `(l, w, h)` nằm ngoài khoảng Bảng 4.3 ± 15%. |
| `R_PTS` | Starter | `E6` | 1 | 1 | `100.0%` (`1/1`) | Kiểm tra số điểm LiDAR trong hộp `< 5`. |
| `R_ROOF_GAP` | **Mới #1** | `E3` | 7 | 2 | `28.6%` (`2/7`) | Bắt hộp `Car/Cyclist/Pedestrian` (≤38 m, ≥25 điểm) có `h > max_h + 0.03 m` hoặc khoảng trống trên đỉnh `z_top - z98% > 0.35 m`. |
| `R_CLASS_SIZE` | **Mới #2** | `E4` | 6 | 1 | `16.7%` (`1/6`) | Bắt hộp `Car` vượt ngưỡng `w > 2.30 m / h > 2.20 m / l > 5.60 m`, `Pedestrian` quá dài/rộng, hoặc `Truck` kích thước Bus. |
| `R_OVERLAP` | **Mới #3** | `E6` | 0 | 0 | `null` (`0/0`) | Tính BEV-IoU đa giác xoay giữa các cặp hộp lân cận; gắn cờ `E6` khi `IoU > 0.30`. |
| `R_YAW_PCA` | **Mới #4** | `E1` | 0 | 0 | `null` (`0/0`) | Tính trục chính PCA 2D trên xe dài (`l/w ≥ 1.8`, ≥40 điểm, `λ1/λ2 ≥ 4.5`); gắn cờ `E1` khi lệch `> 30°`. |
| `R_CENTER_SHIFT` | **Mới #5** | `E7` | 0 | 0 | `null` (`0/0`) | Bắt lệch tâm khi 1 đầu trống `> 0.70 m` đồng thời có `≥ 15` điểm tràn ra ngoài `0.05–0.55 m` ở đầu đối diện. |

## 4. Quá trình tinh chỉnh & Phân tích ví dụ thực tế (đã đối chiếu BEV + CVAT)

Trong lần chạy thử đầu tiên, phiên bản `R_CENTER_SHIFT` đo độ lệch trung điểm `(u_lo + u_hi)/2 > 0.45 m` đã sinh **92 cờ nhầm (`0/92`)** vì LiDAR đơn frame chỉ quét được 1 mặt xe hướng về ego. Sau khi đổi sang tiêu chí **tràn biên bất đối xứng**, tổng cờ giảm từ `143` xuống `40` và precision tối thiểu tăng từ `14.7%` lên **`50.0%`**.

### 3 ví dụ cờ đúng (True Positive) trong dữ liệu thật
1. **`r1_L2_T.csv` · `s01f58 #6566` (`Car`, `R_DAY` → `E2`):** Đáy hộp chìm `-0.95 m` dưới mặt đường (`ground_z = -0.90 m`, `bot = -1.85 m`), toàn bộ 62 điểm LiDAR nằm phía trên `-0.84 m`. Đã được K1/K2 nâng về `bot = -0.92 m`.
2. **`r1_L3_T.csv` · `s03f17 #6711` (`Car`, `R_PTS` → `E6`):** Hộp chỉ chứa đúng **2 điểm LiDAR** (`< 5`) ở khoảng cách `24.0 m`, xác nhận là hộp ma từ pre-label và đã xóa ở lượt K1.
3. **`r1_L3_K1.csv` · `s03f17 #6709` (`Cyclist`, `R_ROOF_GAP` → `E3`) & `r1_L1_K1.csv` · `s05f57 #6781` (`Car`, `R_CLASS_SIZE` → `E4`):** `#6709` bị K1 kéo riêng cạnh đáy làm `h` giãn từ `1.74 m → 2.04 m` (dư `0.39 m` khoảng trống phía trên đầu người ở `z98% = -0.01 m`); `#6781` có kích thước thật `5.30 × 2.38 × 2.25 m`, bắt đúng lỗi nhầm lớp `Car → Truck`.

### 2 ví dụ cờ nhầm (False Positive, `khop_audit=0`) đã kiểm tra qua `bev_viz.py` và CVAT
1. **`r1_L2_T.csv` · `s02f36 #6788` (`Pedestrian`, `R_DAY` → `E2`, `+0.32 m`):** Kiểm tra trực tiếp trên ảnh CVAT 3D và camera (`cam01/cam03`) cho thấy người đi bộ đứng trên **vỉa hè cao hơn mặt đường nhựa ~30 cm**; đáy hộp đã chạm sát vỉa hè. Nguyên nhân cờ nhầm: `ground_z()` quét vòng rộng `±4 m` và lấy phân vị 5% nên lấy nhầm cốt mặt đường nhựa thấp hơn.
2. **`r1_L3_K1.csv` · `s04f01 #6743` và `#6816` (`Car`, `R_DAY` → `E2`, `+0.41 m / +0.43 m`):** Hai xe đỗ song song sát mép phải cách ego ~`23 m` trên nền bãi/lề đường cao hơn cốt đường chính; kiểm tra BEV (`ket-qua/bev/r1_L3_K1`) và CVAT xác nhận đáy hộp đã khớp cụm điểm bánh xe, không phải lỗi lơ lửng.

### Cờ không khớp audit nhưng là lỗi thật tiềm ẩn cho Vòng 2 (chứng minh Precision là cận dưới)
- `s01f58 #6570` (`Car`, `R_ROOF_GAP`: `h=2.17 m > 2.10 m`), `s03f53 #6726` (`Cyclist`, `R_ROOF_GAP`: `roof_gap=0.45 m`), `s02f40 #6791` (`Car`, `R_CLASS_SIZE`: `w=2.37 m`) và `s04f30 #6753` (`Car`, `R_CLASS_SIZE`: `w=2.34 m`). Các hộp này sẽ được đưa qua **cổng QC ở Vòng 2 (T6)** để rà soát và xử lý triệt để.

## 5. Minh họa bằng ca tự tạo cho 3 luật có 0 cờ trên dữ liệu thật (`local/test_custom_rules.py`)

_(Tách riêng ngoài bảng số đo Vòng 1 theo đúng quy định lab.)_

| Luật | Ca tự tạo (`SEED = 3049`) | Kết quả chạy `checks.py` |
| --- | --- | --- |
| `R_OVERLAP` | Hai hộp `Car` (`4.5 × 1.9 × 1.5 m`) đặt tại `(10.0, 5.0)` và `(10.6, 5.2)`, `BEV-IoU = 0.633 > 0.30` | Trả về `['E6']` |
| `R_YAW_PCA` | Cụm 80 điểm kéo dài `4.0 m × 0.3 m` theo trục `0°`, đặt hộp `Car` xoay `yaw = 45°` | Trả về `['E1']` |
| `R_CENTER_SHIFT` | Cụm 120 điểm dịch `+1.1 m` dọc trục `+u` (đầu `-u` trống `> 0.70 m`, đầu `+u` tràn `> 15` điểm) | Trả về `['E7']` |

## 6. Kết quả dùng cổng QC ở Vòng 2 (`ket-qua/script_eval_r2.json`)

- Trước khi chuyền bản `r2_L*_T.csv` cho `K1`, tác giả chạy `ket-qua/checks.py` làm cổng QC và xử lý triệt để cả **4 cờ thực** phát hiện từ bản `v0` (`s01f58 #6570`, `s02f40 #6791`, `s03f53 #6726`, `s04f30 #6753`), chỉ miễn trừ **2 cờ địa hình** đã xác minh (`s04f01 #6743, #6816` theo `DX-03`).
- Kết quả đo `script_eval.py --round 2` trên 6 snapshot (`r2_L1..L3_T/K1`): `audit_so_duoc = 6` (`5 E3` siết chuẩn `DX-04` trên `Bus`/`Cyclist` và `1 E8` `occluded`), `co = 4` (2 cờ miễn trừ địa hình lặp lại trên `r2_L3_T` và `r2_L3_K1`), `khop = 0` (`recall = 0/6 = 0.0%`, `precision_toi_thieu = 0/4 = 0.0%`).
- **Nhận xét:** `recall = 0%` ở Vòng 2 là hệ quả tích cực của cổng QC: mọi lỗi nằm trong phạm vi luật `checks.py` đã bị chặn ngay ở lượt tác giả trước khi xuất `r2_*_T.csv`, nên các lỗi còn lại mà `K1/K2` tìm thấy đều là ca tinh chỉnh ngoài phạm vi luật hiện tại (`Bus` chưa bật trong `R_ROOF_GAP` và thuộc tính `E8`). Bản cuối `r2_L1..L3_K2.csv` còn đúng `0` cờ thực (`0` cờ L1, `0` cờ L2, `2` cờ miễn trừ địa hình L3).
