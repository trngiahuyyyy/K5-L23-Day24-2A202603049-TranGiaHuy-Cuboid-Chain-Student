# Báo cáo điểm yếu v0 · `2A202603049-TranGiaHuy`

- **Nguồn:** `ket-qua/audit_log_r1.csv` (**28 dòng lỗi**, gồm 20 dòng lượt `K1` và 8 dòng lượt `K2`) và `ket-qua/audit_report_r1.json`.
- **Cơ sở đo chuẩn hóa:** Tổng số hộp sau lượt tác giả (`r1_L1_T`: `52` hộp, `r1_L2_T`: `77` hộp, `r1_L3_T`: `106` hộp; tổng `235` hộp) và mật độ tính theo **số lỗi trên 10 hộp**.
- **Chế độ thực hiện:** Cá nhân (`Trần Gia Huy`) vận hành độc lập 3 vai `TA`, `TB`, `TC`.

## Bảng 1 · Mã lỗi × tác giả (`nguon_loi = T` từ `audit_report_r1.json`)

| Tác giả (Phần việc / Số hộp) | `E1` | `E2` | `E3` | `E4` | `E5` | `E6` | `E7` | `E8` | Tổng lỗi `T` | Mật độ (lỗi / 10 hộp) | Lỗi thừa hưởng `PL` trên phần việc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `TA` (`L1`, 52 hộp) | 0 | 1 | 2 | 1 | 2 | 0 | 0 | 0 | **6** | **1.15** | 4 (`E1:1, E2:2, E6:1`) |
| `TB` (`L2`, 77 hộp) | 1 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | **4** | **0.52** | 2 (`E2:2`) |
| `TC` (`L3`, 106 hộp) | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | **1** | **0.09** | 6 (`E2:4, E6:2`) |
| **Tổng** (`235` hộp) | **1** | **5** | **2** | **1** | **2** | **0** | **0** | **0** | **11** | **0.47** | **12** |

## Bảng 2 · Lỗi bị bỏ lọt & gây thêm × người kiểm `K1` (`luot = 3`)

| Người kiểm `K1` (Phần việc kiểm / Số hộp) | `E1` | `E2` | `E3` | `E4` | `E5` | `E6` | Tổng bỏ lọt (`T/PL`) | Gây thêm (`nguon_loi=K1`) | Tổng tồn/phát sinh sau K1 | Mật độ (lỗi / 10 hộp) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `TB` (kiểm `L1`, 53 hộp) | 0 | 0 | 0 | 1 | 0 | 0 | **1** | **1** (`E3`: `#6531`) | **2** | **0.38** |
| `TC` (kiểm `L2`, 77 hộp) | 0 | 3 | 0 | 0 | 0 | 0 | **3** | **0** | **3** | **0.39** |
| `TA` (kiểm `L3`, 104 hộp) | 0 | 1 | 0 | 0 | 0 | 0 | **1** | **2** (`E3`: `#6706, #6709`) | **3** | **0.29** |
| **Tổng** (`234` hộp) | **0** | **4** | **0** | **1** | **0** | **0** | **5** | **3** | **8** | **0.34** |

## Mỗi vai một điểm yếu, một hành động và mục tiêu Vòng 2

*(Chốt trước Vòng 2 để đo lại trên cùng định nghĩa, đơn vị và cơ sở so sánh cho 7 điểm cải thiện.)*

| Vai | Điểm yếu chính (có số liệu Vòng 1) | Hành động đo được ở Vòng 2 | Chỉ số Vòng 1 | Mục tiêu Vòng 2 |
| --- | --- | --- | :---: | :---: |
| `TA` | Tác giả `L1` còn `6` lỗi `T` (`1.15 lỗi/10 hộp`, gồm `2 E3`, `2 E5`, `1 E4`, `1 E2`) và khi làm `K1` ở `L3` gây thêm `2` lỗi `E3` do kéo riêng cạnh đáy. | Khi sửa đáy ở Side view luôn kéo **trong lòng hộp** để giữ nguyên `h`; bắt buộc chạy cổng QC `checks.py` trước khi chuyền. | `1.15` lỗi tác giả / 10 hộp (`6/52`) | `≤ 0.20` lỗi tác giả / 10 hộp (`≤ 1` lỗi) và `0` ca gây thêm `E3` |
| `TB` | Tác giả `L2` có `4` lỗi `T` (`0.52 lỗi/10 hộp`, trong đó `3/4 = 75%` là `E2` đáy chìm/lơ lửng) và khi làm `K1` ở `L1` gây thêm `1` lỗi `E3` + bỏ lọt `1` lỗi `E4`. | Kiểm Side view cho 100% hộp và đối chiếu bảng kích thước `Car/Truck` theo `ĐX-02` + chạy cổng QC `checks.py` trước khi chuyền. | `0.52` lỗi tác giả / 10 hộp (`4/77`) | `≤ 0.13` lỗi tác giả / 10 hộp (`≤ 1` lỗi) |
| `TC` | Khi làm `K1` ở `L2` bỏ lọt `3` lỗi `E2` (`0.39 lỗi bỏ lọt/10 hộp`: `#6566` còn chìm `-0.75 m`, `#6794` còn chìm `-0.43 m`, `#6785` còn lơ lửng `+0.36 m`). | Sau khi chỉnh đáy, chạy ngay `checks.py` xác nhận hết cờ `R_DAY` (`|gap| ≤ 0.30 m`) hoặc ghi lý do miễn cờ địa hình trước khi bàn giao cho `K2`. | `0.39` lỗi bỏ lọt / 10 hộp (`3/77`) | `0.00` lỗi bỏ lọt / 10 hộp (`0` lỗi) |

## Lỗi lặp lại toàn bộ → Đề xuất đổi quy tắc đã gửi (`ket-qua/cr_form.csv`)

| Mã lỗi lặp lại | Số lần (Vòng 1) | Nguyên nhân từ quy tắc v0 | Mã đề xuất | Trạng thái |
| --- | ---: | --- | :---: | :---: |
| `E3` (giãn `h` do kéo đáy) | 3 ca `K1` (`#6531, #6706, #6709`) | `[R-HUY-05]` chưa quy định chế tài kiểm tra lại `h` sau khi hạ đáy | `ĐX-01` | `da_duyet` |
| `E4` / `E3` ranh giới `Car/Truck` | 3 ca (`#6781`, `#6791`, `#6753`) | `[R-HUY-01]` thiếu ngưỡng rộng/cao cứng để kích hoạt kiểm tra camera | `ĐX-02` | `da_duyet` |
| `E2` cờ nhầm vỉa hè / lề cao | 3 ca xác minh (`#6788, #6743, #6816`) | `[R-HUY-05]` chưa có quy trình miễn cờ khi nền đứng cao hơn mặt đường | `ĐX-03` | `da_duyet` |
| Siết dung sai kích thước `≤ 30 m` | Đơn đổi yêu cầu A (phút 145) | `[R-HUY-06]` đang dùng dung sai rộng `±15%` cho mọi khoảng cách | `ĐX-04` | `da_duyet` |

## Lưu ý

Báo cáo này là phản hồi nghề nghiệp nhằm tìm điểm nghẽn quy trình và cải thiện số liệu ở Vòng 2, không dùng để xếp hạng thành viên.
