"""Exhaust all possible integral vertices from ternary rank-four facet normals.

Every convex rank-four g-polytope contains ±e_i and is reflexive, hence all
facet normals lie in {-1,0,1}^4. Its vertices solve four independent equations
N v = 1. The projective facets additionally force |sum(v)| <= 1.
All determinants and divisibility checks below use exact int64 arithmetic;
matrix entries are bounded by one and all determinant terms by 24.
"""

import argparse
from datetime import datetime
from itertools import combinations, islice, product
import json
from pathlib import Path
import platform
import sys
import time

import numpy as np


def det3(a):
    return (
        a[:, 0, 0] * (a[:, 1, 1] * a[:, 2, 2] - a[:, 1, 2] * a[:, 2, 1])
        - a[:, 0, 1] * (a[:, 1, 0] * a[:, 2, 2] - a[:, 1, 2] * a[:, 2, 0])
        + a[:, 0, 2] * (a[:, 1, 0] * a[:, 2, 1] - a[:, 1, 1] * a[:, 2, 0])
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    start = time.monotonic()
    normals = np.array([v for v in product((-1, 0, 1), repeat=4) if any(v)], dtype=np.int64)
    iterator = combinations(range(len(normals)), 4)
    vertices = set()
    total = independent = integral = 0
    witness = None
    bound = 0
    while batch := list(islice(iterator, 50000)):
        n = normals[np.array(batch)]
        nums = np.zeros((len(batch), 4), dtype=np.int64)
        determinant = np.zeros(len(batch), dtype=np.int64)
        for i in range(4):
            rows = [r for r in range(4) if r != i]
            for j in range(4):
                cols = [c for c in range(4) if c != j]
                cofactor = (-1) ** (i + j) * det3(n[:, rows][:, :, cols])
                nums[:, j] += cofactor
                if i == 0:
                    determinant += n[:, i, j] * cofactor
        mask = determinant != 0
        total += len(batch)
        independent += int(mask.sum())
        nonzero_n = n[mask]
        nums = nums[mask]
        ds = determinant[mask]
        lattice = (nums % ds[:, None] == 0).all(axis=1)
        integral += int(lattice.sum())
        v = nums[lattice] // ds[lattice, None]
        relevant = abs(v.sum(axis=1)) <= 1
        v = v[relevant]
        supporting = nonzero_n[lattice][relevant]
        vertices.update(tuple(map(int, row)) for row in v)
        if len(v):
            sizes = abs(v).max(axis=1)
            biggest = int(sizes.argmax())
            if int(sizes[biggest]) > bound:
                bound = int(sizes[biggest])
                witness = {"vertex": v[biggest].tolist(), "normals": supporting[biggest].tolist()}
    result = {
        "scope": "All four-element subsets of the 80 nonzero ternary normals; integral solutions with |sum(v)| <= 1. Necessary vertex candidates only, not realizable g-vectors.",
        "date": datetime.now().astimezone().isoformat(),
        "python": platform.python_version(),
        "numpy": np.__version__,
        "command": [sys.executable, *sys.argv],
        "normal_subsets": total,
        "independent_subsets": independent,
        "integral_solutions_with_multiplicity": integral,
        "candidate_vertices": len(vertices),
        "coordinate_bound": bound,
        "maximal_witness": witness,
        "elapsed_seconds": time.monotonic() - start,
        "vertices": sorted(vertices),
    }
    if total != 1581580:
        raise AssertionError(total)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k != "vertices"}, indent=2))


if __name__ == "__main__":
    main()
