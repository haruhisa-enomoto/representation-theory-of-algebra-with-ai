"""Verify the three finite flag calculations for the generic two-generator arm."""

import argparse
import json
from pathlib import Path

import numpy as np


PRIME = 1009
CASES = {
    2: [64, 140, 35, 46, 199, 195],
    3: [128, 46, 64, 139, 35, 194, 198],
    4: [193, 157, 35, 46, 64, 139, 128, 63],
}
TYPES = {
    "O": ((1, 0, 0), 8),
    "B": ((0, 1, 0), 9),
    "C": ((0, 0, 1), 10),
    "U": ((1, 1, 0), 11),
    "V": ((1, 0, 1), 12),
    "W": ((1, 1, 1), 13),
    "W+U+B": ((2, 3, 1), 98),
    "W+V+C": ((2, 1, 3), 128),
}
LABELS = ["O", "B", "C", "U", "V", "W"]
UPPER = [
    [0, 0, 0, 0, 0, 0],
    [2, 0, 0, 1, 2, 1],
    [2, 0, 0, 2, 1, 1],
    [1, 0, 0, 0, 0, 0],
    [1, 0, 0, 0, 0, 0],
    [3, 0, 0, 1, 1, 0],
]


def rank_modulo(matrix):
    """Gaussian elimination over the indicated prime field."""
    entries = matrix.copy() % PRIME
    rank = 0
    for column in range(entries.shape[1]):
        possible = np.flatnonzero(entries[rank:, column])
        if not len(possible):
            continue
        pivot = rank + possible[0]
        entries[[rank, pivot]] = entries[[pivot, rank]]
        inverse = pow(int(entries[rank, column]), -1, PRIME)
        row = entries[rank] * inverse % PRIME
        below = entries[rank + 1 :]
        below[:] = (below - below[:, column, None] * row) % PRIME
        rank += 1
        if rank == entries.shape[0]:
            break
    return rank


def flag(cutoffs, dimension, specification):
    multiplicities, seed = specification
    copies = [uv for uv, count in zip(cutoffs, multiplicities) for _ in range(count)]
    m = len(copies)
    rng = np.random.Generator(np.random.PCG64(seed))
    layers = []
    for step in (1, 2):
        blocks = rng.integers(-2, 3, (dimension + 1, m, m), dtype=np.int64)
        lower = np.zeros((dimension * m, dimension * m), dtype=np.int64)
        for i in range(dimension - step):
            row = (i + step) * m
            lower[row : row + m, i * m : (i + 1) * m] = blocks[i + 1]
        layers.append(lower)
    first, second = layers
    identity = np.eye(dimension * m, dtype=np.int64)
    basis = identity + first + second
    inverse_through_two = identity - first - second + first @ first
    return copies, basis, inverse_through_two


def projection(source, target, words):
    source_types, basis, _ = source
    target_types, _, inverse = target
    m, n = len(source_types), len(target_types)
    dimension = words[0].shape[0]
    positions = []
    for i in range(dimension):
        for j in range(i, min(i + 3, dimension)):
            for v, (a, b) in enumerate(source_types):
                for w, (aa, bb) in enumerate(target_types):
                    if (i < a and j >= aa) or (i < b and j >= bb):
                        positions.append((j * n + w, i * m + v))
    if not positions:
        return {"rows": 0, "rank": 0, "corank": 0}
    rows, columns = np.array(positions).T
    images = []
    for word in words:
        for w in range(n):
            for v in range(m):
                unit = np.zeros((n, m), dtype=np.int64)
                unit[w, v] = 1
                transformed = inverse @ np.kron(word, unit) @ basis
                images.append(transformed[rows, columns])
    rank = rank_modulo(np.array(images).T)
    return {"rows": len(rows), "rank": rank, "corank": len(rows) - rank}


def verify(gap, coefficients):
    d = len(coefficients) + 1
    p, q = 2, 2 + gap
    cutoffs = [(p, q), (p + 1, q), (p, q + 1)]
    x = np.diag(np.ones(d - 1, dtype=np.int64), -1)
    y = np.diag(np.array(coefficients, dtype=np.int64), -1)
    words = [np.eye(d, dtype=np.int64), x, y, x @ x, x @ y, y @ x, y @ y]
    flags = {label: flag(cutoffs, d, spec) for label, spec in TYPES.items()}
    checks = {}
    for i, left in enumerate(LABELS):
        for j, right in enumerate(LABELS):
            output = projection(flags[left], flags[right], words)
            if output["corank"] > UPPER[i][j]:
                raise ValueError((d, left, right, output))
            checks[f"{left},{right}"] = output
    for label in ("W+U+B", "W+V+C"):
        output = projection(flags[label], flags[label], words)
        if output["corank"]:
            raise ValueError((d, label, output))
        checks[f"{label},{label}"] = output
    return {"dimension": d, "cutoffs": [p, q], "second_generator": coefficients, "checks": checks}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    cases = [verify(gap, coefficients) for gap, coefficients in CASES.items()]
    record = {"prime": PRIME, "numpy": np.__version__, "cases": cases}
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(record, indent=2) + "\n")
    print(f"Verified {sum(len(case['checks']) for case in cases)} flag projections modulo {PRIME}.")


if __name__ == "__main__":
    main()
