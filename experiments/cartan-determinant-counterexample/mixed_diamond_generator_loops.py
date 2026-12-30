"""Compute the two loops at M in the seven-summand mixed diamond generator over F7."""
from __future__ import annotations

import argparse
import json
from importlib.metadata import version
from pathlib import Path

import qpa
from sympy import Matrix


VERTICES = ("a0", "a1", "y0", "y1")
SUMMANDS = ("Pa0", "Pa1", "Py0", "Py1", "M", "N", "P")


def quotient_algebra():
    field = qpa.Field.prime(7)
    arrows = []
    for i in (0, 1):
        for color in (1, 2):
            arrows.extend([
                (f"y{i}", f"a{i}", f"A{i}{color}"),
                (f"a{i}", f"y{i}", f"b{i}{color}"),
                (f"y{i}", f"y{1-i}", f"t{i}{color}"),
            ])
    path_algebra = qpa.PathAlgebra(field, qpa.Quiver(list(VERTICES), arrows))
    generator = path_algebra.generator
    relations = []
    for _, middle, first in arrows:
        for source, _, second in arrows:
            if middle != source:
                continue
            product = generator(first) * generator(second)
            if first.startswith("A") and second.startswith("b"):
                continue
            if first.startswith("t") and second.startswith("t"):
                private_path = generator("A" + first[1:]) * generator("b" + first[1] + second[2])
                relations.append(product - private_path)
            else:
                relations.append(product)
    # Every allowed quadratic can be written A b. Its continuation uses a
    # forbidden b A or b t pair, so all cubics already vanish.
    algebra = path_algebra.quotient(relations)
    assert algebra.dimension() == "24"
    return field, algebra


def presented_module(projectives, algebra, field, name, color, coefficient):
    """Use the stated projective presentation with quotient by the generated submodule."""
    generators = (2, 3) if name == "M" else (2, 3, 0, 1)
    free = qpa.MatrixModule.direct_sum([projectives[index] for index in generators])
    basis = []
    for index, inclusion in zip(generators, free.direct_sum_inclusions(), strict=True):
        top_generators = projectives[index].minimal_generating_set()
        assert len(top_generators) == 1
        basis.append(inclusion.image(top_generators[0]))

    def act(vector, arrow):
        return vector.act_by(algebra.generator(arrow))

    relations = []
    other_color = 3 - color
    for i in (0, 1):
        crossing = act(basis[1-i], f"t{1-i}{color}")
        if name != "M":
            crossing = crossing - act(basis[2+i], f"b{i}{color}")
        quadratic = act(act(basis[i], f"A{i}{other_color}"), f"b{i}{other_color}")
        relations.append(crossing - quadratic.scale_left(field.element(coefficient)))
        if name == "M":
            relations.append(act(act(basis[i], f"A{i}2"), f"b{i}1"))
    return free.subrepresentation_inclusion(relations).cokernel()


def row_rank(rows, dimension, field):
    nonzero = [row for row in rows if any(entry.representative for entry in row)]
    if not nonzero:
        return 0
    return dimension - len(qpa.complement_in_full_row_space(nonzero, field))


def cartan_invariants(matrix, orbits):
    fixed = []
    for orbit in orbits:
        rows = [[sum(matrix[i][j] for j in targets) for targets in orbits] for i in orbit]
        assert all(row == rows[0] for row in rows)
        fixed.append(rows[0])
    return {
        "cartan": matrix,
        "fixed": fixed,
        "determinant": int(Matrix(matrix).det()),
        "fixed_determinant": int(Matrix(fixed).det()),
    }


def quotient_invariants(modules, middle, radical, field, orbits):
    module = modules[middle]
    outgoing = [module.hom_basis_to(target) for target in modules]
    radical_quotient, idempotent_quotient = [], []
    for source in modules:
        incoming = source.hom_basis_to(module)
        through_radical = [first.compose(second) for first in incoming for second in radical]
        radical_row, idempotent_row = [], []
        for target, last_maps in zip(modules, outgoing, strict=True):
            hom = source.hom_basis_with_coefficients_to(target)
            dimensions = []
            for first_maps in (through_radical, incoming):
                rows = [hom.coefficients(f.compose(g)) for f in first_maps for g in last_maps]
                dimensions.append(hom.dimension - row_rank(rows, hom.dimension, field))
            assert 0 <= dimensions[1] <= dimensions[0] <= hom.dimension
            radical_row.append(dimensions[0])
            idempotent_row.append(dimensions[1])
        radical_quotient.append(radical_row)
        idempotent_quotient.append(idempotent_row)

    assert all(value == 0 for value in idempotent_quotient[middle])
    assert all(row[middle] == 0 for row in idempotent_quotient)
    surviving = [i for i in range(len(modules)) if i != middle]
    matrix = [[idempotent_quotient[i][j] for j in surviving] for i in surviving]
    reduced_orbits = [tuple(surviving.index(i) for i in orbit) for orbit in orbits if middle not in orbit]
    by_radical = cartan_invariants(radical_quotient, orbits)
    by_idempotent = cartan_invariants(matrix, reduced_orbits)
    assert (by_radical["determinant"], by_radical["fixed_determinant"]) == (-3, 3)
    assert (by_idempotent["determinant"], by_idempotent["fixed_determinant"]) == (13, -13)
    return {"by_local_radical": by_radical, "by_vertex": by_idempotent}


def compute():
    field, algebra = quotient_algebra()
    projectives = algebra.as_quiver_algebra().indecomposable_projectives()
    modules = list(projectives)
    for name, color, coefficient in (("M", 1, 1), ("N", 1, 2), ("P", 2, 1)):
        modules.append(presented_module(projectives, algebra, field, name, color, coefficient))

    hom = [[source.hom_dimension_to(target) for target in modules] for source in modules]
    local_ends = [module.endomorphism_algebra() for module in modules]
    residue = [end.dimension - len(end.radical_basis_matrices) for end in local_ends]
    assert residue == [1] * 7
    dimensions = [module.dimension_vector for module in modules]
    # Only N and P have equal dimension vectors; their Hom dimensions rule out isomorphism.
    assert len({tuple(vector) for vector in dimensions}) == 6 and dimensions[5] == dimensions[6]
    assert hom[5][6] < hom[5][5]

    orbits = ((0, 1), (2, 3), (4,), (5,), (6,))
    cartan = cartan_invariants(hom, orbits)
    orbit_matrix = cartan["fixed"]
    det_full = cartan["determinant"]
    det_fixed = cartan["fixed_determinant"]
    assert (det_full, det_fixed) == (1, -1)

    distinguished = 4
    module = modules[distinguished]
    local = local_ends[distinguished]
    local_hom = module.hom_basis_with_coefficients_to(module)
    radical = [module.endomorphism_from_matrix(matrix) for matrix in local.radical_basis_matrices]
    radical_rows = [local_hom.coefficients(morphism) for morphism in radical]
    composite_rows = []
    contributions = []
    for i, other in enumerate(modules):
        left = radical if i == distinguished else module.hom_basis_to(other)
        right = radical if i == distinguished else other.hom_basis_to(module)
        rows = [local_hom.coefficients(f.compose(g)) for f in left for g in right]
        composite_rows.extend(rows)
        contributions.append({
            "summand": SUMMANDS[i],
            "rank": row_rank(rows, local_hom.dimension, field),
            "cumulative_rank": row_rank(composite_rows, local_hom.dimension, field),
        })
    rad_square_dim = row_rank(composite_rows, local_hom.dimension, field)
    assert row_rank(composite_rows + radical_rows, local_hom.dimension, field) == len(radical)
    assert (local_hom.dimension, len(radical), rad_square_dim) == (5, 4, 2)
    return {
        "qpa_rust_version": version("qpa-rust"),
        "field": "GF(7)",
        "convention": "right B-modules, path traversal from left to right, Hom source rows",
        "algebra_dimension": int(algebra.dimension()),
        "base_vertices": VERTICES,
        "summands": SUMMANDS,
        "summand_dimension_vectors": dimensions,
        "local_residue_dimensions": residue,
        "hom_dimension_matrix": hom,
        "fixed_orbit_matrix": orbit_matrix,
        "full_determinant": det_full,
        "fixed_determinant": det_fixed,
        "M_end_dimension": local_hom.dimension,
        "M_end_radical_dimension": len(radical),
        "M_radical_square_component_dimension": rad_square_dim,
        "M_radical_composite_contributions": contributions,
        "M_loop_count": len(radical) - rad_square_dim,
        "quotients": quotient_invariants(modules, distinguished, radical, field, orbits),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.write_text(json.dumps(compute(), indent=2) + "\n")
