---
title: SHEN CHUYUE — Data Science Portfolio
---

# SHEN CHUYUE (MC652313)

MSc student at the University of Macau, taking CISC7204 *Data Science and Data Visualization*
(Class L) in 2026/2027 Semester 1. In the semester project I served as **Coordinator and
Project Tracker** for Class L - Team 01, and worked hands-on with the data as a co-owner of
task T5.

## Skills

- **Python for data work**: pandas, NumPy, matplotlib, Plotly/Dash
- **Jupyter notebooks** for reproducible analysis with written commentary
- **Git and GitHub** for version control and publishing (this site is GitHub Pages)
- **Data integration and EDA**: joining multi-source datasets (Glottolog CLDF, WALS, a UNESCO
  Atlas mirror), documenting every filter and exclusion in a quality table
- **Project coordination**: schedules, meeting agendas, risk logs, planned-versus-actual tracking

## Semester Project Showcase

**Mapping the World's Languages: Where Linguistic Diversity and Endangerment Concentrate**

- **Research question**: How are documented languages and their structural features
  distributed across macro-areas, and where is endangerment concentrated once it is expressed
  as a share of each area's own languages? The unit of analysis is a documented language
  record, so every claim is about shares and counts of records, not speaker numbers.
- **Key figure**: ![Figure 3 — endangered share by macro-area](images/fig3_endangerment_share.png)

  Figure 3 expresses endangerment as a share of each macro-area's documented languages.
  South America leads at 56% (373 of 671); Africa, despite a large absolute count, sits at 13%
  (296 of 2,336). The same data read as counts would rank the areas differently — which is
  exactly why the denominators are printed on the bars.
- **Findings**:
  - 8,304 language-level records carry coordinates; 8,296 carry a macro-area.
  - 1,375 languages have a WALS word-order value — 16.6% of the 8,304 — so the word-order
    chart reports its own sample rather than claiming world coverage.
  - 1,323 of 1,375 (96.2%) WALS languages match Glottolog; the 52 that do not are counted in
    the quality table, not dropped silently.
- **Limitations**: The endangerment source is a community mirror of the UNESCO Atlas (3rd ed.),
  not the published atlas, and is labelled as such on every figure. The study is descriptive;
  expert status classifications and cross-sectional records do not support predictive claims.
- **Repository**: [cisc7204-language-project](https://github.com/mc65231-a11y/cisc7204-language-project)
- **Status**: Complete — final report, deck and reproducible archive submitted 2026-12-05.

## How I kept six people and five deadlines from colliding

As project tracker, I derived the five meeting dates from the schedule and sent agendas in
advance, maintained the risk log (one entry — six members must each upload their own
submission — prevented a zero score), and tracked progress in a planned-versus-actual table
(Table 2 of the report). When the presentation deck slipped, the table showed it early enough
to recover without touching the analysis deadline.

## Contact

- UM student ID: MC652313
- GitHub: [github.com/mc65231-a11y](https://github.com/mc65231-a11y)
- Course: CISC7204, University of Macau, 2026/2027 Semester 1
