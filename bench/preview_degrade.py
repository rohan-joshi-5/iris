import cv2, numpy as np, glob
from bench.degrade import CONDITIONS
img = cv2.imread(sorted(glob.glob("datasets/coco128/images/train2017/*.jpg"))[3])
img = cv2.resize(img, (320, 240))
tiles = []
for name, fn in CONDITIONS.items():
    t = fn(img).copy()
    cv2.putText(t, name, (5, 20), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
    tiles.append(t)
tiles += [np.zeros_like(tiles[0])] * (12 - len(tiles))
grid = np.vstack([np.hstack(tiles[i:i + 4]) for i in range(0, 12, 4)])
cv2.imwrite("results/degradation_preview.jpg", grid)
