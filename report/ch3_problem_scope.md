# Chapter 3: Problem Statement, Objectives, and Scope of M50

## 3.1 Problem Statement
To design and validate a real-time, smartphone-oriented AI navigation pipeline for visually impaired users that maintains detection reliability under motion blur, low light, and fog, converts monocular relative depth into metric distances, and identifies geometric hazards (overhangs, drop-offs, and approaching obstacles) within a low-latency budget.

## 3.2 Project Objectives and Target Metrics
*(Targets from synopsis Ch. 3; measured M50 values are linked from `results/`.)*

| Objective | Synopsis Target | M50 Measured Value |
|---|---|---|
| Robustness under blur / low light / fog | ≥ 70% mAP retention (≤ 10% loss on blur) | `[RESULT: results/benchmark_yolo11n.csv]` |
| Metric depth accuracy | Within ±15% of tape-measured ground truth | `[RESULT: results/calib_summary.txt]` |
| Real-time latency | < 200 ms end-to-end | `[RESULT: results/latency_victus.csv]`, `[RESULT: results/latency_mac.csv]` |
| Geometric hazard detection | Overhang, drop-off, TTC | `[RESULT: evidence/T7_pytest.txt]` (synthetic) |

## 3.3 Scope of the 50% Milestone (M50)

| # | Deliverable | Verification Evidence |
|---|---|---|
| D1 | Shared repository and reproducible Python environment on both laptops | GitHub commit history, `check_env.py` |
| D2 | Live webcam prototype (`pipeline.py`): blur gate → YOLO11n → MiDaS → metric distance | `[RESULT: evidence/demo_v0.5.mp4]` |
| D3 | Synthetic degradation benchmark (blur, low light, fog × 3 levels on COCO128) | `[RESULT: results/benchmark_yolo11n.csv]`, `results/benchmark_retention.png` |
| D4 | Depth calibration experiment (Method A tape baseline vs. Method B anchor auto-calibration) | `[RESULT: results/calib_summary.txt]`, `results/calib_scatter_B.png` |
| D5 | Geometric hazard rules (overhang, drop-off, TTC) with unit tests | `[RESULT: evidence/T7_pytest.txt]` (5 tests) |
| D6 | Per-module latency measurements on both laptops (CPU and GPU) | `[RESULT: results/latency_victus.csv]`, `[RESULT: results/latency_mac.csv]` |
| D7 | Progress report and viva material | `report/`, viva cheat sheet |
