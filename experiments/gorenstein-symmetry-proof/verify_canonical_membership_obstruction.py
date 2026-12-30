"""Verify a minimal-syzygy and periodic-approximation obstruction.

This reconstructs one fixed nine-dimensional algebra over GF(2) and Q.
All algebra, module, map and homological calculations use the QPA engine.
"""

from __future__ import annotations

import argparse
import json
import platform
from datetime import datetime
from importlib.metadata import version
from pathlib import Path

import qpa


def verify(field, field_name):
    arrows = [(1, 2, "a1"), (1, 2, "a2"), (2, 3, "b"), (2, 3, "c")]
    path_algebra = qpa.PathAlgebra(field, qpa.Quiver.indexed(3, arrows))
    a1, a2, b, c = [path_algebra.generator(name) for name in ("a1", "a2", "b", "c")]
    algebra = path_algebra.quotient([a1 * c, a2 * c - a1 * b])
    projectives = algebra.indecomposable_projectives()
    injectives = algebra.indecomposable_injectives()
    simples = algebra.simple_modules()
    assert int(algebra.dimension()) == 9
    simple_pd = [simple.projective_dimension(3) for simple in simples]
    injective_pd = [injective.projective_dimension(3) for injective in injectives]
    assert simple_pd == [2, 1, 0] and injective_pd == [2, 2, 2]

    cover_i1 = injectives[0].projective_cover()
    regular_block = cover_i1.kernel()
    assert regular_block.dimension_vector == [0, 2, 2]
    expected_omega_i2 = qpa.MatrixModule.direct_sum([regular_block, projectives[1]])
    expected_omega_i3 = qpa.MatrixModule.direct_sum([regular_block, projectives[2]])
    assert expected_omega_i2 is not None and expected_omega_i3 is not None
    assert injectives[1].first_syzygy().isomorphic_to(expected_omega_i2)
    assert injectives[2].first_syzygy().isomorphic_to(expected_omega_i3)

    module = algebra.module_from_integer_matrices(
        [0, 1, 1], [("b", [[1]]), ("c", [[0]])]
    )
    assert module.projective_dimension(2) == 1
    assert len(module.hom_basis_to(module)) == 1
    assert len(regular_block.hom_basis_to(regular_block)) == 2
    inclusion_basis = module.hom_basis_to(regular_block)
    projection_basis = regular_block.hom_basis_to(module)
    assert len(inclusion_basis) == len(projection_basis) == 1
    inclusion, projection = inclusion_basis[0], projection_basis[0]
    assert inclusion.is_injective and projection.is_surjective
    assert inclusion.cokernel().isomorphic_to(module)
    assert projection.kernel().isomorphic_to(module)
    assert inclusion.compose(projection).image_module().is_zero
    nilpotent = projection.compose(inclusion)
    assert not nilpotent.image_module().is_zero
    assert nilpotent.compose(nilpotent).image_module().is_zero

    radical_embedding = inclusion.compose(cover_i1.kernel_inclusion())
    assert radical_embedding.is_injective
    quotient = radical_embedding.cokernel()
    assert quotient.first_syzygy().isomorphic_to(module)
    assert quotient.projective_cover().source.isomorphic_to(projectives[0])
    omega_t = qpa.MatrixModule.direct_sum([injective.first_syzygy() for injective in injectives])
    assert omega_t is not None and not module.is_direct_summand_of(omega_t)

    # The actual canonical test module is R^6, whereas the probe M is not in add(Omega T).
    regular = qpa.MatrixModule.direct_sum(projectives)
    assert regular is not None
    i0 = regular.injective_envelope()
    expected_i0 = qpa.MatrixModule.direct_sum([injectives[2]] * 5)
    assert expected_i0 is not None and i0.range.isomorphic_to(expected_i0)
    z1 = i0.cokernel()
    i1 = z1.injective_envelope()
    expected_i1 = qpa.MatrixModule.direct_sum([injectives[0]] + [injectives[1]] * 7)
    assert expected_i1 is not None and i1.range.isomorphic_to(expected_i1)
    z2 = i1.cokernel()
    expected_z2 = qpa.MatrixModule.direct_sum([injectives[0]] * 6)
    expected_u = qpa.MatrixModule.direct_sum([regular_block] * 6)
    assert expected_z2 is not None and expected_u is not None
    assert z2.isomorphic_to(expected_z2)
    assert z2.first_syzygy().isomorphic_to(expected_u)

    auxiliaries = []
    for label, summands in [
        ("basic_Omega_T", [projectives[1], projectives[2], regular_block]),
        ("basic_A_plus_Omega_T", [*projectives, regular_block]),
    ]:
        hom_to_m = [len(source.hom_basis_to(module)) for source in summands]
        hom_to_r = [len(source.hom_basis_to(regular_block)) for source in summands]
        assert hom_to_r == [2 * value for value in hom_to_m]
        assert sum(hom_to_m) == 3 and sum(hom_to_r) == 6
        # Hom(R,R)->Hom(R,M) is onto since the identity maps to the nonzero projection.
        assert regular_block.identity().compose(projection).is_surjective
        presentation = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(summands)
        assert not presentation.relations_may_be_incomplete
        gamma = presentation.quotient_algebra
        pd_injectives = [obj.projective_dimension(4) for obj in gamma.indecomposable_injectives()]
        pd_opposite_injectives = [obj.projective_dimension(4)
                                 for obj in gamma.opposite().indecomposable_injectives()]
        expected_dimension = 10 if len(summands) == 3 else 17
        assert int(gamma.dimension()) == expected_dimension
        assert pd_injectives == [2] * len(summands)
        assert pd_opposite_injectives == [1] * (len(summands) - 1) + [2]
        auxiliaries.append({
            "construction": label,
            "dimension": int(gamma.dimension()),
            "quiver": str(presentation.quiver),
            "complete_presentation": True,
            "hom_to_M_dimensions": hom_to_m,
            "hom_to_R_dimensions": hom_to_r,
            "right_injective_projective_dimensions": pd_injectives,
            "opposite_right_injective_projective_dimensions": pd_opposite_injectives,
            "self_injective_dimensions": [2, 2],
        })
    return {
        "field": field_name, "vertices": [1, 2, 3], "arrows": arrows,
        "relations": ["a1*c=0", "a2*c=a1*b"], "algebra_dimension": 9,
        "simple_projective_dimensions": simple_pd,
        "injective_projective_dimensions": injective_pd,
        "injective_syzygies": ["R", "R + P2", "R + P3"],
        "M_dimension_vector": module.dimension_vector,
        "R_dimension_vector": regular_block.dimension_vector,
        "M_projective_dimension": 1,
        "M_is_minimal_first_syzygy": True,
        "quotient_with_syzygy_M_dimension_vector": quotient.dimension_vector,
        "M_in_add_Omega_T": False,
        "exact_sequence": "0 -> M -> R -> M -> 0",
        "endomorphism_dimensions_M_R": [1, 2],
        "R_has_nonzero_square_zero_endomorphism": True,
        "z1_dimension_vector": z1.dimension_vector,
        "z2_dimension_vector": z2.dimension_vector,
        "canonical_Omega_z2": "R^6",
        "auxiliary_algebras": auxiliaries,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    cases = [verify(qpa.Field.prime(2), "GF(2)"), verify(qpa.Field.rational(), "Q")]
    result = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "agent": "codex", "engine": "qpa-rust Python binding",
        "engine_version": version("qpa-rust"), "python_version": platform.python_version(),
        "conventions": "finite-dimensional right modules; paths in travel order",
        "auxiliary_algebra_convention": (
            "QPA endomorphism multiplication applies the left factor first; "
            "the presented algebra is Gamma^op for Gamma=End_A(G) with usual composition"
        ),
        "scope": "one fixed algebra over GF(2) and Q; two basic endomorphism algebras per field",
        "cases": cases,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"verified_fields": 2, "auxiliary_algebras_checked": 4,
                      "output": str(args.output)}))


if __name__ == "__main__":
    main()
