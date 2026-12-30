#!/usr/bin/env python3
"""Cross-check the complete D21 P9 GF(2) closure artifacts."""

from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data/cartan-determinant-counterexample"
SOURCE = (
    DATA_DIR
    / "rank-two-dimension21-gldim5-gf2-homogeneous-flags.json"
)
CAPACITY = DATA_DIR / "rank-two-dimension21-p9-gf2-capacity.json"
CENSUS = DATA_DIR / "rank-two-dimension21-p9-gf2-census.json"
QPA = DATA_DIR / "rank-two-dimension21-p9-gf2-qpa-audit.json"
OUTPUT = DATA_DIR / "rank-two-dimension21-p9-gf2-final-audit.json"


def main():
    source = json.loads(SOURCE.read_text())
    profile = next(
        row
        for row in source["profiles"]
        if row["label"] == "D21-direct-(2,2)-P9"
    )
    capacity = json.loads(CAPACITY.read_text())
    census = json.loads(CENSUS.read_text())
    qpa = json.loads(QPA.read_text())

    if (
        profile["raw_homogeneous_flag_count"] != 3_321
        or profile["arrow_change_orbit_count"] != 123
        or len(profile["orbit_representatives"]) != 123
    ):
        raise RuntimeError("upstream homogeneous P9 counts changed")
    if sum(
        row["homogeneous_orbit_size"] for row in capacity["rows"]
    ) != 3_321:
        raise RuntimeError("capacity orbit sizes do not recover 3321 flags")
    if capacity["counts"]["tail_dimension_distribution"] != {"4": 123}:
        raise RuntimeError("P9 tail dimensions changed")
    if capacity["counts"]["gauge_cover_cosets_upper_bound"] != 274:
        raise RuntimeError("P9 gauge cover size changed")

    expected_categories = {
        "path_length_graded": 123,
        "positive_weight": 100,
        "qpa_residual": 42,
        "saorin_guard_only": 9,
    }
    if census["counts"]["representative_truncated_dimension_distribution"] != {
        "21": 1_968
    }:
        raise RuntimeError("the exact PBW dimension census changed")
    if census["counts"]["flat_gauge_cosets"] != 274:
        raise RuntimeError("not every P9 gauge class remains PBW-flat")
    if census["counts"]["exclusive_gauge_coset_categories"] != expected_categories:
        raise RuntimeError("P9 structural category counts changed")
    if sum(expected_categories.values()) != 274:
        raise RuntimeError("P9 structural categories do not cover the box")
    if sum(
        census["counts"][
            "exclusive_representative_raw_tail_categories"
        ].values()
    ) != 1_968:
        raise RuntimeError("representative raw-tail weights changed")
    if sum(
        census["counts"]["exclusive_full_raw_flag_tail_categories"].values()
    ) != 53_136:
        raise RuntimeError("full raw-flag tail weights changed")

    if not len(census["residual_rows"]) == len(qpa["rows"]) == 42:
        raise RuntimeError("P9 QPA residual count changed")
    for residual, row in zip(
        census["residual_rows"],
        qpa["rows"],
        strict=True,
    ):
        if any(row[key] != value for key, value in residual.items()):
            raise RuntimeError("QPA residual order changed")
        if row["structure"] != {
            "dimension": 21,
            "is_admissible": True,
            "loewy_length": 5,
            "qpa_row_projective_cartan": [[3, 5], [5, 8]],
            "repository_cartan": [[3, 5], [5, 8]],
        }:
            raise RuntimeError("one QPA quotient has the wrong structure")
        cycle = row["syzygy_summand_cycle"]
        if (
            cycle["status"] != "cycle_certified"
            or not cycle["cycle_edges_reverified_as_direct_summands"]
            or row["closure"] != "infinite_projective_dimension_cycle"
        ):
            raise RuntimeError("one P9 residual lacks a certified cycle")
    if qpa["counts"]["cycle_length_distribution"] != {"1": 1, "2": 41}:
        raise RuntimeError("P9 cycle-length distribution changed")
    if qpa["counts"]["remaining_after_qpa"] != 0:
        raise RuntimeError("P9 QPA residual is nonzero")

    output = {
        "schema": "rank-two-dimension21-p9-gf2-final-audit-v1",
        "status": "verified-computationally",
        "scope": "cross-artifact exact closure audit for D21 P9 over GF(2)",
        "source": str(SOURCE.relative_to(ROOT)),
        "sources": [
            str(CAPACITY.relative_to(ROOT)),
            str(CENSUS.relative_to(ROOT)),
            str(QPA.relative_to(ROOT)),
        ],
        "homogeneous": {
            "raw_flags": 3_321,
            "arrow_space_orbits": 123,
        },
        "capacity": capacity["counts"],
        "filtered_and_structural": census["counts"],
        "qpa": qpa["counts"],
        "conclusion": (
            "all 42 structural residual cover classes have certified "
            "infinite projective dimension; no P9 GF(2) algebra in the "
            "complete filtered box has global dimension at most 5"
        ),
        "command": (
            "uv run python experiments/cartan-determinant-counterexample/"
            "rank-two-dimension21-p9-gf2/final_audit.py"
        ),
    }
    OUTPUT.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["qpa"], indent=2))
    print("D21 P9 cross-artifact audit: OK")


if __name__ == "__main__":
    main()
