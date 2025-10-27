import dash
from dash import Dash, html, dcc
import plotly.express as px
import pandas as pd

# TODO: Register the page with Dash instead of creating a new app
# Create app
dash.register_page(__name__)


# Load the data
emissions_df = pd.read_csv("emissions.csv")
emissions_df = emissions_df.query("year >= 1950")
country_df = emissions_df.query("country == 'France'")

# Define layout
# TODO: replace app.layout with layout
layout = [
    dcc.Graph(
        id="country_co2",
        figure=px.line(
            country_df,
            x="year",
            y="co2",
            title="CO2 emissions in France"
        )
    )
]

# TODO: remove the block that runs the app
