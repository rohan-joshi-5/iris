# Front Matter (Progress Report — M50)

> **University Template Rule:** Do **not** alter the university Certificate or Declaration wording. Copy the exact wording from your university template / synopsis, fill in the project title (*Iris: AI Assisted Navigation System for the Visually Impaired*), supervisor (**Dr. Ashwini Kumar**), and only the active team members + enrollment numbers (synopsis lists `GE-232024101`, `GE-232024098`, `GE-232024136`), and leave blank spaces for signatures.

---

## Certificate
*(Paste exact university Certificate template here; leave signature spaces for Supervisor, HOD, and Examiners.)*

---

## Declaration
*(Paste exact university Declaration template here; leave signature spaces for Team Members.)*

---

## Abstract (Progress Version)
Visually impaired pedestrians face daily hazards—including head-height overhangs, sudden drop-offs, and moving obstacles—that traditional white canes cannot reliably detect. *Iris* is a smartphone-oriented AI navigation assistant combining blur-aware frame gating, lightweight object detection (YOLO11n), monocular depth estimation (MiDaS-small), metric depth calibration, and 3D geometric hazard rules. This 50% milestone report presents the implemented and measured core pipeline (`v0.5`): (1) a synthetic degradation benchmark showing YOLO11n mAP50-95 retention drops to `[RESULT: results/benchmark_yolo11n.csv]` under motion blur, low light, and fog; (2) a Laplacian-variance blur gate evaluated across conditions (`[RESULT: results/gate_eval.txt]`); (3) a camera-intrinsics and anchor-based depth calibration experiment comparing tape-measured least squares against size-prior auto-calibration (`[RESULT: results/calib_summary.txt]`); (4) synthetic-scene verification of overhang, drop-off, and time-to-collision rules (`[RESULT: evidence/T7_pytest.txt]`); and (5) module-level CPU/GPU latency measurements (`[RESULT: results/latency_victus.csv]`, `[RESULT: results/latency_mac.csv]`).

---

## Figure and Table -> Source File Mapping

| # | Figure / Table | Source File |
|---|---|---|
| 1 | Pipeline architecture diagram | *(Draw Fig 4.1 style diagram; export to `report/fig_architecture.png`)* |
| 2 | Degradation preview grid (10 conditions) | `results/degradation_preview.jpg` |
| 3 | YOLO11n retention bar chart + benchmark table | `results/benchmark_retention.png`, `results/benchmark_yolo11n.csv` |
| 4 | Blur gate evaluation table | `results/gate_eval.txt` |
| 5 | Photo of physical calibration setup (corridor) | `evidence/<calib_setup_photo>.jpg` |
| 6 | Depth calibration summary table + Method B scatter plot | `results/calib_summary.txt`, `results/calib_scatter_B.png` |
| 7 | Hazard unit test output + 3-rule geometry diagram | `evidence/T7_pytest.txt` (+ hand/drawn diagram) |
| 8 | Cross-laptop latency table (Victus + Mac) | `results/latency_victus.csv`, `results/latency_mac.csv` |
| 9 | Live prototype demo screenshots | `evidence/T1_*.png`, `evidence/T2_*.png`, `evidence/T5_depth.png`, `evidence/demo_v0.5.mp4` |
