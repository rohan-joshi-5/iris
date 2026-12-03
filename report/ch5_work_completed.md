# Chapter 5: Work Completed

*(Use the 5-paragraph structure per subsection: Goal → Method → Setup → Result → What it means and limits.)*

## 5.1 Environment and Tools
- **Goal / Method / Setup:** Python 3.x virtual environment, PyTorch (CUDA on Victus 15, MPS/CPU on Mac), Ultralytics YOLO11n, OpenCV, MiDaS-small.
- **Result:** `[RESULT: check_env.py output on Victus & Mac]`

## 5.2 Blur-Aware Gate and Its Evaluation
- **Goal / Method / Setup:** `core/gate.py` evaluated via `bench/eval_gate.py` on COCO128 clean vs. degraded images.
- **Result:** `[RESULT: results/gate_eval.txt]`
- **Meaning & Limits:** Flags motion blur reliably, but fog (low contrast) and low-light noise also affect Laplacian variance; requires brightness/contrast checks in the remaining 50%.

## 5.3 Degradation Generator and Baseline Benchmark
- **Goal / Method / Setup:** `bench/degrade.py` (gait blur, low light, fog at 3 levels) applied to COCO128 (`bench/make_degraded.py`) and evaluated with `bench/run_benchmark.py`.
- **Result:** `[RESULT: results/benchmark_yolo11n.csv]`, `[RESULT: results/benchmark_retention.png]`, `[RESULT: results/degradation_preview.jpg]`
- **Meaning & Limits:** COCO128 is from COCO's training split so absolute clean mAP is inflated; relative retention (`retention_%`) demonstrates degradation severity.

## 5.4 Depth Calibration Experiment (Main Contribution)
- **Goal / Method / Setup:** Intrinsics via `bench/calibrate_camera.py` (`[RESULT: results/intrinsics.json]`); corridor capture (`data/calib/index.csv`) across scenes S1 and S2; feature extraction (`bench/calib_extract.py` → `[RESULT: results/calib_features.csv]`); Method A (LODO & cross-scene) vs. Method B (anchor auto-calibration) in `bench/fit_depth.py`.
- **Result:** `[RESULT: results/calib_summary.txt]`, `[RESULT: results/calib_scatter_B.png]`
- **Meaning & Limits:** *(Fill strictly from `results/calib_summary.txt` in Phase 6.)*

## 5.5 Hazard Rules and Tests
- **Goal / Method / Setup:** `core/geometry.py`, `core/hazards.py`, synthetic scene generator `tests/synth.py`, unit tests `tests/test_hazards.py`.
- **Result:** `[RESULT: evidence/T7_pytest.txt]`
- **Meaning & Limits:** Author-designed rules verified on synthetic depth maps; real-world testing with IMU tilt/height is in the remaining 50%.

## 5.6 Latency Measurements
- **Goal / Method / Setup:** `bench/latency.py` (10 warmup + 100 timed runs at 1280×720).
- **Result:** `[RESULT: results/latency_victus.csv]`, `[RESULT: results/latency_mac.csv]`
- **Meaning & Limits:** Laptop CPU is a proxy for mobile hardware, not a direct phone measurement.

## 5.7 Integrated Prototype v0.5
- **Goal / Method / Setup:** `pipeline.py` combining `BlurGate`, `YOLO11n`, `Depth` (every 3rd frame), and `results/calibration.json`.
- **Result:** `[RESULT: results/live_check.csv]`, `[RESULT: evidence/demo_v0.5.mp4]`
