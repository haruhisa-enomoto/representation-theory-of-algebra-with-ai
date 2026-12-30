"""Check a filtration of the bottom row and two quadratic products on the original columns."""

from datetime import datetime
from hashlib import sha256
from fractions import Fraction
from importlib.metadata import version
from itertools import combinations, combinations_with_replacement
import json
from pathlib import Path
import platform

import qpa
import sympy as sp


PRESENTATION = Path("data/openai-homological-counterexample-audit/gamma336-verification.json")
OUTPUT = Path("data/gorenstein-symmetry-counterexample/first-raising-row-filtration.json")
QUADRATIC_OUTPUT = OUTPUT.with_name("mixed-quadratic-column-comparison.json")
LETTERS = "EFHt"


def reversed_quotient(field, presentation, full):
    arrows = [
        (v, u, label) for u, v, label in presentation["arrows"]
        if full or label[0] not in "uv"
    ]
    quiver = qpa.Quiver([str(i) for i in range(5)], arrows)
    paths = qpa.PathAlgebra(field, quiver)
    relations = []
    for terms in presentation["relations"][:97 if full else 45]:
        relation = paths.zero()
        for coefficient, word in terms:
            monomial = paths.element(quiver.path(list(reversed(word))))
            relation += monomial.scale_left(field.element(coefficient))
        relations.append(relation)
    return paths.quotient(relations)


def original_corners(full):
    corners = [[[] for _ in range(5)] for _ in range(5)]
    for element in full.canonical_basis():
        path = element.leading_monomial
        if sum(str(arrow)[0] in "uv" for arrow in path.walk) == 1:
            corners[int(path.source)][int(path.target)].append(element)
    return corners


def original_bottom_row(field, old, full, corners):
    actions = []
    for vertex in range(4):
        target_indices = {
            tuple(element.external_representation[0][0]): j
            for j, element in enumerate(corners[vertex + 1])
        }
        for letter in LETTERS + "s":
            label = f"{letter}{vertex}"
            matrix = []
            for element in corners[vertex]:
                row = [field.element(0)] * len(target_indices)
                for monomial, coefficient in (element * full.generator(label)).external_representation:
                    row[target_indices[tuple(monomial)]] = coefficient
                matrix.append(row)
            actions.append((label, matrix))
    return old.module_from_matrices([len(corner) for corner in corners], actions)


def wedge_sign(word):
    if len(set(word)) != len(word):
        return 0
    inversions = sum(a > b for i, a in enumerate(word) for b in word[i + 1:])
    return (-1) ** inversions


def differential_terms(form, basis_index):
    # Chevalley–Eilenberg differential on the standard sl2 module, central scalar 3.
    exterior_differentials = [((2, 0), -2), ((2, 1), 2), ((0, 1), -1), ((), 0)]
    for position, generator in enumerate(form):
        pair, coefficient = exterior_differentials[generator]
        if coefficient:
            yield form[:position] + pair + form[position + 1:], basis_index, (-1) ** position * coefficient
    actions = (
        (0, 0, basis_index), (1, 1, 1 - basis_index),
        (2, basis_index, 1 - 2 * basis_index), (3, basis_index, 3),
    )
    for generator, target, coefficient in actions:
        if coefficient:
            yield (generator,) + form, target, coefficient


def dual_first_raising_module(old):
    forms = [list(combinations(range(4), 4 - vertex)) for vertex in range(5)]
    dimensions = [2 * len(space) for space in forms]
    actions = []
    for vertex in range(4):
        for letter in LETTERS + "s":
            # QPA row-vector matrices for the dual arrows transpose the old left action.
            matrix = [[0] * dimensions[vertex + 1] for _ in range(dimensions[vertex])]
            for j, form in enumerate(forms[vertex + 1]):
                for basis_index in range(2):
                    terms = differential_terms(form, basis_index) if letter == "s" else (
                        ((LETTERS.index(letter),) + form, basis_index, 1),
                    )
                    for word, target, coefficient in terms:
                        sign = wedge_sign(word)
                        if sign:
                            i = forms[vertex].index(tuple(sorted(word)))
                            matrix[2 * i + target][2 * j + basis_index] += sign * coefficient
            actions.append((f"{letter}{vertex}", matrix))
    return old.module_from_matrices(dimensions, actions)



def coordinates(element, indices, zero):
    row = [zero] * len(indices)
    for monomial, coefficient in element.external_representation:
        row[indices[tuple(monomial)]] = coefficient
    return row


def basis_indices(basis):
    return {tuple(element.external_representation[0][0]): i for i, element in enumerate(basis)}


def dual_original_column(field, old, full, corners, index):
    column = [row[index] for row in corners]
    dimensions = [len(space) for space in column]
    actions = []
    for vertex in range(4):
        if dimensions[vertex] and dimensions[vertex + 1]:
            indices = basis_indices(column[vertex])
            for letter in LETTERS + "s":
                label = f"{letter}{vertex}"
                cols = [coordinates(full.generator(label) * element, indices, field.element(0))
                        for element in column[vertex + 1]]
                actions.append((label, [list(row) for row in zip(*cols)]))
    return old.module_from_matrices(dimensions, actions)


def matrix_of_columns(elements, basis):
    indices = basis_indices(basis)
    return sp.Matrix([[sp.Rational(str(value)) for value in coordinates(element, indices, 0)]
                      for element in elements]).T


def mixed_quadratic_comparison(field, old, full, corners):
    def projective_word(first, second):
        word = old.generator(first + "0") * old.generator(second + "1")
        return old.homomorphism_of_projectives_from_matrix([[word]], [3], [1])

    relation = projective_word("E", "s").add(projective_word("E", "t").scale(field.element(-2)))
    rows = {"zs": projective_word("t", "s").cokernel(), "e(s-2z)": relation.cokernel()}
    columns = [dual_original_column(field, old, full, corners, i) for i in range(5)]
    comparisons = {}
    for name, row in rows.items():
        assert row.dimension_vector == [1, 5, 9, 7, 2]
        comparisons[name] = {
            "ordinary_tensor": [row.hom_dimension_to(col) for col in columns],
            "first_tor": row.ext1_dimensions(columns),
        }

    column = [row[1] for row in corners]
    xi = full.generator("E0") * (full.generator("s1") - full.generator("t1").scale_left(field.element(2)))
    top_map = matrix_of_columns([xi * v for v in column[2]], column[0])
    top_kernel = top_map.nullspace()
    top = full.generator("u1")
    top_names = [str(v.leading_monomial.walk[0]) for v in column[2]]
    assert top_names == ["u1", "v1"]
    assert top_kernel == [sp.Matrix([1, 0])]

    generated = []
    generated_by_both = []
    for vertex in range(3):
        words = [v for v in full.canonical_basis()
                 if int(v.leading_monomial.source) == vertex and int(v.leading_monomial.target) == 2
                 and all(str(a)[0] not in "uv" for a in v.leading_monomial.walk)]
        generated.append(matrix_of_columns([v * top for v in words], column[vertex]))
        all_products = [v * generator for generator in column[2] for v in words]
        generated_by_both.append(matrix_of_columns(all_products, column[vertex]).rank())
    assert generated_by_both == [10, 10, 2]
    bottom_annihilator = sp.Matrix.hstack(*generated[0].T.nullspace()).T
    arrow_maps = [matrix_of_columns([full.generator(x + "0") * v for v in column[1]], column[0])
                  for x in LETTERS + "s"]
    constraints = sp.Matrix.vstack(*(bottom_annihilator * arrow for arrow in arrow_maps))
    allowed = sp.Matrix.hstack(*constraints.nullspace())
    assert constraints * generated[1] == sp.zeros(constraints.rows, generated[1].cols)
    assert [v.rank() for v in generated] == [7, 5, 1] and allowed.cols == 8
    z_below = (arrow_maps[LETTERS.index("t")] * allowed).rank()
    z_top = matrix_of_columns([full.generator("t1") * top], column[1]).rank()
    assert (z_below, z_top) == (7, 1)
    subspace_bases = [sp.Matrix.hstack(*generated[0].columnspace()), allowed, top_kernel[0]]
    def dual_restriction(bases):
        actions = []
        for vertex in range(2):
            for letter in LETTERS + "s":
                label = f"{letter}{vertex}"
                ambient = matrix_of_columns([full.generator(label) * v for v in column[vertex + 1]],
                                            column[vertex])
                restricted = bases[vertex].gauss_jordan_solve(ambient * bases[vertex + 1])[0]
                actions.append((label, [[Fraction(v) for v in line] for line in restricted.tolist()]))
        return old.module_from_matrices([basis.cols for basis in bases] + [0, 0], actions)

    dual_submodule = dual_restriction(subspace_bases)
    parts = [[[Fraction(v) for v in line] for line in basis.tolist()] for basis in subspace_bases]
    projection = columns[1].homomorphism_to(dual_submodule, parts + [[[0]], [[0]]])
    assert projection.is_surjective
    dual_quotient = projection.kernel()
    hom_from_bottom_column = [target.hom_dimension_to(columns[0])
                              for target in (dual_submodule, columns[1], dual_quotient)]
    assert hom_from_bottom_column == [3, 5, 2]
    cyclic_one = sp.Matrix.hstack(*generated[1].columnspace())
    quotient_by_quadratic_image = sp.Matrix.hstack(*top_map.T.nullspace()).T
    on_first_images = [quotient_by_quadratic_image * arrow * cyclic_one for arrow in arrow_maps]
    linear_letter_test = sp.Matrix.hstack(*(m.reshape(m.rows * m.cols, 1) for m in on_first_images))
    assert linear_letter_test.rank() == 5
    variables = sp.symbols("e f h z s")
    pencil = sum((x * m for x, m in zip(variables, on_first_images)), start=sp.zeros(9, 5))
    monomials = [x * y for i, x in enumerate(variables) for y in variables[i:]]
    minors = [sp.Poly(pencil.extract(rs, cs).det(), *variables)
              for rs in combinations(range(pencil.rows), 2) for cs in combinations(range(pencil.cols), 2)]
    coefficients = sp.Matrix([[minor.coeff_monomial(term) for term in monomials]
                              for minor in minors if not minor.is_zero])
    assert coefficients.rank() == 15 and on_first_images[0].rank() == 2
    cubic_terms = [a * b * c for a, b, c in combinations_with_replacement(variables, 3)]
    nonzero_rows = [i for i in range(pencil.rows) if pencil.row(i) != sp.zeros(1, pencil.cols)]
    cubic_minors = [sp.Poly(pencil.extract(rs, cs).det(), *variables)
                    for rs in combinations(nonzero_rows, 3) for cs in combinations(range(pencil.cols), 3)]
    cubic_rows = [[minor.coeff_monomial(term) for term in cubic_terms]
                  for minor in cubic_minors if not minor.is_zero]
    _, f, h, z, s = variables
    restrictions = [f**3, z * (z - 2*s) * (z + 2*s), h**3 + 4*z*s**2]
    restriction_rows = [[sp.Poly(p, *variables).coeff_monomial(term) for term in cubic_terms]
                        for p in restrictions]
    cubic_rank = sp.Matrix(cubic_rows).rank()
    assert sp.Matrix(cubic_rows + restriction_rows).rank() == cubic_rank
    cyclic_coordinates = allowed.gauss_jordan_solve(cyclic_one)[0]
    functional = cyclic_coordinates.T.nullspace()[0].T
    transports = []
    for morphism in dual_submodule.hom_basis_to(columns[0]):
        at_one = sp.Matrix([[sp.Rational(str(c)) for c in line] for line in morphism.vertex_matrices[1]])
        transports.append(functional * at_one)
    induced_rank = sp.Matrix.vstack(*transports).rank()
    assert induced_rank == 1
    dual_larger = dual_restriction([sp.eye(len(column[0])), sp.eye(len(column[1])), top_kernel[0]])
    diagonal = check_diagonal_source(old, field, rows["e(s-2z)"], columns[0], dual_submodule,
                                     dual_larger, functional)
    assert comparisons == {
        "zs": {"ordinary_tensor": [2, 8, 12, 8, 2], "first_tor": [0, 0, 0, 0, 0]},
        "e(s-2z)": {"ordinary_tensor": [2, 9, 15, 11, 3], "first_tor": [0, 1, 3, 3, 1]},
    }
    return {
        "row_dimensions": [1, 5, 9, 7, 2], "against_J_columns": comparisons,
        "column_one_top_basis": top_names, "mixed_relation_kernel": [1, 0],
        "rank_of_linear_letters_on_cyclic_first_images_mod_quadratic_image": 5,
        "rank_of_quadratic_minors_on_linear_letter_coefficients": 15,
        "rank_of_e_on_cyclic_first_images_mod_quadratic_image": 2,
        "rank_of_cubic_minors_on_linear_letter_coefficients": int(cubic_rank),
        "verified_combinations_of_cubic_minors": [str(p.expand()) for p in restrictions],
        "submodule_generated_by_both_top_vectors": [int(r) for r in generated_by_both] + [0, 0],
        "cyclic_submodule": [7, 5, 1, 0, 0], "enlarged_submodule": [7, 8, 1, 0, 0],
        "bottom_basis": [[str(v) for v in col] for col in generated[0].columnspace()],
        "allowed_vertex_one_basis": [[str(v) for v in allowed.col(j)] for j in range(allowed.cols)],
        "z_ranks_from_one_and_two": [z_below, z_top],
        "hom_from_I_to_H_J1_J1_mod_H": hom_from_bottom_column,
        "functional_on_H_one_killing_cyclic_submodule": [str(v) for v in functional],
        "hom_from_I_after_composition_with_this_functional": induced_rank,
        "diagonally_joined_source": diagonal,
    }


def check_diagonal_source(old, field, row, dual_bottom, dual_small, dual_large, functional):
    # The dual of the kernel is a cokernel of the right simple at vertex one.
    phi = [1, 0]
    mu = [0, 0, 0, 0, 0, 0, 1, 2, 3, 4, 0, 0]
    summands = [dual_bottom, dual_small, dual_large]
    direct = qpa.MatrixModule.direct_sum(summands)
    simple_one = old.simple_modules()[1]
    components = [[[0] * max(1, n)] for n in direct.dimension_vector]
    components[1] = [phi + [Fraction(v) for v in functional] + mu]
    inclusion = simple_one.homomorphism_to(direct, components)
    assert inclusion.is_injective
    quotient = inclusion.cokernel_projection()
    joined = quotient.range
    assert joined.dimension_vector == [19, 21, 2, 0, 0]

    def vertex_matrix(morphism, vertex):
        return sp.Matrix([[sp.Rational(str(x)) for x in line]
                          for line in morphism.vertex_matrices[vertex]])

    lifted = [func * vertex_matrix(morphism, 1)
              for source, func in ((dual_small, functional), (dual_large, sp.Matrix([mu])))
              for morphism in source.hom_basis_to(dual_bottom)]
    lift_table = sp.Matrix.vstack(*lifted)
    assert lift_table.rank() == 1 and lift_table.col_join(sp.Matrix([phi])).rank() == 2
    endomorphisms = joined.hom_basis_to(joined)
    traces = sp.Matrix([[vertex_matrix(f, j).trace() for j in range(3)] for f in endomorphisms])
    assert len(endomorphisms) == 8 and traces.rank() == 1
    assert traces.col_join(sp.Matrix([[19, 21, 2]])).rank() == 1
    dimensions = [row.hom_dimension_to(joined), row.ext1_dimension(joined),
                  simple_one.hom_dimension_to(joined)]
    assert dimensions == [19, 2, 11]
    bottom_inclusion = direct.direct_sum_inclusions()[0].compose(quotient)
    assert bottom_inclusion.is_injective
    return {
        "ambient_summands": ["I", "H", "H+"],
        "simple_quotient_vertex": 1,
        "functionals": [phi, [str(x) for x in functional], mu],
        "dimension_vector": joined.dimension_vector,
        "rank_of_lifted_functionals_from_I": int(lift_table.rank()),
        "rank_after_adjoining_phi": int(lift_table.col_join(sp.Matrix([phi])).rank()),
        "endomorphism_dimension": len(endomorphisms),
        "endomorphism_traces_at_zero_one_two": [[str(x) for x in line] for line in traces.tolist()],
        "ordinary_tensor_B": dimensions[0], "first_tor_B": dimensions[1],
        "ordinary_tensor_right_simple_at_one": dimensions[2],
        "four_vertex_extension": check_four_vertex_extension(old, field, bottom_inclusion),
    }


def check_four_vertex_extension(old, field, inclusion):
    dimensions = [1, 3, 3, 1, 0]
    forms = [list(combinations(range(3), 3 - vertex)) for vertex in range(4)]

    def make_exterior_module(labels, twisted):
        actions = []
        for vertex in range(3):
            for label in labels + ("s" if twisted else ""):
                matrix = [[0] * dimensions[vertex + 1] for _ in range(dimensions[vertex])]
                for j, form in enumerate(forms[vertex + 1]):
                    if twisted and label == "s":
                        # s acts by multiplication by z−h plus d, with df=−2fh.
                        terms = [((2,) + form, 1), ((1,) + form, -1)]
                        if 0 in form:
                            i = form.index(0)
                            terms.append((form[:i] + (0, 1) + form[i + 1:], -2 * (-1)**i))
                    else:
                        terms = [((labels.index(label),) + form, 1)]
                    for word, coefficient in terms:
                        sign = wedge_sign(word)
                        if sign:
                            matrix[forms[vertex].index(tuple(sorted(word)))][j] += sign * coefficient
                actions.append((label + str(vertex), matrix))
        return old.module_from_matrices(dimensions, actions)

    dual_exterior = make_exterior_module("Hts", False)
    dual_bottom, dual_joined = inclusion.source, inclusion.range
    targets = [dual_bottom, dual_joined, inclusion.cokernel()]
    homs = [dual_exterior.hom_dimension_to(target) for target in targets]
    extensions = [dual_exterior.ext1_dimension(target) for target in targets[:2]]
    assert homs == [0, 0, 0] and extensions == [2, 17]
    twisted = make_exterior_module("FHt", True)
    twisted_homs = [twisted.hom_dimension_to(target) for target in targets]
    twisted_extensions = [twisted.ext1_dimension(target) for target in targets[:2]]
    assert twisted_homs == [1, 6, 5] and twisted_extensions == [3, 23]

    def words_to(vertex):
        return [p for p in old.canonical_basis()
                if int(p.leading_monomial.source) == 0 and int(p.leading_monomial.target) == vertex]

    quadratics, cubics = words_to(2), words_to(3)
    letters = [old.generator(label + "2") for label in LETTERS + "s"]
    xi = old.generator("E0") * (old.generator("s1") - old.generator("t1").scale_left(field.element(2)))
    multiples = matrix_of_columns([xi * letter for letter in letters], cubics)
    annihilator_test = sp.Matrix.hstack(*multiples.T.nullspace()).T
    products = [matrix_of_columns([word * letter for word in quadratics], cubics) for letter in letters]
    socle_test = sp.Matrix.vstack(*(annihilator_test * product for product in products))
    assert len(quadratics) - socle_test.rank() == 1
    assert socle_test * matrix_of_columns([xi], quadratics) == sp.zeros(socle_test.rows, 1)
    w = (old.generator("E0") * old.generator("F1")
         + (old.generator("t0") - old.generator("H0")) * old.generator("s1"))
    e, f, h, z, s = letters
    assert w * e == xi * (h - z) and w * (s + h - z) == -(xi * f)
    degree_three = matrix_of_columns([w * letter for letter in letters], cubics)
    assert (annihilator_test * degree_three).rank() == 3

    def eligible_words(second_killed, active):
        killed_products = [products[0], products[second_killed]]
        constraints = sp.Matrix.vstack(*(annihilator_test * product for product in killed_products))
        eligible = sp.Matrix.hstack(*constraints.nullspace())
        # Act on the exterior generator modulo (s−2z)L₃.
        projection = sp.Matrix([list(sp.eye(5).row(active)), [0, 0, 0, 1, 2]])
        assert all(projection * v == sp.zeros(2, 1) for v in multiples.nullspace())
        for product in killed_products:
            solution, parameters = multiples.gauss_jordan_solve(product * eligible)
            assert projection * solution.subs({p: 0 for p in parameters}) == sp.zeros(2, eligible.cols)
        assert eligible.cols == 3
        return [[str(x) for x in eligible.col(j)] for j in range(eligible.cols)]

    return {
        "exterior_letters": ["h", "z", "s"], "exterior_vector": dimensions,
        "hom_to_exterior_from_I_N_kernel": homs, "ext1_to_exterior_from_I_N": extensions,
        "rank_of_pullback_from_I_to_N": extensions[0] - (homs[2] - homs[1] + homs[0]),
        "ordered_quadratic_words": [str(p.leading_monomial.walk) for p in quadratics],
        "quadratics_annihilated_by_e_and_f_modulo_xi": eligible_words(1, 2),
        "quadratics_annihilated_by_e_and_h_modulo_xi": eligible_words(2, 1),
        "rank_of_both_first_field_images_on_that_space": 0,
        "twisted_exterior_hom_to_L_from_I_N_kernel": twisted_homs,
        "twisted_exterior_ext1_to_L_from_I_N": twisted_extensions,
        "twisted_exterior_pullback_rank": twisted_extensions[0] - (
            twisted_homs[2] - twisted_homs[1] + twisted_homs[0]),
        "twisted_quadratic_word": "ef+(z-h)s",
        "verified_cubic_identities": ["we=xi(h-z)", "w(s+h-z)=-xi f"],
        "twisted_quadratic_dimension_at_three": 3,
        "dimension_of_quadratic_socle_in_B": 0,
    }


def main():
    raw = PRESENTATION.read_bytes()
    presentation = json.loads(raw)
    field = qpa.Field.rational()
    old = reversed_quotient(field, presentation, full=False)
    full = reversed_quotient(field, presentation, full=True)
    assert int(old.dimension()) == 80 and int(full.dimension()) == 336
    corners = original_corners(full)
    row = original_bottom_row(field, old, full, corners[0])
    target = dual_first_raising_module(old)
    assert row.dimension_vector == [2, 10, 20, 20, 8]
    assert target.dimension_vector == [2, 8, 12, 8, 2]

    steps = []
    while not row.is_zero:
        maps = row.hom_basis_to(target)
        if not maps:
            raise AssertionError(f"Nonzero common kernel at {row.dimension_vector}")
        selected = maps[0]
        image, kernel = selected.image_module(), selected.kernel()
        source_dims = row.dimension_vector
        assert source_dims == [i + k for i, k in zip(image.dimension_vector, kernel.dimension_vector)]
        assert not image.is_zero
        steps.append({
            "source": source_dims, "hom_dimension": len(maps), "image": image.dimension_vector,
            "kernel": kernel.dimension_vector, "hom_basis_index": 0,
            "vertex_matrices": [[[str(value) for value in line] for line in matrix]
                                for matrix in selected.vertex_matrices],
        })
        row = kernel
    certificate = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"), "agent": "Codex /root",
        "field": "Q", "modules": "right modules over the five-vertex old algebra",
        "target": "D N(V_1, 3)", "target_dimensions": target.dimension_vector,
        "qpa_rust": version("qpa-rust"), "python": platform.python_version(),
        "presentation_sha256": sha256(raw).hexdigest(),
        "script_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "steps": steps, "last_kernel": row.dimension_vector,
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(certificate, indent=2) + "\n")
    shared = {k: certificate[k] for k in ("date", "agent", "field", "qpa_rust", "python",
                                            "presentation_sha256", "script_sha256")}
    quadratic = {**shared, "sympy": sp.__version__, **mixed_quadratic_comparison(field, old, full, corners)}
    QUADRATIC_OUTPUT.write_text(json.dumps(quadratic, indent=2) + "\n")
    print(json.dumps({"filtration_steps": len(steps), "quadratic_rows": 2,
                      "outputs": [str(OUTPUT), str(QUADRATIC_OUTPUT)]}))


if __name__ == "__main__":
    main()
