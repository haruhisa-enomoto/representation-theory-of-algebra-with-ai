"""Interpolate the six stable bulk-quotient Gram blocks in r=n-2."""

from __future__ import annotations

import argparse
import ast
from pathlib import Path

from sage.all import PolynomialRing, QQ, matrix


def records(path):
    return [
        ast.literal_eval(line)
        for line in path.read_text().splitlines()
        if "quotient_block" in line
    ]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input-dir", type=Path, default=Path("/tmp"))
    args = parser.parse_args()
    files = {
        rank: args.input_dir / f"qblocks_r{rank}.txt"
        for rank in range(4, 9)
    }
    q_ring = PolynomialRing(QQ, "q")
    q_field = q_ring.fraction_field()
    by_rank = {
        rank: {record["quotient_block"]: record for record in records(path)}
        for rank, path in files.items()
    }
    r_ring = PolynomialRing(q_field, "r")
    r = r_ring.gen()

    def interpolate(values):
        result = r_ring.zero()
        for rank, value in values:
            term = r_ring(q_field(value))
            for other in files:
                if other != rank:
                    term *= (r - other) / (rank - other)
            result += term
        return result

    for name in by_rank[4]:
        rows = len(by_rank[4][name]["entries"])
        entries = {}
        maximum_degree = -1
        for row in range(rows):
            for column in range(rows):
                polynomial = interpolate(
                    [
                        (
                            rank,
                            by_rank[rank][name]["entries"][row][column],
                        )
                        for rank in files
                    ]
                )
                if polynomial:
                    entries[(row, column)] = polynomial
                    maximum_degree = max(maximum_degree, polynomial.degree())
        gram = matrix(r_ring, rows, rows, entries, sparse=True)
        determinant = gram.det()
        print(
            {
                "block": name,
                "size": rows,
                "entry_degree_in_r": maximum_degree,
                "determinant_degree_in_r": determinant.degree(),
                "determinant": str(determinant.factor()),
            },
            flush=True,
        )


if __name__ == "__main__":
    main()
