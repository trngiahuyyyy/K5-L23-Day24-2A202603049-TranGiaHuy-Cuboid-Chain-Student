# Báo cáo đối chiếu Gold · Day 24 (`2A202603049-TranGiaHuy`)

- **Bộ nhãn v1 đã khóa để đối chiếu Gold:** `ket-qua/snapshots/r2_L1_K2.csv` (`53` hộp), `r2_L2_K2.csv` (`77` hộp), `r2_L3_K2.csv` (`104` hộp) — tổng `234` cuboid (`231` hộp trong `≤ 50 m`).
- **SHA256 bộ snapshot v1:** `185288847bfa3954ead040265ff4bfb1094168027cd630f7ea3d4643308d5d37`
- **Trạng thái Gold ẩn:** Chế độ thực hiện cá nhân chưa nhận bảng điểm Gold từ Coach (tuân thủ quy định `RULES.md`: không chứa dữ liệu Gold trong fork và không dùng nguồn Gold ngoài buổi). Các ô bên dưới để sẵn theo đúng cấu trúc bảng Coach công bố ở T8.

## 1. Bảng kết quả đối chiếu Gold (điền từ bảng Coach chiếu ở T8)

| Chỉ tiêu chấm Gold (Rubric 23 điểm) | Ngưỡng đạt tối đa | Kết quả Coach công bố | Ghi chú |
| --- | :---: | :---: | --- |
| F1 lớp `Car` (BEV-IoU ≥ 0.50) | ≥ 0.85 | _(chờ Coach mở Gold)_ | `176` hộp `v1` trong `≤ 50 m` |
| F1 lớp `Truck` (BEV-IoU ≥ 0.50) | ≥ 0.85 | _(chờ Coach mở Gold)_ | `3` hộp `v1` trong `≤ 50 m` |
| F1 lớp `Bus` (BEV-IoU ≥ 0.50) | ≥ 0.85 | _(chờ Coach mở Gold)_ | `9` hộp `v1` trong `≤ 50 m` |
| F1 lớp `Cyclist` (BEV-IoU ≥ 0.50) | ≥ 0.85 | _(chờ Coach mở Gold)_ | `23` hộp `v1` trong `≤ 50 m` |
| F1 lớp `Pedestrian` (BEV-IoU ≥ 0.50) | ≥ 0.85 | _(chờ Coach mở Gold)_ | `20` hộp `v1` trong `≤ 50 m` |
| **F1 trung bình có trọng số (15 điểm)** | ≥ 0.85 | _(chờ Coach mở Gold)_ | Tính theo số hộp Gold từng lớp |
| **Số ca ngược đầu (`yaw > 90°`, 4 điểm)** | `0` ca | _(chờ Coach mở Gold)_ | Đã bắt và sửa `2` ca ngược đầu ở V1 (`#6531`, `#6614`) |
| **Sai số đáy TB & kích thước TB (4 điểm)** | `≤ 0.20 m` & `≤ 15%` | _(chờ Coach mở Gold)_ | `0` cờ đáy thực ở `v1` (`2` cờ miễn trừ địa hình `DX-03`) |
| Chuyển tiếp `T → K1 → K2` (Bắt thật / Gây thêm / Bỏ lọt) | — | _(chờ Coach mở Gold)_ | Audit nội bộ V1 ghi nhận `3` ca `K1` gây thêm, V2 giảm còn `0` |

## 2. Ba nhận xét có số từ đối chiếu nội bộ (`r0 → v0 → v1`) và phân tích rủi ro trước Gold

1. **Lỗi còn sót sau `v1` và giới hạn thống kê của QC 5:** Trong mẫu phân tầng `66` cuboid của QC 5 (`SEED = 3049`), vẫn còn **`1/66` (`1.52%`) lỗi chính** là `L2 · s03f58 #6793` (`Bus`, khoảng cách `22.7 m`, khoảng trống nóc `rgap = 0.46 m > 0.35 m` dưới tiêu chuẩn siết `DX-04`). Do kích thước mẫu `n = 66` có khoảng tin cậy Wilson 95% là **`0.3% – 8.1%`**, lô đạt ngưỡng quy ước `≤ 5%` nhưng vẫn tiềm ẩn vài hộp `Bus` ở dải `≤ 30 m` chưa được `R_ROOF_GAP` phủ (vì luật hiện chỉ chạy trên `Car/Cyclist/Pedestrian`).
2. **Thao tác kiểm gây thêm lỗi (`đúng → sai`) và cách phòng tránh đã chứng minh:** Ở Vòng 1, lượt `K1` gây thêm **`3` lỗi `E3` (`nguon_loi = K1`)** trên `s05f31 #6531` (`h` tăng `+22.3%`), `s03f17 #6706` (`h` tăng `+31.0%`) và `s03f17 #6709` (`h = 2.04 m` vượt chuẩn Cyclist `2.00 m`) do thao tác **kéo riêng cạnh đáy** khi sửa `E2`. Sau khi ban hành `DX-01` (bắt buộc dịch nguyên khối hộp trong lòng hộp ở Side view) kèm cổng QC `R_ROOF_GAP`, số ca `K1` gây thêm ở Vòng 2 giảm từ **`3 → 0` (`-100%`)**.
3. **Điểm yếu hệ thống của pre-label (`r0`) và rủi ro "đồng thuận không phải đúng":**
   - Pre-label PointPillars (`r0 = 334` hộp) có **`0/334` hộp `Truck` và `0/334` hộp `Bus`** (`0%` recall trên 2 lớp xe lớn, khiến `TA` ở `L1` phải bổ sung thủ công `2` hộp `Bus` ở `s03f55` trong lượt K1 và chuyển đổi `Truck` từ `Car` `#6781`) đồng thời sinh tới **`147/334` (`44.0%`) hộp ma** phải xóa.
   - Có tới **`141/234` (`60.3%`) hộp ở bản `v1` được giữ nguyên không sửa lớn từ `r0`**, và `R_YAW_PCA` có `0/2` recall với lỗi ngược đầu `180°` (`#6531`, `#6614`). Điều này cho thấy nếu một hộp pre-label bị ngược đầu hoặc lệch nhẹ ở vùng xa `30–50 m` mà cả 3 lượt không đối chiếu ảnh camera thì đồng thuận giữa `T/K1/K2` vẫn cao nhưng kết quả đối chiếu Gold sẽ vẫn sai — cần bổ sung checklist bắt buộc đối chiếu camera cho 100% hộp giữ nguyên ở khoảng `> 25 m`.
