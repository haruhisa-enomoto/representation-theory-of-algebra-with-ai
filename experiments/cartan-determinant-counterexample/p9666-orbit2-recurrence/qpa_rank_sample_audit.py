#!/usr/bin/env python3
"""Targeted source-faithful QPA audit of the symbolic orbit-2 rank proof."""

from __future__ import annotations

import argparse
from collections import Counter
import importlib.metadata
import importlib.util
import json
from pathlib import Path
import platform
import random
import sys
import time
from typing import Any


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
PROOF = HERE / "symbolic_rank.py"
spec = importlib.util.spec_from_file_location("orbit2_residual_rank", PROOF)
if spec is None or spec.loader is None:
    raise RuntimeError("could not load the symbolic rank proof")
proof = importlib.util.module_from_spec(spec)
spec.loader.exec_module(proof)

sys.path.insert(0, str(ROOT))
import _shared  # noqa: E402

from lib.cartan_rank_two.filtered_tail_rank import (  # noqa: E402
    _reduced_binary_span,
)
from lib.cartan_rank_two.qpa import (  # noqa: E402
    gf2_multi_filtered_bipartite_qpa_quotient,
)


def bit(value: Any) -> int:
    representative = value.representative
    if representative not in (0, 1):
        raise RuntimeError("an entry left GF(2)")
    return int(representative)


def matrices(value: Any) -> list[list[list[int]]]:
    return [
        [[bit(entry) for entry in row] for row in matrix]
        for matrix in value
    ]


def rank(matrix: list[list[int]]) -> int:
    return len(
        _reduced_binary_span(
            sum(entry << column for column, entry in enumerate(row))
            for row in matrix
        )
    )


def matmul(
    left: list[list[int]],
    right: list[list[int]],
) -> list[list[int]]:
    return [
        [
            sum(
                left[row][middle] * right[middle][column]
                for middle in range(len(right))
            )
            & 1
            for column in range(len(right[0]))
        ]
        for row in range(len(left))
    ]


def coordinate_ranks(target: Any) -> tuple[int, int, int]:
    x0, x1, *ys = matrices(target.arrow_matrices)
    c_matrix = [
        x0[row] + sum((matmul(x1, y)[row] for y in ys), [])
        for row in range(len(x0))
    ]
    d_matrix = x0 + sum((matmul(y, x1) for y in ys), [])
    t_matrix = (
        [
            c_matrix[row] + x1[row]
            for row in range(len(c_matrix))
        ]
        + [[0] * len(c_matrix[0]) + row for row in d_matrix]
    )
    return rank(c_matrix), rank(d_matrix), rank(t_matrix)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=_shared.DEFAULT_OUTPUT_DIR,
    )
    args = parser.parse_args()
    started = time.perf_counter()
    tail_expressions, parameter_count = proof.flat_tail_expressions(
        args.output_dir
    )
    max_degree = 9
    echelon, pivot_columns, _relation_audit = proof.relation_echelon(
        tail_expressions,
        max_degree,
    )
    basis, quotient_index = proof.construct_quotient_basis(
        pivot_columns,
        max_degree,
    )
    presentation = proof.build_presentation_matrices(
        basis,
        quotient_index,
        echelon,
        max_degree,
    )
    c_matrix, d_matrix, t_matrix, _omega2 = proof.ordinary_blocks(
        presentation
    )
    rng = random.Random(0x966602)
    assignments = {
        0,
        (1 << parameter_count) - 1,
        0x155555 & ((1 << parameter_count) - 1),
        0x2AAAAA & ((1 << parameter_count) - 1),
        *(1 << index for index in range(parameter_count)),
        *(rng.randrange(1 << parameter_count) for _ in range(16)),
    }
    rows = []
    distribution: Counter[tuple[int, int, int]] = Counter()
    for assignment in sorted(assignments):
        tail = sum(
            proof.evaluate(poly, assignment) << slot
            for slot, poly in enumerate(tail_expressions)
        )
        quotient = gf2_multi_filtered_bipartite_qpa_quotient(
            proof.fixture.MINIMAL_RELATION_LAYERS,
            proof.fixture.slots(),
            tail,
            proof.fixture.ARROWS,
        )
        module = quotient.module_from_integer_matrices(
            [1, 1],
            [
                ("x0", [[0]]),
                ("x1", [[1]]),
                ("y0", [[0]]),
                ("y1", [[0]]),
                ("y2", [[0]]),
                ("y3", [[0]]),
            ],
        )
        omega2 = module.first_syzygy().first_syzygy()
        qpa_ranks = coordinate_ranks(omega2)
        symbolic_ranks = (
            proof.binary_rank_at(c_matrix, assignment),
            proof.binary_rank_at(d_matrix, assignment),
            proof.binary_rank_at(t_matrix, assignment),
        )
        if int(quotient.dimension()) != 36:
            raise RuntimeError("a sampled quotient left dimension 36")
        if list(map(int, omega2.dimension_vector)) != [10, 11]:
            raise RuntimeError("a sampled second syzygy changed dimension")
        if qpa_ranks != symbolic_ranks:
            raise RuntimeError(
                f"rank disagreement at {assignment}: "
                f"QPA={qpa_ranks}, symbolic={symbolic_ranks}"
            )
        distribution[qpa_ranks] += 1
        rows.append(
            {
                "assignment": assignment,
                "tail": tail,
                "ranks": list(qpa_ranks),
            }
        )
    output = {
        "schema": "p9666-orbit2-symbolic-rank-qpa-sample-audit-v1",
        "source": proof.fixture.source_block(),
        "field": "GF(2)",
        "module_side": "right",
        "path_multiplication": "left-to-right",
        "sample_count": len(rows),
        "sample_design": (
            "zero, all-one, two alternating masks, all 22 coordinate "
            "directions, and 16 deterministic pseudorandom assignments"
        ),
        "all_quotient_dimensions": 36,
        "all_omega2_dimension_vectors": [10, 11],
        "all_symbolic_ranks_match_qpa": True,
        "rank_distribution": {
            ",".join(map(str, key)): value
            for key, value in sorted(distribution.items())
        },
        "samples": rows,
        "software": {
            "python": platform.python_version(),
            "qpa_boundary": "Python import qpa",
            "qpa_package": (
                f"qpa-rust {importlib.metadata.version('qpa-rust')}"
            ),
        },
        "seconds": time.perf_counter() - started,
    }
    path = args.output_dir / "qpa_rank_sample_audit.json"
    path.write_text(
        json.dumps(output, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(json.dumps({key: value for key, value in output.items() if key != "samples"}, indent=2))


if __name__ == "__main__":
    main()
