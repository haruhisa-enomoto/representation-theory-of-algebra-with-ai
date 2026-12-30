"""Check faithful obstructed bricks and their extensions with QPA.

The accompanying proof gives the open orbit, universal deformation ring,
all-field assertions, a global-dimension-two version, and infinite quotient families.
"""

import json
import platform
from datetime import datetime
from importlib.metadata import version
from pathlib import Path

import qpa


ARROWS = [("1", "2", "a"), ("3", "2", "b"), ("2", "2", "x")]
B_INPUT = {
    "dimension_vector": [1, 3, 1],
    "a": [[0, 1, 0]],
    "b": [[0, 1, 1]],
    "x": [[0, 0, 0], [1, 0, 0], [0, 0, 0]],
}
T_INPUT = {
    "dimension_vector": [2, 6, 2],
    "a": [[0, 1, 0, 0, 0, 0], [0, 0, 0, 0, 1, 0]],
    "b": [[0, 1, 1, 0, 0, 0], [0, 0, 0, 0, 1, 1]],
    "x": [
        [0, 0, 0, 0, 0, 0],
        [1, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 1],
        [0, 0, 0, 0, 0, 0],
        [0, 0, 0, 1, 0, 0],
        [0, 0, 0, 0, 0, 0],
    ],
}


def verify(field, name, parameters):
    path = qpa.PathAlgebra(field, qpa.Quiver(["1", "2", "3"], ARROWS))
    x = path.generator("x")
    algebra = path.quotient([x * x])

    def module(data):
        return algebra.module_from_integer_matrices(
            data["dimension_vector"], [(a[2], data[a[2]]) for a in ARROWS]
        )

    def matrices(data):
        return [[[field.element(c) for c in row] for row in block] for block in data]

    brick, extension = module(B_INPUT), module(T_INPUT)
    simple = algebra.simple_modules()[1]
    projective = algebra.indecomposable_projectives()[1]
    end = extension.endomorphism_algebra()
    radical = [
        extension.endomorphism_from_matrix(matrix)
        for matrix in end.radical_basis_matrices
    ]
    inclusion = brick.homomorphism_to(
        extension,
        matrices([
            [[0, 1]],
            [[0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 1]],
            [[0, 1]],
        ]),
    )
    projection = extension.homomorphism_to(
        brick,
        matrices([
            [[1], [0]],
            [[1, 0, 0], [0, 1, 0], [0, 0, 1], [0, 0, 0], [0, 0, 0], [0, 0, 0]],
            [[1], [0]],
        ]),
    )
    checks = {
        "algebra_dimension": algebra.dimension(),
        "B_dimension_vector": brick.dimension_vector,
        "B_annihilator_dimension": len(brick.annihilator()),
        "B_end_dimension": brick.endomorphism_algebra().dimension,
        "B_tau_rigid": brick.is_tau_rigid,
        "B_self_ext_dimensions_degrees_1_through_4": [
            brick.ext1(brick).dimension,
            *[brick.nth_syzygy(n).ext1(brick).dimension for n in range(1, 4)],
        ],
        "Omega_B_is_S2": brick.first_syzygy().isomorphic_to(simple),
        "Omega_S2_is_S2": simple.first_syzygy().isomorphic_to(simple),
        "S2_not_projective": not simple.is_projective,
        "T_annihilator_dimension": len(extension.annihilator()),
        "T_end_dimension": end.dimension,
        "T_end_radical_dimension": len(radical),
        "T_end_radical_square_zero": all(f.compose(g).is_zero for f in radical for g in radical),
        "T_radical_image_is_B": len(radical) == 1 and radical[0].image_module().isomorphic_to(brick),
        "T_DIJ_quotient_is_B": len(radical) == 1 and radical[0].cokernel().isomorphic_to(brick),
        "T_tau_rigid": extension.is_tau_rigid,
        "T_projective_dimension": extension.projective_dimension(1),
        "Omega_T_is_P2": extension.first_syzygy().isomorphic_to(projective),
        "Ext_B_T": brick.ext1(extension).dimension,
        "Ext_T_B": extension.ext1(brick).dimension,
        "Ext_T_T": extension.ext1(extension).dimension,
        "Hom_B_T": len(brick.hom_basis_to(extension) or []),
        "Hom_T_B": len(extension.hom_basis_to(brick) or []),
        "inclusion_monic": inclusion.kernel().is_zero,
        "projection_epic": projection.cokernel().is_zero,
        "sequence_composition_zero": inclusion.compose(projection).is_zero,
        "projection_kernel_is_B": projection.kernel().isomorphic_to(brick),
    }
    expected = {
        "algebra_dimension": "8",
        "B_dimension_vector": [1, 3, 1],
        "B_annihilator_dimension": 0,
        "B_end_dimension": 1,
        "B_tau_rigid": False,
        "B_self_ext_dimensions_degrees_1_through_4": [1, 1, 1, 1],
        "Omega_B_is_S2": True,
        "Omega_S2_is_S2": True,
        "S2_not_projective": True,
        "T_annihilator_dimension": 0,
        "T_end_dimension": 2,
        "T_end_radical_dimension": 1,
        "T_end_radical_square_zero": True,
        "T_radical_image_is_B": True,
        "T_DIJ_quotient_is_B": True,
        "T_tau_rigid": True,
        "T_projective_dimension": 1,
        "Omega_T_is_P2": True,
        "Ext_B_T": 0,
        "Ext_T_B": 0,
        "Ext_T_T": 0,
        "Hom_B_T": 1,
        "Hom_T_B": 1,
        "inclusion_monic": True,
        "projection_epic": True,
        "sequence_composition_zero": True,
        "projection_kernel_is_B": True,
    }
    assert checks == expected, {"field": name, "actual": checks, "expected": expected}

    family = []
    family_checks = []
    for parameter in parameters:
        data = {
            "dimension_vector": [1, 2, 1],
            "a": [[0, 1]],
            "b": [[parameter, 1]],
            "x": [[0, 0], [1, 0]],
        }
        member = module(data)
        quotient = brick.homomorphism_to(
            member,
            matrices([[[1]], [[1, 0], [0, 1], [parameter, 0]], [[1]]]),
        )
        values = {
            "annihilator_dimension": len(member.annihilator()),
            "end_dimension": member.endomorphism_algebra().dimension,
            "self_ext_dimension": member.ext1(member).dimension,
            "projective_dimension": member.projective_dimension(1),
            "syzygy_is_P2": member.first_syzygy().isomorphic_to(projective),
            "Hom_B_C": len(brick.hom_basis_to(member) or []),
            "Hom_C_B": len(member.hom_basis_to(brick) or []),
            "quotient_epic": quotient.cokernel().is_zero,
            "quotient_kernel_is_S2": quotient.kernel().isomorphic_to(simple),
        }
        assert values == {
            "annihilator_dimension": 0, "end_dimension": 1,
            "self_ext_dimension": 1, "projective_dimension": 1,
            "syzygy_is_P2": True, "Hom_B_C": 1, "Hom_C_B": 0,
            "quotient_epic": True, "quotient_kernel_is_S2": True,
        }, (name, parameter, values)
        family.append(member)
        family_checks.append({"parameter": parameter, "input": data, "checks": values})
    hom_matrix = [[len(source.hom_basis_to(target) or []) for target in family] for source in family]
    assert hom_matrix == [[int(i == j) for j in range(len(family))] for i in range(len(family))]
    return {"field": name, "checks": checks, "family": family_checks, "family_hom_matrix": hom_matrix}


def verify_global_dimension_two(field, name):
    arrows = [
        ("p", "0", "a"), ("q", "0", "b"),
        ("0", "1", "t1"), ("0", "1", "x1"),
        ("1", "2", "t2"), ("1", "2", "x2"),
    ]
    path = qpa.PathAlgebra(field, qpa.Quiver(["p", "q", "0", "1", "2"], arrows))
    t1, x1, t2, x2 = [path.generator(label) for label in ("t1", "x1", "t2", "x2")]
    algebra = path.quotient([t1 * x2 - x1 * t2, x1 * x2])

    def lift(data):
        left, central, right = data["dimension_vector"]
        identity = [[int(i == j) for j in range(central)] for i in range(central)]
        return algebra.module_from_integer_matrices(
            [left, right, central, central, central],
            [("a", data["a"]), ("b", data["b"]), ("t1", identity),
             ("t2", identity), ("x1", data["x"]), ("x2", data["x"])],
        )

    brick, extension = lift(B_INPUT), lift(T_INPUT)
    checks = {
        "algebra_dimension": algebra.dimension(),
        "simple_projective_dimensions": [s.projective_dimension(2) for s in algebra.simple_modules()],
        "B_dimension_vector": brick.dimension_vector,
        "B_annihilator_dimension": len(brick.annihilator()),
        "B_end_dimension": brick.endomorphism_algebra().dimension,
        "B_self_ext1_dimension": brick.ext1(brick).dimension,
        "B_self_ext2_dimension": brick.first_syzygy().ext1(brick).dimension,
        "B_projective_dimension": brick.projective_dimension(2),
        "T_annihilator_dimension": len(extension.annihilator()),
        "T_end_dimension": extension.endomorphism_algebra().dimension,
        "T_self_ext1_dimension": extension.ext1(extension).dimension,
        "T_projective_dimension": extension.projective_dimension(2),
        "T_tau_rigid": extension.is_tau_rigid,
    }
    assert checks == {
        "algebra_dimension": "21",
        "simple_projective_dimensions": [1, 1, 2, 1, 0],
        "B_dimension_vector": [1, 1, 3, 3, 3],
        "B_annihilator_dimension": 0, "B_end_dimension": 1,
        "B_self_ext1_dimension": 1, "B_self_ext2_dimension": 5,
        "B_projective_dimension": 2, "T_annihilator_dimension": 0,
        "T_end_dimension": 2, "T_self_ext1_dimension": 0,
        "T_projective_dimension": 2, "T_tau_rigid": False,
    }, (name, checks)
    return {
        "field": name,
        "algebra": {"vertices": ["p", "q", "0", "1", "2"], "arrows": arrows,
                    "relations": ["t1*x2-x1*t2", "x1*x2"]},
        "module_lift": "Repeat the central space three times; t1,t2 are identities; x1,x2 are the original x action; keep a,b.",
        "checks": checks,
    }


def main():
    certificate = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "agent": "codex",
        "command": "uv run python experiments/brick-conjectures/verify_faithful_obstructed_brick.py",
        "engine": "QPA Rust port, Python binding",
        "qpa_rust_version": version("qpa-rust"),
        "python_version": platform.python_version(),
        "conventions": "right modules; row-vector actions; paths in traversal order",
        "scope": "Both explicit algebras and their B,T over Q,F_2,F_3; C_lambda for the eight-dimensional algebra at 0,1,2 over Q and every parameter over F_2,F_3; no module census or scheme computation",
        "algebra": {"vertices": ["1", "2", "3"], "arrows": ARROWS, "relations": ["x*x"]},
        "inputs": {"B": B_INPUT, "T": T_INPUT},
        "results": [
            verify(qpa.Field.rational(), "Q", [0, 1, 2]),
            verify(qpa.Field.prime(2), "F_2", [0, 1]),
            verify(qpa.Field.prime(3), "F_3", [0, 1, 2]),
        ],
        "global_dimension_two_results": [
            verify_global_dimension_two(qpa.Field.rational(), "Q"),
            verify_global_dimension_two(qpa.Field.prime(2), "F_2"),
            verify_global_dimension_two(qpa.Field.prime(3), "F_3"),
        ],
    }
    output = Path("data/brick-conjectures/faithful-obstructed-brick.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(certificate, indent=2) + "\n")
    print(f"Verified both algebras, B,T and 8 family members over Q,F_2,F_3; wrote {output}")


if __name__ == "__main__":
    main()
