import os, glob, shutil, cv2, yaml
from ultralytics import YOLO
from bench.degrade import CONDITIONS

SRC = "datasets/coco128"
names = dict(YOLO("yolo11n.pt").names)
for cname, fn in CONDITIONS.items():
    dst = f"datasets/coco128_{cname}"
    os.makedirs(f"{dst}/images/train2017", exist_ok=True)
    os.makedirs(f"{dst}/labels/train2017", exist_ok=True)
    for p in glob.glob(f"{SRC}/images/train2017/*.jpg"):
        cv2.imwrite(f"{dst}/images/train2017/{os.path.basename(p)}", fn(cv2.imread(p)))
    for p in glob.glob(f"{SRC}/labels/train2017/*.txt"):
        shutil.copy(p, f"{dst}/labels/train2017/")
    with open(f"{dst}.yaml", "w") as f:
        yaml.safe_dump({"path": os.path.abspath(dst), "train": "images/train2017",
                        "val": "images/train2017", "names": names}, f)
    print("made", dst)
