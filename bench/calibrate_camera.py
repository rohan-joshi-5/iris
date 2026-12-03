import cv2, glob, json, numpy as np
PAT, SQ = (9, 6), 0.025                      # inner corners; square size in metres (irrelevant for intrinsics)
objp = np.zeros((PAT[0] * PAT[1], 3), np.float32)
objp[:, :2] = np.mgrid[0:PAT[0], 0:PAT[1]].T.reshape(-1, 2) * SQ
op, ip, g = [], [], None
for p in sorted(glob.glob("data/intrinsics/*.jpg")):
    g = cv2.cvtColor(cv2.imread(p), cv2.COLOR_BGR2GRAY)
    ok, c = cv2.findChessboardCorners(g, PAT)
    if ok:
        c = cv2.cornerSubPix(g, c, (11, 11), (-1, -1),
                             (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.001))
        op.append(objp); ip.append(c)
print("usable images:", len(op))
rms, K, dist, _, _ = cv2.calibrateCamera(op, ip, g.shape[::-1], None, None)
print("RMS reprojection error (px):", round(rms, 3)); print(K)
json.dump({"fx": float(K[0, 0]), "fy": float(K[1, 1]), "cx": float(K[0, 2]), "cy": float(K[1, 2]),
           "w": int(g.shape[1]), "h": int(g.shape[0]), "dist": dist.ravel().tolist()},
          open("results/intrinsics.json", "w"), indent=2)
