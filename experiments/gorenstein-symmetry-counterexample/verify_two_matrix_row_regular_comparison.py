"""Verify ordinary extension comparisons and the terminal evaluation on five old rows."""

import argparse
from datetime import datetime
from fractions import Fraction
from hashlib import sha256
from importlib.metadata import version
import json
from pathlib import Path
import platform

import qpa
import sympy as sp
from sympy.polys.matrices import DomainMatrix


SOURCE = Path("data/openai-homological-counterexample-audit/gamma336-verification.json")
OUTPUT = Path("data/gorenstein-symmetry-counterexample/two-matrix-row-regular-comparison.json")
ROW_VECTORS = [
    [2, 10, 20, 20, 8],
    [2, 12, 30, 40, 20],
    [0, 2, 12, 30, 20],
    [0, 0, 2, 12, 10],
    [0, 0, 0, 2, 2],
]
LETTERS = ("s", "E", "F", "H", "t")


def reversed_quotient(field, arrows, relations):
    quiver = qpa.Quiver([str(i) for i in range(5)], [(v, u, x) for u, v, x in arrows])
    path_algebra = qpa.PathAlgebra(field, quiver)
    generators = []
    for terms in relations:
        relation = path_algebra.zero()
        for coefficient, word in terms:
            monomial = path_algebra.element(quiver.path(list(reversed(word))))
            relation += monomial.scale_left(field.element(coefficient))
        generators.append(relation)
    return path_algebra.quotient(generators)


def old_rows(field, presentation):
    arrows = presentation["arrows"]
    original = [arrow for arrow in arrows if arrow[2][0] not in "uv"]
    full = reversed_quotient(field, arrows, presentation["relations"])
    old = reversed_quotient(field, original, presentation["relations"][:45])
    assert int(full.dimension()) == 336 and int(old.dimension()) == 80
    corners = [[[] for _ in range(5)] for _ in range(5)]
    for element in full.canonical_basis():
        path = element.leading_monomial
        if sum(str(arrow)[0] in "uv" for arrow in path.walk) == 1:
            corners[int(path.source)][int(path.target)].append(element)

    rows, stored_actions = [], []
    for corner in corners:
        dims = [len(basis) for basis in corner]
        actions = {}
        for target, origin, label in original:
            i, j = int(origin), int(target)
            if not dims[i] or not dims[j]:
                continue
            indices = {tuple(v.external_representation[0][0]): k for k, v in enumerate(corner[j])}
            matrix = []
            for v in corner[i]:
                values = [field.element(0)] * dims[j]
                for term, coefficient in (v * full.generator(label)).external_representation:
                    values[indices[tuple(term)]] = coefficient
                matrix.append(values)
            actions[label] = matrix
        rows.append(old.module_from_matrices(dims, list(actions.items())))
        stored_actions.append(actions)
    assert [row.dimension_vector for row in rows] == ROW_VECTORS
    left = {}
    for target, origin, label in original:
        i, b = int(origin), int(target)
        parts = []
        for j in range(5):
            domain, codomain = corners[b][j], corners[i][j]
            if not domain or not codomain:
                parts.append([[0] * max(1, len(codomain)) for _ in range(max(1, len(domain)))])
                continue
            indices = {tuple(v.external_representation[0][0]): k for k, v in enumerate(codomain)}
            matrix = []
            for element in domain:
                values = [field.element(0)] * len(codomain)
                for term, coefficient in (full.generator(label) * element).external_representation:
                    values[indices[tuple(term)]] = coefficient
                matrix.append(values)
            parts.append(matrix)
        left[label] = rows[b].homomorphism_to(rows[i], parts)
    return old, rows, stored_actions, left


def dual_extension_action(algebra, rows, target, syzygies):
    ext = [row.ext1(target) for row in rows]
    dual_actions = []
    for b, d, name, omega in syzygies:
        pullback = [ext[b].coefficients(omega.compose(alpha)) for alpha in ext[d].basis]
        dual_actions.append((name, list(map(list, zip(*pullback)))))
    return algebra.module_from_matrices([space.dimension for space in ext], dual_actions)


def endomorphism_action(field, rows):
    # Hom from a lower-index row to a higher-index row is zero; all diagonal maps are scalar.
    covers = [row.projective_cover() for row in rows]
    generators, maps, syzygies = [], [], []
    for b in range(1, 5):
        for d in range(b):
            for number, f in enumerate(rows[b].hom_basis_to(rows[d])):
                name = f"a_{b}_{d}_{number}"
                generators.append((str(b), str(d), name))
                maps.append((b, d, name, f))
                lift = covers[d].lift_from_projective(covers[b].compose(f))
                assert lift is not None
                omega = covers[b].morphism_on_kernel(covers[d], lift, f)
                assert omega is not None
                syzygies.append((b, d, name, omega))
    quiver = qpa.Quiver([str(i) for i in range(5)], generators)
    algebra = qpa.PathAlgebra(field, quiver)
    dual = dual_extension_action(algebra, rows, rows[4], syzygies)
    assert dual.dimension_vector == [4, 20, 40, 36, 13]
    return algebra, dual, maps, syzygies


def dual_tensor_maps(rows, actions, algebra, dual, maps):
    columns, hom_spaces = [], []
    for j in range(5):
        dims = [row.dimension_vector[j] for row in rows]
        action = [(name, f.vertex_matrices[j]) for b, d, name, f in maps if dims[b] and dims[d]]
        column = algebra.module_from_matrices(dims, action)
        columns.append(column)
        hom_spaces.append(column.hom_basis_with_coefficients_to(dual))

    dimensions = [space.dimension for space in hom_spaces]
    assert dimensions == [8, 40, 70, 60, 20], dimensions
    differentials = []
    for j in range(4):
        edge = {}
        for letter in LETTERS:
            parts = []
            for i, row in enumerate(rows):
                n, m = row.dimension_vector[j:j+2]
                if n and m:
                    parts.append(actions[i][letter+str(j)])
                else:
                    parts.append([[0]*max(1,m) for _ in range(max(1,n))])
            arrow = columns[j].homomorphism_to(columns[j+1], parts)
            coordinates = [hom_spaces[j].coefficients(arrow.compose(phi)) for phi in hom_spaces[j+1].basis]
            edge[letter] = sp.Matrix([[sp.Rational(str(x)) for x in row] for row in coordinates]).T
        differentials.append(edge)
    return dimensions, differentials


def terminal_embedding(old, last_row, dimensions, edges):
    actions = [
        (letter + str(i), [[Fraction(value) for value in row] for row in matrix.tolist()])
        for i, edge in enumerate(edges) for letter, matrix in edge.items()
    ]
    module = old.module_from_matrices(dimensions, actions)
    basis = last_row.hom_basis_to(module)
    indices = [0, 1, 2, 3, 4, 6, 8, 9, 10, 11]
    copies = last_row.direct_sum([last_row] * len(indices))
    inclusion = copies.zero_map_to(module)
    for projection, index in zip(copies.direct_sum_projections(), indices, strict=True):
        inclusion = inclusion.add(projection.compose(basis[index]))
    assert len(basis) == 14 and inclusion.is_injective
    return {
        "hom_dimension": len(basis),
        "basis_indices": indices,
        "source_dimensions": copies.dimension_vector,
        "inclusion_at_3_and_4": [
            [[str(x) for x in row] for row in inclusion.vertex_matrices[i]] for i in (3, 4)
        ],
    }


def mixed_coefficient(old, rows):
    projectives = old.indecomposable_projectives()
    cover = projectives[2].direct_sum([projectives[2]] * 2)
    relations = projectives[3].direct_sum([projectives[3]] * 3 + [projectives[4]])
    inclusions = cover.direct_sum_inclusions()
    projections = relations.direct_sum_projections()
    first = relations.zero_map_to(cover)
    linear = [(0, 0, "s2"), (1, 0, "t2"), (1, 1, "F2"), (2, 0, "E2"),
              (2, 1, "t2"), (2, 1, "H2")]
    for relation, generator, label in linear:
        entry = old.homomorphism_of_projectives_from_matrix([[old.generator(label)]], [4], [3])
        first = first.add(projections[relation].compose(entry).compose(inclusions[generator]))
    # QPA numbers the projectives from one. The last entry has traversal word t2 E3.
    tail = old.homomorphism_of_projectives_from_matrix([[old.generator("E3")]], [5], [4])
    head = old.homomorphism_of_projectives_from_matrix([[old.generator("t2")]], [4], [3])
    first = first.add(projections[3].compose(tail).compose(head).compose(inclusions[1]))
    core = first.cokernel()
    syzygy = core.first_syzygy()
    record = {
        "dimensions": core.dimension_vector, "projective_dimension": core.projective_dimension(4),
        "endomorphism_dimension": core.hom_dimension_to(core),
        "hom_into_rows": [core.hom_dimension_to(row) for row in rows],
        "ext1_into_rows": [core.ext1_dimension(row) for row in rows],
        "ext2_into_rows": [syzygy.ext1_dimension(row) for row in rows],
        "ext1_self": core.ext1_dimension(core), "ext2_self": syzygy.ext1_dimension(core),
    }
    assert record == {
        "dimensions": [0, 0, 2, 7, 5], "projective_dimension": 2, "endomorphism_dimension": 1,
        "hom_into_rows": [0] * 5, "ext1_into_rows": [20, 60, 66, 32, 6],
        "ext2_into_rows": [0] * 5, "ext1_self": 18, "ext2_self": 0,
    }
    return record


def terminal_evaluation(rows):
    last, preceding = rows[4], rows[3]
    maps = last.hom_basis_to(preceding)
    source = last.direct_sum([last] * len(maps))
    inclusion = source.zero_map_to(preceding)
    for projection, component in zip(source.direct_sum_projections(), maps, strict=True):
        inclusion = inclusion.add(projection.compose(component))
    assert len(maps) == 5 and inclusion.is_injective
    quotient = inclusion.cokernel()
    syzygy = quotient.first_syzygy()
    hom = [quotient.hom_dimension_to(row) for row in rows]
    ext1 = [quotient.ext1_dimension(row) for row in rows]
    ext2 = [syzygy.ext1_dimension(row) for row in rows]
    connecting = [
        source.hom_dimension_to(row) - preceding.hom_dimension_to(row) + kernel
        for row, kernel in zip(rows, hom, strict=True)
    ]
    assert quotient.dimension_vector == [0, 0, 2, 2, 0] and quotient.projective_dimension(4) == 2
    assert hom == [0] * 5 and connecting == ext1 == [14, 40, 45, 24, 5]
    assert ext2 == [54, 180, 229, 132, 29]
    return {"quotient_dimensions": quotient.dimension_vector, "projective_dimension": 2,
            "hom_into_rows": hom, "ext1_into_rows": ext1, "ext2_into_rows": ext2,
            "connecting_ranks": connecting, "inclusion_at_3_and_4": [
                [[str(x) for x in row] for row in inclusion.vertex_matrices[i]] for i in (3, 4)
            ]}


def representable_row(algebra, rows, maps, i):
    spaces = [rows[i].hom_basis_with_coefficients_to(row) for row in rows]
    actions = [
        (name, [spaces[d].coefficients(g.compose(f)) for g in spaces[b].basis])
        for b, d, name, f in maps if spaces[b].dimension and spaces[d].dimension
    ]
    return algebra.module_from_matrices([space.dimension for space in spaces], actions), spaces


def row_detecting_the_terminal_simple(old, algebra, rows, maps, syzygies):
    simple = old.indecomposable_projectives()[4]
    dual = dual_extension_action(algebra, rows, simple, syzygies)
    assert dual.dimension_vector == [2, 10, 20, 20, 8] and dual.hom_dimension_to(dual) == 1
    fourth, represented = representable_row(algebra, rows, maps, 4)
    generators = fourth.hom_basis_to(dual)
    source = fourth.direct_sum([fourth] * len(generators))
    cover = source.zero_map_to(dual)
    for projection, generator in zip(source.direct_sum_projections(), generators, strict=True):
        cover = cover.add(projection.compose(generator))
    assert len(generators) == 8 and cover.is_surjective
    kernel = cover.kernel()
    assert kernel.dimension_vector == [38, 78, 60, 20, 0]
    assert kernel.top().dimension_vector == [0, 0, 0, 20, 0]
    third, _ = representable_row(algebra, rows, maps, 3)
    relations = third.hom_basis_to(kernel)
    assert len(relations) == 20
    # Evaluate the twenty representable relations at the scalar generator of the third row.
    inclusion = cover.kernel_inclusion()
    coefficients = [relation.compose(inclusion).vertex_matrices[3][0] for relation in relations]
    old_source = rows[4].direct_sum([rows[4]] * len(generators))
    old_target = rows[3].direct_sum([rows[3]] * len(relations))
    old_map = old_source.zero_map_to(old_target)
    basis = represented[3].basis
    projections = old_source.direct_sum_projections()
    for values, target in zip(coefficients, old_target.direct_sum_inclusions(), strict=True):
        for i, projection in enumerate(projections):
            cell = rows[4].zero_map_to(rows[3])
            for scalar, component in zip(values[5*i:5*i+5], basis, strict=True):
                if scalar != 0:
                    cell = cell.add(component.scale(scalar))
            old_map = old_map.add(projection.compose(cell).compose(target))
    assert old_map.is_injective
    row = old_map.cokernel()
    top = row.top().dimension_vector
    assert row.dimension_vector == [0, 0, 40, 224, 184] and top == [0, 0, 40, 29, 0]
    return {"dual_dimensions": dual.dimension_vector, "dual_endomorphism_dimension": 1,
            "kernel_dimensions": kernel.dimension_vector, "kernel_top": [0, 0, 0, 20, 0],
            "row_dimensions": row.dimension_vector, "row_top": top,
            "ordinary_embedding_coefficients": [[str(value) for value in part] for part in coefficients]}


def quartic_generator_quotient(field, old, start):
    projectives = old.indecomposable_projectives()
    linear, terminal = projectives[start+1], projectives[start+2]
    relations = linear.direct_sum([linear] + [terminal] * 3)
    projections = relations.direct_sum_projections()

    def arrow(letter, i):
        entry = old.generator(letter + str(i))
        return old.homomorphism_of_projectives_from_matrix([[entry]], [i+2], [i+1])

    first = projections[0].compose(arrow("s", start))
    # z v + d_0(v)/2 in traversal order, for v=e,f,h.
    exterior = [("E", "H", "E", -1, 1), ("F", "H", "F", 1, 1), ("H", "E", "F", -1, 2)]
    for projection, (v, x, y, numerator, denominator) in zip(projections[1:], exterior, strict=True):
        quadratic = arrow(v, start+1).compose(arrow("t", start))
        coefficient = field.element(numerator) / field.element(denominator)
        quadratic = quadratic.add(arrow(y, start+1).compose(arrow(x, start)).scale(coefficient))
        first = first.add(projection.compose(quadratic))
    return first.cokernel()


def ordinary_comparisons(row, rows):
    cover = row.projective_cover()
    lifts = []
    hom = []
    for j, old_row in enumerate(rows):
        target_cover = old_row.projective_cover()
        basis = row.hom_basis_to(old_row)
        hom.append(len(basis))
        for component in basis:
            lift = target_cover.lift_from_projective(cover.compose(component))
            assert lift is not None
            lifts.append((j, cover.morphism_on_kernel(target_cover, lift, component)))
    assert hom == [2, 2, 0, 0, 0] and row.hom_dimension_to(row) == 1
    dimensions, ranks = [], []
    syzygy = row.first_syzygy()
    second_syzygy = syzygy.first_syzygy()
    for target in rows + [row]:
        ext = row.ext1(target)
        old_ext = {j: rows[j].ext1(target) for j in set(j for j, _ in lifts)}
        values = [
            ext.coefficients(omega.compose(alpha))
            for j, omega in lifts for alpha in old_ext[j].basis
        ]
        matrix = sp.Matrix([[sp.Rational(str(value)) for value in part] for part in values])
        dimensions.append(ext.dimension)
        ranks.append(DomainMatrix.from_Matrix(matrix).rank())
        assert syzygy.ext1_dimension(target) == 0 and second_syzygy.ext1_dimension(target) == 0
    return {"row_dimensions": row.dimension_vector, "projective_dimension": row.projective_dimension(4),
            "hom_into_rows": hom,
            "endomorphism_dimension": 1, "ext1_into_rows_and_self": dimensions,
            "covered_ext1_into_rows_and_self": ranks, "ext2_into_rows_and_self": [0] * 6,
            "ext3_into_rows_and_self": [0] * 6}


def quartic_boundary_rows(field, old, rows):
    last = ordinary_comparisons(quartic_generator_quotient(field, old, 2), rows)
    assert last["row_dimensions"] == [0, 0, 1, 4, 3] and last["projective_dimension"] == 2
    assert last["ext1_into_rows_and_self"] == [18, 52, 58, 30, 6, 10]
    assert last["covered_ext1_into_rows_and_self"] == [18, 52, 58, 30, 6, 9]
    core = quartic_generator_quotient(field, old, 1)
    terminal = rows[4]
    extensions = core.ext1(terminal)
    assert extensions.dimension == 2
    sources = terminal.direct_sum([terminal, terminal]).direct_sum_inclusions()
    x, y = extensions.basis
    combined = x.compose(sources[0]).add(y.compose(sources[1]))
    injection = extensions.syzygy_inclusion.push_out_with(combined)[0]
    assert injection.is_injective and injection.cokernel().isomorphic_to(core)
    middle = ordinary_comparisons(injection.range, rows)
    assert middle["row_dimensions"] == [0, 1, 4, 7, 4] and middle["projective_dimension"] == 3
    assert middle["ext1_into_rows_and_self"] == [20, 60, 70, 38, 8, 14]
    assert middle["covered_ext1_into_rows_and_self"] == [20, 60, 70, 38, 8, 13]
    first = quartic_generator_quotient(field, old, 0)
    first_ext = [first.ext1_dimension(row) for row in rows]
    first_ext3 = first.nth_syzygy(2).ext1_dimension(terminal)
    assert first.dimension_vector == [1, 4, 3, 0, 0] and first_ext == [0] * 5 and first_ext3 == 38
    middle["generator_quotient_dimensions"] = core.dimension_vector
    return last, middle, {"dimensions": first.dimension_vector, "ext1_into_rows": first_ext,
                          "ext3_into_terminal_row": first_ext3}


def original_column_transpose(field, old, first_row, columns, dual_complement):
    # Transpose the four pairs of relations of I=J e_0 in the order E,F,H,s.
    projectives = old.indecomposable_projectives()
    domain = projectives[1].direct_sum([projectives[1]] * 2)
    target = projectives[0].direct_sum([projectives[0]] * 8)
    projections = domain.direct_sum_projections()
    inclusions = target.direct_sum_inclusions()
    action = {"E": ((0, 2), (0, 0)), "F": ((0, 0), (2, 0)),
              "H": ((1, 0), (0, -1)), "s": ((0, 0), (0, 0))}
    arrows = {label: old.homomorphism_of_projectives_from_matrix(
        [[old.generator(label + "0")]], [2], [1]) for label in LETTERS}
    differential = domain.zero_map_to(target)
    for block, (label, coefficients) in enumerate(action.items()):
        for i, projection in enumerate(projections):
            for j in range(2):
                inclusion = inclusions[2 * block + j]
                if i == j:
                    differential = differential.add(projection.compose(arrows[label]).compose(inclusion))
                if coefficients[i][j]:
                    entry = arrows["t"].scale(field.element(-coefficients[i][j]))
                    differential = differential.add(projection.compose(entry).compose(inclusion))
    assert differential.is_injective
    transpose = differential.cokernel()
    maps = first_row.hom_basis_to(transpose)
    images = sp.Matrix([[sp.Rational(str(value)) for value in row]
                        for morphism in maps for row in morphism.vertex_matrices[0]])
    reduced, pivots = images.rref()
    assert len(maps) == 3 and pivots == tuple(range(6)) and reduced == sp.eye(6).row_join(sp.zeros(6, 2))
    tau = old.generator("E0") * old.generator("F1") * old.generator("H2") * old.generator("s3")
    quartic = old.homomorphism_of_projectives_from_matrix([[tau]], [5], [1]).cokernel()
    assert quartic.hom_dimension_to(transpose) == 0
    dual_column_homs = [column.hom_dimension_to(transpose) for column in columns]
    assert dual_column_homs == [0] * 5
    dual_column_ext = [column.ext1_dimension(transpose) for column in columns]
    assert dual_column_ext == [0] * 5
    thin = old.module_from_matrices([1, 1, 0, 0, 0], [("t0", [[1]])])
    chosen_top = [0, 0, 0, 0, 0, 0, 1, 0]
    quotient = next(morphism for morphism in transpose.hom_basis_to(thin)
                    if [Fraction(str(row[0])) for row in morphism.vertex_matrices[0]] == chosen_top)
    assert quotient.is_surjective
    kernel = quotient.kernel()
    comparison = {
        "hom_from_dual_kernel": thin.hom_dimension_to(transpose),
        "ext1_from_dual_kernel": thin.ext1_dimension(transpose),
        "hom_from_dual_quotient": kernel.hom_dimension_to(transpose),
        "ext1_from_dual_quotient_to_dual_kernel": kernel.ext1_dimension(thin),
        "hom_from_dual_complement": dual_complement.hom_dimension_to(transpose),
        "ext1_from_dual_complement_to_dual_kernel": dual_complement.ext1_dimension(thin),
        "ext1_from_dual_complement": dual_complement.ext1_dimension(transpose),
        "ext1_to_dual_kernel": transpose.ext1_dimension(thin),
    }
    assert list(comparison.values()) == [0, 0, 1, 0, 0, 0, 0, 0]
    assert transpose.dimension_vector == [8, 38, 70, 60, 20]
    assert transpose.hom_dimension_to(transpose) == 1
    return {"dimension_vector": transpose.dimension_vector, "endomorphism_dimension": 1,
            "presentation_injective": True, "hom_from_R0": len(maps),
            "R0_trace_at_zero": [[int(value) for value in row] for row in reduced.tolist()],
            "hom_from_quartic_Z0": 0, "hom_from_dual_original_columns": dual_column_homs,
            "ext1_from_dual_original_columns": dual_column_ext, "kernel_quotient_at_zero": chosen_top,
            "first_comparison_spaces": comparison}


def two_form_ideal_complement(field, old, rows, left):
    # D X has a bottom generator with relations s-z and ef.
    projectives = old.indecomposable_projectives()
    source = projectives[1].direct_sum(projectives[1:3])
    first, second = source.direct_sum_projections()

    def arrow(label, i):
        return old.homomorphism_of_projectives_from_matrix(
            [[old.generator(label + str(i))]], [i + 2], [i + 1])

    linear = arrow("s", 0).add(arrow("t", 0).scale(field.element(-1)))
    quadratic = arrow("F", 1).compose(arrow("E", 0))
    dual = first.compose(linear).add(second.compose(quadratic)).cokernel()
    assert dual.dimension_vector == [1, 4, 5, 2, 0]
    spaces = [row.hom_basis_with_coefficients_to(dual) for row in rows]
    matrices = []
    for label, multiplication in left.items():
        i = int(label[1])
        entries = [spaces[i+1].coefficients(multiplication.compose(g)) for g in spaces[i].basis]
        matrices.append((label, entries))
    dual_tensor = old.module_from_matrices([space.dimension for space in spaces], matrices)
    assert dual_tensor.dimension_vector == [2, 10, 18, 14, 4]
    bottom = rows[0].hom_dimension_to(dual_tensor)
    assert bottom == 1
    return dual, {"dimension_vector": dual.dimension_vector, "original_tensor": dual_tensor.dimension_vector,
                  "bottom_of_original_tensor_square": bottom}


def dual_ideal_columns(old, rows, left):
    columns = []
    for j in range(5):
        dims = [row.dimension_vector[j] for row in rows]
        actions = [(label, list(map(list, zip(*f.vertex_matrices[j])))) for label, f in left.items()
                   if dims[int(label[1])] and dims[int(label[1])+1]]
        columns.append(old.module_from_matrices(dims, actions))
    return columns


def dual_column_arrow(rows, right, columns, j, label):
    parts = []
    for i, row in enumerate(rows):
        n, m = row.dimension_vector[j:j+2]
        if n and m:
            parts.append(list(map(list, zip(*right[i][label]))))
        else:
            parts.append([[0] * max(1, n) for _ in range(max(1, m))])
    return columns[j+1].homomorphism_to(columns[j], parts)


def ordinary_row_tensor_with_ideal(old, rows, right, columns, input_row):
    spaces = [input_row.hom_basis_with_coefficients_to(column) for column in columns]
    dims = [space.dimension for space in spaces]
    actions = []
    for j in range(4):
        if not dims[j] or not dims[j+1]:
            continue
        for letter in LETTERS:
            label = letter + str(j)
            backward = dual_column_arrow(rows, right, columns, j, label)
            pullback = [spaces[j].coefficients(g.compose(backward)) for g in spaces[j+1].basis]
            actions.append((label, list(map(list, zip(*pullback)))))
    return old.module_from_matrices(dims, actions)


def third_tensor_columns(field, old, rows, right, left):
    # Tensor the explicit projective presentation of the quartic row with the old ideal.
    source = rows[3].direct_sum([rows[3]] + [rows[4]] * 3)
    projections = source.direct_sum_projections()
    differential = projections[0].compose(left["s2"])
    exterior = [("E", "H", "E", -1, 1), ("F", "H", "F", 1, 1), ("H", "E", "F", -1, 2)]
    for projection, (v, x, y, numerator, denominator) in zip(projections[1:], exterior, strict=True):
        quadratic = left[v+"3"].compose(left["t2"])
        coefficient = field.element(numerator) / field.element(denominator)
        quadratic = quadratic.add(left[y+"3"].compose(left[x+"2"]).scale(coefficient))
        differential = differential.add(projection.compose(quadratic))
    first_row = differential.cokernel()
    assert first_row.dimension_vector == [0, 2, 10, 14, 6]

    columns = dual_ideal_columns(old, rows, left)
    square = [[row.hom_dimension_to(column) for column in columns] for row in rows]
    square_tor = [[row.ext1_dimension(column) for column in columns] for row in rows]
    cartan = sp.Matrix([projective.dimension_vector for projective in old.indecomposable_projectives()])
    ideal = sp.Matrix(ROW_VECTORS)
    assert sp.Matrix(square) == ideal * cartan.inv() * ideal
    assert not any(any(row) for row in square_tor)
    second_row = ordinary_row_tensor_with_ideal(old, rows, right, columns, first_row)
    dims = second_row.dimension_vector
    assert dims == [4, 24, 48, 40, 12]
    ordinary = [second_row.hom_dimension_to(column) for column in columns]
    tor1 = [second_row.ext1_dimension(column) for column in columns]
    assert ordinary == [20, 86, 130, 86, 22] and tor1 == [4, 22, 34, 22, 6]
    dual_complement, complement_record = two_form_ideal_complement(field, old, rows, left)
    return {"first_row": first_row.dimension_vector, "second_row": dims,
            "ordinary_tensor_into_old_columns": ordinary, "first_tor_into_old_columns": tor1,
            "original_ideal_tensor_square": square, "original_ideal_square_first_tor": square_tor,
            "original_column_transpose": original_column_transpose(field, old, rows[0], columns, dual_complement),
            "two_form_ideal_complement": complement_record}


def volume_extension_comparisons(path):
    """Compute the extensions of the volume-class module and two successive old row tensors."""
    raw = path.read_bytes()
    field = qpa.Field.rational()
    old, rows, right, left = old_rows(field, json.loads(raw))
    projectives = old.indecomposable_projectives()

    def projective_word(vertex, letters):
        value = old.homomorphism_of_projectives_from_matrix(
            [[old.generator(letters[0] + str(vertex))]], [vertex + 2], [vertex + 1])
        for i, letter in enumerate(letters[1:], vertex + 1):
            arrow = old.homomorphism_of_projectives_from_matrix(
                [[old.generator(letter + str(i))]], [i + 2], [i + 1])
            value = arrow.compose(value)
        return value

    def quotient(generators, relations, entries):
        target = qpa.MatrixModule.direct_sum([projectives[i] for i in generators])
        source = qpa.MatrixModule.direct_sum([projectives[i] for i in relations])
        inclusions = target.direct_sum_inclusions()
        projections = source.direct_sum_projections()
        first = source.zero_map_to(target)
        for relation, generator, letters, coefficient in entries:
            word = projective_word(generators[generator], letters)
            part = projections[relation].compose(word).compose(inclusions[generator])
            first = first.add(part.scale(field.element(coefficient)))
        return first.cokernel()

    def reflected_dual(module):
        # D followed by vertex reflection and s -> 2t-s restores the same right algebra.
        matrices = {label: matrix for (_, _, label), matrix in
                    zip(old.quiver.arrows, module.arrow_matrices, strict=True)}
        dims = module.dimension_vector
        actions = []
        for i in range(4):
            j = 3 - i
            if dims[j] and dims[j + 1]:
                for letter in LETTERS:
                    value = matrices[letter + str(j)]
                    if letter == "s":
                        value = [[field.element(2) * t - s for t, s in zip(trow, srow, strict=True)]
                                 for trow, srow in zip(matrices["t" + str(j)], value, strict=True)]
                    actions.append((letter + str(i), list(map(list, zip(*value)))))
        return old.module_from_matrices(dims[::-1], actions)

    def extensions(module, targets):
        syzygy = module
        betti = []
        groups = [[module.hom_dimension_to(target) for target in targets]]
        while not syzygy.is_zero:
            betti.append(syzygy.top().dimension_vector)
            groups.append([syzygy.ext1_dimension(target) for target in targets])
            syzygy = syzygy.first_syzygy()
        assert not any(groups[-1])
        return {"dimensions": module.dimension_vector, "projectives": betti, "hom_and_ext": groups[:-1]}

    point = projective_word(0, "s").cokernel()
    receiver = quotient([0, 2], [1, 3, 4, 4, 4], [
        (0, 0, "s", 1), (1, 0, "EFH", -1), (1, 1, "s", 1),
        (2, 1, "tE", 1), (3, 1, "tF", 1), (4, 1, "tH", 1),
    ])
    truncated = quotient([2], [3, 4, 4, 4], [
        (0, 0, "s", 1), (1, 0, "tE", 1), (2, 0, "tF", 1), (3, 0, "tH", 1),
    ])
    targets = [receiver, point, truncated] + rows
    modules = {"U": receiver, "F": point, "D": truncated}
    ordinary = {name: extensions(module, targets) for name, module in modules.items()}
    assert receiver.dimension_vector == [1, 4, 7, 8, 4]
    factoring = [len(receiver.hom_factoring_through_projectives_to(target)) for target in rows]
    assert factoring == [2, 2, 0, 0, 0]
    assert ordinary["U"]["hom_and_ext"] == [
        [1, 0, 1, 2, 2, 0, 0, 0], [10, 0, 10, 18, 52, 58, 30, 6],
        [0, 0, 1, 0, 0, 0, 0, 0], [0, 1, 1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0, 0, 0],
    ]

    def central_quotient(i):
        return projective_word(i, "s").add(projective_word(i, "t").scale(field.element(-1))).cokernel()

    generic_point = central_quotient(0)
    syzygy_three, syzygy_two = central_quotient(1), central_quotient(2)
    entries = [(i, i, letter, coefficient) for i in range(4)
               for letter, coefficient in (("s", 1), ("t", -1))]
    entries.extend((4, i, word, 1) for i, word in enumerate(("EFH", "EFt", "EHt", "FHt")))
    quotient_of_points = quotient([0] * 4, [1] * 4 + [3], entries)
    assert quotient_of_points.dimension_vector == [4, 16, 24, 15, 0]

    source_parts = [receiver, syzygy_three, syzygy_two, projectives[4], quotient_of_points]
    multiplicities = [1, 2, 1, 13, 6]
    parts = {name: extensions(module, [receiver] + rows) for name, module in
             zip(("U", "O3", "O2", "P0", "K"), source_parts, strict=True)}
    assert all(not any(group) for part in parts.values() for group in part["hom_and_ext"][2:])
    assert parts["K"]["hom_and_ext"][0] == [0] * 6
    assert parts["K"]["hom_and_ext"][1] == [4, 12, 20, 10, 2, 0]
    assert all(not any(group) for group in extensions(generic_point, [receiver] + rows)["hom_and_ext"])

    edge = quotient([3], [4] * 4, [(0, 0, "E", 1), (1, 0, "F", 1), (2, 0, "t", 1),
                                     (3, 0, "s", 1), (3, 0, "H", -1)])
    assert edge.ext1_dimension(edge) == 4
    assert [edge.hom_dimension_to(target) for target in rows] == [0] * 5
    syzygy_one = central_quotient(3)
    evaluations = syzygy_one.hom_basis_to(rows[3])
    assert len(evaluations) == 2
    bottom = sp.Matrix.hstack(*[sp.Matrix([[sp.Rational(str(a)) for a in row]
                                           for row in f.vertex_matrices[4]]) for f in evaluations])
    assert bottom.rank() == 4
    columns = dual_ideal_columns(old, rows, left)
    dual_parts = [reflected_dual(module) for module in source_parts]
    row_tensors = []
    row = edge
    for depth in range(3):
        on_ideal = extensions(row, columns)["hom_and_ext"]
        on_parts = extensions(row, dual_parts)["hom_and_ext"]
        on_source = [sum(a * b for a, b in zip(group, multiplicities, strict=True)) for group in on_parts]
        row_tensors.append({"row": row.dimension_vector, "original_columns": on_ideal,
                            "source_summands": on_parts, "source_total": on_source})
        if depth < 2:
            assert all(not any(group) for group in on_ideal[1:])
            row = ordinary_row_tensor_with_ideal(old, rows, right, columns, row)
    assert [record["row"] for record in row_tensors] == [
        [0, 0, 0, 1, 1], [0, 0, 2, 4, 2], [0, 4, 12, 12, 4]]
    assert row_tensors[0]["source_total"] == [2, 0]
    assert row_tensors[1]["source_total"] == [9, 2, 1]
    assert [group[-1] for group in row_tensors[2]["source_summands"]] == [0, 4, 0, 0]

    assert row_tensors[2]["original_columns"] == [[8, 32, 48, 32, 8]] + [[0] * 5] * 3
    assert [group[0] for group in row_tensors[2]["source_summands"]] == [8, 0, 0, 0]
    # Tensor all maps from O1 to the three possible receiving modules with B J^2.
    dual_one = reflected_dual(syzygy_one)
    at_one = row.hom_basis_with_coefficients_to(dual_one)
    graph_ranks = {}
    for name, module in (("U", receiver), ("O3", syzygy_three), ("O2", syzygy_two)):
        dual = reflected_dual(module)
        at_module = row.hom_basis_with_coefficients_to(dual)
        induced = []
        for morphism in syzygy_one.hom_basis_to(module):
            matrices = [list(map(list, zip(*matrix))) for matrix in morphism.vertex_matrices[::-1]]
            dual_map = dual.homomorphism_to(dual_one, matrices)
            images = [at_one.coefficients(g.compose(dual_map)) for g in at_module.basis]
            induced.append(sp.Matrix([[sp.Rational(str(a)) for a in values] for values in images]))
        graph_ranks[name] = {"target_dimension": at_module.dimension,
                             "individual_ranks": [int(matrix.rank()) for matrix in induced],
                             "joint_image_dimension": int(sp.Matrix.hstack(*induced).rank())}
        if name == "O3":
            assert sp.Matrix.hstack(induced[0], induced[1]).rank() == 3
    assert [v["joint_image_dimension"] for v in graph_ranks.values()] == [4, 3, 4]
    assert graph_ranks["U"]["individual_ranks"] == [0, 0, 0, 4]
    assert graph_ranks["O2"]["individual_ranks"] == [4]
    # The coefficient 1/2 avoids every integral sl2 weight.
    half_edge = old.module_from_matrices([0, 0, 0, 1, 1], [("H3", [[1]]), ("s3", [[Fraction(1, 2)]])])
    half_rows = []
    alternate = half_edge
    dual_point = reflected_dual(point)
    for depth in range(4):
        values = extensions(alternate, [dual_parts[0], dual_point])["hom_and_ext"]
        half_rows.append({"row": alternate.dimension_vector, "receiver_and_scalar_point": values})
        if depth == 1:
            assert alternate.ext1_dimension(alternate) == 7 and alternate.hom_dimension_to(half_edge) == 0
            half_rows[-1]["first_self_extensions"] = 7
            half_rows[-1]["hom_into_edge"] = 0
        if depth < 3:
            assert all(alternate.ext1_dimension(column) == 0 for column in columns)
            alternate = ordinary_row_tensor_with_ideal(old, rows, right, columns, alternate)
    assert [record["row"] for record in half_rows] == [
        [0, 0, 0, 1, 1], [0, 0, 2, 4, 2], [0, 4, 12, 12, 4], [8, 32, 48, 32, 8]]
    assert [[group[0] for group in r["receiver_and_scalar_point"]] for r in half_rows] == [
        [0, 0], [2, 0, 0], [8, 0, 0, 0], [10, 10, 0, 0, 0]]
    assert all(group[1] == 0 for r in half_rows for group in r["receiver_and_scalar_point"])

    upper_matrices = {label: sp.Matrix([[sp.Rational(str(a)) for a in row] for row in matrix])
                      for (_, _, label), matrix in zip(old.quiver.arrows, alternate.arrow_matrices, strict=True)}
    r_at_one = upper_matrices["s1"] - 2 * upper_matrices["t1"]
    bottom_quotient = sp.Matrix.hstack(*r_at_one.nullspace())
    bottom_words = ("Et", "Ft", "Ht", "EF", "EH", "FH")
    bottom_actions = [upper_matrices[word[0] + "0"] * upper_matrices[word[1] + "1"] * bottom_quotient
                      for word in bottom_words]
    assert bottom_quotient.cols == 24
    assert sp.Matrix.vstack(*bottom_actions[:3]).to_DM().rank() == 14
    assert sp.Matrix.vstack(*bottom_actions).to_DM().rank() == 18
    # Replacing xz by xz-d0(x)/2 in the left bottom relations gives a map into I3.
    # The reflected cubic relation is unchanged. Reverse the exterior quadratic words.
    shifted_bottom = [(2, 1, "tE", 1), (2, 1, "EH", 1),
                      (3, 1, "tF", 1), (3, 1, "FH", -1),
                      (4, 1, "tH", 2), (4, 1, "EF", -1)]
    shifted_receiver = quotient([0, 2], [1, 3, 4, 4, 4],
                                [(0, 0, "s", 1), (1, 0, "EFH", -1), (1, 1, "s", 1)] + shifted_bottom)
    shifted_quotient = quotient([2], [3, 4, 4, 4],
                                [(0, 0, "s", 1)] + [(i-1, 0, word, a) for i, _, word, a in shifted_bottom])
    old_second = projective_word(2, "s").cokernel()
    proj_to_quotient = old_second.hom_basis_to(shifted_quotient)[0]
    proj_from_receiver = shifted_receiver.hom_basis_to(shifted_quotient)[0]
    assert proj_to_quotient.is_surjective and proj_from_receiver.is_surjective
    shifted_groups = extensions(shifted_receiver, [shifted_receiver] + rows)["hom_and_ext"]
    assert shifted_groups == [[1, 2, 2, 0, 0, 0], [10, 18, 52, 58, 30, 6]] + [[0] * 6] * 3
    assert not any(shifted_receiver.hom_factoring_through_projectives_to(r) for r in rows)

    def rational_matrix(values):
        return sp.Matrix([[sp.Rational(str(a)) for a in row] for row in values])

    quotient_at_four = rational_matrix(proj_to_quotient.vertex_matrices[4])
    relations_at_four = sp.Matrix.hstack(*quotient_at_four.T.nullspace()).T
    assert relations_at_four.shape == (3, 6)
    into_column = shifted_quotient.hom_basis_to(rows[1])
    assert len(into_column) == 2
    column_cover = rows[1].projective_cover()
    lifts = old_second.hom_basis_to(column_cover.source)
    old_maps = old_second.hom_basis_with_coefficients_to(rows[1])
    lift_coordinates = rational_matrix([old_maps.coefficients(f.compose(column_cover)) for f in lifts])
    assert lift_coordinates.shape == (10, 10) and lift_coordinates.rank() == 10
    column_maps = []
    for f in into_column:
        vector = rational_matrix([old_maps.coefficients(proj_to_quotient.compose(f))])
        coefficients = vector * lift_coordinates.inv()
        lifted = sum((a * rational_matrix(h.vertex_matrices[4]) for a, h in zip(coefficients, lifts)),
                     start=sp.zeros(6, column_cover.source.dimension_vector[4]))
        assert f.is_injective and (relations_at_four * lifted).rank() == 3
        column_maps.append({"cover_lift_coefficients": [str(a) for a in coefficients],
                            "bottom_relation_rank": 3, "module_image": f.source.dimension_vector})

    first = proj_from_receiver.compose(into_column[0])
    cover = shifted_receiver.projective_cover()
    projective_lift = column_cover.lift_from_projective(cover.compose(first))
    omega = cover.morphism_on_kernel(column_cover, projective_lift, first)
    pullback_dimensions = []
    for target in rows + [shifted_receiver]:
        original = rows[1].ext1(target)
        receiving = shifted_receiver.ext1(target)
        images = [receiving.coefficients(omega.compose(f)) for f in original.basis]
        pullback_dimensions.append(int(rational_matrix(images).rank()))
    assert pullback_dimensions == [18, 52, 58, 30, 6, 9]
    shifted_plane = sp.Matrix.vstack(bottom_actions[0] - bottom_actions[4],
                                     bottom_actions[1] + bottom_actions[5],
                                     bottom_actions[2] + bottom_actions[3]/2)
    assert shifted_plane.to_DM().rank() == 6
    shifted_record = {"reflected_hom_and_extensions_into_self_and_original_rows": shifted_groups,
                      "column_at_three_maps": column_maps,
                      "first_map_pullbacks_in_reflected_row_order_then_self": pullback_dimensions,
                      "half_weight_third_row_bottom_rank": 6}

    # Universal bottom graph in reflected word order. Express its projective lifting
    # obstruction times each displacement from the displayed point in the incidence ideal.
    syzygy_words = {label: rational_matrix(raw) for (_, _, label), raw in
                    zip(old.quiver.arrows, old_second.arrow_matrices, strict=True)}
    words_at_four = sp.Matrix.vstack(*[syzygy_words[word[0] + "2"] * syzygy_words[word[1] + "3"]
                                      for word in ("EF", "EH", "FH", "tE", "tF", "tH")])
    assert words_at_four.det() != 0
    tilt = sp.Matrix(3, 3, sp.symbols("a1:10"))
    special = (0, -1, 0, 0, 0, 1, sp.Rational(1, 2), 0, 0)
    lifting_identities = []
    for j, expected in enumerate((1036, 330, 110)):
        target_cover = rows[j].projective_cover()
        lift_basis = old_second.hom_basis_to(target_cover.source)
        assert len(lift_basis) == old_second.hom_dimension_to(rows[j])
        parameters = sp.symbols("x1:" + str(1 + len(lift_basis)))
        variables = parameters + tuple(tilt)

        def bottom_equations(maps):
            matrices = [words_at_four * rational_matrix(f.vertex_matrices[4]) for f in maps]
            total = sum((x * m for x, m in zip(parameters, matrices, strict=True)),
                        start=sp.zeros(*matrices[0].shape))
            equations = total[3:, :] - tilt * total[:3, :]
            return [sp.Poly(x, *variables).as_dict() for x in equations if x != 0]

        def times_parameter(polynomial, i):
            position = len(parameters) + i
            return {monomial[:position] + (monomial[position] + 1,) + monomial[position + 1:]: a
                    for monomial, a in polynomial.items()}

        incidence = bottom_equations([f.compose(target_cover) for f in lift_basis])
        obstruction = bottom_equations(lift_basis)
        generators, products = [], []
        for equation in incidence:
            generators.append(equation)
            linear = [times_parameter(equation, i) for i in range(9)]
            generators.extend(linear)
            if j == 0:
                generators.extend(times_parameter(linear[i], k) for i in range(9) for k in range(i, 9))
        for equation in obstruction:
            for i, value in enumerate(special):
                product = times_parameter(equation, i)
                for monomial, a in equation.items():
                    product[monomial] = product.get(monomial, 0) - value * a
                products.append(product)
        indices = {m: n for n, m in enumerate(sorted({m for p in generators + products for m in p}))}

        def coefficient_matrix(polynomials):
            entries = {i: {indices[m]: sp.QQ.convert(a) for m, a in p.items() if a}
                       for i, p in enumerate(polynomials)}
            return DomainMatrix.from_dod(entries, (len(polynomials), len(indices)), sp.QQ)

        system = coefficient_matrix(generators)
        augmented = system.vstack(coefficient_matrix(products))
        assert system.rank() == augmented.rank() == expected
        lifting_identities.append({"right_row": j, "generating_matrix": list(system.shape),
                                   "augmented_matrix": list(augmented.shape), "common_rank": expected})
    assert all(old_second.hom_dimension_to(r) == 0 for r in rows[3:])
    shifted_record["universal_bottom_graph_lifting_identities"] = lifting_identities

    terminal = {}
    for i in (3, 4):
        matrices = {letter: sp.Matrix([[sp.Rational(str(a)) for a in row]
                                       for row in right[i][letter + "3"]]) for letter in LETTERS}
        r = matrices["s"] - 2 * matrices["t"]
        kill_image = sp.Matrix.hstack(*r.nullspace())
        tested = sp.Matrix.hstack(*[matrix * kill_image for matrix in matrices.values()])
        assert tested.rank() == rows[i].dimension_vector[3]
        terminal[str(i)] = {"rank_of_r": int(r.rank()), "joint_rank_modulo_its_image": int(tested.rank())}
    cartan = sp.Matrix([p.dimension_vector for p in projectives])
    action = sp.Matrix(ROW_VECTORS) * cartan.inv()
    u = sp.Matrix(receiver.dimension_vector[::-1])
    m = sum((n * sp.Matrix(module.dimension_vector[::-1])
             for n, module in zip(multiplicities, source_parts, strict=True)), start=sp.zeros(5, 1))
    v = sp.Matrix([1, 4, 6, 4, 1])
    b = sp.Matrix(edge.dimension_vector)
    assert m == action * u + 25 * v and action * v == sp.zeros(5, 1)
    assert (b.T * cartan.inv() * u)[0] == (b.T * cartan.inv() * v)[0] == 0
    b2 = sp.Matrix(row_tensors[2]["row"])
    assert (b2.T * cartan.inv() * action * u)[0] == (b2.T * cartan.inv() * v)[0] == 0
    y = sp.symbols("y")
    orbit = sp.Matrix.hstack(*[action**i * u for i in range(5)])
    moments = b.T * cartan.inv() * orbit
    old_determinant = 1 + sum((-1)**i * moments[i] * y**(i+1) for i in range(5))
    assert orbit.rank() == 4 and old_determinant == 1 - 2*y**2 + 8*y**3
    assert sp.Poly(old_determinant, y, domain=sp.QQ).is_irreducible
    return {"date": datetime.now().astimezone().isoformat(timespec="seconds"), "agent": "Codex /root",
            "field": "Q", "qpa_rust": version("qpa-rust"), "sympy": sp.__version__,
            "python": platform.python_version(), "presentation_sha256": sha256(raw).hexdigest(),
            "half_differential_bottom_relations": shifted_record,
            "half_weight_rows": half_rows, "last_edge_of_original_rows": terminal,
            "half_weight_third_row_bottom_quotient": {"dimension": 24, "words": list(bottom_words),
                                                       "first_three_rank": 14, "all_six_rank": 18},
            "receiver_maps_through_projectives_into_reflected_rows": factoring,
            "old_updated_determinant": str(old_determinant), "cartan_orbit_rank_of_receiver": int(orbit.rank()),
            "hom_from_edge_to_ideal_rows": [0] * 5, "O1_evaluations_into_I1_bottom_rank": int(bottom.rank()),
            "images_of_O1_maps_after_tensor_with_B_J_squared": graph_ranks,
            "extension_targets_in_reflection": ["U", "F", "D", "R0", "R1", "R2", "R3", "R4"],
            "reflected_modules": ordinary, "reflected_source_summands_into_U_and_rows": parts,
            "source_multiplicities_U_O3_O2_P0_K": multiplicities, "source_in_left_order": list(map(int, m)),
            "right_row_tensors": row_tensors, "first_self_extensions_of_edge_row": 4}


def quartic_receiver_comparisons(path):
    """Measure the first field and the bottom projection of the second kernel."""
    source_bytes = path.read_bytes()
    field = qpa.Field.rational()
    old, rows, _, left = old_rows(field, json.loads(source_bytes))

    def word(start, letters):
        value = old.generator(str(start))
        for i, letter in enumerate(letters, start):
            value = value * old.generator(letter + str(i))
        return value

    def twice(value):
        return value.scale_left(field.element(2))

    projectives = old.indecomposable_projectives()
    path_basis = {
        tuple(value.external_representation[0][0]): value.leading_monomial.walk
        for value in old.canonical_basis()
    }
    arrow_maps = {
        letter + str(i): old.homomorphism_of_projectives_from_matrix(
            [[old.generator(letter + str(i))]], [i + 2], [i + 1])
        for i in range(4) for letter in LETTERS
    }

    def relation_row(generator_entries, generator_vertices):
        generators = qpa.MatrixModule.direct_sum([projectives[i - 1] for i in generator_vertices])
        relation_count = len(generator_entries[0])
        relations = qpa.MatrixModule.direct_sum([projectives[4]] * relation_count)
        inclusions = generators.direct_sum_inclusions()
        projections = relations.direct_sum_projections()
        relation = relations.zero_map_to(generators)
        for inclusion, entries in zip(inclusions, generator_entries, strict=True):
            for projection, element in zip(projections, entries, strict=True):
                for term, coefficient in element.external_representation:
                    component = projection
                    for arrow in reversed(path_basis[tuple(term)]):
                        component = component.compose(arrow_maps[str(arrow)])
                    relation = relation.add(component.compose(inclusion).scale(coefficient))
        assert relation.is_injective
        return relation.cokernel()

    terminal_quotient = old.homomorphism_of_projectives_from_matrix(
        [[word(0, "EFHs")]], [5], [1]
    ).cokernel()
    extensions = [row.ext1(terminal_quotient) for row in rows]
    original_homs = [row.hom_dimension_to(terminal_quotient) for row in rows]
    dimensions = [space.dimension for space in extensions]
    assert terminal_quotient.dimension_vector == [1, 5, 10, 10, 4]
    assert original_homs == [0, 0, 0, 0, 0] and dimensions == [6, 28, 50, 40, 12]

    # Pull back Ext along the left action on J. The result is a right Γ-module.
    covers = [row.projective_cover() for row in rows]
    actions = []
    for i in range(4):
        for letter in LETTERS:
            label = letter + str(i)
            arrow = left[label]
            lift = covers[i].lift_from_projective(covers[i + 1].compose(arrow))
            assert lift is not None
            kernel_map = covers[i + 1].morphism_on_kernel(covers[i], lift, arrow)
            assert kernel_map is not None
            matrix = [extensions[i + 1].coefficients(kernel_map.compose(cocycle))
                      for cocycle in extensions[i].basis]
            actions.append((label, matrix))
    extension_module = old.module_from_matrices(dimensions, actions)

    shifted_s = old.generator("s3") - twice(old.generator("t3"))
    original = [
        [(word(0, "EFt") - word(0, "EFH")) * shifted_s,
         twice(word(0, "FHt")) * shifted_s],
        [-twice(word(0, "EHt")) * shifted_s,
         (-word(0, "EFt") - word(0, "EFH")) * shifted_s],
    ]
    volume = [[old.zero(), word(0, "EFHt")]]
    root_row = relation_row(original, [1, 1])
    assert root_row.isomorphic_to(rows[0])
    quartic_row = relation_row(original + volume, [1, 1, 1])
    original_rank = 2 * dimensions[0] - root_row.hom_dimension_to(extension_module)
    quartic_rank = 3 * dimensions[0] - quartic_row.hom_dimension_to(extension_module)
    original_evaluations = [
        root_row.hom_dimension_to(extension_module)
        - relation_row([remaining_generator], [1]).hom_dimension_to(extension_module)
        for remaining_generator in original
    ]
    quartic_first = [quartic_row.hom_dimension_to(terminal_quotient),
                     quartic_row.ext1_dimension(terminal_quotient)]
    assert (original_rank, quartic_rank, quartic_first, original_evaluations) == (8, 14, [0, 5], [4, 4])

    # A terminal kernel deletes the second original quartic relation.
    terminal_row = relation_row([[entries[0]] for entries in original], [1, 1])
    terminal_first = [terminal_row.hom_dimension_to(terminal_quotient),
                      terminal_row.ext1_dimension(terminal_quotient)]
    terminal_second_hom = terminal_row.hom_dimension_to(extension_module)
    projections = terminal_row.hom_basis_to(rows[0])
    assert len(projections) == 1 and projections[0].is_surjective
    projection = projections[0]
    terminal_cover = terminal_row.projective_cover()
    projection_lift = covers[0].lift_from_projective(terminal_cover.compose(projection))
    terminal_kernel_map = terminal_cover.morphism_on_kernel(covers[0], projection_lift, projection)
    terminal_ext = terminal_row.ext1(terminal_quotient)
    terminal_pullback = [terminal_ext.coefficients(terminal_kernel_map.compose(cocycle))
                         for cocycle in extensions[0].basis]
    spaces = qpa.PathAlgebra(field, qpa.Quiver(["v"], []))
    bottom = spaces.module_from_matrices([rows[0].dimension_vector[0]], [])
    coefficient = spaces.module_from_matrices([dimensions[0]], [])
    terminal_field_dual = spaces.module_from_matrices([terminal_ext.dimension], [])
    pullback = coefficient.homomorphism_to(terminal_field_dual, [terminal_pullback])
    evaluations = rows[0].hom_basis_to(extension_module)
    combined_target = qpa.MatrixModule.direct_sum([terminal_field_dual] * len(evaluations))
    combined = bottom.zero_map_to(combined_target)
    for evaluation, inclusion in zip(evaluations, combined_target.direct_sum_inclusions(), strict=True):
        at_zero = bottom.homomorphism_to(coefficient, [evaluation.vertex_matrices[0]])
        combined = combined.add(at_zero.compose(pullback).compose(inclusion))
    annihilator = combined.kernel_inclusion()
    assert (terminal_first, terminal_second_hom, pullback.image_module().dimension,
            annihilator.source.dimension) == ([0, 2], 4, 2, 1)

    # The linear receiver prevents the graph over I from splitting.
    linear_receiver = arrow_maps["s0"].add(arrow_maps["t0"].scale(field.element(-2))).cokernel()
    hom_spaces = [row.hom_basis_with_coefficients_to(linear_receiver) for row in rows]
    hom_dimensions = [space.dimension for space in hom_spaces]
    hom_actions = []
    for i in range(4):
        for letter in LETTERS:
            label = letter + str(i)
            entries = [hom_spaces[i + 1].coefficients(left[label].compose(f))
                       for f in hom_spaces[i].basis]
            hom_actions.append((label, entries))
    hom_module = old.module_from_matrices(hom_dimensions, hom_actions)
    linear_first = [terminal_row.hom_dimension_to(linear_receiver),
                    terminal_row.ext1_dimension(linear_receiver)]
    linear_second = root_row.hom_dimension_to(hom_module)
    assert (hom_dimensions, linear_first, linear_second) == ([2, 8, 12, 8, 2], [2, 1], 3)

    # The labels record the three mathematically selected pencils at parameter one.
    pencils = {
        "invertible_first_cubic": [
            -word(1, "EFt") - word(1, "EFH") + word(1, "EFs") + word(1, "Hts"),
            word(1, "EHt") + word(1, "Fts"),
        ],
        "common_z_in_s_coefficients": [
            word(1, "EFH") + word(1, "Fts"), word(1, "Ets"),
        ],
        "common_final_s": [
            word(1, "Fts"), word(1, "Hts") + word(1, "HEs"),
        ],
    }
    cases = {}
    for name, cubics in pencils.items():
        without_volume = relation_row(original + [cubics], [1, 1, 2])
        full = relation_row(original + volume + [cubics], [1, 1, 1, 2])
        first = [full.hom_dimension_to(terminal_quotient),
                 full.ext1_dimension(terminal_quotient)]
        cubic_rank = 2 * dimensions[0] + dimensions[1] - without_volume.hom_dimension_to(extension_module)
        full_rank = 3 * dimensions[0] + dimensions[1] - full.hom_dimension_to(extension_module)
        bottom_projection = dimensions[0] - (full_rank - cubic_rank)
        second_kernel = dimensions[0] + dimensions[1] - (full_rank - original_rank)
        assert (first, cubic_rank, full_rank, bottom_projection, second_kernel) == ([0, 0], 24, 24, 6, 18)
        cases[name] = {
            "first_hom_and_ext1": first, "rank_with_cubics": cubic_rank,
            "rank_with_cubics_and_volume": full_rank, "bottom_projection": bottom_projection,
            "second_kernel": second_kernel,
        }

    return {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"), "agent": "Codex /root",
        "field": "Q", "parameter": 1, "receiver_dual": "e0 Gamma/(efhs)e4",
        "versions": {"python": platform.python_version(), "qpa-rust": version("qpa-rust")},
        "presentation_sha256": sha256(source_bytes).hexdigest(),
        "script_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "receiver_dual_dimensions": terminal_quotient.dimension_vector, "row_homs": original_homs,
        "row_ext1": dimensions, "original_rank": original_rank,
        "original_and_volume_rank": quartic_rank, "quartic_row_first_hom_and_ext1": quartic_first,
        "evaluation_rank_on_each_original_generator": original_evaluations,
        "terminal_kernel_row": {
            "dimensions": terminal_row.dimension_vector, "first_hom_and_ext1": terminal_first,
            "hom_into_extension_module": terminal_second_hom,
            "bottom_product_annihilator": [str(x) for x in annihilator.vertex_matrices[0][0]],
            "bottom_product_annihilator_dimension": annihilator.source.dimension,
        },
        "linear_receiver": {
            "relation": "s-2z", "dimensions": linear_receiver.dimension_vector,
            "original_homs": hom_dimensions, "first_hom_and_ext1": linear_first,
            "original_bottom_at_second_ordinary_tensor": linear_second,
        },
        "cubic_pencils": cases,
    }


def scalar_edge(old, i, scalar):
    dims = [int(j in (i, i+1)) for j in range(5)]
    return old.module_from_matrices(dims, [(letter+str(i), [[entry]])
                                          for letter, entry in (("t", 1), ("H", 1), ("s", scalar))])


def matrix_edge(old, i, scalar, transpose=False):
    matrices = {"s": [[scalar, 0], [0, scalar]], "t": [[1, 0], [0, 1]],
                "E": [[0, 2], [0, 0]], "F": [[0, 0], [2, 0]], "H": [[1, 0], [0, -1]]}
    dims = [2*int(j in (i, i+1)) for j in range(5)]
    arrows = [(letter+str(i), list(map(list, zip(*matrix))) if transpose else matrix)
              for letter, matrix in matrices.items()]
    return old.module_from_matrices(dims, arrows)


def glued_row(field, quotient, factors, coordinates, target):
    spaces = [quotient.ext1(factor) for factor in factors]
    inclusion = spaces[0].syzygy_inclusion
    kernel = qpa.MatrixModule.direct_sum(factors)
    relation = inclusion.source.zero_map_to(kernel)
    ext_target = quotient.ext1(target)
    connecting_rows = []
    for space, entries, factor, summand in zip(
            spaces, coordinates, factors, kernel.direct_sum_inclusions(), strict=True):
        assert len(entries) <= space.dimension
        component = inclusion.source.zero_map_to(factor)
        for basis_map, entry in zip(space.basis, entries):
            component = component.add(basis_map.scale(field.element(entry)))
        relation = relation.add(component.compose(summand))
        for phi in factor.hom_basis_to(target):
            connecting_rows.append([sp.Rational(str(x))
                                    for x in ext_target.coefficients(component.compose(phi))])
    row = inclusion.push_out_with(relation)[0].range
    matrix = sp.Matrix(connecting_rows)
    assert matrix.rows == matrix.cols == ext_target.dimension
    assert row.hom_dimension_to(target) == row.ext1_dimension(target) == 0
    return row, {"dimensions": row.dimension_vector,
                 "factor_ext_dimensions": [space.dimension for space in spaces],
                 "coefficients": coordinates, "connecting_size": matrix.rows,
                 "connecting_determinant": str(matrix.det())}


def tor_row(old, columns, backward, row):
    # Duals of Ext¹(row,D(J e_j)); an arrow acts by pushout in the second variable.
    spaces = [row.ext1(column) for column in columns]
    actions = []
    for (j, label), arrow in backward.items():
        if spaces[j].dimension and spaces[j+1].dimension:
            coordinates = [spaces[j].coefficients(f.compose(arrow)) for f in spaces[j+1].basis]
            actions.append((label, list(map(list, zip(*coordinates)))))
    return old.module_from_matrices([space.dimension for space in spaces], actions)


def column_extensions_into_edge(old, columns, backward, target):
    # Dualizing the left argument identifies RHom(D target,J) at j with RHom(D(J e_j),target).
    hom = [column.hom_basis_with_coefficients_to(target) for column in columns]
    ext = [column.ext1(target) for column in columns]
    covers = [column.projective_cover() for column in columns]
    hom_arrows, ext_arrows = [], []
    for (j, label), arrow in backward.items():
        if hom[j].dimension and hom[j+1].dimension:
            hom_arrows.append((label, [hom[j+1].coefficients(arrow.compose(f)) for f in hom[j].basis]))
        if ext[j].dimension and ext[j+1].dimension:
            lift = covers[j].lift_from_projective(covers[j+1].compose(arrow))
            omega = covers[j+1].morphism_on_kernel(covers[j], lift, arrow)
            ext_arrows.append((label, [ext[j+1].coefficients(omega.compose(f)) for f in ext[j].basis]))
    return (old.module_from_matrices([space.dimension for space in hom], hom_arrows),
            old.module_from_matrices([space.dimension for space in ext], ext_arrows))


def exterior_coefficient_comparisons(path):
    source = path.read_bytes()
    field = qpa.Field.rational()
    old, rows, right, left = old_rows(field, json.loads(source))
    columns = dual_ideal_columns(old, rows, left)
    backward = {(j, letter+str(j)): dual_column_arrow(rows, right, columns, j, letter+str(j))
                for j in range(4) for letter in LETTERS}
    w = matrix_edge(old, 0, 2, transpose=True)
    lower, lower_record = glued_row(field, scalar_edge(old, 0, 4),
                                    [scalar_edge(old, 1, q) for q in (2, 4, 6)], [[1]]*3, w)
    half = Fraction(1, 2)
    matrix_row, matrix_record = glued_row(
        field, matrix_edge(old, 0, half), [matrix_edge(old, 1, half)]*3,
        [[-1, -1, 2, 2, 3], [3, -2, 2, -2, 2], [-2, 3, -2, 2, 2]], w)
    assert lower_record["connecting_determinant"] == "-1/3"
    assert matrix_record["connecting_determinant"] == "-1503395/32"
    t2, t3 = (scalar_edge(old, i, 4) for i in (2, 3))
    factors = {"S": lower, "V": matrix_row, "T2": t2, "T3": t3}
    multiplicities = {"S": 1, "V": 1, "T2": 9, "T3": 3}
    b = sp.Matrix([sum(multiplicities[k]*row.dimension_vector[j] for k, row in factors.items())
                   for j in range(5)])
    y = sp.Symbol("y")
    cartan = sp.Matrix([p.dimension_vector for p in old.indecomposable_projectives()])
    graded = cartan + y*(sp.Matrix(ROW_VECTORS) + sp.Matrix(w.dimension_vector)*b.T)
    assert b == sp.Matrix([3, 12, 18, 12, 3]) and graded.det(method="domain-ge") == 1
    assert all(w.hom_dimension_to(c) == 0 for c in columns)
    tor = tor_row(old, columns, backward, w)
    r0, r1 = column_extensions_into_edge(old, columns, backward, w)
    assert tor.dimension_vector == [12, 36, 40, 20, 4]
    assert r0.dimension_vector == [0, 0, 1, 4, 3] and r1.dimension_vector == [12, 56, 101, 84, 27]
    table = {}
    for name, row in factors.items():
        assert row.hom_dimension_to(w) == row.ext1_dimension(w) == 0
        assert tor.hom_dimension_to(row) == row.hom_dimension_to(r1) == 0
        classes = row.ext1_dimension(r0)
        assert classes == (8 if name == "T3" else 0)
        ordinary = ordinary_row_tensor_with_ideal(old, rows, right, columns, row)
        first = tor_row(old, columns, backward, row)
        return_dims = [ordinary.hom_dimension_to(w), ordinary.ext1_dimension(w),
                       first.hom_dimension_to(w), first.ext1_dimension(w)]
        table[name] = {"opposite_ext1": classes, "tensor_dimensions": ordinary.dimension_vector,
                       "tor1_dimensions": first.dimension_vector, "return_dimensions": return_dims,
                       "extensions_into_T2_T3": [row.ext1_dimension(t2), row.ext1_dimension(t3)]}
    assert table["T2"]["return_dimensions"][0] == 4
    assert table["V"]["return_dimensions"] == [0, 0, 24, 0]
    assert table["V"]["extensions_into_T2_T3"] == [0, 0]
    z2, z3 = (matrix_edge(old, i, half) for i in (2, 3))
    assert matrix_row.ext1_dimension(z2) == 1
    longer, _ = glued_row(field, matrix_row, [z2], [[1]], w)
    later_extensions = [row.ext1_dimension(z3) for row in (matrix_row, longer, z2)]
    assert later_extensions == [0, 0, 5]
    assert tor.hom_dimension_to(longer) == longer.ext1_dimension(r0) == longer.hom_dimension_to(r1) == 0
    z2_tensor = ordinary_row_tensor_with_ideal(old, rows, right, columns, z2)
    assert all(z2.ext1_dimension(c) == 0 for c in columns)
    assert z2_tensor.hom_dimension_to(w) == 8 and z2_tensor.ext1_dimension(w) == 0
    hom_rows = [row.hom_basis_with_coefficients_to(w) for row in rows]
    hom_arrows = []
    for label, arrow in left.items():
        i = int(label[1])
        if hom_rows[i].dimension and hom_rows[i+1].dimension:
            hom_arrows.append((label, [hom_rows[i+1].coefficients(arrow.compose(f))
                                       for f in hom_rows[i].basis]))
    ordinary_dual = old.module_from_matrices([space.dimension for space in hom_rows], hom_arrows)
    simple = old.module_from_matrices([0, 0, 1, 0, 0], [])
    into_dual = matrix_row.ext1(ordinary_dual)
    into_simple = matrix_row.ext1(simple)
    socle_maps = simple.hom_basis_to(ordinary_dual)
    products = [into_dual.coefficients(g.compose(f)) for g in into_simple.basis for f in socle_maps]
    product_rank = sp.Matrix([[sp.Rational(str(x)) for x in row] for row in products]).rank()
    assert ordinary_dual.dimension_vector == [4, 8, 4, 0, 0]
    assert (into_simple.dimension, len(socle_maps), product_rank, into_dual.dimension) == (4, 4, 16, 24)
    attachment = matrix_row.ext1(z2).basis[0]
    attachment_products = [into_dual.coefficients(attachment.compose(f))
                           for f in z2.hom_basis_to(ordinary_dual)]
    attachment_rank = sp.Matrix([[sp.Rational(str(x)) for x in row] for row in attachment_products]).rank()
    assert attachment_rank == 8
    return {"date": datetime.now().astimezone().isoformat(timespec="seconds"), "agent": "Codex /root",
            "field": "Q", "versions": {"python": platform.python_version(),
                                      "qpa-rust": version("qpa-rust"), "sympy": sp.__version__},
            "presentation_sha256": sha256(source).hexdigest(),
            "script_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
            "S": lower_record, "V": matrix_record, "right_factor_dimensions": list(map(int, b)),
            "graded_cartan_determinant": 1, "tor_W_J": tor.dimension_vector,
            "hom_U_J": r0.dimension_vector, "ext1_U_J": r1.dimension_vector,
            "longer_matrix_row": {"dimensions": longer.dimension_vector,
                                  "ext1_V_Z2": 1, "ext1_into_Z3_from_V_longer_Z2": later_extensions,
                                  "both_bimodule_ext1": 0, "ordinary_Z2_J_U": 8,
                                  "attachment_rank": attachment_rank},
            "upper_attachment": {"dual_ordinary_J_U": ordinary_dual.dimension_vector,
                                 "ext1_into_simple": into_simple.dimension, "socle_maps": len(socle_maps),
                                 "product_rank": product_rank, "ext1_into_dual": into_dual.dimension},
            "factors": table}


def left_action_ranks(field, source):
    """Check the action of each old vertex space on the square-zero ideal."""
    full = reversed_quotient(field, source["arrows"], source["relations"])
    base, ideal = {}, {}
    for element in full.canonical_basis():
        path = element.leading_monomial
        block = int(path.source), int(path.target)
        parts = ideal if any(str(a)[0] in "uv" for a in path.walk) else base
        parts.setdefault(block, []).append(element)
    ranks = {}
    for (i, j), words in sorted(base.items()):
        tests = [v for (h, _), elements in ideal.items() if h == j for v in elements]
        columns = [{(k, tuple(term)): sp.Rational(str(c))
                    for k, v in enumerate(tests)
                    for term, c in (b * v).external_representation if c} for b in words]
        indices = sorted(set().union(*columns))
        matrix = sp.Matrix([[col.get(index, 0) for col in columns] for index in indices])
        assert matrix.rank() == len(words)
        ranks[f"{i},{j}"] = len(words)
    return ranks


def quotient_at_zero(field, old, relations):
    maps, domains = [], []
    projectives = old.indecomposable_projectives()
    for terms in relations:
        degree = len(terms[0][1])
        domains.append(projectives[degree])
        total = domains[-1].zero_map_to(projectives[0])
        for coefficient, word in terms:
            assert len(word) == degree
            value = old.generator(word[0] + "0")
            for i, letter in enumerate(word[1:], 1):
                value = value * old.generator(letter + str(i))
            monomial = old.homomorphism_of_projectives_from_matrix([[value]], [degree+1], [1])
            total = total.add(monomial.scale(field.element(coefficient)))
        maps.append(total)
    domain = qpa.MatrixModule.direct_sum(domains)
    relation = domain.zero_map_to(projectives[0])
    for projection, component in zip(domain.direct_sum_projections(), maps, strict=True):
        relation = relation.add(projection.compose(component))
    return relation.cokernel()


def four_form_receiver(old):
    # Exterior degrees zero, one and two, retaining ef, eh, ez and fz in degree two.
    letters = ("E", "F", "H", "t")
    retained = [(0, 1), (0, 2), (0, 3), (1, 3)]

    def wedge(i, j):
        result = sp.zeros(4, 1)
        pair = tuple(sorted((i, j)))
        if pair in retained:
            result[retained.index(pair)] = 1 if i < j else -1
        return result

    actions = {}
    for i, letter in enumerate(letters):
        actions[letter+"2"] = sp.eye(4)[:, i]
        actions[letter+"1"] = sp.Matrix.hstack(*(wedge(i, j) for j in range(4)))
    actions["s2"] = 2 * actions["t2"]
    actions["s1"] = 2 * actions["t1"] + sp.Matrix.hstack(
        -2*wedge(2, 0), 2*wedge(2, 1), -wedge(0, 1), sp.zeros(4, 1))
    matrices = [(name, [[int(x) for x in row] for row in m.tolist()])
                for name, m in actions.items()]
    return old.module_from_matrices([0, 4, 4, 1, 0], matrices)


def fixed_degree_comparisons(path):
    source = path.read_bytes()
    presentation = json.loads(source)
    field = qpa.Field.rational()
    old, rows, right, left = old_rows(field, presentation)
    ranks = left_action_ranks(field, presentation)
    columns = dual_ideal_columns(old, rows, left)
    backward = {(j, label+str(j)): dual_column_arrow(rows, right, columns, j, label+str(j))
                for j in range(4) for label in LETTERS}
    cartan = sp.Matrix([p.dimension_vector for p in old.indecomposable_projectives()])
    original = sp.Matrix(ROW_VECTORS)
    v = sp.Matrix([1,4,6,4,1])
    h = sp.Matrix([1,-1,1,-1,1])
    old_operator = cartan.inv() * original
    assert old_operator**4 == 16*h*v.T and old_operator**5 == sp.zeros(5)
    profiles = {}
    for name, u, b in (
            ("first_edge", [2,2,0,0,0], 3*v),
            ("second_edge", [0,2,2,0,0], v),
            ("fourth_edge", [0,0,0,2,2], v),
            ("two_receivers", [4,10,8,2,0], sp.Matrix([1,3,3,1,0]))):
        ideal = original + sp.Matrix(u)*b.T
        operator = cartan.inv()*ideal
        power_ranks = [(operator**i).rank() for i in range(1,6)]
        top = next(i for i, rank in enumerate(power_ranks, 1) if rank == 0)
        coefficient = (-1)**(top-1) * operator**(top-1) * cartan.inv()*cartan.T
        profiles[name] = {"dimensions": int(sum(cartan+ideal)), "ranks": power_ranks,
                          "last_euler_column_at_four": [int(x) for x in coefficient[:,4]]}
    assert [p["ranks"] for p in profiles.values()] == [
        [4,3,2,1,0], [3,2,1,0,0], [3,2,1,0,0], [3,1,0,0,0]]

    lower = quotient_at_zero(field, old, [[(1,"s"),(4,"t")], [(1,"E")], [(1,"FH")]])
    edge = old.module_from_matrices([0,0,1,1,0], [("s2", [[1]])])
    hit = old.module_from_matrices([2,1,0,0,0], [("E0", [[1],[0]]), ("s0", [[0],[1]])])
    upper = four_form_receiver(old)
    assert lower.dimension_vector == [1,3,2,0,0]

    def ext_dimensions(x, target, bound):
        return [x.hom_dimension_to(target)] + [
            x.nth_syzygy(j).ext1_dimension(target) for j in range(bound)]

    table = {}
    for row_name, b in (("lower",lower), ("edge",edge)):
        ordinary = ordinary_row_tensor_with_ideal(old, rows, right, columns, b)
        tor = tor_row(old, columns, backward, b)
        for name,w,bound in (("bottom",hit,1), ("upper",upper,3)):
            assert not any(ext_dimensions(b,w,bound))
            table[f"{row_name},{name}"] = {
                "ordinary_comparison": ext_dimensions(ordinary,w,bound),
                "first_tor_comparison": ext_dimensions(tor,w,bound)}

    for name,w in (("bottom",hit), ("upper",upper)):
        ordinary = ordinary_row_tensor_with_ideal(old, rows, right, columns, w)
        tor = tor_row(old, columns, backward, w)
        r0,r1 = column_extensions_into_edge(old, columns, backward, w)
        for row_name,b in (("lower",lower), ("edge",edge)):
            groups = [ordinary.ext1_dimension(b), tor.hom_dimension_to(b),
                      b.ext1_dimension(r0), b.hom_dimension_to(r1)]
            assert groups == [0,0,0,0]
            table[f"{row_name},{name}"]["mixed_extension_bounds"] = groups
    assert table["edge,bottom"]["ordinary_comparison"] == [2,0]
    return {"date": datetime.now().astimezone().isoformat(timespec="seconds"),
            "agent": "Codex /root", "field": "Q", "versions": {
                "python": platform.python_version(), "qpa-rust": version("qpa-rust"),
                "sympy": sp.__version__}, "presentation_sha256": sha256(source).hexdigest(),
            "script_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
            "faithful_left_action_block_ranks": ranks, "graded_profiles": profiles,
            "coefficient_calculations": table}


def certificate(path):
    source_bytes = path.read_bytes()
    presentation = json.loads(source_bytes)
    field = qpa.Field.rational()
    old, rows, actions, left = old_rows(field, presentation)
    algebra, dual, maps, syzygies = endomorphism_action(field, rows)
    dimensions, edges = dual_tensor_maps(rows, actions, algebra, dual, maps)
    lower, upper, third, fourth = edges
    lower_rank = sp.Matrix.vstack(*(lower[x] for x in LETTERS)).rank()
    assert lower_rank == 40
    s, e, f, h, z = (upper[x] for x in LETTERS)
    parameter = sp.Symbol("lambda")
    first = sp.diag(s, s)
    second = sp.Matrix.vstack(sp.Matrix.hstack(s-h+parameter*z, -f),
                              sp.Matrix.hstack(-e, s+h+parameter*z))
    pencil = sp.Matrix.vstack(first, second)
    generic_rank = DomainMatrix.from_Matrix(pencil).rank()
    specialized_rank = DomainMatrix.from_Matrix(pencil.subs(parameter, 7)).rank()
    augmented_rank = DomainMatrix.from_Matrix(pencil.col_join(sp.diag(z,z))).rank()
    assert pencil.shape == (160,140)
    assert (generic_rank, specialized_rank, augmented_rank) == (120,120,140)
    mixed = sp.Matrix.vstack(
        sp.Matrix.hstack(third["F"], third["t"] + third["H"], third["t"] * fourth["E"]),
        sp.Matrix.hstack(upper["s"] * third["t"], upper["s"] * third["E"], sp.zeros(40, 20)),
    )
    mixed_rank = DomainMatrix.from_Matrix(mixed).rank()
    assert mixed.shape == (110, 140) and mixed_rank == 100
    embedding = terminal_embedding(old, rows[4], dimensions, edges)
    core = mixed_coefficient(old, rows)
    last_quartic, middle_quartic, first_quartic = quartic_boundary_rows(field, old, rows)
    hom_dimensions = {f"{b}->{d}": sum(1 for i, j, _, _ in maps if (i, j) == (b, d))
                      for b in range(1, 5) for d in range(b)}
    first_column_homs = [rows[4].hom_dimension_to(rows[4])]
    first_column_homs.extend(hom_dimensions[f"4->{d}"] for d in (3, 2, 1, 0))
    assert first_column_homs == [1, 5, 10, 11, 5]
    return {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "agent": "Codex /root",
        "scope": "Five columns of the terminal tensor, two explicit comparison pencils, the terminal "
                 "row evaluation, the dual terminal Hom functor, quartic row comparisons, "
                 "the original ideal tensor square, the third tensor with all five original columns, "
                 "the original column transpose with its trace at zero, and the original tensor "
                 "square on the character-one two-form ideal complement over Q.",
        "versions": {"python": platform.python_version(), "qpa-rust": version("qpa-rust"),
                     "sympy": sp.__version__},
        "presentation_sha256": sha256(source_bytes).hexdigest(),
        "script_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "old_rows": ROW_VECTORS,
        "endomorphism_generator_counts": hom_dimensions,
        "first_original_column_hom_vector_by_reflection": first_column_homs,
        "dual_tensor_dimensions": dimensions,
        "five_bottom_arrows_rank": lower_rank,
        "upper_arrow_ranks": {key: value.rank() for key,value in upper.items()},
        "pencil_shape": list(pencil.shape),
        "generic_rank": generic_rank,
        "rank_at_7": specialized_rank,
        "generic_defect": pencil.cols-generic_rank,
        "rank_with_independent_z": augmented_rank,
        "mixed_pencil_shape": list(mixed.shape),
        "mixed_rank": mixed_rank,
        "mixed_defect": mixed.cols - mixed_rank,
        "mixed_coefficient": core,
        "terminal_embedding": embedding,
        "terminal_evaluation": terminal_evaluation(rows),
        "row_detecting_terminal_simple": row_detecting_the_terminal_simple(old, algebra, rows, maps, syzygies),
        "quartic_boundary_row": last_quartic,
        "shifted_quartic_extension": middle_quartic,
        "initial_quartic_quotient": first_quartic,
        "third_tensor_columns": third_tensor_columns(field, old, rows, actions, left),
        "arrow_matrices": [{key: [[str(v) for v in row] for row in matrix.tolist()]
                            for key,matrix in edge.items()} for edge in edges],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=SOURCE)
    parser.add_argument("--output", type=Path)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--volume-extension", action="store_true",
                       help="Verify the cubic volume extension, its source and the first three tensor rows")
    modes.add_argument("--quartic-receiver", action="store_true",
                        help="Compute the field comparisons on the cyclic quartic receiver")
    modes.add_argument("--exterior-coefficient", action="store_true",
                       help="Verify the exterior coefficient and its two bimodule extension groups")
    modes.add_argument("--fixed-degree", action="store_true",
                       help="Check graded regular bounds and the two receivers at degree six")
    args = parser.parse_args()
    if args.volume_extension:
        record = volume_extension_comparisons(args.source)
        output = args.output or OUTPUT.with_name("volume-extension-and-three-tensor-rows.json")
        message = "Verified the volume extension and the first three tensor rows."
    elif args.quartic_receiver:
        record = quartic_receiver_comparisons(args.source)
        output = args.output or OUTPUT.with_name("quartic-receiver-ext-comparisons.json")
        message = "Verified the quartic receiver and its three cubic pencils."
    elif args.fixed_degree:
        record = fixed_degree_comparisons(args.source)
        output = args.output or OUTPUT.with_name("fixed-degree-regular-comparisons.json")
        message = "Verified the graded profiles and mixed extension bounds over Q."
    elif args.exterior_coefficient:
        record = exterior_coefficient_comparisons(args.source)
        output = args.output or OUTPUT.with_name("exterior-coefficient-extensions.json")
        message = "Verified both connecting maps and both bimodule extension groups over Q."
    else:
        record = certificate(args.source)
        output = args.output or OUTPUT
        message = f"Verified vertex-four defects {record['generic_defect']} and {record['mixed_defect']}."
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(record, indent=2) + "\n")
    print(message)
