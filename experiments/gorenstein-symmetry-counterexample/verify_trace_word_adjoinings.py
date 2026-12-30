"""Test the generic eight-dimensional row of all orbit-preserving path flags."""
from itertools import combinations, product
import json
import platform

import numpy as np

BASE = np.array([[[1, 0], [0, 1]], [[6, 1], [1, 1]],
                 [[26, 4], [5, 1]], [[94, 13], [18, 4]]], dtype=np.int64)
FLAGS = sorted(((c, i, j) for c in range(2) for i, j in combinations(range(4), 2)),
               key=lambda e: (e[1] + e[2], e))
RANK = np.array([3, 1] * 4)
SOURCE = np.array([2, 1] * 4)
PRIME = 1009


def corrections():
    for a, b in product(range(7), range(2)):
        total = np.array([[a, b], [13 - 2*a, 3 - 2*b]])
        for partition in product(*(range(1 + x) for x in total.flat)):
            degree_two = np.array(partition).reshape(2, 2)
            yield degree_two, total - degree_two


def coefficient_blocks(choices):
    y, z = (np.array(part) for part in zip(*choices))
    ranks = np.tile(BASE, (len(y), 1, 1, 1))
    ranks[:, 2] += y
    ranks[:, 3] += BASE[1] @ y + y @ BASE[1] - y + z
    cartan = np.zeros((len(y), 8, 8), dtype=np.int64)
    for i in range(4):
        for j in range(i + 1):
            cartan[:, 2*i:2*i+2, 2*j:2*j+2] = ranks[:, i-j]
    gamma = np.tile(SOURCE, (len(y), 1))
    for j in reversed(range(6)):
        gamma[:, j] -= (gamma[:, j+1:] * cartan[:, j+1:, j]).sum(axis=1)
    assert np.all(gamma[:, ::2].sum(axis=1) == 0)
    assert np.all(gamma[:, 1::2].sum(axis=1) == 0)
    return ranks, cartan, gamma


def packet(ranks, cartan, gamma, mask):
    flags = [f for i, f in enumerate(FLAGS) if mask >> i & 1]
    upper = np.array([2*i+c for c, i, j in flags], dtype=np.int64)
    lower = np.array([2*j+c for c, i, j in flags], dtype=np.int64)
    difference = (np.eye(8, dtype=np.int64)[upper] - np.eye(8, dtype=np.int64)[lower]).T
    size = len(flags)
    # Build the inverse times D-transpose by unit lower triangular substitution.
    homotopy = -cartan[:, upper[:, None], lower]
    for f, (c, i, j) in enumerate(flags):
        for g, (b, k, l) in enumerate(flags):
            width = min(i-k, j-l)
            if width >= 0:
                homotopy[:, f, g] += ranks[:, width, c, b]
    assert (np.all(np.triu(homotopy, 1) == 0) and
            np.all(np.diagonal(homotopy, axis1=1, axis2=2) == 1))
    solution = np.tile(difference.T, (len(gamma), 1, 1))
    for f in range(1, size):
        solution[:, f:f+1] -= homotopy[:, f:f+1, :f] @ solution[:, :f]
        solution[:, f:f+1] %= PRIME
    action = ((np.eye(8, dtype=np.int64) - (cartan @ difference) @ solution) * RANK) % PRIME
    row = (gamma[:, None, :] * RANK) % PRIME
    for _ in range(8):
        row = (row @ action) % PRIME
    return np.flatnonzero(np.all(row[:, 0, :] == 0, axis=1))


def main():
    choices = list(corrections())
    ranks, cartan, gamma = coefficient_blocks(choices)
    hits = []
    for mask in range((1 << len(FLAGS))):
        for index in packet(ranks, cartan, gamma, mask):
            y, z = choices[index]
            hits.append(dict(mask=mask, y=y.tolist(), z=z.tolist()))
    print(json.dumps(dict(python=platform.python_version(), numpy=np.__version__,
                          prime=PRIME, corrections=len(choices), masks=(1 << len(FLAGS)),
                          cases=len(choices)*(1 << len(FLAGS)), hits=hits), indent=2))


if __name__ == "__main__":
    main()
