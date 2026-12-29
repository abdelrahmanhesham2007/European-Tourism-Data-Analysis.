"""Task 3: data preprocessing"""

import os

if '__file__' in globals():
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
import pandas as pd, numpy as np

log = []
# ---------- Airbnb ----------

# ----- 1. Airbnb: load and check -----
a = pd.read_csv('../Task1_Airbnb/Airbnb_EUR_4600.csv', dtype={'id': str})
log.append(
    f'Airbnb raw rows: {len(a)}, duplicate ids: {a.id.duplicated().sum()}, missing: {a.isna().sum()[a.isna().sum()>0].to_dict()}'
)
a = a.drop_duplicates('id')
for c in ['city', 'neighbourhood', 'room_type']:
    a[c] = a[c].str.strip()
# missing minimum stay: city median + flag

# ----- 2. Missing values -----
a['min_nights_missing'] = a.minimum_nights.isna()
a['minimum_nights'] = a.minimum_nights.fillna(a.groupby('city').minimum_nights.transform('median'))
a['long_stay'] = a.minimum_nights > 30
# outliers: flagged (IQR inside each city), not deleted

# ----- 3. Outliers (IQR inside each city) -----
g = a.groupby('city').price
q1, q3 = g.transform('quantile', 0.25), g.transform('quantile', 0.75)
a['price_outlier'] = (a.price > q3 + 1.5 * (q3 - q1)) | (a.price < q1 - 1.5 * (q3 - q1))
a['log_price'] = np.log(a.price)
log.append(
    f'Price outliers flagged: {a.price_outlier.sum()}, long stays (>30 nights): {a.long_stay.sum()}'
)
a.to_csv('data_clean/airbnb_clean.csv', index=False)
# reduction + integration: one row per city

# ----- 4. Reduction and integration: one row per city -----
city = (
    a.groupby('city')
    .agg(
        listings=('id', 'size'),
        median_price=('price', 'median'),
        mean_price=('price', 'mean'),
        entire_home_share=('room_type', lambda s: (s == 'Entire home/apt').mean()),
    )
    .reset_index()
)
city = city.merge(
    a[a.room_type == 'Entire home/apt']
    .groupby('city')
    .price.median()
    .rename('median_entire')
    .reset_index(),
    on='city',
)
w = pd.read_csv('which_city_scores_2025.csv')
city = city.merge(w[['city', 'city_score', 'responses', 'nuts2']], on='city', validate='one_to_one')
log.append(f'Cities matched with Which? score: {len(city)}')
# ---------- Eurostat ----------

# ----- 5. Eurostat: filter and check -----
e = pd.read_csv('../Task2_Eurostat/output/eurostat_api_raw.csv', low_memory=False)
log.append(f'Eurostat raw rows: {len(e)}')
e = e[(e.c_resid == 'TOTAL') & (e.month != 'TOTAL') & (e.geo.str.len() == 4)]
e = e.rename(
    columns={'geo': 'region', 'TIME_PERIOD': 'year', 'OBS_VALUE': 'nights', 'OBS_FLAG': 'flag'}
)[['region', 'year', 'month', 'nights', 'flag']]
e['month'] = e.month.str[1:].astype(int)
e['country'] = e.region.str[:2]
log.append(
    f'Total-residency monthly NUTS2 rows: {len(e)}, missing nights: {e.nights.isna().sum()}, flags: {e.flag.value_counts().to_dict()}'
)
# 2020-2021 removed (COVID distortion); keep only complete region-years
e = e[e.year.between(2022, 2025)]
assert e.month.between(1, 12).all() and not e.duplicated(['region', 'year', 'month']).any()
ok = e.groupby(['region', 'year']).nights.transform('count') == 12
log.append(f'2022-2025 rows: {len(e)}, rows dropped from incomplete region-years: {(~ok).sum()}')
e = e[ok]
e.to_csv('data_clean/eurostat_monthly_clean.csv', index=False)


# transformation: seasonality measures per region-year


# ----- 6. Transformation: seasonality measures -----
def gini(x):
    x = np.sort(x)
    n = len(x)
    return (2 * np.arange(1, n + 1) - n - 1).dot(x) / (n * x.sum())


def f(s):
    v = s.sort_values('month').nights.to_numpy(float)
    return pd.Series(
        dict(
            total=v.sum(),
            cv=v.std() / v.mean(),
            gini=gini(v),
            peak_to_low=v.max() / max(v.min(), 1),
            summer_share=v[5:8].sum() / v.sum(),
            peak_month=int(v.argmax()) + 1,
        )
    )


ry = e.groupby(['region', 'year']).apply(f, include_groups=False).reset_index()
reg = (
    ry.groupby('region')
    .agg(
        years=('year', 'size'),
        total=('total', 'mean'),
        cv=('cv', 'mean'),
        gini=('gini', 'mean'),
        peak_to_low=('peak_to_low', 'median'),
        summer_share=('summer_share', 'mean'),
        peak_month=('peak_month', lambda s: int(s.mode()[0])),
    )
    .reset_index()
)

# ----- 7. European zones and final integration -----
groups = {
    'South': 'CY EL ES HR IT MT PT SI AL ME MK RS',
    'West': 'AT BE CH DE FR IE LI LU NL',
    'North': 'DK EE FI IS LT LV NO SE',
    'East': 'BG CZ HU PL RO SK',
}
reg['country'] = reg.region.str[:2]
reg['zone'] = reg.country.map({c: z for z, s in groups.items() for c in s.split()})
assert len(city) == 23 and city.city_score.notna().all()
assert reg.zone.notna().all()
reg.to_csv('data_clean/region_seasonality.csv', index=False)
city = city.merge(
    reg[['region', 'cv', 'summer_share']].rename(
        columns={'region': 'nuts2', 'cv': 'region_cv', 'summer_share': 'region_summer_share'}
    ),
    on='nuts2',
    how='left',
)
city.to_csv('data_clean/city_integrated.csv', index=False)
log.append(
    f'Regions analysed: {len(reg)}; cities with regional seasonality: {city.region_cv.notna().sum()}'
)
open('preprocessing_log.txt', 'w').write('\n'.join(log))
print('\n'.join(log))
