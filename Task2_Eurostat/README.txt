CSCI322 - Tourism & Travel Trends
TASK 2: DATA COLLECTION (EUROSTAT)

WHAT THIS PACKAGE DOES
- Downloads the official Eurostat dataset tour_occ_nin2m.
- Selects monthly tourism nights for NUTS 2 regions.
- Keeps reference years 2020-2025.
- Keeps total country of residence (residents + non-residents), number of nights,
  and the dataset's accommodation scope.
- Exports the collected observations to output/eurostat_tourism_monthly.csv.
- Writes output/collection_summary.txt as collection evidence.

OFFICIAL SOURCE
Eurostat Data Browser:
https://ec.europa.eu/eurostat/databrowser/view/tour_occ_nin2m/default/table

Dataset code: tour_occ_nin2m
Title: Nights spent at tourist accommodation establishments by month and NUTS 2 region
Coverage: from 2020 onwards (latest available reference year depends on Eurostat release)
Eurostat API access: the script fetches the live source when run.

HOW TO RUN (WINDOWS)
1. Extract this ZIP file.
2. Install Python 3.10+ if it is not already installed.
3. Open Command Prompt in the extracted folder.
4. Run:
       py -m pip install -r requirements.txt
5. Then run:
       py collect_eurostat.py
6. Open the output folder. It will contain:
       eurostat_tourism_monthly.csv
       collection_summary.txt

HOW TO RUN IN GOOGLE COLAB
1. Upload collect_eurostat.py or paste its contents into a notebook cell.
2. In the first cell run:
       !pip install pandas
3. Paste the script into the next cell and run it.
4. Download the CSV from the output folder.

OUTPUT FIELDS
region_code, year, month_code, nights_spent, country_code
(total residents and non-residents, number of nights, NUTS 2)

SAMPLING
A census of all available records meeting the stated filters is intended; no random
sample is drawn. The final record count and number of regions are written to the
collection summary after download. Confirm that the CSV has at least 1,000 rows
before claiming that the rubric size threshold has been met.

IMPORTANT SCOPE NOTE
This dataset measures nights spent at tourist accommodation establishments
covered by Eurostat accommodation statistics. It is not a complete count of all
tourism stays and is not Airbnb-specific. It is suitable as a regional tourism
activity indicator for the seasonality research question.

HANDOFF TO TASK 3
Pass the CSV and collection_summary.txt to the preprocessing teammate.
Do not impute missing values, remove outliers, rename region labels, or calculate
seasonality indices in Task 2. Those decisions belong to later project stages.
Keep an untouched copy of the exported CSV as the raw collection file.

IF THE SCRIPT FAILS
- Check internet connection.
- Run: py -m pip install --upgrade pandas
- Re-run the script.
- If the dataset schema has changed, inspect the printed columns and update the
  script only after checking the current Eurostat dimension names.
