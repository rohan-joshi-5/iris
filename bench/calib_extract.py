import cv2, numpy as np, pandas as pd
from ultralytics import YOLO
from core.depth import Depth

COCO_ID = {"person": 0, "bottle": 39, "chair": 56, "laptop": 63, "tv": 62}
yolo, depth = YOLO("yolo11n.pt"), Depth()
idx = pd.read_csv("data/calib/index.csv")

def measure(img, d, obj):
    res = yolo(img, classes=[COCO_ID[obj]], verbose=False)[0]
    if len(res.boxes) == 0:
        return None
    i = int(res.boxes.conf.argmax())
    x1, y1, x2, y2 = res.boxes.xyxy[i].tolist()
    cx, cy, w, h = (x1 + x2) / 2, (y1 + y2) / 2, x2 - x1, y2 - y1
    patch = d[max(0, int(cy - .2 * h)):int(cy + .2 * h) + 1, max(0, int(cx - .2 * w)):int(cx + .2 * w) + 1]
    return float(np.median(patch)), h, float(res.boxes.conf[i])

rows, missed = [], 0
for r in idx.itertuples():
    img = cv2.imread(r.file); d = depth.infer(img)
    for role, obj, z in (("target", r.obj, r.dist), ("anchor", r.obj2, r.dist2)):
        if not isinstance(obj, str) or pd.isna(z):
            continue
        m = measure(img, d, obj)
        if m is None: missed += 1; continue
        rows.append(dict(file=r.file, scene=r.scene, role=role, obj=obj, Z=float(z),
                         d=m[0], box_h=m[1], conf=m[2]))
pd.DataFrame(rows).to_csv("results/calib_features.csv", index=False)
print("saved", len(rows), "measurements; objects not detected:", missed)
