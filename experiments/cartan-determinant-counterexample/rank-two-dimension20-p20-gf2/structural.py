#!/usr/bin/env python3
"""Structural saturation of every PBW-flat P20 cubic-gauge class."""

from __future__ import annotations

import argparse
import json
import sys
import time
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    bipartite_words,
    equation_rref,
    gf2_bipartite_arrow_lift_gauge_basis,
    gf2_bipartite_tail_slots,
    gf2_filtered_relation_components,
    gf2_minimal_bipartite_relation_layers,
    gf2_quadratic_top_test_dimensions,
    gf2_span,
    positive_integral_weight,
    saorin_guard_sequence,
)


ARROWS = (3, 2)
ARROW_COUNT = 5
DATA = ROOT / "data/cartan-determinant-counterexample"
HOMOGENEOUS = DATA / "rank-two-dimension20-p20-gf2-homogeneous.json"
PBW = DATA / "rank-two-dimension20-p20-gf2-pbw.json"
OUTPUT = DATA / "rank-two-dimension20-p20-gf2-structural.json"


def deserialize_signature(serialized):
    return tuple(
        (
            tuple(int(value) for value in layer["h0_basis"]),
            tuple(int(value) for value in layer["h1_basis"]),
        )
        for layer in serialized
    )


def count_vector(start, word):
    answer = [0] * ARROW_COUNT
    vertex = start
    for arrow_index in word:
        answer[(0 if vertex == 0 else ARROWS[0]) + arrow_index] += 1
        vertex = 1 - vertex
    return tuple(answer)


def support_pattern(minimal, slots, tail):
    supports = []
    for relation in gf2_filtered_relation_components(minimal, slots, tail):
        support = []
        for start, degree, bits in relation:
            words = bipartite_words(ARROWS, start, degree)
            support.extend(
                count_vector(start, word)
                for index, word in enumerate(words)
                if bits >> index & 1
            )
        if len(support) >= 2:
            supports.append(tuple(sorted(support)))
    return tuple(sorted(supports))


def rational_json(value):
    return int(value) if value.q == 1 else f"{value.p}/{value.q}"


def scan_one(payload):
    representative, pbw_row = payload
    orbit_index = pbw_row["homogeneous_orbit"]
    started = time.monotonic()
    signature = deserialize_signature(representative["signature"])
    minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
    slots = gf2_bipartite_tail_slots(
        signature,
        minimal,
        ARROWS,
        relation_degrees=(2, 3),
    )
    gauge_basis = gf2_bipartite_arrow_lift_gauge_basis(
        signature,
        ARROWS,
        slots,
    )
    if list(gauge_basis) != pbw_row["gauge_basis"]:
        raise RuntimeError("structural gauge reconstruction changed")
    translations = tuple(sorted(gf2_span(gauge_basis)))

    category_counts = Counter()
    cover_rows = []
    grading_cache = {}
    top_tests = 0
    grading_tests = 0
    for cover_index, canonical_tail in enumerate(
        pbw_row["flat_gauge_representatives"],
        start=1,
    ):
        constituents = tuple(canonical_tail ^ value for value in translations)
        top_witness = None
        top_side_mask = 0
        if canonical_tail == 0:
            category = "path_length_graded"
        else:
            for tail in constituents:
                dimensions = gf2_quadratic_top_test_dimensions(
                    minimal,
                    slots,
                    tail,
                    ARROWS,
                )
                top_tests += 1
                side_mask = sum(
                    (dimension != 0) << side
                    for side, dimension in enumerate(dimensions)
                )
                top_side_mask |= side_mask
                if side_mask and top_witness is None:
                    top_witness = {
                        "tail": tail,
                        "test_dimensions": list(dimensions),
                        "side_mask": side_mask,
                    }
            if top_witness is not None:
                category = "quadratic_top_socle"
            else:
                weight_witness = None
                guard_witness = None
                for tail in constituents:
                    support = support_pattern(minimal, slots, tail)
                    certificate = grading_cache.get(support)
                    if certificate is None:
                        rref = equation_rref(support, ARROW_COUNT)
                        weight = positive_integral_weight(rref, ARROW_COUNT)
                        guard = (
                            None
                            if weight is not None
                            else saorin_guard_sequence(support, ARROW_COUNT)
                        )
                        certificate = (rref, weight, guard)
                        grading_cache[support] = certificate
                        grading_tests += 1
                    rref, weight, guard = certificate
                    if weight is not None:
                        weight_witness = {
                            "tail": tail,
                            "weight": list(weight),
                            "equation_rref": [
                                [rational_json(value) for value in row]
                                for row in rref
                            ],
                        }
                        break
                    if guard is not None and guard_witness is None:
                        guard_witness = {
                            "tail": tail,
                            "sequence": [step.to_dict() for step in guard],
                        }
                if weight_witness is not None:
                    category = "positive_weight"
                elif guard_witness is not None:
                    category = "saorin_guard_only"
                else:
                    category = "qpa_residual"
        category_counts[category] += 1
        cover_rows.append(
            {
                "homogeneous_orbit": orbit_index,
                "cover_index": cover_index,
                "canonical_tail": canonical_tail,
                "category": category,
                "gauge_coset_size": len(translations),
                "top_side_mask": top_side_mask,
                "top_witness": top_witness,
                "positive_weight_witness": (
                    weight_witness
                    if category in ("positive_weight",)
                    else None
                ),
                "saorin_guard_witness": (
                    guard_witness
                    if category in ("saorin_guard_only",)
                    else None
                ),
            }
        )

    if sum(category_counts.values()) != pbw_row["flat_gauge_coset_count"]:
        raise RuntimeError("structural rows do not cover the flat PBW cosets")
    return {
        "homogeneous_orbit": orbit_index,
        "homogeneous_orbit_size": representative["orbit_size"],
        "homogeneous_stabilizer_order": representative["stabilizer_order"],
        "tail_dimension": len(slots),
        "gauge_rank": len(gauge_basis),
        "gauge_coset_size": len(translations),
        "flat_gauge_cosets": len(cover_rows),
        "exclusive_category_counts": dict(sorted(category_counts.items())),
        "top_tests": top_tests,
        "distinct_grading_support_tests": grading_tests,
        "cover_rows": cover_rows,
        "seconds": time.monotonic() - started,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=4)
    args = parser.parse_args()
    homogeneous = json.loads(HOMOGENEOUS.read_text())
    pbw = json.loads(PBW.read_text())
    representatives = homogeneous["terminal_representatives"]
    if not len(representatives) == len(pbw["rows"]) == 680:
        raise RuntimeError("structural sources have the wrong orbit count")
    payloads = list(zip(representatives, pbw["rows"], strict=True))

    started = time.monotonic()
    if args.jobs == 1:
        rows = [scan_one(payload) for payload in payloads]
    else:
        with ProcessPoolExecutor(max_workers=args.jobs) as executor:
            rows = list(executor.map(scan_one, payloads))
    rows.sort(key=lambda row: row["homogeneous_orbit"])

    categories = Counter()
    raw_categories = Counter()
    full_categories = Counter()
    residuals = []
    for row in rows:
        for category, count in row["exclusive_category_counts"].items():
            categories[category] += count
            raw_categories[category] += count * row["gauge_coset_size"]
            full_categories[category] += (
                count * row["gauge_coset_size"] * row["homogeneous_orbit_size"]
            )
        residuals.extend(
            {
                "homogeneous_orbit": row["homogeneous_orbit"],
                "cover_index": cover["cover_index"],
                "canonical_tail": cover["canonical_tail"],
            }
            for cover in row["cover_rows"]
            if cover["category"] == "qpa_residual"
        )
    if sum(categories.values()) != pbw["counts"]["flat_gauge_cosets"]:
        raise RuntimeError("structural aggregate does not cover flat PBW cosets")

    output = {
        "schema": "rank2-d20-p20-gf2-structural-v1",
        "status": "verified-computationally",
        "scope": (
            "every PBW-flat cubic-arrow-gauge class on all 680 exact "
            "homogeneous P20 representatives"
        ),
        "sources": [
            str(HOMOGENEOUS.relative_to(ROOT)),
            str(PBW.relative_to(ROOT)),
        ],
        "conventions": {
            "field": "GF(2)",
            "arrow_names": ["a", "b", "c", "d", "e"],
            "arrow_counts": list(ARROWS),
            "path_multiplication": "left-to-right",
            "exclusive_precedence": [
                "path_length_graded",
                "quadratic_top_socle",
                "positive_weight",
                "saorin_guard_only",
                "qpa_residual",
            ],
            "gauge_saturation": (
                "every constituent tail under every cubic arrow lift is "
                "tested before a gauge class is declared residual"
            ),
        },
        "counts": {
            "homogeneous_orbits": len(rows),
            "flat_gauge_cosets": sum(categories.values()),
            "exclusive_gauge_coset_categories": dict(sorted(categories.items())),
            "exclusive_representative_raw_tail_categories": dict(
                sorted(raw_categories.items())
            ),
            "exclusive_full_raw_flag_tail_categories": dict(
                sorted(full_categories.items())
            ),
            "qpa_residual_gauge_cosets": len(residuals),
            "top_tests": sum(row["top_tests"] for row in rows),
            "distinct_grading_support_tests": sum(
                row["distinct_grading_support_tests"] for row in rows
            ),
        },
        "residual_rows": residuals,
        "rows": rows,
        "jobs": args.jobs,
        "seconds": time.monotonic() - started,
        "command": (
            "uv run python experiments/cartan-determinant-counterexample/"
            f"rank-two-dimension20-p20-gf2/structural.py --jobs {args.jobs}"
        ),
    }
    OUTPUT.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["counts"], indent=2))
    print(f"seconds: {output['seconds']:.3f}")
    print(f"wrote {OUTPUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
