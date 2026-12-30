"""Certify the 38 generated rows with a uniserial endpoint algebra."""

import numpy as np
import qpa
import qpa_bridge

from certify_residual_endpoint_tables import verify_rational_table, classify_table, emit

arrows = [(1, 0), (0, 1), (0, 2), (2, 0)]
a, b, c, d = range(4)


def specs():
    for e in (1, 2, 3):
        for N in range(e + 1, 2 * e + 1):
            for k in range(N - e, N + 1):
                yield (N, 1, e, k, False)
                if k == N - e and k > 1:
                    yield (N, 1, e, k, True)
            if e > 1:
                for k in (N - 1, N):
                    yield (N, e, 1, k, False)
    for N in (2, 3):
        for k in range(1, N + 1):
            yield (N, 1, None, k, False)


def make_relations(N, ss, tt, k, overlap):
    p = (N + ss - 1) // ss
    q = (N + tt - 1) // tt if tt else 1
    m = p + k - int(overlap)

    def hub_index(j):
        return p - 1 if overlap and j == k - 1 else p + j

    mats = [np.zeros((i, j), dtype=int) for i, j in ((p, m), (m, p), (m, N), (N, m))]
    for i in range(p):
        mats[a][i, i] = 1
        if i + 1 < p:
            mats[b][i, i + 1] = 1
        mats[c][i, i * ss] = 1
    for j in range(k):
        mats[d][j, hub_index(j)] = 1
        if tt and j + tt < N:
            mats[c][hub_index(j), j + tt] = 1
    return image_relations(mats, m, p, N, q)


def image_relations(mats, m, p, N, q):
    Q = qpa.Quiver(
        [str(i) for i in range(3)],
        [(str(i), str(j), f"a{z}") for z, (i, j) in enumerate(arrows)],
    )
    F = qpa.Field.rational()
    kQ = qpa.PathAlgebra(F, Q)
    G = [kQ.generator(f"a{z}") for z in range(4)]

    def word(p):
        v = G[p[0]]
        for i in p[1:]:
            v = v * G[i]
        return v

    base = [(d, b), (a, b) * p, (d, c) * q]
    C = kQ.quotient([word(w) for w in base])
    M = C.module_from_integer_matrices(
        [m, p, N], [(f"a{z}", v.tolist()) for z, v in enumerate(mats)]
    )
    ann = M.annihilator()
    rels = [[(1, w)] for w in base]
    for vec in ann:
        relation = []
        for path, coeff in vec.quotient_element.external_representation:
            assert int(coeff.denominator) == 1
            relation.append((int(coeff.numerator), tuple(i - 4 for i in path)))
        rels.append(relation)
    return int(C.dimension()) - len(ann), rels


def run_cases(name, cases, make):
    records = []
    for spec in cases:
        dim, relations = make(*spec)
        algebra, info = qpa_bridge.build(arrows, relations)
        assert info["dim"] == dim
        verify_rational_table(algebra, relations)
        records.append(
            {"label": spec, "dimension": dim, **classify_table(algebra, 2030000000)}
        )
    emit(name, records)


if __name__ == "__main__":
    run_cases("one-turn-uniserial-endpoint-rows", specs(), make_relations)
