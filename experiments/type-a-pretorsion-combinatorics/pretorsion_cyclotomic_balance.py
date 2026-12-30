#!/usr/bin/env python3
"""Audit parity and cubic balance for type-A pretorsion middle size.

For H_n(q)=sum_(pretorsion pairs) q^|middle|, the all-rank proof gives

    H_n(-1)=1,
    H_n(q)=(1-nq)(1+q)^n modulo q^2+q+1.

This verifier checks both identities against every stored exact q-Gandhi row
and checks the terrain-side signed survivor through the closed terrain scope.
"""

from __future__ import annotations

import argparse
from datetime import datetime
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import platform
import time


ROOT = Path(__file__).resolve().parents[2]
MIDDLE_DATA = (
    ROOT
    / "data/type-a-pretorsion-combinatorics/middle_graded_linear_a_v1.json"
)
SPEC = spec_from_file_location(
    "terrain_edge_q_gandhi",
    ROOT
    / "experiments/type-a-pretorsion-combinatorics/terrain_edge_q_gandhi.py",
)
assert SPEC and SPEC.loader
TQ = module_from_spec(SPEC)
SPEC.loader.exec_module(TQ)


def cubic_multiply(left: tuple[int, int], right: tuple[int, int]) -> tuple[int, int]:
    """Multiply a+bq modulo q^2+q+1."""

    a, b = left
    c, d = right
    return a * c - b * d, a * d + b * c - b * d


def cubic_power(base: tuple[int, int], exponent: int) -> tuple[int, int]:
    result = (1, 0)
    factor = base
    while exponent:
        if exponent % 2:
            result = cubic_multiply(result, factor)
        factor = cubic_multiply(factor, factor)
        exponent //= 2
    return result


def cubic_remainder(coefficients: list[int]) -> tuple[int, int]:
    powers = ((1, 0), (0, 1), (-1, -1))
    return tuple(
        sum(coefficient * powers[degree % 3][coordinate]
            for degree, coefficient in enumerate(coefficients))
        for coordinate in range(2)
    )


def expected_cubic_remainder(rank: int) -> tuple[int, int]:
    return cubic_multiply((1, -rank), cubic_power((1, 1), rank))


def residue_class_counts(coefficients: list[int], modulus: int) -> list[int]:
    return [
        sum(
            coefficient
            for degree, coefficient in enumerate(coefficients)
            if degree % modulus == residue
        )
        for residue in range(modulus)
    ]


def stored_row_audit() -> list[dict]:
    payload = json.loads(MIDDLE_DATA.read_text(encoding="utf-8"))
    rows = []
    for row in payload["rows"]:
        rank = row["n"]
        coefficients = row["coefficients_low_to_high"]
        parity = residue_class_counts(coefficients, 2)
        cubic = residue_class_counts(coefficients, 3)
        actual_remainder = cubic_remainder(coefficients)
        expected_remainder = expected_cubic_remainder(rank)
        assert parity[0] - parity[1] == 1
        assert actual_remainder == expected_remainder
        assert cubic[0] - cubic[2] == actual_remainder[0]
        assert cubic[1] - cubic[2] == actual_remainder[1]
        assert max(cubic) - min(cubic) == rank + 1
        rows.append(
            {
                "quiver_rank_n": rank,
                "pretorsion_count": sum(coefficients),
                "even_middle_count": parity[0],
                "odd_middle_count": parity[1],
                "middle_counts_modulo_3": cubic,
                "cubic_remainder_constant_and_q": list(actual_remainder),
                "cubic_class_diameter": max(cubic) - min(cubic),
            }
        )
    return rows


def terrain_survivor_audit(max_r: int) -> list[dict]:
    rows = []
    for vertices in range(1, max_r + 1):
        edges = TQ.TEF.all_edges(vertices)
        terrain = TQ.TEF.terrain_masks(vertices, edges)
        semilength = vertices - 1
        zigzag = tuple(
            height for _ in range(semilength) for height in (1, 0)
        )
        signed_sum = 0
        zigzag_masks = []
        for mask in terrain:
            if not TQ.TEF.is_right_covered(mask, edges, vertices):
                continue
            excess = mask.bit_count() - semilength
            signed_sum += (-1) ** excess
            sigma = TQ.TEF.froese_renken_permutation(mask, edges, vertices)
            theta = TQ.reduced_permutation(sigma)
            if TQ.parity_path(theta) == zigzag:
                zigzag_masks.append(mask)
        expected_mask = sum(
            1 << edges.index((vertex, vertex + 1))
            for vertex in range(vertices - 1)
        )
        assert signed_sum == 1
        assert zigzag_masks == [expected_mask]
        rows.append(
            {
                "terrain_vertex_count_r": vertices,
                "right_covered_signed_excess_sum": signed_sum,
                "unique_zigzag_survivor_edges_zero_based": [
                    list(edge)
                    for edge in edges
                    if expected_mask & (1 << edges.index(edge))
                ],
            }
        )
    return rows


def compute(max_r: int) -> dict:
    started = time.perf_counter()
    stored_rows = stored_row_audit()
    return {
        "schema": "pretorsion-cyclotomic-balance-v1",
        "generated_at": datetime.now().astimezone().isoformat(),
        "agent": "codex",
        "method": "exact coefficient residue sums and exact terrain/Dumont/Han-Zeng path maps",
        "scope": {
            "stored_pretorsion_quiver_rank_minimum": stored_rows[0][
                "quiver_rank_n"
            ],
            "stored_pretorsion_quiver_rank_maximum": stored_rows[-1][
                "quiver_rank_n"
            ],
            "terrain_vertex_count_minimum": 1,
            "terrain_vertex_count_maximum": max_r,
        },
        "software": {
            "python": platform.python_version(),
            "platform": platform.platform(),
        },
        "assertions": {
            "H_n_at_minus_one_equals_one": True,
            "H_n_mod_q_squared_plus_q_plus_one_equals_one_minus_nq_times_one_plus_q_to_n": True,
            "modulo_3_class_count_diameter_equals_n_plus_one": True,
            "unique_terrain_zigzag_survivor_is_the_path_graph": True,
        },
        "pretorsion_rows": stored_rows,
        "terrain_rows": terrain_survivor_audit(max_r),
        "elapsed_seconds": time.perf_counter() - started,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-r", type=int, default=6)
    args = parser.parse_args()
    if not 1 <= args.max_r <= 6:
        raise SystemExit("use 1 <= max-r <= 6")
    print(json.dumps(compute(args.max_r), indent=2))


if __name__ == "__main__":
    main()
