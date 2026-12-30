#!/usr/bin/env python3
"""Verify a smooth derived-invariance counterexample for tau-Hochschild theory.

Let H be the path algebra of the outward-oriented Dynkin quiver D4 and let

    T = S_1 + M_{1} + M_{1,3} + M_{1,4},

where M_S has a one-dimensional space at the central vertex and at the leaves
in S, with identity maps on the corresponding arrows.  The script verifies
that T is a classical tilting right H-module, presents End_H(T) as the
commutative-diamond algebra, and evaluates the degree-one formulas of
Cibils--Lanzilotta--Marcos--Solotar.
"""

from __future__ import annotations

import argparse
import json
import platform
from pathlib import Path

import qpa


def expect(label: str, actual, expected) -> None:
    if actual != expected:
        raise RuntimeError(f"{label}: expected {expected!r}, got {actual!r}")


def build(field: qpa.Field):
    quiver = qpa.Quiver(
        ["v1", "v2", "v3", "v4"],
        [("v2", "v1", "a"), ("v2", "v3", "b"), ("v2", "v4", "c")],
    )
    hereditary = qpa.PathAlgebra(field, quiver)

    simple_leaf = hereditary.module_from_integer_matrices([1, 0, 0, 0], [])
    branch_one = hereditary.module_from_integer_matrices(
        [1, 1, 0, 0], [("a", [[1]])]
    )
    branch_one_three = hereditary.module_from_integer_matrices(
        [1, 1, 1, 0], [("a", [[1]]), ("b", [[1]])]
    )
    branch_one_four = hereditary.module_from_integer_matrices(
        [1, 1, 0, 1], [("a", [[1]]), ("c", [[1]])]
    )
    return hereditary, [simple_leaf, branch_one, branch_one_three, branch_one_four]


def peirce_dimensions(algebra) -> list[list[int]]:
    # For right modules, the j-component of e_i A is e_i A e_j.
    return [
        list(map(int, projective.dimension_vector))
        for projective in algebra.indecomposable_projectives()
    ]


def tau_degree_one_dimensions(
    algebra, *, center_dimension: int, hh_zero_dimension: int
) -> tuple[int, int, list[list[int]]]:
    """Evaluate CLMS, Corollary 4.10, in QPA's path conventions.

    QPA multiplies paths from left to right, so an arrow ``source -> target``
    lies in ``e_source A e_target``. CLMS use the opposite path-product
    notation, in which the same arrow lies in ``e_target A e_source``.
    """

    peirce = peirce_dimensions(algebra)
    rank = len(peirce)
    diagonal = sum(peirce[index][index] for index in range(rank))
    adjacency = algebra.quiver.adjacency_matrix
    cohomological_arrow_sum = 0
    homological_arrow_sum = 0
    # QPA adjacency[source][target] counts arrows source -> target.
    for source in range(rank):
        for target in range(rank):
            multiplicity = int(adjacency[source][target])
            cohomological_arrow_sum += multiplicity * peirce[source][target]
            homological_arrow_sum += multiplicity * peirce[target][source]
    return (
        center_dimension - diagonal + cohomological_arrow_sum,
        hh_zero_dimension - diagonal + homological_arrow_sum,
        peirce,
    )


def verify(field: qpa.Field, field_name: str) -> dict[str, object]:
    hereditary, summands = build(field)
    expect(
        "hereditary dimension",
        sum(projective.dimension for projective in hereditary.indecomposable_projectives()),
        7,
    )
    expect(
        "hereditary quiver adjacency",
        hereditary.quiver.adjacency_matrix,
        [[0, 0, 0, 0], [1, 0, 1, 1], [0, 0, 0, 0], [0, 0, 0, 0]],
    )
    expect(
        "summand dimension vectors",
        [list(module.dimension_vector) for module in summands],
        [[1, 0, 0, 0], [1, 1, 0, 0], [1, 1, 1, 0], [1, 1, 0, 1]],
    )
    expect(
        "summand projective dimensions",
        [module.projective_dimension(4) for module in summands],
        [0, 1, 1, 1],
    )
    ext_one = [
        [left.ext1(right).dimension for right in summands] for left in summands
    ]
    expect("tilting Ext1 matrix", ext_one, [[0] * 4 for _ in range(4)])
    total = qpa.MatrixModule.direct_sum(summands)
    if total is None or total.tilting(4) is None:
        raise RuntimeError("the displayed module was not recognized as tilting")

    converted = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(
        summands, 8
    )
    if converted.relations_may_be_incomplete or converted.quotient_algebra is None:
        raise RuntimeError("incomplete endomorphism-algebra presentation")
    diamond = converted.quotient_algebra
    expect("endomorphism dimension", int(diamond.dimension()), 9)
    expect(
        "endomorphism quiver adjacency",
        diamond.quiver.adjacency_matrix,
        [[0, 0, 1, 1], [0, 0, 0, 0], [0, 1, 0, 0], [0, 1, 0, 0]],
    )
    expect("number of diamond relations", len(diamond.relations), 1)
    expect("diamond global dimension", diamond.global_dimension_bounded(3), "2")
    expect("diamond center dimension", int(diamond.centre().dimension), 1)

    hereditary_tau = tau_degree_one_dimensions(
        hereditary, center_dimension=1, hh_zero_dimension=4
    )
    diamond_tau = tau_degree_one_dimensions(
        diamond, center_dimension=1, hh_zero_dimension=4
    )
    expect("hereditary tau degree one", hereditary_tau[:2], (0, 0))
    expect("diamond tau degree one", diamond_tau[:2], (1, 0))
    expect(
        "hereditary Peirce dimensions",
        hereditary_tau[2],
        [[1, 0, 0, 0], [1, 1, 1, 1], [0, 0, 1, 0], [0, 0, 0, 1]],
    )
    expect(
        "diamond Peirce dimensions",
        diamond_tau[2],
        [[1, 1, 1, 1], [0, 1, 0, 0], [0, 1, 1, 0], [0, 1, 0, 1]],
    )

    return {
        "field": field_name,
        "module_side": "right",
        "hereditary": {
            "quiver": "v2->v1, v2->v3, v2->v4",
            "dimension": 7,
            "global_dimension": 1,
            "tau_HH_cohomology_degree_1": hereditary_tau[0],
            "tau_HH_homology_degree_1": hereditary_tau[1],
            "peirce_dimensions": hereditary_tau[2],
        },
        "tilting_module": {
            "dimension_vectors": [list(module.dimension_vector) for module in summands],
            "projective_dimensions": [
                module.projective_dimension(4) for module in summands
            ],
            "Ext1_matrix": ext_one,
        },
        "endomorphism_algebra": {
            "dimension": 9,
            "global_dimension": 2,
            "quiver_adjacency_qpa_source_by_target": diamond.quiver.adjacency_matrix,
            "relations": [str(relation) for relation in diamond.relations],
            "tau_HH_cohomology_degree_1": diamond_tau[0],
            "tau_HH_homology_degree_1": diamond_tau[1],
            "peirce_dimensions": diamond_tau[2],
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    certificate = {
        "schema": "tau-hochschild-derived-invariance-counterexample-v1",
        "engine": {
            "name": "qpa Python binding to the source-faithful Rust QPA port",
            "package": "qpa-rust",
            "version": "0.1.0",
            "python": platform.python_version(),
        },
        "cases": [
            verify(qpa.Field.prime(2), "GF(2)"),
            verify(qpa.Field.rational(), "Q"),
        ],
    }
    rendered = json.dumps(certificate, indent=2, sort_keys=True)
    if args.output is not None:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
