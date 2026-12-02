# Mapping the World's Languages
### CISC7204 Data Science and Data Visualization · 2026/2027 Semester 1 · Class L — Team 01

This archive reproduces every number and every figure in the final report from the three public
sources. It is organised as a numbered pipeline: read it in order, run it in order.

---

## 1. What is in this archive

```
cisc7204-Class_L-Team_01-FinalProjectArchive/
├── README.md                 ← you are here
├── analysis.ipynb            ← the notebook: runs the pipeline and explains each visual
├── codebook.md               ← every field, its source, its derivation
├── requirements.txt          ← the four packages the pipeline needs
├── data/                     ← the three sources exactly as retrieved
│   ├── glottolog_languages.csv
│   ├── wals_values.csv
│   ├── wals_parameters.csv
│   ├── wals_languages.csv
│   ├── unesco_atlas_mirror.csv
│   └── ne_110m_land.geojson
├── pipeline/
│   ├── 01_integrate.py       ← builds the integrated table + quality table
│   ├── 02_figures.py         ← redraws Figures 1–3
│   └── 03_dashboard.py       ← starts the interactive dashboard
├── processed/                ← written by 01 and 02 (regenerated on run)
├── images/                   ← the four figures used by the README and the notebook
├── figures/                  ← written by 02 (regenerated on run)
└── report/                   ← the submitted PDF and the deck (read-only)
```

## 2. Requirements

Python 3.10 or newer with four packages:

```
pandas    numpy    matplotlib    plotly    dash
```

Install with:

```bash
pip install -r requirements.txt
```

The archive was tested on Anaconda with Python 3.11 and 3.14, on Windows. No package outside the
list above is imported anywhere in `pipeline/`.

## 2b. Repository URL

This repository is SHEN CHUYUE's individual GitHub DS Portfolio copy of the Class L - Team 01
project, maintained as required by the CISC7204 semester-project brief.

```
https://github.com/mc65231-a11y/cisc7204-language-project
```

> This link points to the repository owner's individual portfolio copy. The grader uses this
> link to inspect the work outside the archive. The team's shared repository is
> https://github.com/CuiJunrui-um/cisc7204-language-project .

## 3. Run order

Run from the archive root. Each step prints what it did.

```bash
python pipeline/01_integrate.py    # ~5 seconds  → processed/
python pipeline/02_figures.py      # ~10 seconds → figures/
python pipeline/03_dashboard.py    # serves on http://127.0.0.1:8050
```

Alternatively, open `analysis.ipynb` and run all cells: it calls steps 01 and 02, then displays each
figure with a design commentary written against Alberto Cairo's four tests (truthful, functional,
beautiful, insightful). That commentary is also required inside the notebook itself.

Step 01 prints the quality table. **Compare it against Table B1 in the report** — if the numbers
differ, the report is wrong, not the script.

Step 02 rewrites the three figures. They should be visually identical to the ones in the report.

Step 03 opens a dashboard with three filters (macro-area, language family, endangered-only).
Press `Ctrl+C` to stop it. It is a development server, not a production deployment.

## 4. What each step produces

| Step | Output | Where |
|---|---|---|
| 01 | Integrated table, one row per documented language | `processed/languages_integrated.csv` |
| 01 | Quality table: every filter and exclusion with counts | `processed/quality_table.csv` |
| 01 | Word-order distribution with shares | `processed/word_order_distribution.csv` |
| 02 | World map of 8,296 languages | `figures/fig1_world_languages.png` |
| 02 | Word-order distribution, 1,375 languages | `figures/fig2_word_order.png` |
| 02 | Endangered share by macro-area | `figures/fig3_endangerment_share.png` |
| 02 | Endangerment table | `processed/endangerment_by_area.csv` |
| 03 | Interactive dashboard | `http://127.0.0.1:8050` |

## 5. The three numbers to check first

If you only verify three things, verify these:

1. **8,304** language-level records carry coordinates; **8,296** of them carry a macro-area.
2. **1,375** languages have a WALS word-order value, which is **16.6%** of the 8,304.
3. **1,323 of 1,375 (96.2%)** WALS languages match a Glottolog record; **52** do not and are
   counted, not dropped.

## 6. Data sources and licences

| Source | File | Licence | Accessed |
|---|---|---|---|
| Glottolog CLDF `languages.csv` | `data/glottolog_languages.csv` | CC BY 4.0 | 2026-11 |
| WALS Online CLDF distribution | `data/wals_*.csv` | CC BY 4.0 | 2026-11 |
| UNESCO Atlas, 3rd ed. (community mirror) | `data/unesco_atlas_mirror.csv` | cited as a mirror | 2026-11 |
| Natural Earth 110m land | `data/ne_110m_land.geojson` | public domain | 2026-11 |

The endangerment source is a **mirror** of the UNESCO Atlas, not the published atlas. Every
figure that uses it says so in its source note. See Section 5.4 of the report.

## 7. If something fails

| Symptom | Cause | Fix |
|---|---|---|
| `ModuleNotFoundError: pandas` | packages not installed | `pip install -r requirements.txt` |
| `FileNotFoundError: data/...` | run from the wrong folder | run the commands from the archive root |
| Empty legend on Figure 1 | `ne_110m_land.geojson` missing | the map draws without the base layer; re-extract the archive |
| Dashboard shows a blank page | port 8050 already in use | change the port in the last line of `03_dashboard.py` |
| Numbers differ from the report | a source file was edited | re-extract `data/` from the original archive |

## 8. Team

| No. | Student ID | Name | Role(s) |
|---|---|---|---|
| M1 | MC652313 | SHEN CHUYUE | Coordinator + Project Tracker |
| M2 | MC652750 | CUI JUNRUI | Analyst + Quality Reviewer |
| M3 | MC653910 | JIANG YONGJIE | Project Developer (Lead) |
| M4 | MC652862 | RUTH TAN | Reporter + Liaison |
| M5 | MC652428 | LU ZIYI | Developer (Visualization) |
| M6 | MC659013 | LI XINRAN | Scribe + Data Preparation |
