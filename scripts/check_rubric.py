"""Consistency check of the judge's scores against the rubric arithmetic.

Usage: python check_rubric.py <data_dir>

Recomputes (1) each document grade from its 13 criteria, applying the 6.0 cap,
(2) Delivery = QUANT x document / 10, and (3) the component grade
0.40 Hard + 0.40 Soft + 0.15 Delivery + 0.05 Self, and compares them with the
values the judge reported and with grades.csv. Differences up to 0.1 are
expected, because the tables report Hard rounded to one decimal place.
"""
import sys
from pathlib import Path
import pandas as pd

WEIGHTS = {"C1": 5, "C2": 8, "C3": 12, "C4": 10, "C5": 5, "F1": 12, "F2": 8,
           "A1": 8, "A2": 6, "A3": 6, "A4": 5, "B1": 8, "B2": 7}
TOL = 0.1 + 1e-9

d = Path(sys.argv[1])
crit = pd.read_csv(d / "llm_document_criteria.csv")
comp = pd.read_csv(d / "llm_components.csv")
grades = pd.read_csv(d / "grades.csv")
problems = 0

for _, r in crit.dropna(subset=["C1"]).iterrows():
    g = sum(w * r[c] / 2 for c, w in WEIGHTS.items()) / 10
    if r["C3"] == 0 or r["F1"] == 0:
        g = min(g, 6.0)
    if abs(round(g, 1) - r["grade"]) > TOL:
        problems += 1
        print(f"document  {r['class']} {r.student} {r.document}: recomputed {g:.2f}, reported {r.grade}")

for _, r in comp.iterrows():
    deliv = r.quant * r.document / 10
    if abs(deliv - r.delivery) > TOL:
        problems += 1
        print(f"delivery  {r['class']} {r.student} {r.part}: recomputed {deliv:.2f}, reported {r.delivery}")
    g = 0.40 * r.hard + 0.40 * r.soft + 0.15 * r.delivery + 0.05 * r.self
    if abs(g - r.grade) > TOL:
        problems += 1
        print(f"grade     {r['class']} {r.student} {r.part}: recomputed {g:.2f}, reported {r.grade}")
    row = grades[(grades["class"] == r["class"]) & (grades.student == r.student)].iloc[0]
    if abs(row[f"llm_{r.part.lower()}"] - r.grade) > 1e-9:
        problems += 1
        print(f"grades.csv {r['class']} {r.student} {r.part}: {row[f'llm_{r.part.lower()}']} vs {r.grade}")

n_doc = crit.dropna(subset=["C1"]).shape[0]
print(f"checked {n_doc} documents and {len(comp)} component rows; {problems} difference(s) above 0.1")
