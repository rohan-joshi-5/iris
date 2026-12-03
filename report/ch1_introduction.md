# Chapter 1: Introduction

## 1.1 Background and Motivation
Globally, approximately 2.2 billion people experience vision impairment or blindness. While the white cane remains the most widely used mobility aid, it is fundamentally limited to ground-level contact within arm's reach: it cannot detect head-height obstacles (overhangs such as low branches, open windows, or protruding signs), cannot warn of approaching vehicles' speed, and offers limited advance warning for sudden drop-offs or stairs. Modern smartphones already integrate a camera, multi-core CPU/GPU, inertial sensors (IMU), and audio output, making them an accessible platform for AI-assisted navigation without dedicated wearable hardware.

## 1.2 Problem Context
Existing vision-based navigation prototypes frequently evaluate object detectors only on clean, static benchmarks. In real pedestrian use, a handheld or chest-mounted smartphone experiences walking-induced motion blur, low-light noise at dusk/indoors, and atmospheric haze/fog. Furthermore, monocular depth networks output *relative* inverse depth rather than metric distances in metres, and standard 2D bounding boxes alone cannot distinguish an overhead obstacle from a full-height wall or detect negative obstacles (drop-offs).

## 1.3 Scope of This Milestone
*(Adapted from synopsis Ch. 1 — `[SYNOPIS_TODO: paste/adapt any additional domain background from your synopsis Ch. 1 here]`.)*

This report covers **50% of the project work (Milestone M50)**. It establishes the reproducible codebase, measures the degradation of off-the-shelf YOLO11n under realistic perturbations, implements and evaluates a blur-aware frame gate, investigates metric depth calibration (tape-measured baseline vs. known-size anchor auto-calibration), verifies geometric hazard rules on synthetic depth maps, and measures per-module latency on laptop hardware. Mobile deployment (Android app, INT8/TFLite on-device quantization) and real-world walking dataset collection are scoped for the remaining 50% (Chapter 7).
