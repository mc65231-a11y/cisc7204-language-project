# Codebook — Mapping the World's Languages

Every field that appears in `processed/languages_integrated.csv`, where it comes from, and how it
is derived. A field not listed here is not used anywhere in the pipeline, the figures or the
dashboard.

---

## 1. The integrated table

`processed/languages_integrated.csv` — one row per documented language.

| Field | Type | Source | Derivation |
|---|---|---|---|
| `Glottocode` | string | D1 Glottolog | Taken as-is. Primary join key. |
| `language_name` | string | D1 (`Name`) | Renamed only. |
| `macroarea` | category | D1 (`Macroarea`) | One of six: Africa, Australia, Eurasia, North America, Papunesia, South America. Records with any other value or null are excluded (8 records). |
| `family_id` | string | D1 (`Family_ID`) | Genealogical family. Used for colour and grouping in Figure 1 and for the family filter in the dashboard. |
| `latitude` | float | D1 (`Latitude`) | Dropped when null; both coordinates are required. |
| `longitude` | float | D1 (`Longitude`) | As above. |
| `iso639_3` | string | D1 (`ISO639P3code`) | Three-letter code. The fallback join key and the key to the endangerment flag. |
| `is_endangered` | boolean | D3 (derived) | `True` when `iso639_3` appears among the ISO codes listed in the UNESCO mirror. See §3. |
| `word_order` | category | D2 (derived) | One of `SOV`, `SVO`, `VSO`, `VOS`, `OVS`, `OSV`, `No dominant`, or null when the language has no WALS value. See §2. |

## 2. Word order (D2, WALS parameter 81A)

The parameter is `81A`, "Order of Subject, Object and Verb". Its seven codes map to labels as
follows:

| WALS code | Label used here |
|---|---|
| 81A-1 | SOV |
| 81A-2 | SVO |
| 81A-3 | VSO |
| 81A-4 | VOS |
| 81A-5 | OVS |
| 81A-6 | OSV |
| 81A-7 | No dominant |

Two cleaning steps are applied before the mapping:

1. **Rows with no language id are dropped.** The WALS file contains one artefact row
   (`ID = 81A-nan`) with an empty `Language_ID`. Keeping it would inflate the sample by one and
   produce a category count that cannot be reconciled. It is dropped and logged.
2. **One row per language.** After dropping the artefact, `drop_duplicates("Language_ID")` leaves
   exactly one value per language.

The result is **1,375 languages**, distributed as SOV 564, SVO 488, no dominant 189, VSO 94,
VOS 25, OVS 11, OSV 4.

## 3. The endangerment flag (D3, UNESCO mirror)

The mirror lists languages with one or more ISO 639-3 codes in a single cell, separated by commas.

1. The cell is split on `,` and exploded, so that one record can match several ISO codes.
2. Values are stripped of whitespace; only strings of exactly three characters are kept.
3. The set of distinct codes is **2,294** codes from **2,722** records.
4. A Glottolog record is flagged `is_endangered = True` when its `iso639_3` is in that set.

The five degrees of endangerment in the mirror are **not** used individually. The report uses a
binary flag for one reason: a single-degree transcription error can change a category label but is
unlikely to move a language across the endangered boundary, so the binary flag is the most robust
summary the mirror supports. Section 5.4 of the report states this limitation.

## 4. The quality table

`processed/quality_table.csv` records every filter applied between the raw files and the plotted
data, with the record count at each stage. It is printed by `01_integrate.py` and reproduced as
Table B1 in the report.

| Stage | Records |
|---|---|
| D1 Glottolog — all rows | 27,177 |
| D1 — language level | 8,618 |
| D1 — with coordinates | 8,304 |
| D1 — with a macro-area | 8,296 |
| D3 UNESCO mirror — rows | 2,722 |
| D3 — distinct ISO 639-3 codes | 2,294 |
| D1 × D3 — matched | 2,207 |
| D2 — artefact row removed | 1 |
| D2 WALS 81A — languages | 1,375 |
| D2 × D1 — matched | 1,323 (96.2%) |
| D2 × D1 — unmatched | 52 |
| Coverage of 81A | 16.6% |
| Integrated table | 8,296 |

## 5. The word-order distribution

`processed/word_order_distribution.csv` — one row per word-order label, with the count and the
share of the 1,375 languages that carry a value. The share column is what Figure 2's source note
refers to.

## 6. The endangerment table

`processed/endangerment_by_area.csv` — one row per macro-area, with three fields:

| Field | Meaning |
|---|---|
| `area` | Macro-area name |
| `total` | Documented languages in that area (the denominator) |
| `endangered` | Of those, how many carry an endangered ISO code |
| `share` | `endangered / total` |

The denominator is always the area's own languages. It is never the world total, which is the
point of the project.

## 7. Conventions

- **Counts are integers**, shares are rounded to one decimal place when displayed and kept at four
  decimals in the CSV.
- **No imputation anywhere.** A missing value stays missing; the report states how many there are.
- **One macro-area scheme throughout.** Glottolog's six areas. Mixing schemes would change every
  share by a few percentage points and make the comparison invalid.
- **Denominators are printed, not implied.** Every figure carries its sample size in the image
  itself, not only in the caption.
