"""Low-degree Ext tables for the building blocks of the six-vertex ARC example, over QQ.

Four exact calculations with the QPA engine (right modules, row vectors, paths in
traversal order):

1. the two-dimensional point module over the skew Kronecker algebra
   K_q = B[a; sigma_q]/(a^2), for several q;
2. the two-dimensional cyclic module over the quantum exterior algebra
   k<x,y>/(x^2, y^2, yx - q xy), for several q;
3. the eight-dimensional module on the punctured tensor product of two one-point
   extensions of K_q by a point module (dimension 112);
4. the eight-dimensional module over the six-vertex algebra of dimension 192 and
   over its quadratic limit, in degrees one through six.

Every table is a finite calculation in the listed degrees only.
"""
import argparse
import json
import sys
from fractions import Fraction
from importlib.metadata import version
from pathlib import Path

import qpa

sys.path.insert(0, str(Path(__file__).resolve().parent))
import present_arc_192  # noqa: E402

FIELD = qpa.Field.rational()
TOP = 6


def scalar(number):
    number = Fraction(number)
    return FIELD.element(number.numerator) / FIELD.element(number.denominator)


def build(vertices, arrows, relations):
    """Each relation is a list of (coefficient, [arrow names in traversal order])."""
    paths = qpa.PathAlgebra(FIELD, qpa.Quiver(vertices, arrows))
    expressions = []
    for relation in relations:
        expression = None
        for coefficient, names in relation:
            path = paths.generator(names[0])
            for name in names[1:]:
                path = path * paths.generator(name)
            term = path.scale_left(scalar(coefficient))
            expression = term if expression is None else expression + term
        expressions.append(expression)
    return paths.quotient(expressions)


def ext_table(source, targets):
    """Rows n=1..TOP of dim Ext^n(source, target), by repeated first syzygies."""
    rows = []
    for degree in range(1, TOP + 1):
        rows.append(source.ext1_dimensions(targets))
        if degree < TOP:
            source = source.first_syzygy()
    return rows


def skew_kronecker_relations(q):
    return [
        [(1, ["a0", "a0"])],
        [(1, ["a1", "a1"])],
        [(1, ["a0", "x"]), (-Fraction(q), ["x", "a1"])],
        [(1, ["a0", "y"]), (-1, ["y", "a1"])],
    ]


KRONECKER_ARROWS = [("0", "1", "x"), ("0", "1", "y"), ("0", "0", "a0"), ("1", "1", "a1")]


def skew_kronecker_points():
    rows = {}
    for q in ["2", "1/2", "1", "-1"]:
        algebra = build(["0", "1"], KRONECKER_ARROWS, skew_kronecker_relations(q))
        assert int(algebra.dimension()) == 8

        def point(slope):
            return algebra.module_from_matrices(
                [1, 1], [("x", [[1]]), ("y", [[slope]]), ("a0", [[0]]), ("a1", [[0]])]
            )

        first, second = point(1), point(2)
        table = ext_table(first, [first, second, *algebra.indecomposable_projectives()])
        rows[q] = {
            "self_ext_slope_one": [row[0] for row in table],
            "ext_from_slope_one_to_slope_two": [row[1] for row in table],
            "ext_from_slope_one_to_regular_module": [sum(row[2:]) for row in table],
        }
    assert rows["2"]["self_ext_slope_one"] == [1, 0, 0, 0, 0, 0]
    assert rows["1"]["self_ext_slope_one"] == [2] * 6
    assert rows["-1"]["self_ext_slope_one"] == [1] * 6
    assert all(row["ext_from_slope_one_to_regular_module"] == [2, 0, 0, 0, 0, 0]
               for row in rows.values())
    return rows


def quantum_exterior_points():
    rows = {}
    for q in ["2", "1", "-1"]:
        algebra = build(["o"], [("o", "o", "x"), ("o", "o", "y")], [
            [(1, ["x", "x"])],
            [(1, ["y", "y"])],
            [(1, ["y", "x"]), (-Fraction(q), ["x", "y"])],
        ])
        assert int(algebra.dimension()) == 4
        module = algebra.module_from_matrices(
            [2], [("x", [[0, 1], [0, 0]]), ("y", [[0, 1], [0, 0]])]
        )
        rows[q] = [row[0] for row in ext_table(module, [module])]
    assert rows["2"] == [1, 0, 0, 0, 0, 0]
    return rows


def one_point_extension(q, slope):
    """Adjoin a vertex p whose projective has radical the point of the given slope."""
    arrows = [*KRONECKER_ARROWS, ("p", "0", "c")]
    relations = [
        *skew_kronecker_relations(q),
        [(1, ["c", "a0"])],
        [(1, ["c", "y"]), (-Fraction(slope), ["c", "x"])],
    ]
    action = {"x": 1, "y": slope, "a0": 0, "a1": 0, "c": 1}
    return ["p", "0", "1"], arrows, relations, action


def punctured_product(q_first, q_second):
    """Tensor product of two one-point extensions with the vertex (p,p) removed.

    The vertex (p,p) is a source, so removing it is both a corner and a quotient.
    The module is the radical of the removed projective: one-dimensional at each
    of the eight remaining vertices.
    """
    v1, arrows1, relations1, action1 = one_point_extension(q_first, 1)
    v2, arrows2, relations2, action2 = one_point_extension(q_second, 1)
    keep = [(i, j) for i in v1 for j in v2 if (i, j) != ("p", "p")]
    arrows, actions = [], []
    for source, target, name in arrows1:
        for j in v2:
            if (source, j) in keep and (target, j) in keep:
                arrows.append((f"{source}_{j}", f"{target}_{j}", f"{name}L{j}"))
                actions.append((f"{name}L{j}", [[action1[name]]]))
    for source, target, name in arrows2:
        for i in v1:
            if (i, source) in keep and (i, target) in keep:
                arrows.append((f"{i}_{source}", f"{i}_{target}", f"{name}R{i}"))
                actions.append((f"{name}R{i}", [[action2[name]]]))
    present = {name for _, _, name in arrows}
    relations = []
    for relation in relations1:
        for j in v2:
            words = [(c, [f"{a}L{j}" for a in word]) for c, word in relation]
            if all(name in present for _, word in words for name in word):
                relations.append(words)
    for relation in relations2:
        for i in v1:
            words = [(c, [f"{b}R{i}" for b in word]) for c, word in relation]
            if all(name in present for _, word in words for name in word):
                relations.append(words)
    for source, target, a in arrows1:
        for begin, end, b in arrows2:
            left = [f"{a}L{begin}", f"{b}R{target}"]
            right = [f"{b}R{source}", f"{a}L{end}"]
            if all(name in present for name in left + right):
                relations.append([(1, left), (-1, right)])
    algebra = build([f"{i}_{j}" for i, j in keep], arrows, relations)
    module = algebra.module_from_matrices([1] * len(keep), actions)
    assert module is not None
    return algebra, module


def joins():
    rows = {}
    for q_first, q_second in [("2", "2"), ("2", "1"), ("1", "1")]:
        algebra, module = punctured_product(q_first, q_second)
        assert int(algebra.dimension()) == 112 and module.dimension == 8
        table = ext_table(module, [module, *algebra.indecomposable_projectives()])
        rows[f"{q_first},{q_second}"] = {
            "endomorphism_dimension": module.hom_dimension_to(module),
            "self_ext": [row[0] for row in table],
            "ext_to_regular_module": [sum(row[1:]) for row in table],
        }
    assert rows["2,2"] == {
        "endomorphism_dimension": 1,
        "self_ext": [0, 0, 1, 0, 0, 0],
        "ext_to_regular_module": [0, 0, 8, 0, 0, 0],
    }
    return rows


def six_vertex_pairs():
    rows = {}
    for label, limit in [("original", False), ("quadratic_limit", True)]:
        algebra, mark, _ = present_arc_192.presentation(quadratic_limit=limit)
        assert int(algebra.dimension()) == 192
        projectives = list(algebra.indecomposable_projectives())
        table = ext_table(mark, [mark, *projectives])
        witness = mark.first_syzygy().first_syzygy()
        second = witness.first_syzygy()
        rows[label] = {
            "projective_dimensions": [p.dimension for p in projectives],
            "self_ext_of_mark": [row[0] for row in table],
            "ext_from_mark_to_regular_module": [sum(row[1:]) for row in table],
            "second_syzygy_dimension_vector": list(witness.dimension_vector),
            "second_syzygy_endomorphism_dimension": witness.hom_dimension_to(witness),
            "second_syzygy_self_ext_degrees_1_2": [
                witness.ext1_dimensions([witness])[0], second.ext1_dimensions([witness])[0],
            ],
        }
    assert rows["original"]["self_ext_of_mark"] == [0] * 6
    assert rows["quadratic_limit"]["self_ext_of_mark"] == [0, 1, 1, 1, 1, 1]
    assert rows["original"]["ext_from_mark_to_regular_module"] == [2, 10, 0, 0, 0, 0]
    assert rows["original"]["second_syzygy_self_ext_degrees_1_2"] == [0, 0]
    assert rows["quadratic_limit"]["second_syzygy_self_ext_degrees_1_2"] == [0, 1]
    return rows


def run():
    return {
        "field": "QQ",
        "engine": f"qpa-rust {version('qpa-rust')}",
        "convention": "Right modules, row vectors, paths in traversal order",
        "degrees": list(range(1, TOP + 1)),
        "skew_kronecker_points_by_q": skew_kronecker_points(),
        "quantum_exterior_cyclic_module_self_ext_by_q": quantum_exterior_points(),
        "punctured_products_by_q_pair": joins(),
        "six_vertex_algebra": six_vertex_pairs(),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    encoded = json.dumps(run(), indent=2) + "\n"
    if args.check:
        if args.output.read_text() != encoded:
            raise SystemExit("The certificate differs from the rational replay.")
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(encoded)
