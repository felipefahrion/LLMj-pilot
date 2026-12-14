"""Section 7 (Q3): list LLM-instructor divergences per report and count them.
Usage: python3 -I divergences.py grades.csv
Excludes T1 E10 (no artifacts) and T2 E1 (dropout, instructor gave 0), as in Section 6.
Proportions with Wilson 95% CIs."""
import sys, math
import pandas as pd

def wilson(k, n, z=1.959964):
    p = k / n; den = 1 + z*z/n
    c = (p + z*z/(2*n)) / den
    h = z * math.sqrt(p*(1-p)/n + z*z/(4*n*n)) / den
    return c - h, c + h

d = pd.read_csv(sys.argv[1])
d = d[~d.note.fillna('').str.contains('excluded|zero')]
rows = []
for _, r in d.iterrows():
    for p in ['ra', 'rf']:
        rows.append(dict(cls=r['class'], student=r.student, level=r.level, part=p.upper(),
                         llm=r['llm_'+p], prof=r['prof_'+p],
                         diff=round(r['llm_'+p]-r['prof_'+p], 2), note=r.note))
x = pd.DataFrame(rows); x['abs'] = x['diff'].abs()
for t in [0.5, 0.8, 1.0]:
    print(f'|diff| >= {t}')
    for c, g in x.groupby('cls'):
        k = int((g['abs'] >= t - 1e-9).sum()); n = len(g); lo, hi = wilson(k, n)
        up = int(((g['diff'] >= t - 1e-9)).sum())
        print(f'  {c}: {k}/{n} reports = {k/n:.0%} [{lo:.0%}, {hi:.0%}]; LLM higher in {up}, lower in {k-up}')
sel = x[x['abs'] >= 0.8 - 1e-9].sort_values(['cls', 'abs'], ascending=[True, False])
print(sel.drop(columns='abs').to_string(index=False))
sel.drop(columns='abs').to_csv(sys.argv[1].replace('grades.csv', 'divergences.csv'), index=False)

# --- Ranking check for Section 7: Class 2 G1 Spearman with and without the two RF cases
# graded 7.0 by the instructor (E9, E12), and SD of G1 per rater. Percentile bootstrap, 10k, seed 2027.
import numpy as np
def spearman(a, b):
    return pd.Series(a).rank().corr(pd.Series(b).rank())
def boot(f, a, b, seed=2027, B=10000):
    rng = np.random.default_rng(seed); n = len(a); out = []
    for _ in range(B):
        i = rng.integers(0, n, n)
        if len(set(a[i])) > 1 and len(set(b[i])) > 1:
            out.append(f(a[i], b[i]))
    return np.percentile(out, 2.5), np.percentile(out, 97.5)
for r in ['llm', 'prof']:
    d[r+'_g1'] = 0.25*d[r+'_ra'] + 0.75*d[r+'_rf']
t2 = d[d['class'] == 'T2']
for lab, g in [('T2 all', t2), ('T2 without E9,E12', t2[~t2.student.isin(['E9', 'E12'])])]:
    a, b = g.llm_g1.values, g.prof_g1.values
    lo, hi = boot(spearman, a, b)
    print(f'{lab} G1 n={len(g)} rho={spearman(a, b):.2f} [{lo:.2f}, {hi:.2f}]')
for c, g in d.groupby('class'):
    a, b = g.llm_g1.values, g.prof_g1.values
    lo, hi = boot(lambda x, y: x.std(ddof=1)/y.std(ddof=1), a, b)
    print(f'{c} G1 SD llm={a.std(ddof=1):.2f} prof={b.std(ddof=1):.2f} ratio={a.std(ddof=1)/b.std(ddof=1):.2f} [{lo:.2f}, {hi:.2f}]')
