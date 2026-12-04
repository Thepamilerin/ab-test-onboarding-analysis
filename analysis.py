"""Reproduce the headline results: python analysis.py path/to/cookie_cats.csv"""
import sys
import numpy as np
import pandas as pd
from scipy import stats

df = pd.read_csv(sys.argv[1] if len(sys.argv) > 1 else "cookie_cats.csv")
assert df.userid.is_unique
n = df.version.value_counts()
a, b = n["gate_30"], n["gate_40"]
chi = stats.chisquare([a, b])
print(f"users {len(df)}  gate_30 {a}  gate_40 {b}")
print(f"SRM chi2 {chi.statistic:.2f}  p {chi.pvalue:.4f}")

def compare(d, metric):
    g = d.groupby("version")[metric].agg(["sum", "count"])
    (x1, n1), (x2, n2) = g.loc["gate_30"], g.loc["gate_40"]
    p1, p2, p = x1 / n1, x2 / n2, (x1 + x2) / (n1 + n2)
    z = (p1 - p2) / np.sqrt(p * (1 - p) * (1 / n1 + 1 / n2))
    se = np.sqrt(p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2)
    print(f"{metric}: gate_30 {p1:.4%}  gate_40 {p2:.4%}  diff {100*(p1-p2):.2f}pp "
          f"(95% CI {100*(p1-p2-1.96*se):.2f} to {100*(p1-p2+1.96*se):.2f})  z {z:.2f}  p {2*stats.norm.sf(abs(z)):.4f}")
    rng = np.random.default_rng(42)
    s1 = rng.beta(1 + x1, 1 + n1 - x1, 100_000)
    s2 = rng.beta(1 + x2, 1 + n2 - x2, 100_000)
    print(f"  P(gate_30 > gate_40) {np.mean(s1 > s2):.3f}")

for m in ["retention_1", "retention_7"]:
    compare(df, m)

print("\nGuardrail: game rounds")
g = df.groupby("version").sum_gamerounds
print(g.agg(["mean", "median", "max"]))
u = stats.mannwhitneyu(df[df.version == "gate_30"].sum_gamerounds, df[df.version == "gate_40"].sum_gamerounds)
print(f"Mann-Whitney p {u.pvalue:.4f}")

print("\nExploratory only: rounds are measured after assignment")
seg = pd.cut(df.sum_gamerounds, [-1, 4, 49, 500, np.inf], labels=["<5", "5-49", "50-500", ">500"])
for k, d in df.groupby(seg, observed=True):
    print(f"\nrounds {k} (n={len(d)})"); compare(d, "retention_7")
