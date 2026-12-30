#!/usr/bin/env python3
"""Certify the two fat-point interpolation ranks used for the MXY wall object."""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import numpy as np


def condition_matrix(
    degree: int,
    multiplicities: list[int],
    points: list[tuple[int, int]],
    prime: int,
) -> np.ndarray:
    monomials = [(x, y) for x in range(degree + 1) for y in range(degree + 1 - x)]
    conditions = [
        (point_index, u, v)
        for point_index, multiplicity in enumerate(multiplicities)
        for u in range(multiplicity)
        for v in range(multiplicity - u)
    ]
    matrix = np.zeros((len(conditions), len(monomials)), dtype=np.int64)
    for row, (point_index, u, v) in enumerate(conditions):
        x0, y0 = points[point_index]
        for column, (x_degree, y_degree) in enumerate(monomials):
            if u <= x_degree and v <= y_degree:
                matrix[row, column] = (
                    math.comb(x_degree, u)
                    * math.comb(y_degree, v)
                    * pow(x0, x_degree - u, prime)
                    * pow(y0, y_degree - v, prime)
                ) % prime
    return matrix


def rank_mod_prime(matrix: np.ndarray, prime: int) -> int:
    matrix = matrix.copy() % prime
    rows, columns = matrix.shape
    rank = 0
    for column in range(columns):
        candidates = np.flatnonzero(matrix[rank:, column])
        if not len(candidates):
            continue
        pivot = rank + int(candidates[0])
        if pivot != rank:
            matrix[[rank, pivot]] = matrix[[pivot, rank]]
        matrix[rank] = matrix[rank] * pow(int(matrix[rank, column]), -1, prime) % prime
        if rank + 1 < rows:
            factors = matrix[rank + 1 :, column].copy()
            nonzero = np.flatnonzero(factors)
            if len(nonzero):
                selected = rank + 1 + nonzero
                matrix[selected] = (
                    matrix[selected] - factors[nonzero, None] * matrix[rank]
                ) % prime
        rank += 1
        if rank == rows:
            break
    return rank


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--prime", type=int, default=1009)
    parser.add_argument("--seed", type=int, default=260824)
    parser.add_argument("--attempts", type=int, default=100)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("results/boundedness-counterexample/mxy-wall-object.json"),
    )
    args = parser.parse_args()

    rng = np.random.default_rng(args.seed)
    systems = [
        {"name": "minus_2G", "degree": 26, "multiplicities": [10] + [8] * 9},
        {"name": "K_minus_2G", "degree": 23, "multiplicities": [9] + [7] * 9},
    ]
    certificate = None
    for attempt in range(1, args.attempts + 1):
        points: list[tuple[int, int]] = []
        while len(points) < 10:
            point = tuple(int(value) for value in rng.integers(0, args.prime, size=2))
            if point not in points:
                points.append(point)
        records = []
        for system in systems:
            matrix = condition_matrix(
                system["degree"], system["multiplicities"], points, args.prime
            )
            rank = rank_mod_prime(matrix, args.prime)
            records.append(
                {
                    **system,
                    "rows": int(matrix.shape[0]),
                    "columns": int(matrix.shape[1]),
                    "rank": rank,
                    "kernel_dimension": int(matrix.shape[1]) - rank,
                }
            )
        if [record["kernel_dimension"] for record in records] == [0, 3]:
            certificate = {
                "status": "verified-computationally",
                "scope": "one explicit configuration over a prime field; maximal ranks imply the same dimensions on a nonempty Zariski-open set in characteristic zero",
                "prime": args.prime,
                "seed": args.seed,
                "attempt": attempt,
                "points_affine_z_1": points,
                "systems": records,
                "numpy_version": np.__version__,
                "command": "uv run python experiments/boundedness-counterexample/verify_mxy_wall_object.py",
            }
            break
    if certificate is None:
        raise SystemExit(f"no maximal-rank configuration in {args.attempts} attempts")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(certificate, indent=2) + "\n")
    print(json.dumps(certificate, indent=2))


if __name__ == "__main__":
    main()
