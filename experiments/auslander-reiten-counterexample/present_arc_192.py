"""The six-vertex ARC algebra in QPA right-module conventions, over the rationals.

In a relation, a.b means first traverse a, then b. Each line is zero.
The third entry of each arrow is its action on the eight-dimensional mark.
"""
import argparse
import json
from fractions import Fraction
from importlib.metadata import version
from pathlib import Path

import qpa


MARKED_DIMENSIONS = [2, 2, 1, 1, 1, 1]
ARROWS = [
    (0, 0, [[0, 0], [0, 0]]),  # a0
    (0, 0, [[0, 0], [0, 0]]),  # a1
    (0, 0, [[0, 1], [0, 0]]),  # a2
    (0, 0, [[0, 1], [0, 0]]),  # a3
    (1, 1, [[0, 0], [0, 0]]),  # a4
    (1, 1, [[0, 0], [0, 0]]),  # a5
    (1, 1, [[0, 1], [0, 0]]),  # a6
    (1, 1, [[0, 1], [0, 0]]),  # a7
    (0, 1, [[1, 0], [0, 1]]),  # a8
    (0, 1, [[1, 0], [0, -1]]),  # a9
    (2, 2, [[0]]),  # a10
    (3, 3, [[0]]),  # a11
    (2, 0, [[1, 0]]),  # a12
    (3, 0, [[0, 1]]),  # a13
    (3, 2, [[0]]),  # a14
    (3, 2, [[0]]),  # a15
    (2, 3, [[1]]),  # a16
    (2, 3, [[1]]),  # a17
    (4, 4, [[0]]),  # a18
    (5, 5, [[0]]),  # a19
    (4, 5, [[1]]),  # a20
    (4, 5, [[1]]),  # a21
    (5, 4, [[0]]),  # a22
    (5, 4, [[0]]),  # a23
    (4, 0, [[1, 0]]),  # a24
    (5, 0, [[0, 0]]),  # a25
    (5, 0, [[0, 0]]),  # a26
    (5, 1, [[1, 0]]),  # a27
]

RELATIONS = """
1*a0.a0
1*a0.a1 -1*a1.a0
1*a1.a1
1*a0.a2 1*a2.a0
1*a1.a2 -1*a2.a1
1*a2.a2
1*a0.a3 -1*a3.a0
1*a1.a3 -1*a3.a1
1*a2.a3 -1/2*a3.a2
1*a3.a3
1*a4.a4
1*a4.a5 -1*a5.a4
1*a5.a5
1*a4.a6 1*a6.a4
1*a5.a6 -1*a6.a5
1*a6.a6
1*a4.a7 -1*a7.a4
1*a5.a7 -1*a7.a5
1*a6.a7 -1/2*a7.a6
1*a7.a7
1*a0.a8 -1*a8.a4
1*a1.a8 -1/2*a8.a5
1*a2.a8 -1*a8.a6
1*a3.a8 -1*a8.a7
1*a0.a9 -1*a9.a4
1*a1.a9 -1*a9.a5
1*a2.a9 1*a9.a6
1*a3.a9 1*a9.a7
1*a10.a10
1*a11.a11
1*a10.a12 -1*a12.a0
1*a12.a1
1*a12.a8 -1*a12.a9
1*a11.a13 -1*a13.a0
1*a13.a1
1*a13.a8 1*a13.a9
1*a11.a14 1*a14.a10
1*a13.a2 -1*a14.a12
1*a14.a16
1*a11.a15 -1*a15.a10
1*a13.a3 -1*a15.a12
1*a14.a17 -1/2*a15.a16
1*a15.a17
1*a10.a16 1*a16.a11
1*a12.a2 -1*a16.a13
1*a16.a14
1*a10.a17 -1*a17.a11
1*a12.a3 -1*a17.a13
1*a16.a15 -1/2*a17.a14
1*a17.a15
1*a18.a18
1*a19.a19
1*a18.a20 -1/2*a20.a19
1*a20.a23
1*a20.a26
1*a18.a21 -1*a21.a19
1*a21.a22
1*a20.a22 1*a21.a23
1*a21.a25
1*a19.a22 -2*a22.a18
1*a22.a21
1*a19.a23 -1*a23.a18
1*a23.a20
1*a22.a20 1*a23.a21
1*a20.a25 1*a21.a26 -1*a24.a0
1*a18.a24 -1*a24.a1
1*a24.a2 -1*a24.a3
1*a20.a27 -1*a24.a8
1*a21.a27 -1*a24.a9
1*a22.a24 -1*a25.a0
1*a19.a25 -2*a25.a1
1*a25.a2 1*a25.a3
1*a25.a9
1*a23.a24 -1*a26.a0
1*a19.a26 -1*a26.a1
1*a26.a2 1*a26.a3
1*a26.a8
1*a25.a8 1*a26.a9 -1*a27.a4
1*a19.a27 -1*a27.a5
1*a27.a6 -1*a27.a7 -1*a22.a20.a27.a6
"""


def exact_scalar(field, number):
    return field.element(number.numerator) / field.element(number.denominator)


def presentation(*, quadratic_limit=False):
    field = qpa.Field.rational()
    vertices = [f"v{i}" for i in range(len(MARKED_DIMENSIONS))]
    arrows = [(vertices[i], vertices[j], f"a{n}") for n, (i, j, _) in enumerate(ARROWS)]
    paths = qpa.PathAlgebra(field, qpa.Quiver(vertices, arrows))
    relations = []
    relation_terms = []
    for line in RELATIONS.strip().splitlines():
        expression = None
        terms = []
        for term in line.split():
            scalar, word = term.split("*")
            coefficient = Fraction(scalar)
            names = word.split(".")
            if quadratic_limit and names == ["a22", "a20", "a27", "a6"]:
                continue
            path = paths.generator(names[0])
            for name in names[1:]:
                path = path * paths.generator(name)
            summand = path.scale_left(exact_scalar(field, coefficient))
            expression = summand if expression is None else expression + summand
            terms.append([coefficient.numerator, coefficient.denominator, names])
        relation_terms.append(terms)
        relations.append(expression)
    algebra = paths.quotient(relations)
    actions = [(f"a{n}", matrix) for n, (_, _, matrix) in enumerate(ARROWS)]
    mark = algebra.module_from_matrices(MARKED_DIMENSIONS, actions)
    assert mark is not None
    return algebra, mark, relation_terms


def verify_quadratic_limit():
    """Compare the radical-graded algebra and the filtered algebra over QQ."""
    fibers = {}
    for label, take_limit, degree_bound in [
        ("quadratic", True, 6), ("original", False, 2),
    ]:
        algebra, mark, relations = presentation(quadratic_limit=take_limit)
        assert int(algebra.dimension()) == 192 and mark is not None
        assert len(relations) == 80
        assert sum(len(word) != 2 for row in relations for _, _, word in row) == int(not take_limit)
        projectives = [list(module.dimension_vector) for module in algebra.indecomposable_projectives()]
        assert [v[4] for v in projectives] == [0, 0, 0, 0, 4, 4]
        # Four copies of the mark have the class of -P0 + P1 + P2 + P4.
        for vertex, multiplicity in enumerate(mark.dimension_vector):
            assert 4 * multiplicity == (
                -projectives[0][vertex] + projectives[1][vertex]
                + projectives[2][vertex] + projectives[4][vertex]
            )
        first_syzygy = mark.projective_cover().kernel_inclusion().source
        second_inclusion = first_syzygy.projective_cover().kernel_inclusion()
        dual_ext2 = second_inclusion.nakayama().kernel()
        assert list(dual_ext2.dimension_vector) == [2, 2, 1, 1, 2, 2]
        top_pairing = mark.hom_dimension_to(dual_ext2)
        assert top_pairing == 0
        source = mark
        self_ext = []
        for degree in range(1, degree_bound + 1):
            self_ext.append(source.ext1_dimensions([mark])[0])
            if degree < degree_bound:
                source = source.first_syzygy()
        assert self_ext == ([0, 1, 1, 1, 1, 1] if take_limit else [0, 0])
        fibers[label] = {
            "algebra_dimension": int(algebra.dimension()),
            "marked_dimensions": list(mark.dimension_vector),
            "indecomposable_projective_dimension_vectors": projectives,
            "positive_mark_self_ext_dimensions": self_ext,
            "dual_regular_ext2_dimension_vector": list(dual_ext2.dimension_vector),
            "hom_dimension_from_mark_to_dual_regular_ext2": top_pairing,
        }
    assert (fibers["quadratic"]["indecomposable_projective_dimension_vectors"]
            == fibers["original"]["indecomposable_projective_dimension_vectors"])
    return {
        "field": "QQ",
        "engine": f"qpa-rust {version('qpa-rust')}",
        "removed_term": "-a22.a20.a27.a6",
        "fibers": fibers,
    }


def verify():
    algebra, mark, relation_terms = presentation()
    assert int(algebra.dimension()) == 192
    assert len(algebra.indecomposable_projectives()) == 6
    projectives = list(algebra.indecomposable_projectives())
    syzygies = [mark]
    regular_ext = []
    mark_ext = []
    for degree in range(1, 5):
        source = syzygies[-1]
        row = source.ext1_dimensions([mark, *projectives])
        mark_ext.append(row[0])
        regular_ext.append(row[1:])
        syzygies.append(source.first_syzygy())
    assert mark_ext == [0, 0, 0, 0]
    assert regular_ext == [[0, 0, 0, 0, 1, 1], [2, 2, 1, 1, 2, 2], [0] * 6, [0] * 6]
    witness = syzygies[2]
    witness_self_ext = witness.ext1_dimensions([witness])[0]
    assert not witness.is_projective and witness_self_ext == 0
    return {
        "field": "QQ",
        "engine": f"qpa-rust {version('qpa-rust')}",
        "convention": "Right modules, row vectors, paths in traversal order",
        "algebra_dimension": 192,
        "vertices": list(range(6)),
        "arrows": [{"name": f"a{n}", "source": i, "target": j, "action": matrix}
                   for n, (i, j, matrix) in enumerate(ARROWS)],
        "relations": relation_terms,
        "marked_dimensions": MARKED_DIMENSIONS,
        "syzygy_dimension_vectors": [list(term.dimension_vector) for term in syzygies],
        "mark_self_ext_degrees_1_to_4": mark_ext,
        "ext_to_projectives_degrees_1_to_4": regular_ext,
        "second_syzygy_first_self_ext": witness_self_ext,
    }


def deformation_weights():
    """Compute radical layers and the two internal degrees on a graded slice."""
    algebra, _, relations = presentation(quadratic_limit=True)
    layer_dimensions = [0] * algebra.loewy_length
    for projective in algebra.indecomposable_projectives():
        term = projective
        for depth in range(algebra.loewy_length):
            if not term.dimension:
                break
            layer_dimensions[depth] += term.top().dimension
            term = term.radical()
    assert layer_dimensions == [6, 28, 56, 60, 34, 8]

    grades = [[1, 2], [2, 3], [0], [1], [0], [1]]
    levels = range(6)
    slots = [(vertex, level) for level in levels for vertex in range(len(grades))]
    vertices = [f"v{v}_{level}" for v, level in slots]
    arrows = [
        (f"v{v}_{level}", f"v{w}_{level + 1}", f"a{index}_{level}")
        for level in levels[:-1] for index, (v, w, _) in enumerate(ARROWS)
    ]
    field = qpa.Field.rational()
    paths = qpa.PathAlgebra(field, qpa.Quiver(vertices, arrows))
    lifted_relations = []
    for level in levels[:-2]:
        for row in relations:
            expression = None
            for numerator, denominator, (first, second) in row:
                word = paths.generator(f"{first}_{level}") * paths.generator(f"{second}_{level + 1}")
                term = word.scale_left(exact_scalar(field, Fraction(numerator, denominator)))
                expression = term if expression is None else expression + term
            lifted_relations.append(expression)
    strip = paths.quotient(lifted_relations)

    def graded_target(internal_degree):
        basis = {
            (v, level): [i for i, d in enumerate(grades[v]) if d == level + internal_degree]
            for v, level in slots
        }
        actions = []
        for level in levels[:-1]:
            for index, (v, w, matrix) in enumerate(ARROWS):
                domain = basis[v, level]
                codomain = basis[w, level + 1]
                if domain and codomain:
                    block = [[matrix[i][j] for j in codomain] for i in domain]
                    actions.append((f"a{index}_{level}", block))
        module = strip.module_from_integer_matrices([len(basis[slot]) for slot in slots], actions)
        assert module is not None and module.dimension == sum(MARKED_DIMENSIONS)
        return module

    source = graded_target(0)
    targets = [graded_target(-2), source]
    rows = []
    for degree in range(1, 4):
        rows.append(source.ext1_dimensions(targets))
        if degree < 3:
            source = source.first_syzygy()
    assert int(strip.dimension()) == 656 and rows == [[0, 0], [1, 0], [0, 1]]
    return {
        "field": "QQ",
        "engine": f"qpa-rust {version('qpa-rust')}",
        "quadratic_algebra_radical_layers": layer_dimensions,
        "mark_grades_by_vertex": grades,
        "graded_slice_levels": list(levels),
        "graded_slice_algebra_dimension": int(strip.dimension()),
        "internal_degrees_target_grade_minus_source_grade": [-2, 0],
        "self_ext_dimensions_in_degrees_1_to_3": rows,
    }


def kronecker_support():
    """Restrict the mark and its derived Nakayama cohomology to two arrows."""
    from sympy import Matrix, Rational, zeros

    algebra, mark, _ = presentation()
    assert int(algebra.dimension()) == 192
    first_inclusion = mark.projective_cover().kernel_inclusion()
    second_inclusion = first_inclusion.source.projective_cover().kernel_inclusion()
    # D Ext^i(N,A) is the kernel after applying the Nakayama functor
    # to the inclusion of the ith syzygy in the previous projective.
    first_dual = first_inclusion.nakayama().kernel()
    second_dual = second_inclusion.nakayama().kernel()
    assert mark.nakayama().dimension == 0
    assert list(first_dual.dimension_vector) == [0, 0, 0, 0, 1, 1]
    assert list(second_dual.dimension_vector) == [2, 2, 1, 1, 2, 2]
    pairs = [(8, 9), (17, 16), (20, 21)]
    slopes = [Rational(1), Rational(-1), Rational(1, 2), Rational(-1, 2), Rational(-1, 4)]

    def components(module):
        actions = module.arrow_matrices
        rows = []
        for first, second in pairs:
            source, target, _ = ARROWS[first]
            assert (source, target) == ARROWS[second][:2]
            size = module.dimension_vector[source]
            assert size == module.dimension_vector[target]

            def matrix(index):
                if size == 0:
                    return zeros(0)
                return Matrix([
                    [Rational(int(c.numerator), int(c.denominator)) for c in row]
                    for row in actions[index]
                ])

            x, y = matrix(first), matrix(second)
            assert x.rank() == size
            multiplicities = {}
            for slope in slopes:
                nullity = size - (y - slope * x).rank()
                if nullity:
                    multiplicities[str(slope)] = nullity
            # Equality proves that every summand is a one-dimensional point.
            assert sum(multiplicities.values()) == size
            rows.append(multiplicities)
        return rows

    marked_points = components(mark)
    first_points = components(first_dual)
    second_points = components(second_dual)
    assert marked_points == [{"1": 1, "-1": 1}, {"1": 1}, {"1": 1}]
    assert first_points == [{}, {}, {"-1/2": 1}]
    assert second_points == [
        {"1/2": 1, "-1/2": 1}, {"-1/4": 1}, {"1/2": 1, "-1/2": 1},
    ]
    return {
        "field": "QQ",
        "engine": f"qpa-rust {version('qpa-rust')}",
        "convention": "Right modules over the opposite algebra, paths in traversal order",
        "arrow_pairs": [[f"a{x}", f"a{y}"] for x, y in pairs],
        "point_multiplicities_in_mark": marked_points,
        "point_multiplicities_in_dual_ext1": first_points,
        "point_multiplicities_in_dual_ext2": second_points,
        "regular_dual_dimensions_in_degrees_0_to_2": [0, first_dual.dimension, second_dual.dimension],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--check", action="store_true")
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--kronecker-support", action="store_true",
                       help="compute the restricted modules and their point multiplicities")
    modes.add_argument("--quadratic-limit", action="store_true",
                       help="compare projectives and self-extensions in the two fibers")
    modes.add_argument("--deformation-weights", action="store_true",
                       help="compute the graded inputs to the deformation obstruction")
    args = parser.parse_args()
    if args.quadratic_limit:
        result = verify_quadratic_limit()
    elif args.deformation_weights:
        result = deformation_weights()
    elif args.kronecker_support:
        result = kronecker_support()
    else:
        result = verify()
    encoded = json.dumps(result, indent=2) + "\n"
    if args.check:
        if args.output.read_text() != encoded:
            raise SystemExit("The certificate differs from the rational replay.")
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(encoded)
