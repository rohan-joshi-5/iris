# Iris — AI Assisted Navigation System for the Visually Impaired (50% Milestone)

## Install
1. `python -m venv .venv` and activate it (`.venv/bin/activate` on Linux/macOS, `.venv\Scripts\activate` on Windows).
2. `pip install -r requirements.txt` (on Windows/Linux with NVIDIA GPU, install CUDA PyTorch from pytorch.org first).

## Run
- Environment check: `python check_env.py`
- Hazard unit tests: `python -m pytest -q`
- Degradation benchmark: `python -m bench.make_degraded && python -m bench.run_benchmark`
- Depth calibration fit: `python -m bench.calib_extract && python -m bench.fit_depth`
- Live pipeline demo: `python pipeline.py`
