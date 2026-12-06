# COVID-19 Analysis and Dashboard – Coursework 2

An interactive visual analytics project from the MSc Applied Data Science programme at the University of Buckingham (2024). It builds on the first COVID-19 exploration assignment by introducing geographical visualisation, policy indicators and a Dash application.

## Original application

The [dashboard source](python_files/Dashboard/nav1.py) uses Dash, Plotly, Bootstrap components and Dash AG Grid. Its controls select the data indicator, policy, map projection, geographical scope and colour scheme. Supporting analysis generates line graphs, geographical maps and policy views.

![Original dashboard filtered by geographical scope](img/visualizations/Default%20Parameter%20Filtered%20by%20Scope.jpeg)

## Maintained application package

[COVID-19 Policy and Outcomes Dashboard](portfolio_app/README.md) is the independently runnable version of this coursework. It reads the original CSV directly, bundles its map topology for offline use, and excludes cached Python objects, credentials and coursework submission files. The [verified package and browser screenshots](https://github.com/LeonardLeo/Data-Exploration-and-Visualization-Coursework-2/actions/runs/47703238513/artifacts/16010097248) are available as a separate workflow download. The original dashboard source and assessment material remain unchanged.

## Data and implementation

- `dataset/OxCGRT_summary20200520.csv`: supplied historical country-level government-response data.
- `dataset/country-and-continent.csv`: geographical lookup.
- `python_files/coursework_solution.py`: original preprocessing and chart construction.
- `python_files/Dashboard/`: dashboard source and supporting pages.
- `python_files/joblib_objects/`: cached historical application objects.
- `img/visualizations/` and exported HTML files: original visual outputs.

The existing application relies on relative paths and saved Python objects. Its modernised successor should derive charts from the original CSV, use offline-friendly geographical visualisations, avoid bundled tokens or credentials, and include dependency and launch instructions. The historical figures should not be described as current health information or evidence of causal policy effects.

## Related work

[Coursework 1](https://github.com/LeonardLeo/Data-Visualization-and-Exploartion---Coursework1) contains the earlier data exploration and static visualisation work. These two archives will remain distinct, while a single standalone application package can cover their shared subject.
