"""Scatter of LLM vs instructor G1 per student, one marker per class, identity line."""
import sys, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
df = pd.read_csv(sys.argv[1])
df = df[~((df["class"]=="T1")&(df.student=="E10")) & ~((df["class"]=="T2")&(df.student=="E1"))]
for r in ("llm","prof"): df[f"{r}_g1"] = 0.25*df[f"{r}_ra"]+0.75*df[f"{r}_rf"]
fig, ax = plt.subplots(figsize=(3.3,3.0))
for c, m, col in (("T1","o","#1f5fa8"),("T2","s","#d9822b")):
    s = df[df["class"]==c]
    ax.scatter(s.prof_g1, s.llm_g1, marker=m, s=22, color=col, label=f"Class {c[-1]}", alpha=.85, edgecolor="white", linewidth=.5)
ax.plot([3.5,10],[3.5,10], color="gray", lw=.8, ls="--")
ax.set_xlim(3.5,10); ax.set_ylim(3.5,10)
ax.set_xlabel("Instructor G1 grade"); ax.set_ylabel("LLM G1 grade")
ax.legend(frameon=False, fontsize=8, loc="upper left"); ax.tick_params(labelsize=8)
for sp in ("top","right"): ax.spines[sp].set_visible(False)
fig.tight_layout(); fig.savefig(sys.argv[2])
