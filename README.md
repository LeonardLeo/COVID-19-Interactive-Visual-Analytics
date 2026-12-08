# COVID-19 Interactive Visual Analytics

A reported zero and a missing observation mean different things. This dashboard examines the geographical distribution of reported cases, deaths and policy measures alongside the completeness of the records used to compare countries.

The historical snapshot spans 1 March to 20 May 2020, with 14,013 country-day records across 173 country codes.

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

## Data source

The historical data comes from the Oxford COVID-19 Government Response Tracker. The source contains reported cumulative cases and deaths, policy measures and missing observations. The application preserves missing values and does not treat descriptive differences between countries as evidence of causal policy effectiveness.
