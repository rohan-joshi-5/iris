import numpy as np

def ray_dirs(h, w, K):
    fx, fy, cx, cy = K
    u, v = np.meshgrid(np.arange(w), np.arange(h))
    return np.dstack([(u - cx) / fx, (v - cy) / fy, np.ones((h, w))])

def axes(up):
    up = np.asarray(up, float)
    up = up / np.linalg.norm(up)
    z = np.array([0.0, 0.0, 1.0])
    f = z - (z @ up) * up
    f /= np.linalg.norm(f)
    l = np.cross(f, up)
    return up, f, l

class Geometry:
    def __init__(self, depth, K, up, cam_h):
        H, W = depth.shape
        up, f, l = axes(up)
        d = ray_dirs(H, W, K)
        self.Z = depth
        du = d @ up
        self.height = cam_h + depth * du
        P = d * depth[..., None]
        self.fwd, self.lat = P @ f, P @ l
        hit = du < -0.05
        with np.errstate(divide="ignore", invalid="ignore"):
            self.Z_floor = np.where(hit, -cam_h / np.where(hit, du, -1.0), np.nan)
        self.lat_floor = self.Z_floor * (d @ l)
