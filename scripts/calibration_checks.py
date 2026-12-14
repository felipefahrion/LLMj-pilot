"""Section 6, complementary checks. Usage:
python3 -I calibration_checks.py grades.csv > calibration_checks.txt
Same exclusions and G1 formula as calibration.py. Adds:
 (1) share of students within 0.5 pt, with Wilson 95% CIs (proportions use Wilson, as in Section 7);
 (2) spread of G1 per class (for the restricted-range sentence);
 (3) T1 sensitivity analyses with percentile bootstrap CIs (10,000 resamples, seed 2027);
 (4) robustness: Spearman CI by Fisher z with Bonett-Wright SE, to compare with the bootstrap CI.
"""
import sys, math, numpy as np, pandas as pd
from scipy.stats import spearmanr, norm
df = pd.read_csv(sys.argv[1])
df = df[~((df["class"]=="T1")&(df.student=="E10")) & ~((df["class"]=="T2")&(df.student=="E1"))].copy()
for r in ("llm","prof"): df[f"{r}_g1"] = 0.25*df[f"{r}_ra"] + 0.75*df[f"{r}_rf"]
def wilson(k,n,z=1.959964):
    p=k/n; den=1+z*z/n; c=(p+z*z/(2*n))/den; h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/den; return c-h,c+h
print("== within 0.5: float vs rounded, with Wilson CI; Spearman bootstrap vs Fisher z (Bonett-Wright)")
for c in ("T1","T2"):
    s=df[df["class"]==c]
    for part in ("ra","rf","g1"):
        l=s[f"llm_{part}"].to_numpy(); p=s[f"prof_{part}"].to_numpy(); d=l-p; n=len(d)
        kf=int(np.sum(np.abs(d)<=0.5)); kr=int(np.sum(np.round(np.abs(d),4)<=0.5))
        lo,hi=wilson(kr,n)
        rho=spearmanr(l,p).statistic; se=math.sqrt((1+rho**2/2)/(n-3)); z=math.atanh(rho)
        print(f"{c} {part.upper()} n={n} k_float={kf} k_round={kr} -> {kr/n:.0%} [{lo:.0%}, {hi:.0%}] | rho={rho:.2f} FisherBW [{math.tanh(z-1.96*se):.2f}, {math.tanh(z+1.96*se):.2f}] | exact zeros in |d|: {int(np.sum(np.round(d,4)==0))}")
print("\n== spread of G1 per class (for the 'narrow band' sentence)")
for c in ("T1","T2"):
    s=df[df["class"]==c]
    for r in ("prof","llm"):
        g=s[f"{r}_g1"]; print(f"{c} {r}: min={g.min():.2f} max={g.max():.2f} sd={g.std(ddof=1):.2f} IQR=[{g.quantile(.25):.2f},{g.quantile(.75):.2f}] in[8,9.5]={int(((g>=8)&(g<=9.5)).sum())}/{len(g)}")
    s2=s[s.student!="E12"] if c=="T1" else None
    if s2 is not None:
        g=s2.prof_g1; print(f"   T1 prof without E12: sd={g.std(ddof=1):.2f} min={g.min():.2f}")
print("\n== T1 sensitivity analyses with bootstrap CI (seed 2027, 10k)")
rng=np.random.default_rng(2027); B=10000
def stats(l,p):
    d=l-p; rho=spearmanr(l,p).statistic if np.std(l)>0 and np.std(p)>0 else np.nan
    return np.mean(np.abs(d)),np.mean(d),rho
def ci(l,p):
    n=len(l); b=[stats(l[i],p[i]) for i in (rng.integers(0,n,n) for _ in range(B))]
    return np.nanpercentile(np.array(b),[2.5,97.5],axis=0)
t1=df[df["class"]=="T1"]
for lab,s in [("without E8,E12,E13",t1[~t1.student.isin(["E8","E12","E13"])]),("without E12 only",t1[t1.student!="E12"])]:
    for part in ("rf","g1"):
        l=s[f"llm_{part}"].to_numpy(); p=s[f"prof_{part}"].to_numpy(); m=stats(l,p); lo,hi=ci(l,p)
        print(f"{lab} {part.upper()} n={len(l)}: MAE={m[0]:.2f} [{lo[0]:.2f},{hi[0]:.2f}] bias={m[1]:+.2f} [{lo[1]:.2f},{hi[1]:.2f}] rho={m[2]:.2f} [{lo[2]:.2f},{hi[2]:.2f}]")
print("\n== T2 RF bias: fraction of bootstrap means <= 0")
s=df[df["class"]=="T2"]; d=(s.llm_rf-s.prof_rf).to_numpy(); rng=np.random.default_rng(1)
bm=np.array([d[rng.integers(0,len(d),len(d))].mean() for _ in range(10000)]); print((bm<=1e-12).mean(), "exact-zero share", (np.abs(bm)<1e-12).mean())
print("T2 RF diffs:", np.round(np.sort(d),2))

print("\n== (5) why Wilson for proportions: percentile bootstrap vs Wilson for the k/n used in Sections 6-7 (seed 2027)")
rng=np.random.default_rng(2027)
for k,n in [(3,32),(4,28),(15,16),(11,14)]:
    x=np.r_[np.ones(k),np.zeros(n-k)]
    b=np.percentile([x[rng.integers(0,n,n)].mean() for _ in range(10000)],[2.5,97.5])
    lo,hi=wilson(k,n); print(f"{k}/{n}: bootstrap [{b[0]:.0%}, {b[1]:.0%}]  Wilson [{lo:.0%}, {hi:.0%}]")

print("\n== (6) baseline: a 'judge' that gives every student the same G1 (8.5), vs the LLM")
for c in ("T1","T2"):
    s=df[df["class"]==c]; p=s.prof_g1.to_numpy(); l=s.llm_g1.to_numpy()
    print(f"{c}: constant 8.5 MAE={np.mean(np.abs(8.5-p)):.2f} (rho undefined) | LLM MAE={np.mean(np.abs(l-p)):.2f} rho={spearmanr(l,p).statistic:.2f}")
