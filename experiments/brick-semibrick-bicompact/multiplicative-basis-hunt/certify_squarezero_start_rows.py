"""Certify the 20 rows with a square-zero starting backtrack and two endpoint generators."""

import numpy as np
import sympy as sp
from certify_uniserial_projective_rows import run_cases, image_relations


def specs():
    for q, e in [(2, 0), (3, 0), (3, 1), (4, 2), (5, 2)]:
        for typ in ["zero", "top", "both"]:
            yield q, e, typ
        if e == 0 or 2 * e >= q:
            yield q, e, "w"
            if e == 0:
                yield q, e, "mix"


def build(q, e, typ):
    n = q + 1
    B = sp.eye(n)
    t = sp.zeros(n)
    for j in range(q - 1):
        t[j, j + 1] = 1
    vectors = {
        "zero": [],
        "top": [B[q - 1, :]],
        "w": [B[q, :]],
        "mix": [B[q, :] + B[q - 1, :]],
        "both": [B[q, :], B[q - 1, :]],
    }[typ]
    K = sp.Matrix.vstack(*vectors) if vectors else sp.zeros(0, n)
    K, piv = K.rref()
    free = [i for i in range(n) if i not in piv]
    reps = B[free, :]
    projection = B[:, free]
    for i, j in enumerate(piv):
        projection[j, :] = -K[i, free]
    assert K * projection == sp.zeros(K.rows, len(free))
    m = 2 + len(free)
    a = sp.zeros(2, m)
    a[:, :2] = sp.eye(2)
    b = sp.zeros(m, 2)
    b[0, 1] = 1
    c = sp.zeros(m, n)
    c[0, :] = B[0, :]
    c[1, :] = B[q, :] + (B[e, :] if e else sp.zeros(1, n))
    c[2:, :] = reps * t
    d = sp.zeros(n, m)
    d[:, 2:] = projection
    return image_relations(
        [np.array(M, dtype="int64") for M in (a, b, c, d)], m, 2, n, q
    )


if __name__ == "__main__":
    run_cases("one-turn-squarezero-start-rows", specs(), build)
