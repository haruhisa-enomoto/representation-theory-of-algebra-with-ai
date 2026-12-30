#!/usr/bin/env python3
"""Reproduce the E8 trivial-extension precluster counterexample in Python QPA."""

from __future__ import annotations

import argparse
import json
import platform
from pathlib import Path
from typing import Callable

import qpa
from sympy import Matrix


VERTICES = [f"v{i}" for i in range(1, 9)]
ARROWS = [
    ("v1", "v3", "a13"),
    ("v4", "v3", "a43"),
    ("v4", "v2", "a42"),
    ("v4", "v5", "a45"),
    ("v6", "v5", "a65"),
    ("v6", "v7", "a67"),
    ("v8", "v7", "a87"),
]
EXPECTED_CARTAN = [
    [2, 0, 1, 0, 0, 0, 0, 0],
    [0, 2, 0, 1, 0, 0, 0, 0],
    [1, 0, 2, 1, 0, 0, 0, 0],
    [0, 1, 1, 2, 1, 0, 0, 0],
    [0, 0, 0, 1, 2, 1, 0, 0],
    [0, 0, 0, 0, 1, 2, 1, 0],
    [0, 0, 0, 0, 0, 1, 2, 1],
    [0, 0, 0, 0, 0, 0, 1, 2],
]


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def field_factories() -> dict[str, Callable[[], qpa.Field]]:
    return {
        "Q": qpa.Field.rational,
        "GF2": lambda: qpa.Field.prime(2),
        "GF5": lambda: qpa.Field.prime(5),
    }


def verify_field(field_name: str) -> dict[str, object]:
    field = field_factories()[field_name]()
    quiver = qpa.Quiver(VERTICES, ARROWS)
    path_algebra = qpa.PathAlgebra(field, quiver)
    hereditary = qpa.QuiverAlgebra.from_path_algebra(path_algebra)
    trivial_extension = hereditary.trivial_extension()
    quotient = trivial_extension.quotient_algebra
    require(quotient is not None, "QPA did not return a quotient presentation")

    hereditary_cartan = hereditary.cartan_matrix()
    cartan = trivial_extension.cartan_matrix()
    dimension = int(quotient.dimension())
    determinant = int(Matrix(cartan).det())
    is_selfinjective = trivial_extension.is_selfinjective_algebra()
    gorenstein_dimension = quotient.gorenstein_dimension_bounded(0)
    dominant_dimension = quotient.dominant_dimension_bounded(2)
    global_dimension_test = quotient.global_dimension_bounded(2)

    projectives = quotient.indecomposable_projectives()
    injectives = quotient.indecomposable_injectives()
    projective_injective_matches = [
        [projective.isomorphic_to(injective) for injective in injectives]
        for projective in projectives
    ]
    identity_matches = [
        [row == column for column in range(8)] for row in range(8)
    ]

    hereditary_transpose_sum = [
        [
            hereditary_cartan[row][column]
            + hereditary_cartan[column][row]
            for column in range(8)
        ]
        for row in range(8)
    ]

    require(dimension == 30, f"dimension changed over {field_name}")
    require(cartan == EXPECTED_CARTAN, f"Cartan matrix changed over {field_name}")
    require(
        cartan == hereditary_transpose_sum,
        f"C(T(H)) != C(H) + C(H)^T over {field_name}",
    )
    require(determinant == 1, f"Cartan determinant changed over {field_name}")
    require(is_selfinjective, f"trivial extension is not self-injective over {field_name}")
    require(
        gorenstein_dimension == 0,
        f"Gorenstein dimension is not zero over {field_name}",
    )
    require(
        dominant_dimension == "infinity",
        f"dominant dimension is not infinite over {field_name}",
    )
    require(
        global_dimension_test == "exceeds_bound",
        f"global dimension did not exceed two over {field_name}",
    )
    require(
        projective_injective_matches == identity_matches,
        f"projective-injective matching changed over {field_name}",
    )

    return {
        "field": field_name,
        "dimension": dimension,
        "hereditary_cartan": hereditary_cartan,
        "trivial_extension_cartan": cartan,
        "cartan_determinant": determinant,
        "is_selfinjective": is_selfinjective,
        "gorenstein_dimension_bounded_0": gorenstein_dimension,
        "dominant_dimension_bounded_2": dominant_dimension,
        "global_dimension_bounded_2": global_dimension_test,
        "projective_injective_isomorphism_matrix": projective_injective_matches,
    }


def arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--fields",
        nargs="+",
        choices=tuple(field_factories()),
        default=["Q", "GF2", "GF5"],
        help="exact coefficient fields to check (default: Q GF2 GF5)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        help="optional path for the machine-readable JSON certificate",
    )
    return parser.parse_args()


def main() -> None:
    args = arguments()
    records = [verify_field(field_name) for field_name in args.fields]
    output = {
        "construction": {
            "vertices": VERTICES,
            "arrows_in_qpa_source_target_name_order": ARROWS,
            "hereditary_algebra": "H=kQ",
            "algebra": "A=T(H)",
            "module": "M={}_A A",
            "endomorphism_algebra": "B=End_A(M)=A^op",
        },
        "software": {
            "python": platform.python_version(),
            "qpa_module": str(Path(qpa.__file__).resolve()),
        },
        "deterministic": True,
        "records": records,
        "formal_conclusion": {
            "precluster": (
                "A is symmetric, hence B=A^op is self-injective with "
                "injective dimension 0 and dominant dimension infinity"
            ),
            "not_2_cluster_tilting": (
                "M=A is projective-injective, so both Ext^1 orthogonals are "
                "all of mod(A), while dim(A)=30>8 makes A nonsemisimple and "
                "add(A) is not all of mod(A)"
            ),
        },
    }

    if args.output is not None:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(
            json.dumps(output, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )

    fields = ", ".join(args.fields)
    print(f"verified E8 trivial extension over {fields}")
    print("dim A = 30, det C(A) = 1, A self-injective, domdim A = infinity")
    if args.output is not None:
        print(f"wrote {args.output}")


if __name__ == "__main__":
    main()
