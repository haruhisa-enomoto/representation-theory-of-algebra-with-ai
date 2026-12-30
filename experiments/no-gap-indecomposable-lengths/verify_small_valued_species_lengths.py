#!/usr/bin/env python3
"""Check the finite integer certificate for two minimal indefinite species paths.

This is root-lattice arithmetic only: no algebra/module operations or QPA calls.
Human proof supplies the species realization and the reduction to these paths.
Run from the repository root with uv run python <this-file>.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import platform
from itertools import product
from pathlib import Path

# C = ((2,-a,0),(-b,2,-c),(0,-d,2)); (a*b,c*d)=(3,2) or (3,3).
# Row: (a,b,c,d), primitive symmetrizer, negative fundamental increment,
# one negative fundamental vector per residue modulo the increment height,
# strict-polar witnesses in consecutive heights 1,...,max(residue heights)-1.
CASES = (
    ((1,3,1,2), (6,2,1), (1,2,1),
     ((1,2,1),(1,2,2),(2,4,4),(1,3,3)),
     ((0,0,1),(0,1,1),(1,1,1),(1,2,1),(1,2,2),(1,3,2),
      (1,3,3),(2,4,2),(2,4,3))),
    ((1,3,2,1), (3,1,2), (1,2,1),
     ((1,2,1),(2,5,2),(4,8,2),(2,4,1)),
     ((0,1,0),(0,1,1),(1,1,1),(1,2,1),(1,3,1),(1,3,2),
      (2,4,1),(2,4,2),(2,5,2),(2,5,3),(3,6,2),(3,6,3),(3,7,3))),
    ((3,1,1,2), (2,6,3), (1,1,1),
     ((1,1,1),(3,2,2),(6,4,4)),
     ((1,0,0),(1,1,0),(1,1,1),(2,1,1),(2,2,1),(2,2,2),
      (3,2,2),(3,3,2),(4,3,2),(4,3,3),(4,4,3),(5,4,3),(5,4,4))),
    ((3,1,2,1), (1,3,6), (2,2,1),
     ((2,2,1),(3,2,1),(6,4,2),(4,3,1),(7,5,2)),
     ((1,0,0),(1,1,0),(1,1,1),(1,2,1),(2,2,1),(3,2,1),
      (3,3,1),(4,3,1),(4,3,2),(4,4,2),(5,4,2),(6,4,2),(6,5,2))),
    ((1,3,1,3), (9,3,1), (1,2,1),
     ((1,2,1),(1,2,2),(1,2,3),(1,3,3)),
     ((0,0,1),(0,1,1),(0,1,2),(1,2,1),(1,2,2),(1,2,3))),
    ((1,3,3,1), (3,1,3), (1,2,1),
     ((1,2,1),(1,3,1),(1,6,3),(1,4,2)),
     ((0,1,0),(0,1,1),(0,2,1),(1,2,1),(1,3,1),(1,3,2),
      (1,4,2),(2,4,2),(2,5,2))),
    ((3,1,1,3), (1,3,1), (1,1,1),
     ((1,1,1),(2,2,3),(3,2,3)),
     ((0,0,1),(0,1,1),(1,1,1),(1,1,2),(1,2,2),(2,2,2),(2,2,3))),
    ((3,1,3,1), (1,3,9), (1,2,1),
     ((1,2,1),(2,2,1),(3,2,1),(3,3,1)),
     ((1,0,0),(1,1,0),(1,1,1),(1,2,1),(2,2,1),(3,2,1))),
)


def matvec(C, v):
    return tuple(sum(C[i][j]*v[j] for j in range(3)) for i in range(3))


def polar(x, y, weights, C):
    cy = matvec(C, y)
    return sum(weights[i]*x[i]*cy[i] for i in range(3))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=Path(
        "data/no-gap-indecomposable-lengths/small-valued-species-length-certificate.json"))
    args = parser.parse_args()
    expected = {(a,3//a,c,e//c) for e in (2,3) for a in (1,3) for c in (1,e)}
    require({row[0] for row in CASES} == expected, "Incomplete Cartan coverage")
    require(len(CASES) == len(expected), "Repeated Cartan row")
    rows = []
    total_splits = 0
    for labels, weights, step, residues, prefix in CASES:
        a,b,c,d = labels
        C = ((2,-a,0),(-b,2,-c),(0,-d,2))
        require(all(weights[i]*C[i][j] == weights[j]*C[j][i]
                    for i in range(3) for j in range(3)), f"Symmetrizer: {labels}")
        period = sum(step)
        require(len(residues) == period, f"Residue count: {labels}")
        for tag, v in (("step", step), *enumerate(residues)):
            cv = matvec(C, v)
            require(min(v) > 0 and max(cv) <= 0 and min(cv) < 0,
                    f"Not negative fundamental: {labels}, {tag}, {v}")
            if isinstance(tag, int):
                require(sum(v) % period == tag, f"Wrong residue: {labels}, {tag}")
        threshold = max(map(sum, residues))
        require(len(prefix) == threshold-1, f"Incomplete prefix: {labels}")
        checked = 0
        maxima = []
        for n, alpha in enumerate(prefix, 1):
            require(min(alpha) >= 0 and sum(alpha) == n, f"Wrong height: {labels}, {n}")
            values = []
            for beta in product(*(range(x+1) for x in alpha)):
                if not any(beta) or beta == alpha:
                    continue
                gamma = tuple(x-y for x,y in zip(alpha,beta))
                value = polar(beta,gamma,weights,C)
                require(value < 0, f"Non-strict split: {labels}, {alpha}, {beta}: {value}")
                values.append(value)
                checked += 1
            maxima.append(max(values) if values else None)
        total_splits += checked
        rows.append(dict(cartan_labels=labels, symmetrizer=weights, step=step,
                         residues=residues, threshold=threshold, prefix=prefix,
                         maximum_split_polars=maxima, checked_splits=checked))
    payload = dict(status="PASS", python=platform.python_version(),
                   arithmetic="exact Python integers; no algebra/module backend",
                   scope="eight Cartan orientations; finite prefixes and additive fundamental tails",
                   row_count=len(rows), prefix_vectors=sum(len(r[4]) for r in CASES),
                   checked_splits=total_splits, rows=rows)
    content = json.dumps(payload, indent=2) + "\n"
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(content)
    print(json.dumps({key: payload[key] for key in
                      ("status","python","row_count","prefix_vectors","checked_splits")}))
    print(f"Certificate: {args.out}")
    print(f"SHA256: {hashlib.sha256(content.encode()).hexdigest()}")


if __name__ == "__main__":
    main()
