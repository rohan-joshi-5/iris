import argparse, csv, os, time, cv2
p = argparse.ArgumentParser()
p.add_argument("--scene", required=True)               # S1, S2, ...
p.add_argument("--obj", default="person")              # target object
p.add_argument("--dist", type=float, required=True)    # tape-measured metres
p.add_argument("--obj2", default="")                   # anchor object (optional)
p.add_argument("--dist2", type=float, default=float("nan"))
p.add_argument("--n", type=int, default=8)
p.add_argument("--delay", type=int, default=6)         # seconds to get into position
p.add_argument("--cam", type=int, default=0)
a = p.parse_args()

os.makedirs(f"data/calib/{a.scene}", exist_ok=True)
cap = cv2.VideoCapture(a.cam)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280); cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
for _ in range(30): cap.read()                         # let exposure settle
time.sleep(a.delay)
new = not os.path.exists("data/calib/index.csv")
with open("data/calib/index.csv", "a", newline="") as fh:
    w = csv.writer(fh)
    if new: w.writerow(["file", "scene", "obj", "dist", "obj2", "dist2"])
    tag = f"{a.obj}{a.dist:.1f}" + (f"_{a.obj2}{a.dist2:.1f}" if a.obj2 else "")
    for i in range(a.n):
        ok, f = cap.read()
        if not ok: continue
        path = f"data/calib/{a.scene}/{tag}_{i:02d}.jpg"
        cv2.imwrite(path, f); w.writerow([path, a.scene, a.obj, a.dist, a.obj2, a.dist2]); time.sleep(0.2)
print("done", f.shape)
