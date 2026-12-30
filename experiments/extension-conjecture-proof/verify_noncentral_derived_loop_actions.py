"""Verify the nine-dimensional counterexample to derived loop balancing.

QPA computes a minimal resolution and comparison lifting.  We detect the
difference on Ext^2_A(B,B), dual to Tor_2^A(B,B) via the symmetric form on
B=k[x]/(x^2).  No homology or module operations are implemented here.
"""

import argparse
import importlib.metadata
import json
from datetime import datetime
from pathlib import Path

import qpa


RELATIONS = ["xx", "xab", "abx", "aba", "bxa", "bab"]
PROJECTIVE_DIMENSIONS = [[3, 2], [4, 4], [8, 6], [13, 10]]


def matrices_as_strings(matrices):
    return [[[str(value) for value in row] for row in matrix]
            for matrix in matrices]


def verify(field, name):
    quiver = qpa.Quiver(
        ["p", "f"], [("p", "p", "x"), ("p", "f", "a"), ("f", "p", "b")]
    )
    path_algebra = qpa.PathAlgebra(field, quiver)
    relations = []
    for word in RELATIONS:
        value = path_algebra.generator(word[0])
        for letter in word[1:]:
            value = value * path_algebra.generator(letter)
        relations.append(value)
    algebra = path_algebra.quotient(relations)
    assert int(algebra.dimension()) == 9
    quotient = algebra.module_from_integer_matrices(
        [2, 0], [("x", [[0, 1], [0, 0]])]
    )
    action_matrices = [
        [[field.element(value) for value in row] for row in matrix]
        for matrix in [[[0, 1], [0, 0]], [[0]]]
    ]
    loop = quotient.homomorphism_to(quotient, action_matrices)
    resolution = quotient.projective_resolution_complex()
    lifting = loop.comparison_lifting(resolution, resolution)
    dimensions = [resolution.object(i).dimension_vector for i in range(4)]
    assert dimensions == PROJECTIVE_DIMENSIONS, dimensions

    # Hom(P_1,B)=0, so every nonzero degree-two cocycle is nonzero in Ext.
    assert len(resolution.object(1).hom_basis_to(quotient)) == 0
    d3 = resolution.differential(3)
    cokernel = d3.cokernel()
    projection = d3.cokernel_projection()
    cocycles = cokernel.hom_basis_to(quotient)
    assert len(cocycles) == 3
    differences = []
    for cocycle in cocycles:
        representative = projection.compose(cocycle)
        difference = lifting.morphism(2).compose(representative) + (
            -representative.compose(loop)
        )
        assert d3.compose(difference).is_zero
        differences.append(difference)
    nonzero = [difference for difference in differences if not difference.is_zero]
    assert len(nonzero) == 1
    assert nonzero[0].image_module().dimension == 1
    return {
        "field": name,
        "algebra_dimension": 9,
        "projective_dimension_vectors_degrees_0_to_3": dimensions,
        "hom_P1_B_dimension": 0,
        "ext2_B_B_dimension": len(cocycles),
        "loop_action_difference_rank_on_ext2": 1,
        "difference_representatives": [
            matrices_as_strings(difference.vertex_matrices) for difference in differences
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    record = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "engine": "QPA Rust port through Python bindings",
        "qpa_version": importlib.metadata.version("qpa-rust"),
        "module_side": "right",
        "path_product": "traversal order",
        "vertices": ["p", "f"],
        "arrows": [["p", "p", "x"], ["p", "f", "a"], ["f", "p", "b"]],
        "relations": RELATIONS,
        "quotient": "B=A/AfA=k[x]/(x^2)",
        "checks": [
            verify(qpa.Field.rational(), "Q"),
            verify(qpa.Field.prime(2), "GF(2)"),
            verify(qpa.Field.prime(5), "GF(5)"),
        ],
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(record, indent=2) + "\n")
    print(f"Verified noncentral second Tor over Q, GF(2), GF(5); {args.output}")


if __name__ == "__main__":
    main()
