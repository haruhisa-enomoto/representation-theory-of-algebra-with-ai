#!/usr/bin/env python3
"""Compute the complete staged multi-jump ideal census for D24 P13."""

from __future__ import annotations

import argparse
import collections
import itertools
import json
import platform
import shlex
import sys
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two.d24_multitail import (  # noqa: E402
    MultiTailSlot,
    classify,
    filtered_relation_components,
    row_templates,
    truncated_dimension,
)


LABEL = "D24-S04-(2,2)-P13"
LAYERS = (
    (2, 2),
    (1, 3),
    (2, 2),
    (1, 2),
    (1, 1),
    (1, 1),
    (1, 1),
    (1, 0),
)
TERMINAL_DEGREE = 9
EXPECTED_ORBITS = 4
EXPECTED_FULL_COVER = 98_304


def extension_masks(indices):
    return tuple(
        sum(
            ((choice >> position) & 1) << slot_index
            for position, slot_index in enumerate(indices)
        )
        for choice in range(1 << len(indices))
    )


def expected_prefix_dimension(max_degree):
    return 2 + sum(
        sum(LAYERS[degree - 1])
        for degree in range(1, min(max_degree, len(LAYERS)) + 1)
    )


def deserialize_minimal(rows):
    return tuple(
        (tuple(map(int, row[0])), tuple(map(int, row[1]))) for row in rows
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--capacity", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--orbit-limit", type=int)
    args = parser.parse_args()

    started = time.perf_counter()
    capacity = json.loads(args.capacity.read_text())
    if (
        capacity["label"] != LABEL
        or capacity["homogeneous"]["raw_flag_count"] != 63
        or capacity["homogeneous"]["orbit_count"] != EXPECTED_ORBITS
        or capacity["complete_same_parity_cover_count"]
        != EXPECTED_FULL_COVER
    ):
        raise RuntimeError("capacity artifact has incompatible P13 scope")
    source_orbits = capacity["orbits"]
    if args.orbit_limit is not None:
        if args.orbit_limit <= 0:
            raise ValueError("--orbit-limit must be positive")
        source_orbits = source_orbits[: args.orbit_limit]

    orbit_rows = []
    aggregate_categories = collections.Counter()
    aggregate_terminal_flat = 0
    aggregate_raw_tails = 0
    aggregate_residuals = 0
    for source_orbit in source_orbits:
        orbit_started = time.perf_counter()
        minimal = deserialize_minimal(
            source_orbit["minimal_relation_layers"]
        )
        recorded_full = source_orbit["full_multi_jump"]
        slots = tuple(
            MultiTailSlot(**row) for row in recorded_full["tail_slots"]
        )
        if (
            len(slots) != recorded_full["tail_slot_count"]
            or 1 << len(slots)
            != recorded_full["raw_tail_assignment_count"]
        ):
            raise RuntimeError("multi-jump capacity reconstruction changed")

        candidates = (0,)
        stage_rows = []
        for degree in range(4, TERMINAL_DEGREE + 1):
            stage_started = time.perf_counter()
            new_indices = tuple(
                index
                for index, slot in enumerate(slots)
                if slot.target_degree == degree
            )
            masks = extension_masks(new_indices)
            input_count = len(candidates) * len(masks)
            templates = row_templates(minimal, slots, degree)
            expected = expected_prefix_dimension(degree)
            dimensions = collections.Counter()
            survivors = []
            for base, mask in itertools.product(candidates, masks):
                tail = base | mask
                dimension = truncated_dimension(templates, tail, degree)
                dimensions[dimension] += 1
                if dimension == expected:
                    survivors.append(tail)
                elif dimension > expected:
                    raise RuntimeError(
                        "a filtered quotient exceeded its homogeneous prefix"
                    )
            candidates = tuple(survivors)
            stage_rows.append(
                {
                    "degree": degree,
                    "new_tail_slot_indices": list(new_indices),
                    "new_tail_bit_count": len(new_indices),
                    "input_branch_count": input_count,
                    "expected_prefix_dimension": expected,
                    "truncated_dimension_distribution": {
                        str(key): value
                        for key, value in sorted(dimensions.items())
                    },
                    "survivor_count": len(candidates),
                    "ideal_row_template_count": len(templates),
                    "seconds": time.perf_counter() - stage_started,
                }
            )

        terminal_flat = candidates
        categories = collections.Counter()
        category_examples = {}
        residual_rows = []
        for tail in terminal_flat:
            category, witness = classify(minimal, slots, tail)
            categories[category] += 1
            category_examples.setdefault(category, witness)
            if category == "qpa_residual":
                residual_rows.append(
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

        raw_tail_count = 1 << len(slots)
        aggregate_raw_tails += raw_tail_count
        aggregate_terminal_flat += len(terminal_flat)
        aggregate_categories.update(categories)
        aggregate_residuals += len(residual_rows)
        orbit_rows.append(
            {
                "homogeneous_orbit": source_orbit[
                    "homogeneous_orbit"
                ],
                "raw_flag_weight": source_orbit["raw_flag_weight"],
                "homogeneous_stabilizer_order": source_orbit[
                    "homogeneous_stabilizer_order"
                ],
                "signature": source_orbit["signature"],
                "minimal_relation_layers": source_orbit[
                    "minimal_relation_layers"
                ],
                "minimal_relation_dimensions": source_orbit[
                    "minimal_relation_dimensions"
                ],
                "full_multi_jump": {
                    key: value
                    for key, value in recorded_full.items()
                    if key != "tail_slots"
                },
                "tail_slots": recorded_full["tail_slots"],
                "stages": stage_rows,
                "terminal_flat_tail_count": len(terminal_flat),
                "terminal_flat_tails": list(terminal_flat),
                "exclusive_structural_categories": dict(
                    sorted(categories.items())
                ),
                "category_examples": category_examples,
                "qpa_residual_raw_tail_count": len(residual_rows),
                "residual_rows": residual_rows,
                "seconds": time.perf_counter() - orbit_started,
            }
        )
        print(
            f"orbit {source_orbit['homogeneous_orbit']}: "
            f"{raw_tail_count} raw -> {len(terminal_flat)} terminal-flat -> "
            f"{len(residual_rows)} QPA residual",
            file=sys.stderr,
            flush=True,
        )

    complete = len(source_orbits) == EXPECTED_ORBITS
    output = {
        "schema": "rank-two-dimension24-p13-gf2-staged-census-v1",
        "status": "verified-computationally" if complete else "pilot",
        "complete": complete,
        "scope": (
            "every raw same-parity multi-jump tail over every exact "
            "homogeneous arrow-change orbit of D24 P13"
            if complete
            else f"first {len(source_orbits)} homogeneous P13 orbits"
        ),
        "label": LABEL,
        "source": str(args.capacity),
        "field": "GF(2)",
        "layers": [list(layer) for layer in LAYERS],
        "terminal_degree": TERMINAL_DEGREE,
        "counts": {
            "homogeneous_orbits": len(source_orbits),
            "covered_raw_homogeneous_flags": sum(
                row["raw_flag_weight"] for row in orbit_rows
            ),
            "representative_raw_multi_jump_tails": aggregate_raw_tails,
            "terminal_flat_raw_tails": aggregate_terminal_flat,
            "exclusive_structural_categories": dict(
                sorted(aggregate_categories.items())
            ),
            "qpa_residual_raw_tails": aggregate_residuals,
        },
        "orbits": orbit_rows,
        "conventions": {
            "field": "GF(2)",
            "arrow_counts": [2, 2],
            "path_multiplication": "left-to-right",
            "tail_normal_form": (
                "every reduced tail in every later nonzero same-parity "
                "quotient layer"
            ),
            "terminal_ideal_test": (
                "exact two-sided ideal through degree 9, where the target "
                "radical layer is zero"
            ),
        },
        "software": {"python": platform.python_version()},
        "seconds": time.perf_counter() - started,
        "command": "uv run python " + shlex.join(sys.argv),
    }
    if complete and aggregate_raw_tails != EXPECTED_FULL_COVER:
        raise RuntimeError("aggregate full-cover capacity changed")
    if complete and aggregate_terminal_flat != sum(
        sum(row["exclusive_structural_categories"].values())
        for row in orbit_rows
    ):
        raise RuntimeError("structural categories do not partition flat tails")
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["counts"], indent=2))


if __name__ == "__main__":
    main()
