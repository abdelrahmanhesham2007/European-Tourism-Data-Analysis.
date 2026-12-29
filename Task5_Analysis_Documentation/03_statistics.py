"""Task 5: statistical analysis"""

import os

if '__file__' in globals():
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
import pandas as pd, numpy as np, matplotlib
import matplotlib.pyplot as plt
from scipy import stats

c = pd.read_csv('../Task3_Preprocessing/data_clean/city_integrated.csv')
r = pd.read_csv('../Task3_Preprocessing/data_clean/region_seasonality.csv')
z = ['South', 'West', 'North', 'East']

# ----- Q1: Spearman correlation and bootstrap interval -----
out = []
for col in ['median_price', 'mean_price', 'median_entire']:
    rho, p = stats.spearmanr(c[col], c.city_score)
    out.append(f'Q1 Spearman {col} vs satisfaction: rho={rho:.3f}, p={p:.3f}, n={len(c)}')
# bootstrap CI
rng = np.random.default_rng(42)
b = []
for _ in range(10000):
    i = rng.integers(0, len(c), len(c))
    b.append(stats.spearmanr(c.median_price.values[i], c.city_score.values[i])[0])
out.append(f'Q1 95% bootstrap CI: {np.nanpercentile(b,2.5):.3f} to {np.nanpercentile(b,97.5):.3f}')

# ----- Q3: Kruskal-Wallis, pairwise tests and robustness -----
groups = [r[r.zone == k].cv for k in z]
H, p = stats.kruskal(*groups)
out.append(f'Q3 Kruskal-Wallis: H={H:.2f}, p={p:.3g}, epsilon2={(H-3)/(len(r)-4):.3f}, n={len(r)}')
pairs = [(i, j) for i in range(4) for j in range(i + 1, 4)]
for i, j in pairs:
    pv = stats.mannwhitneyu(groups[i], groups[j]).pvalue * len(pairs)
    out.append(f'  {z[i]} vs {z[j]}: Bonferroni p={min(pv,1):.3g}')
H2, p2 = stats.kruskal(*[r[r.zone == k].gini for k in z])
out.append(f'Q3 robustness (Gini): H={H2:.2f}, p={p2:.3g}')
out.append(
    r.groupby('zone')
    .agg(n=('cv', 'size'), median_cv=('cv', 'median'), median_summer=('summer_share', 'median'))
    .round(3)
    .to_string()
)
out.append(
    'Most seasonal:\n'
    + r.nlargest(5, 'cv')[['region', 'cv', 'summer_share', 'peak_month']]
    .round(3)
    .to_string(index=False)
)
out.append(
    'Least seasonal:\n'
    + r.nsmallest(5, 'cv')[['region', 'cv', 'summer_share', 'peak_month']]
    .round(3)
    .to_string(index=False)
)
out.append(c[['city', 'median_price', 'city_score', 'region_cv']].round(2).to_string(index=False))
# Repeat Q3 using only regions with all four complete years.
full = r[r.years == 4]
h4, p4 = stats.kruskal(*[full[full.zone == k].cv for k in z])
out.append(f'Q3 complete coverage: n={len(full)}, H={h4:.2f}, p={p4:.3g}')
open('results/statistics.txt', 'w').write('\n'.join(out))
print('\n'.join(out))
