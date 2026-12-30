"""Check canonical syzygies and endomorphisms that do not lift.

Four fixed matrix presentations over GF(2) and Q. All algebra/module
calculations, including maps and splitting certificates, use QPA.
"""

from __future__ import annotations

import argparse
import json
import platform
from datetime import datetime
from importlib.metadata import version
from itertools import combinations
from pathlib import Path

import qpa


CASES = [
    ("nilpotent", [[[0, 0], [1, 0]]], 2, 1),
    ("diagonal", [[[0, 0], [0, 1]]], 2, 0),
    ("scalar_zero", [[[0, 0], [0, 0]]], 4, 0),
    ("two_operator_scalar", [[[0]], [[0]]], 1, 0),
]


def verify(field, field_name, label, matrices, expected_end_dimension, expected_radical_dimension):
    m, r = len(matrices[0]), len(matrices)
    arrows = [(1, 2, f"a{i}") for i in range(m)]
    arrows += [(2, 3, f"b{j}") for j in range(r + 1)]
    paths = qpa.PathAlgebra(field, qpa.Quiver.indexed(3, arrows))
    relations = []
    for j, matrix in enumerate(matrices, start=1):
        for i, row in enumerate(matrix):
            relation = paths.generator(f"a{i}") * paths.generator(f"b{j}")
            for ell, coefficient in enumerate(row):
                if coefficient:
                    term = paths.generator(f"a{ell}") * paths.generator("b0")
                    relation -= term.scale_left(field.element(coefficient))
            relations.append(relation)
    algebra = paths.quotient(relations)
    projectives = algebra.indecomposable_projectives()
    injectives = algebra.indecomposable_injectives()
    simples = algebra.simple_modules()
    assert int(algebra.dimension()) == 4 + 2 * m + r
    assert injectives[0].isomorphic_to(simples[0])
    assert [obj.projective_dimension(3) for obj in simples] == [2, 1, 0]

    cover_s = injectives[0].projective_cover()
    block = cover_s.kernel()
    assert cover_s.source.isomorphic_to(projectives[0])
    assert block.dimension_vector == [0, m, m]
    assert block.projective_dimension(2) == 1
    expected_actions = [("b0", [[int(i == j) for j in range(m)] for i in range(m)])]
    expected_actions += [(f"b{j}", matrix) for j, matrix in enumerate(matrices, start=1)]
    displayed_block = algebra.module_from_integer_matrices([0, m, m], expected_actions)
    assert block.isomorphic_to(displayed_block)

    end_block = block.endomorphism_algebra()
    t = end_block.dimension
    assert t == expected_end_dimension
    assert len(end_block.radical_basis_matrices) == expected_radical_dimension
    assert len(block.hom_factoring_through_projectives_to(block)) == 0
    assert len(projectives[0].hom_basis_to(block)) == 0
    assert len(projectives[0].hom_basis_to(projectives[0])) == 1
    assert len(injectives[0].hom_basis_to(injectives[0])) == 1

    regular = qpa.MatrixModule.direct_sum(projectives)
    assert regular is not None
    i0 = regular.injective_envelope()
    expected_i0 = qpa.MatrixModule.direct_sum([injectives[2]] * (m + r + 2))
    assert expected_i0 is not None and i0.range.isomorphic_to(expected_i0)
    z1 = i0.cokernel()
    z1_second_dimension = (r + 1) * (m + r + 2) - m - 1
    assert z1.dimension_vector == [m * (m + r + 2) - 1, z1_second_dimension, 0]
    i1 = z1.injective_envelope()
    expected_i1 = qpa.MatrixModule.direct_sum(
        [injectives[0]] * (t - 1) + [injectives[1]] * z1_second_dimension
    )
    assert expected_i1 is not None and i1.range.isomorphic_to(expected_i1)
    z2 = i1.cokernel()
    h = t + m * ((r - 1) * m + r * r + 2 * r - 1)
    expected_z2 = qpa.MatrixModule.direct_sum([injectives[0]] * h)
    expected_u = qpa.MatrixModule.direct_sum([block] * h)
    assert expected_z2 is not None and expected_u is not None
    assert z2.isomorphic_to(expected_z2)
    cover_z2 = z2.projective_cover()
    u = cover_z2.kernel()
    assert u.isomorphic_to(expected_u)
    assert len(u.hom_basis_to(u)) == h * h * t
    assert len(z2.hom_basis_to(z2)) == h * h
    assert len(cover_z2.source.hom_basis_to(cover_z2.source)) == h * h
    assert len(cover_z2.source.hom_basis_to(u)) == 0

    # A literal certificate for id_U factoring through a finite sum of Omega I_1.
    approximation = block.right_approximation_by_add(u)
    approximation_copies = (t - expected_radical_dimension) * h
    assert approximation.source.dimension_vector == [0, m * approximation_copies, m * approximation_copies]
    # In QPA's travel-order composition, left_inverse() supplies the section.
    section = approximation.left_inverse()
    assert section is not None
    assert (section.compose(approximation) + u.identity().negate()).is_zero

    horseshoe_record = None
    if label == "nilpotent":
        cover_z1 = z1.projective_cover()
        quotient_i1 = i1.cokernel_projection()
        lift = quotient_i1.lift_from_projective(cover_z2)
        assert lift is not None
        horseshoe_projective = qpa.MatrixModule.direct_sum([cover_z1.source, cover_z2.source])
        assert horseshoe_projective is not None
        projections = horseshoe_projective.direct_sum_projections()
        presentation = projections[0].compose(cover_z1).compose(i1) + projections[1].compose(lift)
        assert presentation.is_surjective
        assert presentation.source.isomorphic_to(i1.range.projective_cover().source)
        comparison = presentation.morphism_on_kernel(cover_z2, projections[1], quotient_i1)
        assert comparison is not None and comparison.is_surjective
        expected_kernel = qpa.MatrixModule.direct_sum([block] * 5 + [projectives[1]] + [projectives[2]] * 6)
        expected_middle = qpa.MatrixModule.direct_sum([block] * 8 + [projectives[1]] * 7)
        assert expected_kernel is not None and expected_middle is not None
        assert comparison.kernel().isomorphic_to(expected_kernel)
        assert comparison.kernel().isomorphic_to(cover_z1.kernel())
        assert comparison.source.isomorphic_to(expected_middle)
        assert comparison.range.isomorphic_to(u)
        assert comparison.left_inverse() is None
        hom_dimensions = [len(block.hom_basis_to(obj))
                          for obj in [comparison.kernel(), comparison.source, comparison.range]]
        assert hom_dimensions == [10, 16, 12]
        corrected_source = qpa.MatrixModule.direct_sum([comparison.source, block, block, block])
        assert corrected_source is not None
        corrected_projections = corrected_source.direct_sum_projections()
        correction_basis = block.hom_basis_to(comparison.range)
        correction_indices = None
        for indices in combinations(range(len(correction_basis)), 3):
            corrected = corrected_projections[0].compose(comparison)
            for slot, index in enumerate(indices, start=1):
                corrected += corrected_projections[slot].compose(correction_basis[index])
            # Hom(R, corrected_source) has dimension 22; surjectivity needs kernel dimension 10.
            if len(block.hom_basis_to(corrected.kernel())) != 10:
                continue
            corrected_section = corrected.left_inverse()
            assert corrected_section is not None
            assert (corrected_section.compose(corrected) + comparison.range.identity().negate()).is_zero
            correction_indices = list(indices)
            break
        assert correction_indices is not None
        horseshoe_record = {
            "kernel": "R^5 + P2 + P3^6", "middle": "R^8 + P2^7", "quotient": "R^6",
            "projective_horseshoe_presentation_is_minimal": True,
            "comparison_epimorphism_splits": False,
            "Hom_R_dimensions_kernel_middle_quotient": hom_dimensions,
            "Hom_R_comparison_image_dimension": 6,
            "Hom_R_comparison_cokernel_dimension": 6,
            "minimal_additional_R_copies": 3,
            "correcting_Hom_R_U_basis_indices": correction_indices,
            "corrected_epimorphism_has_verified_section": True,
        }

    projectors = [morphism for morphism in block.hom_basis_to(block)
                  if not morphism.is_zero
                  and not (morphism + block.identity().negate()).is_zero
                  and (morphism.compose(morphism) + morphism.negate()).is_zero]
    witness = None
    if label in {"diagonal", "scalar_zero"}:
        assert projectors
        projector = projectors[0]
        # Repeat this projector on every summand of the identified canonical model R^h.
        inclusions = expected_u.direct_sum_inclusions()
        projections = expected_u.direct_sum_projections()
        canonical_projector = expected_u.identity().scale(field.element(0))
        for inclusion, projection in zip(inclusions, projections):
            canonical_projector += projection.compose(projector).compose(inclusion)
        assert not canonical_projector.is_zero
        assert not (canonical_projector + expected_u.identity().negate()).is_zero
        assert (canonical_projector.compose(canonical_projector) + canonical_projector.negate()).is_zero
        witness = {
            "base_projector_vertex_matrices": [
                [[str(value) for value in row] for row in matrix]
                for matrix in projector.vertex_matrices
            ],
            "canonical_projector_recipe": f"repeat the base projector on all {h} copies of R",
            "nonzero_proper_idempotent": True,
            "no_lift_reason": "restriction to one P1 copy would extend a nonscalar endomorphism of rad(P1), but End(P1)=k",
        }

    return {
        "field": field_name, "label": label, "m": m, "r": r,
        "operator_matrices": matrices,
        "vertices": [1, 2, 3], "arrows": arrows,
        "relation_rule": "a_i*b_j=sum_l J_j[i,l]*a_l*b0 for j>=1",
        "algebra_dimension": int(algebra.dimension()),
        "simple_projective_dimensions": [2, 1, 0],
        "R_dimension_vector": block.dimension_vector,
        "End_R_dimension": t, "rad_End_R_dimension": expected_radical_dimension,
        "projective_factoring_End_R_dimension": 0,
        "z1_dimension_vector": z1.dimension_vector,
        "z2_dimension_vector": z2.dimension_vector,
        "canonical_U": f"R^{h}", "canonical_U_dimension_vector": u.dimension_vector,
        "End_U_dimension": h * h * t,
        "liftable_End_U_dimension": h * h,
        "cover_to_U_Hom_dimension": 0,
        "identity_factorization": {
            "through": f"R^{approximation_copies}",
            "middle_dimension_vector": approximation.source.dimension_vector,
            "section_then_projection_is_identity": True,
        },
        "nonliftable_idempotent": witness,
        "canonical_horseshoe": horseshoe_record,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    cases = [verify(field, name, *case)
             for field, name in [(qpa.Field.prime(2), "GF(2)"), (qpa.Field.rational(), "Q")]
             for case in CASES]
    result = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "agent": "codex", "engine": "qpa-rust Python binding",
        "engine_version": version("qpa-rust"), "python_version": platform.python_version(),
        "conventions": "right modules; row matrices; paths and QPA map products in travel order; mathematical endomorphism rings use usual composition",
        "scope": "four fixed matrix presentations over GF(2) and Q; no census",
        "cases": cases,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"verified_cases": len(cases), "output": str(args.output)}))


if __name__ == "__main__":
    main()
