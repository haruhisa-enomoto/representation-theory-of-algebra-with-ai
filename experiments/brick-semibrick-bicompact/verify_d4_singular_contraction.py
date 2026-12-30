"""Certify the brick-finite example with a singular minimum-rank contraction.

All algebra and module calculations use the QPA Rust port's Python API.
The accompanying proof establishes validity over every algebraically closed
field; these computations check the explicit inputs over Q, F_2, and F_3.
"""

import json
import platform
from datetime import datetime
from importlib.metadata import version
from pathlib import Path

import qpa


VERTICES = ["0", "1", "2", "3"]
ARROWS = [("0", str(i), f"a{i}") for i in (1, 2, 3)] + [
    (str(i), "0", f"b{i}") for i in (1, 2, 3)
]
T_INPUT = {
    "dimension_vector": [3, 1, 1, 1],
    "a1": [[0], [1], [0]],
    "a2": [[1], [0], [0]],
    "a3": [[1], [-1], [0]],
    "b1": [[0, 0, -1]],
    "b2": [[0, 0, 1]],
    "b3": [[0, 0, -1]],
}
B_INPUT = {
    "dimension_vector": [2, 1, 1, 1],
    "a1": [[0], [1]],
    "a2": [[1], [0]],
    "a3": [[1], [-1]],
    "b1": [[0, 0]],
    "b2": [[0, 0]],
    "b3": [[0, 0]],
}


def verify(field, name):
    path_algebra = qpa.PathAlgebra(field, qpa.Quiver(VERTICES, ARROWS))
    a = [path_algebra.generator(f"a{i}") for i in (1, 2, 3)]
    b = [path_algebra.generator(f"b{i}") for i in (1, 2, 3)]
    relations = [b[i] * a[j] for i in range(3) for j in range(3)]
    relations.append(a[0] * b[0] + a[1] * b[1] + a[2] * b[2])
    algebra = path_algebra.quotient(relations)

    def module(data):
        return algebra.module_from_integer_matrices(
            data["dimension_vector"], [(arrow[2], data[arrow[2]]) for arrow in ARROWS]
        )

    t, brick = module(T_INPUT), module(B_INPUT)
    simple = algebra.simple_modules()[0]
    end = t.endomorphism_algebra()
    radical = [t.endomorphism_from_matrix(m) for m in end.radical_basis_matrices]
    projection = radical[0].cokernel_projection()
    syzygy = t.first_syzygy()
    leaf_projectives = qpa.MatrixModule.direct_sum(algebra.indecomposable_projectives()[1:])
    checks = {
        "algebra_dimension": algebra.dimension(),
        "T_annihilator_dimension": len(t.annihilator()),
        "T_projective_dimension": t.projective_dimension(1),
        "T_tau_rigid": t.is_tau_rigid,
        "T_end_dimension": end.dimension,
        "T_end_radical_dimension": len(radical),
        "T_end_radical_square_zero": all(f.compose(g).is_zero for f in radical for g in radical),
        "T_radical_images_are_S0": all(f.image_module().isomorphic_to(simple) for f in radical),
        "T_radical_images_have_common_quotient": all(f.compose(projection).is_zero for f in radical),
        "T_DIJ_quotient_is_B": projection.range.isomorphic_to(brick),
        "T_syzygy_is_sum_of_leaf_projectives": syzygy.isomorphic_to(leaf_projectives),
        "B_end_dimension": brick.endomorphism_algebra().dimension,
        "B_annihilator_dimension": len(brick.annihilator()),
        "Hom_B_I": len(brick.hom_basis_to(simple) or []),
        "Hom_I_B": len(simple.hom_basis_to(brick) or []),
        "Ext_I_B": simple.ext1(brick).dimension,
        "Ext_B_B": brick.ext1(brick).dimension,
        "Ext_I_I": simple.ext1(simple).dimension,
        "Ext_T_B": t.ext1(brick).dimension,
    }
    expected = {
        "algebra_dimension": "12",
        "T_annihilator_dimension": 0,
        "T_projective_dimension": 1,
        "T_tau_rigid": True,
        "T_end_dimension": 3,
        "T_end_radical_dimension": 2,
        "T_end_radical_square_zero": True,
        "T_radical_images_are_S0": True,
        "T_radical_images_have_common_quotient": True,
        "T_DIJ_quotient_is_B": True,
        "T_syzygy_is_sum_of_leaf_projectives": True,
        "B_end_dimension": 1,
        "B_annihilator_dimension": 5,
        "Hom_B_I": 2,
        "Hom_I_B": 0,
        "Ext_I_B": 1,
        "Ext_B_B": 0,
        "Ext_I_I": 0,
        "Ext_T_B": 0,
    }
    assert checks == expected, {"actual": checks, "expected": expected}

    kernel_checks = []
    generic_kernels = []
    characteristic = {"Q": 0, "F_2": 2, "F_3": 3}[name]
    for s, t_value in [(1, 0), (0, 1), (1, -1), (1, 1), (1, 2)]:
        f = brick.homomorphism_to(
            simple,
            [[[field.element(s)], [field.element(t_value)]]]
            + [[[field.element(0)]] for _ in range(3)],
        )
        kernel = f.kernel()
        product = s * t_value * (s + t_value)
        generic = (product != 0) if characteristic == 0 else (product % characteristic != 0)
        end_dimension = kernel.endomorphism_algebra().dimension
        assert end_dimension == (1 if generic else 2)
        if generic:
            generic_kernels.append(kernel)
        kernel_checks.append({"s": s, "t": t_value, "generic": generic, "end_dimension": end_dimension})
    if generic_kernels:
        assert all(m.isomorphic_to(generic_kernels[0]) for m in generic_kernels)
    return {"field": name, "checks": checks, "sampled_kernels": kernel_checks}


def main():
    command = "uv run python experiments/brick-semibrick-bicompact/verify_d4_singular_contraction.py"
    certificate = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "agent": "codex",
        "command": command,
        "engine": "QPA Rust port, Python binding",
        "qpa_rust_version": version("qpa-rust"),
        "python_version": platform.python_version(),
        "conventions": "right modules; row-vector actions; paths in traversal order",
        "scope": "One explicit algebra and modules over Q, F_2, F_3; five kernel samples per field. No module census.",
        "algebra": {
            "vertices": VERTICES,
            "arrows": ARROWS,
            "relations": [f"b{i} a{j}" for i in (1, 2, 3) for j in (1, 2, 3)]
            + ["a1 b1 + a2 b2 + a3 b3"],
        },
        "inputs": {"T": T_INPUT, "B": B_INPUT, "I": "S_0"},
        "results": [verify(qpa.Field.rational(), "Q"), verify(qpa.Field.prime(2), "F_2"), verify(qpa.Field.prime(3), "F_3")],
    }
    output = Path("data/brick-semibrick-bicompact/d4-singular-contraction.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(certificate, indent=2) + "\n")
    print(f"Verified Q, F_2, F_3; wrote {output}")


if __name__ == "__main__":
    main()
