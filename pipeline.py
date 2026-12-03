import cv2, json, time, numpy as np
from ultralytics import YOLO
from core.gate import BlurGate
from core.depth import Depth

cal = json.load(open("results/calibration.json")); S, T = cal["s"], cal["t"]
yolo, depth, gate = YOLO("yolo11n.pt"), Depth(), BlurGate()
cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280); cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
inv, boxes, n, fps = None, [], 0, 0.0

while True:
    ok, frame = cap.read()
    if not ok: break
    t0 = time.perf_counter()
    sharp, blurry = gate.update(frame)
    if not blurry:                                   # skip heavy models on blurry frames
        res = yolo(frame, imgsz=640, verbose=False)[0]
        boxes = [(res.names[int(c)], b.tolist()) for c, b in zip(res.boxes.cls, res.boxes.xyxy)]
        if n % 3 == 0:
            inv = depth.infer(frame)                 # depth changes slowly: run it less often
    n += 1
    for name, (x1, y1, x2, y2) in boxes:
        label = name
        if inv is not None:
            w, h, cx, cy = x2 - x1, y2 - y1, (x1 + x2) / 2, (y1 + y2) / 2
            p = inv[max(0, int(cy - .2 * h)):int(cy + .2 * h) + 1, max(0, int(cx - .2 * w)):int(cx + .2 * w) + 1]
            if p.size:
                Z = 1.0 / max(S * float(np.median(p)) + T, 1e-3)
                label += f" {Z:.1f}m"
        cv2.rectangle(frame, (int(x1), int(y1)), (int(x2), int(y2)), (0, 200, 0), 2)
        cv2.putText(frame, label, (int(x1), max(15, int(y1) - 6)), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
    dt = time.perf_counter() - t0
    fps = 0.9 * fps + 0.1 * (1 / dt) if fps else 1 / dt
    cv2.putText(frame, f"{fps:.1f} FPS | sharp {sharp:.0f} {'BLURRY' if blurry else ''}", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255) if blurry else (255, 255, 255), 2)
    cv2.imshow("Iris v0.5", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"): break
