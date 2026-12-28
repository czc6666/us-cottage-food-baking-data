# US Cottage Food Labeling Laws & USDA Baking Density Dataset (2026)

Open, machine-readable reference tables for US cottage food bakery labeling, USDA baking ingredient densities and nutrition per 100g, FDA 21 CFR 101.9 / 101.12 bakery rounding & RACC rules, and US Letter Avery label sheet geometry.

Maintained by [BakerQuote (bakerquote.com)](https://bakerquote.com/) — browser-based recipe costing, tiered cake pricing, 11-state `.gov`-verified cottage food labeling (with 4-state Privacy ID replacement; 5 states incl. IL local reg), and FDA 21 CFR 101.9 nutrition label tools with unlimited free 300-DPI single stickers (no 3-label cap).

> **Scope & Legal Disclaimer**: This dataset is an informational engineering reference compiled directly from primary `.gov` statutes, agency PDFs, eCFR Title 21, and USDA FoodData Central as verified on **2026-12-28**. It is not legal advice. Always verify current labeling wording and permit rules with your state department of agriculture or public health prior to commercial printing.

---

## Interactive Web Tools Built on These Tables

- [US Cottage Food Label Generator (11 Verified States)](https://bakerquote.com/cottage-food-label-generator/) — 11-state `.gov`-verified statutory wording, 4-state home-address Privacy IDs (5 states incl. IL local reg), unlimited free 300-DPI single stickers (no 3-label cap), and print-calibrated Avery 5163 / 5164 / 5126 US Letter PDFs
- [BakerQuote Recipe Cost Calculator](https://bakerquote.com/) — batch food cost, labor, packaging, net margin, and client quote PDFs
- [FDA 21 CFR 101.9 Nutrition Facts & Avery Label Generator](https://bakerquote.com/nutrition-facts-label-generator/) — 21 CFR 101.9 SVG/PNG panels, 400k+ USDA FDC search, and calibrated US Letter PDF sheets
- [Tiered Cake Pricing & Servings Calculator](https://bakerquote.com/cake-pricing-calculator/) — multi-tier Wilton wedding/party yields, decoration tiers, delivery mileage, and retainers
- [Cups to Grams Baking Converter](https://bakerquote.com/tools/cups-to-grams/) — ingredient-specific US cup to gram conversions
- [Baking Pan Size Converter](https://bakerquote.com/tools/pan-size-converter/) — batter volume scaling across round, square, rectangular, and Bundt pans

---

## Files Included

| File | Format | Rows / Scope | What It Covers |
| :--- | :--- | :--- | :--- |
| `data/us-cottage-food-label-laws-2026.csv` / `.json` | CSV, JSON | 11 US states (~55.5% US pop.) | Verbatim statutory disclaimers, minimum font size (`pt`), PDP rules, 5 states with home-address privacy IDs (`TX`, `IL`, `GA`, `MI`, `OR`), phone/date rules, and `.gov` primary links |
| `data/usda-baking-ingredients-density-nutrition.csv` / `.json` | CSV, JSON | 52 baking ingredients (8 categories) | Exact `g/cup`, `g/tbsp`, `g/tsp`, `g/mL`, US retail benchmark package pricing, FDA Big 9 allergens + FALCPA specific tree nut species, `21 CFR 137.165` enriched flour statements, and 15 USDA per-100g nutrients |
| `data/fda-21cfr101-9-rounding-and-avery-spec.json` | JSON | 11 DVs · 12 bakery RACCs · 3 PDF sheets | FDA `21 CFR 101.9` `%DV` denominators & rounding brackets, `21 CFR 101.12` Table 2 bakery RACCs, and US Letter (`612 x 792 pt`) geometry for Full-Box 2-up (Avery 5126), Avery 5164, and Avery 5163 |
| `datapackage.json` | JSON | Frictionless Data v1 | Machine-readable schema descriptors for Python, R, Zenodo, and Kaggle |
| `scripts/validate_dataset.py` | Python 3 | Zero dependencies | Automated parity, geometric closure, and FDA 21 CFR 101.9 rounding checks |

---

## 11-State US Cottage Food Label Quick Summary (Verified 2026-12-28)

States intentionally covered: the 10 most populous US states (`CA`, `TX`, `FL`, `NY`, `PA`, `IL`, `OH`, `GA`, `NC`, `MI`) plus `OR` (ODA March 2026 update). The remaining 39 states and DC are omitted rather than guessed.

| State | Primary Citation | Min Type | Address Privacy ID Allowed? | Key Compliance Trap Caught in Primary `.gov` Text |
| :--- | :--- | :--- | :--- | :--- |
| **CA** | `Cal. H&S § 114365.2` | `>= 12 pt` (PDP) | No (street address normally required) | Must print `Made in a Home Kitchen` on PDP plus CFO Permit # and issuing county. |
| **TX** | `Tex. H&S § 437.0193` (**2025 SB 541**) | ALL CAPS (`>= 12 pt` TCS) | **Yes** (DSHS Unique ID #) | Effective Sept 1, 2025: allows DSHS Unique ID # instead of street address; TCS foods need Date Made + `>= 12 pt` Safe Handling Instructions. |
| **FL** | `Fla. Stat. § 500.80(3)` | `>= 10 pt` | No | High-contrast `>= 10 pt` disclaimer; in-state direct-to-consumer only (`$250k` cap). |
| **NY** | `1 NYCRR § 276.4(b)` | `~6 pt` (`1/16"`) recommended | No (no P.O. Box) | No fixed statutory sentence, though NYSDAM review commonly recommends `Made in a Home Kitchen`. |
| **PA** | PDA Limited Food Establishment | Net Wt `>= 8 pt` (bottom 1/3 PDP) | No | **Do NOT print "uninspected"**: PDA registers and inspects home LFE kitchens. |
| **IL** | `410 ILCS 625/4(b)(7)(E)` | Prominent (`>= 10 pt` rec.) | **Yes** (street address omitted by statute) | Print city/county + local health dept Registration # + mandatory Date Processed. |
| **OH** | `ORC § 3715.023(A)(5)` | `>= 10 pt` (PDP) | No | Exact wording `This product is home produced.` plus dual Net Wt. and parenthetical sub-ingredients. |
| **GA** | `O.C.G.A. § 26-2-473` (**2025 HB 398**) | `>= 10 pt` | **Yes** (GDA ID #) | Effective July 1, 2025: replaced legacy Rule `40-7-19-.09`; requires phone number and new residential-property wording. |
| **NC** | NCDA&CS Home Processor | Standard `21 CFR 101` | No (website URL cannot substitute) | **Do NOT print "uninspected"**: NCDA&CS pre-inspects home processor kitchens before approval. |
| **MI** | `MCL § 289.4102(3)` | `>= 11 pt` (`~1/8"`) | **Yes** (MSU Product Center Reg # + phone) | High-contrast `>= 11 pt` disclaimer; P.O. Box prohibited. |
| **OR** | `OAR 603-025-0325` (Mar 2026) | `>= 9 pt` (`1/16"` `"o"`) (PDP) | **Yes** (ODA Unique ID #) | Requires phone number, retail separation wording, and pet disclosure if pets live in the home. |

---

## Sample USDA Baking Densities & FALCPA Allergen Records

| Ingredient | Grams / Cup | Grams / Tbsp | Density (`g/mL`) | FDA Major Allergens | Specific Tree Nut (FALCPA) |
| :--- | ---: | ---: | ---: | :--- | :--- |
| All-Purpose Flour | `120` | `7.50` | `0.5072` | Wheat | — |
| Cake Flour | `114` | `7.12` | `0.4818` | Wheat | — |
| Bread Flour | `127` | `7.94` | `0.5368` | Wheat | — |
| Almond Flour (Blanched) | `96` | `6.00` | `0.4058` | Tree Nuts | `Almonds` |
| Unsalted Butter | `227` | `14.19` | `0.9595` | Milk | — |
| Granulated White Sugar | `200` | `12.50` | `0.8454` | — | — |
| Roasted Pistachios | `123` | `7.69` | `0.5199` | Tree Nuts | `Pistachios` |

All enriched wheat flours include full `21 CFR 137.165` parenthetical sub-ingredients (`Niacin, Reduced Iron, Thiamin Mononitrate, Riboflavin, Folic Acid`), and unsalted sweet cream butter lists only `Pasteurized Cream`.

---

## Quickstart & Validation

Run the zero-dependency verification suite with Python 3.8+:

```bash
python3 scripts/validate_dataset.py
```

Load the tables in Python:

```python
import csv, json

with open("data/us-cottage-food-label-laws-2026.json", encoding="utf-8") as f:
    laws = {s["state_code"]: s for s in json.load(f)["states"]}
print(laws["TX"]["mandatory_disclaimer_verbatim"])

with open("data/usda-baking-ingredients-density-nutrition.csv", encoding="utf-8") as f:
    ingredients = list(csv.DictReader(f))
print(f"Loaded {len(ingredients)} verified baking ingredients.")
```

---

## License & Citation

- **Data files (`data/*`, `datapackage.json`)**: Dedicated to the public domain under **CC0 1.0 Universal (`CC0-1.0`)**.
- **Validation script (`scripts/validate_dataset.py`)**: Licensed under the **MIT License**.
- **Permanent DOIs**: Zenodo [`10.5281/zenodo.25682928`](https://doi.org/10.5281/zenodo.25682928) · Figshare [`10.6084/m9.figshare.35497621.v1`](https://doi.org/10.6084/m9.figshare.35497621.v1)
- See `CITATION.cff` for BibTeX / APA citation metadata.
