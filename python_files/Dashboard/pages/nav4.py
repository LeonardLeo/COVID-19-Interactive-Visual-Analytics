# -*- coding: utf-8 -*-
"""
Created on Mon Jun 17 03:56:16 2024

@author: lEO
"""

from dash import Dash, html, dcc, Input, Output
import dash_bootstrap_components as dbc
import dash_ag_grid as dag
import joblib


# Dash App
dash.register_page(__name__)
