import dash
from dash import Dash, html, dcc, callback, Input, Output
import plotly.express as px
import pandas as pd

# Import Bootstrap components
import dash_bootstrap_components as dbc


# Register the page with Dash
dash.register_page(__name__)

# Load the data
emissions_df = pd.read_csv("emissions.csv")
emissions_df = emissions_df.query("year >= 1950")
country_df = emissions_df.query("country == 'France'")

# Create components
header = html.H1("CO2 emissions Dashboard", style={"textAlign": "center"})

country_dropdown = dcc.Dropdown(
    id="country_dropdown",
    options=[{"label": country, "value": country}
             for country in emissions_df["country"].unique()],
    value="France"
)

# Create callbacks
@callback(
    Output("country_co2", "figure"),   # Link the function's return to the Graph
    Input("country_dropdown", "value") # Link the dropdown to the country param
)
def update_country_df(country):        # Country comes from the callback's Input
    country_df = emissions_df[emissions_df["country"] == country]
    fig = px.line(country_df, x="year", y="co2",
                  title=f"CO2 emissions in {country}")
    return fig                         # Fig will go the callback's Output

@callback(
    Output("country_co2_split", "figure"),   # Link the function's return to the Graph
    Input("country_dropdown", "value") # Link the dropdown to the country param
)
def update_country_df_split(country):        # Country comes from the callback's Input
    country_df = emissions_df[emissions_df["country"] == country]
    fig = px.line(country_df, x="year", y=["oil_co2", "gas_co2", "coal_co2"],
        title=f"CO2 emissions in {country}"
    )
    return fig                         # Fig will go the callback's Output


country_co2_split = px.line(
    country_df,
    x="year",
    y=["oil_co2", "gas_co2", "coal_co2"],
    title="CO2 emissions in France split"
)

# Define layout
layout = [
    dbc.Row(children=[
        dbc.Col(header, width=8),
        dbc.Col(country_dropdown, width=4)
    ]),
    dbc.Row(children=[
        dbc.Col(dcc.Graph(id="country_co2"), width=8),
        dbc.Col(dcc.Graph(id="country_co2_split"), width=4)
    ])
]
