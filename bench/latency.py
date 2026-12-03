import sys, glob, time, csv, cv2, numpy as np, torch
from ultralytics import YOLO
from core.gate import BlurGate
from core.depth import Depth

def bench(fn, n=100, warm=10):
    for _ in range(warm): fn()
    ts = []
    for _ in range(n):
        t = time.perf_counter(); fn(); ts.append((time.perf_counter() - t) * 1000)
    return round(float(np.median(ts)), 1), round(float(np.percentile(ts, 95)), 1)

name = sys.argv[1] if len(sys.argv) > 1 else "laptop"        # e.g. victus / mac
img = cv2.imread(sorted(glob.glob("datasets/coco128/images/train2017/*.jpg"))[0])
img = cv2.resize(img, (1280, 720))
devs = ["cpu"] + (["cuda"] if torch.cuda.is_available() else
                  (["mps"] if torch.backends.mps.is_available() else []))
gate = BlurGate()
rows = [["gate", "cpu", *bench(lambda: gate.update(img))]]
for dev in devs:
    yolo = YOLO("yolo11n.pt"); yd = 0 if dev == "cuda" else dev
    rows.append(["yolo11n", dev, *bench(lambda: yolo(img, imgsz=640, device=yd, verbose=False))])
    dm = Depth(device=dev)
    rows.append(["midas_small", dev, *bench(lambda: dm.infer(img))])
with open(f"results/latency_{name}.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["module", "device", "median_ms", "p95_ms"]); w.writerows(rows)
for r in rows: print(r)
