#!/usr/bin/env python3
"""Certify the hereditary D4 obstruction to pointwise liftability transport.

The smaller algebra B is the inward hereditary A3 algebra on the ordinary
quiver 0 -> 1 <- 2 (right-module convention).  Its indecomposables are
ordered

    P0, P1, P2, I0, I1, I2.

The almost-split sequence ending in I1 is

    0 -> P1 -> P0 + P2 -> I1 -> 0.

The one-point extension A=B[P1] is the inward hereditary D4 algebra.  The
new-projective trace sequence in A restricts to the displayed A3 sequence,
so its Q liftability functor is rad_B(-,I1).  This script verifies its Hom
profile, the length-two minimal coordinate resolution of its pointwise dual,
and the Hom facts used in the naturality proof that the dual cannot embed in
any covariant representable functor.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


LABELS = ("P0", "P1", "P2", "I0", "I1", "I2")

# H[X][Y] = dim Hom_B(X,Y).
H = (
    (1, 0, 0, 1, 1, 0),
    (1, 1, 1, 0, 1, 0),
    (0, 0, 1, 0, 1, 1),
    (0, 0, 0, 1, 0, 0),
    (0, 0, 0, 1, 1, 1),
    (0, 0, 0, 0, 0, 1),
)

# The AR Euler/mesh matrix H^{-1}; column I1 is the mesh
# [I1]+[P1]-[P0]-[P2].
K = (
    (1, 0, 0, 0, -1, 1),
    (-1, 1, -1, 0, 1, 0),
    (0, 0, 1, 1, -1, 0),
    (0, 0, 0, 1, 0, 0),
    (0, 0, 0, -1, 1, -1),
    (0, 0, 0, 0, 0, 1),
)


def matmul(left: tuple[tuple[int, ...], ...], right: tuple[tuple[int, ...], ...]):
    return tuple(
        tuple(sum(a * b for a, b in zip(row, col)) for col in zip(*right))
        for row in left
    )


def add(*vectors: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(sum(entries) for entries in zip(*vectors))


def sub(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(a - b for a, b in zip(left, right))


def certificate() -> dict[str, object]:
    identity = tuple(
        tuple(int(i == j) for j in range(len(LABELS)))
        for i in range(len(LABELS))
    )
    assert matmul(H, K) == identity
    assert matmul(K, H) == identity

    p0, p1, p2, i0, i1, i2 = range(6)

    # F=rad_B(-,I1).  Directed Schurity makes rad End(I1)=0.
    q_profile = tuple(H[x][i1] if x != i1 else 0 for x in range(6))
    assert q_profile == (1, 1, 1, 0, 0, 0)

    # Evaluation Hom(P1,-) is pointwise dual to Hom(-,I1).  The annihilator
    # of rad(-,I1) is the one-dimensional factor-through-I1 subfunctor,
    # supported only at I1.  Hence D rad(-,I1) is the displayed quotient.
    factor_through_i1 = (0, 0, 0, 0, 1, 0)
    dual_profile = sub(H[p1], factor_through_i1)
    assert dual_profile == q_profile

    # The injective characteristic 0 -> P1 -> I1 -> I0+I2 -> 0 yields
    # the minimal covariant-representable resolution
    #   0 -> Hom(I0+I2,-) -> Hom(I1,-) -> Hom(P1,-) -> D F -> 0.
    resolution_euler = add(
        H[p1],
        tuple(-x for x in H[i1]),
        H[i0],
        H[i2],
    )
    assert resolution_euler == dual_profile

    # Naturality obstruction.  P1 is the only indecomposable mapping to P1,
    # and Hom(P1,I1) is nonzero.  Thus every nonzero M->P1 from an additive
    # generator is split epic, and its composite with P1->I1 is nonzero.
    # A functor nonzero at P1 but zero at I1 cannot embed in Hom(M,-).
    sources_to_p1 = tuple(x for x in range(6) if H[x][p1])
    assert sources_to_p1 == (p1,)
    assert H[p1][i1] == 1
    assert dual_profile[p1] == 1 and dual_profile[i1] == 0

    dimension_vectors = {
        "P0": (1, 1, 0),
        "P1": (0, 1, 0),
        "P2": (0, 1, 1),
        "I0": (1, 0, 0),
        "I1": (1, 1, 1),
        "I2": (0, 0, 1),
    }
    middle = tuple(
        a + b for a, b in zip(dimension_vectors["P0"], dimension_vectors["P2"])
    )
    quotient = tuple(
        a - b for a, b in zip(middle, dimension_vectors["P1"])
    )
    assert quotient == dimension_vectors["I1"]

    return {
        "conventions": {
            "field": "arbitrary field for the displayed hereditary split control",
            "modules": "finite-dimensional right modules",
            "hom_matrix": "H[X][Y] = dim Hom_B(X,Y)",
            "ordinary_quiver_B": "0 -> 1 <- 2",
            "one_point_extension_A": "B[P1], ordinary quiver inward D4",
        },
        "labels": LABELS,
        "hom_matrix": H,
        "mesh_matrix": K,
        "ar_sequence": ["P1", ["P0", "P2"], "I1"],
        "q_liftability_functor": "rad_B(-,I1)",
        "q_profile_and_pointwise_dual_profile": q_profile,
        "factor_through_I1_profile": factor_through_i1,
        "minimal_coordinate_resolution": [
            "0",
            "Hom_B(I0+I2,-)",
            "Hom_B(I1,-)",
            "Hom_B(P1,-)",
            "D rad_B(-,I1)",
            "0",
        ],
        "minimal_resolution_euler_profile": resolution_euler,
        "nonembedding_certificate": {
            "only_indec_source_mapping_to_P1": "P1",
            "dim_Hom_P1_I1": H[p1][i1],
            "dual_value_at_P1": dual_profile[p1],
            "dual_value_at_I1": dual_profile[i1],
            "conclusion": "D rad_B(-,I1) is not a subfunctor of any representable Hom_B(M,-)",
        },
        "d4_trace_construction": {
            "new_projective": "Pa=(k,P1,id)",
            "mixed_target": "Y=(k,P0+P2,alpha), alpha the AR monomorphism",
            "trace_sequence": "0 -> Pa -> Y -> i(I1) -> 0",
            "restricted_sequence": "0 -> P1 -> P0+P2 -> I1 -> 0",
            "dimension_vector_Y": (1, *middle),
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = certificate()
    rendered = json.dumps(result, indent=2) + "\n"
    if args.output is None:
        print(rendered, end="")
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered)


if __name__ == "__main__":
    main()
