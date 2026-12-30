"""Necessary determinant, trace and Gabriel-quiver conditions for all vertex corners."""

import json
import sys
from importlib.metadata import version
from itertools import combinations
from pathlib import Path

import numpy as np
from sympy import primitive_root

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lib.four_axis_cubic_qpa import integral_hom_dimension, modules as graded_modules
from lib.four_axis_qpa import BinarySpan, bit_vector, prepare_pullbacks

PRIME = 1009
EXCHANGE = (0, 1, 2, 4, 3, 6, 5, 8, 7, 10, 9, 12, 11, 13, 15, 14)


def principal_minors(matrix):
    """Determinants of all principal submatrices modulo PRIME, indexed by bit mask."""
    matrix = np.array(matrix, dtype=np.int64) % PRIME
    n = len(matrix)
    minors = np.ones(1 << n, dtype=np.int64)
    inverses = np.array([0] + [pow(i, -1, PRIME) for i in range(1, PRIME)])
    for width in range(1, n + 1):
        indices = np.array(list(combinations(range(n), width)))
        masks = (1 << indices).sum(axis=1)
        block = matrix[indices[:, :, None], indices[:, None, :]]
        rows = np.arange(len(indices))
        values = np.ones_like(rows)
        for i in range(width):
            # Argmax gives the first available pivot, or the current row on failure.
            pivot_at = i + np.argmax(block[:, i:, i] != 0, axis=1)
            old = block[:, i, :].copy()
            block[:, i, :] = block[rows, pivot_at, :]
            block[rows, pivot_at, :] = old
            pivot = block[:, i, i]
            values = values * np.where(pivot_at == i, pivot, -pivot) % PRIME
            multiples = block[:, i + 1 :, i] * inverses[pivot, None] % PRIME
            block[:, i + 1 :, i + 1 :] = (
                block[:, i + 1 :, i + 1 :]
                - multiples[:, :, None] * block[:, None, i, i + 1 :]
            ) % PRIME
        minors[masks] = values
    return minors


def arithmetic_candidates(homs):
    ordinary = principal_minors(homs)
    reps = [i for i, j in enumerate(EXCHANGE) if i <= j]
    fixed = principal_minors(
        [[sum(homs[i][k] for k in {j, EXCHANGE[j]}) for j in reps] for i in reps]
    )
    omega = pow(int(primitive_root(PRIME)), (PRIME - 1) // 3, PRIME)
    models = graded_modules()
    graded = [
        [[integral_hom_dimension(m, n, s) for s in range(3)] for n in models]
        for m in models
    ]
    retained = [i for i in range(16) if i != 2]
    assert [[sum(v) for v in row] for row in graded] == [
        [homs[i][j] for j in retained] for i in retained
    ]
    cubic = principal_minors(
        [[sum(a * omega**s for s, a in enumerate(v)) for v in row] for row in graded]
    )
    candidates = []
    for mask in range(1, 1 << 16):
        value = int(ordinary[mask])
        if value not in (1, PRIME - 1):
            continue
        translated = sum(1 << j for i, j in enumerate(EXCHANGE) if mask >> i & 1)
        if translated < mask:
            continue
        fixed_value = None
        if translated == mask:
            fixed_mask = sum(1 << k for k, i in enumerate(reps) if mask >> i & 1)
            fixed_value = int(fixed[fixed_mask])
        if value != PRIME - 1 and fixed_value != PRIME - 1:
            continue
        cubic_value = None
        if mask & 2 or not mask & 4:
            reduced_mask = (mask & 3) | ((mask >> 3) << 2)
            cubic_value = int(cubic[reduced_mask])
            possible = (
                [value]
                if translated == mask
                else [(value * omega**k) % PRIME for k in range(3)]
            )
            if cubic_value not in possible:
                continue
        candidates.append((mask, value, fixed_value, cubic_value))
    return candidates


def coordinate_reader(basis):
    pivots = {}
    for i, f in enumerate(basis):
        v, coordinates = bit_vector(f), 1 << i
        while v:
            j = v.bit_length() - 1
            if j not in pivots:
                pivots[j] = (v, coordinates)
                break
            w, d = pivots[j]
            v ^= w
            coordinates ^= d
        assert v

    def read(f):
        v, coordinates = bit_vector(f), 0
        while v:
            w, d = pivots[v.bit_length() - 1]
            v ^= w
            coordinates ^= d
        return coordinates

    return read


def product_spaces(hom):
    n = len(hom)
    coordinates = {
        (i, j): coordinate_reader(hom[i][j]) for i in range(n) for j in {i, EXCHANGE[i]}
    }
    radical = [row.copy() for row in hom]
    for i in range(n):
        unit = next(f for f in hom[i][i] if f.is_injective)
        radical[i][i] = [f.add(unit) if f.is_injective else f for f in hom[i][i]]
    offsets = [0]
    for i in range(n):
        offsets.append(offsets[-1] + len(hom[i][i]))
    traces = {}
    products = {}
    for i in range(n):
        for j in range(i, n):
            span = BinarySpan()
            for r, u in enumerate(hom[i][j]):
                for v in hom[j][i][:r] if i == j else hom[j][i]:
                    left = coordinates[i, i](u.compose(v))
                    right = coordinates[j, j](v.compose(u))
                    span.add((left << offsets[i]) ^ (right << offsets[j]))
            traces[i, j] = list(span.basis.values())
        for j in {i, EXCHANGE[i]}:
            for k in range(n):
                span = BinarySpan()
                for u in radical[i][k]:
                    for v in radical[k][j]:
                        span.add(coordinates[i, j](u.compose(v)))
                products[i, k, j] = list(span.basis.values())
    return traces, products


def joint_rank(spaces):
    span = BinarySpan()
    for space in spaces:
        for row in space:
            span.add(row)
    return len(span)


def main():
    names, mods, _, Y, gY, _ = prepare_pullbacks()
    names += ["Y", "gY"]
    mods += [Y, gY]
    hom = [[m.hom_basis_to(n) for n in mods] for m in mods]
    dims = [[len(b) for b in row] for row in hom]
    initial = arithmetic_candidates(dims)
    assert len(initial) == 253
    traces, products = product_spaces(hom)
    survivors = []
    for mask, value, fixed, cubic in initial:
        ids = [i for i in range(16) if mask >> i & 1]
        hh0 = sum(dims[i][i] for i in ids) - joint_rank(
            traces[i, j] for i in ids for j in ids if i <= j
        )
        if hh0 != len(ids):
            continue

        def arrows(i, j):
            return dims[i][j] - int(i == j) - joint_rank(products[i, k, j] for k in ids)

        if any(arrows(i, i) for i in ids):
            continue
        if value != PRIME - 1 and any(
            arrows(i, EXCHANGE[i]) for i in ids if i != EXCHANGE[i]
        ):
            continue
        survivors.append(
            {
                "mask": mask,
                "ordinary_mod_p": value,
                "fixed_mod_p": fixed,
                "cubic_mod_p": cubic,
            }
        )
    assert len(survivors) == 156
    print(
        json.dumps(
            {
                "qpa_rust": version("qpa-rust"),
                "field": "GF(2)",
                "labels": names,
                "arithmetic_prime": PRIME,
                "nonempty_corners": (1 << 16) - 1,
                "arithmetic_candidates_up_to_exchange": len(initial),
                "arithmetic_masks": [row[0] for row in initial],
                "survivors": survivors,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
