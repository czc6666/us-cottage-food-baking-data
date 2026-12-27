#!/usr/bin/env python3
"""Zero-dependency validation suite for the BakerQuote Open Reference Dataset."""

import csv
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")


def assert_close(actual, expected, tol=1e-4, msg=""):
    if abs(actual - expected) > tol:
        raise AssertionError(f"{msg}: expected {expected}, got {actual}")


def round_fda_calories(v):
    if v < 5:
        return 0
    if v <= 50:
        return int(round(v / 5.0) * 5)
    return int(round(v / 10.0) * 10)


def main():
    # 1. Verify JSON/CSV parity for 11-state cottage food laws
    with open(os.path.join(DATA, "us-cottage-food-label-laws-2026.json"), encoding="utf-8") as f:
        laws_json = json.load(f)
    with open(os.path.join(DATA, "us-cottage-food-label-laws-2026.csv"), encoding="utf-8") as f:
        laws_csv = list(csv.DictReader(f))

    assert laws_json["count"] == 11 == len(laws_json["states"]) == len(laws_csv)
    state_map = {s["state_code"]: s for s in laws_json["states"]}
    assert set(state_map.keys()) == {"CA", "TX", "FL", "NY", "PA", "IL", "OH", "GA", "NC", "MI", "OR"}

    # Critical compliance invariants
    assert state_map["CA"]["min_font_pt"] == 12.0 and state_map["CA"]["pdp_required"] is True
    assert state_map["MI"]["min_font_pt"] == 11.0
    for code in ("FL", "IL", "OH", "GA"):
        assert state_map[code]["min_font_pt"] == 10.0
    assert state_map["OR"]["min_font_pt"] == 9.0 and state_map["OR"]["pdp_required"] is True
    assert state_map["TX"]["all_caps_required"] is True
    assert state_map["TX"]["mandatory_disclaimer_verbatim"].isupper()
    assert state_map["PA"]["disclaimer_required"] is False and state_map["PA"]["mandatory_disclaimer_verbatim"] == ""
    assert state_map["NC"]["disclaimer_required"] is False and state_map["NC"]["mandatory_disclaimer_verbatim"] == ""
    privacy_states = {k for k, v in state_map.items() if v["address_privacy_substitute_allowed"]}
    assert privacy_states == {"TX", "IL", "GA", "MI", "OR"}, f"Unexpected privacy states: {privacy_states}"

    for j_row, c_row in zip(laws_json["states"], laws_csv):
        assert j_row["state_code"] == c_row["state_code"]
        assert j_row["mandatory_disclaimer_verbatim"] == c_row["mandatory_disclaimer_verbatim"]
        assert j_row["official_source_url"] == c_row["official_source_url"]

    # 2. Verify JSON/CSV parity & nutrition/density sanity for 52 USDA baking ingredients
    with open(os.path.join(DATA, "usda-baking-ingredients-density-nutrition.json"), encoding="utf-8") as f:
        ing_json = json.load(f)
    with open(os.path.join(DATA, "usda-baking-ingredients-density-nutrition.csv"), encoding="utf-8") as f:
        ing_csv = list(csv.DictReader(f))

    assert ing_json["count"] == 52 == len(ing_json["ingredients"]) == len(ing_csv)
    seen_ids = set()
    for j_row, c_row in zip(ing_json["ingredients"], ing_csv):
        assert j_row["id"] == c_row["id"]
        assert j_row["id"] not in seen_ids
        seen_ids.add(j_row["id"])
        assert j_row["grams_per_cup"] > 0
        assert_close(j_row["grams_per_tbsp"], round(j_row["grams_per_cup"] / 16.0, 2), 1e-6, j_row["id"])
        assert_close(j_row["grams_per_tsp"], round(j_row["grams_per_cup"] / 48.0, 2), 1e-6, j_row["id"])
        assert_close(j_row["density_g_per_ml"], round(j_row["grams_per_cup"] / 236.5882365, 4), 1e-6, j_row["id"])
        n = j_row["usda_per_100g"]
        assert n["added_sugars_g"] <= n["total_sugars_g"] + 1e-6, f"added>total sugar in {j_row['id']}"
        assert n["saturated_fat_g"] <= n["total_fat_g"] + 1e-6, f"sat>total fat in {j_row['id']}"
        if "Tree Nuts" in j_row["fda_major_allergens"]:
            assert j_row["falcpa_specific_tree_nut"], f"Missing FALCPA tree nut species for {j_row['id']}"
        if j_row["id"] == "unsalted-butter":
            assert "Natural Flavorings" not in j_row["fda_ingredient_statement"]
        if j_row["id"] in ("all-purpose-flour", "cake-flour", "bread-flour"):
            for req_tok in ("Niacin", "Reduced Iron", "Thiamin Mononitrate", "Riboflavin", "Folic Acid"):
                assert req_tok in j_row["fda_ingredient_statement"], f"Missing 21 CFR 137.165 token {req_tok} in {j_row['id']}"

    # 3. Verify FDA 21 CFR 101.9 / 101.12 & Avery US Letter geometry closure
    with open(os.path.join(DATA, "fda-21cfr101-9-rounding-and-avery-spec.json"), encoding="utf-8") as f:
        spec = json.load(f)

    assert len(spec["fda_2020_daily_values"]) == 11
    assert len(spec["fda_21cfr101_12_bakery_racc_table_2"]) == 12
    assert round_fda_calories(4.9) == 0
    assert round_fda_calories(37.0) == 35
    assert round_fda_calories(236.0) == 240

    page_w = spec["bakery_label_sheet_geometry_us_letter"]["page_size_pt"]["width"]
    page_h = spec["bakery_label_sheet_geometry_us_letter"]["page_size_pt"]["height"]
    assert_close(page_w, 612.0, 1e-6, "US Letter width")
    assert_close(page_h, 792.0, 1e-6, "US Letter height")

    for tpl in spec["bakery_label_sheet_geometry_us_letter"]["templates"]:
        assert tpl["columns"] * tpl["rows"] == tpl["labels_per_sheet"]
        if tpl["id"] == "full-box-2up":
            assert_close(tpl["left_margin_pt"] + tpl["box_width_pt"] + tpl["right_margin_pt"], page_w, 1e-6, tpl["id"])
            assert tpl["y_origins_pt"][0] + tpl["box_height_pt"] < tpl["center_cut_rule_y_pt"] < tpl["y_origins_pt"][1]
            assert tpl["y_origins_pt"][1] + tpl["box_height_pt"] < page_h
        else:
            total_w = (
                tpl["left_margin_pt"]
                + tpl["columns"] * tpl["box_width_pt"]
                + (tpl["columns"] - 1) * tpl["horizontal_gap_pt"]
                + tpl["right_margin_pt"]
            )
            total_h = (
                tpl["top_margin_pt"]
                + tpl["rows"] * tpl["box_height_pt"]
                + (tpl["rows"] - 1) * tpl["vertical_gap_pt"]
                + tpl["bottom_margin_pt"]
            )
            assert_close(total_w, page_w, 1e-6, f"{tpl['id']} width closure")
            assert_close(total_h, page_h, 1e-6, f"{tpl['id']} height closure")
            assert_close(tpl["box_width_pt"] + tpl["horizontal_gap_pt"], tpl["x_step_pt"], 1e-6, f"{tpl['id']} x_step")

    # 4. Verify datapackage.json references exist & zero Chinese/AI-slop/stale numbers across package
    with open(os.path.join(ROOT, "datapackage.json"), encoding="utf-8") as f:
        dp = json.load(f)
    for res in dp["resources"]:
        assert os.path.isfile(os.path.join(ROOT, res["path"])), f"Missing resource {res['path']}"

    slop_patterns = [
        r"\bcomprehensive\b",
        r"\bseamless\b",
        r"\bgame-changing\b",
        r"\brevolutionize\b",
        r"\bcutting-edge\b",
        r"\bdelve\b",
        r"\btapestry\b",
        r"\$1,127",
        r"\$810",
        r"Natural Flavorings",
        r"[\u4e00-\u9fff]",
    ]
    checked_files = 0
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d != ".git"]
        for fn in filenames:
            fp = os.path.join(dirpath, fn)
            if os.path.abspath(fp) == os.path.abspath(__file__):
                continue
            with open(fp, encoding="utf-8") as f:
                txt = f.read()
            for pat in slop_patterns:
                if re.search(pat, txt, re.I):
                    raise AssertionError(f"Forbidden pattern {pat!r} found in {fp}")
            checked_files += 1

    print(
        f"PASS: 11 states, 52 USDA baking ingredients, 12 bakery RACCs, 3 Avery/US Letter specs "
        f"(0.0000 pt closure), and {checked_files} clean publishable files verified."
    )


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
