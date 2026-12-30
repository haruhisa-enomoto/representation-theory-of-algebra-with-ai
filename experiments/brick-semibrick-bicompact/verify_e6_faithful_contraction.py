"""Verify the faithful singular contraction and its two-sided witnesses.

All algebra/module operations use QPA. The accompanying proof establishes
the all-field module assertions and the algebraically closed finiteness claim.
"""

import json
import platform
from datetime import datetime
from importlib.metadata import version
from pathlib import Path

import qpa


ARROWS = [
    ("0", "2", "a"), ("0", "4", "c"), ("1", "0", "u"),
    ("2", "0", "b"), ("3", "2", "v"), ("4", "0", "d"), ("5", "4", "w"),
]
T_INPUT = {
    "dimension_vector": [4, 3, 2, 1, 2, 1],
    "a": [[1, 0], [0, 1], [0, 0], [0, 0]],
    "c": [[-1, 0], [0, 1], [0, 0], [0, 0]],
    "u": [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0]],
    "b": [[0, 0, -1, 0], [0, 0, 0, 1]],
    "v": [[-1, -1]],
    "d": [[0, 0, -1, 0], [0, 0, 0, -1]],
    "w": [[0, -1]],
}
B_INPUT = {
    "dimension_vector": [3, 2, 2, 1, 2, 1],
    "a": [[1, 0], [0, 1], [0, 0]],
    "c": [[-1, 0], [0, 1], [0, 0]],
    "u": [[1, 0, 0], [0, 1, 0]],
    "b": [[0, 0, 0], [0, 0, 1]],
    "v": [[-1, -1]],
    "d": [[0, 0, 0], [0, 0, -1]],
    "w": [[0, -1]],
}


def verify(field, name):
    p = qpa.PathAlgebra(field, qpa.Quiver([str(i) for i in range(6)], ARROWS))
    a, c, u, b, v, d, w = [p.generator(arrow[2]) for arrow in ARROWS]
    algebra = p.quotient([a * b + c * d, b * a, b * c, d * a, d * c])

    def module(data):
        return algebra.module_from_integer_matrices(
            data["dimension_vector"], [(arrow[2], data[arrow[2]]) for arrow in ARROWS]
        )

    t, brick = module(T_INPUT), module(B_INPUT)
    end = t.endomorphism_algebra()
    radical = [t.endomorphism_from_matrix(m) for m in end.radical_basis_matrices]
    image = radical[0].image_module()
    projection = radical[0].cokernel_projection()
    projectives = algebra.indecomposable_projectives()
    syzygy_model = qpa.MatrixModule.direct_sum([projectives[i] for i in (0, 2, 4)])
    simple = algebra.simple_modules()[0]
    checks = {
        "algebra_dimension": algebra.dimension(),
        "T_annihilator_dimension": len(t.annihilator()),
        "B_annihilator_dimension": len(brick.annihilator()),
        "T_end_dimension": end.dimension,
        "T_end_radical_dimension": len(radical),
        "T_end_radical_square_zero": all(f.compose(g).is_zero for f in radical for g in radical),
        "T_radical_images_have_common_quotient": all(f.compose(projection).is_zero for f in radical),
        "T_DIJ_quotient_is_B": projection.range.isomorphic_to(brick),
        "T_tau_rigid": t.is_tau_rigid,
        "T_projective_dimension": t.projective_dimension(1),
        "T_syzygy_is_P0_plus_P2_plus_P4": t.first_syzygy().isomorphic_to(syzygy_model),
        "B_end_dimension": brick.endomorphism_algebra().dimension,
        "B_tau_rigid": brick.is_tau_rigid,
        "I_dimension_vector": image.dimension_vector,
        "I_end_dimension": image.endomorphism_algebra().dimension,
        "Hom_B_I": len(brick.hom_basis_to(image) or []),
        "Hom_I_B": len(image.hom_basis_to(brick) or []),
        "Hom_T_B": len(t.hom_basis_to(brick) or []),
        "Ext_I_B": image.ext1(brick).dimension,
        "Ext_B_B": brick.ext1(brick).dimension,
        "Ext_I_I": image.ext1(image).dimension,
        "Ext_T_B": t.ext1(brick).dimension,
        "I_second_syzygy_is_S0": image.nth_syzygy(2).isomorphic_to(simple),
        "S0_second_syzygy_is_S0": simple.nth_syzygy(2).isomorphic_to(simple),
        "S0_nonprojective": not simple.is_projective,
    }
    expected = {
        "algebra_dimension": "19",
        "T_annihilator_dimension": 0, "B_annihilator_dimension": 0,
        "T_end_dimension": 3, "T_end_radical_dimension": 2,
        "T_end_radical_square_zero": True,
        "T_radical_images_have_common_quotient": True, "T_DIJ_quotient_is_B": True,
        "T_tau_rigid": True, "T_projective_dimension": 1,
        "T_syzygy_is_P0_plus_P2_plus_P4": True,
        "B_end_dimension": 1, "B_tau_rigid": False,
        "I_dimension_vector": [1, 1, 0, 0, 0, 0], "I_end_dimension": 1,
        "Hom_B_I": 2, "Hom_I_B": 0, "Hom_T_B": 1,
        "Ext_I_B": 1, "Ext_B_B": 0, "Ext_I_I": 0, "Ext_T_B": 0,
        "I_second_syzygy_is_S0": True, "S0_second_syzygy_is_S0": True,
        "S0_nonprojective": True,
    }
    assert checks == expected, {"actual": checks, "expected": expected}

    # These explicit independent radical maps span the computed radical.
    # Their displayed common image proves constant rank for all coefficients
    # in the accompanying argument, rather than by sampling field elements.
    explicit_maps = []
    for index in (0, 1):
        matrices = [[[field.element(0) for _ in range(dim)] for _ in range(dim)] for dim in t.dimension_vector]
        matrices[0][index][2] = field.element(1)
        matrices[1][index][2] = field.element(1)
        f = t.homomorphism_to(t, matrices)
        assert f.image_module().isomorphic_to(image)
        assert f.compose(projection).is_zero and f.compose(f).is_zero
        explicit_maps.append(f)
    assert all(f.compose(g).is_zero for f in explicit_maps for g in explicit_maps)
    # The two-sided witness intersection is not wide, despite faithfulness
    # and the nonzero Ext groups in both required directions. This is a
    # displayed-map check, not an enumeration of subcategories.
    quotient = algebra.module_from_integer_matrices(
        [1, 1, 0, 0, 0, 0], [("u", [[1]])]
    )
    assert quotient.isomorphic_to(image)
    inclusion = simple.hom_basis_to(brick)[0]
    epimorphism = brick.hom_basis_to(quotient)[0]
    assert inclusion.is_injective and epimorphism.is_surjective
    assert inclusion.compose(epimorphism).is_zero
    obstruction = epimorphism.kernel_inclusion().compose(
        inclusion.cokernel_projection()
    )
    kernel_source, quotient_target = obstruction.source, obstruction.range
    two_sided = {
        "R_dimension_vector": simple.dimension_vector,
        "Hom_R_B": len(simple.hom_basis_to(brick)),
        "Hom_B_R": len(brick.hom_basis_to(simple)),
        "Hom_Q_R": len(quotient.hom_basis_to(simple)),
        "Ext_R_B": simple.ext1(brick).dimension,
        "Ext_B_Q": brick.ext1(quotient).dimension,
        "Ext_Q_R": quotient.ext1(simple).dimension,
        "K_dimension_vector": kernel_source.dimension_vector,
        "L_dimension_vector": quotient_target.dimension_vector,
        "Hom_Q_K": len(quotient.hom_basis_to(kernel_source)),
        "Hom_K_R": len(kernel_source.hom_basis_to(simple)),
        "Hom_Q_L": len(quotient.hom_basis_to(quotient_target)),
        "Hom_L_R": len(quotient_target.hom_basis_to(simple)),
        "map_kernel_is_R": obstruction.kernel().isomorphic_to(simple),
        "map_cokernel_is_Q": obstruction.cokernel().isomorphic_to(quotient),
    }
    expected_two_sided = {
        "R_dimension_vector": [1, 0, 0, 0, 0, 0],
        "Hom_R_B": 1, "Hom_B_R": 0, "Hom_Q_R": 0,
        "Ext_R_B": 1, "Ext_B_Q": 1, "Ext_Q_R": 0,
        "K_dimension_vector": [2, 1, 2, 1, 2, 1],
        "L_dimension_vector": [2, 2, 2, 1, 2, 1],
        "Hom_Q_K": 0, "Hom_K_R": 0, "Hom_Q_L": 0, "Hom_L_R": 0,
        "map_kernel_is_R": True, "map_cokernel_is_Q": True,
    }
    assert two_sided == expected_two_sided, {
        "actual": two_sided, "expected": expected_two_sided
    }
    return {"field": name, "checks": checks, "two_sided_witnesses": two_sided}


def main():
    certificate = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "agent": "/root",
        "command": "uv run python experiments/brick-semibrick-bicompact/verify_e6_faithful_contraction.py",
        "engine": "QPA Rust port, Python binding", "qpa_rust_version": version("qpa-rust"),
        "python_version": platform.python_version(),
        "conventions": "right modules; row-vector actions; paths in traversal order",
        "scope": "One explicit algebra and modules over Q, F_2, F_3; no module census.",
        "additional_scope": "The displayed R->B->Q and ker(B->Q)->coker(R->B) check the failure of wide closure; no subcategory census or new finiteness computation.",
        "algebra": {"vertices": [str(i) for i in range(6)], "arrows": ARROWS, "relations": ["ab+cd", "ba", "bc", "da", "dc"]},
        "inputs": {"T": T_INPUT, "B": B_INPUT, "I": {"dimension_vector": [1, 1, 0, 0, 0, 0], "u": [[1]]}, "R": {"dimension_vector": [1, 0, 0, 0, 0, 0]}},
        "two_sided_map_recipe": "Choose the first QPA Hom basis map i:R->B and p:B->I; the checked obstruction is ker(p)->B->coker(i). The proof applies to every nonzero choice of i and p.",
        "radical_formula": "At vertices 0 and 1, f_i sends basis vector i to basis vector 2 (zero-based), for i=0,1; all other entries are zero.",
        "results": [verify(qpa.Field.rational(), "Q"), verify(qpa.Field.prime(2), "F_2"), verify(qpa.Field.prime(3), "F_3")],
    }
    output = Path("data/brick-semibrick-bicompact/e6-faithful-contraction.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(certificate, indent=2) + "\n")
    print(f"Verified Q, F_2, F_3; wrote {output}")


if __name__ == "__main__":
    main()
