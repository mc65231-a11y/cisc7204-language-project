# -*- coding: utf-8 -*-
"""
CISC7204 Class L - Team 01
Step 01 - Integrate the three sources and write the processed tables.

Inputs  (data/):   glottolog_languages.csv, wals_values.csv, wals_parameters.csv,
                   wals_languages.csv, unesco_atlas_mirror.csv
Outputs (processed/): languages_integrated.csv, quality_table.csv, word_order_distribution.csv

Run:  python pipeline/01_integrate.py
"""
import os
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DATA = os.path.join(ROOT, "data")
PROC = os.path.join(ROOT, "processed")
os.makedirs(PROC, exist_ok=True)

AREAS = ["Africa", "Australia", "Eurasia", "North America", "Papunesia", "South America"]
WO_LABELS = {"81A-1": "SOV", "81A-2": "SVO", "81A-3": "VSO", "81A-4": "VOS",
             "81A-5": "OVS", "81A-6": "OSV", "81A-7": "No dominant"}
WO_ORDER = ["SOV", "SVO", "No dominant", "VSO", "VOS", "OVS", "OSV"]

quality = []


def log(stage, n, note=""):
    quality.append({"stage": stage, "records": n, "note": note})


# ------------------------------------------------------------------ 1. Glottolog
gl = pd.read_csv(os.path.join(DATA, "glottolog_languages.csv"), low_memory=False)
log("D1 Glottolog - all rows", len(gl), "every level (family, language, dialect)")

gl_lang = gl[gl["Level"] == "language"].copy()
log("D1 - language level", len(gl_lang), "dialects and families excluded")

gl_geo = gl_lang.dropna(subset=["Latitude", "Longitude"])
log("D1 - language level with coordinates", len(gl_geo),
    "records without both coordinates are excluded from every map")

gl_areas = gl_geo[gl_geo["Macroarea"].isin(AREAS)].copy()
log("D1 - with a macro-area", len(gl_areas),
    f"{len(gl_geo) - len(gl_areas)} records carry no macro-area and are not plotted")

# ------------------------------------------------------------------ 2. UNESCO mirror
un = pd.read_csv(os.path.join(DATA, "unesco_atlas_mirror.csv"), low_memory=False)
log("D3 UNESCO mirror - rows", len(un), "community mirror of the 3rd edition")

iso_long = un.assign(iso=un["ISO639-3 codes"].astype(str).str.split(",")).explode("iso")
iso_long["iso"] = iso_long["iso"].astype(str).str.strip()
endangered_iso = set(iso_long.loc[iso_long["iso"].str.len() == 3, "iso"])
log("D3 - distinct ISO 639-3 codes", len(endangered_iso), "a language may list several codes")

gl_areas["is_endangered"] = gl_areas["ISO639P3code"].astype(str).str.strip().isin(endangered_iso)
log("D1 x D3 - matched to an endangered ISO code", int(gl_areas["is_endangered"].sum()),
    "binary flag used in Figure 3")

# ------------------------------------------------------------------ 3. WALS
vals = pd.read_csv(os.path.join(DATA, "wals_values.csv"), low_memory=False)
prm = pd.read_csv(os.path.join(DATA, "wals_parameters.csv"), low_memory=False)
wl = pd.read_csv(os.path.join(DATA, "wals_languages.csv"), low_memory=False)

pid = prm.loc[prm["Name"].str.contains("Order of Subject, Object and Verb",
                                       case=False, na=False), "ID"].iloc[0]
wo = (vals[vals["Parameter_ID"] == pid]
      .dropna(subset=["Language_ID"])          # one row (81A-nan) has no language id
      .drop_duplicates("Language_ID")
      .copy())
log("D2 - rows dropped for a missing language id",
    len(vals[vals["Parameter_ID"] == pid]) - len(wo),
    "an artefact row 81A-nan that would otherwise inflate the word-order sample by one")
wo["word_order"] = wo["Code_ID"].map(WO_LABELS)
log(f"D2 WALS parameter {pid} - languages with a value", wo["Language_ID"].nunique(),
    "SOV / SVO / VSO / VOS / OVS / OSV / no dominant")

wo_langs = wo.merge(wl[["ID", "Glottocode", "Name", "Macroarea"]],
                    left_on="Language_ID", right_on="ID", suffixes=("", "_wals"))
glotto_codes = set(gl_geo["Glottocode"].dropna())
wo_langs["matched"] = wo_langs["Glottocode"].isin(glotto_codes)
matched = int(wo_langs.loc[wo_langs["matched"], "Language_ID"].nunique())
total_wo = int(wo_langs["Language_ID"].nunique())
log("D2 x D1 - matched on Glottocode or ISO 639-3", matched,
    f"{matched / total_wo:.1%} of {total_wo}; the remainder stay in the analysis but carry no word order")
log("D2 x D1 - unmatched", total_wo - matched, "logged here and excluded from the word-order layer")

coverage = wo["Language_ID"].nunique() / len(gl_geo)
log("D2 coverage", round(coverage * 100, 1),
    f"percent of the {len(gl_geo):,} mapped languages that carry a word-order value")

# ------------------------------------------------------------------ 4. integrated table
integrated = gl_areas.merge(
    wo_langs[["Glottocode", "word_order"]].dropna(subset=["Glottocode"]).drop_duplicates("Glottocode"),
    on="Glottocode", how="left")
integrated = integrated.rename(columns={
    "Name": "language_name", "Macroarea": "macroarea", "Family_ID": "family_id",
    "Latitude": "latitude", "Longitude": "longitude", "ISO639P3code": "iso639_3",
})
keep = ["Glottocode", "language_name", "macroarea", "family_id", "latitude", "longitude",
        "iso639_3", "is_endangered", "word_order"]
integrated = integrated[keep].sort_values(["macroarea", "language_name"])
integrated.to_csv(os.path.join(PROC, "languages_integrated.csv"), index=False)
log("OUT integrated table", len(integrated), "one row per documented language")

dist = (wo["word_order"].value_counts().reindex(WO_ORDER).fillna(0).astype(int)
        .rename_axis("word_order").reset_index(name="languages"))
dist["share_of_word_order_sample"] = (dist["languages"] / dist["languages"].sum()).round(4)
dist.to_csv(os.path.join(PROC, "word_order_distribution.csv"), index=False)

qdf = pd.DataFrame(quality)
qdf.to_csv(os.path.join(PROC, "quality_table.csv"), index=False)

print(qdf.to_string(index=False))
print()
print(dist.to_string(index=False))
print()
print(f"integrated rows: {len(integrated):,}  ->  processed/languages_integrated.csv")
