# Guideline gán nhãn Cuboid 3D · v1 (`2A202603049-TranGiaHuy`)

**Phạm vi:** 5 lớp cố định (`Car`, `Truck`, `Bus`, `Pedestrian`, `Cyclist`), gán **Shape** theo từng frame trong bán kính ngang `≤ 50 m` (áp dụng tiêu chuẩn siết chặt trong `≤ 30 m` theo `ĐX-04` / Đơn đổi yêu cầu A). Mọi phần việc Vòng 2 bắt buộc qua **cổng QC `ket-qua/checks.py`** trước khi chuyền lượt.

## 1. Bảng kích thước chuẩn (Bảng 4.3 · siết sai số Vòng 2)

| Lớp | Dài `l` (m) | Rộng `w` (m) | Cao `h` (m) | Dung sai Vòng 2 (`≤ 30 m` / `30–50 m`) |
| --- | ---: | ---: | ---: | :---: |
| `Car` | 3.8 – 5.3 | 1.7 – 2.1 | 1.4 – 2.1 | `±5%` / `±15%` |
| `Truck` | 2.0 – 16.0 | 1.5 – 2.6 | 0.8 – 4.1 | `±5%` / `±15%` |
| `Bus` | 10.0 – 18.5 | 2.5 – 3.1 | 3.0 – 3.5 | `±5%` / `±15%` |
| `Cyclist` | 1.6 – 3.5 | 0.5 – 1.5 | 1.4 – 2.0 | `±10%` / `±15%` |
| `Pedestrian` | 0.3 – 0.9 | 0.3 – 0.9 | 0.9 – 1.95 | `±10%` / `±15%` |

## 2. Quy tắc đo được (v1)

- **[R-HUY-01] Ranh giới Car / Truck (cập nhật theo `DX-02`):** Xe bán tải thùng hở hoặc xe tải/van thùng kín gán `Truck`; SUV/MPV chở khách `≤ 5.3 m` gán `Car`. **Bắt buộc đối chiếu camera** ngay khi hộp gắn `Car` có `w > 2.25 m`, `h > 2.20 m` hoặc `l > 5.60 m` (bị `R_CLASS_SIZE` gắn cờ) để chuyển sang `Truck` hoặc thu gọn về kích thước thật `w ≤ 2.10 m, h ≤ 2.10 m`.
- **[R-HUY-02] Che khuất (`occluded`):** Bật `occluded = 1` khi `≥ 20%` thân vật bị che; giữ `occluded = 0` khi thấy rõ `> 80%` chu vi.
- **[R-HUY-03] Ngưỡng thưa điểm & phạm vi gán:** Vật trong `≤ 50 m` có `≥ 5` điểm LiDAR hoặc thấy rõ trên camera kèm `≥ 2` điểm xác định vị trí bắt buộc có hộp; cụm `< 5` điểm không xác minh được là hộp ma (`E6`), phải xóa.
- **[R-HUY-04] Hướng đầu xe (`yaw`):** Đối chiếu đèn pha/kính lái so với đèn hậu trên camera. Lệch `≤ 30°` đạt; `30°–90°` là `E1` (`chinh`); `> 90°` là `E1` (`nang`). Lưu ý: `R_YAW_PCA` không bắt được ngược đầu 180°, nên `K1`/`K2` bắt buộc soát hướng bằng ảnh camera.
- **[R-HUY-05] Đáy chạm mặt đường & ngoại lệ địa hình (cập nhật theo `DX-01`, `DX-03`):**
  - Khoảng hở/chìm đáy `≤ 0.30 m` so với nền thực tế. Khi sửa lỗi đáy `E2`, **bắt buộc kéo nguyên khối (trong lòng hộp)** ở Side view, cấm kéo riêng cạnh đáy làm giãn chiều cao `h`.
  - Với vật đứng trên **vỉa hè hoặc lề/bãi đỗ cao hơn mặt đường `0.25–0.45 m`**, căn đáy sát cốt nền ngay dưới chân vật (`±1.5 m`), **không kéo xuyên xuống mặt đường**, và ghi rõ lý do miễn cờ `R_DAY` khi qua cổng QC.
- **[R-HUY-06] Kích thước, khoảng trống nóc & tâm hộp (cập nhật theo `DX-01`, `DX-04`):** Trong `≤ 30 m`, siết sai số kích thước `±5%` (`Car/Truck/Bus`) và `±10%` (`Pedestrian/Cyclist`); khoảng trống phía trên đỉnh điểm LiDAR (`z_top - z98%`) không vượt quá `0.35 m` trên vật rõ điểm (`R_ROOF_GAP`). Tâm hộp lệch `≤ 0.30 m` (BEV-IoU `≥ 0.70`).

## 3. Bảng mã lỗi chốt (E1–E8)

Giữ nguyên định nghĩa 8 mã lỗi `E1–E8` như `guideline_v0.md`. Nhật ký Vòng 2 (`audit_log_r2.csv`) bổ sung cột `co_bi_script_co` (`co` / `khong`) để đánh giá hiệu quả cổng QC.

## 4. Changelog v0 → v1

| Phiên bản | Mã đề xuất (`cr_form.csv`) | Rule ID | Nội dung thay đổi đã duyệt |
| --- | :---: | :---: | --- |
| `v1.0` | `DX-01` | `R-HUY-05` | Bắt buộc dịch nguyên hộp khi sửa `E2` và kiểm tra lại chiều cao `h` + khoảng trống nóc `≤ 0.35 m` qua `R_ROOF_GAP`. |
| `v1.0` | `DX-02` | `R-HUY-01` | Bổ sung ngưỡng kích hoạt kiểm tra camera khi `Car` có `w > 2.25 m`, `h > 2.20 m` hoặc `l > 5.60 m` qua `R_CLASS_SIZE`. |
| `v1.0` | `DX-03` | `R-HUY-05` | Bổ sung ngoại lệ địa hình vỉa hè/bãi cao (căn theo cốt nền `±1.5 m` và ghi lý do miễn cờ `R_DAY` tại cổng QC). |
| `v1.0` | `DX-04` | `R-HUY-06` | Áp dụng Đơn đổi yêu cầu A: siết sai số kích thước trong `≤ 30 m` còn `±5%` (`Car/Truck/Bus`) và `±10%` (`Pedestrian/Cyclist`). |
