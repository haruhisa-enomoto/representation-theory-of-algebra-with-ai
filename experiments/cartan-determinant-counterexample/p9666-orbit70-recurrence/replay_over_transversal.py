#!/usr/bin/env python3
"""Replay QPA on the exact four-point orbit-70 over-transversal."""

from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor
import importlib.metadata
import json
from pathlib import Path
import platform
import time
from typing import Any

from lib.cartan_rank_two.filtered_tail_rank import _reduced_binary_span
from lib.cartan_rank_two.gf2 import gf2_canonical_basis
from lib.cartan_rank_two.qpa import (
    gf2_multi_filtered_bipartite_qpa_quotient,
)

from fixture import ARROWS, MINIMAL_RELATION_LAYERS, slots


ROOT = Path(__file__).resolve().parents[3]
OUTPUT_DIR = (
    ROOT / "data/cartan-determinant-counterexample/p9666-orbit70-recurrence"
)
GAUGE = OUTPUT_DIR / "gauge_over_transversal.json"
OUTPUT = OUTPUT_DIR / "qpa_replay.json"


def _bit(value: Any) -> int:
    representative = value.representative
    if representative not in (0, 1):
        raise RuntimeError(f"unexpected GF(2) scalar {value!r}")
    return int(representative)


def _matrices(value: Any) -> list[list[list[int]]]:
    return [
        [[_bit(entry) for entry in row] for row in matrix]
        for matrix in value
    ]


def _gf2_rank(matrix: list[list[int]]) -> int:
    return len(
        gf2_canonical_basis(
            sum(int(entry) << column for column, entry in enumerate(row))
            for row in matrix
        )
    )


def _matmul(
    left: list[list[int]],
    right: list[list[int]],
) -> list[list[int]]:
    if not left:
        return []
    if len(left[0]) != len(right):
        raise ValueError("incompatible binary matrices")
    width = len(right[0]) if right else 0
    return [
        [
            sum(
                left[row][middle] * right[middle][column]
                for middle in range(len(right))
            )
            % 2
            for column in range(width)
        ]
        for row in range(len(left))
    ]


def _coordinate_pairing_ranks(target: Any) -> dict[str, int]:
    x0, x1, *ys = _matrices(target.arrow_matrices)
    forward_rows = [
        x0[row] + sum((_matmul(x1, y)[row] for y in ys), [])
        for row in range(len(x0))
    ]
    backward_rows = x0 + sum((_matmul(y, x1) for y in ys), [])
    forward_width = len(forward_rows[0])
    block = (
        [
            forward_rows[row] + x1[row]
            for row in range(len(forward_rows))
        ]
        + [[0] * forward_width + row for row in backward_rows]
    )
    rank_forward = _gf2_rank(forward_rows)
    rank_backward = _gf2_rank(backward_rows)
    rank_block = _gf2_rank(block)
    return {
        "rank_forward": rank_forward,
        "rank_backward": rank_backward,
        "rank_block": rank_block,
        "pairing_rank": rank_block - rank_forward - rank_backward,
    }


def _worker(tail: int) -> dict[str, object]:
    started = time.perf_counter()
    quotient = gf2_multi_filtered_bipartite_qpa_quotient(
        MINIMAL_RELATION_LAYERS,
        slots(),
        tail,
        ARROWS,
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
    cover0 = module.projective_cover()
    omega1 = cover0.kernel()
    cover1 = omega1.projective_cover()
    omega2 = cover1.kernel()
    forward = module.hom_basis_to(omega2)
    backward = omega2.hom_basis_to(module)
    endomorphisms = module.hom_basis_to(module)
    if (
        forward is None
        or backward is None
        or endomorphisms is None
        or len(endomorphisms) != 1
    ):
        raise RuntimeError("QPA rejected an orbit-70 Hom calculation")
    pairing_rows = []
    pairing_matrix = []
    for inclusion in forward:
        encoded = 0
        row = []
        for index, retraction in enumerate(backward):
            value = int(not inclusion.compose(retraction).is_zero)
            encoded |= value << index
            row.append(value)
        pairing_rows.append(encoded)
        pairing_matrix.append(row)
    pairing_rank = len(_reduced_binary_span(pairing_rows))
    coordinate_ranks = _coordinate_pairing_ranks(omega2)
    if coordinate_ranks["pairing_rank"] != pairing_rank:
        raise RuntimeError("QPA pairing and coordinate ranks disagree")
    return {
        "tail": tail,
        "quotient_dimension": int(quotient.dimension()),
        "module_dimension": [
            int(value) for value in module.dimension_vector
        ],
        "endomorphism_dimension": len(endomorphisms),
        "cover0_source_dimension": [
            int(value) for value in cover0.source.dimension_vector
        ],
        "omega1_dimension": [
            int(value) for value in omega1.dimension_vector
        ],
        "cover1_source_dimension": [
            int(value) for value in cover1.source.dimension_vector
        ],
        "omega2_dimension": [
            int(value) for value in omega2.dimension_vector
        ],
        "hom_dimensions": [len(forward), len(backward)],
        "composition_pairing": pairing_matrix,
        "composition_pairing_rank": pairing_rank,
        "coordinate_rank_formula": coordinate_ranks,
        "recurrence": pairing_rank > 0,
        "seconds": time.perf_counter() - started,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()
    if args.workers < 1:
        raise ValueError("--workers must be positive")

    started = time.perf_counter()
    gauge = json.loads(GAUGE.read_text())
    tails = tuple(gauge["coverage"]["representative_tails"])
    if tails != (0, 1 << 39, 16900, 16900 ^ (1 << 39)):
        raise RuntimeError("the gauge over-transversal changed")
    with ProcessPoolExecutor(max_workers=args.workers) as executor:
        records = list(executor.map(_worker, tails))
    expected = {
        "quotient_dimension": 36,
        "module_dimension": [1, 1],
        "endomorphism_dimension": 1,
        "cover0_source_dimension": [8, 9],
        "omega1_dimension": [7, 8],
        "cover1_source_dimension": [17, 19],
        "omega2_dimension": [10, 11],
        "hom_dimensions": [1, 2],
        "composition_pairing_rank": 1,
        "coordinate_rank_formula": {
            "rank_forward": 9,
            "rank_backward": 9,
            "rank_block": 19,
            "pairing_rank": 1,
        },
        "recurrence": True,
    }
    for record in records:
        if any(record[key] != value for key, value in expected.items()):
            raise RuntimeError(
                f"tail {record['tail']} failed the recurrence replay"
            )
    output = {
        "schema": "p9666-orbit70-qpa-over-transversal-v1",
        "orbit": 70,
        "field": "GF(2)",
        "module_side": "right",
        "path_multiplication": "left-to-right",
        "representative_count": len(records),
        "representatives": records,
        "pairing_rank_distribution": {"1": 4},
        "zero_pairing_count": 0,
        "software": {
            "python": platform.python_version(),
            "qpa_boundary": "Python import qpa",
            "qpa_package": (
                f"qpa-rust {importlib.metadata.version('qpa-rust')}"
            ),
        },
        "seconds": time.perf_counter() - started,
    }
    OUTPUT.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
