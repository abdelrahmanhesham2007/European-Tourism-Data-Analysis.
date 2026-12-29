# European Tourism & Travel Trends — Data Analysis

A reproducible university team data-analysis project studying **Airbnb accommodation prices, visitor satisfaction, and regional tourism seasonality across Europe**.

**Research questions**

1. Do European cities with higher Airbnb listing prices also receive higher visitor-satisfaction scores?
2. Do European regions differ in how strongly tourism activity changes across seasons?

## Key results

| Analysis | Finding |
| --- | --- |
| Airbnb sample | 4,600 listings; 23 cities; 200 listings per city |
| Price vs. visitor satisfaction | Spearman's ρ = −0.070; p = 0.750 (23 cities): no statistically significant association detected |
| Regional tourism seasonality | Kruskal–Wallis H = 29.91; p ≈ 1.44 × 10⁻⁶ (274 regions): variation across geographic groups |

The association result does **not** prove that price has no relationship with satisfaction. The analyses are observational, and causal conclusions are not supported.

## Visualizations

![Median Airbnb prices in the 23 selected cities](Task4_Visualization/figures/fig1_price_by_city.png)

![Airbnb price vs. visitor satisfaction](Task4_Visualization/figures/fig3_price_vs_rank.png)

![Monthly seasonality profile across four European zones](Task4_Visualization/figures/fig5_monthly_profile.png)

Additional plots, including distribution boxplots, regional comparisons, and feature-selection results, are in [`Task4_Visualization/figures/`](Task4_Visualization/figures/).

## Project layout

| Folder | Purpose |
| --- | --- |
| `Task1_Airbnb/` | Airbnb CSV sample, collection evidence, and sampling notebook |
| `Task2_Eurostat/` | Eurostat collection code, notebook, and monthly tourism export |
| `Task3_Preprocessing/` | Cleaning, city-level integration, transformation, and feature selection |
| `Task4_Visualization/` | Exploratory plots and visualization code |
| `Task5_Analysis_Documentation/` | Hypothesis testing and saved results |
| `RUN_ALL.ipynb` | Notebook for working through the analysis pipeline |

## How to run

Requires Python 3.10+.

```bash
pip install -r requirements.txt
python Task3_Preprocessing/04_feature_selection.py
python Task4_Visualization/02_visualization.py
python Task5_Analysis_Documentation/03_statistics.py
```

The commands above use the **included processed data**. To reproduce preprocessing from the original Eurostat API response, first download the raw Eurostat file as explained below. To reproduce the Airbnb sampling step, obtain the original source CSVs and pack them into `Task1_Airbnb/Raw_Airbnb.zip`, as referenced in the notebook.

### Data collection and reproducibility

- **Airbnb:** 23 publicly available city-level listings CSVs from [Inside Airbnb](https://insideairbnb.com/get-the-data/), September 16–28, 2026. The sampled file has 4,600 listings selected using city-stratified random sampling, with 200 priced listings per city and `random_state=42`. Source URLs and snapshot dates appear in [`Sources_and_checks.csv`](Task1_Airbnb/Sources_and_checks.csv). This was a **direct CSV download**, not original web scraping by the student team.
- **Eurostat:** [Nights spent at tourist accommodation establishments by month and NUTS 2 region](https://ec.europa.eu/eurostat/databrowser/view/tour_occ_nin2m/default/table), dataset `tour_occ_nin2m`. The API retrieval script is [`collect_eurostat.py`](Task2_Eurostat/collect_eurostat.py). The released dataset covers months in 2020–2025; seasonality comparisons focus on 2022–2025.
- **Visitor satisfaction:** [Which? European city-break survey](https://www.which.co.uk/), 2025. City score data were matched by city in the project and should be interpreted as survey-based assessments rather than a universal index. Credit the original publisher when reusing the values.

**Large raw archives are intentionally excluded** to keep this portfolio repository manageable. In particular, the exact raw Eurostat API CSV used for preprocessing and the original 23 Airbnb CSVs are not tracked here. The processed files and visualizations allow later analysis steps to run immediately. To fully reproduce the *collection-to-preprocessing pipeline*, obtain the original archives from their documented sources and place the Eurostat API response at `Task2_Eurostat/output/eurostat_api_raw.csv` and the original Airbnb ZIP at `Task1_Airbnb/Raw_Airbnb.zip`.

## Data handling

- Excluded missing `price` listings **before sampling** to ensure prices are present in the 4,600 selected listings.
- Used an equal number of listings for each selected city for *city-by-city comparisons*, not a proportional representation of the overall Airbnb market.
- Performed missingness and duplicate checks. Later preprocessing imputes missing minimum-night values by city median and **flags**, rather than deletes, potential price outliers.
- For cross-city comparisons, median nightly listing price is used to reduce sensitivity to large outliers.

## Limitations

- Airbnb advertised prices are not confirmed transaction prices and represent September 2026 snapshots.
- Visitor satisfaction scores refer to a different period (2025), and comparisons involve only 23 selected cities.
- Regional tourism nights are accommodation statistics, not specifically Airbnb booking activity.
- Some city datasets cover wider municipal areas; city boundaries and survey-city definitions may not align exactly.
- Equal-allocation sampling is useful for *city comparison* but not for estimating a Europe-wide average price.

## Tools

Python, pandas, NumPy, SciPy, matplotlib, scikit-learn, and Jupyter.

## Team contributions

This is a **collaborative university project**. Responsibilities were divided as follows:

- **Abdelrahman:** Airbnb data collection and sampling (Task 1).
- **Sama:** Eurostat data collection (Task 2).
- **Areej:** Data preprocessing (Task 3).
- **Ahmed:** Exploratory data analysis and visualizations (Task 4).
- **Adham:** Statistical analysis and documentation (Task 5).

The repository presents the shared project and does not claim that any one member personally completed every stage.

## Attribution

- [Inside Airbnb](https://insideairbnb.com/) — third-party Airbnb data collection and documentation. See its [data license and assumptions](https://insideairbnb.com/data-assumptions/).
- [Eurostat](https://ec.europa.eu/eurostat/) — tourism accommodation statistics; consult the [Eurostat reuse policy](https://ec.europa.eu/eurostat/about-us/policies/copyright).
- [Which?](https://www.which.co.uk/) — original 2025 European city-break visitor survey.

Please follow each provider's data-reuse conditions and cite the underlying source when using the data.
