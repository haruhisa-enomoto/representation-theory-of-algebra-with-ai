"""Rebuild the residual four-arrow tables over Q and classify over characteristic zero."""

import json
import flint
import numpy as np
import qpa
import sympy
import qpa_bridge
import engine
import certify

certify.LOOPLESS_FLINT = flint
a, b, c, d = range(4)
U = (b, a)
V = (c, d)
X = (a, b)
arrows = [(1, 0), (0, 1), (0, 2), (2, 0)]


def specs():
    for short in (False, True):
        yield (
            ("free", short),
            19 - 2 * short,
            [[(1, (d, b))], [(1, (a,) + U)], [(1, (d,) + V)]]
            + ([[(1, X)]] if short else []),
        )
    for e in (1, 2):
        n = 2 * e
        yield (
            ("stretch", e),
            8 * n + 13,
            [
                [(1, (d, b))],
                [(1, X * 2)],
                [(1, (a,) + U + V), (-1, (a,) + V * (e + 1))],
                [(1, V * n), (-1, U + V * e), (1, U * 2)],
            ],
        )
    for e in (1, 2, 3):
        for N in range(e + 1, 2 * e + 1):
            n = N - 1
            yield (
                ("t", e, N),
                8 * n + 11,
                [
                    [(1, (d, b))],
                    [(1, X * 2)],
                    [(1, (d,) + V * n)],
                    [(1, (a,) + U), (-1, (a,) + V * e)],
                ],
            )
    e = 2
    for m in (3, 4):
        k = m - e - 1
        yield (
            ("s", e, m),
            6 * m + 2 * k + 7,
            [
                [(1, (d, b))],
                [(1, X * m)],
                [(1, (d,) + V)],
                [(1, (a,) + U * e + (c,)), (-1, (a,) + V + (c,))],
                [(1, (a,) + U * (e + k)), (-1, (a,) + U * k + V)],
            ],
        )


def verify_rational_table(A, relations):
    F = qpa.Field.rational()
    names = [f"a{i}" for i in range(4)]
    Q = qpa.Quiver(
        [str(i) for i in range(3)],
        [(str(i), str(j), g) for (i, j), g in zip(arrows, names)],
    )
    kQ = qpa.PathAlgebra(F, Q)
    generators = [kQ.generator(g) for g in names]

    def path(p):
        v = generators[p[0]]
        for i in p[1:]:
            v = v * generators[i]
        return v

    def relation(terms):
        a, p = terms[0]
        v = path(p).scale_left(F.element(a))
        for a, p in terms[1:]:
            v = v + path(p).scale_left(F.element(a))
        return v

    B = kQ.quotient([relation(rel) for rel in relations])
    entries = {}
    idx = {}
    for elt in B.canonical_basis():
        ((m, f),) = elt.external_representation
        m = tuple(m)
        assert int(f.numerator) == int(f.denominator) == 1
        if len(m) == 1 and m[0] <= 3:
            i = j = m[0] - 1
            word = ("e", i)
        else:
            word = tuple(a - 4 for a in m)
            j = arrows[word[0]][0]
            i = arrows[word[-1]][1]
        k = A.basis[i, j].index(word)
        entries[i, j, k] = elt
        idx[m] = (i, j, k)
    assert len(entries) == sum(sum(r) for r in A.cartan())
    for (i, j, k), table in A.M.items():
        actual = np.zeros_like(table)
        for a in range(table.shape[0]):
            for b in range(table.shape[1]):
                for m, f in (
                    entries[j, k, b] * entries[i, j, a]
                ).external_representation:
                    ii, kk, cc = idx[tuple(m)]
                    assert (ii, kk) == (i, k) and int(f.denominator) == 1
                    actual[a, b, cc] = f.numerator
        assert np.array_equal(
            actual, np.where(table > engine.PR // 2, table - engine.PR, table)
        )
        assert np.max(np.abs(actual), initial=0) <= 1


def classify_table(algebra, seed):
    missing = engine.box_failures(algebra, 3, stop=1)
    if missing:
        weight = missing[0]
        proof = certify.pencil(algebra, weight, np.random.default_rng(732), 0)
        assert proof["ok"]
        return {
            "result": "missing",
            "weight": weight,
            "pencil_seed": 732,
            "pencil": proof,
        }
    fan = engine.close_fan(algebra, max_ch=240, K=10, norm_cap=24)
    assert fan["closed"]
    rays = sorted(fan["rays"])
    cones = sorted(tuple(sorted(rays.index(g) for g in c)) for c in fan["chamber_list"])
    certify.check_cover(rays, cones)
    pairs = certify.pairs_for(cones)
    minors = [
        certify.integral_minors(
            algebra, rays[i], rays[j], seed + idx, allow_extension=True
        )
        for idx, (i, j) in enumerate(pairs)
    ]
    largest = max(
        sum(abs(int(x)) for x in m[:, i])
        for tri in cones
        for m in (sympy.Matrix([rays[j] for j in tri]).inv(),)
        for i in range(3)
    )
    return {
        "result": "finite",
        "rays": rays,
        "cones": cones,
        "ordered_pairs": pairs,
        "max_brick_length": largest,
        "minor_seed": seed,
        "minors": minors,
    }


def emit(name, records):
    from importlib.metadata import version

    record = {
        "name": name,
        "field": "algebraically closed of characteristic zero",
        "vertex_order": ["y", "x", "z"],
        "qpa_rust": version("qpa-rust"),
        "python_flint": version("python-flint"),
        "records": records,
    }
    print(json.dumps(record, separators=(",", ":"), default=int))


def run():
    records = []
    for label, dim, relations in specs():
        algebra, info = qpa_bridge.build(arrows, relations)
        assert info["dim"] == dim
        verify_rational_table(algebra, relations)
        records.append(
            {"label": label, "dimension": dim, **classify_table(algebra, 202612010000)}
        )
    for m, n, weight in [(2, 1, (-2, 0, 3)), (1, 2, (-1, -1, 2))]:
        relations = [
            [(1, (d, b))],
            [(1, (a,) + U * m)],
            [(1, (d,) + V * n)],
            [(1, X * m)],
        ]
        if m == 2:
            relations.append([(1, (a,) + U + V)])
        algebra, info = qpa_bridge.build(arrows, relations)
        verify_rational_table(algebra, relations)
        proof = certify.pencil(algebra, weight, np.random.default_rng(732), 0)
        assert proof["ok"] and proof["nt"] == (30 if m == 2 else 18)
        records.append(
            {
                "label": ["shortened free lower", m, n],
                "dimension": info["dim"],
                "result": "missing",
                "weight": weight,
                "pencil_seed": 732,
                "pencil": proof,
            }
        )
    assert len(records) == 14
    emit("one-turn-hub-images", records)


if __name__ == "__main__":
    run()
