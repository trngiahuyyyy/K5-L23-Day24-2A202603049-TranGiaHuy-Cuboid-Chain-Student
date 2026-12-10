"""Flag cuboids for review using a local VF point cloud and a snapshot CSV.

Day 24 QA rules (2A202603049-TranGiaHuy):
- Starter rules:
  1. rule_day         (R_DAY -> E2): ground clearance gap > 0.30 m
  2. rule_size        (R_SIZE -> E3): (l, w, h) outside Table 4.3 +/- 15%
  3. rule_pts         (R_PTS -> E6): fewer than 5 LiDAR points in box
- Custom rules (+5):
  4. rule_roof_gap    (R_ROOF_GAP -> E3): excessive empty air above LiDAR roof or height > class upper bound
  5. rule_class_size  (R_CLASS_SIZE -> E4): Car/Truck or Pedestrian/Cyclist class-size boundary mismatch
  6. rule_overlap     (R_OVERLAP -> E6): duplicate/overlapping boxes with BEV-IoU > 0.30
  7. rule_yaw_pca     (R_YAW_PCA -> E1): yaw skew > 30 deg from elongated LiDAR 2D PCA axis
  8. rule_center_shift(R_CENTER_SHIFT -> E7): centroid/span offset > 0.45 m for dense nearby objects
"""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import sys

import numpy as np

FIELDS = "frame,id,class,x,y,z,l,w,h,yaw,occluded".split(",")
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}


def _corners(box):
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    hl, hw = box["l"] / 2, box["w"] / 2
    return [
        (box["x"] + c * u - s * v, box["y"] + s * u + c * v)
        for u, v in ((hl, hw), (-hl, hw), (-hl, -hw), (hl, -hw))
    ]


def _poly_area(poly):
    return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]))) / 2


def _cross(p, q, a, b):
    dx, dy, ex, ey = q[0] - p[0], q[1] - p[1], b[0] - a[0], b[1] - a[1]
    denom = dx * ey - dy * ex
    if abs(denom) < 1e-12:
        return p
    t = ((a[0] - p[0]) * ey - (a[1] - p[1]) * ex) / denom
    return p[0] + t * dx, p[1] + t * dy


def _clip_poly(subject, clipper):
    out = subject
    for (ax, ay), (bx, by) in zip(clipper, clipper[1:] + clipper[:1]):
        def inside(pt):
            return (bx - ax) * (pt[1] - ay) - (by - ay) * (pt[0] - ax) >= 0

        src, out = out, []
        for p, q in zip(src, src[1:] + src[:1]):
            if inside(q):
                if not inside(p):
                    out.append(_cross(p, q, (ax, ay), (bx, by)))
                out.append(q)
            elif inside(p):
                out.append(_cross(p, q, (ax, ay), (bx, by)))
        if not out:
            return []
    return out


def bev_iou(a, b):
    if math.hypot(a["x"] - b["x"], a["y"] - b["y"]) > (a["l"] + b["l"]) / 2 + 1.0:
        return 0.0
    inter = _clip_poly(_corners(a), _corners(b))
    inter_area = _poly_area(inter) if len(inter) >= 3 else 0.0
    union = a["l"] * a["w"] + b["l"] * b["w"] - inter_area
    return inter_area / union if union > 0 else 0.0


class Context:
    def __init__(self, points, boxes):
        self.points = points
        self.boxes = boxes

    def local_xy(self, box):
        dx = self.points[:, 0] - box["x"]
        dy = self.points[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return c * dx + s * dy, -s * dx + c * dy

    def footprint(self, box):
        u, v = self.local_xy(box)
        return np.abs(u), np.abs(v)

    def points_in_box(self, box):
        u, v = self.footprint(box)
        z = self.points[:, 2]
        return self.points[(u <= box["l"] / 2) & (v <= box["w"] / 2)
                           & (np.abs(z - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = self.points[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def size_range(self, cls):
        return tuple((low * 0.85, high * 1.15) for low, high in SIZES[cls])

    def neighbors(self, box, radius):
        return [other for other in self.boxes if other["id"] != box["id"]
                and math.hypot(other["x"] - box["x"], other["y"] - box["y"]) <= radius]


def rule_day(box, ctx):
    ground = ctx.ground_z(box)
    bottom = box["z"] - box["h"] / 2
    return ["E2"] if ground is not None and abs(bottom - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = ctx.size_range(box["cls"])
    return ["E3"] if any(not low <= box[axis] <= high
                          for axis, (low, high) in zip(("l", "w", "h"), bounds)) else []


def rule_pts(box, ctx):
    # Few points are a reason to inspect E6, including when a real object is occluded.
    return ["E6"] if len(ctx.points_in_box(box)) < 5 else []


def rule_roof_gap(box, ctx):
    """Flag E3 when height exceeds strict class max or leaves >0.35 m empty air above roof."""
    if box["cls"] not in {"Car", "Cyclist", "Pedestrian"} or box["occluded"]:
        return []
    dist = math.hypot(box["x"], box["y"])
    if dist > 38.0:
        return []
    pts = ctx.points_in_box(box)
    if len(pts) < 25:
        return []
    top = box["z"] + box["h"] / 2
    roof_z = float(np.percentile(pts[:, 2], 98))
    max_h = SIZES[box["cls"]][2][1]
    if (top - roof_z > 0.35 and box["h"] > max_h * 0.95) or (box["h"] > max_h + 0.03):
        return ["E3"]
    return []


def rule_class_size(box, ctx):
    """Flag E4 when box dimensions cross Car/Truck or Pedestrian/Cyclist class boundaries."""
    cls = box["cls"]
    if cls == "Car" and (box["w"] > 2.30 or box["h"] > 2.20 or box["l"] > 5.60):
        return ["E4"]
    if cls == "Pedestrian" and (box["l"] > 1.25 or box["w"] > 1.15):
        return ["E4"]
    if cls == "Truck" and box["l"] >= 11.5 and box["h"] >= 3.2 and box["w"] >= 2.65:
        return ["E4"]
    return []


def rule_overlap(box, ctx):
    """Flag E6 when two cuboids overlap strongly in BEV (IoU > 0.30), indicating duplicates."""
    radius = max(box["l"], 6.0)
    for other in ctx.neighbors(box, radius):
        if bev_iou(box, other) > 0.30:
            return ["E6"]
    return []


def rule_yaw_pca(box, ctx):
    """Flag E1 when box yaw deviates >30 deg from the LiDAR 2D principal axis of elongated vehicles."""
    if box["cls"] not in {"Car", "Truck", "Bus"} or box["l"] / box["w"] < 1.8:
        return []
    if math.hypot(box["x"], box["y"]) > 35.0:
        return []
    pts = ctx.points_in_box(box)
    if len(pts) < 40:
        return []
    xy = pts[:, :2] - pts[:, :2].mean(axis=0)
    cov = np.cov(xy.T)
    vals, vecs = np.linalg.eigh(cov)
    if vals[0] <= 1e-6 or vals[1] / vals[0] < 4.5:
        return []
    major = vecs[:, 1]
    pca_yaw = math.atan2(float(major[1]), float(major[0]))
    diff = abs((box["yaw"] - pca_yaw + math.pi / 2) % math.pi - math.pi / 2)
    return ["E1"] if math.degrees(diff) > 30.0 else []


def rule_center_shift(box, ctx):
    """Flag E7 when points spill outside one side of a box while the opposite side has wide empty space."""
    if box["occluded"] or math.hypot(box["x"], box["y"]) > 35.0:
        return []
    u, v = ctx.local_xy(box)
    z = ctx.points[:, 2]
    z_ok = (z >= box["z"] - box["h"] / 2 + 0.25) & (z <= box["z"] + box["h"] / 2)
    hl, hw = box["l"] / 2, box["w"] / 2
    inside = (np.abs(u) <= hl) & (np.abs(v) <= hw) & z_ok
    if np.count_nonzero(inside) < 35:
        return []
    ui = u[inside]
    u_lo, u_hi = float(np.percentile(ui, 5)), float(np.percentile(ui, 95))
    # Check asymmetric spill along length: empty >= 0.70m on one end + >=15 points spilling 0.05..0.55m outside opposite end
    spill_pos = np.count_nonzero((u > hl + 0.05) & (u <= hl + 0.55) & (np.abs(v) <= hw * 0.85) & z_ok)
    spill_neg = np.count_nonzero((u < -hl - 0.05) & (u >= -hl - 0.55) & (np.abs(v) <= hw * 0.85) & z_ok)
    if (u_lo + hl > 0.70 and spill_pos >= 15) or (hl - u_hi > 0.70 and spill_neg >= 15):
        return ["E7"]
    return []


def load_snapshot(path):
    boxes = {}
    seen = set()
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not set(FIELDS) <= set(reader.fieldnames or ()):
            raise ValueError(f"{path}: thiếu cột snapshot")
        for row in reader:
            f, ident = row["frame"], row["id"]
            key = f, ident
            box = {k: float(row[k]) for k in ("x", "y", "z", "l", "w", "h", "yaw")}
            if (key in seen or not ident or row["class"] not in SIZES
                    or not all(map(math.isfinite, box.values()))
                    or min(box["l"], box["w"], box["h"]) <= 0
                    or row["occluded"] not in {"0", "1"}):
                raise ValueError(f"{path}:{reader.line_num}: hộp không hợp lệ hoặc trùng ID")
            seen.add(key)
            if math.hypot(box["x"], box["y"]) <= 50:
                boxes.setdefault(f, []).append(dict(box, frame=f, id=ident, cls=row["class"],
                                                    occluded=row["occluded"] == "1"))
    return boxes


def load_points(data_dir, frame):
    match = re.fullmatch(r"s(\d{2})f(\d{2})", frame)
    if match is None:
        raise ValueError(f"Frame không hợp lệ: {frame}")
    seq, idx = match.groups()
    files = sorted((data_dir / f"sequence_{seq}" / "lidar").glob("*.bin"))
    if int(idx) >= len(files):
        raise ValueError(f"Không tìm thấy BIN VF cho {frame}")
    path = files[int(idx)]
    if not path.stat().st_size or path.stat().st_size % 16:
        raise ValueError(f"{path}: kích thước BIN không hợp lệ")
    return np.fromfile(path, dtype="<f4").reshape(-1, 4)


def compare_flags(flags, boxes, audit):
    """Quick check on one snapshot. Only meaningful when the audit errors still exist in it;
    on a K2 snapshot they were already fixed, so recall would be near zero by construction."""
    comparable = {(box["frame"], box["id"]) for frame in boxes.values() for box in frame}
    with audit.open(newline="", encoding="utf-8-sig") as handle:
        rows = csv.DictReader(handle)
        if not {"frame", "box_id", "ma_loi"} <= set(rows.fieldnames or ()):
            raise ValueError("Nhật ký thiếu frame, box_id hoặc ma_loi")
        keys = {(r["frame"], r["box_id"], r["ma_loi"]) for r in rows if r["ma_loi"]}
    observed = {key for key in keys if key[:2] in comparable}
    raised = {(f, ident, code) for f, ident, code, _ in flags}
    hits = len(observed & raised)
    return {"khop": hits, "audit_so_duoc": len(observed), "audit_ngoai_mau": len(keys - observed),
            "co_duy_nhat": len(raised), "recall": hits / len(observed) if observed else None,
            "precision": hits / len(raised) if raised else None}


def write_flags(handle, flags):
    writer = csv.writer(handle, lineterminator="\n")
    writer.writerow(("frame", "box_id", "ma_loi", "luat"))
    writer.writerows(flags)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--data-vf", type=Path, required=True)
    parser.add_argument("--audit", type=Path,
                        help="Chỉ để thử nhanh trên MỘT snapshot chưa sửa. Recall/precision cho báo cáo: "
                             "dùng scripts/script_eval.py (chạy trên snapshot T và K1, không phải K2)")
    parser.add_argument("--out", type=Path, help="Ghi cờ CSV UTF-8 trực tiếp vào tệp")
    args = parser.parse_args()
    rules = [(f"R_{name[5:].upper()}", rule) for name, rule in globals().items()
             if name.startswith("rule_") and callable(rule)]
    try:
        boxes = load_snapshot(args.snapshot)
        flags = []
        for frame, rows in boxes.items():
            ctx = Context(load_points(args.data_vf, frame), rows)
            for box in rows:
                for label, rule in rules:
                    flags.extend((frame, box["id"], code, label) for code in rule(box, ctx))
        summary = {"cuboid": sum(map(len, boxes.values())), "co": len(flags)}
        if args.audit:
            summary.update(compare_flags(flags, boxes, args.audit))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{exc}\n")
    if args.out:
        with args.out.open("w", encoding="utf-8", newline="") as handle:
            write_flags(handle, flags)
    else:
        write_flags(sys.stdout, flags)
    print(json.dumps(summary, ensure_ascii=False), file=sys.stderr)


if __name__ == "__main__":
    main()
