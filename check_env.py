import torch, cv2, ultralytics
print("torch", torch.__version__, "| cv2", cv2.__version__, "| ultralytics", ultralytics.__version__)
print("CUDA:", torch.cuda.is_available())
print("MPS (Mac GPU):", getattr(torch.backends, "mps", None) and torch.backends.mps.is_available())
