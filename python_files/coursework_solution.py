# -*- coding: utf-8 -*-
"""
Created on Mon Apr 29 20:30:48 2024

@author: lEO
"""

# Import Libraries
import pandas as pd
import plotly.express as px
from plotly.offline import plot
import plotly.graph_objects as go
from coursework_solution_functions import eda, fix_null_confimedcases_confirmeddeaths
import warnings
import joblib
from ydata_profiling import ProfileReport

# Deal with warnings
warnings.filterwarnings("ignore")

# Initialize plotly colormap
px_colors = px.colors.named_colorscales()

# Get Dataset
data_countries_continent = pd.read_csv("../dataset/country-and-continent.csv")
data_covid19 = pd.read_csv("../dataset/OxCGRT_summary20200520.csv")

# Q1
# As a data preparation exercise, write the code needed to produce a
# single dataframe from the two files in which the Continent_Name is added to the
# set of columns from “OxCGRT_summary20200520.csv”. If any countries in the
# output have a missing value for the Continent_Name, replace it with a relevant
# value.
# Note that the output of the above merge will result in multiple entries for
# transcontinental countries such as Turkey and Azerbaijan (no actions required).

# STEP 1: Initial Exploratory Data Analysis (EDA)
eda_data_countries_continent = eda(data_countries_continent)
eda_data_covid19 = eda(data_covid19)

"""
Performing EDA on the countries_continent data reveals the following:
    - 2 Duplicate entries:
        Searching for duplicate entries across the rows, the two rows highlighted as duplictes
        are created as a result of the presence of missing values in the data. Rows 259, 260,
        and 261, all have continent name as Asia but their country code is missing, hence, the
        resulting duplicate values in the data.

    - 4 Missing values:
        The missing values in the data occur in rows 258, 259, 260, and 261, where the continent
        names are Oceania, Asia, Asia, and Asia respectively, however, no country code has been
        assigned. These create the missing values in our data.

    - Count of Countries and their Country Codes:
        Asia -> 58 countries, Africa -> 58 countries, Europe -> 57 countries, North America -> 43,
        Oceania -> 27, South America -> 14, Antarctica -> 5.

    - 8 Countries with more than ONE CONTINENT specified:
        This creates a problem in our analysis as country codes will need to be mapped to a specific
        continent. In the event where a country code has 2 different continents attached to it, the
        choice of which to choose is the problem we are faced with.
        The countries with the country codes UMI, TUR, RUS, KAZ, GEO, CYP, AZE, and ARM, are the country
        codes in our dataset with more than one continent attached to it.
        A detailed breakdown shows:
            UMI -> North America and Oceania
            KAZ -> Europe and Asia (Transcontinental Country).
            AZE -> Europe and Asia (Transcontinental Country).
            ARM -> Europe and Asia (Transcontinental Country).
            TUR -> Europe and Asia (Transcontinental Country).
            CYP -> Europe and Asia (Transcontinental Country).
            RUS -> Europe and Asia (Transcontinental Country).
            GEO -> Europe and Asia (Transcontinental Country).

NOTE: Since the duplicate entries and the missing values are correlated as the duplicate entries
are as a result of the missing values in the data. We can solve both problems with one fix. This
fix heavily relies on the approach we take towards solving for missing values in the data.

APPROACH - MISSING VALUES: Drop Missing Values
For the dataset (data_countries_continent), we decide to solve the issue of missing data by dropping
the rows with missing data. The reason for this approach lies in the fact that the dataset is meant
to provide information on the Continent for our OxCGRT_summary20200520.csv data. WIth the country code
missing, there is no way for us to reference the countries we are in need of their country code. Hence,
dropping these columns provides the possible best solution giving the datasets at our disposal.

APPROACH - MORE THAN ONE CONTINENT SPECIFIED: Utilising external sources to validate data
The datasets provided to us have no way of validating which continent belong to the country codes
listed above. Therefore, to solve this problem, we employ external sources to fix this issue.
For this, the external source we use is from the site, worlddata.info(https://www.worlddata.info/countrycodes.php)
which provides a list of countries, country_codes, and continent.
    UMI -> United States Minor Outlying Islands (Oceania - https://www.worlddata.info/oceania/index.php)
    KAZ -> Kazakhstan (Asia - https://www.worlddata.info/asia/index.php)
    AZE -> Azerbaijan (Asia - https://www.worlddata.info/asia/index.php)
    ARM -> Armenia (Asia - https://www.worlddata.info/asia/index.php)
    TUR -> Turkey (Asia - https://www.worlddata.info/asia/index.php)
    CYP -> Cyprus (Asia - https://www.worlddata.info/asia/index.php)
    RUS -> Russia (Europe - https://www.worlddata.info/europe/index.php)
    GEO -> Georgia (Asia - https://www.worlddata.info/asia/index.php)

NOTE: Our question says "Note that the output of the above merge will result in multiple entries for
transcontinental countries such as Turkey and Azerbaijan (no actions required)". Therefore, even though we are
able to highlight these problems from EDA, and have done our research for a possible fix, we don't implement this
in our data for analysis.



Performing EDA on the covid-19 data reveals the following:
    - 0 Duplicate entries:
        No duplicate entries were found in the data

    - 4206 Missing values:
        The missing values in the data are found in the 2 columns (Confirmed Deaths and Confirmed Cases) for the countries.
        With a total of 146 distinct countries having missing values.

    - 173 Distinct countries:
        We have a total of 173 distinct countries in the data with the countries representing different regions and continents
        of the world.
"""
# Drop duplicates entry
data_countries_continent_1 = data_countries_continent.drop_duplicates()

# Merge dataset
data_merged = pd.merge(left = data_covid19,
                       right = data_countries_continent_1,
                       how = "left",
                       on = "CountryCode")

# EDA merged data
eda_merged_data = eda(data_merged)

"""
From the data exploration of the merged dataset, we learn the following:
    - 81 New missing values:
        We have missing values indicated in the dataset after the merge for the country "Kosovo". There seems to be no continent
        and country code associated with the two individual dataframes which were merged. The associated country code RKS has no
        associated country code in the continent data.
    - Duplicate entries for record dates for TRANS-CONTINENTAL COUNTRIES.
"""

# Fix missing values for KOSOVO
"""
Fixing a continent for Kosovo, we make use of external resources on the internet. The required information is found on the website
below:
    https://www.worlddata.info/europe/kosovo/index.php

From the worddata.info website, we learn the continent associated with KOSOVO is Europe.
"""
data_merged.loc[data_merged["CountryName"] == "Kosovo", "Continent_Name"] = "Europe"

# EDA after fixing missing values
eda_data_merged = eda(data_merged)

# For each country, the dates need to be sorted accordingly before fixing missing values
data_merged = data_merged.sort_values(["CountryName", "Date"]).reset_index(drop = True)






# Q2
# The columns of ConfirmedCases and ConfirmedDeaths have
# missing values. To prepare the data for visualisation, choose an appropriate
# strategy to handle the missing values. Justify your choice and write the code
# needed to implement it.
# Note: After preparing the data and handling the missing values, use the output
# data to answer Q3 and Q4.

# Generate columns with preprocessed data having fixed missing values in
# confirmedcases and confirmeddeaths columns
store_confirmedcases, store_confirmeddeaths, countries, country_info = fix_null_confimedcases_confirmeddeaths(data_merged)

# Create new dataframe
clean_data = data_merged

# Insert fixed columns
clean_data["ConfirmedCases"] = store_confirmedcases
clean_data["ConfirmedDeaths"] = store_confirmeddeaths

# Exploratory data analysis
final_eda = eda(clean_data)

# Justification of approach
"""
APPROACH: HYBRID MEDIAN FILL
Deciding on the approach to handle missing values in the "ConfirmedCases" and "ConfirmedDeaths" columns wasn't straightforward, given the traditional methods like mean, median, or forward/backward filling seemed inadequate for our data cleaning and preprocessing needs in preparing our dashboard. Each of these techniques either resulted in data loss or inaccurate generalizations.

Given that each row represents multiple countries across specific dates, a hybrid approach seemed more suitable. This approach considers both columns' cumulative nature from March 1st to May 20th, 2020. Therefore, I opted for a multidimensional median hybrid fill strategy. This method takes into account not only the cumulative counts of cases and deaths but also incorporates the stringency index recorded for each date.

The rationale behind choosing a median approach lies in its ability to balance out extreme values and outliers, which is crucial in datasets like COVID-19 statistics where daily fluctuations can be substantial. By using the median, we aim to ensure that the filled values are more reflective of the overall trend over time, rather than simply copying neighboring values.

However, implementing this method effectively requires careful consideration of how to handle missing values consistently across all countries and dates, especially in relation to other variables like stringency measures.

This approach was tailored to meet the specific challenges of COVID-19 data analysis, aiming to provide a more accurate representation of the pandemic's progression while preserving data integrity.



EXAMPLES OF ISSUES ENCOUNTERED:
One specific challenge arose when dealing with Aruba's data between March 13th and March 20th, 2020. During this period, there were missing values for both confirmed cases and deaths. Using backward filling (bfill) would have meant simply propagating the last available value (4 cases on March 20th) backward, disregarding changes in the stringency index recorded for each date. Forward filling (ffill), on the other hand, would have propagated the value from March 13th (2 cases) forward, potentially inaccurately reflecting the situation.

Instead, a multidimensional median hybrid fill approach was chosen. This method calculates the median between the last known value and the subsequent available value to fill missing entries. In the case of Aruba, applying this approach meant using a median value between 2 cases on March 13th and 4 cases on March 20th. This not only filled the missing values more robustly but also took into account the stringency index variations, which might indicate changes in COVID-19 measures over time.

Another scenario where this approach proves beneficial is at the start date for a country where data might initially be missing. Traditional filling methods would either propagate the first available value or fill with zeros, potentially misrepresenting the onset of the pandemic in that country. The multidimensional median hybrid fill method ensures a more nuanced approach, considering the context provided by variables like the stringency index.

By focusing on such examples, it becomes evident that the chosen approach aims to maintain data integrity while accurately reflecting the evolving nature of the pandemic. This methodology not only prepares the data for visualization and analysis but also ensures that the insights drawn are meaningful and contextual.

In summary, the multidimensional median hybrid fill approach offers a more nuanced solution to handling missing data in COVID-19 statistics, leveraging additional variables like stringency measures to provide a more accurate representation of the pandemic's progression.
"""





# Q3
# Create a world map with bubbles to show the total number of
# confirmed cases in each country in addition to an animation showing how the
# numbers change over the period between 1st March and 20th May. The bubbles
# should be coloured by continents.

# Convert date column to datetime
clean_data["Date"] = pd.to_datetime(clean_data["Date"], format = '%Y%m%d')
clean_data["Date"] = clean_data["Date"].dt.date

# Renaming columns
clean_data.rename(columns = {"CountryName": "Country",
                             "CountryCode": "Country Code",
                             "Continent_Name": "Continent",
                             "ConfirmedCases": "Confirmed Cases",
                             "ConfirmedDeaths": "Confirmed Deaths",
                             "StringencyIndex": "Stringency Index",
                             "School closing": "School Closing",
                             "Stay at home requirements": "Stay at Home Requirements"},
                  inplace = True)
joblib.dump(clean_data, "joblib_objects/clean_data.pkl")

# # Pandas Profile Report (EDA)
# # --> Done before starting visualization
# profile = ProfileReport(clean_data,
#                         dark_mode = True,
#                         title = 'Covid19 Analysis - EDA')
# profile.to_widgets()
# profile.to_file("pandas_profiling_report/initial_EDA.html")
# html_content = profile.to_html()
# joblib.dump(html_content, "joblib_objects/html_content.pkl")


# World Map with Burbles
projections =  ['airy', 'aitoff', 'albers', 'albers usa', 'august','baker',
                'bertin1953', 'boggs', 'bonne', 'bottomley', 'bromley',
                'collignon', 'conic conformal', 'conic equal area', 'conic equidistant', 'craig',
                'craster', 'eckert1', 'eckert2', 'eckert3', 'eckert4', 'eckert5', 'eckert6', 'eisenlohr',
                'equirectangular', 'fahey', 'foucaut', 'foucaut sinusoidal', 'ginzburg4',
                'ginzburg5', 'ginzburg6', 'ginzburg8', 'ginzburg9', 'gnomonic', 'gringorten', 'guyou',
                'hammer', 'hill', 'homolosine', 'hufnagel', 'hyperelliptical', 'kavrayskiy7', 'lagrange',
                'larrivee', 'laskowski','loximuthal', 'mercator', 'miller', 'mollweide',
                'natural earth', 'natural earth1', 'natural earth2', 'nell hammer', 'nicolosi',
                'orthographic', 'patterson', 'peirce quincuncial', 'polyconic',
                'robinson', 'satellite', 'sinu mollweide', 'sinusoidal', 'stereographic', 'times',
                'van der grinten', 'van der grinten2', 'van der grinten3', 'van der grinten4', 'wagner4',
                'wagner6', 'wiechel', 'winkel tripel', 'winkel3']
joblib.dump(projections, "joblib_objects/projections.pkl")


scopes = ['africa',
          'asia',
          'europe',
          'north america',
          'south america',
          'world'] # Default Value
joblib.dump(scopes, "joblib_objects/scopes.pkl")


data_inputs = ["Confirmed Cases", # Default Value
              "Confirmed Deaths",
              "Stringency Index"]
joblib.dump(data_inputs, "joblib_objects/data_inputs.pkl")


policies = ["Not Selected", # Default Value
            "School Closing",
            "Stay at Home Requirements"]
joblib.dump(policies, "joblib_objects/policies.pkl")

continious_colors = dir(px.colors.sequential)[:105]
continious_colors_1 = dir(px.colors.sequential)[116:]
continious_colors_1.remove("_swatches_continuous")
continious_colors_1.remove("swatches_continuous")
continious_colors.extend(continious_colors_1)
joblib.dump(continious_colors, "joblib_objects/continious_colors.pkl")


# Graph
# ---> GRAPH 1: Variable plot for confirmed cases, confirmed deaths, and stringency index
world_map_graph = px.scatter_geo(data_frame = clean_data,
                                 color = "Continent",
                                 locations = "Country Code",
                                 hover_name = "Country",
                                 hover_data = ["Continent", "Confirmed Cases", "Confirmed Deaths", "Stringency Index"],
                                 size = "Confirmed Cases",
                                 opacity = 0.8,
                                 size_max = 50,
                                 animation_frame = "Date",
                                 scope = "world",
                                 projection = "equirectangular",
                                 title = "Map of Confirmed Cases around the World")

world_map_graph.update_layout(transition = {'duration': 1000})

plot(world_map_graph, filename = "World-Map-of-COVID19-Variable-Plot.html")
joblib.dump(world_map_graph, "joblib_objects/world_map_graph.pkl")





# Q4
# Create a dashboard using Dash to run on a local server. The screenshots below
# show a simple design of the dashboard to clarify the requirements. The design of
# your dashboard might look different, BE CREATIVE. More information on using
# layouts in Dash can be found in https://dash.plotly.com/layout

# 1) Add the following components and functionalities to the dashboard:
#     a) The bubble map created in Q3.

#     b) Dropdown menu to represent “Scope” with the following values:
#             ✓ World (the default value)
#             ✓ Asia
#             ✓ Africa
#             ✓ Europe
#             ✓ North America
#             ✓ South America
#     When a user changes the scope from the dropdown menu, the map will change
#     automatically to show only the selected continent.

#     c) Radio Items to represent “Data Input” with the following
#     values:
#             ✓ Confirmed Cases (the default value)
#             ✓ Confirmed Deaths
#             ✓ Stringency Index
#     The bubble size and map scope will change according to the selected items
#     from Data Input and Scope e.g. if a user selects “confirmed Deaths” from the
#     Data input and “Europe” from the Scope, the output will be the map of Europe
#     only with bubbles representing the number of confirmed Deaths in each country.

#     d) Radio Items to represent the “Policy” with the following values:
#             ✓ Not selected (the default value)
#             ✓ School closing
#             ✓ Staying at home
#     When a user selects “school closing” or “staying at home”, the bubble map will
#     change to a choropleth map. The colours on the map will represent the selected
#     policy in Policy and only for the selected scope in Scope e.g. if a user selects
#     “school closing” from the Policy and “Europe” from the Scope, the output
#     should be the map of Europe only coloured according to the school closing in
#     different countries in Europe.
#     If the user clicks on the “Not selected” option from the Policy menu, the
#     The Policy options (School closing and Stay at home requirements) override
#     the Data input options (confirmed cases, confirmed deaths, and stringency
#     index) e.g. if confirmed cases and School closing options are selected, the map
#     will change according to the School closing. That means the Data input is
#     considered only if the selected Policy is “Not selected” (see the snapshots
#     below for examples).

# 2) Write the code needed to find the top 5 countries with the highest
# number of confirmed cases as of 20th May 2020.

# 3) Add a line graph to the dashboard (see snapshots below) to compare
# the five countries over the period between 1st March and 20th May. The comparison
# will change according to the user choice of:
#         • Data input (confirmed cases, confirmed deaths, or stringency index).
#         • Policy (School closing or Stay at home requirements).

# Note: The dashboard will be assessed based on functionality and aesthetics. For that
# pay attention to details (e.g. animation by date in geographical maps, titles, colours,
# labels, formats etc..), and provide clear screenshots of the final dashboard.


# Question 4, Number 1d (SOLUTION)
# ---> GRAPH 2: Variable plot for policy as regards school closing and staying at home
policy_graph = px.choropleth(data_frame = clean_data,
                             color = "School Closing",
                             locations = "Country Code",
                             hover_name = "Country",
                             hover_data = ["Continent", "Confirmed Cases", "Confirmed Deaths", "Stringency Index", "School Closing", "Stay at Home Requirements"],
                             color_continuous_scale = "YlOrRd",
                             title = "Graph of School Closing Around the World",
                             scope = "world",
                             projection = "equirectangular",
                             animation_frame = "Date")

policy_graph.update_layout(transition = {'duration': 1000})

plot(policy_graph, filename = "Graph-of-Policy.html")
joblib.dump(policy_graph, "joblib_objects/policy_graph.pkl")


# Question 4, Number 2 (SOLUTION)
# Filter by date
"""
Given each day is a cummulative from previous days, to get the total number of confirmed
cases as of 20th of May 2020, we need to filter the data to that specific date.
"""
filtered_date = pd.to_datetime("2020-05-20")
total_cases = clean_data[clean_data["Date"] == filtered_date]

# Selecting top 5 countries with the highest number of confirmed cases as of 20th May 2020
total_number_confirmed_cases = total_cases[["Country", "Country Code", "Continent", "Confirmed Cases"]].sort_values("Confirmed Cases", ascending = False).reset_index(drop = True).drop_duplicates(subset = ["Country", "Country Code"]).head()


# Question 4, Number 3 (SOLUTION)
# Get countries
countries_data = total_number_confirmed_cases["Country"].to_list()

# Filter data
data_top5_total_cases = clean_data[clean_data["Country"].isin(countries_data)].drop_duplicates(subset = ["Country", "Country Code", "Date"])
joblib.dump(data_top5_total_cases, "joblib_objects/data_top5_total_cases.pkl")

# Graph
# ---> Line chart for Policy
line_graph_policy = px.line(data_frame = data_top5_total_cases,
                            x = "Date",
                            y = "School Closing",
                            hover_name = "Country",
                            hover_data = ["Country Code", "Continent", "School Closing", "Stay at Home Requirements", "Stringency Index"],
                            title = "Graph of Country Policy Formulation",
                            color = "Country",
                            )

# Update the tick labels
line_graph_policy.update_yaxes(tickvals = [0, 1, 2, 3],
                               ticktext = ["No Measures",
                                           "Recommend Closing",
                                           "Require Closing at Some Levels",
                                           "Require Closing at All Levels"])

# Plot graph
plot(line_graph_policy, filename = "Line-Graph-Closing-Policy.html")
joblib.dump(line_graph_policy, "joblib_objects/line_graph_policy.pkl")



# ---> Line chart for Data Input
line_graph_data_input = px.line(data_frame = data_top5_total_cases,
                                 x = "Date",
                                 y = "Confirmed Cases",
                                 log_y = True,
                                 hover_name = "Country",
                                 hover_data = ["Country Code", "Continent", "School Closing", "Stay at Home Requirements", "Stringency Index"],
                                 title = "Graph of Top 5 Confirmed Cases Among Countries",
                                 color = "Country",
                                 )

# Update the tick labels
line_graph_data_input.update_yaxes(tickvals = [0, 1, 100, 10000, 1000000],
                                   ticktext = ["0", "1", "100", "10k", "1M"])

# Plot graph
plot(line_graph_data_input, filename = "Line-Graph-Data-Input.html")
joblib.dump(line_graph_data_input, "joblib_objects/line_graph_data_input.pkl")





# Q5
# A person drove from London to Dover, took a ferry from Dover to
# Calais, and drove from Calais to Charles de Gaulle Airport in Paris. The person then
# took a flight to Istanbul Airport. Use Mapbox to visualise the whole journey.
# Note: this question is not related to the OxCGRT data or the previous questions.

# Graph
# Save the token into an object
token = "pk.eyJ1IjoiZGF0YXZpczIwMjAiLCJhIjoiY2thM25hemdjMDBuODNlbWJ0NDFwNzlsdiJ9.hCZMoKtMjkURkO2_6u7eQw"
get_token = open("./mapbox.token", "w")
get_token.write(token)
get_token.close()

# Read token for mapbox
token_passcode = open("./mapbox.token").read()

# Define locations with latitudes and longitudes
locations = {
    'London': {'lat': 51.5074, 'lon': -0.1278},
    'Dover': {'lat': 51.1264, 'lon': 1.3233},
    'Calais': {'lat': 50.9513, 'lon': 1.8587},
    'Paris': {'lat': 49.0097, 'lon': 2.5479},
    'Istanbul': {'lat': 41.0082, 'lon': 28.9784}
}

# Create traces for each segment of the journey
trace_london_to_dover = go.Scattermapbox(
    mode = 'lines+markers',
    lon = [locations['London']['lon'], locations['Dover']['lon']],
    lat = [locations['London']['lat'], locations['Dover']['lat']],
    marker = {'size': 10, 'symbol': 'car', 'color': 'blue'},
    line = {'width': 1.5, 'color': 'blue'},
    name = 'London to Dover',
    hovertext = ['London', 'Dover'],
    text = ["London"],
    textposition = "bottom right"
)

trace_dover_to_calais = go.Scattermapbox(
    mode = 'lines+markers',
    lon = [locations['Dover']['lon'], locations['Calais']['lon']],
    lat = [locations['Dover']['lat'], locations['Calais']['lat']],
    marker = {'size': 10, 'symbol': 'ferry', 'color': 'green'},
    line = {'width': 1.5, 'color': 'green'},
    name = 'Dover to Calais',
    hovertext = ['Dover', 'Calais'],
    text = ["Dover"],
    textposition = "bottom right"
)

trace_calais_to_paris = go.Scattermapbox(
    mode = 'lines+markers',
    lon = [locations['Calais']['lon'], locations['Paris']['lon']],
    lat = [locations['Calais']['lat'], locations['Paris']['lat']],
    marker = {'size': 10, 'symbol': 'car', 'color': 'red'},
    line = {'width': 1.5, 'color': 'red'},
    name = 'Calais to Paris',
    hovertext = ['Calais', 'Paris'],
    text = ["Calais"],
    textposition = "bottom right"
)

trace_paris_to_istanbul = go.Scattermapbox(
    mode = 'lines+markers',
    lon = [locations['Paris']['lon'], locations['Istanbul']['lon']],
    lat = [locations['Paris']['lat'], locations['Istanbul']['lat']],
    marker = {'size': 10, 'symbol': 'airport', 'color': 'purple'},
    line = {'width': 1.5, 'color': 'purple'},
    name = 'Paris to Istanbul',
    hovertext = ['Paris', 'Istanbul'],
    text = ["Charles de Gaulle Airport"],
    textposition = "bottom right"
)

# Create layout for the map
layout = go.Layout(
    title = 'Journey Mapping from London to Istanbul',
    autosize = True,
    hovermode = 'closest',
    mapbox = dict(
        accesstoken = token_passcode,
        style = 'light',
        center = dict(lat = 48, lon = 10),
        zoom = 2.5,
    ),
    legend = dict(orientation = 'h', x = 0.5, y = 1.15),
)

# Create the figure and add traces
mapping_journey = go.Figure(data = [trace_london_to_dover,
                            trace_dover_to_calais,
                            trace_calais_to_paris,
                            trace_paris_to_istanbul],
                    layout = layout)

# Show the map
plot(mapping_journey, filename = "Mapping-Journey-To-Istanbul.html")
