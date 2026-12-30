"""Verify the socle inclusion, its tensor maps and a receiver of projective dimension one."""

from datetime import datetime
from fractions import Fraction
from hashlib import sha256
from importlib.metadata import version
from pathlib import Path
from random import Random
import argparse
import json
import platform

import qpa
import sympy as sp


INPUT = Path("data/openai-homological-counterexample-audit/gamma336-verification.json")
OUTPUT = Path("data/gorenstein-symmetry-counterexample/quadratic-socle-and-projective-receiver.json")
LETTERS = "EFHts"
# The four rows and two columns give target and source projective multiplicities.
RECEIVER_COEFFICIENTS = [
    [[-3, -1], [1, -3], [0, 3], [2, 0]],
    [[0, 2], [0, 2], [-1, -1], [-3, 0]],
    [[2, 3], [2, -3], [-3, 1], [-3, 2]],
    [[1, -2], [-3, -3], [3, -2], [1, -2]],
    [[0, -1], [0, 0], [1, -2], [2, -1]],
]
# Entries of P₂ → P₄² in the ten ordered quadratic normal forms.
QUADRATIC_COLUMN = [
    (0, 3), (3, 0), (-3, -2), (0, -3), (-3, 2),
    (-2, -2), (-2, -1), (-3, 3), (-3, 0), (-2, -1),
]


def word_algebra(field, presentation, include_ideal):
    arrows = [(b, a, name) for a, b, name in presentation["arrows"]
              if include_ideal or name[0] not in "uv"]
    quiver = qpa.Quiver([str(i) for i in range(5)], arrows)
    paths = qpa.PathAlgebra(field, quiver)
    equations = []
    for relation in presentation["relations"][:97 if include_ideal else 45]:
        value = paths.zero()
        for coefficient, word in relation:
            term = paths.element(quiver.path(list(reversed(word))))
            value += term.scale_left(field.element(coefficient))
        equations.append(value)
    return paths.quotient(equations)


def coordinate_columns(elements, basis):
    indices = {tuple(p.external_representation[0][0]): i for i, p in enumerate(basis)}
    out = sp.zeros(len(basis), len(elements))
    for j, element in enumerate(elements):
        for monomial, value in element.external_representation:
            out[indices[tuple(monomial)], j] = sp.Rational(str(value))
    return out


def matrix_rows(matrix):
    return [[Fraction(value) for value in row] for row in matrix.tolist()]


def word_from_projective(old, word, degree, monomials):
    terms = [old.homomorphism_of_projectives_from_matrix([[monomials[tuple(path)]]], [degree + 1], [1])
             .scale(coefficient) for path, coefficient in word.external_representation]
    total = terms[0]
    for term in terms[1:]:
        total = total.add(term)
    return total


def quadratic_words(algebra, field):
    e, f, h, z, s = [algebra.generator(x + "0") for x in LETTERS]
    xi = e * (algebra.generator("s1") - algebra.generator("t1").scale_left(field.element(2)))
    w = e * algebra.generator("F1") + (z - h) * algebra.generator("s1")
    return xi, w


def tor_dimensions(row, dual_column):
    return [row.hom_dimension_to(dual_column)] + [
        row.nth_syzygy(i).ext1_dimension(dual_column) for i in range(4)
    ]


def inclusion_table(simple, row, quotient, dual_column):
    source, target, cokernel = [tor_dimensions(r, dual_column) for r in (simple, row, quotient)]
    ranks = []
    for i in range(5):
        previous_kernel = source[i - 1] - ranks[i - 1] if i else 0
        ranks.append(target[i] - cokernel[i] + previous_kernel)
    assert ranks == source
    return {"source": source, "target": target, "quotient": cokernel, "inclusion_ranks": ranks}


def bound_projective_modules(old):
    words = {(i, j): [p for p in old.canonical_basis()
                      if int(p.leading_monomial.source) == i and int(p.leading_monomial.target) == j]
             for j in (3, 4) for i in range(j + 1)}

    def dual_projective(j):
        dims = [len(words.get((v, j), [])) for v in range(5)]
        actions = []
        for v in range(j):
            for x in LETTERS:
                label = x + str(v)
                products = [old.generator(label) * p for p in words[v + 1, j]]
                actions.append((label, matrix_rows(coordinate_columns(products, words[v, j]))))
        return old.module_from_matrices(dims, actions)

    d3 = qpa.MatrixModule.direct_sum([dual_projective(3)] * 2)
    d4 = qpa.MatrixModule.direct_sum([dual_projective(4)] * 4)
    parts, ranks = [], []
    for vertex in range(4):
        matrix = sp.zeros(d4.dimension_vector[vertex], d3.dimension_vector[vertex])
        for letter, coefficients in zip(LETTERS, RECEIVER_COEFFICIENTS):
            products = [p * old.generator(letter + "3") for p in words[vertex, 3]]
            action = coordinate_columns(products, words[vertex, 4])
            matrix += sp.kronecker_product(sp.Matrix(coefficients), action)
        ranks.append(matrix.rank())
        parts.append(matrix_rows(matrix))
    parts.append([[0]] * d4.dimension_vector[4])
    projection = d4.homomorphism_to(d3, parts)
    assert projection.is_surjective and ranks == [20, 20, 10, 2]
    dual_receiver = projection.kernel()
    assert dual_receiver.dimension_vector == [0, 20, 30, 18, 4]
    return dual_receiver, ranks


def compare_the_bottom_row(old, full, row, projection, monomials, dual_I):
    corners = [[p for p in full.canonical_basis()
                if int(p.leading_monomial.source) == 0 and int(p.leading_monomial.target) == v
                and sum(str(x)[0] in "uv" for x in p.leading_monomial.walk) == 1] for v in range(5)]
    actions = {}
    for vertex in range(4):
        for letter in LETTERS:
            label = letter + str(vertex)
            products = [p * full.generator(label) for p in corners[vertex]]
            actions[label] = coordinate_columns(products, corners[vertex + 1])
    original_row = old.module_from_matrices([len(space) for space in corners],
                                            [(label, matrix_rows(action.T)) for label, action in actions.items()])
    assert original_row.dimension_vector == [2, 10, 20, 20, 8]
    maps = original_row.hom_basis_to(row)
    assert len(maps) == 2
    comparison = maps[0]
    assert comparison.is_surjective
    differential = sum((sp.kronecker_product(sp.Matrix(coefficients), actions[letter + "3"])
                        for letter, coefficients in zip(LETTERS, RECEIVER_COEFFICIENTS)),
                       start=sp.zeros(32, 40))
    cycles = sp.Matrix.hstack(*differential.nullspace())
    assert cycles.shape == (40, 8)
    component = sp.Matrix([[sp.Rational(str(x)) for x in v] for v in comparison.vertex_matrices[3]]).T
    on_cycles = sp.kronecker_product(sp.eye(2), component) * cycles
    assert on_cycles.shape == (8, 8) and on_cycles.rank() == 8

    words = [p for p in old.canonical_basis()
             if int(p.leading_monomial.source) == 0 and int(p.leading_monomial.target) == 3]
    vectors = []
    for word in words:
        morphism = word_from_projective(old, word, 3, monomials).compose(projection)
        vectors.append([sp.Rational(str(x)) for x in morphism.vertex_matrices[3][0]])
    pivots = sp.Matrix(vectors).T.rref()[1]
    assert len(pivots) == 4
    return {
        "original_row_dimensions": original_row.dimension_vector,
        "surjection_on_bottom": [str(v[0]) for v in comparison.vertex_matrices[0]],
        "tensor_differential_dimensions": list(differential.shape),
        "tensor_differential_rank": differential.cols - cycles.cols,
        "first_tor_comparison_rank": on_cycles.rank(),
        "first_tor_comparison_determinant": str(on_cycles.det()),
        "cubic_lifts": [[str(x) for x in words[i].leading_monomial.walk] for i in pivots],
        "quadratic_lower_generator": compare_lower_generator(old, full, original_row, actions, dual_I),
    }


def compare_lower_generator(old, full, original_row, original_actions, dual_I):
    def words(i, j):
        return [p for p in old.canonical_basis()
                if int(p.leading_monomial.source) == i and int(p.leading_monomial.target) == j]

    normals = words(2, 4)
    labels = [[str(x) for x in word.leading_monomial.walk] for word in normals]
    assert [a[0] + b[0] for a, b in labels] == ["EF", "EH", "Et", "Es", "FH", "Ft", "Fs", "Ht", "Hs", "ts"]
    ranks = []
    dual_differential = []
    for i in range(3):
        source, target = words(i, 2), words(i, 4)
        actions = [coordinate_columns([p * v for p in source], target) for v in normals]
        differential = sum((sp.kronecker_product(sp.Matrix(c), a) for c, a in zip(QUADRATIC_COLUMN, actions)),
                           start=sp.zeros(2 * len(target), len(source)))
        ranks.append(differential.rank())
        dual_differential.append(matrix_rows(differential))
        if i == 0:
            bottom = differential
            # The lift of the generator has entries ez and fz.
            lift = actions[2].col_join(actions[5])
    assert ranks == [10, 5, 1]

    middle = words(0, 2)
    original_bottom = [p for p in full.canonical_basis()
                       if int(p.leading_monomial.source) == 0 and int(p.leading_monomial.target) == 1
                       and sum(str(x)[0] in "uv" for x in p.leading_monomial.walk) == 1]
    products = []
    for word in middle:
        a, b = [str(x) for x in word.leading_monomial.walk]
        products.append(full.generator(a) * full.generator(b) * full.generator("u1"))
    original_product = coordinate_columns(products, original_bottom)
    annihilators = sp.Matrix.hstack(*original_product.nullspace())
    quotient = original_product[:3, :]
    assert original_product.rank() == 7 and quotient.rank() == 3
    relation_map = quotient * bottom.inv() * lift * annihilators
    assert relation_map.det() == -sp.Rational(509, 62944)

    low_actions = []
    for i in range(2):
        for x in LETTERS:
            label = x + str(i)
            matrix = coordinate_columns([p * old.generator(label) for p in words(0, i)], words(0, i + 1))
            low_actions.append((label, matrix_rows(matrix.T)))
    truncation = old.module_from_matrices([1, 5, 10, 0, 0], low_actions)
    acted = [(label, raw if label[-1] == "0" else matrix_rows(sp.Matrix(raw) * quotient.T))
             for label, raw in low_actions]
    low_row = old.module_from_matrices([1, 5, 3, 0, 0], acted)
    quotient_map = truncation.homomorphism_to(low_row, [matrix_rows(sp.eye(1)), matrix_rows(sp.eye(5)),
                                                        matrix_rows(quotient.T), [[0]], [[0]]])
    old_to_truncation = original_row.hom_basis_to(truncation)[0]
    old_to_low = old_to_truncation.compose(quotient_map)
    assert old_to_low.is_surjective
    original_differential = sum((sp.kronecker_product(sp.Matrix(c), original_actions[b] * original_actions[a])
                                 for c, (a, b) in zip(QUADRATIC_COLUMN, labels)),
                                start=sp.zeros(16, 20))
    cycles = sp.Matrix.hstack(*original_differential.nullspace())
    vertex_two = sp.Matrix([[sp.Rational(str(e)) for e in r] for r in old_to_low.vertex_matrices[2]]).T
    assert cycles.shape == (20, 4) and (vertex_two * cycles).rank() == 3
    # Relax a different bottom relation on each source. The fourth independent
    # coordinate in the cyclic image has index four in the path basis of J e₁.
    four_coordinates = [0, 1, 2, 4]
    four_quotient = original_product.extract(four_coordinates, range(10))
    e = sp.eye(10)
    a, b, w = e[:, 2] - e[:, 1], e[:, 3] - 2 * e[:, 1], e[:, 9] - e[:, 8] - e[:, 0]
    first_plane, second_plane = sp.Matrix.hstack(a + b, w), sp.Matrix.hstack(a + 2 * b, w + b)
    assert original_product * first_plane == original_product * second_plane == sp.zeros(10, 2)
    second_lift = coordinate_columns([p * normals[1] for p in middle], words(0, 4)).col_join(
        coordinate_columns([p * normals[8] for p in middle], words(0, 4)))
    four_map = four_quotient * bottom.inv() * sp.Matrix.hstack(lift * first_plane, second_lift * second_plane)
    truncation_at_two = sp.Matrix([[sp.Rational(str(x)) for x in row] for row in
                                   old_to_truncation.vertex_matrices[2]]).T
    four_comparison = four_quotient * truncation_at_two * cycles
    assert four_map.det() == sp.Rational(2105, 503552) and four_comparison.det() == -sp.Rational(160, 351)
    four_actions = [(label, raw if label[-1] == "0" else matrix_rows(sp.Matrix(raw) * four_quotient.T))
                    for label, raw in low_actions]
    four_row = old.module_from_matrices([1, 5, 4, 0, 0], four_actions)
    four_ext = four_row.nth_syzygy(2).ext1_dimension(original_row)
    assert four_ext == 78
    # Two copies of J e₄ have four quartic relations. Send their top pairs
    # identically and by the upper triangular matrix unit to the generators of F.
    quartics = words(0, 4)
    full_quartics = []
    for word in quartics:
        first, second, third, last = (str(x) for x in word.leading_monomial.walk)
        full_quartics.append(full.generator(first) * full.generator(second) * full.generator(third) * full.generator(last))
    ideal_paths = [p for p in full.canonical_basis() if sum(str(x)[0] in "uv" for x in p.leading_monomial.walk) == 1]
    top_four = [p for p in ideal_paths if int(p.leading_monomial.source) == int(p.leading_monomial.target) == 4]
    bottom_four = [p for p in ideal_paths if int(p.leading_monomial.source) == 0 and int(p.leading_monomial.target) == 4]
    quartic_action = sp.Matrix.hstack(*(coordinate_columns([v * gen for v in full_quartics], bottom_four) for gen in top_four))
    quartic_kernel = sp.Matrix.hstack(*quartic_action.nullspace())
    quartic_change = sp.kronecker_product(sp.Matrix([[0, 1], [0, 0]]), sp.eye(5))
    quartic_map = four_quotient * bottom.inv() * sp.Matrix.hstack(quartic_kernel, quartic_change * quartic_kernel)
    assert quartic_action.shape == (8, 10) and quartic_kernel.shape == (10, 2)
    assert quartic_map.det() == -sp.Rational(719, 9063936)
    assert ["".join(str(x)[0] for x in word.leading_monomial.walk) for word in quartics] == [
        "EFHt", "EFHs", "EFts", "EHts", "FHts"]
    assert quartic_kernel == sp.Matrix([
        [0, 0], [0, -sp.Rational(1, 4)], [0, -sp.Rational(1, 4)], [-1, 0], [0, 0],
        [0, 0], [-1, 0], [1, 0], [0, 0], [0, 1]])
    bottom_quartic_ranks = []
    column_tensor_ranks = []
    for vertex in (0, 1):
        source = [p for p in ideal_paths if int(p.leading_monomial.source) == vertex and int(p.leading_monomial.target) == 0]
        target = [p for p in ideal_paths if int(p.leading_monomial.source) == vertex and int(p.leading_monomial.target) == 4]
        products = [coordinate_columns([gen * word for gen in source], target) for word in full_quartics]
        bottom_quartic_ranks.append(sp.Matrix.hstack(products[0], products[2]).rank())
        entries = [[sum((quartic_kernel[5*j + i, k] * v for i, v in enumerate(products)),
                         start=sp.zeros(len(target), len(source))) for k in range(2)] for j in range(2)]
        column_tensor_ranks.append(sp.Matrix.vstack(*(sp.Matrix.hstack(*row) for row in entries)).rank())
    assert bottom_quartic_ranks == column_tensor_ranks == [4, 4]
    terminal_products = sp.Matrix.hstack(*(original_actions["s3"] * original_actions[x + "2"] * cycles
                                          for x in ("H", "t")))
    terminal_det = terminal_products.det()
    assert terminal_det != 0
    row_kernel_dimensions = [cycles.cols]
    for vertex in range(1, 5):
        row_paths = [p for p in ideal_paths if int(p.leading_monomial.source) == vertex]
        source = [p for p in row_paths if int(p.leading_monomial.target) == 2]
        target = [p for p in row_paths if int(p.leading_monomial.target) == 4]
        differential = sp.zeros(2 * len(target), len(source))
        for pair, (first, last) in zip(QUADRATIC_COLUMN, labels):
            products = [p * full.generator(first) * full.generator(last) for p in source]
            differential += sp.kronecker_product(sp.Matrix(pair), coordinate_columns(products, target))
        row_kernel_dimensions.append(differential.cols - differential.rank())
    assert row_kernel_dimensions == [4, 0, 0, 0, 0]

    def dual_projective(j):
        spaces = [words(i, j) if i <= j else [] for i in range(5)]
        actions = []
        for i in range(j):
            for letter in LETTERS:
                label = letter + str(i)
                products = [old.generator(label) * v for v in spaces[i + 1]]
                actions.append((label, matrix_rows(coordinate_columns(products, spaces[i]))))
        return old.module_from_matrices([len(space) for space in spaces], actions)

    upper_generators = qpa.MatrixModule.direct_sum([dual_projective(4)] * 2)
    dual_differential.extend([[[0]] * upper_generators.dimension_vector[i] for i in (3, 4)])
    dual_F = upper_generators.homomorphism_to(dual_projective(2), dual_differential).kernel()
    line = old.module_from_matrices([0, 1, 1, 0, 0], [("t1", [[1]])])
    assert dual_F.hom_dimension_to(line) == 0
    # Dualize the inclusion of all of F₁ and the first fifteen coordinates in F₂.
    actions = dict(zip((arrow[2] for arrow in old.quiver.arrows), dual_F.arrow_matrices))
    dual_L = old.module_from_matrices([0, 15, 15, 0, 0], [
        (x + "1", [row[:15] for row in actions[x + "1"]]) for x in LETTERS
    ])
    maps = dual_F.hom_basis_to(dual_L)
    assert len(maps) == 1 and maps[0].is_surjective
    assert dual_L.hom_dimension_to(dual_L) == 1 and dual_L.socle().dimension_vector == [0, 0, 15, 0, 0]
    syzygy_I = dual_I.nth_syzygy(1)
    ext_two = [syzygy_I.ext1_dimension(column) for column in (line, dual_L)]
    assert ext_two == [12, 180]
    balanced_fields = lower_source_fields(old, full, original_product, line, dual_L)
    return {
        "ordered_quadratic_words": labels, "projective_coefficients": QUADRATIC_COLUMN,
        "projective_ranks": ranks,
        "bottom_map_to_original_column": [[str(x) for x in r] for r in original_product.tolist()],
        "quadratic_annihilators": [[str(x) for x in r] for r in annihilators.T.tolist()],
        "quotient_coordinate_indices": [0, 1, 2],
        "source_lift": ["ez", "fz"], "induced_first_tor_determinant": str(relation_map.det()),
        "original_to_added_first_tor_dimensions_and_rank": [cycles.cols, quotient.rows, (vertex_two * cycles).rank()],
        "first_tor_on_all_original_rows": row_kernel_dimensions,
        "terminal_products_on_first_tor": {"quadratic_words": ["hs", "zs"], "matrix_size": list(terminal_products.shape),
                                           "determinant": str(terminal_det)},
        "four_class_comparison": {"quotient_coordinate_indices": four_coordinates,
                                  "relation_planes": ["a+b,w", "a+2b,w+b"], "source_lifts": [["ez", "fz"], ["eh", "hs"]],
                                  "added_determinant": str(four_map.det()), "original_row_determinant": str(four_comparison.det()),
                                  "third_extension_into_original_row_zero": four_ext},
        "quartic_source_comparison": {"quartic_words": [[str(x) for x in v.leading_monomial.walk] for v in quartics],
                                      "original_column_kernel": [[str(v) for v in row] for row in quartic_kernel.tolist()],
                                      "top_maps": [[[1, 0], [0, 1]], [[0, 1], [0, 0]]],
                                      "first_tor_determinant": str(quartic_map.det()),
                                      "combined_efhz_and_efzs_ranks_on_bottoms_of_R0_R1": bottom_quartic_ranks,
                                      "relation_matrix_ranks_on_bottoms_of_R0_R1": column_tensor_ranks},
        "hom_from_interior_line_to_receiver": 0, "balanced_fields": balanced_fields,
        "interior_submodule": {"dimensions": dual_L.dimension_vector, "kept_coordinates_at_two": list(range(15)),
                               "hom_to_receiver": len(maps), "map_rank_vector": maps[0].image_module().dimension_vector,
                               "endomorphisms": 1, "top": dual_L.socle().dimension_vector},
        "second_extensions_from_line_and_submodule_to_I": ext_two,
        "cubic_column_and_quotient_row": cubic_column_comparison(
            old, full, original_row, original_actions, words, ideal_paths,
            bottom, original_differential, dual_differential, dual_F, dual_I, dual_projective,
        ),
    }


def cubic_column_comparison(old, full, original_row, actions, words, ideal_paths,
                            bottom, original_differential, dual_differential, dual_F, dual_I, dual_projective):
    def corner(i, j):
        return [p for p in ideal_paths if int(p.leading_monomial.source) == i
                and int(p.leading_monomial.target) == j]

    def span(matrix):
        return matrix[:, list(matrix.to_DM().rref()[1])]

    def left_product(word, generator):
        for arrow in reversed(word.leading_monomial.walk):
            generator = full.generator(str(arrow)) * generator
        return generator

    def right_product(generator, word):
        for arrow in word.leading_monomial.walk:
            generator = generator * full.generator(str(arrow))
        return generator

    # Z is generated by the two top elements of the original column J e₂.
    generators = corner(3, 2)
    levels = [sp.Matrix.hstack(*(coordinate_columns(
        [left_product(p, g) for p in words(i, 3)], corner(i, 2)
    ) for g in generators)) for i in range(4)]
    z_dimensions = [m.to_DM().rank() for m in levels] + [0]
    assert z_dimensions == [16, 20, 10, 2, 0]
    relations = sp.Matrix.hstack(*levels[0].nullspace())
    complement = levels[2].row_join(sp.eye(len(corner(2, 2)))).to_DM().rref()[1]
    lifts = [corner(2, 2)[idx - levels[2].cols] for idx in complement if idx >= levels[2].cols]
    quotient_dimensions = []
    for i in range(3):
        products = sp.Matrix.hstack(*(coordinate_columns(
            [left_product(p, g) for p in words(i, 2)], corner(i, 2)
        ) for g in lifts))
        rank = levels[i].row_join(products).to_DM().rank()
        assert rank == len(corner(i, 2))
        quotient_dimensions.append(rank - z_dimensions[i])
    assert quotient_dimensions == [4, 10, 2]

    # Form K inside R₀ and its actual QPA quotient A. Keep the ordered
    # unreduced four linear generators as the vertex-one basis.
    lines = ((1, 0), (0, 1), (1, 1), (1, 2))
    bases = [sp.zeros(2, 0), sp.Matrix.hstack(*(
        actions[x + "0"] * sp.Matrix(b) for x, b in zip(LETTERS, lines)
    ))]
    through_two = sp.Matrix.hstack(*(actions[x + "1"] * bases[1] for x in LETTERS))
    for i in range(1, 4):
        products = sp.Matrix.hstack(*(actions[x + str(i)] * bases[i] for x in LETTERS))
        bases.append(span(products))
    k_dimensions = [b.cols for b in bases]
    assert k_dimensions == [0, 4, 16, 20, 8]
    square_columns = [0, 5, 10, 15]
    assert through_two[:, square_columns] == sp.zeros(20, 4)
    restrictions = []
    for i in (1, 2, 3):
        for x in LETTERS:
            label = x + str(i)
            restricted = bases[i + 1].gauss_jordan_solve(actions[label] * bases[i])[0]
            restrictions.append((label, matrix_rows(restricted.T)))
    kernel = old.module_from_matrices(k_dimensions, restrictions)
    inclusion = kernel.homomorphism_to(original_row, [[[0, 0]]] + [matrix_rows(b.T) for b in bases[1:]])
    assert inclusion.is_injective
    row = inclusion.cokernel()
    assert row.dimension_vector == [2, 6, 4, 0, 0]
    restricted_det = (original_differential * bases[2]).det(method="domain-ge")
    assert restricted_det == 19552788612
    dual_x = old.module_from_matrices([0, 1, 1, 0, 0], [(x + "1", [[1]]) for x in LETTERS[:4]])
    for r in (original_row, kernel, row):
        assert tor_dimensions(r, dual_x) == [0] * 5
    extensions = {name: tor_dimensions(r, original_row)[1:]
                  for name, r in (("A", row), ("K", kernel), ("R0", original_row))}
    assert extensions["A"] == [0, 0, 38, 2] and extensions["K"] == [13, 38, 2, 0]

    def free_coordinates(i):
        return coordinate_columns([right_product(g, p) for g in corner(0, 0) for p in words(0, i)], corner(0, i))

    at_two = sp.Matrix.hstack(*bases[2].T.nullspace()).T
    project = at_two * free_coordinates(2)
    upper = words(0, 4)
    letter_maps = [coordinate_columns([p * old.generator(x + "3") for p in words(0, 3)], upper)
                   for x in LETTERS[:4]]
    e, f, h, z = letter_maps
    lift = e.row_join(f).col_join(h.row_join(z))
    lifted_relations = bottom.inv() * lift * relations
    # Relation-major order, then the two original bottom generators.
    field_map = sp.Matrix.hstack(*(project * sp.kronecker_product(sp.eye(2), lifted_relations[:, j])
                                   for j in range(relations.cols)))
    first_minor = field_map[:, :4].det()
    assert field_map.shape == (4, 8) and first_minor == sp.Rational(16441, 35374528)

    # For Tᵢ=Pᵢ/(Pᵢ)₀ use every top word in each of the two projectives above F.
    # On Tor₁(A,Tᵢ) the domain is Kᵢ in free bottom coordinates. On modules
    # project the word products modulo the quadratic relation at each vertex.
    truncated = {}
    for i in (1, 3):
        top_words = words(i, 4)
        domain = free_coordinates(i).inv() * bases[i]
        tensor_maps = []
        pointwise = {j: [] for j in range(1, i + 1)}
        for component in range(2):
            for top_word in top_words:
                for j in range(i + 1):
                    upper = words(j, 4)
                    lower = words(j, i)
                    matrix = sp.zeros(2 * len(upper), len(lower))
                    matrix[component * len(upper):(component + 1) * len(upper), :] = coordinate_columns(
                        [p * top_word for p in lower], upper)
                    if j == 0:
                        tensor_maps.append(project * sp.kronecker_product(sp.eye(2), bottom.inv() * matrix) * domain)
                    else:
                        quotient_map = sp.Matrix.hstack(*sp.Matrix(dual_differential[j]).T.nullspace()).T
                        pointwise[j].append(quotient_map * matrix)
        stacked = sp.Matrix.vstack(*tensor_maps)
        ranks = [sp.Matrix.vstack(*pointwise[j]).to_DM().rank() for j in range(1, i + 1)]
        assert stacked.to_DM().rank() == bases[i].cols
        assert ranks == [len(words(j, i)) for j in range(1, i + 1)]
        truncated[str(i)] = {"number_of_maps": 2 * len(top_words), "pointwise_ranks_above_zero": ranks,
                             "first_tensor_shape": list(stacked.shape), "first_tensor_rank": bases[i].cols}
    # Replace the truncated projectives by a full-rank linear presentation
    # at three and a nonsplit extension of X by the simple at one.
    raising = sp.Matrix([[0, 1], [0, 0]])
    diagonal = sp.diag(1, -1)
    coefficients = [sp.eye(2), raising, raising.T, diagonal, raising + raising.T + diagonal]
    linear_levels = []
    for i in range(3):
        lower, upper = words(i, 2), words(i, 3)
        linear_levels.append(sum((sp.kronecker_product(c, coordinate_columns(
            [p * old.generator(x + "2") for p in lower], upper)) for x, c in zip(LETTERS, coefficients)),
            start=sp.zeros(2 * len(upper), 2 * len(lower))))
    assert [m.to_DM().rank() for m in linear_levels] == [20, 10, 2]
    assert linear_levels[0].det(method="domain-ge") == 576
    dual_e = qpa.MatrixModule.direct_sum([dual_projective(3)] * 2).homomorphism_to(
        qpa.MatrixModule.direct_sum([dual_projective(2)] * 2),
        [matrix_rows(m) for m in linear_levels] + [[[0]] * 2, [[0]]],
    ).kernel()
    dual_l = old.module_from_matrices([0, 2, 1, 0, 0], [
        (x + "1", [[int(i < 2)], [int(i >= 2)]]) for i, x in enumerate(LETTERS[:4])
    ])
    hom_to_receiver = {name: [dual_F.hom_dimension_to(obj), dual_x.hom_dimension_to(obj)]
                       for name, obj in (("E", dual_e), ("L", dual_l))}
    assert hom_to_receiver == {"E": [0, 0], "L": [0, 1]}
    second = {name: [target.nth_syzygy(1).ext1_dimension(obj) for target in (dual_projective(0), dual_I)]
              for name, obj in (("E", dual_e), ("L", dual_l), ("X", dual_x))}
    assert second == {"E": [0, 0], "L": [5, 5], "X": [10, 12]}
    first = {name: [target.ext1_dimension(obj) for target in (dual_projective(0), dual_I)]
             for name, obj in (("E", dual_e), ("L", dual_l), ("X", dual_x), ("F", dual_F))}
    assert first == {"E": [0, 0], "L": [0, 1], "X": [0, 0], "F": [0, 0]}
    return {"cubic_source": z_dimensions, "quotient_column": quotient_dimensions + [0, 0],
            "cubic_relations": [[str(x) for x in r] for r in relations.T.tolist()],
            "ordered_cubic_words": [[str(a) for a in p.leading_monomial.walk] for p in words(0, 3)],
            "kernel_generating_bottom_lines": lines, "kernel": k_dimensions, "quotient_row": row.dimension_vector,
            "square_relation_columns": square_columns, "restricted_quadratic_determinant": str(restricted_det),
            "cubic_lift": [["e", "f"], ["h", "z"]], "first_tensor_shape": list(field_map.shape),
            "first_four_columns_determinant": str(first_minor), "truncated_projective_evaluations": truncated,
            "ext_into_original_row_degrees_one_through_four": extensions,
            "quotient_self_ext": tor_dimensions(row, row)[1:],
            "receiver_first_self_ext": dual_F.ext1_dimension(dual_F),
            "factorized_exterior_receiver": factorized_exterior_receiver(
                old, full, words, corner, actions, span, free_coordinates, relations),
            "coupled_terminal_column": coupled_terminal_column(old, full, words, corner, left_product, right_product),
            "receiver_from_the_original_bottom_column": compare_shifted_receivers(
                old, full, corner, words, actions, span, original_differential, free_coordinates,
                lifted_relations, lift * relations, relations, dual_I, dual_x,
            ),
            "replacement_source": {"linear_coefficients": [[[int(x) for x in r] for r in m.tolist()] for m in coefficients],
                                   "bottom_determinant": 576, "linear_cokernel": dual_e.dimension_vector,
                                   "hom_to_F_and_X": hom_to_receiver, "first_ext_into_P0_and_J_e0": first,
                                   "second_ext_into_P0_and_J_e0": second}}


def factorized_exterior_receiver(old, full, words, corner, actions, span, free_coordinates, cubic_relations):
    def directions(maps):
        e, f, _, z, s = maps
        return [e + f + z, f + z, s + z, s + 2*z]

    def annihilator(matrix):
        return sp.Matrix.hstack(*matrix.T.nullspace()).T

    def left_arrows(i, j):
        return [coordinate_columns([full.generator(x + str(i)) * v for v in corner(i + 1, j)],
                                   corner(i, j)) for x in LETTERS]

    def right_arrows(i, j):
        return [coordinate_columns([v * old.generator(x + str(j)) for v in words(i, j)],
                                   words(i, j + 1)) for x in LETTERS]

    def row_arrows(i):
        return [actions[x + str(i)] for x in LETTERS]

    def linear_map(coefficients, arrows):
        return sum((sp.kronecker_product(c, a) for c, a in zip(coefficients, arrows)),
                   start=sp.zeros(coefficients[0].rows * arrows[0].rows,
                                  coefficients[0].cols * arrows[0].cols))

    prime = 1009
    def reduction(matrix):
        entries = [int(x.p) * pow(int(x.q), -1, prime) % prime for x in matrix]
        return sp.Matrix(matrix.rows, matrix.cols, entries).to_DM().convert_to(sp.GF(prime))

    lines = ((1, 0), (0, 1), (1, 1), (1, 2))
    kernel = [sp.zeros(2, 0), sp.Matrix.hstack(*(
        a * sp.Matrix(line) for a, line in zip(directions(row_arrows(0)), lines)))]
    assert all(a * kernel[1][:, j] == sp.zeros(20, 1)
               for j, a in enumerate(directions(row_arrows(1))))
    for i in (1, 2, 3):
        kernel.append(span(sp.Matrix.hstack(*(a * kernel[i] for a in row_arrows(i)))))
    assert [m.cols for m in kernel] == [0, 4, 16, 20, 8]
    shifted_dets = [a.det() for a in directions(left_arrows(0, 0))]
    assert all(shifted_dets)
    arrow_ranks = []
    for j in range(5):
        ranks = []
        for a, b in zip(directions(left_arrows(0, j)), directions(left_arrows(1, j))):
            ranks.append([a.to_DM().rank(), b.to_DM().rank()])
            assert a * b == sp.zeros(a.rows, b.cols) and sum(ranks[-1]) == len(corner(1, j))
        arrow_ranks.append(ranks)

    pair = [sp.Matrix([[int(i == 0)], [int(i == 1)]]) for i in range(5)]
    lower_levels = [linear_map(pair, right_arrows(i, 2)) for i in range(3)]
    lower_ranks = [m.to_DM().rank() for m in lower_levels]
    eta = coordinate_columns([old.generator("E0") * old.generator("F1")], words(0, 2))
    assert lower_ranks == [9, 5, 1] and lower_levels[0] * eta == sp.zeros(20, 1)
    quotient = annihilator(kernel[2]) * free_coordinates(2)
    eta_image = quotient * sp.kronecker_product(sp.eye(2), eta)
    assert eta_image.to_DM().rank() == 2
    field_projection = annihilator(eta_image) * quotient

    random = Random(30672)
    coefficients = [sp.Matrix(12, 6, lambda i, j: random.randint(-3, 3)) for _ in LETTERS]
    upper_levels = [linear_map(coefficients, right_arrows(i, 3)) for i in range(4)]
    upper_ranks = [reduction(m).rank() for m in upper_levels]
    bottom_determinant = int(reduction(upper_levels[0]).det())
    lower_kernel_map = linear_map(pair, row_arrows(2)) * kernel[2]
    # At vertex three K is the entire original row, so use its original basis.
    restricted = linear_map(coefficients, row_arrows(3)) * sp.diag(lower_kernel_map, sp.eye(80))
    restricted_determinant = int(reduction(restricted).det())
    assert upper_ranks == [60, 60, 30, 6] and (bottom_determinant, restricted_determinant) == (645, 983)

    # A cubic source maps into the upper module by an arbitrary choice of
    # the images of its two generators at three. Read its four relations in
    # B_2/(B_0 ef) and in the eleven free B_0 coordinates.
    lower = lower_levels[0]
    complement = [i - 10 for i in lower.row_join(sp.eye(20)).to_DM().rref()[1] if i >= 10]
    augmented = lower.row_join(sp.eye(20)[:, complement])
    pivot = list(augmented.to_DM().rref()[1])
    section = sp.eye(21)[:, pivot] * augmented[:, pivot].inv()
    lift = reduction(section) * reduction(upper_levels[0]).inv()[:20, :]
    # Evaluate the same lifted relation separately on the two generators of B_0.
    evaluations = [sp.diag(field_projection[:, 10*j:10*j+10],
                           sp.kronecker_product(sp.eye(11), sp.eye(2)[:, j])) for j in range(2)]
    readings = [reduction(ev) * lift for ev in evaluations]
    cubic_at_four = [a * cubic_relations[10*j:10*j+10, :]
                     for j in range(2) for a in right_arrows(0, 3)]
    blocks = [reading[:, 5*i:5*i+5] * reduction(cubic)
              for i in range(12) for cubic in cubic_at_four for reading in readings]
    field_map = blocks[0].hstack(*blocks[1:])
    pivots = list(field_map.rref()[1])
    assert len(pivots) == 24
    return {"right_kernel_lines": lines, "right_kernel_vector": [m.cols for m in kernel],
            "shifted_column_direction_determinants": [str(v) for v in shifted_dets],
            "arrow_ranks_from_one_and_two_in_original_columns": arrow_ranks,
            "lower_map_ranks": lower_ranks, "quadratic_image_in_quotient": [[str(x) for x in row] for row in eta_image.tolist()],
            "complement_indices_at_zero": complement,
            "upper_linear_coefficients": [[[int(x) for x in row] for row in m.tolist()] for m in coefficients],
            "minor_check_prime": prime, "upper_map_ranks_mod_prime": upper_ranks,
            "bottom_determinant_mod_prime": bottom_determinant,
            "restricted_determinant_mod_prime": restricted_determinant,
            "cubic_field_matrix_shape": list(field_map.shape),
            "cubic_field_pivots_mod_prime": pivots, "cubic_top_maps_at_pivots": sorted({p // 8 for p in pivots})}


def coupled_terminal_column(old, full, words, corner, left_product, right_product):
    top = corner(4, 4)
    cover = sp.Matrix.hstack(*(coordinate_columns([left_product(p, g) for p in words(0, 4)],
                                                  corner(0, 4)) for g in top))
    relations = sp.Matrix.hstack(*cover.nullspace())
    arrows = [coordinate_columns([old.generator(x + "0") * p for p in words(1, 4)], words(0, 4))
              for x in LETTERS]
    e, _, h, z, s = pairs = [sp.diag(m, m) for m in arrows]
    x, y, w = h + s, h + s + z, h + z
    first = sp.Matrix([0, 0, 0, 3, 2, 2, 0, 0, 0, 0, 1, 0, 0, -2, 0, -2, 12, 8, -4, -1])
    a = sp.Rational(13, 4)
    second = sp.Matrix([a, a, 3, -2, 1, -3, 9, 3, -2, 0, 9, -3, 1, 3, 3, 1, -5, -1, 1, 0])
    bottom = sp.Matrix.hstack(*(m * v for v in (first, second) for m in pairs))
    assert relations.shape == (10, 2)
    assert x * first == relations[:, 0] and e * first + y * second == relations[:, 1]
    determinant = bottom.det(method="domain-ge")
    assert determinant == -sp.Rational(118453, 2)

    functional = sp.Matrix([[0, -1, 1, 0, 0, 0, 0, 0, 0, 0]])
    assert functional * relations == sp.zeros(1, 2) and functional * w == sp.zeros(1, 20)
    assert functional * bottom[:, :5] == sp.zeros(1, 5)
    nonsplit = (functional * e * second)[0]
    assert nonsplit == -5

    # The extreme spaces at one and four of G_4 tensor J tensor J tensor J
    # have dimension eight. Move each cubic through the three ideal factors.
    transfers = []
    for i in (2, 3, 4):
        target = corner(i, 4)
        local_cover = sp.Matrix.hstack(*(coordinate_columns([left_product(p, t) for p in words(i, 4)], target)
                                         for t in top))
        transfers.append([local_cover.inv() * coordinate_columns(
            [right_product(g, p) for p in words(i - 1, 4)], target) for g in corner(i, i - 1)])
    product_maps = [sp.kronecker_product(sp.eye(4), last) * sp.kronecker_product(sp.eye(2), middle) * start
                    for start in transfers[0] for middle in transfers[1] for last in transfers[2]]
    cubics = [sp.Matrix.hstack(*((m * v[:10, :]).col_join(m * v[10:, :]) for m in product_maps))
              for v in (first, second)]
    ranks = [cubics[0].to_DM().rank(), cubics[0].row_join(cubics[1]).to_DM().rank()]
    assert ranks == [4, 8]

    hom = []
    for j in range(5):
        e, _, h, z, s = [coordinate_columns([full.generator(t + "0") * p for p in corner(1, j)],
                                            corner(0, j)) for t in LETTERS]
        x, y, w = h + s, h + s + z, h + z
        lower = x.row_join(sp.zeros(*x.shape)).col_join(e.row_join(y))
        upper = y.row_join(sp.zeros(*y.shape)).col_join(e.row_join(w))
        hom.append([lower.cols - lower.to_DM().rank(), y.cols - y.to_DM().rank(),
                    upper.cols - upper.to_DM().rank()])
    assert hom == [[1, 1, 2], [7, 5, 11], [23, 13, 28], [41, 21, 43], [24, 12, 24]]
    terminal_actions = [coordinate_columns([p * full.generator(t + "3") for p in corner(4, 3)],
                                          corner(4, 4)) for t in LETTERS]
    structural = []
    for i in range(5):
        target_actions = [coordinate_columns([p * full.generator(t + "3") for p in corner(i, 3)],
                                            corner(i, 4)) for t in LETTERS]
        equations = sp.Matrix.vstack(*(sp.kronecker_product(sp.eye(2), a).row_join(
            -sp.kronecker_product(b.T, sp.eye(a.rows))) for a, b in zip(target_actions, terminal_actions)))
        path_maps = sp.Matrix.hstack(*(sp.Matrix.vstack(*(coordinate_columns(
            [left_product(p, g) for g in corner(4, j)], corner(i, j)).reshape(2 * len(corner(i, j)), 1)
            for j in (3, 4))) for p in words(i, 4)))
        structural.append([equations.cols - equations.to_DM().rank(), path_maps.to_DM().rank()])
    assert structural == [[5, 5], [11, 10], [10, 10], [5, 5], [1, 1]]
    # The same two quartics can be imposed on a single cubic generator.
    shared = sp.Matrix([0, 0, 0, 0, 1, 1, -12, 8, -8, 0, -4, 4, -2, 0, 0, 0, 0, -4, 4, 4]) / 4
    free = sp.Matrix([3, -3, -3, 2, 3, 3, 2, 1, 2, 2, -1, -2, 3, -3, -1, 2, -3, 3, -1, 3])
    assert 2*(pairs[2] - pairs[3])*shared == relations[:, 0] and pairs[1]*shared == relations[:, 1]
    shared_bottom = sp.Matrix.hstack(*(m * v for v in (shared, free) for m in pairs))
    assert shared_bottom.det(method="domain-ge") == sp.Rational(212873, 16)
    common = []
    for j in range(5):
        arrows = [coordinate_columns([full.generator(t + "0") * p for p in corner(1, j)], corner(0, j))
                  for t in LETTERS]
        simultaneous = (2*(arrows[2] - arrows[3])).col_join(arrows[1])
        basis = simultaneous.nullspace()
        common.append(sp.Matrix.hstack(*basis) if basis else sp.zeros(simultaneous.cols, 0))
        if j == 2:
            free_readings = sp.Matrix.hstack(*(m.reshape(m.rows*m.cols, 1) for m in arrows))
            shared_readings = sp.Matrix.vstack(*(sp.Matrix.hstack(*(m * v for m in arrows)) for v in basis))
            bottom_ranks = [shared_readings.to_DM().rank(), free_readings.to_DM().rank()]
    path_images = sp.Matrix.hstack(*(coordinate_columns([right_product(g, p) for g in corner(1, 1)],
                                                         corner(1, 2)) * common[1] for p in words(1, 2)))
    assert [m.cols for m in common] == [0, 1, 5, 11, 7] and path_images.to_DM().rank() == 5
    assert bottom_ranks == [3, 5]

    # Lift each right arrow from column three to four to the left projective
    # covers. Its action on bottom relations is independent of the lift.
    radical = sp.Matrix.hstack(*(coordinate_columns([full.generator(t + "3") * p for p in corner(4, 3)],
                                                    corner(3, 3)) for t in LETTERS))
    pivots = radical.row_join(sp.eye(len(corner(3, 3)))).to_DM().rref()[1]
    generators = [(4, p) for p in corner(4, 3)] + [
        (3, corner(3, 3)[k - radical.cols]) for k in pivots if k >= radical.cols]
    cover_three = sp.Matrix.hstack(*(coordinate_columns([left_product(p, g) for p in words(0, i)],
                                                        corner(0, 3)) for i, g in generators))
    rel_three = sp.Matrix.hstack(*cover_three.nullspace())
    relation_actions = []
    for t in LETTERS:
        pieces = []
        for i, g in generators:
            local_cover = sp.Matrix.hstack(*(coordinate_columns([left_product(p, v) for p in words(i, 4)],
                                                                corner(i, 4)) for v in top))
            lift = local_cover.inv() * coordinate_columns([g * full.generator(t + "3")], corner(i, 4))
            paths = words(i, 4)
            pieces.append(sp.Matrix.vstack(*(sum((c * coordinate_columns(
                [v * p for v in words(0, i)], words(0, 4)) for c, p in zip(
                    lift[k*len(paths):(k+1)*len(paths), :], paths)), start=sp.zeros(5, len(words(0, i))))
                for k in range(2))))
        action = relations.gauss_jordan_solve(sp.Matrix.hstack(*pieces) * rel_three)[0]
        relation_actions.append(action)
    combined_relations = sp.Matrix.vstack(*relation_actions)
    assert combined_relations.shape == (10, 10) and combined_relations.det(method="domain-ge") == -4
    return {"ordered_cubics": [[str(t) for t in p.leading_monomial.walk] for p in words(1, 4)],
            "ordered_quartics": [[str(t) for t in p.leading_monomial.walk] for p in words(0, 4)],
            "original_bottom_relations": [[str(t) for t in r] for r in relations.T.tolist()],
            "cubic_columns": [[str(t) for t in v] for v in (first, second)],
            "bottom_determinant": str(determinant), "nonsplitting_covector": [int(t) for t in functional],
            "obstruction_value": str(nonsplit),
            "third_original_power_cubic_ranks_first_and_joint": ranks,
            "hom_from_source_from_its_quotient_and_from_receiver_to_original_columns": hom,
            "maps_from_R4_to_each_row_and_path_subspace_dimensions": structural,
            "shared_quartic_cubics": [[str(t) for t in v] for v in (shared, free)],
            "shared_quartic_bottom_determinant": "212873/16",
            "common_arrow_kernels_on_original_columns": [m.cols for m in common],
            "path_image_rank_from_one_to_two": 5, "joint_bottom_ranks_into_column_two": bottom_ranks,
            "bottom_relation_arrow_table": [[str(t) for t in row] for row in combined_relations.tolist()],
            "bottom_relation_arrow_determinant": "-4"}


def compare_shifted_receivers(old, full, corner, words, actions, span, differential, free_coordinates,
                             cubic_relations, cubic_products, source_relations, dual_column, dual_line):
    def exterior_directions(maps):
        e, f, h, z = maps[:4]
        return [e + z, f + z, h + 2 * z, z]

    def arrow_matrix(module, vertex):
        arrows = dict(zip((a[2] for a in old.quiver.arrows), module.arrow_matrices))
        return [sp.Matrix([[sp.Rational(str(v)) for v in row] for row in arrows[x + str(vertex)]])
                for x in LETTERS]

    lines = ((1, 0), (0, 1), (1, 1), (1, 2))
    one = sp.Matrix.hstack(*(a * sp.Matrix(line) for a, line in
                             zip(exterior_directions([actions[x + "0"] for x in LETTERS]), lines)))
    square_maps = exterior_directions([actions[x + "1"] for x in LETTERS])
    assert all(m * one[:, i] == sp.zeros(20, 1) for i, m in enumerate(square_maps))
    bases = [one]
    for i in range(1, 4):
        bases.append(span(sp.Matrix.hstack(*(actions[x + str(i)] * bases[-1] for x in LETTERS))))
    assert [m.cols for m in bases] == [4, 16, 20, 8]
    delta_det = (differential * bases[1]).det(method="domain-ge")
    at_two = sp.Matrix.hstack(*bases[1].T.nullspace()).T * free_coordinates(2)
    cubic = sp.Matrix.hstack(*(at_two * sp.kronecker_product(sp.eye(2), cubic_relations[:, j])
                               for j in range(cubic_relations.cols)))
    cubic_det = cubic[:, :4].det()
    assert delta_det == -36185500656 and cubic_det == sp.Rational(540299, 247621696)

    bottom_ranks = []
    quadratic_relations = sp.Matrix.hstack(*coordinate_columns(
        [old.generator(x + "0") * old.generator(y + "1") for x in LETTERS for y in LETTERS],
        words(0, 2)).nullspace())
    probes = [[1, 0, 0, 1, 0], [0, 1, 0, 1, 0], [0, 0, 1, 2, 0], [0, 0, 0, 1, 0], [0, 0, 0, 1, 1]]
    assert sp.Matrix(probes).det() != 0
    scalar_kernels = []
    for j in range(5):
        maps = [coordinate_columns([full.generator(x + "0") * p for p in corner(1, j)], corner(0, j))
                for x in LETTERS]
        e, f, h, z, s = maps
        rank = sp.Matrix.vstack(e, f + s, h + z).to_DM().rank()
        assert rank == len(corner(1, j))
        bottom_ranks.append(rank)
        next_maps = [coordinate_columns([full.generator(x + "1") * p for p in corner(2, j)], corner(1, j))
                     for x in LETTERS]
        # The first two differentials of the right simple at zero have the
        # five arrows and the fifteen quadratic relations as their columns.
        boundaries = sp.Matrix.vstack(*(sp.Matrix.hstack(*(sum(
            (quadratic_relations[5 * i + k, l] * a for k, a in enumerate(next_maps)),
            start=sp.zeros(len(corner(1, j)), len(corner(2, j)))) for l in range(15))) for i in range(5)))
        assert sp.Matrix.hstack(*maps) * boundaries == sp.zeros(len(corner(0, j)), boundaries.cols)
        quotient = sp.Matrix.hstack(*boundaries.T.nullspace()).T
        nullities = []
        for coefficients in probes:
            arrow = sum((c * m for c, m in zip(coefficients, maps)), start=sp.zeros(*maps[0].shape))
            kernel = arrow.nullspace()
            nullities.append(len(kernel))
            if kernel:
                cycles = sp.kronecker_product(sp.Matrix(coefficients), sp.Matrix.hstack(*kernel))
                assert quotient * cycles == sp.zeros(quotient.rows, cycles.cols)
        scalar_kernels.append(nullities)

    # A five-plane in the degree-one space of the first cosyzygy of I.
    plane = sp.Matrix([[1, 1, -2, -2, -1], [0, -1, -2, -1, 1], [-2, 2, -1, 3, 3],
                       [3, -1, 0, -2, 1], [2, -3, 1, 2, 0], [0, 2, 0, 0, -1],
                       [1, 1, -1, -3, -2], [-1, -3, 1, -2, 0]])
    syzygy = dual_column.nth_syzygy(1)
    arrows = arrow_matrix(syzygy, 1)
    annihilator = sp.Matrix.hstack(*plane.T.nullspace()).T
    upper = sp.Matrix.hstack(*sp.Matrix.vstack(*(annihilator * a for a in arrows)).nullspace())
    assert upper.shape == (20, 5)
    plane_maps = [plane.gauss_jordan_solve(a * upper)[0] for a in arrows]
    shifted_maps = arrow_matrix(dual_column, 0)
    groups = {}
    modules = {}
    bottom = old.simple_modules()[0]
    for name, matrices in (("five_plane", plane_maps), ("shifted_column", shifted_maps)):
        size = matrices[0].rows
        dual_module = old.module_from_matrices([0, size, size, 0, 0],
                                               [(x + "1", matrix_rows(m)) for x, m in zip(LETTERS, matrices)])
        modules[name] = dual_module
        determinants = [m.det() for m in exterior_directions(matrices)]
        assert all(d != 0 for d in determinants)
        ext = [[r.ext1_dimension(dual_module), r.nth_syzygy(1).ext1_dimension(dual_module)]
               for r in (bottom, dual_column)]
        assert ext == ([[0, 50], [1, 61]] if name == "five_plane" else [[0, 20], [5, 29]])
        assert dual_module.hom_dimension_to(dual_module) == 1
        groups[name] = {"width": size, "four_direction_determinants": [str(d) for d in determinants],
                        "first_second_ext_into_bottom_simple_and_column": ext, "endomorphisms": 1}
    shifted = modules["shifted_column"]
    assert shifted.hom_dimension_to(dual_line) == dual_line.hom_dimension_to(shifted) == 0
    transposed_maps = [m.T for m in shifted_maps[:4]] + [sp.eye(2)]
    transposed = old.module_from_matrices([0, 2, 2, 0, 0],
                                          [(x + "1", matrix_rows(m)) for x, m in zip(LETTERS, transposed_maps)])
    top_line = old.module_from_matrices([0, 2, 1, 0, 0], [
        (x + "1", matrix_rows(m[:, :1])) for x, m in zip(LETTERS, transposed_maps)
    ])
    dual_l = old.module_from_matrices([0, 2, 1, 0, 0], [
        (x + "1", [[int(i < 2)], [int(i >= 2)]]) for i, x in enumerate(LETTERS[:4])
    ])
    source_comparisons = {}
    receiver_inputs = {}
    for label, module, expected in (
        ("X", dual_line, [10, 12, 4, 6]), ("V", shifted, [20, 29, 6, 13]),
        ("L", dual_l, [5, 5, 3, 4]), ("S1", old.simple_modules()[1], [0, 0, 0, 0]),
        ("S2", old.simple_modules()[2], [15, 20, 4, 8]),
        ("W", transposed, [20, 27, 6, 12]), ("line_in_W", top_line, [6, 7, 2, 4]),
    ):
        ranks = [bottom.nth_syzygy(1).ext1_dimension(module), syzygy.ext1_dimension(module),
                 dual_line.ext1_dimension(module), shifted.ext1_dimension(module)]
        assert ranks == expected
        source_comparisons[label] = ranks
        receiver_inputs[label] = module
    first_into_transpose = {name: transposed.ext1_dimension(module) for name, module in receiver_inputs.items()}
    assert first_into_transpose == {"X": 6, "V": 12, "L": 4, "S1": 0, "S2": 8, "W": 13, "line_in_W": 5}
    assert transposed.hom_dimension_to(shifted) == dual_line.hom_dimension_to(shifted) == 0
    return {"four_kernel_directions": ["e+z", "f+z", "h+2z", "z"],
            "restricted_quadratic_determinant": str(delta_det), "cubic_first_minor": str(cubic_det),
            "joint_e_f_plus_s_h_plus_z_ranks_on_original_columns": bottom_ranks,
            "five_individual_directions": probes, "original_column_single_arrow_nullities": scalar_kernels,
            "first_tensor_rank_on_each_single_arrow_kernel": 0,
            "five_plane_at_one_in_dual_syzygy_basis": [[int(v) for v in row] for row in plane.tolist()],
            "modules": groups, "hom_between_shifted_column_and_scalar_line_both_directions": 0,
            "source_second_ext_to_P0_I_and_first_ext_to_X_V": source_comparisons,
            "source_first_ext_to_transposed_shift": first_into_transpose,
            "two_quadratic_annihilators": compare_bottom_relations(
                old, full, corner, words, actions, span, square_maps, one, free_coordinates, cubic_products,
                receiver_inputs, source_relations,
            )}


def compare_bottom_relations(old, full, corner, words, actions, span, square_maps, one, free_coordinates,
                             cubic_products, receiver_inputs, source_relations):
    # Add f to the first generator ue+uz to make the two bottom
    # annihilators independent on the quotient row.
    one = one.copy()
    one[:, 0] += actions["F0"][:, 0]
    assert (square_maps[0] + actions["F1"]) * one[:, 0] == sp.zeros(20, 1)
    bases = {1: one}
    for i in (1, 2, 3):
        bases[i + 1] = span(sp.Matrix.hstack(*(actions[x + str(i)] * bases[i] for x in LETTERS)))
    assert [m.cols for m in bases.values()] == [4, 16, 20, 8]
    coefficients = sp.Matrix([[0, 3], [3, 0], [0, 0], [0, -3], [-3, 2], [0, 0],
                              [-sp.Rational(3, 2), 1], [0, 0], [0, 3], [-2, -1]])
    quadratic = words(2, 4)
    levels = []
    for j in range(3):
        lower, upper = words(j, 2), words(j, 4)
        levels.append(sum((sp.kronecker_product(coefficients[i, :].T, coordinate_columns(
            [p * w for p in lower], upper)) for i, w in enumerate(quadratic)),
            start=sp.zeros(2 * len(upper), len(lower))))
    assert [m.to_DM().rank() for m in levels] == [8, 5, 1]
    annihilators = sp.eye(10)[:, [3, 8]]  # es and hs in the quadratic word basis
    assert levels[0] * annihilators == sp.zeros(10, 2)
    row_delta = sp.zeros(16, 20)
    for i, word in enumerate(quadratic):
        a, b = (str(x) for x in word.leading_monomial.walk)
        row_delta += sp.kronecker_product(coefficients[i, :].T, actions[b] * actions[a])
    restricted_det = (row_delta * bases[2]).det(method="domain-ge")
    projected = sp.Matrix.hstack(*bases[2].T.nullspace()).T * free_coordinates(2)
    relation_det = (projected * sp.kronecker_product(sp.eye(2), annihilators)).det()
    assert restricted_det == -7278336 and relation_det == -2
    bottom = sp.Matrix.hstack(*levels[0].T.nullspace()).T
    two_relations = bottom * cubic_products
    assert two_relations[:, [0, 2]].det() == -1
    ranks = {}
    for i in (1, 3):
        domain = free_coordinates(i).inv() * bases[i]
        pulls, on_row = [], []
        joint = {j: [] for j in range(1, i + 1)}
        for component in range(2):
            for top in words(i, 4):
                for j in range(i + 1):
                    lower, upper = words(j, i), words(j, 4)
                    product = sp.zeros(2 * len(upper), len(lower))
                    product[component * len(upper):(component + 1) * len(upper), :] = coordinate_columns(
                        [p * top for p in lower], upper)
                    if j == 0:
                        pull = bottom * product
                        pulls.append(pull)
                        on_row.append(sp.kronecker_product(sp.eye(2), pull) * domain)
                    elif j <= 2:
                        joint[j].append(sp.Matrix.hstack(*levels[j].T.nullspace()).T * product)
                    else:
                        joint[j].append(product)
        values = [sp.Matrix.vstack(*pulls).to_DM().rank(), sp.Matrix.vstack(*on_row).to_DM().rank()]
        assert values == ([5, 4] if i == 1 else [10, 20])
        pointwise = [sp.Matrix.vstack(*joint[j]).to_DM().rank() for j in range(1, i + 1)]
        assert pointwise == [len(words(j, i)) for j in range(1, i + 1)]
        ranks[str(i)] = {"first_tensor_on_bottom_simple_and_quotient_row": values, "monomorphism_ranks": pointwise}
    # Dualize the cokernel after adding its two bottom relations. Above
    # zero its dual embeds in the duals of the two upper projectives.
    vertex_bases = [sp.zeros(10, 0)] + [sp.Matrix.hstack(*m.T.nullspace()) for m in levels[1:]]
    vertex_bases.extend([sp.eye(10), sp.eye(2)])
    dual_actions = []
    for i in (1, 2, 3):
        for x in LETTERS:
            label = x + str(i)
            products = coordinate_columns([old.generator(label) * p for p in words(i + 1, 4)], words(i, 4))
            restricted = vertex_bases[i + 1].gauss_jordan_solve(sp.diag(products.T, products.T) * vertex_bases[i])[0]
            dual_actions.append((label, matrix_rows(restricted.T)))
    dual_upper = old.module_from_matrices([m.cols for m in vertex_bases], dual_actions)
    assert dual_upper.hom_dimension_to(dual_upper) == 1
    maps_to_upper = {name: dual_upper.hom_dimension_to(module) for name, module in receiver_inputs.items()}
    assert maps_to_upper == {"X": 0, "V": 0, "L": 0, "S1": 15, "S2": 0, "W": 0, "line_in_W": 0}
    first, first_levels = reversed_quadratic_receiver(old, words, actions, bases, projected, cubic_products, 0)
    second, second_levels = reversed_quadratic_receiver(old, words, actions, bases, projected, cubic_products, 3)
    first["linear_source_for_the_first_extension"] = four_linear_relations(old, words)
    high, high_levels = upper_linear_receiver(old, words, actions, source_relations)
    first["shared_relation"] = shared_linear_relation(old, full, corner, words, [first_levels, second_levels],
                                                      high_levels)
    first["shared_relation"]["second_receiver"] = second
    first["shared_relation"]["upper_linear_receiver"] = high
    return {"kernel_directions": ["e+f+z", "f+z", "h+2z", "z"],
            "quadratic_coefficients": [[str(v) for v in r] for r in coefficients.tolist()],
            "bottom_annihilators": ["es", "hs"], "quadratic_ranks": [8, 5, 1],
            "restricted_determinant": str(restricted_det), "two_annihilators_on_quotient_row": str(relation_det),
            "cubic_relation_coordinates": [[str(v) for v in row] for row in two_relations.tolist()],
            "truncated_projective_comparisons": ranks, "upper_endomorphisms": 1, "hom_to_upper": maps_to_upper,
            "second_extension_rows": compare_second_extension_rows(full, corner),
            "reversed_quadratic": first}


def compare_second_extension_rows(full, corner):
    # The cokernel defining Ext² has a presentation by copies of the rows e_i J.
    # Measure which image vectors first appear at each right vertex.
    def on_corner(left, vertex, entries):
        blocks = []
        for entry in entries:
            products = []
            for p in corner(left, vertex):
                v = p
                for arrow in reversed(entry):
                    v = full.generator(arrow) * v
                products.append(v)
            blocks.append(coordinate_columns(products, corner(0, vertex)))
        return sp.Matrix.vstack(*blocks)

    two_word_ranks, single_word_ranks = [], []
    for i in range(5):
        images = on_corner(2, i, [("E0", "s1"), ("H0", "s1")])
        reversed_word = on_corner(2, i, [("s0", "H1")])
        linear = on_corner(1, i, [("s0",)])
        if i:
            previous = sp.Matrix.hstack(*(coordinate_columns(
                [p * full.generator(x + str(i - 1)) for p in corner(2, i - 1)], corner(2, i)
            ) for x in LETTERS))
            previous_ranks = [(m * previous).to_DM().rank() for m in (images, reversed_word)]
        else:
            previous_ranks = [0, 0]
        for m, rank, records in zip((images, reversed_word), previous_ranks, (two_word_ranks, single_word_ranks)):
            total = m.to_DM().rank()
            records.append([total, rank, total - rank])
        assert reversed_word.row_join(linear).to_DM().rank() == reversed_word.to_DM().rank() == linear.to_DM().rank()
        shifted = reversed_word + 3 * on_corner(2, i, [("s0", "t1")])
        assert shifted.row_join(linear).to_DM().rank() == shifted.to_DM().rank() == linear.to_DM().rank()
    assert two_word_ranks == [[0, 0, 0], [2, 0, 2], [10, 8, 2], [18, 18, 0], [10, 10, 0]]
    assert single_word_ranks[1:3] == [[2, 0, 2], [8, 8, 0]]
    return {"image_generated_from_previous_and_new_ranks_for_es_hs": two_word_ranks,
            "image_generated_from_previous_and_new_ranks_for_sh": single_word_ranks,
            "image_of_sh_equals_image_of_s_at_each_of_five_vertices": True,
            "image_of_s_times_h_plus_three_z_equals_image_of_s_at_each_vertex": True}


def reversed_quadratic_receiver(old, words, actions, bases, projected, cubic_products, shift):
    coefficients = sp.Matrix([[0, 0], [3, 0], [3 * shift, -6 * shift], [0, -3], [-3, 2], [shift, 4 * shift],
                              [-2, -1], [-3, 3], [-3, 0], [-3 * shift, 0]])
    quadratic = words(2, 4)
    levels = []
    for j in range(3):
        lower, upper = words(j, 2), words(j, 4)
        levels.append(sum((sp.kronecker_product(coefficients[i, :].T, coordinate_columns(
            [p * w for p in lower], upper)) for i, w in enumerate(quadratic)),
            start=sp.zeros(2 * len(upper), len(lower))))
    assert [m.to_DM().rank() for m in levels] == [9, 5, 1]
    a = old.generator("H1") + old.generator("t1").scale_left(old.field.element(shift))
    eta = coordinate_columns([old.generator("s0") * a], words(0, 2))
    assert list(eta) == [-1, 0, 0, 0, 0, 0, 0, 0, -1, -shift] and levels[0] * eta == sp.zeros(10, 1)
    bottom_relation = sp.Matrix.hstack(*levels[0].T.nullspace()).T
    bottom_index = next(i for i, entry in enumerate(bottom_relation) if entry)
    augmented = levels[0].row_join(sp.eye(10)[:, bottom_index])
    pivots = list(augmented.to_DM().rref()[1])
    section = sp.eye(11)[:, pivots] * augmented[:, pivots].inv()
    assert augmented * section == sp.eye(10)

    row_delta = sp.zeros(16, 20)
    for i, word in enumerate(quadratic):
        a, b = (str(x) for x in word.leading_monomial.walk)
        row_delta += sp.kronecker_product(coefficients[i, :].T, actions[b] * actions[a])
    restricted_det = (row_delta * bases[2]).det(method="domain-ge")
    assert restricted_det == {0: 2063408256, 3: -13974557125248}[shift]
    companion_coefficients = sp.Matrix(QUADRATIC_COLUMN)
    companion_row = sp.zeros(16, 20)
    for i, word in enumerate(quadratic):
        a, b = (str(x) for x in word.leading_monomial.walk)
        companion_row += sp.kronecker_product(companion_coefficients[i, :].T, actions[b] * actions[a])
    companion_det = (companion_row * bases[2]).det(method="domain-ge")
    companion_bottom = sum((sp.kronecker_product(companion_coefficients[i, :].T, coordinate_columns(
        [p * w for p in words(0, 2)], words(0, 4))) for i, w in enumerate(quadratic)), start=sp.zeros(10))
    companion_lifts = companion_bottom.inv() * cubic_products
    companion_cubic = sp.Matrix.hstack(*(projected * sp.kronecker_product(sp.eye(2), companion_lifts[:, j])
                                         for j in range(companion_lifts.cols)))
    companion_minor = companion_cubic[:, :4].det()
    assert companion_det and companion_minor
    second_images = projected * sp.kronecker_product(sp.eye(2), eta)
    assert second_images.to_DM().rank() == 2
    # Lift a bottom relation of the cubic source into P₂ plus the new P₀.
    # The first target group is (B₂ / eta B₀) plus a copy of B₀.
    quotient = sp.Matrix.hstack(*second_images.T.nullspace()).T
    lifted = section * cubic_products
    first_map = sp.Matrix.hstack(*(
        (quotient * projected * sp.kronecker_product(sp.eye(2), lifted[:10, j])).col_join(
            lifted[10, j] * sp.eye(2)) for j in range(lifted.cols)
    ))
    minor = first_map[:, :4].det()
    assert first_map.shape == (4, 8) and minor == {0: -sp.Rational(2, 1089), 3: sp.Rational(567, 242)}[shift]

    # The degree-one part of the chain map T_s -> F sends the linear
    # relation to a = h + shift*z. The chosen top pair is also annihilated by a.
    s_action = coordinate_columns([old.generator("s1") * w for w in quadratic], words(1, 4))
    a = old.generator("H1") + old.generator("t1").scale_left(old.field.element(shift))
    a_action = coordinate_columns([a * w for w in quadratic], words(1, 4))
    lift = sp.Matrix([[0, 0], [0, 3], [0, 3 * shift], [0, 0], [2, 1], [2 * shift, shift],
                      [0, 0], [0, 0], [0, 0], [0, 0]])
    assert s_action * lift == a_action * coefficients and a_action * lift == sp.zeros(10, 2)
    right_s = coordinate_columns([p * old.generator("s1") for p in words(0, 1)], words(0, 2))
    bottom_s = coordinate_columns([old.generator("s0")], words(0, 1))
    assert right_s.to_DM().rank() == 4 and right_s * bottom_s == sp.zeros(10, 1)
    # Six other bottom relations of T_s lift through the augmented differential.
    missing = [i - right_s.cols for i in right_s.row_join(sp.eye(10)).to_DM().rref()[1] if i >= right_s.cols]
    upper = sp.Matrix.vstack(*(sum((lift[i, target] * coordinate_columns(
        [p * w for p in words(0, 2)], words(0, 4)) for i, w in enumerate(quadratic)), start=sp.zeros(5, 10))
        for target in range(2)))
    assert len(missing) == 6 and augmented * (section * upper[:, missing]) == upper[:, missing]
    return {"quadratic_coefficients": [[int(v) for v in row] for row in coefficients.tolist()],
            "bottom_word": "sh=-ef-hs" if shift == 0 else "s(h+3z)=-ef-hs-3zs",
            "quadratic_ranks": [9, 5, 1], "added_bottom_coordinate_zero_based": bottom_index,
            "restricted_determinant": str(restricted_det), "second_differential_on_quotient_row_rank": 2,
            "projective_dimension_one_companion_kernel_determinant": str(companion_det),
            "projective_dimension_one_companion_cubic_minor": str(companion_minor),
            "cubic_first_comparison": [[str(v) for v in row] for row in first_map.tolist()],
            "first_four_columns_determinant": str(minor),
            "two_vertex_source_vector": [0, 4, 1, 0, 0],
            "chain_map_top_coefficients": [[str(v) for v in row] for row in lift.tolist()],
            "chain_map_on_second_syzygy": 1, "isolated_bottom_relations_on_source": missing}, levels


def shared_linear_relation(old, full, corner, words, receiver_levels, high_levels):
    # T has two generators at two. Its three linear relations are
    # (s,0), (0,s) and (h,h+3z), in arrow-major coordinates.
    linear = sp.zeros(10, 3)
    linear[8, 0] = linear[9, 1] = linear[4, 2] = linear[5, 2] = 1
    linear[7, 2] = 3
    products = [coordinate_columns([p * old.generator(x + "1") for p in words(0, 1)], words(0, 2))
                for x in LETTERS]

    def at_zero(relations):
        return sum((sp.kronecker_product(relations[2*i:2*i+2, :], p) for i, p in enumerate(products)),
                   start=sp.zeros(20, 5 * relations.cols))

    differential = at_zero(linear)
    assert differential.to_DM().rank() == 13
    assert differential[:, [4, 9]] == sp.zeros(20, 2)
    missing = [i - 15 for i in differential.row_join(sp.eye(20)).to_DM().rref()[1] if i >= 15]
    complement = sp.eye(20)[:, missing]
    assert len(missing) == 7

    column_maps = [coordinate_columns([full.generator(x + "0") * p for p in corner(1, 0)], corner(0, 0))
                   for x in LETTERS]
    assert column_maps[4] == sp.zeros(2) and column_maps[2].det() == -sp.Rational(1, 4)
    shifted = column_maps[2] + 3 * column_maps[3]
    assert shifted.det() == 2
    e, f, h, z, _ = column_maps
    assert all(a.det() for a in (e + f + z, f + z, h + 2*z, z))
    # For V, the bottom column shifted up one vertex, the first cover
    # has eight linear relations and their twenty bottom dependencies.
    v_relations = sp.Matrix.hstack(*sp.Matrix.hstack(*column_maps).nullspace())
    v_second = sp.Matrix.hstack(*at_zero(v_relations).nullspace())
    constraints = sp.Matrix.vstack(*(sp.Matrix.hstack(*(sum((
        v_second[5*k+i, j] * a for i, a in enumerate(column_maps)), start=sp.zeros(2))
        for k in range(8))) for j in range(v_second.cols)))
    cycles = sp.Matrix.hstack(*constraints.nullspace())
    assert v_second.shape == (40, 20) and cycles.shape == (16, 5)
    to_shifted = sp.Matrix.hstack(*column_maps[2].row_join(shifted).nullspace())
    pulls = []
    for j in range(to_shifted.cols):
        top = to_shifted[:, j].reshape(2, 2).T
        relations = v_relations.gauss_jordan_solve(sp.kronecker_product(sp.eye(5), top) * linear)[0]
        pulls.append(sp.kronecker_product(relations.T, sp.eye(2)) * cycles)
    linear_rank = sp.Matrix.hstack(*pulls).to_DM().rank()
    assert linear_rank == 6

    # Pull the free bottom relation of each upper receiver back along
    # every map from T. The generators lift to two pairs of quadratics.
    at_one = [coordinate_columns([old.generator(x + "1") * p for p in words(2, 4)], words(1, 4))
              for x in LETTERS]
    def actions_on_relations(relations, top_count):
        blocks = [sp.diag(*([a] * top_count)) for a in at_one]
        return [sp.Matrix.hstack(*(sum((relations[2*i+v, j] * a for i, a in enumerate(blocks)),
                                       start=sp.zeros(10 * top_count)) for v in range(2)))
                for j in range(relations.cols)]

    relation_actions = actions_on_relations(linear, 2)
    quadratics = [coordinate_columns([p * w for p in words(0, 2)], words(0, 4)) for w in words(2, 4)]
    bottom_pulls, upper_hom, second_pulls = [], [], []
    truncated = {i: [] for i in (1, 2, 3)}
    for shift, levels in zip((0, 3), receiver_levels):
        at_one_quotient = sp.Matrix.hstack(*levels[1].T.nullspace()).T
        lifts = sp.Matrix.hstack(*sp.Matrix.vstack(*(at_one_quotient * a for a in relation_actions)).nullspace())
        upper_hom.append(lifts.cols - 2)  # one copy of the quadratic relation for each top generator
        v_constraints = sp.Matrix.vstack(*(at_one_quotient * a for a in actions_on_relations(v_relations, 2)))
        assert v_constraints.cols - v_constraints.to_DM().rank() == 2
        # Read each map on the two second syzygy generators by lifting the s
        # relations to P₂, multiplying by s, and dividing by the bottom word.
        s_at_bottom = coordinate_columns([old.generator("s0") * p for p in words(1, 2)], words(0, 2))
        shifted_h = old.generator("H1") + old.generator("t1").scale_left(old.field.element(shift))
        eta = coordinate_columns([old.generator("s0") * shifted_h], words(0, 2))
        omega = sp.Matrix.vstack(*(eta.gauss_jordan_solve(
            s_at_bottom * levels[1].gauss_jordan_solve(a * lifts)[0])[0] for a in relation_actions[:2]))
        second_pulls.append(omega)
        at_zero_quotient = sp.Matrix.hstack(*levels[0].T.nullspace()).T
        rows = []
        for j in range(lifts.cols):
            pairs = [lifts[20*v:20*v+20, j].reshape(2, 10).T for v in range(2)]
            components = [sum((sp.kronecker_product(pair[k, :].T, a) for k, a in enumerate(quadratics)),
                              start=sp.zeros(10)) for pair in pairs]
            rows.append(at_zero_quotient * sp.Matrix.hstack(*components) * complement)
        bottom_pulls.append(sp.Matrix.vstack(*rows))
        for i, entries in truncated.items():
            entries.extend(at_zero_quotient[:, 5*k:5*k+5] * coordinate_columns(
                [p * w for p in words(0, i)], words(0, 4)) for k in range(2) for w in words(i, 4))
    bottom_ranks = [m.to_DM().rank() for m in bottom_pulls]
    joint = sp.Matrix.vstack(*bottom_pulls).to_DM().rank()
    trunc_ranks = [sp.Matrix.vstack(*entries).to_DM().rank() for entries in truncated.values()]
    assert upper_hom == [4, 4] and bottom_ranks == [4, 4] and joint == 7 and trunc_ranks == [5, 10, 10]
    liftable = sp.Matrix.hstack(*sp.Matrix.vstack(*bottom_pulls).T.nullspace())
    coupled = sp.diag(*second_pulls) * liftable
    assert liftable.cols - 4 == 1 and coupled.to_DM().rank() == 0
    # Attach the first free bottom coordinate of H and the free bottom
    # coordinate of each quadratic receiver to one common simple.
    high_bottom = sp.Matrix.hstack(*high_levels[0].T.nullspace()).T
    high_at_one = sp.Matrix.hstack(*high_levels[1].T.nullspace()).T
    high_constraints = sp.Matrix.vstack(*(high_at_one * a for a in actions_on_relations(linear, 5)))
    high_lifts = high_constraints.to_DM().nullspace().to_Matrix().T
    assert high_lifts.cols - 20 == 6
    rows = []
    for j in range(high_lifts.cols):
        pairs = [high_lifts[50*v:50*v+50, j].reshape(5, 10).T for v in range(2)]
        components = [sum((sp.kronecker_product(pair[k, :].T, a) for k, a in enumerate(quadratics)),
                          start=sp.zeros(25, 10)) for pair in pairs]
        rows.append(high_bottom[:1, :] * sp.Matrix.hstack(*components) * complement)
    high_pulls = sp.Matrix.vstack(*rows)
    joint_lifts = sp.Matrix.vstack(*bottom_pulls, high_pulls).T.to_DM().nullspace().to_Matrix().T
    joint_omega = sp.diag(*second_pulls).row_join(sp.zeros(4, high_lifts.cols)) * joint_lifts
    generators = joint_omega.columnspace()
    assert high_pulls.to_DM().rank() == 4 and len(generators) == 1
    omega = generators[0].reshape(2, 2)
    assert omega[0, 1] == omega[1, 0] == 0 and omega.det() != 0
    bottoms = [sp.Matrix.hstack(*levels[0].T.nullspace()).T for levels in receiver_levels] + [high_bottom]
    shared_bottom = sp.Matrix.hstack(bottoms[0], bottoms[1], high_bottom[:1, :])
    left_s = coordinate_columns([old.generator("s0") * p for p in words(1, 4)], words(0, 4))
    at_bottom = [left_s, left_s * at_one[2], left_s * (at_one[2] + 3 * at_one[3])]
    bottom_actions = [(shared_bottom * sp.diag(*([a] * 9))).to_DM().rank() for a in at_bottom]
    assert bottom_actions == [1, 1, 1]
    return {"source_vector": [0, 7, 2, 0, 0], "linear_coefficients": [[int(v) for v in r] for r in linear.tolist()],
            "source_bottom_rank": 13, "extra_bottom_coordinates": missing, "hom_to_upper_receivers": upper_hom,
            "first_bottom_ranks_separately_and_together": [*bottom_ranks, joint],
            "linear_first_extensions_into_original_column_from_shifted_column": linear_rank,
            "joint_bottom_first_ranks_for_truncated_projectives": trunc_ranks,
            "hom_from_shifted_column_to_each_upper_receiver": [0, 0],
            "maps_lifting_to_shared_bottom_and_joint_second_syzygy_rank": [liftable.cols - 4, 0],
            "joint_extension_with_linear_receiver": {
                "hom_from_source_to_upper_linear_receiver": high_lifts.cols - 20,
                "linear_receiver_first_bottom_rank": high_pulls.to_DM().rank(),
                "realizable_second_maps_dimension": len(generators),
                "realizable_diagonal_second_map": [str(omega[0, 0]), str(omega[1, 1])],
                "s_sh_and_s_times_h_plus_three_z_on_joint_bottom": bottom_actions,
                "original_first_boundaries": original_first_boundaries(old, full, corner, words, bottoms)}}


def original_first_boundaries(old, full, corner, words, bottoms):
    # For the full seven-dimensional bottom, Ext¹(J e_i,-) is the
    # cokernel of evaluation on the bottom relations of each original column.
    records = []
    for j in range(5):
        generators = []
        for i in range(4, -1, -1):
            space = corner(i, j)
            radical = sp.zeros(len(space), 0) if i == 4 else sp.Matrix.hstack(*(coordinate_columns(
                [full.generator(x + str(i)) * p for p in corner(i + 1, j)], space) for x in LETTERS))
            pivots = radical.row_join(sp.eye(len(space))).to_DM().rref()[1]
            generators.extend((i, space[k - radical.cols]) for k in pivots if k >= radical.cols)
        cover = []
        for i, generator in generators:
            products = []
            for w in words(0, i):
                v = generator
                for x in reversed(w.leading_monomial.walk):
                    v = full.generator(str(x)) * v
                products.append(v)
            cover.append(coordinate_columns(products, corner(0, j)))
        relations = sp.Matrix.hstack(*sp.Matrix.hstack(*cover).nullspace())
        ranks = []
        for bottom in bottoms:
            offset = 0
            boundaries = []
            for i, _ in generators:
                lower = words(0, i)
                component = relations[offset:offset+len(lower), :]
                offset += len(lower)
                for w in words(i, 4):
                    act = coordinate_columns([p * w for p in lower], words(0, 4)) * component
                    for k in range(bottom.cols // 5):
                        boundary = bottom[:, 5*k:5*k+5] * act
                        boundaries.append(boundary.reshape(1, bottom.rows * relations.cols))
            ranks.append(sp.Matrix.vstack(*boundaries).to_DM().rank())
        assert ranks == [relations.cols, relations.cols, 5 * relations.cols]
        records.append([relations.cols, *ranks])
    assert [r[0] for r in records] == [8, 20, 20, 10, 2]
    return records


def upper_linear_receiver(old, words, actions, source_relations):
    coefficients = [
        [[0, 2], [0, -2], [2, 1], [1, 1], [1, 2]],
        [[0, 0], [1, -1], [1, -1], [-2, -1], [2, -2]],
        [[1, 0], [2, -1], [1, -1], [-2, -2], [-2, 0]],
        [[-2, 2], [-2, 1], [2, 2], [-2, -2], [-2, -2]],
        [[-1, -1], [2, 0], [-2, 2], [0, 0], [1, 1]],
    ]
    levels = []
    for i in range(4):
        levels.append(sum((sp.kronecker_product(sp.Matrix(c), coordinate_columns(
            [p * old.generator(x + "3") for p in words(i, 3)], words(i, 4))) for c, x in zip(coefficients, LETTERS)),
            start=sp.zeros(5 * len(words(i, 4)), 2 * len(words(i, 3)))))
    ranks = [m.to_DM().rank() for m in levels]
    restricted = sum((sp.kronecker_product(sp.Matrix(c), actions[x + "3"]) for x, c in zip(LETTERS, coefficients)),
                     start=sp.zeros(40)).det(method="domain-ge")
    assert ranks == [20, 20, 10, 2] and restricted == -sp.Rational(12793423218241540383945, 32)
    bottom = sp.Matrix.hstack(*levels[0].T.nullspace()).T
    pieces = [bottom[:, 5*i:5*i+5] * coordinate_columns(
        [p * old.generator(x + "3") for p in words(0, 3)], words(0, 4)) * source_relations[10*k:10*k+10, :]
        for i in range(5) for k in range(2) for x in LETTERS]
    pivots = list(sp.Matrix.hstack(*pieces).to_DM().rref()[1])
    assert len(pivots) == 5
    truncated_ranks = []
    for j in (1, 2, 3):
        evaluations = [bottom[:, 5*i:5*i+5] * coordinate_columns(
            [p * w for p in words(0, j)], words(0, 4)) for i in range(5) for w in words(j, 4)]
        truncated_ranks.append(sp.Matrix.vstack(*evaluations).to_DM().rank())
    assert truncated_ranks == [5, 10, 10]
    return {"five_arrow_coefficients": coefficients, "projective_ranks": ranks,
            "terminal_row_determinant": str(restricted), "cubic_bottom_pivots": pivots,
            "truncated_projective_first_bottom_ranks": truncated_ranks}, levels


def four_linear_relations(old, words):
    # Each entry annihilates the two-vertex scalar module X. Four linear
    # relations on two generators give a square map at vertex zero.
    coefficient_rows = [
        [[2, -2, -2, 1], [2, 0, -1, 0]],
        [[1, -1, 0, 1], [1, 2, 1, 1]],
        [[2, 0, -2, -1], [-1, -2, -1, 1]],
        [[1, 1, 2, -1], [2, -2, 2, -1]],
    ]
    arrows = [old.generator(x + "1") for x in LETTERS]
    directions = [a - arrows[3] for a in arrows[:3]] + [arrows[4]]
    linear_levels = []
    for i in (0, 1):
        linear_levels.append(sum((sp.kronecker_product(sp.Matrix(c), coordinate_columns(
            [p * a for p in words(i, 1)], words(i, 2))) for c, a in zip(coefficient_rows, directions)),
            start=sp.zeros(2 * len(words(i, 2)), 4 * len(words(i, 1)))))
    det = linear_levels[0].det(method="domain-ge")
    pullback = sp.Matrix([c[0] for c in coefficient_rows]).det()
    assert det == -539111168 and linear_levels[1].to_DM().rank() == 4 and pullback == 4
    return {"directions": ["e-z", "f-z", "h-z", "s"], "coefficients": coefficient_rows,
            "bottom_determinant": str(det), "rank_at_one": 4, "cokernel_vector": [0, 6, 2, 0, 0],
            "projection_to_first_scalar_generator_first_extension_determinant": str(pullback)}


def lower_source_fields(old, full, bottom_product, line, dual_L):
    # Reconstruct H inside J e₁ and its quotient. The rows act on the right,
    # so the field duals of these three left modules all belong to the old algebra.
    spaces = [[p for p in full.canonical_basis()
               if int(p.leading_monomial.source) == i and int(p.leading_monomial.target) == 1
               and sum(str(a)[0] in "uv" for a in p.leading_monomial.walk) == 1] for i in range(3)]
    actions = {}
    for i in range(2):
        for x in LETTERS:
            label = x + str(i)
            actions[label] = coordinate_columns([full.generator(label) * v for v in spaces[i + 1]], spaces[i])
    bottom = sp.Matrix.hstack(*bottom_product.columnspace())
    annihilator = sp.Matrix.hstack(*bottom.T.nullspace()).T
    middle = sp.Matrix.hstack(*sp.Matrix.vstack(*(annihilator * actions[x + "0"] for x in LETTERS)).nullspace())
    bases = [bottom, middle, coordinate_columns([full.generator("u1")], spaces[2])]
    restricted = [(x + str(i), matrix_rows(bases[i].gauss_jordan_solve(actions[x + str(i)] * bases[i + 1])[0]))
                  for i in range(2) for x in LETTERS]
    dual_H = old.module_from_matrices([7, 8, 1, 0, 0], restricted)
    z_ranks = [actions["t" + str(i)] * bases[i + 1] for i in range(2)]
    assert [matrix.rank() for matrix in z_ranks] == [7, 1]
    assert (actions["E0"] * actions["F1"]).rank() == 2
    dual_column = old.module_from_matrices([10, 12, 2, 0, 0], [(name, matrix_rows(a)) for name, a in actions.items()])
    projection = dual_column.homomorphism_to(dual_H, [matrix_rows(v) for v in bases] + [[[0]], [[0]]])
    assert projection.is_surjective
    dual_quotient = projection.kernel()
    tables = {"z_ranks_on_H_from_one_and_two": [v.rank() for v in z_ranks],
              "rank_of_ef_from_two_in_original_column": 2}
    for letters, expected in (("FHs", (8, 12, 4, 2, 1, 36, 21)), ("Hs", (11, 14, 3, 0, 3, 7, 52))):
        # hs spans the quadratic space and all other independent quadratic words act by zero.
        rows = [(x + "0", [[int(x == z) for z in letters]]) for x in letters]
        for x in "Hs":
            rows.append((x + "1", [[int(z == "H" and x == "s") - int(z == "s" and x == "H")]
                                    for z in letters]))
        row = old.module_from_matrices([1, len(letters), 1, 0, 0], rows)
        syzygy = row.nth_syzygy(1)
        values = (row.ext1_dimension(dual_H), row.ext1_dimension(dual_column), row.ext1_dimension(dual_quotient),
                  row.ext1_dimension(line), syzygy.ext1_dimension(line),
                  row.ext1_dimension(dual_L), syzygy.ext1_dimension(dual_L))
        assert values == expected and syzygy.ext1_dimension(dual_quotient) == 0
        assert row.hom_dimension_to(dual_H) == row.hom_dimension_to(line) == row.hom_dimension_to(dual_L) == 0
        tables[letters] = {"first_tor_on_H_column_quotient": list(values[:3]), "second_tor_on_quotient": 0,
                           "tor_on_line": [0, values[3], values[4]], "tor_on_interior_submodule": [0, *values[5:]]}
    return tables


def main():
    raw = INPUT.read_bytes()
    presentation = json.loads(raw)
    field = qpa.Field.rational()
    old = word_algebra(field, presentation, False)
    full = word_algebra(field, presentation, True)
    assert (int(old.dimension()), int(full.dimension())) == (80, 336)
    xi, w = quadratic_words(old, field)
    monomials = {tuple(p.external_representation[0][0]): p for p in old.canonical_basis()}
    original = word_from_projective(old, xi, 2, monomials).cokernel_projection()
    current = original
    for letter in "FHt":
        relation = word_from_projective(old, w * old.generator(letter + "2"), 3, monomials)
        current = current.compose(relation.compose(current).cokernel_projection())
    row = current.range
    inclusion = word_from_projective(old, w, 2, monomials).compose(current)
    simple = old.simple_modules()[2]
    quotient = inclusion.cokernel()
    assert inclusion.image_module().dimension_vector == [0, 0, 1, 0, 0]
    assert row.dimension_vector == [1, 5, 9, 4, 0]
    assert simple.hom_dimension_to(row) == 1
    tops = [row.nth_syzygy(i).top().dimension_vector for i in range(1, 4)]
    self_ext = [row.nth_syzygy(i).ext1_dimension(row) for i in range(3)]
    assert tops == [[0, 0, 1, 3, 0], [0, 0, 0, 2, 13], [0, 0, 0, 0, 3]]
    assert self_ext == [16, 3, 0]
    assert row.nth_syzygy(4).is_zero

    xi_full, w_full = quadratic_words(full, field)
    corners = [p for p in full.canonical_basis()
               if int(p.leading_monomial.source) == 0 and int(p.leading_monomial.target) == 1
               and sum(str(x)[0] in "uv" for x in p.leading_monomial.walk) == 1]
    original_field = coordinate_columns([xi_full * full.generator("v1"),
                                         w_full * full.generator("u1")], corners)
    assert original_field.rank() == 2

    line3 = old.module_from_matrices([0, 0, 1, 1, 0], [("t2", [[1]]), ("s2", [[2]])])
    square2 = old.module_from_matrices([1, 2, 1, 0, 0], [
        ("H1", [[1], [0]]), ("s1", [[0], [1]]), ("H0", [[0, 1]]), ("s0", [[-1, 0]])
    ])
    table = {label: inclusion_table(simple, row, quotient, column)
             for label, column in (("z_line_at_three", line3), ("exterior_h_s_at_two", square2))}
    assert table["z_line_at_three"]["inclusion_ranks"] == [0, 4, 0, 0, 0]
    assert table["exterior_h_s_at_two"]["inclusion_ranks"] == [1, 0, 0, 0, 0]

    def ideal_column(vertex):
        return [p for p in full.canonical_basis()
                if int(p.leading_monomial.source) == vertex and int(p.leading_monomial.target) == 0
                and sum(str(x)[0] in "uv" for x in p.leading_monomial.walk) == 1]

    bottom, first = ideal_column(0), ideal_column(1)
    dual_I = old.module_from_matrices([2, 2, 0, 0, 0], [
        (x + "0", matrix_rows(coordinate_columns([full.generator(x + "0") * v for v in first], bottom)))
        for x in LETTERS
    ])
    assert dual_I.nth_syzygy(2).ext1_dimension(line3) == 20
    dual_F, ranks = bound_projective_modules(old)
    # An endomorphism is uniquely the pair of changes on the four top generators
    # and the two degree-one relations intertwining these five matrices.
    kronecker = qpa.Quiver(["relations", "generators"],
                           [("relations", "generators", x) for x in LETTERS])
    coefficient_module = qpa.PathAlgebra(field, kronecker).module_from_matrices(
        [2, 4], [(x, [list(r) for r in zip(*matrix)])
                 for x, matrix in zip(LETTERS, RECEIVER_COEFFICIENTS)]
    )
    end = coefficient_module.hom_dimension_to(coefficient_module)
    assert end == 1
    ext = 2 * dual_F.dimension_vector[3] - 4 * dual_F.dimension_vector[4] + end
    assert ext == 21
    bottom_row_comparison = compare_the_bottom_row(old, full, row, current, monomials, dual_I)
    certificate = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "agent": "Codex /root", "field": "Q", "qpa_rust": version("qpa-rust"),
        "sympy": sp.__version__, "python": platform.python_version(),
        "presentation_sha256": sha256(raw).hexdigest(),
        "script_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "row_dimensions": row.dimension_vector, "socle_dimension_at_two": 1,
        "successive_syzygy_tops": tops, "self_ext_in_degrees_one_two_three": self_ext,
        "original_columns_xi_v_and_w_u": [[str(x) for x in original_field.col(j)] for j in range(2)],
        "simple_inclusion_tor": table, "ext_three_line_to_I": 20,
        "projective_receiver_coefficients": dict(zip(LETTERS, RECEIVER_COEFFICIENTS)),
        "projective_map_ranks_at_zero_one_two_three": ranks, "F_dimensions": dual_F.dimension_vector,
        "F_endomorphisms": end, "F_first_self_extensions": ext,
        "original_row_on_projective_receiver": bottom_row_comparison,
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(certificate, indent=2) + "\n")
    print(json.dumps({"output": str(OUTPUT), "first_self_extensions_of_F": ext}))


def reciprocal_cyclic_receivers():
    """Check the two cyclic modules and the reciprocal root in the variable family."""
    raw = INPUT.read_bytes()
    presentation = json.loads(raw)
    field = qpa.Field.rational()
    old = word_algebra(field, presentation, False)
    full = word_algebra(field, presentation, True)
    assert (int(old.dimension()), int(full.dimension())) == (80, 336)
    monomials = {tuple(p.external_representation[0][0]): p for p in old.canonical_basis()}

    # Reflection sends the left relation s+h to the right relation 2z-s+h.
    linear = old.generator("t0").scale_left(field.element(2)) - old.generator("s0") + old.generator("H0")
    reflected = word_from_projective(old, linear, 1, monomials).cokernel_projection().range
    ef = old.generator("E0") * old.generator("F1")
    eh = old.generator("E0") * old.generator("H1")
    projection = word_from_projective(old, ef, 2, monomials).cokernel_projection()
    row = word_from_projective(old, eh, 2, monomials).compose(projection).cokernel_projection().range
    assert reflected.dimension_vector == [1, 4, 5, 2, 0]
    assert row.dimension_vector == [1, 5, 8, 5, 1]

    corners = [[[] for _ in range(5)] for _ in range(5)]
    for path in full.canonical_basis():
        word = path.leading_monomial
        if sum(str(a)[0] in "uv" for a in word.walk) == 1:
            corners[int(word.source)][int(word.target)].append(path)
    rows = []
    for levels in corners:
        actions = []
        for i in range(4):
            if levels[i] and levels[i + 1]:
                for x in LETTERS:
                    label = x + str(i)
                    products = [p * full.generator(label) for p in levels[i]]
                    actions.append((label, matrix_rows(coordinate_columns(products, levels[i + 1]).T)))
        rows.append(old.module_from_matrices([len(level) for level in levels], actions))

    table = {}
    for name, module, projectives, third in (
        ("reflected_left_module", reflected, [(0, 1), (1, 1), (3, 2), (4, 5)], [8, 30, 42, 26, 6]),
        ("right_module", row, [(0, 1), (2, 2), (3, 5), (4, 9)], [10, 38, 54, 34, 8]),
    ):
        syzygy = module
        betti = []
        extensions = [[module.hom_dimension_to(target) for target in rows]]
        for vertex, count in projectives:
            betti.append(syzygy.top().dimension_vector)
            assert betti[-1] == [count if i == vertex else 0 for i in range(5)]
            extensions.append([syzygy.ext1_dimension(target) for target in rows])
            syzygy = syzygy.nth_syzygy(1)
        assert syzygy.is_zero
        assert extensions == [[0] * 5, [0] * 5, [0] * 5, third, [0] * 5]
        table[name] = {"dimensions": module.dimension_vector, "projective_multiplicities": betti,
                       "hom_and_ext_into_original_rows": extensions}

    cartan = sp.Matrix(5, 5, lambda i, j: sp.binomial(5, j - i) if i <= j else 0)
    ideal = sp.Matrix([r.dimension_vector for r in rows])
    action = ideal * cartan.inv()
    n, y = sp.symbols("n y")
    null = sp.Matrix([-n-1, 0, n, 1-2*n, 3*n-3])
    u = ((cartan - ideal) * null).applyfunc(sp.expand)
    b = ((cartan - ideal).T * null).applyfunc(sp.expand)
    v = sp.Matrix([1, 4, 6, 4, 1])
    w = cartan.inv() * v
    moments = [sp.expand((b.T * cartan.inv() * action**i * u)[0]) for i in range(5)]
    assert moments == [1, 0, 0, 0, 0]
    assert sp.expand(b.dot(null)) == sp.expand(u.dot(null)) == 1
    assert all(sp.expand(a) == 0 for a in (v.dot(null), w.dot(u), w.dot(b), v.dot(w)))
    assert list(u.subs(n, 0)) == reflected.dimension_vector[::-1]
    assert list(b.subs(n, 0)) == row.dimension_vector
    e4 = sp.eye(5)[:, 4]
    terminal = sp.Matrix([(-2)**(4-i) * (y+2)**i for i in range(5)])
    assert ((cartan + ideal/y).T * terminal - y**4 * e4).applyfunc(sp.expand) == sp.zeros(5, 1)

    # O_2 has six bottom dimensions. Read them in bottom quotients of P_4
    # using an exterior direction x with invertible coefficient matrix.
    words = [[p for p in old.canonical_basis()
              if int(p.leading_monomial.source) == 0 and int(p.leading_monomial.target) == i]
             for i in range(5)]
    removed = coordinate_columns([p * old.generator("t1") for p in words[1]], words[2])
    pivots = removed.row_join(sp.eye(len(words[2]))).to_DM().rref()[1]
    bottom_representatives = [words[2][i-removed.cols] for i in pivots if i >= removed.cols]
    assert len(bottom_representatives) == 6
    directions = {"h": (0, 0, 1, 0), "e+f": (1, 1, 0, 0),
                  "e-f": (1, -1, 0, 0), "2z+h": (0, 0, 1, 2)}
    point_maps = []
    readings = []
    for name, coefficients in directions.items():
        e, f, h, z = coefficients
        assert z*z - h*h - 4*e*f != 0
        direction = sum((old.generator(letter + "3").scale_left(field.element(k))
                         for k, letter in zip(coefficients, LETTERS[:4]) if k), start=old.zero())
        relation = coordinate_columns([p * direction for p in words[3]], words[4])
        annihilator = relation.T.nullspace()
        assert len(annihilator) == 1
        for letter in LETTERS:
            value = old.generator("t2") * old.generator(letter + "3")
            evaluations = coordinate_columns([p * value for p in bottom_representatives], words[4])
            readings.append(annihilator[0].T * evaluations)
            point_maps.append([name, letter])
    stacked = sp.Matrix.vstack(*readings)
    independent = list(stacked.T.to_DM().rref()[1])
    assert len(independent) == 6
    determinant = stacked[independent, :].det(method="domain-ge")
    assert determinant != 0

    output = OUTPUT.with_name("reciprocal-cartan-and-cyclic-receivers.json")
    certificate = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "field": "Q", "qpa_rust": version("qpa-rust"), "sympy": sp.__version__,
        "python": platform.python_version(), "presentation_sha256": sha256(raw).hexdigest(),
        "conventions": "Right modules in reversed traversal words. Row indices zero through four.",
        "cyclic_modules": table, "old_cartan_matrix": cartan.tolist(),
        "old_ideal_matrix": ideal.tolist(), "family_left_vector": list(map(str, u)),
        "family_right_vector": list(map(str, b)), "common_kernel_vector": list(map(str, null)),
        "old_rank_one_determinant_moments": list(moments),
        "second_syzygy_point_embedding": {
            "bottom_basis_paths": [[str(a) for a in p.leading_monomial.walk] for p in bottom_representatives],
            "point_directions_and_right_factors_of_z": [point_maps[i] for i in independent],
            "bottom_matrix": [[str(x) for x in r] for r in stacked[independent, :].tolist()],
            "determinant": str(determinant),
        },
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(certificate, indent=2, default=int) + "\n")
    print(output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--reciprocal", action="store_true", help="verify the reciprocal family and its cyclic modules")
    if parser.parse_args().reciprocal:
        reciprocal_cyclic_receivers()
    else:
        main()
