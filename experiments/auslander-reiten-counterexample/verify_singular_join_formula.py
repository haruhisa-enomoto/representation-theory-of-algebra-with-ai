"""Exact checks of circles, cones and joins over one-point extensions (QQ, qpa-rust).

Mathematical setting (note 2026-12-06-165933, Sections 7 and 8).  For a module V
over an algebra R, the one-point extension A = R[V] has a new source vertex w
whose indecomposable projective P_w has radical V.  For two such pairs, the join
algebra T is the tensor product A1 (x) A2 with the vertex (w, w) removed, and the
join module X is the radical of the projective at (w, w).  The vertex (w, w) is
a source, so modules supported off it have the same projective resolutions over
T and over A1 (x) A2; every Ext group below is an Ext group over T.  A case given
by a single pointed algebra R[V] computes with T = R and X = V.

Conventions: QPA right modules, row vectors, paths in traversal order
(a.b means first a, then b).  An arrow u -> v acts as a map from the space at u
to the space at v, so these right modules are the left modules of the note.

Each case computes
  * dim Ext^n_T(X, X) and dim Ext^n_T(X, T) for 0 <= n <= max_degree;
  * if a Tate window is requested, dim Ext^1_T(Omega^a X, Omega^b X) for
    0 <= b <= a + width, where a is the last degree with Ext^a_T(X, T) != 0
    in the computed range (at least 1, and at least the minimum given for the
    case).  When Ext^n_T(X, T) = 0 for all n > a, this number is
    dim Hom_sg(X, X[a - b + 1]).  The vanishing beyond the computed range is a
    theorem of the note (Proposition 7.6, Theorem 8.6), not a computation.
and compares the result with the values predicted in the note.

Run from the repository root:
    uv run python experiments/auslander-reiten-counterexample/verify_singular_join_formula.py \
        --output data/auslander-reiten-counterexample/singular-join-formula.json
Add --fast to skip the four slowest cases (about one minute or more each).
"""
import argparse
import json
import platform
import sys
import time
from datetime import datetime, timezone
from fractions import Fraction
from importlib.metadata import version
from pathlib import Path

import qpa

FIELD = qpa.Field.rational()
Q = 2  # the scalar q of the grading automorphism; any element of infinite order works


def scalar(value):
    value = Fraction(value)
    return FIELD.element(value.numerator) / FIELD.element(value.denominator)


# ---------------------------------------------------------------------------
# Pointed algebras R[V]: quiver, relations, and the source vertex "w".
# ---------------------------------------------------------------------------

def point():
    """k[k]: R = k, V = k (path algebra of w -> p)."""
    return {"vertices": ["w", "p"], "arrows": [("w", "p", "z")], "relations": []}


def truncated_point(n):
    """R = k[a]/(a^n), V = k."""
    return {
        "vertices": ["w", "c"],
        "arrows": [("w", "c", "z"), ("c", "c", "a")],
        "relations": [[(1, ["a"] * n)], [(1, ["z", "a"])]],
    }


def mapping_torus_relations(n):
    """M_h for Lambda0 = k[a]/(a^n), h(a) = Q a: two copies of Lambda0 and W = Lambda0 + Lambda0^h."""
    return [
        [(1, ["a"] * n)], [(1, ["b"] * n)],
        [(1, ["a", "x"]), (-1, ["x", "b"])],
        [(1, ["a", "y"]), (-Q, ["y", "b"])],
    ]


def circle(n):
    """R = M_h for k[a]/(a^n), V = Z = (k, k, 1, 1)."""
    return {
        "vertices": ["w", "c", "d"],
        "arrows": [("w", "c", "z"), ("c", "c", "a"), ("d", "d", "b"),
                   ("c", "d", "x"), ("c", "d", "y")],
        "relations": mapping_torus_relations(n) + [
            [(1, ["z", "a"])],
            [(1, ["z", "x"]), (-1, ["z", "y"])],
        ],
    }


def circle_syzygy(n):
    """R = M_h for k[a]/(a^n), V = Omega Z (generators a at c and x - y at d)."""
    return {
        "vertices": ["w", "c", "d"],
        "arrows": [("w", "c", "z1"), ("w", "d", "z2"), ("c", "c", "a"), ("d", "d", "b"),
                   ("c", "d", "x"), ("c", "d", "y")],
        "relations": mapping_torus_relations(n) + [
            [(1, ["z1"] + ["a"] * (n - 1))],
            [(1, ["z2", "b"]), (-1, ["z1", "x"]), (Fraction(1, Q), ["z1", "y"])],
        ],
    }


def exterior_circle():
    """R = M_h for the exterior algebra on two generators, h = Q^degree, V = Z."""
    relations = []
    for (u, v) in [("a1", "a2"), ("b1", "b2")]:
        relations += [[(1, [u, u])], [(1, [v, v])], [(1, [u, v]), (1, [v, u])]]
    for i in (1, 2):
        relations.append([(1, [f"a{i}", "x"]), (-1, ["x", f"b{i}"])])
        relations.append([(1, [f"a{i}", "y"]), (-Q, ["y", f"b{i}"])])
        relations.append([(1, ["z", f"a{i}"])])
    relations.append([(1, ["z", "x"]), (-1, ["z", "y"])])
    return {
        "vertices": ["w", "c", "d"],
        "arrows": [("w", "c", "z"), ("c", "c", "a1"), ("c", "c", "a2"),
                   ("d", "d", "b1"), ("d", "d", "b2"), ("c", "d", "x"), ("c", "d", "y")],
        "relations": relations,
    }


def quantum_pair(parameters=(1, Q ** 3)):
    """R = k<x, y>/(x^2, y^2, xy + Q yx), self-injective of dimension 4; V = sum of R/(x + l y)R.

    The syzygy of R/(x + l y)R is R/(x + (l/Q) y)R, and the stable Hom from the
    module with parameter m to the one with parameter l is k for m = l and for
    m = l/Q, and 0 otherwise.  So for the parameters 1 and Q^3 the singular
    self-maps of V have dimensions 1, 1, 2, 2, 1, 1 in degrees -3, -2, 0, 1, 3, 4.
    """
    relations = [[(1, ["x", "x"])], [(1, ["y", "y"])], [(1, ["x", "y"]), (Q, ["y", "x"])]]
    arrows = []
    for index, parameter in enumerate(parameters):
        arrows.append(("w", "c", f"z{index}"))
        relations.append([(1, [f"z{index}", "x"]), (parameter, [f"z{index}", "y"])])
    arrows += [("c", "c", "x"), ("c", "c", "y")]
    return {"vertices": ["w", "c"], "arrows": arrows, "relations": relations}


def tensor(left, right):
    """Tensor product of two pointed algebras; its source (w, w) is again called w."""
    def vertex(i, j):
        return "w" if (i, j) == ("w", "w") else f"{i}_{j}"

    vertices = [vertex(i, j) for i in left["vertices"] for j in right["vertices"]]
    arrows, relations = [], []
    for (s, t, name) in left["arrows"]:
        for j in right["vertices"]:
            arrows.append((vertex(s, j), vertex(t, j), f"L{name}__{j}"))
    for (s, t, name) in right["arrows"]:
        for i in left["vertices"]:
            arrows.append((vertex(i, s), vertex(i, t), f"R{name}__{i}"))
    for relation in left["relations"]:
        for j in right["vertices"]:
            relations.append([(c, [f"L{n}__{j}" for n in word]) for c, word in relation])
    for relation in right["relations"]:
        for i in left["vertices"]:
            relations.append([(c, [f"R{n}__{i}" for n in word]) for c, word in relation])
    for (s, t, alpha) in left["arrows"]:
        for (u, v, beta) in right["arrows"]:
            relations.append([
                (1, [f"L{alpha}__{u}", f"R{beta}__{t}"]),
                (-1, [f"R{beta}__{s}", f"L{alpha}__{v}"]),
            ])
    return {"vertices": vertices, "arrows": arrows, "relations": relations}


def build(spec):
    paths = qpa.PathAlgebra(FIELD, qpa.Quiver(spec["vertices"], spec["arrows"]))
    relations = []
    for relation in spec["relations"]:
        expression = None
        for coefficient, word in relation:
            path = paths.generator(word[0])
            for name in word[1:]:
                path = path * paths.generator(name)
            term = path.scale_left(scalar(coefficient))
            expression = term if expression is None else expression + term
        relations.append(expression)
    return paths.quotient(relations)


# ---------------------------------------------------------------------------
# Cases: (description, builder, max_degree, tate_width, expected values, slow?)
# ---------------------------------------------------------------------------

def zeros(n):
    return [0] * n


CIRCLE = {"ext_X_X": [1, 1] + zeros(6), "ext_X_T": [0, 2] + zeros(6), "tate": {0: 1, 1: 1}}
JOIN2 = {"ext_X_X": [1, 0, 0, 1] + zeros(4), "ext_X_T": [0, 0, 0, 8] + zeros(4), "tate": {0: 1, 3: 1}}

CASES = {
    "circle_2": ("Z over M_h, Lambda0 = k[a]/(a^2)", lambda: circle(2), 7, 6, CIRCLE, False),
    "circle_3": ("Z over M_h, Lambda0 = k[a]/(a^3)", lambda: circle(3), 7, 6, CIRCLE, False),
    "circle_4": ("Z over M_h, Lambda0 = k[a]/(a^4)", lambda: circle(4), 7, 6, CIRCLE, False),
    "circle_exterior": ("Z over M_h, Lambda0 = exterior algebra on two generators",
                        exterior_circle, 7, 6, CIRCLE, False),
    "circle_syzygy_2": ("Omega Z over M_h, Lambda0 = k[a]/(a^2)", lambda: circle_syzygy(2), 6, 7,
                        {"ext_X_X": [3, 1] + zeros(5), "ext_X_T": [4] + zeros(6), "tate": {0: 1, 1: 1}},
                        False),
    "cone_truncated_2": ("point * (k[a]/(a^2), k)", lambda: tensor(point(), truncated_point(2)), 7, 0,
                         {"ext_X_X": [1] + zeros(7), "ext_X_T": [0] + [1] * 7}, False),
    "cone_truncated_3": ("point * (k[a]/(a^3), k)", lambda: tensor(point(), truncated_point(3)), 7, 0,
                         {"ext_X_X": [1] + zeros(7), "ext_X_T": [0] + [1] * 7}, False),
    "cone_circle_2": ("point * circle_2", lambda: tensor(point(), circle(2)), 7, 6,
                      {"ext_X_X": [1] + zeros(7), "ext_X_T": [0, 0, 3] + zeros(5), "tate": {0: 1, 1: 1}},
                      False),
    "cone_circle_syzygy_2": ("point * circle_syzygy_2", lambda: tensor(point(), circle_syzygy(2)), 6, 7,
                             {"ext_X_X": [1] + zeros(6), "ext_X_T": [0, 6, 1] + zeros(4),
                              "tate": {0: 1, 1: 1}}, False),
    "join_2_2": ("circle_2 * circle_2", lambda: tensor(circle(2), circle(2)), 7, 9, JOIN2, False),
    "join_2_3": ("circle_2 * circle_3", lambda: tensor(circle(2), circle(3)), 7, 9, JOIN2, False),
    "join_3_3": ("circle_3 * circle_3", lambda: tensor(circle(3), circle(3)), 7, 9, JOIN2, True),
    "join_2_exterior": ("circle_2 * circle_exterior", lambda: tensor(circle(2), exterior_circle()), 6, 5,
                        {"ext_X_X": [1, 0, 0, 1] + zeros(3), "ext_X_T": [0, 0, 0, 8] + zeros(3),
                         "tate": {0: 1, 3: 1}}, True),
    "join_syzygy_circle": ("circle_syzygy_2 * circle_2", lambda: tensor(circle_syzygy(2), circle(2)), 6, 7,
                           {"ext_X_X": [1, 0, 2, 1] + zeros(3), "ext_X_T": [0, 0, 16, 2] + zeros(3),
                            "tate": {0: 1, 3: 1}}, False),
    "join_syzygy_syzygy": ("circle_syzygy_2 * circle_syzygy_2",
                           lambda: tensor(circle_syzygy(2), circle_syzygy(2)), 6, 7,
                           {"ext_X_X": [1, 4, 4, 1] + zeros(3), "ext_X_T": [0, 32, 8] + zeros(4),
                            "tate": {0: 1, 3: 1}}, False),
    "quantum_pair": ("V = R/(x+y)R + R/(x+8y)R over the quantum exterior algebra R", quantum_pair, 6, 9,
                     {"ext_X_X": [6, 2, 0, 1, 1, 0, 0], "ext_X_T": [4] + zeros(6),
                      "tate": {-3: 1, -2: 1, 0: 2, 1: 2, 3: 1, 4: 1}, "tate_reference_min": 5}, False),
    "cone_quantum_pair": ("point * quantum_pair", lambda: tensor(point(), quantum_pair()), 7, 9,
                          {"ext_X_X": [1] + zeros(7), "ext_X_T": [0, 9, 2, 0, 1, 1, 0, 0],
                           "tate": {-3: 1, -2: 1, 0: 2, 1: 2, 3: 1, 4: 1}}, False),
    "join_quantum_pair_circle": ("quantum_pair * circle_2", lambda: tensor(quantum_pair(), circle(2)), 8, 6,
                                 {"ext_X_X": [1, 0, 5, 2, 0, 1, 1, 0, 0],
                                  "ext_X_T": [0, 0, 22, 4, 0, 2, 2, 0, 0],
                                  "tate": {-1: 1, 0: 2, 2: 1, 3: 2, 5: 1, 6: 1}}, False),
    "join_quantum_pair_quantum_pair": ("quantum_pair * quantum_pair",
                                       lambda: tensor(quantum_pair(), quantum_pair()), 11, 7,
                                       {"ext_X_X": [1, 25, 20, 4, 10, 14, 4, 1, 2, 1, 0, 0],
                                        "ext_X_T": [0, 56, 16, 0, 8, 8] + zeros(6),
                                        "tate": {-5: 1, -4: 2, -3: 1, -2: 2, -1: 6, 0: 5, 1: 3, 2: 8,
                                                 3: 6, 4: 2, 5: 6, 6: 4, 7: 1, 8: 2, 9: 1},
                                        "tate_reference_min": 10}, True),
    "join_2_2_2": ("(circle_2 * circle_2) * circle_2",
                   lambda: tensor(tensor(circle(2), circle(2)), circle(2)), 6, 0,
                   {"ext_X_X": [1, 0, 0, 0, 0, 1, 0], "ext_X_T": [0, 0, 0, 0, 0, 26, 0]}, True),
}


def run(name):
    description, builder, max_degree, tate_width, expected, _ = CASES[name]
    start = time.time()
    spec = builder()
    algebra = build(spec)
    source = spec["vertices"].index("w")
    projectives = list(algebra.indecomposable_projectives())
    p_source = projectives[source]
    others = [p for index, p in enumerate(projectives) if index != source]
    x = p_source.radical()
    ext_xx = [x.hom_dimension_to(x)]
    ext_xt = [sum(x.hom_dimension_to(p) for p in others)]
    syzygies = [x]
    for degree in range(1, max_degree + 1):
        row = syzygies[-1].ext1_dimensions([x, *others])
        ext_xx.append(row[0])
        ext_xt.append(sum(row[1:]))
        print(f"[{name}] degree {degree}: Ext(X,X)={row[0]} Ext(X,T)={sum(row[1:])} "
              f"[{time.time() - start:.1f}s]", file=sys.stderr, flush=True)
        if degree < max_degree or tate_width:
            syzygies.append(syzygies[-1].first_syzygy())
    bound = max([d for d, value in enumerate(ext_xt) if value != 0], default=0)
    result = {
        "case": name,
        "description": description,
        "tensor_algebra_dimension": int(algebra.dimension()),
        "join_algebra_dimension": int(algebra.dimension()) - int(p_source.dimension),
        "module_dimension": int(x.dimension),
        "max_degree": max_degree,
        "ext_X_X": ext_xx,
        "ext_X_T": ext_xt,
        "last_nonzero_ext_X_T_degree": bound,
    }
    assert ext_xx == expected["ext_X_X"], (name, ext_xx)
    assert ext_xt == expected["ext_X_T"], (name, ext_xt)
    if tate_width:
        assert bound < max_degree, name
        a = max(bound, 1, expected.get("tate_reference_min", 0))
        while len(syzygies) <= a + tate_width:
            syzygies.append(syzygies[-1].first_syzygy())
        dims = syzygies[a].ext1_dimensions(syzygies[: a + tate_width + 1])
        tate = {a - b + 1: value for b, value in enumerate(dims)}
        result["tate_reference_syzygy"] = a
        result["tate_window"] = [min(tate), max(tate)]
        result["tate_dimensions"] = {str(m): tate[m] for m in sorted(tate)}
        assert all(m in tate for m in expected["tate"]), (name, tate)
        assert all(value == expected["tate"].get(m, 0) for m, value in tate.items()), (name, tate)
    result["seconds"] = round(time.time() - start, 1)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--output", type=Path)
    parser.add_argument("--fast", action="store_true", help="skip the cases marked slow")
    parser.add_argument("--case", action="append", help="run only these cases")
    args = parser.parse_args()
    names = args.case or [n for n in CASES if not (args.fast and CASES[n][5])]
    results = []
    for name in names:
        results.append(run(name))
        print(f"{name}: verified ({results[-1]['seconds']}s)", flush=True)
    record = {
        "program": "experiments/auslander-reiten-counterexample/verify_singular_join_formula.py",
        "date": datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds"),
        "engine": f"qpa-rust {version('qpa-rust')}",
        "python": platform.python_version(),
        "field": "QQ",
        "q": Q,
        "convention": "QPA right modules, row vectors, paths in traversal order",
        "cases": results,
    }
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(record, indent=1) + "\n")
        print(f"wrote {args.output}")
    print(f"all {len(results)} cases verified")


if __name__ == "__main__":
    main()
