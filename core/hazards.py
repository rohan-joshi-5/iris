import numpy as np
from collections import deque

def overhang(g, max_fwd=3.0, half_w=0.6, head=(1.0, 2.1), min_px=150):
    valid = (g.Z > 0) & (g.fwd > 0.3) & (np.abs(g.lat) < half_w)
    head_m = valid & (g.fwd < max_fwd) & (g.height > head[0]) & (g.height < head[1])
    if head_m.sum() < min_px:
        return None
    f0 = float(np.percentile(g.fwd[head_m], 10))
    near_low = valid & (g.height > 0.3) & (g.height < 0.8) & (np.abs(g.fwd - f0) < 0.5)
    beyond = valid & (g.height < 0.8) & (g.fwd > f0 + 0.7) & (g.fwd < f0 + 4.0)
    if near_low.sum() < min_px // 3 and beyond.sum() > min_px:
        return {"type": "overhang", "dist": f0}
    return None

def drop_off(g, half_w=0.6, tol=0.15, drop_ratio=1.35, min_gap=0.4,
             min_px=150, ref_max=2.5, roi_max=6.0):
    with np.errstate(invalid="ignore"):
        r = g.Z / g.Z_floor
        lat_ok = np.abs(g.lat_floor) < half_w
        ref = lat_ok & (g.Z_floor > 0.8) & (g.Z_floor < ref_max)
        if ref.sum() < 200 or np.mean(np.abs(r[ref] - 1) < tol) < 0.5:
            return None            # nearby floor does not look flat -> do not trust the rule
        roi = lat_ok & (g.Z_floor >= ref_max) & (g.Z_floor < roi_max)
        drop = roi & (r > drop_ratio) & ((g.Z - g.Z_floor) > min_gap)
    if drop.sum() < min_px:
        return None
    return {"type": "drop_off", "dist": float(np.percentile(g.Z_floor[drop], 10))}

class TTC:
    def __init__(self, window_s=0.8):
        self.hist, self.w = {}, window_s
    def update(self, tid, t, Z, box_h):
        q = self.hist.setdefault(tid, deque())
        q.append((t, Z, box_h))
        while q and t - q[0][0] > self.w:
            q.popleft()
        if len(q) < 4:
            return None
        ts = np.array([x[0] for x in q]); ts = ts - ts[-1]
        Zs = np.array([x[1] for x in q]); lh = np.log([x[2] for x in q])
        v = -np.polyfit(ts, Zs, 1)[0]            # closing speed, m/s
        loom = np.polyfit(ts, lh, 1)[0]          # d ln(box height)/dt = v / Z
        tau_d = Zs[-1] / v if v > 0.2 else np.inf
        tau_l = 1 / loom if loom > 0.05 else np.inf
        return min(tau_d, tau_l), v
