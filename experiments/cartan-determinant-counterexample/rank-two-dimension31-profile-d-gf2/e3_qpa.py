#!/usr/bin/env python3
"""QPA admissibility audit of every valid profile-D e-rank-three class."""

from __future__ import annotations

import argparse
import collections
import json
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


CONTEXT = GF2BipartiteCubicLineContext((2, 4))
ARROWS = (2, 4)
X = gf2_standard_basis(2)
A = (1,)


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
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--flags",
        type=Path,
        required=True,
        help="e-rank-three homogeneous-flag census",
    )
    parser.add_argument(
        "--validity",
        type=Path,
        required=True,
        help="PBW-flatness census for the same flags",
    )
    parser.add_argument(
        "--output",
        type=Path,
        required=True,
        help="output path for the QPA quotient audit",
    )
    args = parser.parse_args()

    started = time.perf_counter()
    flags = json.loads(args.flags.read_text())
    validity = json.loads(args.validity.read_text())
    validity_by_flag = {
        int(row["flag_index"]): row for row in validity["rows"]
    }
    rows = []
    counts: collections.Counter[str] = collections.Counter()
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
            for class_index, tail_bits in enumerate(
                validity_by_flag[flag_index][
                    "valid_class_representatives"
                ],
                start=1,
            ):
                quotient = gf2_filtered_bipartite_qpa_quotient(
                    minimal,
                    slots,
                    int(tail_bits),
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
                if (
                    dimension != 31
                    or not admissible
                    or loewy_length != 6
                    or repository_cartan != [[6, 5], [11, 9]]
                ):
                    raise RuntimeError(
                        "QPA rejected a purported valid profile-D class"
                    )
                counts["verified"] += 1
                rows.append(
                    {
                        "flag_index": flag_index,
                        "class_index": class_index,
                        "tail_bits": int(tail_bits),
                        "dimension": dimension,
                        "admissible": admissible,
                        "loewy_length": loewy_length,
                        "qpa_raw_cartan": raw_cartan,
                        "repository_cartan": repository_cartan,
                    }
                )

    expected = validity["counts"]["valid_tail_gauge_classes"]
    if counts["verified"] != expected:
        raise RuntimeError("QPA audit count disagrees with validity census")
    result = {
        "schema": "rank2-d31-profile-d-e3-qpa-v1",
        "status": "verified-computationally",
        "engine": {
            "package": "qpa",
            "version": "0.1.0",
            "field": "GF(2)",
            "path_convention": (
                "repository left-to-right alternating paths translated by "
                "lib.cartan_rank_two.gf2_filtered_bipartite_qpa_quotient"
            ),
            "module_side": "none (quotient and Cartan audit only)",
        },
        "inputs": [str(args.flags), str(args.validity)],
        "counts": {
            "valid_tail_gauge_classes": expected,
            "qpa_verified": counts["verified"],
            "admissible_dimension_31_loewy_6_cartan_target": counts[
                "verified"
            ],
        },
        "rows": rows,
        "runtime_seconds": time.perf_counter() - started,
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result["counts"], indent=2))
    print(json.dumps({"runtime_seconds": result["runtime_seconds"]}, indent=2))


if __name__ == "__main__":
    main()
