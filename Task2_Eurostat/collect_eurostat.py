"""CSCI322 - Task 2: collect monthly nights spent, NUTS 2 regions, 2020-2025 (Eurostat tour_occ_nin2m).
Run:  python collect_eurostat.py                      (downloads from the Eurostat API)
      python collect_eurostat.py eurostat_nights.csv  (uses an already downloaded API file)
"""
import sys
from pathlib import Path
import pandas as pd

URL = "https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/tour_occ_nin2m?format=SDMX-CSV"
df = pd.read_csv(sys.argv[1] if len(sys.argv) > 1 else URL, low_memory=False)

df = df[(df.unit == "NR") & (df.c_resid == "TOTAL") & (df.nace_r2 == "I551-I553")
        & df.month.str.fullmatch(r"M\d\d") & df.geo.str.fullmatch(r"[A-Z]{2}[A-Z0-9]{2}")
        & df.TIME_PERIOD.between(2020, 2025)]

out = df.rename(columns={"geo": "region_code", "TIME_PERIOD": "year",
                         "month": "month_code", "OBS_VALUE": "nights_spent"})
out = out[["region_code", "year", "month_code", "nights_spent"]].sort_values(["region_code", "year", "month_code"])
out["country_code"] = out.region_code.str[:2]

Path("output").mkdir(exist_ok=True)
out.to_csv("output/eurostat_tourism_monthly.csv", index=False)
summary = (f"dataset: tour_occ_nin2m\nsource_last_update: {df['LAST UPDATE'].max()}\n"
           f"records: {len(out)}\nregions: {out.region_code.nunique()}\ncountries: {out.country_code.nunique()}\n"
           f"years: {out.year.min()}-{out.year.max()}\nmissing_values: {out.nights_spent.isna().sum()}\n"
           f"duplicates: {out.duplicated(['region_code','year','month_code']).sum()}\n")
Path("output/collection_summary.txt").write_text(summary)
print(summary)
