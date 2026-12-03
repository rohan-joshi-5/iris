import cv2, numpy as np, time
from core.depth import Depth
dm, cap = Depth(), cv2.VideoCapture(0)
while True:
    ok, f = cap.read()
    if not ok: break
    t = time.perf_counter(); d = dm.infer(f); ms = (time.perf_counter() - t) * 1000
    v = cv2.normalize(d, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)
    v = cv2.applyColorMap(v, cv2.COLORMAP_MAGMA)
    cv2.putText(v, f"{ms:.0f} ms", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
    cv2.imshow("rgb | depth", np.hstack([cv2.resize(f, (v.shape[1], v.shape[0])), v]))
    if cv2.waitKey(1) & 0xFF == ord("q"): break
