#!/usr/bin/env python3
"""QPA-filter every truncated-valid class to the actual profile-D quotient."""

from __future__ import annotations

import argparse
import collections
import json
import shlex
import sys
import time
from pathlib import Path

import qpa


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    GF2BipartiteCubicLineContext,
    gf2_bipartite_tail_slots,
    gf2_filtered_bipartite_qpa_quotient,
    gf2_minimal_bipartite_relation_layers,
    gf2_standard_basis,
    gf2_tensor_subspace,
)


HERE = Path(__file__).resolve().parent
DATA = ROOT / "data/cartan-determinant-counterexample"
CONTEXT = GF2BipartiteCubicLineContext((2, 4))
ARROWS = (2, 4)
X = gf2_standard_basis(2)
A = (1,)
TARGET_CARTAN = [[6, 5], [11, 9]]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--flags",
        type=Path,
        default=(
            DATA
            / "rank-two-dimension31-profile-d-e2-f2-ea2-s2-r4-gf2-"
            "homogeneous.json"
        ),
    )
    parser.add_argument(
        "--validity",
        type=Path,
        default=(
            DATA
            / "rank-two-dimension31-profile-d-e2-f2-ea2-s2-r4-gf2-"
            "direct-validity.json"
        ),
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=(
            DATA
            / "rank-two-dimension31-profile-d-e2-f2-ea2-s2-r4-gf2-"
            "qpa-filter.json"
        ),
    )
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
    validity = json.loads(args.validity.read_text())
    validity_by_flag = {
        int(row["flag_index"]): row for row in validity["rows"]
    }
    rows = []
    rejection_signatures: collections.Counter[str] = collections.Counter()
    totals: collections.Counter[str] = collections.Counter()
    flag_index = 0
    for cubic_row in flags["rows"]:
        q_value = int(cubic_row["q"])
        for flag_row in cubic_row["representatives"]:
            flag_index += 1
            sig = signature(q_value, flag_row)
            minimal = gf2_minimal_bipartite_relation_layers(
                sig[:3],
                ARROWS,
            )
            slots = gf2_bipartite_tail_slots(sig, minimal, ARROWS)
            direct_row = validity_by_flag[flag_index]
            direct_residual = {
                int(value)
                for value in direct_row[
                    "valid_residual_class_representatives"
                ]
            }
            target = []
            target_residual = []
            rejected = []
            for tail_bits in direct_row["valid_class_representatives"]:
                tail = int(tail_bits)
                totals["truncated_valid_classes"] += 1
                quotient = gf2_filtered_bipartite_qpa_quotient(
                    minimal,
                    slots,
                    tail,
                    ARROWS,
                )
                dimension_value = quotient.dimension()
                dimension = (
                    int(dimension_value)
                    if dimension_value is not None
                    else None
                )
                admissible = bool(quotient.is_admissible)
                loewy_length = (
                    int(quotient.loewy_length) if admissible else None
                )
                raw_cartan = (
                    qpa.QuiverAlgebra.from_quotient_algebra(
                        quotient
                    ).cartan_matrix()
                    if admissible
                    else None
                )
                repository_cartan = (
                    [
                        list(row)
                        for row in zip(*raw_cartan, strict=True)
                    ]
                    if raw_cartan is not None
                    else None
                )
                is_target = (
                    dimension == 31
                    and admissible
                    and loewy_length == 6
                    and repository_cartan == TARGET_CARTAN
                )
                if is_target:
                    target.append(tail)
                    totals["qpa_target_classes"] += 1
                    if tail in direct_residual:
                        target_residual.append(tail)
                        totals["valid_residual_classes"] += 1
                    else:
                        totals["valid_top_socle_classes"] += 1
                else:
                    signature_key = json.dumps(
                        {
                            "dimension": dimension,
                            "admissible": admissible,
                            "loewy_length": loewy_length,
                            "repository_cartan": repository_cartan,
                        },
                        sort_keys=True,
                    )
                    rejection_signatures[signature_key] += 1
                    rejected.append(
                        {
                            "tail_bits": tail,
                            "dimension": dimension,
                            "admissible": admissible,
                            "loewy_length": loewy_length,
                            "repository_cartan": repository_cartan,
                        }
                    )
            rows.append(
                {
                    "flag_index": flag_index,
                    "q": q_value,
                    "truncated_valid_classes": len(
                        direct_row["valid_class_representatives"]
                    ),
                    "valid_tail_gauge_classes": len(target),
                    "valid_top_socle_classes": (
                        len(target) - len(target_residual)
                    ),
                    "valid_residual_classes": len(target_residual),
                    "valid_class_representatives": target,
                    "valid_residual_class_representatives": target_residual,
                    "rejected_classes": rejected,
                }
            )
        print(
            json.dumps(
                {
                    "q": q_value,
                    "processed_flags": flag_index,
                    "truncated_valid": totals["truncated_valid_classes"],
                    "qpa_target": totals["qpa_target_classes"],
                }
            ),
            flush=True,
        )

    if totals["truncated_valid_classes"] != validity["counts"][
        "valid_tail_gauge_classes"
    ]:
        raise RuntimeError("truncated-valid input count changed")
    counts = {
        **dict(totals),
        "qpa_rejected_classes": (
            totals["truncated_valid_classes"]
            - totals["qpa_target_classes"]
        ),
    }
    flags_schema = str(flags["schema"])
    if not flags_schema.endswith("-homogeneous-v1"):
        raise RuntimeError("homogeneous input has an incompatible schema")
    result = {
        "schema": (
            flags_schema.removesuffix("-homogeneous-v1") + "-qpa-filter-v1"
        ),
        "status": "verified-computationally",
        "invariant_stratum": flags["invariant_stratum"],
        "engine": {
            "package": "qpa",
            "version": "0.1.0",
            "field": "GF(2)",
            "path_convention": (
                "repository left-to-right alternating paths translated by "
                "lib.cartan_rank_two.gf2_filtered_bipartite_qpa_quotient"
            ),
            "module_side": "none (quotient and Cartan filter only)",
        },
        "inputs": [args.flags.name, args.validity.name],
        "counts": counts,
        "rejection_signature_distribution": [
            {
                "signature": json.loads(signature_key),
                "count": count,
            }
            for signature_key, count in sorted(rejection_signatures.items())
        ],
        "rows": rows,
        "runtime_seconds": time.perf_counter() - started,
        "command": "uv run python " + shlex.join(sys.argv),
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(counts, indent=2))
    print(json.dumps({"runtime_seconds": result["runtime_seconds"]}, indent=2))


if __name__ == "__main__":
    main()
