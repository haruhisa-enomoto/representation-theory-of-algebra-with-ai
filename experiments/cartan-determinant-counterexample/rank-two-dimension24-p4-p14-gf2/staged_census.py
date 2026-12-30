#!/usr/bin/env python3
"""Triangular exact filtered-tail census for D24 P4 or P14 over GF(2).

Tail variables are introduced by target degree.  A branch is discarded as
soon as its exact truncated quotient dimension is smaller than the prescribed
profile prefix.  The induction partitions every raw same-parity tail
assignment, while avoiding a full high-degree ideal computation on branches
that already fail in low degree.
"""

from __future__ import annotations

import argparse
import collections
import itertools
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
    assert_target_structure,
    build_qpa_quotient,
    canonical_groebner_signature,
    classify,
    deserialize_signature,
    qpa_structure,
    row_templates,
    serialize_signature,
    transform_signature,
    truncated_dimension,
)


def extension_masks(indices):
    return tuple(
        sum(
            ((choice >> position) & 1) << slot_index
            for position, slot_index in enumerate(indices)
        )
        for choice in range(1 << len(indices))
    )


def expected_prefix_dimension(layers, max_degree):
    return 2 + sum(ARROWS) + sum(
        sum(layers[degree - 1])
        for degree in range(2, max_degree + 1)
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
    parser.add_argument(
        "--qpa",
        action="store_true",
        help="QPA-filter final prefix-flat tails to the exact target algebra",
    )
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
    ):
        raise RuntimeError("upstream homogeneous profile changed")
    source_orbit = profile["orbit_representatives"][0]
    nonzero_signature = deserialize_signature(source_orbit["signature"])
    signature = (*nonzero_signature, ((), ()))
    minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)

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
    orbit_size = GROUP_ORDER // len(stabilizer)
    if orbit_size != expected["raw_flags"]:
        raise RuntimeError("homogeneous orbit-stabilizer changed")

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
    if len(gf2_span(one_jump_complement)) != expected["one_jump_cover"]:
        raise RuntimeError("one-jump gauge cover changed")

    slots = all_same_parity_tail_slots(signature, minimal)
    target_degrees = sorted({slot.target_degree for slot in slots})
    candidates = (0,)
    stage_rows = []
    for target_degree in target_degrees:
        stage_started = time.perf_counter()
        new_indices = tuple(
            index
            for index, slot in enumerate(slots)
            if slot.target_degree == target_degree
        )
        masks = extension_masks(new_indices)
        inputs = len(candidates) * len(masks)
        templates = row_templates(minimal, slots, target_degree)
        expected_dimension = expected_prefix_dimension(
            expected["layers"],
            target_degree,
        )
        dimensions = collections.Counter()
        survivors = []
        for base, mask in itertools.product(candidates, masks):
            tail = base | mask
            dimension = truncated_dimension(
                templates,
                tail,
                target_degree,
            )
            dimensions[dimension] += 1
            if dimension == expected_dimension:
                survivors.append(tail)
            elif dimension > expected_dimension:
                raise RuntimeError(
                    "a filtered quotient exceeded its homogeneous prefix"
                )
        candidates = tuple(survivors)
        stage_rows.append(
            {
                "target_degree": target_degree,
                "new_tail_slot_indices": list(new_indices),
                "new_tail_bit_count": len(new_indices),
                "input_branch_count": inputs,
                "expected_prefix_dimension": expected_dimension,
                "truncated_dimension_distribution": {
                    str(key): value
                    for key, value in sorted(dimensions.items())
                },
                "survivor_count": len(candidates),
                "ideal_row_template_count": len(templates),
                "seconds": time.perf_counter() - stage_started,
            }
        )
        print(
            f"degree {target_degree}: {inputs} branches -> "
            f"{len(candidates)} prefix-flat",
            file=sys.stderr,
            flush=True,
        )

    prefix_flat_tails = candidates
    qpa_rows = []
    exact_tails = []
    if args.qpa:
        for ordinal, tail in enumerate(prefix_flat_tails, start=1):
            quotient = build_qpa_quotient(minimal, slots, tail)
            structure = qpa_structure(quotient)
            is_target = (
                structure["dimension"] == TARGET_DIMENSION
                and structure["is_admissible"]
                and structure["loewy_length"] == expected["loewy_length"]
                and structure["repository_cartan"]
                == [list(row) for row in ((5, 6), (6, 7))]
            )
            if is_target:
                assert_target_structure(
                    structure,
                    expected["loewy_length"],
                )
                exact_tails.append(tail)
            qpa_rows.append(
                {
                    "tail": tail,
                    "structure": structure,
                    "is_exact_target": is_target,
                    "canonical_groebner_signature": (
                        list(canonical_groebner_signature(quotient))
                        if is_target
                        else None
                    ),
                }
            )
            if ordinal % 50 == 0:
                print(
                    f"QPA {ordinal}/{len(prefix_flat_tails)}",
                    file=sys.stderr,
                    flush=True,
                )
    else:
        exact_tails = list(prefix_flat_tails)

    categories = collections.Counter()
    examples = {}
    residuals = []
    for tail in exact_tails:
        category, witness = classify(minimal, slots, tail)
        categories[category] += 1
        examples.setdefault(category, witness)
        if category == "qpa_residual":
            residuals.append({"tail": tail})

    total_raw_tails = 1 << len(slots)
    if stage_rows[-1]["input_branch_count"] > total_raw_tails:
        raise RuntimeError("stage branching exceeded the raw tail space")
    output = {
        "schema": (
            f"rank-two-dimension24-{args.profile.lower()}-gf2-"
            "staged-filtered-cover-v1"
        ),
        "status": "verified-computationally",
        "complete": bool(args.qpa),
        "scope": (
            "triangular partition of every reduced same-parity raw tail "
            f"assignment over the sole homogeneous orbit of {expected['label']}"
        ),
        "source": str(args.cost),
        "profile": args.profile,
        "label": expected["label"],
        "conventions": {
            "field": "GF(2)",
            "arrow_counts": list(ARROWS),
            "profile_layers": expected["layers"],
            "path_multiplication": "left-to-right",
            "tail_normal_form": (
                "arbitrary reduced tails in every later nonzero same-parity "
                "quotient layer"
            ),
            "stage_logic": (
                "introduce all tails landing in degree d, compute the exact "
                "two-sided ideal truncated through d, and retain precisely "
                "the prescribed profile-prefix dimension"
            ),
            "terminal_check": (
                "QPA full quotient dimension, admissibility, Loewy length, "
                "and Cartan matrix"
                if args.qpa
                else "not run"
            ),
            "cover_meaning": (
                "homogeneous stabilizers and lower cubic-arrow gauge are "
                "measured but not quotiented; all raw tails are partitioned"
            ),
        },
        "signature": serialize_signature(signature),
        "minimal_relation_dimensions": [
            [len(layer[0]), len(layer[1])] for layer in minimal
        ],
        "homogeneous": {
            "raw_flag_count": expected["raw_flags"],
            "orbit_count": 1,
            "stabilizer_order": len(stabilizer),
            "orbit_size": orbit_size,
        },
        "one_jump_pilot": {
            "tail_slot_count": len(one_jump_slots),
            "cubic_arrow_gauge_rank": len(one_jump_gauge),
            "gauge_cover_count": expected["one_jump_cover"],
            "warning": "not the complete multi-jump filtered cover",
        },
        "full_tail_cover": {
            "tail_slots": [asdict(slot) for slot in slots],
            "tail_slot_count": len(slots),
            "raw_tail_assignment_count": total_raw_tails,
            "stages": stage_rows,
            "prefix_flat_tail_count": len(prefix_flat_tails),
            "qpa_terminal_check_run": bool(args.qpa),
            "exact_target_raw_tail_count": len(exact_tails),
            "exclusive_target_categories": dict(sorted(categories.items())),
            "qpa_residual_raw_tail_count": len(residuals),
            "category_examples": examples,
        },
        "prefix_flat_tails": list(prefix_flat_tails),
        "exact_target_tails": exact_tails,
        "qpa_rows": qpa_rows,
        "residual_rows": residuals,
        "seconds": time.perf_counter() - started,
        "command": "uv run python " + shlex.join(sys.argv),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(
        json.dumps(
            {
                "profile": args.profile,
                "tail_slots": len(slots),
                "raw_tails": total_raw_tails,
                "stage_survivors": [
                    row["survivor_count"] for row in stage_rows
                ],
                "prefix_flat": len(prefix_flat_tails),
                "exact_target": len(exact_tails),
                "categories": dict(sorted(categories.items())),
                "residuals": len(residuals),
                "seconds": output["seconds"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
