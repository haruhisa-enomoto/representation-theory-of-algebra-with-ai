"""Check the explicit rational simple resolutions for the local approximation algebra."""

import argparse
from itertools import product
import json
from pathlib import Path
from sympy import SparseMatrix


def basis(j, targets):
    return [
        (slot, x, y)
        for slot, t in enumerate(targets)
        for degree in range(max(0, t - j), t)
        for x in range(degree + 1)
        for y in [degree - x]
    ]


def map_matrix(j, source, target, entries):
    cols, rows = basis(j, source), basis(j, target)
    offsets = {v: i for i, v in enumerate(rows)}
    result = {}
    for col, (slot, i, k) in enumerate(cols):
        for b, a, dx, dy, scalar in entries:
            if a != slot or i + k + dx + dy >= target[b]:
                continue
            row = offsets[b, i + dx, k + dy]
            result[row, col] = result.get((row, col), 0) + scalar
    return SparseMatrix(len(rows), len(cols), result)


def check(h):
    max_simple_pd = 0
    for i, j in product(range(1, h + 1), repeat=2):
        if i < h:
            terms = [[i], [i - 1, i - 1, i + 1], [i, i, i - 2], [i - 1]]
            maps = [
                [(0, 0, 1, 0, 1), (0, 1, 0, 1, 1), (0, 2, 0, 0, 1)],
                [
                    (0, 0, 0, 0, 1),
                    (0, 2, 0, 1, 1),
                    (1, 1, 0, 0, 1),
                    (1, 2, 1, 0, -1),
                    (2, 0, 1, 0, -1),
                    (2, 1, 0, 1, -1),
                ],
                [(0, 0, 0, 1, -1), (1, 0, 1, 0, 1), (2, 0, 0, 0, 1)],
            ]
        else:
            terms = [[i], [i - 1, i - 1], [i - 2]]
            maps = [
                [(0, 0, 1, 0, 1), (0, 1, 0, 1, 1)],
                [(0, 0, 0, 1, -1), (1, 0, 1, 0, 1)],
            ]
        ds = [
            map_matrix(j, terms[t + 1], terms[t], entries)
            for t, entries in enumerate(maps)
        ]
        assert all((a * b).is_zero_matrix for a, b in zip(ds, ds[1:]))
        ranks = [int(d.to_DM().rank()) for d in ds]
        sizes = [len(basis(j, t)) for t in terms]
        assert sizes == [r + s for r, s in zip(ranks + [0], [int(i == j)] + ranks)]
        length = max(k for k, term in enumerate(terms) if any(t > 0 for t in term))
        max_simple_pd = max(max_simple_pd, length)
    return {
        "h": h,
        "simple_by_test_object_pairs": h * h,
        "maximum_length": max_simple_pd,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--verify", type=Path)
    group.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = {
        "field": "Q",
        "scope": "Exactness on Hom(U_j,-) at every simple U_i, 1<=i,j<=h<=8.",
        "cases": [check(h) for h in range(1, 9)],
    }
    if args.output:
        args.output.write_text(json.dumps(result, indent=2) + "\n")
    elif result != json.loads(args.verify.read_text()):
        raise ValueError("Recorded local approximation certificate differs.")
    print(
        sum(case["simple_by_test_object_pairs"] for case in result["cases"]),
        "pairs checked",
    )
