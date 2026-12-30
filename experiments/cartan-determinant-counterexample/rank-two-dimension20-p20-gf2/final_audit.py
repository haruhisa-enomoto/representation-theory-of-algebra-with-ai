#!/usr/bin/env python3
"""Cross-check all exact P20 GF(2) artifacts without rerunning broad searches."""

from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import gf2_universal_bipartite_next  # noqa: E402


DATA = ROOT / "data/cartan-determinant-counterexample"
FRONTIER = DATA / "rank-two-dimension20-gldim5-frontier.json"
HOMOGENEOUS = DATA / "rank-two-dimension20-p20-gf2-homogeneous.json"
CAPACITY = DATA / "rank-two-dimension20-p20-gf2-capacity.json"
PBW = DATA / "rank-two-dimension20-p20-gf2-pbw.json"
STRUCTURAL = DATA / "rank-two-dimension20-p20-gf2-structural.json"
QPA = DATA / "rank-two-dimension20-p20-gf2-qpa.json"
OUTPUT = DATA / "rank-two-dimension20-p20-gf2-final-audit.json"
EXPECTED_LAYERS = (
    (3, 2),
    (2, 3),
    (2, 2),
    (1, 2),
    (0, 1),
    (0, 0),
)


def signature(serialized):
    return tuple(
        (tuple(layer["h0_basis"]), tuple(layer["h1_basis"]))
        for layer in serialized
    )


def main():
    frontier = json.loads(FRONTIER.read_text())
    source = next(
        row
        for row in frontier["profiles"]
        if row["label"] == "D20-direct-(3,2)-P20"
    )
    if tuple(map(tuple, source["source_layers"][:6])) != EXPECTED_LAYERS:
        raise RuntimeError("canonical P20 profile source changed")

    homogeneous = json.loads(HOMOGENEOUS.read_text())
    capacity = json.loads(CAPACITY.read_text())
    pbw = json.loads(PBW.read_text())
    structural = json.loads(STRUCTURAL.read_text())
    qpa = json.loads(QPA.read_text())

    expected_stages = {
        2: (908_145, 1_147),
        3: (200_361, 673),
        4: (264_285, 810),
        5: (218_673, 680),
    }
    for stage in homogeneous["stages"]:
        if (
            stage["raw_flag_count"],
            stage["flag_orbit_count"],
        ) != expected_stages[stage["degree"]]:
            raise RuntimeError("homogeneous stage count changed")
    representatives = homogeneous["terminal_representatives"]
    if (
        len(representatives) != 680
        or sum(row["orbit_size"] for row in representatives) != 218_673
        or any(
            row["orbit_size"] * row["stabilizer_order"] != 1008
            for row in representatives
        )
    ):
        raise RuntimeError("homogeneous terminal orbit audit failed")
    terminal_continuations = Counter()
    for row in representatives:
        current = signature(row["signature"])[-1]
        universal = gf2_universal_bipartite_next(current, (3, 2), 5)
        terminal_continuations[(len(universal[0]), len(universal[1]))] += 1
    if terminal_continuations != Counter({(0, 0): 680}):
        raise RuntimeError("a P20 terminal line acquired a degree-six continuation")

    if capacity["counts"]["gauge_cover_cosets_upper_bound"] != 79_344:
        raise RuntimeError("capacity gauge total changed")
    if pbw["counts"]["truncated_quotient_dimension_distribution"] != {
        "19": 68_754,
        "20": 10_590,
    }:
        raise RuntimeError("complete PBW distribution changed")
    if pbw["counts"]["flat_representative_raw_tails"] != 129_664:
        raise RuntimeError("flat representative raw-tail count changed")

    category_counts = structural["counts"][
        "exclusive_gauge_coset_categories"
    ]
    if category_counts != {
        "path_length_graded": 680,
        "positive_weight": 2_253,
        "qpa_residual": 580,
        "quadratic_top_socle": 6_976,
        "saorin_guard_only": 101,
    }:
        raise RuntimeError("structural category census changed")
    if sum(category_counts.values()) != 10_590:
        raise RuntimeError("structural categories do not cover all flat cosets")
    if sum(
        structural["counts"][
            "exclusive_full_raw_flag_tail_categories"
        ].values()
    ) != pbw["counts"]["flat_full_raw_flag_tails"]:
        raise RuntimeError("structural raw-flag weights do not match PBW")

    if not len(qpa["rows"]) == len(structural["residual_rows"]) == 580:
        raise RuntimeError("QPA residual count changed")
    for residual, row in zip(
        structural["residual_rows"],
        qpa["rows"],
        strict=True,
    ):
        if any(row[key] != residual[key] for key in residual):
            raise RuntimeError("QPA row order no longer matches structural residuals")
        if row["structure"] != {
            "dimension": 20,
            "is_admissible": True,
            "loewy_length": 6,
            "qpa_row_projective_cartan": [[4, 5], [5, 6]],
            "repository_cartan": [[4, 5], [5, 6]],
        }:
            raise RuntimeError("one QPA quotient has the wrong structure")
        cycle = row["syzygy_summand_cycle"]
        if (
            cycle["status"] != "cycle_certified"
            or not cycle["cycle_edges_reverified_as_direct_summands"]
            or row["closure"] != "infinite_projective_dimension_cycle"
        ):
            raise RuntimeError("one QPA residual lacks a reverified cycle")

    cycle_lengths = Counter(
        row["syzygy_summand_cycle"]["cycle_length"]
        for row in qpa["rows"]
    )
    expected_cycles = Counter({2: 503, 4: 35, 3: 32, 1: 5, 6: 4, 5: 1})
    if cycle_lengths != expected_cycles:
        raise RuntimeError("QPA cycle-length distribution changed")

    output = {
        "schema": "rank2-d20-p20-gf2-final-audit-v1",
        "status": "verified-computationally",
        "scope": "cross-artifact exact closure audit for P20 over GF(2)",
        "canonical_profile_source": str(FRONTIER.relative_to(ROOT)),
        "homogeneous_stage_counts": {
            str(degree): {"raw_flags": raw, "orbits": orbits}
            for degree, (raw, orbits) in expected_stages.items()
        },
        "terminal_degree_six_universal_dimension_distribution": {
            "0,0": 680
        },
        "capacity": capacity["counts"],
        "pbw": pbw["counts"],
        "structural": structural["counts"],
        "qpa": {
            **qpa["counts"],
            "cycle_length_distribution": {
                str(key): value for key, value in sorted(cycle_lengths.items())
            },
        },
        "conclusion": (
            "all 580 structural residual cover classes have certified "
            "infinite projective dimension; no P20 GF(2) algebra in the "
            "complete filtered box has global dimension at most 5"
        ),
        "command": (
            "uv run python experiments/cartan-determinant-counterexample/"
            "rank-two-dimension20-p20-gf2/final_audit.py"
        ),
    }
    OUTPUT.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["qpa"], indent=2))
    print("P20 cross-artifact audit: OK")


if __name__ == "__main__":
    main()
