# -*- coding: utf-8 -*-
"""
Step 03 - Interactive dashboard.

Input   (processed/languages_integrated.csv)
Run     python pipeline/03_dashboard.py      ->  http://127.0.0.1:8050

Three filters: macro-area, language family, and endangered-only.
Two views:    the world map, and the endangerment share of each area.
"""
import os
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from dash import Dash, dcc, html, Input, Output

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PROC = os.path.join(ROOT, "processed")

df = pd.read_csv(os.path.join(PROC, "languages_integrated.csv"))

AREAS = ["Africa", "Australia", "Eurasia", "North America", "Papunesia", "South America"]
COLORS = {"Africa": "#1F77B4", "Australia": "#FF7F0E", "Eurasia": "#2CA02C",
          "North America": "#D62728", "Papunesia": "#9467BD", "South America": "#8C564B"}

top_families = (df["family_id"].value_counts().head(20).index.tolist())

app = Dash(__name__)
app.title = "World languages - CISC7204 Team 01"

CARD = {"backgroundColor": "#FFFFFF", "border": "1px solid #DCE3EC",
        "borderRadius": "10px", "padding": "16px", "marginBottom": "14px"}

app.layout = html.Div(
    style={"fontFamily": "Calibri, sans-serif", "backgroundColor": "#F4F6FA",
           "padding": "26px", "maxWidth": "1240px", "margin": "0 auto"},
    children=[
        html.H1("Mapping the World's Languages",
                style={"color": "#1F3B63", "marginBottom": "2px", "fontSize": "28px"}),
        html.P("Where linguistic diversity and endangerment concentrate  ·  "
               "CISC7204 Class L — Team 01",
               style={"color": "#595959", "marginTop": "0", "marginBottom": "18px"}),

        html.Div(style={**CARD, "display": "flex", "gap": "26px", "flexWrap": "wrap"}, children=[
            html.Div([
                html.Label("Macro-area", style={"fontWeight": "bold", "color": "#1F3B63"}),
                dcc.Dropdown(id="area", options=[{"label": a, "value": a} for a in AREAS],
                             value=AREAS, multi=True, clearable=False,
                             style={"width": "320px"})
            ]),
            html.Div([
                html.Label("Language family (20 largest)",
                           style={"fontWeight": "bold", "color": "#1F3B63"}),
                dcc.Dropdown(id="family",
                             options=[{"label": f, "value": f} for f in top_families],
                             value=[], multi=True, placeholder="all families",
                             style={"width": "300px"})
            ]),
            html.Div([
                html.Label("Show", style={"fontWeight": "bold", "color": "#1F3B63"}),
                dcc.RadioItems(id="only_endangered",
                               options=[{"label": " all languages ", "value": "all"},
                                        {"label": " endangered only ", "value": "end"}],
                               value="all", labelStyle={"display": "inline-block",
                                                        "marginRight": "10px"})
            ]),
        ]),

        html.Div(style=CARD, children=[
            html.Div(id="kpi", style={"color": "#595959", "marginBottom": "6px"}),
            dcc.Graph(id="map", style={"height": "420px"}),
        ]),

        html.Div(style=CARD, children=[
            html.H3("Endangerment share by macro-area",
                    style={"color": "#1F3B63", "marginTop": "0"}),
            dcc.Graph(id="bars", style={"height": "360px"}),
            html.P("The denominator is each area's own documented languages, so the bar answers "
                   "“how much of this area is at risk”, not “which area has the most”.",
                   style={"color": "#7A7A7A", "fontSize": "12px"}),
        ]),
    ])


def filtered(area, family, only):
    d = df[df["macroarea"].isin(area)] if area else df
    if family:
        d = d[d["family_id"].isin(family)]
    if only == "end":
        d = d[d["is_endangered"]]
    return d


@app.callback(Output("kpi", "children"), Output("map", "figure"), Output("bars", "figure"),
              Input("area", "value"), Input("family", "value"), Input("only_endangered", "value"))
def update(area, family, only):
    d = filtered(area, family, only)

    kpi = html.Span([
        html.B(f"{len(d):,}", style={"color": "#1F3B63", "fontSize": "18px"}),
        " languages shown   ·   ",
        html.B(f"{int(d['is_endangered'].sum()):,}", style={"color": "#A61B1B",
                                                            "fontSize": "18px"}),
        " endangered   ·   ",
        html.B(f"{d['word_order'].notna().sum():,}", style={"color": "#1F3B63",
                                                            "fontSize": "18px"}),
        " with a recorded word order",
    ])

    fig_map = px.scatter(d, x="longitude", y="latitude", color="macroarea",
                         color_discrete_map=COLORS, hover_name="language_name",
                         hover_data={"family_id": True, "is_endangered": True,
                                     "word_order": True, "longitude": False,
                                     "latitude": False},
                         labels={"macroarea": "macro-area"}, height=420)
    fig_map.update_traces(marker=dict(size=4, opacity=0.7))
    fig_map.update_layout(margin=dict(l=0, r=0, t=10, b=0), paper_bgcolor="white",
                          plot_bgcolor="white", legend_title_text="")
    fig_map.update_xaxes(range=[-180, 180], showgrid=False, visible=False)
    fig_map.update_yaxes(range=[-58, 84], showgrid=False, visible=False,
                         scaleanchor="x", scaleratio=1)

    g = (d.groupby("macroarea")
          .agg(total=("Glottocode", "size"), end=("is_endangered", "sum"))
          .reindex([a for a in AREAS if a in d["macroarea"].unique()]))
    g["share"] = (g["end"] / g["total"] * 100).round(1)
    g = g.sort_values("share")
    fig_bars = go.Figure(go.Bar(
        x=g["share"], y=g.index, orientation="h",
        marker_color=[COLORS[a] for a in g.index],
        text=[f"{s:.0f}%  ({e:,} of {t:,})" for s, e, t in
              zip(g["share"], g["end"], g["total"])],
        textposition="outside"))
    fig_bars.update_layout(margin=dict(l=0, r=90, t=10, b=10), paper_bgcolor="white",
                           plot_bgcolor="white",
                           xaxis=dict(title="share of that area's languages (%)",
                                      range=[0, max(70, g["share"].max() * 1.35 if len(g) else 70)]))
    fig_bars.update_yaxes(title="")
    return kpi, fig_map, fig_bars


if __name__ == "__main__":
    app.run(debug=False, port=8050)
