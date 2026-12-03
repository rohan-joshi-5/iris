import glob, cv2, numpy as np
from core.gate import BlurGate
from bench.degrade import CONDITIONS

imgs = [cv2.imread(p) for p in sorted(glob.glob("datasets/coco128/images/train2017/*.jpg"))]
clean = [BlurGate.score(i) for i in imgs]
thr = 0.5 * np.median(clean)                  # same ratio rule as the gate
print(f"{'condition':10s} median_score  flagged%")
for name in ["clean", "blur_low", "blur_mid", "blur_high", "dark_mid", "fog_mid"]:
    sc = [BlurGate.score(CONDITIONS[name](i)) for i in imgs]
    print(f"{name:10s} {np.median(sc):12.1f}  {100*np.mean(np.array(sc) < thr):6.0f}")
