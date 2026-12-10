# Quyết định nghiệm thu lô · Phiếu QC 5 (`2A202603049-TranGiaHuy`)

## 1. Thông tin lô đã khóa (`v1`)

| Hạng mục | Giá trị |
| --- | --- |
| Mã lô & học viên | `DAY24-2A202603049-TranGiaHuy` (Cá nhân mô phỏng 3 vai `TA`, `TB`, `TC`) |
| Task CVAT & nguồn manifest | Task `35` (`L1`), `36` (`L2`), `37` (`L3`); `ket-qua/schedule_r2.csv` (`SEED = 3049`, `SHA256 frames = 8bbae77e11e010b5a8be1df4997648018a85f21d88f3c46bc187d57c47270e31`) |
| Bộ snapshot `v1` khóa trước QC5 | `r2_L1_K2.csv` (`53` hộp), `r2_L2_K2.csv` (`77` hộp), `r2_L3_K2.csv` (`104` hộp) — tổng `234` hộp (`231` hộp trong `≤ 50 m`) |
| SHA256 gộp bộ snapshot `v1` | `185288847bfa3954ead040265ff4bfb1094168027cd630f7ea3d4643308d5d37` |
| Phiên bản guideline | `ket-qua/guideline_v1.md` (áp dụng `DX-01`, `DX-02`, `DX-03`, `DX-04` / Đơn đổi yêu cầu A) |
| Người ký & thời điểm | `TA · Trần Gia Huy (QA lead)` · `2026-12-10 22:25 UTC+7` |
| Đối chiếu phiên bản & phạm vi | **Đã đối chiếu (`yes`)** — `18` frame trong lô, kiểm bán kính ngang `≤ 50 m` |

## 2. Tổng hợp Mẫu cuboid (`ket-qua/qc5.csv`, `SEED = 3049`)

| Tiêu chí hạn ngạch QC 5 | Yêu cầu | Thực đạt | Đạt / Chưa |
| --- | :---: | :---: | :---: |
| Tổng cuboid duy nhất đã kiểm (`≤ 50 m`) | `≥ 60` | **66** | Đạt |
| Số cuboid ở phần việc ít mẫu nhất | `≥ 10` | **20** (`L1: 20, L2: 23, L3: 23`) | Đạt |
| Cuboid thuộc frame bẫy (`s05f57`, `s01f58`, `s04f01`) | `≥ 6` | **18** | Đạt |
| Độ phủ lớp `Truck` / `Bus` và dải `30–50 m` | Có đủ nếu tồn tại | **12** `Truck/Bus` (`3 Truck, 9 Bus`) và **29** hộp trong `30–50 m` | Đạt |
| Lỗi nặng (`severeBoxes`) | `0` | **0** | Đạt |
| Lỗi chính (`majorBoxes`) | `≤ 5%` (`≤ 3/66`) | **1 / 66** (`1.52%`, khoảng tin cậy Wilson 95%: **0.3% – 8.1%**) | Đạt |
| Lỗi nhẹ (`minorBoxes`) | — | **0** | Đạt |
| Cuboid chờ phân xử (`pendingBoxes`) | `0` | **0** | Đạt |

- **Chi tiết 1 lỗi chính duy nhất trong mẫu (`QC-38`):** `L2`, `s03f58 #6793` (`Bus`, khoảng cách `22.7 m`, `1250` điểm LiDAR) còn khoảng trống phía trên nóc `rgap = 0.46 m > 0.35 m` dưới tiêu chuẩn siết chặt `DX-04` (`≤ 30 m`); không có lỗi nặng, không có ca `ambiguous_pending=yes`.

## 3. Tổng hợp Quét frame tìm `E5` (`ket-qua/qc5-frames.csv`)

| Tiêu chí quét frame | Yêu cầu | Thực đạt | Đạt / Chưa |
| --- | :---: | :---: | :---: |
| Số frame chốt trước / đã quét | `≥ 1` mỗi phần việc | **6 / 6** (`2` frame mỗi phần việc `L1`, `L2`, `L3`, gồm frame thưa `s05f57`) | Đạt |
| Frame có `E5` xác minh | — | **0 / 6** | Đạt |
| Phát hiện `E5` nặng (`≤ 30 m`) | `0` | **0** | Đạt |
| Phát hiện `E5` chính (`30–50 m`) | Ghi nhận xử lý | **0** | Đạt |
| Ca chờ phân xử (`pendingE5`) | `0` | **0** | Đạt |

## 4. Quyết định lô theo luật QC 5 (`docs/qc5.html`)

> **QUYẾT ĐỊNH: `RELEASE` (Đủ điều kiện giao lô)**

**Căn cứ đối chiếu đúng 6 bước luật quyết định:**
1. Lỗi nặng trong mẫu (`0`) và `E5` nặng ở lượt quét (`0`) → không `Rework`.
2. Số liệu hai CSV khớp phạm vi `v1`, không trùng ID, đủ bằng chứng → hợp lệ.
3. Đủ mọi hạn ngạch mẫu (`66 ≥ 60`, `minPart = 20 ≥ 10`, `traps = 18 ≥ 6`, đủ `Truck/Bus` và `30–50 m`).
4. Tỷ lệ lỗi chính `1/66 = 1.52% ≤ 5%` (`20 × 1 = 20 ≤ 66`) → không `Rework`. *(Lưu ý thống kê: với `n = 66`, khoảng tin cậy Wilson 95% là `0.3% – 8.1%`, nên vẫn cần theo dõi bổ sung chiều cao nóc `Bus` ở vòng bảo trì tiếp theo dù đạt quy ước ≤ 5%.)*
5. Đã quét đủ `6/6` frame theo danh sách (`≥ 1` mỗi phần việc) và `0` ca chờ phân xử ở cả hai CSV.
6. Kết luận: **`Release`** — bàn giao bộ nhãn `v1` (`r2_L1..L3_K2.csv`) để Coach đối chiếu Gold ẩn ở T8.

**Hiệu suất toàn dây chuyền (Mục 9.3):** `234` cuboid hoàn thành ở `v1` trong ước tính `120` phút gán & kiểm qua 2 vòng (vòng 1 ~75′, vòng 2 ~45′) → **`117.0` cuboid/giờ**. Trong bán kính `≤ 30 m`: bản `r0` có `227` hộp pre-label, sau khi lọc hộp ma và thêm vật thiếu còn **`153` hộp sạch ở `v1`**.
