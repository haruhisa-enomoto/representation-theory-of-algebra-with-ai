#!/usr/bin/env python3
"""Exact redundant filtered-tail cover of D24 P4 or P14 over GF(2)."""

from __future__ import annotations

import argparse
import collections
import json
import shlex
import sys
import time
from dataclasses import asdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    gf2_bipartite_arrow_lift_gauge_basis,
    gf2_bipartite_tail_slots,
    gf2_complement_basis,
    gf2_invertible_column_matrices,
    gf2_minimal_bipartite_relation_layers,
    gf2_span,
    gf2_standard_basis,
)

from lib.cartan_rank_two.d24_multitail import (  # noqa: E402
    ARROWS,
    D24_PROFILES,
    GROUP_ORDER,
    TARGET_DIMENSION,
    all_same_parity_tail_slots,
    classify,
    deserialize_signature,
    filtered_relation_components,
    row_templates,
    serialize_signature,
    transform_signature,
    truncated_dimension,
)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--profile",
        choices=sorted(D24_PROFILES),
        required=True,
    )
    parser.add_argument("--cost", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--limit-tails", type=int)
    args = parser.parse_args()

    started = time.perf_counter()
    expected = D24_PROFILES[args.profile]
    source = json.loads(args.cost.read_text())
    profile = next(
        row
        for row in source["profiles"]
        if row["label"] == expected["label"]
    )
    if (
        profile["source_layers"] != expected["layers"]
        or profile["raw_homogeneous_flag_count"] != expected["raw_flags"]
        or profile["arrow_change_orbit_count"] != 1
        or len(profile["orbit_representatives"]) != 1
    ):
        raise RuntimeError("upstream homogeneous profile changed")

    source_orbit = profile["orbit_representatives"][0]
    nonzero_signature = deserialize_signature(source_orbit["signature"])
    signature = (*nonzero_signature, ((), ()))
    if [
        [len(layer[0]), len(layer[1])] for layer in nonzero_signature
    ] != expected["layers"]:
        raise RuntimeError("serialized signature dimensions changed")
    max_degree = len(signature)
    if max_degree != expected["loewy_length"]:
        raise RuntimeError("terminal signature degree changed")

    group = tuple(
        (tuple(g0), tuple(g1))
        for g0 in gf2_invertible_column_matrices(ARROWS[0])
        for g1 in gf2_invertible_column_matrices(ARROWS[1])
    )
    if len(group) != GROUP_ORDER:
        raise RuntimeError("GL(2,2)^2 order changed")
    stabilizer = tuple(
        (g0, g1)
        for g0, g1 in group
        if transform_signature(nonzero_signature, g0, g1)
        == nonzero_signature
    )
    homogeneous_orbit_size = GROUP_ORDER // len(stabilizer)
    if homogeneous_orbit_size != expected["raw_flags"]:
        raise RuntimeError("homogeneous orbit-stabilizer changed")

    minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
    one_jump_slots = gf2_bipartite_tail_slots(
        signature,
        minimal,
        ARROWS,
        relation_degrees=(2, 3),
    )
    one_jump_gauge = gf2_bipartite_arrow_lift_gauge_basis(
        signature,
        ARROWS,
        one_jump_slots,
    )
    one_jump_complement = gf2_complement_basis(
        gf2_standard_basis(len(one_jump_slots)),
        one_jump_gauge,
    )
    one_jump_cover = tuple(sorted(gf2_span(one_jump_complement)))
    if len(one_jump_cover) != expected["one_jump_cover"]:
        raise RuntimeError("one-jump pilot capacity changed")

    slots = all_same_parity_tail_slots(signature, minimal)
    templates = row_templates(minimal, slots, max_degree)
    total_tails = 1 << len(slots)
    stop = (
        total_tails
        if args.limit_tails is None
        else min(total_tails, args.limit_tails)
    )
    if stop <= 0:
        raise ValueError("--limit-tails must be positive")

    dimensions = collections.Counter()
    categories = collections.Counter()
    examples = {}
    residuals = []
    flat_tails = []
    for tail in range(stop):
        dimension = truncated_dimension(templates, tail, max_degree)
        dimensions[dimension] += 1
        if dimension != TARGET_DIMENSION:
            continue
        flat_tails.append(tail)
        category, witness = classify(minimal, slots, tail)
        categories[category] += 1
        examples.setdefault(category, witness)
        if category == "qpa_residual":
            residuals.append(
                {
                    "tail": tail,
                    "relation_components": [
                        [list(component) for component in relation]
                        for relation in filtered_relation_components(
                            minimal,
                            slots,
                            tail,
                        )
                    ],
                }
            )

    complete = stop == total_tails
    output = {
        "schema": (
            f"rank-two-dimension24-{args.profile.lower()}-gf2-"
            "complete-filtered-cover-v1"
        ),
        "status": "verified-computationally" if complete else "pilot",
        "complete": complete,
        "scope": (
            f"all reduced same-parity filtered tails over the sole exact "
            f"homogeneous arrow-change orbit of {expected['label']}"
            if complete
            else (
                f"first {stop} lexicographic raw tails over the sole "
                f"homogeneous orbit of {expected['label']}"
            )
        ),
        "source": str(args.cost),
        "conventions": {
            "field": "GF(2)",
            "arrow_counts": list(ARROWS),
            "profile_layers": expected["layers"],
            "path_multiplication": "left-to-right",
            "tail_normal_form": (
                "each deterministic minimal degree-d relation has an "
                "arbitrary reduced tail in every nonzero same-parity "
                "quotient layer d+2,d+4,..."
            ),
            "flatness_test": (
                "rank of the exact two-sided filtered ideal through the "
                f"terminal degree {max_degree}"
            ),
            "cover_meaning": (
                "all normalized raw tails are retained; arrow lifts and the "
                "homogeneous stabilizer are measured but are not used to "
                "discard tails, hence this is a redundant exact cover"
            ),
        },
        "profile": args.profile,
        "label": expected["label"],
        "signature": serialize_signature(signature),
        "minimal_relation_dimensions": [
            [len(layer[0]), len(layer[1])] for layer in minimal
        ],
        "homogeneous": {
            "raw_flag_count": expected["raw_flags"],
            "orbit_count": 1,
            "stabilizer_order": len(stabilizer),
            "orbit_size": homogeneous_orbit_size,
        },
        "one_jump_pilot": {
            "tail_slot_count": len(one_jump_slots),
            "cubic_arrow_gauge_rank": len(one_jump_gauge),
            "gauge_quotient_dimension": len(one_jump_complement),
            "gauge_cover_count": len(one_jump_cover),
            "warning": (
                "this does not include later same-parity tails and is not "
                "the complete filtered cover"
            ),
        },
        "full_tail_cover": {
            "tail_slots": [asdict(slot) for slot in slots],
            "tail_slot_count": len(slots),
            "raw_tail_assignment_count": total_tails,
            "processed_tail_assignment_count": stop,
            "ideal_row_template_count": len(templates),
            "truncated_quotient_dimension_distribution": {
                str(key): value
                for key, value in sorted(dimensions.items())
            },
            "target_dimension_raw_tail_count": len(flat_tails),
            "exclusive_target_categories": dict(sorted(categories.items())),
            "category_examples": examples,
            "qpa_residual_raw_tail_count": len(residuals),
        },
        "flat_tails": flat_tails,
        "residual_rows": residuals,
        "seconds": time.perf_counter() - started,
        "command": "uv run python " + shlex.join(sys.argv),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(
        json.dumps(
            {
                "profile": args.profile,
                "complete": complete,
                "tail_slot_count": len(slots),
                "processed": stop,
                "dimensions": dict(sorted(dimensions.items())),
                "flat": len(flat_tails),
                "categories": dict(sorted(categories.items())),
                "residuals": len(residuals),
                "seconds": output["seconds"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
