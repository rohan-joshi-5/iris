import pandas as pd, matplotlib.pyplot as plt
df = pd.read_csv("results/benchmark_yolo11n.csv")
ax = df.plot.bar(x="condition", y="retention_%", legend=False, figsize=(9, 4))
ax.set_ylabel("mAP50-95 retained (%)"); ax.axhline(70, ls="--", c="r")   # your 70% target
plt.xticks(rotation=45); plt.tight_layout(); plt.savefig("results/benchmark_retention.png", dpi=200)
