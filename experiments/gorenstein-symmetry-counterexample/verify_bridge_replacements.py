"""Two rational replacements of the bridge in the three-colour Frobenius generator."""

import argparse
import json
import platform
from datetime import datetime, timezone
from importlib.metadata import version
from pathlib import Path

import qpa
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form

POINTS = [[1, 0, 0], [0, 1, 0], [0, 0, 1], [1, 1, 1]]
# Natural irreducible maps. QPA arrows of the right represented category are reversed.
COMMON = [(0, 1), (1, 0), (2, 4), (3, 2), (4, 3)]
EXTRA = {"chain": [(4, 5), (5, 0)], "fork": [(0, 5), (1, 5), (5, 4)]}


def coefficient(i, j):
    return next(p for p in POINTS if sp.Matrix([POINTS[i], POINTS[j], p]).det())


def string(word):
    n = len(word)
    c = [coefficient(a, b) for a, b in zip(word, word[1:])]
    return [
        [
            [
                POINTS[word[r]][j] if r == s else c[r][j] if s == r + 1 else 0
                for s in range(n)
            ]
            for r in range(n)
        ]
        for j in range(3)
    ]


def matrices(kind):
    fork = [
        [
            [POINTS[2][j], coefficient(2, 0)[j], coefficient(2, 1)[j]],
            [0, POINTS[0][j], 0],
            [0, 0, POINTS[1][j]],
        ]
        for j in range(3)
    ]
    return [string(w) for w in [(0, 1), (1, 0), (2, 3), (3, 2), (2,)]] + [
        string((0, 1, 2)) if kind == "chain" else fork
    ]


def transpose(matrices):
    return [[list(row) for row in zip(*matrix)] for matrix in matrices]


def hom_matrix(modules):
    return sp.Matrix([[a.hom_dimension_to(b) for b in modules] for a in modules])


def local(kronecker, kind, op):
    blocks = matrices(kind)
    if op:
        blocks = [transpose(b) for b in blocks]
    modules = [
        kronecker.module_from_integer_matrices(
            [len(b[0]), len(b[0][0])], list(zip("xyz", b))
        )
        for b in blocks
    ]
    arrows = COMMON + EXTRA[kind]
    if op:
        arrows = [(b, a) for a, b in arrows]
    maps = {(a, b): modules[a].hom_basis_to(modules[b])[0] for a, b in arrows}
    assert all(modules[a].hom_dimension_to(modules[b]) == 1 for a, b in arrows)
    names = {(a, b): f"f{a}_{b}" for a, b in arrows}
    quiver = qpa.Quiver(
        list(map(str, range(6))), [(str(b), str(a), names[a, b]) for a, b in arrows]
    )
    path = qpa.PathAlgebra(qpa.Field.rational(), quiver)
    relations = [
        path.generator(names[c, d]) * path.generator(names[a, b])
        for a, b in arrows
        for c, d in arrows
        if b == c and maps[a, b].compose(maps[c, d]).is_zero
    ]
    h = path.quotient(relations)
    cartan = hom_matrix(modules)
    assert int(h.dimension()) == sum(cartan) == 16

    def hom(target):
        spaces = [m.hom_basis_with_coefficients_to(target) for m in modules]
        actions = []
        for i, j in arrows:
            if spaces[i].dimension and spaces[j].dimension:
                entries = [
                    spaces[i].coefficients(maps[i, j].compose(f))
                    for f in spaces[j].basis
                ]
                actions.append((names[i, j], entries))
        return h.module_from_matrices([s.dimension for s in spaces], actions)

    assert all(
        hom(m).isomorphic_to(p) for m, p in zip(modules, h.indecomposable_projectives())
    )
    s_top, i1 = kronecker.indecomposable_injectives()
    i2 = s_top.d_tr()
    assert [i1.dimension_vector, i2.dimension_vector, i1.d_tr().dimension_vector] == [
        [3, 1],
        [8, 3],
        [21, 8],
    ]
    assert i1.hom_dimension_to(i2) == i1.hom_dimension_to(i1.d_tr()) == 0
    targets = [m.d_tr() for m in modules] + [i1, i2]
    tests = []
    for j, t in enumerate(targets):
        m = hom(t)
        if kind == "chain" or (op and j != 5):
            assert not m.is_projective and m.first_syzygy().is_projective
            tests.append(1)
        else:
            n = 2 if (op or j in (4, 5)) else 1
            y = m.nth_syzygy(n)
            assert not y.is_projective and y.isomorphic_to(y.first_syzygy())
            if not op:
                k = [5, 5, 3, 4, 1, 6, 2, 4][j]
                a, b = h.simple_modules()[:2]
                assert y.isomorphic_to(qpa.MatrixModule.direct_sum([a, b] * k))
            tests.append({"period": 1, "first_degree": n, "syzygy": y.dimension_vector})
    out = {
        "cartan": cartan.tolist(),
        "algebra_dimension": 16,
        "relations": len(relations),
        "loewy_length": int(h.loewy_length),
        "tests": tests,
    }
    if kind == "fork":
        assert len(relations) == 8 and int(h.loewy_length) == 3
        paths = []
        for basis in h.canonical_basis():
            ((word, c),) = basis.representative.terms
            walk = [str(a) for a in word.walk]
            if len(walk) == 2:
                edges = {name: (b, a) for (a, b), name in names.items()}
                a, b = edges[walk[0]]
                _, c = edges[walk[1]]
                paths.append([a, b, c])
        assert sorted(paths) == (
            [[2, 4, 3], [5, 4, 3]] if op else [[3, 4, 2], [3, 4, 5]]
        )
        simples = h.simple_modules()
        projectives = h.indecomposable_projectives()
        finite = {2: 1, 3: 2, 4: 3, 5: 1} if op else {2: 2, 3: 1}
        for i, d in finite.items():
            assert simples[i].projective_dimension(d) == d
        # Both simples at the source two-cycle have infinitely returning summands.
        for i in (0, 1):
            assert simples[1 - i].is_direct_summand_of(simples[i].first_syzygy())
        if not op:
            assert simples[0].is_direct_summand_of(simples[5].first_syzygy())
            assert simples[5].is_direct_summand_of(simples[4].first_syzygy())
            assert (
                simples[2]
                .hom_basis_to(projectives[4])[0]
                .cokernel()
                .projective_dimension(3)
                == 3
            )
        out.update(
            two_step_paths=sorted(paths),
            finite_simple_pds=finite,
            little_finitistic_dimension=3,
        )
    return out


def corner(target, x, y, into):
    (a,) = x.hom_basis_to(y)
    (b,) = y.hom_basis_to(x)
    if into:
        source = target.hom_basis_with_coefficients_to(x)
        dest = target.hom_basis_with_coefficients_to(y)
        maps = [dest.coefficients(f.compose(a)) for f in source.basis]
        back = [source.coefficients(f.compose(b)) for f in dest.basis]
    else:
        source = x.hom_basis_with_coefficients_to(target)
        dest = y.hom_basis_with_coefficients_to(target)
        maps = [dest.coefficients(b.compose(f)) for f in source.basis]
        back = [source.coefficients(a.compose(f)) for f in dest.basis]

    def rank(rows):
        return (
            sp.Matrix([[sp.Rational(str(c)) for c in row] for row in rows]).rank()
            if rows and rows[0]
            else 0
        )

    return [source.dimension, dest.dimension, int(rank(maps)), int(rank(back))]


def global_corners(kind):
    verts = list(map(str, range(3)))
    q = qpa.Quiver(
        verts, [(str(i), str((i + 1) % 3), c + str(i)) for i in range(3) for c in "xyz"]
    )
    path = qpa.PathAlgebra(qpa.Field.rational(), q)
    rel = []
    for i in range(3):
        first = [path.generator(c + str(i)) for c in "xyz"]
        last = [path.generator(c + str((i + 1) % 3)) for c in "xyz"]
        for a in range(3):
            for b in range(3):
                if (a, b) != (0, 0):
                    term = first[a] * last[b]
                    rel.append(term - first[0] * last[0] if a == b else term)
    r = path.quotient(rel)
    gens = [*r.indecomposable_projectives(), *r.simple_modules()]
    for b in matrices(kind):
        gens.append(
            r.module_from_integer_matrices(
                [len(b[0]), len(b[0][0]), 0], [(c + "0", m) for c, m in zip("xyz", b)]
            )
        )
    gens.append(
        r.module_from_integer_matrices(
            [0, 3, 1],
            [(c + "1", [[int(i == j)] for i in range(3)]) for j, c in enumerate("xyz")],
        )
    )
    cart = hom_matrix(gens)
    smith = list(smith_normal_form(cart, domain=sp.ZZ).diagonal())
    assert int(sum(cart)) == 161 and smith == [1] * 12 + [0]
    assert hermite_normal_form(cart) == hermite_normal_form(cart.T)
    data = []
    for into in (False, True):
        tests = [corner(t, gens[6], gens[7], into) for t in gens]
        fails = [i for i, (a, b, s, t) in enumerate(tests) if not (a == b == s + t)]
        assert fails == ([11] if kind == "fork" and not into else [])
        data.append(tests)
    return {
        "dimension": 161,
        "smith": smith,
        "cartan": cart.tolist(),
        "corner_maps_from_source_pair": data[0],
        "corner_maps_to_source_pair": data[1],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--verify", type=Path)
    group.add_argument("--output", type=Path)
    args = parser.parse_args()
    k = qpa.PathAlgebra(
        qpa.Field.rational(), qpa.Quiver(["u", "v"], [("u", "v", c) for c in "xyz"])
    )
    cases = {
        key: {
            "matrices": matrices(key),
            "global": global_corners(key),
            "original": local(k, key, False),
            "reflected": local(k, key, True),
        }
        for key in ("chain", "fork")
    }
    result = json.loads(json.dumps(cases, default=int))
    if args.output:
        metadata = {
            "field": "Q",
            "run_utc": datetime.now(timezone.utc).isoformat(),
            "qpa-rust": version("qpa-rust"),
            "python": platform.python_version(),
            "sympy": sp.__version__,
            "agent": "Codex finite_side",
        }
        args.output.write_text(
            json.dumps({"run": metadata, "cases": result}, separators=(",", ":")) + "\n"
        )
    else:
        record = json.loads(args.verify.read_text())
        assert record["run"]["field"] == "Q" and record["cases"] == result
    print(
        "Verified both 161-dimensional regular-side tests, two-cycle ranks and fork finitistic dimensions."
    )


if __name__ == "__main__":
    main()
