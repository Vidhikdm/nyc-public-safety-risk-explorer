# NYC Public Safety Risk Explorer

Course project for CS-GY 6513 Big Data (NYU Tandon, Fall 2026).
Team: Vidhi Kadam (vrk3385) and Shruti Vaghasia (sv3454).

The project forecasts the number of police complaints reported per week in each grid cell of New York City (about 500 m by 500 m), broken down by offense group and by the recorded sex and age group of the victim. The forecasts are shown on an interactive map with a week selector and an offense filter. Victim sex and age group are shown at borough level only, to protect privacy.

A forecast describes how many complaints are likely to be **reported**. It is not a measure of danger, it does not predict crimes, and it is not intended to direct policing or to advise people which areas to avoid.

## Interactive map

Live map: [https://vidhikdm.github.io/nyc-public-safety-risk-explorer/outputs/demo_map.html](https://vidhikdm.github.io/nyc-public-safety-risk-explorer/outputs/demo_map.html)

![Map of forecast complaints per cell, week of 2026-09-21](outputs/figures/map_screenshot.png)

The map is a single HTML file (outputs/demo_map.html). To use it locally, download that file and open it in a browser; an internet connection is needed for the street map. Pick a week and an offense group. Grid cells show forecasts for all victims only, and the default option leaves out sexual offenses. Victim sex, victim age group (one filter at a time) and sexual offenses are shown at borough level only. A cell or borough appears only if at least 5 complaints were reported for that selection in the 52 weeks before the selected week, and weekly reported counts below 5 are displayed as "fewer than 5".

## Data

Only public data from NYC Open Data is used. Raw data is not stored in this repository.

| Dataset | Content | Rows used |
|---|---|---|
| [NYPD Complaint Data Historic](https://data.cityofnewyork.us/d/qgea-i56i) (qgea-i56i) | complaints 2016 to 2025 | 4,961,133 |
| [NYPD Complaint Data Year To Date](https://data.cityofnewyork.us/d/5uac-w243) (5uac-w243) | complaints 2026, up to 2026-09-30 | 427,038 |
| [311 Service Requests](https://data.cityofnewyork.us/d/erm2-nwe9) (erm2-nwe9) | street light conditions, street noise, abandoned vehicles, 2020 to 2026 | 1,812,569 after cleaning |

After cleaning, 5,382,990 complaints remain. The suspect attributes and the victim's race are not loaded and are never used by the model.

## Method

1. **Collection** (notebook 1): weekly API requests, row counts checked against the portal.
2. **Cleaning and exploration** (notebook 2): typed columns, validity rules, grid cell, week, offense group, sex group and age bucket; Parquet output.
3. **Forecasting table** (notebook 3): the 800 busiest cells, one row per cell, segment and week with zero filling, lag features, 311 features, calendar features and two baselines.
4. **Model and evaluation** (notebook 4): gradient-boosted trees (Spark ML), settings chosen on 2025, one evaluation on 2026, breakdowns by group, top-k hit rate, largest errors, feature importance.
5. **Map** (notebook 5): one self-contained HTML file.

The split is chronological: training weeks up to 2024 (model fitted from 2022), validation 2025, test 2026-01-01 to the week of 2026-09-21.

## Results (test period, 2026)

| Forecast | MAE | RMSE |
|---|---|---|
| Seasonal baseline (same week, previous two years) | 0.3713 | 0.8269 |
| Last-4-weeks baseline | 0.3370 | 0.6740 |
| Gradient-boosted model | 0.3438 | 0.6380 |

The model has the lowest RMSE, and it finds the busiest cells better than both baselines. Its MAE is 2.0% higher than that of the last-4-weeks baseline, and it over-predicts the total by 4.7%. The full results are in `outputs/metrics.json` and in notebook 4. The report discusses them in detail.

## Repository

```
config.py                 folders, dataset ids, grid size, date ranges
notebooks/                five notebooks, executed, with outputs
outputs/demo_map.html     interactive map (open in a browser)
outputs/metrics.json      all figures used in the report
outputs/figures/          saved plots
report/                    final project report and presentation
requirements.txt
```

## Reproduction

The notebooks were run on Google Colab (2 CPU cores, 12 GB memory, Spark 4.0.5, local mode).

1. Upload the project folder to Colab or Google Drive and open the notebooks in the order listed under Method.
2. Run every cell. Notebook 1 downloads the data (about 1 GB of csv files); the following notebooks read from the folders defined in `config.py`.
3. Notebook 4 takes about 30 minutes on this machine. The other notebooks take a few minutes each.
4. Open `outputs/demo_map.html` in a browser. The map loads the Leaflet library and the base map from the internet.
