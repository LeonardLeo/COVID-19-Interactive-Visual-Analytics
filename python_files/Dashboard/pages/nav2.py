# -*- coding: utf-8 -*-
"""
Created on Mon Jun 17 02:47:45 2024

@author: lEO
"""

from dash import Dash, html, dcc, Input, Output
import dash_bootstrap_components as dbc
import dash_ag_grid as dag
import joblib


# Get data
html_content = joblib.load("../joblib_objects/html_content.pkl")

# Dash App
dash.register_page(__name__)

# Components
component1 = dbc.Navbar(
                        dbc.Container([
                            dbc.NavbarBrand("By: Leonard Onyiriuba", href="https://www.linkedin.com/in/chukwubuikem-leonard-onyiriuba/"),
                            dbc.Nav(
                                id="Navigation-Bar",
                                children=[
                                    dbc.NavItem(dbc.NavLink(id="Navigation-Dashboard", children="Dashboard", href="/")),
                                    dbc.NavItem(dbc.NavLink(id="Navigation-Dataset", children="Dataset", href="/Dataset")),
                                    dbc.NavItem(dbc.NavLink(id="Navigation-EDA", children="EDA", href="/EDA")),
                                    dbc.NavItem(dbc.NavLink(id="Navigation-About", children="About", href="/About")),
                                ],
                                navbar=True
                            )
                        ]),
                        color="dark",
                        dark=True
                    )

app.layout = html.Div([
    html.Iframe(srcDoc = html_content, width='100%', height='600')
])

if __name__ == '__main__':
    app.run_server(debug=True)
