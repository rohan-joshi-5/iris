import numpy as np
from core.geometry import Geometry
from core.hazards import overhang, drop_off, TTC
from tests.synth import synth

def geo(**kw):
    Z, K, up, h = synth(**kw)
    return Geometry(Z, K, up, h)

def test_flat_floor_is_clear():
    g = geo()
    assert overhang(g) is None and drop_off(g) is None

def test_drop_off_detected():
    r = drop_off(geo(drop=(0.5, 2.5, 1.6)))
    assert r is not None and 2.4 <= r["dist"] <= 4.5

def test_overhang_detected():
    g = geo(slab=(1.8, 1.2, 1.7, 0.5))
    r = overhang(g)
    assert r is not None and 1.6 <= r["dist"] <= 2.0
    assert drop_off(g) is None

def test_wall_is_not_overhang():
    for d in (1.0, 1.8):
        g = geo(wall=d)
        assert overhang(g) is None and drop_off(g) is None

def test_ttc_constant_approach():
    ttc, f, H, v, Z0 = TTC(), 500.0, 1.7, 1.0, 4.0
    rng = np.random.default_rng(0); out = None
    for i in range(60):
        t = i / 30; Z = Z0 - v * t
        out = ttc.update(1, t, Z * (1 + rng.normal(0, 0.02)), f * H / Z * (1 + rng.normal(0, 0.01)))
    tau, speed = out
    true = (Z0 - v * (59 / 30)) / v
    assert abs(tau - true) / true < 0.25
