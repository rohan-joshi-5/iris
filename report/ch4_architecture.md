# Chapter 4: System Architecture and Methodology

*(Owner: Person B — draft after reviewing modules.)*

## 4.1 Overall Pipeline Architecture
*(Insert Fig 4.1 pipeline diagram: Camera Frame → `BlurGate` → [if sharp] `YOLO11n` + (every 3rd frame) `MiDaS-small` → Metric Calibration (`1/Z = s·d + t`) → `Geometry` & `Hazards` → Audio/Visual Output.)*

## 4.2 Blur-Aware Frame Gate (`core/gate.py`)
- *(Describe Laplacian variance on 320×240 grayscale, adaptive median history `win=30`, `ratio=0.5`, `abs_min=15.0`, and `max_run=15` scene-change reset.)*

## 4.3 Object Detection (`YOLO11n`)
- *(Describe pretrained `yolo11n.pt`, 640×640 inference, class labels + bounding boxes.)*

## 4.4 Monocular Depth and Metric Calibration (`core/depth.py`, `bench/fit_depth.py`)
- *(Describe `MiDaS_small` relative inverse depth `d`, linear model `1/Z = s·d + t`, Method A tape-measured least squares, and Method B pinhole anchor auto-calibration `Z = fy·H/h`.)*

## 4.5 3D Geometry and Hazard Rules (`core/geometry.py`, `core/hazards.py`)
- *(Describe ray back-projection with intrinsics `K`, camera height `cam_h`, and `up` vector; overhang "see-beyond" check; drop-off `Z / Z_floor` ratio; TTC dual depth/looming estimator.)*
