# Guideline gán nhãn Cuboid 3D · v0 (`2A202603049-TranGiaHuy`)

**Phạm vi:** 5 lớp cố định (`Car`, `Truck`, `Bus`, `Pedestrian`, `Cyclist`), gán **Shape** theo từng frame trong bán kính ngang `≤ 50 m` theo tâm hộp (`x` sang trái, `y` ra sau, `z` hướng lên; `yaw` từ `+x` ngược chiều kim đồng hồ theo radian; `rx = ry = 0`).

## 1. Bảng kích thước tham chiếu (Bảng 4.3 · dung sai vòng 1: ±15%)

| Lớp | Dài `l` (m) | Rộng `w` (m) | Cao `h` (m) | Ghi chú phân biệt |
| --- | ---: | ---: | ---: | --- |
| `Car` | 3.8 – 5.3 | 1.7 – 2.1 | 1.4 – 2.1 | Sedan, hatchback, SUV, MPV 4–7 chỗ |
| `Truck` | 2.0 – 16.0 | 1.5 – 2.6 | 0.8 – 4.1 | Xe tải thùng, xe bán tải có thùng rời, xe van chở hàng |
| `Bus` | 10.0 – 18.5 | 2.5 – 3.1 | 3.0 – 3.5 | Xe buýt/xe khách thân liền ≥ 10 m |
| `Cyclist` | 1.6 – 3.5 | 0.5 – 1.5 | 1.4 – 2.0 | **1 hộp bao cả người + xe** khi người đang ngồi điều khiển |
| `Pedestrian` | 0.3 – 0.9 | 0.3 – 0.9 | 0.9 – 1.95 | Người đi bộ, người đứng hoặc **đang dắt xe** (chân chạm đất) |

## 2. Quy tắc đo được (Rule ID)

- **[R-HUY-01] Ranh giới Car / Truck (bán tải, van):** Xe có khoang chở hàng hở phía sau (bán tải) hoặc thùng kín thương mại (van chở hàng, không có hàng cửa kính hành khách phía sau) gán `Truck`; SUV/MPV chở khách thân liền dài `≤ 5.3 m` gán `Car`.
- **[R-HUY-02] Che khuất (`occluded`):** Bật `occluded = 1` khi `≥ 20%` thân vật bị vật khác che trên camera/LiDAR (hoặc chỉ thấy 1 phần thân và phải suy ra chiều dài theo chuẩn lớp); đặt `occluded = 0` khi thấy rõ `> 80%` chu vi.
- **[R-HUY-03] Ngưỡng thưa điểm & phạm vi gán:** Vật trong `≤ 50 m` có `≥ 5` điểm LiDAR trong hộp **hoặc** nhìn thấy rõ vật thật trên ảnh camera kèm `≥ 2` điểm LiDAR xác định vị trí thì bắt buộc gán hộp; cụm `< 5` điểm không xác minh được trên camera bị coi là hộp ma (`E6`) và phải xóa.
- **[R-HUY-04] Hướng đầu xe (`yaw`):** Mũi tên hướng đầu phải chỉ đúng phần đầu xe (đối chiếu đèn pha/kính lái so với đèn hậu đỏ trên camera). Sai lệch `≤ 30°` đạt chuẩn; lệch `30°–90°` là `E1` mức `chinh`; lệch `> 90°` (ngược đầu) là `E1` mức `nang`.
- **[R-HUY-05] Đáy chạm mặt đường (`z_bottom`):** Căn đáy hộp (`z - h/2`) ở góc nhìn bên (Side view) sát hàng điểm mặt đường xung quanh; khoảng hở hoặc chìm `≤ 0.30 m` đạt chuẩn, lệch `> 0.30 m` là lỗi `E2`. Khi sửa, dịch cả hộp theo trục `z` để không làm méo chiều cao `h`.
- **[R-HUY-06] Kích thước & tâm hộp:** Ôm sát thân vật, sai số mỗi chiều `(l, w, h)` `≤ 15%` so với vật thật và nằm trong dải Bảng 4.3 ± 15% (vượt ngưỡng là `E3`); tâm hộp lệch `≤ 0.30 m` so với cụm điểm (BEV-IoU `≥ 0.70`, lệch hơn là `E7`).

## 3. Bảng mã lỗi chốt (E1–E8)

| Mã | Tên lỗi | Tiêu chí nhận ra | Mức mặc định |
| --- | --- | --- | --- |
| `E1` | Sai hướng | Yaw lệch `> 90°` = ngược đầu (`nang`); lệch `30°–90°` = lệch hướng (`chinh`) | `nang` / `chinh` |
| `E2` | Sai đáy `z` | Đáy hộp lơ lửng hoặc chìm `> 0.30 m` so với mặt đường | `chinh` |
| `E3` | Sai kích thước | `l`, `w`, `h` lệch `> 15%` hoặc ngoài dải Bảng 4.3 ± 15% | `chinh` |
| `E4` | Sai lớp | Nhầm `Car/Truck`, `Bus/Truck` (`chinh`); nhầm `Pedestrian ↔ Cyclist` (`nang`) | `nang` / `chinh` |
| `E5` | Thiếu vật | Vật đủ điều kiện trong `≤ 50 m` chưa có hộp (`≤ 30 m` = `nang`, `30–50 m` = `chinh`) | `nang` / `chinh` |
| `E6` | Hộp ma | Hộp không có vật thật (đất, tường, cây, hộp trùng lặp) | `chinh` |
| `E7` | Lệch tâm | Tâm hộp lệch `> 0.30 m` (hoặc BEV-IoU trong `[0.50, 0.70)` khi so Gold) | `chinh` |
| `E8` | Sai thuộc tính `occluded` | Bật/tắt `occluded` sai so với quy tắc `≥ 20%` che khuất | `nhe` |
