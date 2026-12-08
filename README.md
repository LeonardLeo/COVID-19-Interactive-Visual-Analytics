# COVID-19 Interactive Visual Analytics

A reported zero and a missing observation mean different things. This dashboard examines the geographical distribution of reported cases, deaths and policy measures alongside the completeness of the records used to compare countries.

The historical snapshot spans 1 March to 20 May 2020, with 14,013 country-day records across 173 country codes.

![Historical COVID-19 dashboard with geographical, temporal and reporting coverage views](docs/screenshots/desktop.jpg)

[Regional policy comparison](docs/screenshots/filter.jpg) | [Mobile view](docs/screenshots/mobile.jpg)

## Explore the data

Choose an indicator, date and geographical region to display its reported values on the map. Compare selected countries over time and inspect the underlying country observations. The reporting coverage chart separates reported values, missing values and country-day rows absent from the snapshot.

The [local application](portfolio_app/README.md) runs with Python, Dash and Plotly. From the repository root:

```bash
cd portfolio_app
python -m pip install -r requirements.txt
python -m unittest -v test_app
python app.py
```

Open http://127.0.0.1:8050.

For extended time-series analysis, see the companion [COVID-19 Policy and Outcomes Dashboard](https://github.com/LeonardLeo/COVID-19-Policy-and-Outcomes-Dashboard).

## Reporting completeness

All 173 country codes have a row on each of the 81 dates in this snapshot. Confirmed-case values are missing in 2,103 of those rows; 29 rows contain a reported zero. On 1 March, 66 countries reported confirmed-case values, rising to 171 by 20 May. Daily coverage ranges from 42 to 171 countries. The completeness chart makes these differences visible before interpreting the map or country trends.

The [application validation](https://github.com/LeonardLeo/COVID-19-Interactive-Visual-Analytics/actions/runs/47975148696) checks all five indicators, the coverage reconciliation, missing and absent observations, local map rendering, filters and the packaged application at desktop and mobile widths.

## Data source

The historical data comes from the Oxford COVID-19 Government Response Tracker. The source contains reported cumulative cases and deaths, policy measures and missing observations. The application preserves missing values and does not treat descriptive differences between countries as evidence of causal policy effectiveness.
