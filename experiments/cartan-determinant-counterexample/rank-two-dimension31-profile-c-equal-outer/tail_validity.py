#!/usr/bin/env python3
"""Exact linear PBW-flat tail spaces for the D31 equal-outer GF(2) box."""

from __future__ import annotations

import argparse
import collections
import importlib.util
import json
import sys
import time
from dataclasses import asdict
from pathlib import Path


ROOT = next(
    candidate
    for candidate in Path(__file__).resolve().parents
    if (candidate / "pyproject.toml").is_file()
)
sys.path.insert(0, str(ROOT))
SOURCE = (
    ROOT
    / "experiments"
    / "cartan-determinant-counterexample"
    / "rank-two-dimension31-profile-c-independent-outer"
    / "tail_validity.py"
)
SPEC = importlib.util.spec_from_file_location("d31_flatness_shared", SOURCE)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("could not load the D31 flatness helpers")
SHARED = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = SHARED
SPEC.loader.exec_module(SHARED)

from lib.cartan_rank_two import (  # noqa: E402
    gf2_bipartite_arrow_lift_gauge_basis,
    gf2_bipartite_tail_slots,
    gf2_complement_basis,
    gf2_minimal_bipartite_relation_layers,
    gf2_nullspace,
)


ARROWS = (2, 4)


def dot(left: int, right: int) -> int:
    return (left & right).bit_count() & 1


def deserialize_signature(row):
    return tuple(
        (tuple(layer[0]), tuple(layer[1]))
        for layer in row["signature"]
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--homogeneous", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    started = time.perf_counter()
    source = json.loads(args.homogeneous.read_text(encoding="utf-8"))

    rows = []
    slot_distribution = collections.Counter()
    gauge_distribution = collections.Counter()
    equation_distribution = collections.Counter()
    quotient_distribution = collections.Counter()
    total_upper_classes = 0
    total_flat_classes = 0
    total_raw_flat = 0
    for flag in source["homogeneous_flags"]:
        signature = deserialize_signature(flag)
        minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
        slots = gf2_bipartite_tail_slots(
            signature,
            minimal,
            ARROWS,
            relation_degrees=(2, 3),
        )
        equations = SHARED.obstruction_equations(signature, minimal, slots)
        admissible = gf2_nullspace(equations, len(slots))
        gauge = gf2_bipartite_arrow_lift_gauge_basis(
            signature,
            ARROWS,
            slots,
        )
        if any(
            dot(equation, vector)
            for equation in equations
            for vector in gauge
        ):
            raise RuntimeError("arrow gauge violates the PBW equations")
        quotient = gf2_complement_basis(admissible, gauge)
        upper_dimension = len(slots) - len(gauge)
        quotient_dimension = len(quotient)
        slot_distribution[len(slots)] += 1
        gauge_distribution[len(gauge)] += 1
        equation_distribution[len(equations)] += 1
        quotient_distribution[quotient_dimension] += 1
        total_upper_classes += 1 << upper_dimension
        total_flat_classes += 1 << quotient_dimension
        total_raw_flat += 1 << len(admissible)
        rows.append(
            {
                "flag_index": flag["flag_index"],
                "tail_slots": [asdict(slot) for slot in slots],
                "minimal_relation_dimensions": [
                    [len(layer[0]), len(layer[1])] for layer in minimal
                ],
                "tail_slot_count": len(slots),
                "obstruction_equations": list(equations),
                "obstruction_rank": len(equations),
                "admissible_basis": list(admissible),
                "admissible_dimension": len(admissible),
                "gauge_basis": list(gauge),
                "gauge_rank": len(gauge),
                "admissible_mod_gauge_basis": list(quotient),
                "admissible_mod_gauge_dimension": quotient_dimension,
                "upper_mod_gauge_dimension": upper_dimension,
                "flat_gauge_class_count": 1 << quotient_dimension,
            }
        )

    result = {
        "schema": "rank2-d31-profile-c-equal-flatness-v1",
        "status": "verified-computationally",
        "scope": (
            "all true homogeneous flags in the D31 profile-C equal-outer "
            "GF(2) box; quadratic-to-quartic and cubic-to-quintic tails"
        ),
        "criterion": (
            "all dependencies among degree-three leading ideal generators "
            "have zero induced H5 class"
        ),
        "homogeneous_flag_count": len(rows),
        "tail_slot_count_distribution": dict(sorted(slot_distribution.items())),
        "gauge_rank_distribution": dict(sorted(gauge_distribution.items())),
        "obstruction_rank_distribution": dict(
            sorted(equation_distribution.items())
        ),
        "flat_mod_gauge_dimension_distribution": dict(
            sorted(quotient_distribution.items())
        ),
        "naive_tail_gauge_class_upper_count": total_upper_classes,
        "total_flat_gauge_classes_before_stabilizers": total_flat_classes,
        "total_raw_flat_tails_over_flag_representatives": total_raw_flat,
        "rows": rows,
        "runtime_seconds": time.perf_counter() - started,
    }
    expected = {
        "homogeneous_flag_count": 174,
        "tail_slot_count_distribution": {14: 69, 18: 105},
        "gauge_rank_distribution": {3: 123, 5: 51},
        "obstruction_rank_distribution": {
            7: 14,
            8: 40,
            9: 14,
            10: 91,
            11: 15,
        },
        "flat_mod_gauge_dimension_distribution": {
            0: 15,
            2: 14,
            3: 84,
            5: 47,
            6: 7,
            8: 7,
        },
        "naive_tail_gauge_class_upper_count": 2_328_576,
        "total_flat_gauge_classes_before_stabilizers": 4_487,
        "total_raw_flat_tails_over_flag_representatives": 55_096,
    }
    if any(result[key] != value for key, value in expected.items()):
        raise RuntimeError("the exact equal-outer PBW census changed")
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(
        json.dumps(
            {
                key: result[key]
                for key in (
                    "homogeneous_flag_count",
                    "tail_slot_count_distribution",
                    "gauge_rank_distribution",
                    "obstruction_rank_distribution",
                    "flat_mod_gauge_dimension_distribution",
                    "naive_tail_gauge_class_upper_count",
                    "total_flat_gauge_classes_before_stabilizers",
                    "total_raw_flat_tails_over_flag_representatives",
                    "runtime_seconds",
                )
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
