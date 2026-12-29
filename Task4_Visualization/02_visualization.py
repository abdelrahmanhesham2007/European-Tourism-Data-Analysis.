"""Task 4: exploratory analysis and visualization"""

import os

if '__file__' in globals():
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
import pandas as pd, numpy as np, matplotlib
import matplotlib.pyplot as plt
from scipy import stats

# ----- Load clean data -----
a = pd.read_csv('../Task3_Preprocessing/data_clean/airbnb_clean.csv')
c = pd.read_csv('../Task3_Preprocessing/data_clean/city_integrated.csv')
r = pd.read_csv('../Task3_Preprocessing/data_clean/region_seasonality.csv')
m = pd.read_csv('../Task3_Preprocessing/data_clean/eurostat_monthly_clean.csv')


def save(n):
    plt.tight_layout()
    plt.savefig(f'figures/{n}.png', dpi=160)
    plt.show()
    plt.close()


# ----- Figures 1-3: prices and satisfaction (Q1) -----
o = c.sort_values('median_price')
plt.figure(figsize=(9, 5))
plt.barh(o.city, o.median_price, color='#2a6f97')
plt.xlabel('Median nightly price (EUR)')
plt.title('Median Airbnb price by city')
save('fig1_price_by_city')
plt.figure(figsize=(9, 5))
order = o.city.tolist()
plt.boxplot([a[a.city == x].price for x in order], tick_labels=order)
plt.yscale('log')
plt.xticks(rotation=60)
plt.ylabel('EUR (log scale)')
plt.title('Price distribution by city')
save('fig2_price_distribution')
plt.figure(figsize=(9, 5.5))
plt.scatter(c.median_price, c.city_score, color='#2a6f97')
offsets = {
    'Vienna': (-5, 5),
    'Valencia': (5, 5),
    'Rome': (-5, 5),
    'Florence': (5, 5),
    'Amsterdam': (-5, 5),
}
for _, x in c.iterrows():
    dx, dy = offsets.get(x.city, (4, 4))
    plt.annotate(
        x.city,
        (x.median_price, x.city_score),
        fontsize=8,
        xytext=(dx, dy),
        textcoords='offset points',
        ha='right' if dx < 0 else 'left',
    )
plt.margins(x=0.06, y=0.09)
plt.xlabel('Median price (EUR)')
plt.ylabel('Which? city score (%)')
plt.title('Price vs visitor satisfaction score')
save('fig3_price_vs_rank')

# ----- Figures 4-6: seasonality (Q3) -----
z = ['South', 'West', 'North', 'East']
plt.figure(figsize=(8, 5))
plt.boxplot([r[r.zone == x].cv for x in z], tick_labels=z)
plt.ylabel('Seasonality (coefficient of variation)')
plt.title('Regional seasonality by zone, 2022-2025')
save('fig4_seasonality_by_zone')
x = m.merge(r[['region', 'zone']]).groupby(['zone', 'year', 'month']).nights.sum()
share = x / x.groupby(level=[0, 1]).transform('sum') * 100
s = share.groupby(level=[0, 2]).mean()
plt.figure(figsize=(9, 5))
for k in z:
    plt.plot(range(1, 13), s[k], marker='o', label=k)
plt.xticks(
    range(1, 13),
    ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
)
plt.ylabel('% of annual nights')
plt.title('Monthly profile by zone')
plt.legend()
save('fig5_monthly_profile')
t = pd.concat([r.nlargest(10, 'cv'), r.nsmallest(10, 'cv')]).sort_values('cv')
region_names = {
    'RO22': 'South-East, Romania',
    'BG34': 'Yugoiztochen, Bulgaria',
    'ITF6': 'Calabria, Italy',
    'HR03': 'Adriatic Croatia',
    'BG33': 'Severoiztochen, Bulgaria',
    'AL01': 'North Albania',
    'EL62': 'Ionian Islands, Greece',
    'EL41': 'North Aegean, Greece',
    'FRM0': 'Corsica, France',
    'EL51': 'East Macedonia & Thrace, Greece',
    'DEA5': 'Arnsberg, Germany',
    'PL91': 'Warsaw Capital, Poland',
    'BG41': 'Yugozapaden, Bulgaria',
    'FRY4': 'La Réunion, France',
    'BE10': 'Brussels, Belgium',
    'FR10': 'Paris region, France',
    'RO32': 'Bucharest-Ilfov, Romania',
    'ES30': 'Madrid, Spain',
    'FRY3': 'French Guiana, France',
    'ES70': 'Canary Islands, Spain',
}
plt.figure(figsize=(9.5, 6))
plt.barh(
    t.region.map(region_names),
    t.cv,
    color=['#c1121f' if v > r.cv.median() else '#2a6f97' for v in t.cv],
)
plt.xlabel('CV')
plt.title('10 most and 10 least seasonal NUTS 2 regions')
save('fig6_extreme_regions')
