# Chapter 2: Literature Review and Research Gap

## 2.1 Survey of Existing Systems
*(Adapted from synopsis Ch. 2 — `[SYNOPIS_TODO: insert your synopsis summaries for references [1]–[4] and exact metrics from the papers you reviewed]`.)*

| Ref | System / Paper | Core Method | Reported Metric | Key Limitation |
|---|---|---|---|---|
| [1]–[4] | `[SYNOPIS_TODO: add refs 1–4]` | `[SYNOPIS_TODO]` | `[SYNOPIS_TODO]` | `[SYNOPIS_TODO]` |
| [5] | Netra AI | `[SYNOPIS_TODO: summarize from synopsis]` | `[SYNOPIS_TODO]` | `[SYNOPIS_TODO]` |
| [6] | ARAware | `[SYNOPIS_TODO: summarize from synopsis]` | `[SYNOPIS_TODO]` | `[SYNOPIS_TODO]` |
| [7] | YOLO-Extreme | `[SYNOPIS_TODO: summarize from synopsis]` | `[SYNOPIS_TODO]` | `[SYNOPIS_TODO]` |
| [8] | SELM-SLAM3 | `[SYNOPIS_TODO: summarize from synopsis]` | `[SYNOPIS_TODO]` | `[SYNOPIS_TODO]` |
| [9] | NaviSense | `[SYNOPIS_TODO: summarize from synopsis]` | `[SYNOPIS_TODO]` | `[SYNOPIS_TODO]` |
| [10] | YOLO-OD | `[SYNOPIS_TODO: summarize from synopsis]` | `[SYNOPIS_TODO]` | `[SYNOPIS_TODO]` |

> **Note on Citation Numbering:** See Chapter 8 (`report/ch8_conclusion_refs.md`) for the reference-numbering mismatch found in the synopsis and the proposed corrected numbering used above.

## 2.2 Identified Research Gap
Based on the reviewed literature, no existing lightweight system jointly addresses all five operational challenges required for safe pedestrian navigation:
1. **Motion blur** from walking gait degrading detection and depth quality.
2. **End-to-end latency** constraints (< 200 ms target) on resource-constrained hardware.
3. **Monocular depth scale ambiguity** (relative inverse depth vs. usable metric distance in metres without per-scene manual tape calibration).
4. **Overhangs and negative obstacles (drop-offs)** missed by 2D bounding boxes and white canes.
5. **Low-light and fog/haze** conditions where standard clean-trained detectors fail silently.
