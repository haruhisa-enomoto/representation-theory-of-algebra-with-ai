"""Exact certificates for terminal square-zero rows with a nonuniserial endpoint ring."""

import numpy as np
import sympy as sp

from certify_uniserial_projective_rows import image_relations, run_cases


def row_relations(p, e, k, shape, coefficient):
    # At z use the basis 1, s, ..., s^(p-1), w. The rows act on the right.
    size = p + 1
    z_basis = sp.eye(size)
    multiply_s = sp.zeros(size)
    for j in range(p - 1):
        multiply_s[j, j + 1] = 1
    multiply_w = sp.zeros(size)
    multiply_w[0, p] = 1
    if e and 2 * e < p:
        multiply_w[p, 2 * e] = -1
    multiply_t = multiply_w + (multiply_s**e if e else sp.zeros(size))
    assert multiply_t**2 == sp.zeros(size)

    generators = []
    if shape == "contains-w":
        generators.append(z_basis[p, :])
    if k < p:
        generators.append(z_basis[k, :] + coefficient * z_basis[p, :])
        generators.extend(z_basis[j, :] for j in range(k + 1, p))
    relations, pivots = sp.Matrix.vstack(*generators).rref()
    free = [j for j in range(size) if j not in pivots]

    # At y use the copy of E via a, followed by the free basis vectors via d.
    middle = p + len(free)
    arrow_a = sp.eye(middle)[:p, :]
    arrow_b = sp.zeros(middle, p)
    for j in range(p - 1):
        arrow_b[j, j + 1] = 1
    arrow_c = sp.Matrix.vstack(z_basis[:p, :], multiply_t[free, :])
    arrow_d = sp.zeros(size, middle)
    for j, column in enumerate(free):
        arrow_d[column, p + j] = 1
    for i, pivot in enumerate(pivots):
        tn = relations[i, :] * multiply_t
        assert tn == tn[p - 1] * z_basis[p - 1, :]
        arrow_d[pivot, p - 1] = tn[p - 1]
        for column in free:
            arrow_d[pivot, :] -= relations[i, column] * arrow_d[column, :]

    assert arrow_a * arrow_c == z_basis[:p, :]
    assert arrow_d * arrow_b == sp.zeros(size, p)
    assert arrow_d * arrow_c == multiply_t
    assert relations * arrow_d == (relations * multiply_t)[:, :p] * arrow_a
    matrices = [arrow_a, arrow_b, arrow_c, arrow_d]
    assert all(entry.is_Integer for matrix in matrices for entry in matrix)
    return image_relations(
        [np.array(matrix, dtype="int64") for matrix in matrices], middle, p, size, 2
    )


if __name__ == "__main__":
    cases = [
        (3, 0, 1, "graph", 0),
        (3, 0, 1, "graph", 1),
        (3, 0, 2, "graph", 1),
        (3, 0, 2, "contains-w", 0),
        (3, 0, 3, "contains-w", 0),
        (3, 1, 1, "graph", 1),
        (3, 1, 2, "graph", 1),
        (3, 1, 3, "contains-w", 0),
        (4, 2, 1, "contains-w", 0),
    ]
    run_cases("one-turn-squarezero-terminal-rows", cases, row_relations)
