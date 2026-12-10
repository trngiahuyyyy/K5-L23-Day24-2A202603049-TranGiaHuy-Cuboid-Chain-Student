# Phiên làm bài · Day 24

- **Mã học viên / nhóm:** `2A202603049-TranGiaHuy` (Thực hành cá nhân, mô phỏng dây chuyền 3 vai độc lập `TA`, `TB`, `TC`)
- **Lớp:** `K5-L23`
- **Ngày thực hiện:** `2026-12-10`
- **SEED chọn frame:** `3049` (chọn ngẫu nhiên không lặp 18 frame từ `s01f00`–`s05f59` trong `Data-VF` bằng `random.Random(3049)`)
- **SHA256 danh sách frame (`local/frames.txt`):** `8bbae77e11e010b5a8be1df4997648018a85f21d88f3c46bc187d57c47270e31`
- **Phạm vi dữ liệu:** 18 frame LiDAR + camera (`sequence_01`–`sequence_05`), bán kính ngang ≤ 50 m.

## Bảng phần việc và lịch chuyền Vòng 1 (`schedule.csv`)

| Phần việc | 6 Frame | Tác giả (Lượt 1) | K1 (Lượt 2) | K2 (Lượt 3) | Task ID CVAT |
| --- | --- | --- | --- | --- | --- |
| `L1` | `s04f52 s05f31 s05f20 s03f55 s02f53 s05f57` | `TA` | `TB` | `TC` | `35` (`D14-DAY24-049-L1-A`) |
| `L2` | `s03f58 s02f40 s02f28 s02f36 s04f25 s01f58` | `TB` | `TC` | `TA` | `36` (`D14-DAY24-049-L2-A`) |
| `L3` | `s04f31 s04f30 s01f25 s04f01 s03f53 s03f17` | `TC` | `TA` | `TB` | `37` (`D14-DAY24-049-L3-A`) |

## Vai phụ trách

| Trách nhiệm | Bí danh phụ trách | Ghi chú |
| --- | --- | --- |
| Guideline owner (`guideline_v0/v1`, `cr_form.csv`) | `TA` (Trần Gia Huy) | Cá nhân kiêm nhiệm |
| Script lead (`checks.py`, `script_report.md`) | `TB` (Trần Gia Huy) | Cá nhân kiêm nhiệm |
| Audit lead (`audit_log`, `member_report`) | `TC` (Trần Gia Huy) | Cá nhân kiêm nhiệm |
| QA lead (`qc5`, `decision.md`) | `TA` (Trần Gia Huy) | Cá nhân kiêm nhiệm |

## Ghi chú quy trình cá nhân

- **Pre-label (T2):** PointPillars Day 14 (cấu hình mặc định + `scripts/prelabel.py to-csv --min-score 0.4`): `r0_L1.csv` = 113 hộp, `r0_L2.csv` = 116 hộp, `r0_L3.csv` = 105 hộp (tổng 334 cuboid).
- Mỗi phần việc đi qua đủ 3 lượt tách biệt (`T` → `K1` → `K2`), lưu và xuất snapshot CSV ngay sau từng lượt trước khi chuyển lượt.
- Vòng 2 đã sinh `schedule_r2.csv` bằng `scripts/session.py --round 2` (giữ nguyên tác giả và frame, đổi chỗ `K1`/`K2`) và áp dụng `guideline_v1.md` (duyệt `DX-01`, `DX-02`, `DX-03`, `DX-04` / Đơn đổi yêu cầu A).

## Bảng phần việc và lịch chuyền Vòng 2 (`schedule_r2.csv`)

| Phần việc | 6 Frame | Tác giả (Lượt 1) | K1 mới (Lượt 2) | K2 mới (Lượt 3) | Task ID CVAT |
| --- | --- | --- | --- | --- | --- |
| `L1` | `s04f52 s05f31 s05f20 s03f55 s02f53 s05f57` | `TA` | `TC` | `TB` | `35` (`D14-DAY24-049-L1-A`) |
| `L2` | `s03f58 s02f40 s02f28 s02f36 s04f25 s01f58` | `TB` | `TA` | `TC` | `36` (`D14-DAY24-049-L2-A`) |
| `L3` | `s04f31 s04f30 s01f25 s04f01 s03f53 s03f17` | `TC` | `TB` | `TA` | `37` (`D14-DAY24-049-L3-A`) |
