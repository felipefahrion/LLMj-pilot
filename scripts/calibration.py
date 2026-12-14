"""Calibration check: LLM vs instructor grades (anonymised data from the reproducibility PDF).
Exclusions: T1 E10 (no artifacts), T2 E1 (dropped out mid-semester; instructor gave 0).
G1 = 0.25*RA + 0.75*RF for both raters. 95% CIs: percentile bootstrap, 10,000 resamples, seed 2027.
"""
import sys
import numpy as np, pandas as pd
from scipy.stats import spearmanr, pearsonr

df = pd.read_csv(sys.argv[1])
df = df[~((df["class"]=="T1")&(df.student=="E10")) & ~((df["class"]=="T2")&(df.student=="E1"))].copy()
for r in ("llm","prof"):
    df[f"{r}_g1"] = 0.25*df[f"{r}_ra"] + 0.75*df[f"{r}_rf"]

rng = np.random.default_rng(2027); B = 10000
def stats(l, p):
    d = l - p
    rho = spearmanr(l, p).statistic if np.std(l)>0 and np.std(p)>0 else np.nan
    return np.mean(np.abs(d)), np.mean(d), rho
def ci(l, p):
    n = len(l); boots = []
    for _ in range(B):
        i = rng.integers(0, n, n); boots.append(stats(l[i], p[i]))
    return np.nanpercentile(np.array(boots), [2.5, 97.5], axis=0)

rows = []
for c in ("T1","T2"):
    s = df[df["class"]==c]
    for part in ("ra","rf","g1"):
        l = s[f"llm_{part}"].to_numpy(); p = s[f"prof_{part}"].to_numpy()
        mae, bias, rho = stats(l, p); lo, hi = ci(l, p)
        d = l - p; sd = d.std(ddof=1)
        rows.append(dict(cls=c, part=part.upper(), n=len(l),
            identical=int(np.sum(np.round(l,2)==np.round(p,2))),
            mae=mae, mae_lo=lo[0], mae_hi=hi[0], bias=bias, bias_lo=lo[1], bias_hi=hi[1],
            spearman=rho, rho_lo=lo[2], rho_hi=hi[2], pearson=pearsonr(l,p).statistic,
            within_05=np.mean(np.abs(d)<=0.5), loa_lo=bias-1.96*sd, loa_hi=bias+1.96*sd))
out = pd.DataFrame(rows)
pd.set_option("display.width", 250); print(out.round(2).to_string(index=False))
out.to_csv(sys.argv[2], index=False)

# Sensitivity: T1 RF without the three students who resubmitted the memorial
s = df[(df["class"]=="T1") & ~df.student.isin(["E8","E12","E13"])]
print("\nT1 RF without resubmissions (n=%d): MAE=%.2f bias=%+.2f rho=%.2f" % ((len(s),)+stats(s.llm_rf.to_numpy(), s.prof_rf.to_numpy())))
