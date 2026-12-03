import csv, torch
from ultralytics import YOLO
from bench.degrade import CONDITIONS

def main():
    dev = 0 if torch.cuda.is_available() else ("mps" if torch.backends.mps.is_available() else "cpu")
    model = YOLO("yolo11n.pt")
    rows = []
    for c in CONDITIONS:
        m = model.val(data=f"datasets/coco128_{c}.yaml", imgsz=640, device=dev,
                      plots=False, verbose=False)
        rows.append([c, round(m.box.map50, 4), round(m.box.map, 4), round(m.speed["inference"], 1)])
        print(rows[-1])
    base = rows[0][2]
    with open("results/benchmark_yolo11n.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["condition", "mAP50", "mAP50-95", "inference_ms", "retention_%"])
        for r in rows:
            w.writerow(r + [round(100 * r[2] / base, 1)])
    print("saved results/benchmark_yolo11n.csv")

if __name__ == "__main__":
    main()
