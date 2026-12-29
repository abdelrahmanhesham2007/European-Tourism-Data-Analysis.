"""Task 3: feature selection"""

import os

if '__file__' in globals():
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
import pandas as pd, matplotlib.pyplot as plt
from sklearn.linear_model import Ridge
from sklearn.model_selection import cross_val_score, KFold
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import make_pipeline

a = pd.read_csv('data_clean/airbnb_clean.csv')

# ----- 1. Candidate features -----
cand = [
    'city',
    'room_type',
    'neighbourhood',
    'minimum_nights',
    'long_stay',
]  # no price-derived columns (leakage)
cv = KFold(5, shuffle=True, random_state=42)


# ----- 2. Cross-validated score -----
def score(cols):
    num = [c for c in cols if c == 'minimum_nights']
    cat = [c for c in cols if c not in num]
    enc = ColumnTransformer(
        [('cat', OneHotEncoder(handle_unknown='ignore'), cat), ('num', 'passthrough', num)]
    )
    return cross_val_score(
        make_pipeline(enc, Ridge(alpha=1)), a[cols], a.log_price, cv=cv, scoring='r2'
    ).mean()


# forward selection: add the feature that improves cross-validated R2 the most

# ----- 3. Forward selection -----
chosen, rows = [], []
best = 0
while len(chosen) < len(cand):
    r, f = max((score(chosen + [f]), f) for f in cand if f not in chosen)
    rows.append((f, round(r, 3), round(r - best, 3), r - best > 0.005))
    chosen.append(f)
    best = r
t = pd.DataFrame(rows, columns=['feature', 'cv_r2', 'gain', 'selected'])
t.to_csv('data_clean/feature_selection.csv', index=False)
print(t.to_string(index=False))

# ----- 4. Plot -----
plt.figure(figsize=(8, 4.5))
plt.bar(t.feature, t.cv_r2, color=['#2a6f97' if s else '#bbbbbb' for s in t.selected])
plt.ylabel('Cross-validated R²')
plt.title('Forward feature selection (target: log price)')
plt.tight_layout()
plt.savefig('../Task4_Visualization/figures/fig7_feature_selection.png', dpi=160)
plt.show()
plt.close()
