# Chapter 6: Results and Discussion

## 6.1 Summary of Quantitative Results
- **Detection Robustness:** `[RESULT: results/benchmark_yolo11n.csv]` (compare measured retention against 70% target).
- **Blur Gate Behaviour:** `[RESULT: results/gate_eval.txt]`.
- **Metric Depth Calibration:** `[RESULT: results/calib_summary.txt]` (compare Method A1, A2, B, B* against ±15% target).
- **Hazard Rules:** `[RESULT: evidence/T7_pytest.txt]`.
- **Latency:** `[RESULT: results/latency_victus.csv]`, `[RESULT: results/latency_mac.csv]` (compare against 200 ms target).

## 6.2 Honest Limitations
1. **COCO128 training-split bias:** Absolute clean mAP is inflated; only relative retention is indicative.
2. **Laplacian blur gate:** Confuses fog/low-contrast with blur and can be affected by low-light sensor noise.
3. **Synthetic hazard validation:** `overhang`, `drop_off`, and `TTC` are tested on synthetic depth maps (`tests/synth.py`), not yet on real walking footage with IMU tilt.
4. **Depth calibration constraints:** `[RESULT: results/notes.md]` (anchor height variance, single-anchor `t = 0` assumption, camera tilt sensitivity).
5. **Hardware proxy:** Laptop CPU/GPU latency is not a direct smartphone benchmark.
