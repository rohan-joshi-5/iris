import json, numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

df = pd.read_csv("results/calib_features.csv")
K = json.load(open("results/intrinsics.json")); anchors = json.load(open("anchors.json"))

def fit(d, Z):                                   # 1/Z = s*d + t   (least squares)
    A = np.stack([d, np.ones_like(d)], 1)
    (s, t), *_ = np.linalg.lstsq(A, 1.0 / Z, rcond=None)
    return float(s), float(t)
def pred(d, s, t):
    return 1.0 / np.clip(s * d + t, 1e-3, None)
def pct(Zh, Z):
    return np.abs(Zh - Z) / Z * 100
def report(name, e):
    e = np.asarray(e)
    print(f"{name:38s} n={len(e):3d}  MAE%={e.mean():5.1f}  median%={np.median(e):5.1f}  within±15%={100*np.mean(e<=15):4.0f}%")

single = df[(df.role == "target") & (~df.file.str.contains("chair"))]   # single-object frames

# --- Method A1: tape-measure fit, tested on distances it never saw (leave-one-distance-out)
for sc in sorted(single.scene.unique()):
    sub = single[single.scene == sc]; e = []
    for z in sorted(sub.Z.unique()):
        s, t = fit(sub[sub.Z != z].d.values, sub[sub.Z != z].Z.values)
        e += list(pct(pred(sub[sub.Z == z].d.values, s, t), sub[sub.Z == z].Z.values))
    report(f"A1 within-scene LODO ({sc})", e)

# --- Method A2: fit on one scene, test on another (does it transfer?)
scenes = sorted(single.scene.unique())
for a in scenes:
    for b in scenes:
        if a == b: continue
        s, t = fit(single[single.scene == a].d.values, single[single.scene == a].Z.values)
        te = single[single.scene == b]
        report(f"A2 fit {a} -> test {b}", pct(pred(te.d.values, s, t), te.Z.values))

# --- Method B: auto-calibrate from the chair's known height, then measure the person
eB, eBo, eAnchor, rows = [], [], [], []
for f, g in df.groupby("file"):
    t, a = g[g.role == "target"], g[g.role == "anchor"]
    if len(t) == 0 or len(a) == 0: continue
    t, a = t.iloc[0], a.iloc[0]
    Za = K["fy"] * anchors[a.obj] / a.box_h          # pinhole: Z = fy * H / h
    s = (1.0 / Za) / a.d                              # t = 0
    Zp = 1.0 / (s * t.d)
    s_or = (1.0 / a.Z) / a.d                          # oracle: anchor distance from tape
    eB.append(pct(Zp, t.Z)); eBo.append(pct(1.0 / (s_or * t.d), t.Z)); eAnchor.append(pct(Za, a.Z))
    rows.append((t.Z, Zp, t.scene))
report("B  anchor from size (no tape)", eB)
report("B* oracle anchor distance (tape)", eBo)
report("   anchor size-formula error itself", eAnchor)

# --- Save the global calibration used by pipeline.py (Method A on all single-object frames)
s, t = fit(single.d.values, single.Z.values)
json.dump({"s": s, "t": t, "note": "global fit on all single-object frames"}, open("results/calibration.json", "w"), indent=2)

# --- Plot: true vs predicted
if rows:
    r = np.array([(x[0], x[1]) for x in rows]); lim = [0, max(r.max(), 6)]
    plt.figure(figsize=(5, 5)); plt.scatter(r[:, 0], r[:, 1], s=14)
    xs = np.linspace(0.5, lim[1], 50); plt.plot(xs, xs, "k-", label="perfect")
    plt.fill_between(xs, xs * .85, xs * 1.15, alpha=.15, label="±15%")
    plt.xlabel("tape distance (m)"); plt.ylabel("estimated (m)"); plt.title("Method B"); plt.legend()
    plt.tight_layout(); plt.savefig("results/calib_scatter_B.png", dpi=200)
