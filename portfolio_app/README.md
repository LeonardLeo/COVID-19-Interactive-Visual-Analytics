# Historical COVID-19 visual analytics

Explore the historical OxCGRT snapshot with a country map, time series, reporting coverage and a sortable observation table. The source contains 14,013 country-day records across 173 country codes between 1 March and 20 May 2020.

## Run

From this directory, install the dependencies and start the local application:

```bash
python -m pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:8050. Geographical assets are bundled locally; no map-service credentials are required.

## Reporting coverage

The coverage chart uses the number of distinct country codes in the selected region across the snapshot as its denominator on every day. It distinguishes a reported value (including zero), a row with a missing value and an absent country-day row. These counts reconcile to the denominator. The snapshot map shows only reported values; its coverage counter refers to rows present on the selected date, rather than the full-period denominator.

Cases and deaths are cumulative reported counts. The policy indicators are ordinal scores or a composite index. Missing values are not imputed. Regional mappings that are ambiguous or unavailable remain visible as separate categories.

## Validate and package

```bash
python -m unittest -v test_app
```

From the repository root, run `python portfolio_app/package_app.py` to assemble the distribution. The browser check exercises the extracted package, with external browser requests blocked. The source is the [Oxford COVID-19 Government Response Tracker](https://www.bsg.ox.ac.uk/research/covid-19-government-response-tracker); consult its applicable data terms before redistribution. These historical comparisons do not establish causal policy effectiveness.
