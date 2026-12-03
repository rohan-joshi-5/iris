import numpy as np
from core.geometry import ray_dirs, axes

def synth(theta_deg=20, cam_h=1.3, W=640, H=480, f=500.0, far=8.0,
          drop=None, slab=None, wall=None):
    K = (f, f, W / 2, H / 2)
    th = np.radians(theta_deg)           # camera pitched DOWN by theta
    up, fa, la = axes(np.array([0.0, -np.cos(th), -np.sin(th)]))
    d = ray_dirs(H, W, K)
    du = d @ up
    hit = du < -0.05
    Zf = np.where(hit, -cam_h / np.where(hit, du, -1.0), np.inf)
    Z = np.minimum(Zf, far)
    if drop:
        hw, z0, ratio = drop
        with np.errstate(invalid="ignore"):
            m = hit & (Zf >= z0) & (np.abs(Zf * (d @ la)) < hw)
        Z = np.where(m, np.minimum(Zf * ratio, far), Z)
    if slab:
        F, h0, h1, hw = slab
        dfa = d @ fa
        Zp = F / np.clip(dfa, 1e-3, None)
        hgt = cam_h + Zp * du
        m = (np.abs(Zp * (d @ la)) < hw) & (hgt > h0) & (hgt < h1) & (dfa > 0)
        Z = np.where(m, np.minimum(Z, Zp), Z)
    if wall:
        Zp = wall / np.clip(d @ fa, 1e-3, None)
        Z = np.minimum(Z, Zp)
    return Z, K, up, cam_h
