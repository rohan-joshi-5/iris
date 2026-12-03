import os
os.environ.setdefault("PYTORCH_ENABLE_MPS_FALLBACK", "1")   # lets Mac GPU fall back to CPU for unsupported ops
import cv2, numpy as np, torch

class Depth:
    def __init__(self, device=None):
        if device is None:
            device = "cuda" if torch.cuda.is_available() else \
                     ("mps" if torch.backends.mps.is_available() else "cpu")
        self.device = device
        self.model = torch.hub.load("intel-isl/MiDaS", "MiDaS_small").to(device).eval()
        self.tf = torch.hub.load("intel-isl/MiDaS", "transforms").small_transform

    @torch.no_grad()
    def infer(self, bgr):
        """Returns relative INVERSE depth (H x W float32), same size as the input frame."""
        rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
        x = self.tf(rgb).to(self.device)
        p = self.model(x)
        p = torch.nn.functional.interpolate(p.unsqueeze(1), size=bgr.shape[:2],
                                            mode="bicubic", align_corners=False).squeeze()
        return p.float().cpu().numpy()
