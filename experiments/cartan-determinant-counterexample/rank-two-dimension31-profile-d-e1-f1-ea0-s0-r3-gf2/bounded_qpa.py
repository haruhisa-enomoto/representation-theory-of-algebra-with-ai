#!/usr/bin/env python3
"""Bounded right-global-dimension gate for the final profile-D residuals."""

from __future__ import annotations

import argparse
import collections
import json
import shlex
import sys
import time
from importlib.metadata import version
from pathlib import Path

import qpa


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.bounded_global_dimension_qpa import (  # noqa: E402
    bounded_right_global_dimension,
)
from lib.cartan_rank_two import (  # noqa: E402
    GF2BipartiteCubicLineContext,
    gf2_bipartite_tail_slots,
    gf2_filtered_bipartite_qpa_quotient,
    gf2_minimal_bipartite_relation_layers,
    gf2_standard_basis,
    gf2_tensor_subspace,
)


CONTEXT = GF2BipartiteCubicLineContext((2, 4))
ARROWS = (2, 4)
X = gf2_standard_basis(2)
A = (1,)
TARGET_CARTAN = [[6, 5], [11, 9]]
BOUND = 4


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--flags", required=True, type=Path)
    parser.add_argument("--qpa-filter", required=True, type=Path)
    parser.add_argument("--gradings", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    return parser.parse_args()


def signature(q_value: int, row: dict[str, object]):
    e_space = tuple(int(value) for value in row["e_space"])
    f_space = tuple(int(value) for value in row["f_space"])
    p_space = tuple(int(value) for value in row["p_space"])
    w0 = gf2_tensor_subspace(A, (q_value,), 32)
    return (
        CONTEXT.h1,
        (e_space, f_space),
        (p_space, (q_value,)),
        (w0, gf2_tensor_subspace((q_value,), X, 2)),
        (gf2_tensor_subspace(w0, X, 2), ()),
    )


def main() -> None:
    args = parse_args()
    started = time.perf_counter()
    flags = json.loads(args.flags.read_text())
    qpa_filter = json.loads(args.qpa_filter.read_text())
    gradings = json.loads(args.gradings.read_text())

    flag_rows = {}
    flag_index = 0
    for cubic_row in flags["rows"]:
        q_value = int(cubic_row["q"])
        for flag_row in cubic_row["representatives"]:
            flag_index += 1
            flag_rows[flag_index] = (q_value, flag_row)
    if flag_index != flags["scope"]["homogeneous_flag_orbits"]:
        raise RuntimeError("homogeneous flag count changed")

    qpa_residuals = [
        (int(row["flag_index"]), int(row["q"]), int(tail))
        for row in qpa_filter["rows"]
        for tail in row["valid_residual_class_representatives"]
    ]
    if len(qpa_residuals) != int(
        qpa_filter["counts"].get("valid_residual_classes", 0)
    ):
        raise RuntimeError("QPA residual count changed")
    graded = {
        (
            int(row["flag_index"]),
            int(row["q"]),
            int(row["canonical_tail_bits"]),
        )
        for row in gradings["witnesses"]
    }
    if len(graded) != int(
        gradings["counts"].get("positive_weight_classes", 0)
    ):
        raise RuntimeError("positive-weight witness count changed")
    if not graded.issubset(set(qpa_residuals)):
        raise RuntimeError("grading witness is not a QPA target residual")
    residuals = [row for row in qpa_residuals if row not in graded]
    expected_ungraded = {
        (
            int(row["flag_index"]),
            int(row["q"]),
            int(row["canonical_tail_bits"]),
        )
        for row in gradings["ungraded"]
    }
    if set(residuals) != expected_ungraded:
        raise RuntimeError("grading residual partition changed")

    statuses: collections.Counter[str] = collections.Counter()
    rows = []
    for residual_index, (
        current_index,
        expected_q,
        tail,
    ) in enumerate(residuals, start=1):
        case_started = time.perf_counter()
        q_value, flag_row = flag_rows[current_index]
        if q_value != expected_q:
            raise RuntimeError("QPA residual cubic type changed")
        sig = signature(q_value, flag_row)
        minimal = gf2_minimal_bipartite_relation_layers(sig[:3], ARROWS)
        slots = gf2_bipartite_tail_slots(sig, minimal, ARROWS)
        quotient = gf2_filtered_bipartite_qpa_quotient(
            minimal,
            slots,
            tail,
            ARROWS,
        )
        dimension_value = quotient.dimension()
        dimension = (
            int(dimension_value) if dimension_value is not None else None
        )
        admissible = bool(quotient.is_admissible)
        loewy_length = int(quotient.loewy_length) if admissible else None
        raw_cartan = (
            qpa.QuiverAlgebra.from_quotient_algebra(
                quotient
            ).cartan_matrix()
            if admissible
            else None
        )
        repository_cartan = (
            [list(row) for row in zip(*raw_cartan, strict=True)]
            if raw_cartan is not None
            else None
        )
        if (
            dimension != 31
            or not admissible
            or loewy_length != 6
            or repository_cartan != TARGET_CARTAN
        ):
            raise RuntimeError("residual no longer passes the QPA profile gate")

        decision = bounded_right_global_dimension(quotient, bound=BOUND)
        statuses[decision.status] += 1
        decision_record = decision.to_dict()
        rows.append(
            {
                "residual_index": residual_index,
                "flag_index": current_index,
                "q": q_value,
                "tail_bits": tail,
                "quotient_dimension": dimension,
                "admissible": admissible,
                "loewy_length": loewy_length,
                "repository_cartan": repository_cartan,
                "decision": decision_record,
                "runtime_seconds": time.perf_counter() - case_started,
            }
        )
        print(
            json.dumps(
                {
                    "residual_index": residual_index,
                    "flag_index": current_index,
                    "q": q_value,
                    "tail_bits": tail,
                    "decision": decision.status,
                    "witness": decision_record["witness"],
                }
            ),
            flush=True,
        )

    flags_schema = str(flags["schema"])
    if not flags_schema.endswith("-homogeneous-v1"):
        raise RuntimeError("homogeneous input has an incompatible schema")
    result = {
        "schema": (
            flags_schema.removesuffix("-homogeneous-v1")
            + "-bounded-qpa-v1"
        ),
        "status": "verified-computationally",
        "invariant_stratum": flags["invariant_stratum"],
        "engine": {
            "boundary": "Python qpa bindings",
            "package": "qpa-rust",
            "version": version("qpa-rust"),
            "coefficient_field": "GF(2)",
            "module_side": "right",
            "presentation_convention": (
                "repository left-to-right alternating paths translated by "
                "lib.cartan_rank_two.gf2_filtered_bipartite_qpa_quotient"
            ),
        },
        "inputs": [
            args.flags.name,
            args.qpa_filter.name,
            args.gradings.name,
        ],
        "bound": BOUND,
        "counts": {
            "qpa_target_residual_classes": len(qpa_residuals),
            "positive_weight_classes": len(graded),
            "bounded_resolution_classes": len(rows),
            "status_distribution": dict(sorted(statuses.items())),
        },
        "rows": rows,
        "runtime_seconds": time.perf_counter() - started,
        "command": "uv run python " + shlex.join(sys.argv),
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result["counts"], indent=2))
    print(json.dumps({"runtime_seconds": result["runtime_seconds"]}, indent=2))


if __name__ == "__main__":
    main()
