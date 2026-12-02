# -*- coding: utf-8 -*-
"""
Step 02 - Draw the three figures from the processed tables.

Inputs  (processed/): languages_integrated.csv, word_order_distribution.csv
Outputs (figures/):   fig1_world_languages.png, fig2_word_order.png,
                      fig3_endangerment_share.png

Run:  python pipeline/02_figures.py
"""
import os
import json
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as MplPolygon
from matplotlib.collections import PatchCollection

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PROC = os.path.join(ROOT, "processed")
FIGS = os.path.join(ROOT, "figures")
DATA = os.path.join(ROOT, "data")
os.makedirs(FIGS, exist_ok=True)

NAVY = "#1F3B63"
GREY = "#595959"
AREAS = ["Africa", "Australia", "Eurasia", "North America", "Papunesia", "South America"]
COLORS = {"Africa": "#1F77B4", "Australia": "#FF7F0E", "Eurasia": "#2CA02C",
          "North America": "#D62728", "Papunesia": "#9467BD", "South America": "#8C564B"}

df = pd.read_csv(os.path.join(PROC, "languages_integrated.csv"))
dist = pd.read_csv(os.path.join(PROC, "word_order_distribution.csv"))
q = pd.read_csv(os.path.join(PROC, "quality_table.csv"))

n_map = int(q.loc[q.stage == "D1 - language level with coordinates", "records"].iloc[0])
n_area = len(df)
n_wo = int(dist["languages"].sum())
matched = int(q.loc[q.stage.str.startswith("D2 x D1 - matched"), "records"].iloc[0])
total_wo = int(q.loc[q.stage == "D2 WALS parameter 81A - languages with a value", "records"].iloc[0])


def label(name):
    return {"Africa": "Africa", "Australia": "Australia", "Eurasia": "Eurasia",
            "North America": "North America", "Papunesia": "Papunesia",
            "South America": "South America"}[name]


# ------------------------------------------------------------------ Figure 1
land_path = os.path.join(DATA, "ne_110m_land.geojson")
fig, ax = plt.subplots(figsize=(13, 6.6), dpi=200)
if os.path.exists(land_path):
    land = json.load(open(land_path, encoding="utf-8"))
    patches = []
    for feat in land["features"]:
        geom = feat["geometry"]
        polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
        for poly in polys:
            patches.append(MplPolygon(poly[0], closed=True))
    ax.add_collection(PatchCollection(patches, facecolor="#E9ECF0",
                                      edgecolor="#C5CDD8", linewidth=0.4, zorder=1))

for area in AREAS:
    sub = df[df["macroarea"] == area]
    ax.scatter(sub["longitude"], sub["latitude"], s=4.5, alpha=0.72,
               color=COLORS[area], linewidths=0, zorder=2,
               label=f"{label(area)}  {len(sub):,}")
ax.set_xlim(-180, 180); ax.set_ylim(-58, 84)
ax.set_xticks([]); ax.set_yticks([])
for s in ax.spines.values():
    s.set_visible(False)
ax.legend(loc="lower left", bbox_to_anchor=(0.0, -0.085), ncol=6, frameon=False,
          fontsize=9, handletextpad=0.3, columnspacing=1.4, markerscale=2.2)
ax.set_title(f"{n_area:,} documented languages with a macro-area, coloured by area",
             loc="left", fontsize=15, color=NAVY, pad=8)
fig.text(0.99, 0.015,
         f"Source: Glottolog CLDF (CC BY 4.0). {n_map:,} language-level records carry "
         f"coordinates; the {n_map - n_area} without a macro-area are not plotted. "
         f"Base map: Natural Earth", ha="right", fontsize=7.5, color=GREY)
fig.tight_layout(rect=[0, 0.03, 1, 1])
fig.savefig(os.path.join(FIGS, "fig1_world_languages.png"), facecolor="white")
plt.close(fig)

# ------------------------------------------------------------------ Figure 2
fig, ax = plt.subplots(figsize=(11.5, 6), dpi=200)
bars = ax.bar(dist["word_order"], dist["languages"], color=NAVY, width=0.62)
for b, v in zip(bars, dist["languages"]):
    ax.text(b.get_x() + b.get_width() / 2, v + 6, f"{v:,}", ha="center",
            fontsize=10, color=GREY)
ax.set_title(f"Word-order types across {n_wo:,} languages (WALS parameter 81A)",
             loc="left", fontsize=14, color=NAVY, pad=10)
ax.set_ylabel("number of languages", fontsize=10, color=GREY)
ax.spines[["top", "right"]].set_visible(False)
ax.tick_params(colors=GREY, labelsize=10)
ax.set_ylim(0, dist["languages"].max() * 1.12)
share = n_wo / n_map
fig.text(0.99, 0.015,
         f"Source: WALS Online, parameter 81A (CC BY 4.0). These {n_wo:,} languages are "
         f"{share:.1%} of the {n_map:,} with coordinates; join to Glottolog "
         f"{matched / total_wo:.1%}.",
         ha="right", fontsize=7.5, color=GREY)
fig.tight_layout(rect=[0, 0.04, 1, 1])
fig.savefig(os.path.join(FIGS, "fig2_word_order.png"), facecolor="white")
plt.close(fig)

# ------------------------------------------------------------------ Figure 3
rows = []
for area in AREAS:
    sub = df[df["macroarea"] == area]
    total = len(sub)
    bad = int(sub["is_endangered"].sum())
    rows.append((area, total, bad, bad / total if total else 0))
tab = pd.DataFrame(rows, columns=["area", "total", "endangered", "share"]).sort_values("share")

fig, ax = plt.subplots(figsize=(11.5, 6), dpi=200)
bars = ax.barh(tab["area"], tab["share"] * 100,
               color=[COLORS[a] for a in tab["area"]], height=0.62)
for b, (_, r) in zip(bars, tab.iterrows()):
    ax.text(r["share"] * 100 + 1.0, b.get_y() + b.get_height() / 2,
            f"{r['share'] * 100:.0f}%   ({r['endangered']:,} of {r['total']:,})",
            va="center", fontsize=9.5, color=GREY)
ax.set_xlim(0, 72)
ax.set_xlabel("share of that area's documented languages that are endangered (%)",
              fontsize=9.5, color=GREY)
ax.set_title("Endangerment is not distributed like language count",
             loc="left", fontsize=14, color=NAVY, pad=10)
ax.spines[["top", "right"]].set_visible(False)
ax.tick_params(colors=GREY, labelsize=10.5)
fig.text(0.99, 0.015,
         "Source: Glottolog CLDF joined to the UNESCO Atlas mirror on ISO 639-3; "
         "denominator is each area's own languages.",
         ha="right", fontsize=7.5, color=GREY)
fig.tight_layout(rect=[0, 0.04, 1, 1])
fig.savefig(os.path.join(FIGS, "fig3_endangerment_share.png"), facecolor="white")
plt.close(fig)

tab.to_csv(os.path.join(PROC, "endangerment_by_area.csv"), index=False)
print("figures written to", FIGS)
print(tab.to_string(index=False))
