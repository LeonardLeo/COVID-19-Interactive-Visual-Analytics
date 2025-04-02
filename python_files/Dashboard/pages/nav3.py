# -*- coding: utf-8 -*-
"""
Created on Mon Jun 17 02:48:25 2024

@author: lEO
"""

from dash import Dash, html, dcc, Input, Output
import dash_bootstrap_components as dbc
import dash_ag_grid as dag
import joblib


# Get data
clean_data = joblib.load("../joblib_objects/clean_data.pkl")

# Dash App
dash.register_page(__name__)
