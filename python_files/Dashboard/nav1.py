# -*- coding: utf-8 -*-
"""
Created on Sun Jun 16 03:04:08 2024

@author: lEO
"""

# DASH APP
from dash import Dash, html, dcc, Input, Output
import dash_bootstrap_components as dbc
import dash_ag_grid as dag
import joblib
import plotly.express as px

# Get data
clean_data = joblib.load("../joblib_objects/clean_data.pkl")
continious_colors = joblib.load("../joblib_objects/continious_colors.pkl")
data_inputs = joblib.load("../joblib_objects/data_inputs.pkl")
line_graph_data_input = joblib.load("../joblib_objects/line_graph_data_input.pkl")
line_graph_policy = joblib.load("../joblib_objects/line_graph_policy.pkl")
policies = joblib.load("../joblib_objects/policies.pkl")
policy_graph = joblib.load("../joblib_objects/policy_graph.pkl")
projections = joblib.load("../joblib_objects/projections.pkl")
scopes = joblib.load("../joblib_objects/scopes.pkl")
world_map_graph = joblib.load("../joblib_objects/world_map_graph.pkl")
data_top5_total_cases = joblib.load("../joblib_objects/data_top5_total_cases.pkl")


# Get all themes
themes = dir(dbc.themes)[:26]


# PART ONE: Create the app
app = Dash(name = __name__,
            external_stylesheets = [dbc.themes.BOOTSTRAP],
            title = "Covid-19 Analysis")

# PART TWO: Add components
# ---> Creating Individual Components
option_projection = [each_projection.title() for each_projection in projections]
component1 = dcc.Dropdown(id = "Dropdown-Projections",
                          multi = False,
                          options = option_projection,
                          value = "equirectangular".title(),
                          placeholder = "Choose a Projection",
                          style = None,
                          clearable = False,
                          className = "Dropdown")

option_scope = [each_scope.title() for each_scope in scopes]
component2 = dcc.Dropdown(id = "Dropdown-Scopes",
                          multi = False,
                          options = option_scope,
                          value = "World".title(),
                          placeholder = "Choose a Scope",
                          style = None,
                          clearable = False,
                          className = "Dropdown")

component3 = dcc.Dropdown(id = "Dropdown-Continious-Color",
                          multi = False,
                          options = continious_colors,
                          value = "YlOrRd",
                          placeholder = "Color Choropleth Graph",
                          style = None,
                          clearable = False,
                          className = "Dropdown")

component4 = dcc.RadioItems(id = "Radio-Data-Input",
                            className = "Radio",
                            options = data_inputs,
                            value = "Confirmed Cases",
                            labelStyle = {
                                "font-size": "12px",
                                "margin-right": "0px",
                            },
                            inputStyle = {
                                "transform": "scale(0.8)",
                                "margin-right": "5px",
                                "margin-left": "0px"
                            },
                            inline = False)

component5 = dcc.RadioItems(id = "Radio-Policy",
                            className = "Radio",
                            options = policies,
                            value = "Not Selected",
                            labelStyle = {
                                "font-size": "12px",
                                "margin-right": "0px",
                            },
                            inputStyle = {
                                "transform": "scale(0.8)",
                                "margin-right": "5px",
                                "margin-left": "0px"
                            },
                            inline = False)

component6 = dcc.Graph(id = "Graph-Data-Input",
                        figure = world_map_graph)

component7 = dcc.Graph(id = "Graph-Policy",
                        figure = policy_graph)

component8 = dcc.Graph(id = "Graph-Closing-Policy",
                        figure = line_graph_policy)

component9 = dcc.Graph(id = "Graph-Line-Data-Input",
                        figure = line_graph_data_input)

component10 = html.H1("Covid-19 Analysis Dashboard", style = {"text-align": "center",
                                                              "padding-top": "15px",
                                                              "padding-bottom": "35px"})
component11 = html.Br()
component12 = html.Hr()



# ---> Creating Joint Components for Dashboard Aesthetics
component13 = dag.AgGrid(id = "data",
                        rowData = clean_data.to_dict("records"),
                        columnDefs = [{"headerName": "Country", "field": "Country", "type": "text", 'filter': True},
                                        {"headerName": "Country Code", "field": "Country Code", "type": "numeric", 'filter': True},
                                        {"headerName": "Date", "field": "Date", "type": "datetime", 'filter': True},
                                        {"headerName": "School Closing", "field": "School Closing", "type": "numeric", 'filter': True},
                                        {"headerName": "Stay at Home Requirements", "field": "Stay at Home Requirements", "type": "numeric", 'filter': True},
                                        {"headerName": "Confirmed Cases", "field": "Confirmed Cases", "type": "numeric", 'filter': True},
                                        {"headerName": "Confirmed Deaths", "field": "Confirmed Deaths", "type": "numeric", 'filter': True},
                                        {"headerName": "Stringency Index", "field": "Stringency Index", "type": "numeric", 'filter': True},
                                        {"headerName": "Continent", "field": "Continent", "type": "text", 'filter': True}],
                        # className = "ag-theme-alpine-dark",
                        columnSize = "sizeToFit",
                        dashGridOptions = {'pagination':True},
                    )

component14 = dbc.Navbar(
                        dbc.Container([
                            dbc.NavbarBrand("By: Leonard Onyiriuba", href="https://www.linkedin.com/in/chukwubuikem-leonard-onyiriuba/"),
                            dbc.Nav(
                                id="Navigation-Bar",
                                children=[
                                    # dbc.NavItem(dbc.NavLink(id="Navigation-Dashboard", children="Dashboard", href="/")),
                                    # dbc.NavItem(dbc.NavLink(id="Navigation-Dataset", children="Dataset", href="/Dataset")),
                                    # dbc.NavItem(dbc.NavLink(id="Navigation-EDA", children="EDA", href="/EDA")),
                                    # dbc.NavItem(dbc.NavLink(id="Navigation-About", children="About", href="/About")),
                                ],
                                navbar=True
                            )
                        ]),
                        color="dark",
                        dark=True
                    )

component16 = html.Div([html.Label("Projection"),
                        component12,
                        dbc.Card(id = "Card-Component1",
                                children = [dbc.Row(id = "Card-Component1-Row",
                                                    children = [dbc.Col(id = "Card-Component1-Col1",
                                                                        children = dbc.CardImg(id = "Card-Component1-Img", src = "assets/Designer5.png", className = "img-fluid rounded-start", style = {"object-fit": "cover", "height": "100%"}),
                                                                        className = "col-md-4",
                                                                        width = 12
                                                                        ),
                                                                dbc.Col(id = "Card-Component1-Col2",
                                                                        children = [dbc.CardBody(id = "Card-Component1-Body", children = component1, style = None)],
                                                                        className = "col-md-8",
                                                                        width = 2
                                                                        )
                                                                ]
                                                    )
                                            ],
                                style = {"maxHeight": "250px"},
                                className = "mb-3"
                                )])

component17 = html.Div([html.Label("Scope"),
                        component12,
                        dbc.Card(id = "Card-Component2",
                                children = [dbc.Row(id = "Card-Component2-Row",
                                                    children = [dbc.Col(id = "Card-Component2-Col1",
                                                                        children = dbc.CardImg(id = "Card-Component2-Img", src = "assets/Designer4.png", className = "img-fluid rounded-start", style = {"object-fit": "cover", "height": "100%"}),
                                                                        className = "col-md-4",
                                                                        width = 12
                                                                        ),
                                                                dbc.Col(id = "Card-Component2-Col2",
                                                                        children = [dbc.CardBody(id = "Card-Component2-Body", children = component2, style = None)],
                                                                        className = "col-md-8",
                                                                        width = 2
                                                                        )
                                                                ]
                                                    )
                                            ],
                                style = {"maxHeight": "250px"},
                                className = "mb-3"
                                )])

component18 = html.Div([html.Label("Color Scheme"),
                        component12,
                        dbc.Card(id = "Card-Component3",
                                children = [dbc.Row(id = "Card-Component3-Row",
                                                    children = [dbc.Col(id = "Card-Component3-Col1",
                                                                        children = dbc.CardImg(id = "Card-Component3-Img", src = "assets/Designer6.png", className = "img-fluid rounded-start", style = {"object-fit": "cover", "height": "100%"}),
                                                                        className = "col-md-4",
                                                                        width = 12
                                                                        ),
                                                                dbc.Col(id = "Card-Component3-Col2",
                                                                        children = [dbc.CardBody(id = "Card-Component3-Body", children = component3, style = None)],
                                                                        className = "col-md-8",
                                                                        width = 2
                                                                        )
                                                                ]
                                                    )
                                            ],
                                style = {"maxHeight": "250px"},
                                className = "mb-3"
                                )])

component19 = html.Div([html.Label("Data Input"),
                       component12,
                        dbc.Card(id = "Card-Component4",
                                children = [dbc.Row(id = "Card-Component4-Row",
                                                    children = [dbc.Col(id = "Card-Component4-Col1",
                                                                        children = dbc.CardImg(id = "Card-Component4-Img", src = "assets/Designer7.png", className = "img-fluid rounded-start", style = {"object-fit": "cover", "height": "100%"}),
                                                                        className = "col-md-4",
                                                                        width = 12
                                                                        ),
                                                                dbc.Col(id = "Card-Component4-Col2",
                                                                        children = [dbc.CardBody(id = "Card-Component4-Body", children = component4, style = None)],
                                                                        className = "col-md-8",
                                                                        width = 2
                                                                        )
                                                                ]
                                                    )
                                            ],
                                style = {"maxHeight": "250px"},
                                className = "mb-3"
                                )])

component20 = html.Div([html.Label("Policy"),
                        component12,
                        dbc.Card(id = "Card-Component5",
                                children = [dbc.Row(id = "Card-Component5-Row",
                                                    children = [dbc.Col(id = "Card-Component5-Col1",
                                                                        children = dbc.CardImg(id = "Card-Component5-Img", src = "assets/Designer.png", className = "img-fluid rounded-start", style = {"object-fit": "cover", "height": "100%"}),
                                                                        className = "col-md-4",
                                                                        width = 12
                                                                        ),
                                                                dbc.Col(id = "Card-Component5-Col2",
                                                                        children = [dbc.CardBody(id = "Card-Component5-Body", children = component5, style = None)],
                                                                        className = "col-md-8",
                                                                        width = 2
                                                                        )
                                                                ]
                                                    )
                                            ],
                                style = {"maxHeight": "250px"},
                                className = "mb-3"
                                )])

# Define the Graph Options component
graph_options_component = html.Div([
    component11, component11,
    html.H3("Graph Options"), component12,
    html.P("Select various options to filter the graphs based on data inputs, policies, scopes, projections, and color.", className="lead"),
    component11, component11,
    component16, component11, component11,
    component17, component11, component11,
    component18, component11, component11,
    component19, component11, component11,
    component20, component11, component11,
    component11, component11, component11,
    component11, component11, component11,
], style={
    "padding": "2rem",
    "background-color": "#f8f9fa",
    "overflowY": "auto"
})

# Define the main layout using dbc.Container and responsive grid layout
app.layout = dbc.Container(
    id="Page-Layout-Container",
    children=[
        component10,  # Header component
        component14,
        html.Hr(),  # Horizontal line for separation
        dbc.Row(
            id="Page-Columns-Sidebar-Graph",
            children=[
                dbc.Col(
                    id="Sidebar",
                    width=4,
                    children=[
                        graph_options_component
                    ]
                ),
                dbc.Col(
                    id="Graphs",
                    width=8,
                    children=[component11, component11, component11, component11,
                        dbc.Row(
                            id="Row-Graph-Section1",
                            children=[
                                dcc.Graph(id="Graph1", figure={})
                            ]
                        ),
                        component11, component11, component11, component11, component11,  # Additional spacing
                        component11, component11, component11,
                        dbc.Row(
                            id="Row-Graph-Section2",
                            children=[
                                dcc.Graph(id="Graph2", figure={})
                            ]
                        ),
                        component11, component11,
                    ]
                )
            ]
        ),
    ],
    fluid=True
)





# PART FOUR: Call backs
# ---> 1st Call back (Specifying which line graph or geograph shows)
@app.callback(
    Output(component_id = "Graph2", component_property = "figure"),
    Output(component_id = "Graph1", component_property = "figure"),
    Input(component_id = "Radio-Data-Input", component_property = "value"),
    Input(component_id = "Radio-Policy", component_property = "value"),
    Input(component_id = "Dropdown-Projections", component_property = "value"),
    Input(component_id = "Dropdown-Continious-Color", component_property = "value"),
    Input(component_id = "Dropdown-Scopes", component_property = "value"),
)
def graph_line_show(data_input_value, policy_value, projection_type, color_scheme, scope_type):
    # Defining call back process
    if policy_value in ["School Closing", "Stay at Home Requirements"]:
        if scope_type.lower() == "world":
            title_policy_graph = f"Graph of {policy_value} Around the World"
        else:
            title_policy_graph = f"Graph of {policy_value} in {scope_type.title()}"

        # Proper labelling of axis
        if policy_value == "School Closing":
            text = ["No Measures",
                    "Recommend Closing",
                    "Closing at Some Levels",
                    "Closing at All Levels"]
            index = 2
        elif policy_value == "Stay at Home Requirements":
            text = ["No Measures",
                    "Recommended Not to Leave",
                    "Some Exceptions to Leave",
                    "Minimal Exceptions to Leave"]
            index = 3

        figure_component8 = component8.figure
        figure_component7 = component7.figure

        # Updating Figure7 Parameters
        figure_component7.update_geos(projection_type = projection_type.lower(), scope = scope_type.lower())
        figure_component7.data[0]['z'] = clean_data[policy_value]
        figure_component7.data[0].update(z = clean_data[policy_value])
        figure_component7.update_coloraxes(colorbar = dict(title = policy_value), colorscale = color_scheme)
        figure_component7.update_layout(title = title_policy_graph)

        # Updating Figure8 Parameters
        for trace in figure_component8.data:
            country_name = trace.name
            trace.update(y = data_top5_total_cases[data_top5_total_cases['Country'] == country_name][policy_value])
        figure_component8.update_yaxes(title_text = policy_value, ticktext = text)

        return figure_component8, figure_component7

    elif (data_input_value in data_inputs) or (policy_value == "Not Selected"):
        if scope_type == "world":
            title_world_map_graph = f"Map of {data_input_value} around the {scope_type.title()}"
        else:
            title_world_map_graph = f"Map of {data_input_value} in {scope_type.title()}"

        # Setting the size parameter for the data inputs
        if data_input_value == "Confirmed Cases":
            size_parameter = 50
        elif data_input_value == "Confirmed Deaths":
            size_parameter = 40
        elif data_input_value == "Stringency Index":
            size_parameter = 10

        # Graph
        figure_component6 = px.scatter_geo(data_frame = clean_data,
                                            color ="Continent",
                                            locations = "Country Code",
                                            hover_name = "Country",
                                            hover_data = ["Continent", "Confirmed Cases", "Confirmed Deaths", "Stringency Index"],
                                            size = data_input_value,
                                            opacity = 0.8,
                                            size_max = size_parameter,
                                            animation_frame = "Date",
                                            scope = scope_type.lower(),
                                            projection = projection_type.lower(),
                                            title = title_world_map_graph)
        figure_component6.update_layout(transition={"duration": 1000}, coloraxis_colorbar = dict(title = data_input_value))

        # Updating Figure9 Parameters
        # Setting the size parameter for the data inputs
        if data_input_value == "Confirmed Cases":
            log_switch = True
        elif data_input_value == "Confirmed Deaths":
            log_switch = True
        elif data_input_value == "Stringency Index":
            log_switch = False

        # Graph
        figure_component9 = px.line(data_frame = data_top5_total_cases,
                                    x = "Date",
                                    y = data_input_value,
                                    log_y = log_switch,
                                    hover_name = "Country",
                                    hover_data = ["Country Code", "Continent", "School Closing", "Stay at Home Requirements", "Stringency Index"],
                                    title = f"Graph of Top 5 {data_input_value} Among Countries",
                                    color = "Country")

        # Update the tick labels
        if data_input_value == "Confirmed Cases":
            figure_component9.update_yaxes(tickvals = [0, 1, 100, 10000, 1000000], ticktext = ["0", "1", "100", "10k", "1M"])
        elif data_input_value == "Confirmed Deaths":
            figure_component9.update_yaxes(tickvals = [0, 1, 100, 10000, 100000], ticktext = ["0", "1", "100", "10k", "100k"])
        elif data_input_value == "Stringency Index":
            figure_component9.update_yaxes(tickvals = [0, 20, 40, 60, 80, 100], ticktext = ["0", "20", "40", "60", "80", "100"])

        return figure_component9, figure_component6





# PART FIVE: Run server
if __name__ == "__main__":
    app.run_server(port = 8088, debug = True, use_reloader = False)






"""
REFERENCES

https://www.youtube.com/watch?v=hSPmj7mK6ng
https://www.youtube.com/watch?v=ln8dyS2y4Nc
https://github.com/Coding-with-Adam/Dash-by-Plotly/blob/master/Bootstrap/Side-Bar/side_bar.py
https://dash-bootstrap-components.opensource.faculty.ai/examples/
https://www.youtube.com/watch?v=YU7bCEcsBK8
https://dash.plotly.com/urls
https://stocktistics.com/stocksaavy
https://chatdocs.dkedar.com/
https://dash-bootstrap-components.opensource.faculty.ai/docs/components/card/
https://www.colorhexa.com/f8f9fa
"""
