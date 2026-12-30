"""Replay the rational presentation and Ext calculations for the folded point algebra."""

import argparse
from fractions import Fraction
from importlib.metadata import version
import json
from pathlib import Path

import qpa
from sympy import Matrix


VERTICES = ["s", "t", "q"]
ARROWS = [
    ("s", "t", "x"), ("s", "t", "y"), ("s", "s", "a"), ("t", "t", "b"),
    ("t", "s", "h"), ("t", "q", "pxb"), ("t", "q", "pyb"),
    ("t", "q", "pxhx"), ("q", "s", "r"),
]
ACTIONS = {
    "x": [[1, 0], [0, 1]],
    "y": [[1, 0], [0, 3]],
    "h": [[0, 1], [0, 0]],
}
RELATIONS = """
1*x.pyb
1*y.h -1*x.h
1*y.pxb
1*y.pyb -1/2*x.pxb
1*y.pxhx -3*x.pxhx
1*a.x -2*x.b
1*a.y -1*y.b
1*a.a
1*b.b
1*b.h
1*b.pxhx
1*h.a
1*x.b.pyb
1*x.h.y -3*x.h.x
1*y.b.pxb
1*y.b.pyb -1*x.b.pxb
1*h.x.b
1*h.x.h
1*h.x.pxb
1*h.x.pxhx -1*b.pxb -1*b.pyb
1*h.y.b
1*r.x.pxb
1*r.x.pxhx
1*r.x.b.pxb
1*x.b.pxb.r.a
1*x.pxb.r.y.b 2*x.b.pxb.r.y -6*x.pxb.r.x.b -6*x.b.pxb.r.x
1*x.pxhx.r.x.h 1/2*x.pxb.r.a 1*x.b.pxb.r
1*b.pyb.r.x.h 1*b.pxb.r.x.h
1*b.pyb.r.y.b 1*b.pxb.r.x.b
1*pxhx.r.x.h.x 1*pxb.r.x.b 1*b.pxb.r.x 1*b.pyb.r.y 1*pyb.r.y.b
1*x.b.pxb.r.x.b
1*x.b.pxb.r.x.h
1*x.b.pxb.r.y.b
1*b.pxb.r.x.h.x 1*h.y -3*h.x
"""


def presentation():
    field = qpa.Field.rational()
    paths = qpa.PathAlgebra(field, qpa.Quiver(VERTICES, ARROWS))
    relations = []
    serialized = []
    for line in RELATIONS.strip().splitlines():
        terms = []
        polynomial = None
        for term in line.split():
            coefficient, word = term.split("*")
            scalar = Fraction(coefficient)
            arrows = word.split(".")
            value = paths.generator(arrows[0])
            for arrow in arrows[1:]:
                value = value * paths.generator(arrow)
            value = value.scale_left(field.element(scalar.numerator) / field.element(scalar.denominator))
            polynomial = value if polynomial is None else polynomial + value
            terms.append([str(scalar), arrows])
        relations.append(polynomial)
        serialized.append(terms)
    algebra = paths.quotient(relations)
    mark = algebra.module_from_integer_matrices([2, 2, 0], list(ACTIONS.items()))
    assert mark is not None
    return algebra, mark, serialized


def trace_rank(endomorphisms):
    entries = []
    for morphism in endomorphisms:
        matrix = {}
        for vertex, block in enumerate(morphism.vertex_matrices):
            for i, row in enumerate(block):
                for j, scalar in enumerate(row):
                    if not scalar.is_zero:
                        matrix[vertex, i, j] = Fraction(int(scalar.numerator), int(scalar.denominator))
        entries.append(matrix)
    # tr(fg) is a sum of traces on the three vertex spaces.
    gram = [[sum(c * g.get((v, j, i), 0) for (v, i, j), c in f.items())
             for g in entries] for f in entries]
    return Matrix(gram).rank()


def verify():
    algebra, mark, relations = presentation()
    projectives = algebra.indecomposable_projectives()
    syzygy = mark
    rows = []
    vectors = []
    for degree in range(1, 8):
        rows.append(syzygy.ext1_dimensions([mark, *projectives]))
        syzygy = syzygy.first_syzygy()
        vectors.append(syzygy.dimension_vector)
        if degree == 3:
            third = syzygy
    endomorphisms = third.hom_basis_to(third)
    factor_dimension = len(third.hom_factoring_through_projectives_to(third))
    self_ext = third.ext1_dimension(third)
    rank = trace_rank(endomorphisms)
    assert int(algebra.dimension()) == 81 and len(relations) == 34
    assert rows == [[0, 2, 4, 1], [0, 2, 4, 1], [0, 4, 8, 2]] + [[0, 0, 0, 0]] * 4
    assert vectors[2] == [28, 48, 10]
    assert (self_ext, len(endomorphisms), factor_dimension, rank) == (1, 110, 107, 1)
    return {
        "field": "QQ", "engine": f"qpa-rust {version('qpa-rust')}",
        "convention": "Right modules, row vectors, paths in traversal order",
        "vertices": VERTICES, "arrows": ARROWS, "relations": relations,
        "algebra_dimension": 81, "marked_dimensions": [2, 2, 0],
        "marked_actions": ACTIONS, "projectives": [p.dimension_vector for p in projectives],
        "syzygies": vectors, "positive_ext_to_mark_and_projectives": rows,
        "third_syzygy_self_ext1": self_ext, "third_syzygy_end_dimension": len(endomorphisms),
        "third_syzygy_projective_factor_dimension": factor_dimension, "endomorphism_trace_rank": rank,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = verify()
    if args.output:
        args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(result["algebra_dimension"], result["syzygies"][2], result["third_syzygy_self_ext1"])
