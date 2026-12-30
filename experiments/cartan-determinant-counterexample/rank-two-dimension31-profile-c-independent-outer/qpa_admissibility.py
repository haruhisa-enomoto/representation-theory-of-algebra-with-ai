#!/usr/bin/env python3
"""QPA structural check of every profile-flat D31 tail/gauge representative."""

from __future__ import annotations

import argparse
import json
import sys
import time
from collections import Counter
from pathlib import Path

import qpa


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    gf2_apply_linear_map,
    gf2_bipartite_tail_slots,
    gf2_filtered_bipartite_qpa_quotient,
    gf2_minimal_bipartite_relation_layers,
)


ARROWS = (2, 4)
TARGET_CARTAN = [[6, 5], [11, 9]]


def transpose(matrix: list[list[int]]) -> list[list[int]]:
    return [list(column) for column in zip(*matrix, strict=True)]


def deserialize_signature(row: dict) -> tuple:
    return tuple(
        (tuple(layer[0]), tuple(layer[1]))
        for layer in row["signature"]
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--homogeneous", required=True, type=Path)
    parser.add_argument("--tail-spaces", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    started = time.perf_counter()
    homogeneous = json.loads(args.homogeneous.read_text(encoding="utf-8"))
    tail_spaces = json.loads(args.tail_spaces.read_text(encoding="utf-8"))
    flag_by_index = {
        int(row["flag_index"]): row
        for row in homogeneous["homogeneous_flags"]
    }

    totals = Counter()
    rows = []
    for tail_row in tail_spaces["rows"]:
        flag_index = int(tail_row["flag_index"])
        signature = deserialize_signature(flag_by_index[flag_index])
        minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
        slots = gf2_bipartite_tail_slots(
            signature,
            minimal,
            ARROWS,
            relation_degrees=(2, 3),
        )
        quotient_basis = tuple(tail_row["admissible_mod_gauge_basis"])
        class_count = 1 << len(quotient_basis)
        class_rows = []
        flag_totals = Counter()
        for coordinates in range(class_count):
            tail_bits = gf2_apply_linear_map(quotient_basis, coordinates)
            quotient = gf2_filtered_bipartite_qpa_quotient(
                minimal,
                slots,
                tail_bits,
                ARROWS,
            )
            dimension_value = quotient.dimension()
            dimension = (
                int(dimension_value)
                if dimension_value is not None
                else None
            )
            admissible = (
                bool(quotient.is_admissible)
                if dimension is not None
                else False
            )
            repository_cartan = None
            loewy_length = None
            if admissible:
                raw_cartan = qpa.QuiverAlgebra.from_quotient_algebra(
                    quotient
                ).cartan_matrix()
                repository_cartan = transpose(raw_cartan)
                loewy_length = int(quotient.loewy_length)
            valid = (
                dimension == 31
                and admissible
                and repository_cartan == TARGET_CARTAN
                and loewy_length == 6
            )
            status = "valid" if valid else "invalid"
            totals[status] += 1
            flag_totals[status] += 1
            class_rows.append(
                {
                    "tail_bits": tail_bits,
                    "dimension": dimension,
                    "is_admissible": admissible,
                    "repository_cartan": repository_cartan,
                    "loewy_length": loewy_length,
                    "status": status,
                }
            )
        rows.append(
            {
                "flag_index": flag_index,
                "profile_flat_gauge_class_count": class_count,
                "status_counts": dict(sorted(flag_totals.items())),
                "classes": class_rows,
            }
        )

    result = {
        "schema": "rank2-d31-profile-c-independent-qpa-admissibility-v1",
        "status": "verified-computationally",
        "scope": (
            "all 132 profile-flat representatives modulo the six-dimensional "
            "cubic-arrow gauge, before graded stabilizer reduction"
        ),
        "engine": (
            "qpa 0.1.0 Python binding (source-faithful Rust QPA port)"
        ),
        "preflight": (
            "uv run python tools/research_preflight.py --profile qpa; passed"
        ),
        "field": "GF(2)",
        "module_side": "not applicable; structural quotient check only",
        "presentation_convention": (
            "bipartite paths encoded left-to-right; relations have degree "
            "2+4 or 3+5 components"
        ),
        "checked_class_count": sum(totals.values()),
        "status_counts": dict(sorted(totals.items())),
        "rows": rows,
        "runtime_seconds": time.perf_counter() - started,
    }
    if result["checked_class_count"] != 132 or result["status_counts"] != {
        "valid": 132
    }:
        raise RuntimeError("QPA did not validate the complete 132-class box")
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(
        json.dumps(
            {
                "checked_class_count": result["checked_class_count"],
                "status_counts": result["status_counts"],
                "runtime_seconds": result["runtime_seconds"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
