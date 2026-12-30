"""Verify the displayed faithful stable brick and its universal extension.

This checks three explicit modules, not a search or a module census.  The
accompanying argument proves stability and the assertions over every field.
"""

import argparse
import json
import platform
from datetime import datetime
from importlib.metadata import version
from pathlib import Path

import qpa


ARROWS = [("1", "2", "m"), ("2", "2", "x"), ("3", "2", "d")]
INPUTS = {
    "B": {
        "dimension_vector": [2, 5, 2],
        "m": [[1, 0, 0, 0, 0], [0, 1, 0, 0, 1]],
        "d": [[0, 0, 0, 1, 0], [0, 0, 0, 0, 1]],
    },
    "I": {"dimension_vector": [1, 1, 0], "m": [[1]], "d": None},
    "E": {
        "dimension_vector": [3, 6, 2],
        "m": [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 1, 0],
              [0, 0, 0, 0, 0, 1]],
        "d": [[0, 0, 0, 1, 0, -1], [0, 0, 0, 0, 1, 0]],
    },
}
for name, data in INPUTS.items():
    size = data["dimension_vector"][1]
    data["x"] = [[int(name != "I" and j == i + 1 and i < 3)
                  for j in range(size)] for i in range(size)]


def hom(source, target):
    return len(source.hom_basis_to(target))


def verify(field, field_name):
    parent = qpa.PathAlgebra(field, qpa.Quiver(["1", "2", "3"], ARROWS))
    x, d = parent.generator("x"), parent.generator("d")
    algebra = parent.quotient([x.pow(4), d * x])

    def module(data):
        return algebra.module_from_integer_matrices(
            data["dimension_vector"],
            [(name, data[name]) for _, _, name in ARROWS
             if data[name] is not None],
        )

    brick, witness, extension = [module(INPUTS[name]) for name in ("B", "I", "E")]
    simples = algebra.simple_modules()
    p2 = algebra.indecomposable_projectives()[1]
    other_length_two_brick = algebra.module_from_integer_matrices(
        [0, 1, 1], [("d", [[1]])])
    inclusion = witness.homomorphism_to(extension, [
        [[field.element(c) for c in row] for row in block]
        for block in ([[0, 0, 1]], [[0, 0, 0, 0, 0, 1]], [[0, 0]])
    ])
    end = extension.endomorphism_algebra()
    radical = [extension.endomorphism_from_matrix(matrix)
               for matrix in end.radical_basis_matrices]
    checks = {
        "algebra_dimension": int(algebra.dimension()),
        "B_end_dimension": hom(brick, brick),
        "B_annihilator_dimension": len(brick.annihilator()),
        "B_self_ext1": brick.ext1(brick).dimension,
        "B_tau_rigid": brick.is_tau_rigid,
        "B_syzygy_is_P2_plus_S2": brick.first_syzygy().isomorphic_to(
            qpa.MatrixModule.direct_sum([p2, simples[1]])),
        "S2_second_syzygy_is_S2": simples[1].nth_syzygy(2).isomorphic_to(simples[1]),
        "S2_nonprojective": not simples[1].is_projective,
        "B_hom_to_simples": [hom(brick, s) for s in simples],
        "B_ext1_to_simples": [brick.ext1(s).dimension for s in simples],
        "B_hom_to_other_length_two_brick": hom(brick, other_length_two_brick),
        "I_end_dimension": hom(witness, witness),
        "Hom_B_I": hom(brick, witness),
        "Hom_I_B": hom(witness, brick),
        "Ext1_B_I": brick.ext1(witness).dimension,
        "Ext1_I_I": witness.ext1(witness).dimension,
        "Ext1_I_B": witness.ext1(brick).dimension,
        "Ext2_B_B": brick.first_syzygy().ext1(brick).dimension,
        "Ext2_B_I": brick.first_syzygy().ext1(witness).dimension,
        "I_to_E_monic": inclusion.is_injective,
        "extension_cokernel_is_B": inclusion.cokernel().isomorphic_to(brick),
        "E_end_dimension": end.dimension,
        "E_radical_dimension": len(radical),
        "E_radical_square_zero": all(f.compose(g).is_zero
                                     for f in radical for g in radical),
        "E_radical_image_is_I": len(radical) == 1 and radical[0].image_module().isomorphic_to(witness),
        "E_radical_cokernel_is_B": len(radical) == 1 and radical[0].cokernel().isomorphic_to(brick),
        "E_annihilator_dimension": len(extension.annihilator()),
        "E_syzygy_is_two_P2": extension.first_syzygy().isomorphic_to(
            qpa.MatrixModule.direct_sum([p2, p2])),
        "E_projective_dimension": extension.projective_dimension(1),
        "E_self_ext1": extension.ext1(extension).dimension,
        "E_tau_rigid": extension.is_tau_rigid,
        "Hom_E_I": hom(extension, witness),
        "Ext1_E_I": extension.ext1(witness).dimension,
        "Hom_E_B": hom(extension, brick),
        "Ext1_E_B": extension.ext1(brick).dimension,
    }
    expected = {
        "algebra_dimension": 11,
        "B_end_dimension": 1, "B_annihilator_dimension": 0,
        "B_self_ext1": 0, "B_tau_rigid": False,
        "B_syzygy_is_P2_plus_S2": True,
        "S2_second_syzygy_is_S2": True, "S2_nonprojective": True,
        "B_hom_to_simples": [2, 0, 2], "B_ext1_to_simples": [0, 2, 0],
        "B_hom_to_other_length_two_brick": 0,
        "I_end_dimension": 1, "Hom_B_I": 1, "Hom_I_B": 0,
        "Ext1_B_I": 1, "Ext1_I_I": 1, "Ext1_I_B": 2,
        "Ext2_B_B": 1, "Ext2_B_I": 1,
        "I_to_E_monic": True, "extension_cokernel_is_B": True,
        "E_end_dimension": 2, "E_radical_dimension": 1,
        "E_radical_square_zero": True, "E_radical_image_is_I": True,
        "E_radical_cokernel_is_B": True, "E_annihilator_dimension": 0,
        "E_syzygy_is_two_P2": True, "E_projective_dimension": 1,
        "E_self_ext1": 1, "E_tau_rigid": False,
        "Hom_E_I": 1, "Ext1_E_I": 0, "Hom_E_B": 1, "Ext1_E_B": 1,
    }
    if checks != expected:
        differences = {key: {"actual": checks[key], "expected": expected[key]}
                       for key in expected if checks[key] != expected[key]}
        raise AssertionError({"field": field_name, "differences": differences})
    return {"field": field_name, "checks": checks}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--certificate", type=Path,
                        help="Also compare the fixed inputs and checks with an earlier certificate.")
    args = parser.parse_args()
    certificate = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "agent": "/root", "engine": "QPA Rust Python binding",
        "qpa_rust_version": version("qpa-rust"), "python_version": platform.python_version(),
        "scope": "Displayed algebra, modules, maps and invariants over Q, F_2, F_3; no census.",
        "conventions": "right modules; row-vector actions; paths in traversal order",
        "algebra": {"vertices": ["1", "2", "3"], "arrows": ARROWS,
                    "relations": ["x^4", "dx"]},
        "inputs": INPUTS,
        "stability_proof_only": {"B_weight": [4, -2, 1], "I_weight": [1, -1, 0]},
        "results": [verify(qpa.Field.rational(), "Q"),
                    verify(qpa.Field.prime(2), "F_2"),
                    verify(qpa.Field.prime(3), "F_3")],
    }
    if args.certificate:
        previous = json.loads(args.certificate.read_text())
        serialized = json.loads(json.dumps(certificate))
        for key in ("algebra", "inputs", "stability_proof_only", "results"):
            if previous[key] != serialized[key]:
                raise AssertionError(f"Certificate mismatch in {key}")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(certificate, indent=2) + "\n")
    print(f"Verified the fixed example over Q, F_2, F_3; wrote {args.output}")


if __name__ == "__main__":
    main()
