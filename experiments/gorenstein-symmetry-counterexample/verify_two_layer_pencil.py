"""Check the two-layer rank-two pencil over the rational dual numbers."""

import argparse
from collections import defaultdict
from itertools import product
from operator import mul
from importlib.metadata import version
import json
from pathlib import Path

import qpa
from sympy import Matrix, QQ, Rational, factor, symbols, zeros
from sympy.polys.matrices import DomainMatrix


def pencil_modules():
    field = qpa.Field.rational()
    quiver = qpa.Quiver(["o", "f"], [("o", "o", "x"), ("o", "f", "a"), ("o", "f", "b")])
    path = qpa.PathAlgebra(field, quiver)
    x, a, b = [path.generator(name) for name in ("x", "a", "b")]
    algebra = path.quotient([x * x, x * a, x * b])
    loop = [[0, 0, 1, 0], [0, 0, 0, 1], [0, 0, 0, 0], [0, 0, 0, 0]]
    first = algebra.module_from_integer_matrices(
        [4, 3],
        [
            ("x", loop),
            ("a", [[0, 0, -1], [1, 0, 0], [0, 0, 0], [0, 0, 0]]),
            ("b", [[0, 1, 0], [0, 0, 1], [0, 0, 0], [0, 0, 0]]),
        ],
    )
    second = algebra.module_from_integer_matrices(
        [4, 2],
        [
            ("x", loop),
            ("a", [[0, 0], [-1, 0], [0, 0], [0, 0]]),
            ("b", [[1, 0], [0, 1], [0, 0], [0, 0]]),
        ],
    )
    projectives = algebra.indecomposable_projectives()
    assert first.first_syzygy().isomorphic_to(projectives[1])
    assert second.first_syzygy().isomorphic_to(
        qpa.MatrixModule.direct_sum([projectives[1]] * 2)
    )
    return projectives + [first, second]


def two_sheet_cover(summands, hom):
    generator = qpa.MatrixModule.direct_sum(summands)
    presentation = generator.endomorphism_as_quiver_algebra_of_basic(summands)
    assert not presentation.relations_may_be_incomplete
    native = presentation.algebra
    assert (
        Matrix([m.dimension_vector for m in native.indecomposable_projectives()])
        == hom.T
    )
    old_arrows = {name for a, b, name in native.quiver.arrows}
    extension = native.trivial_extension().quotient_algebra
    base = extension.quiver
    names = [name for a, b, name in base.arrows]
    assert set(names) >= old_arrows
    assert int(extension.dimension()) == 2 * sum(hom)
    vertices = [f"q{k}{v}" for k in (0, 1) for v in base.vertices]
    arrows = [
        (f"q{k}{a}", f"q{k ^ (name not in old_arrows)}{b}", f"q{k}{name}")
        for k in (0, 1)
        for a, b, name in base.arrows
    ]
    quiver = qpa.Quiver(vertices, arrows)
    path = qpa.PathAlgebra(qpa.Field.rational(), quiver)
    relations = []
    for relation in extension.relations:
        for layer in (0, 1):
            lifted = path.zero()
            for word, coefficient in relation.external_representation:
                k = layer
                chain = []
                for index in word:
                    assert index > len(base.vertices)
                    name = names[index - len(base.vertices) - 1]
                    chain.append(f"q{k}{name}")
                    k ^= name not in old_arrows
                lifted += path.element(quiver.path(chain)).scale_left(coefficient)
            relations.append(lifted)
    cover = path.quotient(relations)
    assert int(cover.dimension()) == 2 * int(extension.dimension())
    return cover


def corner_presentation(cover, keep, multiply=mul):
    """Select radical arrows, then present their products in the QPA corner basis."""

    def ends(element):
        word = element.tip_monomial
        return str(word.source), str(word.target)

    basis = [v for v in cover.canonical_basis() if all(i in keep for i in ends(v))]
    spaces = defaultdict(list)
    for v in basis:
        spaces[ends(v)].append(tuple(v.representative.external_representation[0][0]))

    def column(v, pair):
        result = [0] * len(spaces[pair])
        for word, scalar in v.representative.external_representation:
            result[spaces[pair].index(tuple(word))] += Rational(str(scalar))
        return Matrix(result)

    positive = [v for v in basis if v.tip_monomial.length > 0]
    generators = []
    for pair in spaces:
        a, b = pair
        products = [
            multiply(x, y)
            for x in positive
            for y in positive
            if ends(x)[0] == a and ends(y)[1] == b and ends(x)[1] == ends(y)[0]
        ]
        squares = [column(v, pair) for v in products if not v.is_zero]
        radical = [v for v in positive if ends(v) == pair]
        columns = squares + [column(v, pair) for v in radical]
        if columns:
            chosen = Matrix.hstack(*columns).rref()[1]
            generators.extend(
                radical[k - len(squares)] for k in chosen if k >= len(squares)
            )

    arrows = [(*ends(v), f"m{k}") for k, v in enumerate(generators)]
    quiver = qpa.Quiver(keep, arrows)
    path = qpa.PathAlgebra(qpa.Field.rational(), quiver)
    words, images = defaultdict(list), defaultdict(list)
    pending = []
    for i in keep:
        e = cover.generator(i)
        words[i, i].append(path.generator(i))
        images[i, i].append(column(e, (i, i)))
        pending.append((i, i, e, path.generator(i)))
    relations = []
    for start, end, image, word in pending:
        for arrow, gen in zip(arrows, generators):
            source, target, name = arrow
            if source != end:
                continue
            value = multiply(image, gen)
            new_word = word * path.generator(name)
            if value.is_zero:
                relations.append(new_word)
                continue
            pair = (start, target)
            coordinates = column(value, pair)
            existing = images[pair]
            if not existing or Matrix.hstack(*existing, coordinates).rank() > len(
                existing
            ):
                words[pair].append(new_word)
                existing.append(coordinates)
                pending.append((start, target, value, new_word))
                continue
            expansion = Matrix.hstack(*existing).gauss_jordan_solve(coordinates)[0]
            for c, old_word in zip(expansion, words[pair]):
                if c:
                    new_word -= old_word.scale_left(
                        path.field.element(int(c.p), int(c.q))
                    )
            relations.append(new_word)
    result = path.quotient(relations)
    assert len(pending) == len(basis) == int(result.dimension()) == 75
    return result


def return_products(cover, vertices):
    """Take the QPA 172-dimensional two-sheet cover and the ordered six retained vertices."""
    basis = [
        x
        for x in cover.canonical_basis()
        if str(x.tip_monomial.source) in vertices
        and str(x.tip_monomial.target) in vertices
    ]
    assert len(basis) == 75
    position = {
        tuple(x.representative.external_representation[0][0]): i
        for i, x in enumerate(basis)
    }
    endpoints = [
        (
            vertices.index(str(x.tip_monomial.source)),
            vertices.index(str(x.tip_monomial.target)),
        )
        for x in basis
    ]
    parts = defaultdict(list)
    for i, pair in enumerate(endpoints):
        parts[pair].append(i)
    cross = [i for i, (s, t) in enumerate(endpoints) if (s < 2) != (t < 2)]
    multiplication = {}
    for i, j in product(range(75), repeat=2):
        if endpoints[i][1] != endpoints[j][0]:
            continue
        value = basis[i] * basis[j]
        if not value.is_zero:
            multiplication[i, j] = [
                (position[tuple(word)], Rational(str(c)))
                for word, c in value.representative.external_representation
            ]

    variables = {}
    coordinates = []
    for i, j in product(cross, repeat=2):
        if endpoints[i][1] != endpoints[j][0]:
            continue
        output = variables[i, j] = {}
        for k in parts[endpoints[i][0], endpoints[j][1]]:
            output[k] = len(coordinates)
            coordinates.append((i, j, k))

    # The first-order associativity equation is the full equation: both nested
    # correction terms vanish because a return product always lies on a diagonal.
    positive = [i for i, x in enumerate(basis) if x.tip_monomial.length]
    equations = set()
    for a, b, c in product(positive, repeat=3):
        if endpoints[a][1] != endpoints[b][0] or endpoints[b][1] != endpoints[c][0]:
            continue
        rows = defaultdict(lambda: defaultdict(int))
        for v, k in variables.get((a, b), {}).items():
            for h, s in multiplication.get((v, c), []):
                rows[h][k] += s
        for v, s in multiplication.get((a, b), []):
            for h, k in variables.get((v, c), {}).items():
                rows[h][k] += s
        for v, k in variables.get((b, c), {}).items():
            for h, s in multiplication.get((a, v), []):
                rows[h][k] -= s
        for v, s in multiplication.get((b, c), []):
            for h, k in variables.get((a, v), {}).items():
                rows[h][k] -= s
        for row in rows.values():
            terms = tuple(sorted((k, v) for k, v in row.items() if v))
            if terms:
                equations.add(
                    terms if terms[0][1] > 0 else tuple((k, -v) for k, v in terms)
                )

    linear = DomainMatrix.from_dod(
        {
            i: {j: QQ.convert(v) for j, v in row}
            for i, row in enumerate(sorted(equations))
        },
        (len(equations), len(coordinates)),
        QQ,
    )
    solutions = linear.nullspace()
    assert linear.shape == (1212, 282) and solutions.shape == (1, 282)
    nonzero = [
        (coordinates[j], QQ.to_sympy(value))
        for (i, j), value in solutions.to_dok().items()
    ]
    assert len(nonzero) == 30
    assert len({(a, b) for (a, b, c), value in nonzero}) == 30
    upper = set()
    lower = set()
    for (a, b, c), v in nonzero:
        multiplication.setdefault((a, b), []).append((c, v))
        (upper if endpoints[c][0] < 2 else lower).add(c)
    assert len(upper) == 1 and len(lower) == 25

    def degree(path):
        # The old loop has degree 1. In QPA's basic endomorphism presentation
        # a6 is the only arrow of degree 1; te_a1_2_2 is its degree -1 dual.
        result = 0
        for name in str(path).split("*"):
            layer, letter = name[1], name[2:]
            result += int(letter == "a6") - int(letter == "te_a1_2_2")
            if letter.startswith("te_") and layer == "0":
                result += 3
        return result

    weights = [degree(x.tip_monomial) for x in basis]
    assert all(
        weights[i] + weights[j] == weights[k]
        for (i, j), terms in multiplication.items()
        for k, value in terms
        if value
    )
    t = symbols("t")
    hilbert = zeros(6)
    for (i, j), weight in zip(endpoints, weights):
        hilbert[i, j] += t**weight
    determinant = factor(hilbert.det(method="domain-ge"))
    assert (determinant + 2 * (3 * t**3 - 5 * t**2 - t - 1)).expand() == 0
    correction = {}
    for (i, j, k), coefficient in nonzero:
        left = tuple(basis[i].representative.external_representation[0][0])
        right = tuple(basis[j].representative.external_representation[0][0])
        correction[left, right] = basis[k].scale_left(
            cover.field.element(int(coefficient.p), int(coefficient.q))
        )

    def paired_product(left, right):
        value = left * right
        for word, coefficient in left.representative.external_representation:
            for (
                other_word,
                other_coefficient,
            ) in right.representative.external_representation:
                term = correction.get((tuple(word), tuple(other_word)))
                if term is not None:
                    value += term.scale_left(coefficient * other_coefficient)
        return value

    algebra = corner_presentation(cover, vertices, paired_product).opposite()
    syzygy = algebra.indecomposable_injectives()[5]
    for _ in range(3):
        syzygy = syzygy.first_syzygy()
    assert syzygy.dimension_vector == [2, 0, 2, 0, 4, 4]
    assert syzygy.top().dimension_vector == [2, 0, 0, 0, 0, 0]
    assert not any(s.is_direct_summand_of(syzygy) for s in algebra.simple_modules())
    return {
        "nonzero_return_third_syzygy": {
            "dimension": syzygy.dimension_vector,
            "top": syzygy.top().dimension_vector,
            "split_simple_indices": [],
        },
        "unknowns": len(coordinates),
        "distinct_nontrivial_equations": len(equations),
        "rational_kernel_dimension": solutions.shape[0],
        "normalized_return_structure_constants": len(nonzero),
        "upper_and_lower_image_dimensions": [len(upper), len(lower)],
        "graded_cartan_rows_native_opposite": [
            [str(x) for x in row] for row in hilbert.tolist()
        ],
        "graded_cartan_determinant": str(determinant),
    }


def compute(with_returns=False):
    modules = pencil_modules()
    hom = Matrix([[x.hom_dimension_to(y) for x in modules] for y in modules])
    assert hom == Matrix([[2, 2, 2, 2], [0, 1, 0, 0], [4, 3, 5, 4], [4, 2, 6, 6]])
    z = symbols("z", nonzero=True)
    pencil = (
        hom[:2, :2]
        .row_join(z * hom[:, :2].T)
        .col_join((z * hom[:2, :].T).row_join(hom))
    )
    assert factor(pencil.det()) == 8
    comparisons = []
    for matrix in (pencil, pencil.T):
        comparison = (matrix.inv() * matrix.T.subs(z, 1 / z)).applyfunc(factor)
        for entry in comparison:
            poly = (z * entry).cancel().as_poly(z)
            assert poly is not None and all(c.is_Integer for c in poly.all_coeffs())
        comparisons.append([[str(c) for c in row] for row in comparison.tolist()])

    cover = two_sheet_cover(modules, hom)
    keep = ["q0v1", "q0v2", "q1v1", "q1v2", "q1v3", "q1v4"]
    if with_returns:
        return return_products(cover, keep)
    # The QPA endomorphism construction used the transpose of the stated Hom convention.
    algebra = corner_presentation(cover, keep).opposite()
    cartan = Matrix([m.dimension_vector for m in algebra.indecomposable_projectives()])
    assert cartan == pencil.subs(z, 1)
    simple = algebra.simple_modules()[0]
    coordinates = Matrix([simple.dimension_vector]) * cartan.inv()
    assert coordinates == Matrix([[1, -2, -1, 0, 2, -1]]) / 2
    injectives = algebra.indecomposable_injectives()
    assert all(m.is_projective for m in injectives[:4])
    assert (
        injectives[4]
        .first_syzygy()
        .first_syzygy()
        .isomorphic_to(algebra.simple_modules()[3])
    )
    x = injectives[5]
    profiles = []
    for depth in range(4):
        profiles.append(
            {
                "syzygy": depth,
                "dimension": x.dimension_vector,
                "top": x.top().dimension_vector,
            }
        )
        if depth < 3:
            x = x.first_syzygy()
    assert x.dimension_vector == [2, 0, 2, 0, 4, 4]
    assert x.top().dimension_vector == [2, 0, 0, 0, 0, 2]
    assert qpa.MatrixModule.direct_sum([simple, simple]).is_direct_summand_of(x)
    return {
        "field": "rational",
        "qpa_rust": version("qpa-rust"),
        "dimension": int(algebra.dimension()),
        "endomorphism_cartan": hom.tolist(),
        "ordinary_right_projective_rows": cartan.tolist(),
        "crossing_graded_determinant": 8,
        "graded_comparisons": comparisons,
        "right_injective_W": profiles,
        "upper_o_simple_multiplicity": 2,
        "upper_o_simple_coordinates": [str(c) for c in coordinates],
        "second_syzygy_of_right_injective_L": "lower f simple",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--returns",
        action="store_true",
        help="verify every compatible Morita-context pairing",
    )
    parser.add_argument("--output", type=Path)
    parser.add_argument("--verify", type=Path)
    args = parser.parse_args()
    result = compute(args.returns)
    if args.verify:
        assert result == json.loads(args.verify.read_text())
    if args.output:
        args.output.write_text(json.dumps(result, indent=2, default=int) + "\n")
    print("Verified the pencil calculation over the rationals.")
