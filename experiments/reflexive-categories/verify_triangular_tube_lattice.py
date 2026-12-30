#!/usr/bin/env python3
"""Check the finite algebra and module calculations in the tube counterexample.

The infinite classification and the complete Boolean lattice are proved in the
research note, not certified by this finite calculation. This program performs
no module search. All algebra and module operations use the QPA Python engine.
"""

from __future__ import annotations

import argparse
import json
import platform
from importlib.metadata import version
from pathlib import Path

import qpa


DEFAULT_CERTIFICATE = Path(
    "data/reflexive-categories/triangular-tube-lattice.json"
)
PRESENTATION = {
    "field": "GF(2)",
    "vertices": ["old", "new"],
    "arrows": [["old", "old", "x"], ["old", "old", "y"], ["new", "old", "a"]],
    "relations": ["x*x", "y*y", "x*y-y*x", "a*x"],
    "modules": "right modules, row action, paths in traversal order",
}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def inputs() -> list[dict]:
    result = []
    for eigenvalue in (0, 1):
        for length in (1, 2, 3):
            operator = [
                [int(i == j) * eigenvalue + int(j == i + 1) for j in range(length)]
                for i in range(length)
            ]
            result.append(
                {
                    "label": f"linear-{eigenvalue}-length-{length}",
                    "primary": f"t+{eigenvalue}",
                    "degree": 1,
                    "length": length,
                    "operator": operator,
                }
            )
    for length, coefficients in ((1, [1, 1]), (2, [1, 0, 1, 0])):
        dimension = len(coefficients)
        operator = [
            [int(j == i + 1) for j in range(dimension)]
            for i in range(dimension)
        ]
        operator[-1] = coefficients
        result.append(
            {
                "label": f"quadratic-length-{length}",
                "primary": "t^2+t+1",
                "degree": 2,
                "length": length,
                "operator": operator,
            }
        )
    return result


def algebra():
    field = qpa.Field.prime(2)
    quiver = qpa.Quiver(PRESENTATION["vertices"], [tuple(arrow) for arrow in PRESENTATION["arrows"]])
    path = qpa.PathAlgebra(field, quiver)
    x, y, a = [path.generator(name) for name in ("x", "y", "a")]
    return path.quotient([x * x, y * y, x * y - y * x, a * x])


def encoded_module(parent, operator: list[list[int]]):
    dimension = len(operator)
    x = [[0] * (2 * dimension) for _ in range(2 * dimension)]
    y = [[0] * (2 * dimension) for _ in range(2 * dimension)]
    for i in range(dimension):
        x[i][dimension + i] = 1
        for j in range(dimension):
            y[i][dimension + j] = operator[i][j]
    return parent.module_from_integer_matrices(
        [2 * dimension, 0], [("x", x), ("y", y)]
    )


def calculate(specifications: list[dict]) -> dict:
    require(specifications == inputs(), "Certificate has unexpected module inputs")
    parent = algebra()
    require(parent.dimension() == "7", "The algebra must have dimension seven")
    projectives = parent.indecomposable_projectives()
    require(
        [p.dimension_vector for p in projectives] == [[4, 0], [2, 1]],
        "Projective dimensions disagree with the triangular presentation",
    )
    modules = [encoded_module(parent, spec["operator"]) for spec in specifications]
    module_results = []
    for spec, module in zip(specifications, modules, strict=True):
        dimension = len(spec["operator"])
        star = module.star()
        double_star = star.star()
        syzygy = module.first_syzygy()
        entry = {
            "label": spec["label"],
            "dimension_vector": module.dimension_vector,
            "star_dimension_vector": star.dimension_vector,
            "double_star_dimension_vector": double_star.dimension_vector,
            "isomorphic_to_double_star": module.isomorphic_to(double_star),
            "syzygy_dimension_vector": syzygy.dimension_vector,
            "isomorphic_to_syzygy": module.isomorphic_to(syzygy),
            "ext1_to_projectives": [module.ext1(p).dimension for p in projectives],
            "stable_end_dimension": module.stable_endomorphism_quotient().range.dimension,
        }
        require(entry["star_dimension_vector"] == [2 * dimension, dimension], spec["label"] + ": star")
        require(entry["double_star_dimension_vector"] == [2 * dimension, 0], spec["label"] + ": double star")
        require(entry["isomorphic_to_double_star"], spec["label"] + ": double star isomorphism")
        require(entry["isomorphic_to_syzygy"], spec["label"] + ": period one")
        require(entry["ext1_to_projectives"] == [0, 0], spec["label"] + ": Ext orthogonality")
        require(entry["stable_end_dimension"] == 2 * dimension, spec["label"] + ": stable End")
        module_results.append(entry)
    hom_dimensions, projective_factor_dimensions, stable_dimensions = [], [], []
    for source_spec, source in zip(specifications, modules, strict=True):
        hom_row, projective_row, stable_row = [], [], []
        for target_spec, target in zip(specifications, modules, strict=True):
            ordinary = len(source.hom_basis_to(target) or [])
            factoring = len(source.hom_factoring_through_projectives_to(target) or [])
            pid_hom = (
                source_spec["degree"] * min(source_spec["length"], target_spec["length"])
                if source_spec["primary"] == target_spec["primary"]
                else 0
            )
            require(
                ordinary == len(source_spec["operator"]) * len(target_spec["operator"]) + pid_hom,
                "Ordinary Hom formula: " + source_spec["label"] + " -> " + target_spec["label"],
            )
            require(
                ordinary - factoring == 2 * pid_hom,
                "Stable Hom formula: " + source_spec["label"] + " -> " + target_spec["label"],
            )
            hom_row.append(ordinary)
            projective_row.append(factoring)
            stable_row.append(ordinary - factoring)
        hom_dimensions.append(hom_row)
        projective_factor_dimensions.append(projective_row)
        stable_dimensions.append(stable_row)
    simple_old, simple_new = parent.simple_modules()
    excluded = parent.module_from_integer_matrices(
        [2, 0], [("x", [[0, 0], [0, 0]]), ("y", [[0, 1], [0, 0]])]
    )
    excluded_results = [
        {
            "label": label,
            "dimension_vector": module.dimension_vector,
            "double_star_dimension_vector": module.star().star().dimension_vector,
        }
        for label, module in (("simple-old", simple_old), ("simple-new", simple_new), ("B/(x)", excluded))
    ]
    require(
        [entry["double_star_dimension_vector"] for entry in excluded_results] == [[3, 1], [0, 0], [6, 2]],
        "Excluded modules have unexpected double duals",
    )
    return {
        "algebra_dimension": 7,
        "projective_dimension_vectors": [p.dimension_vector for p in projectives],
        "modules": module_results,
        "hom_dimensions": hom_dimensions,
        "projective_factor_dimensions": projective_factor_dimensions,
        "stable_hom_dimensions": stable_dimensions,
        "excluded_modules": excluded_results,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--certificate", type=Path, default=DEFAULT_CERTIFICATE)
    parser.add_argument("--write-certificate", action="store_true")
    args = parser.parse_args()
    if args.write_certificate:
        specifications = inputs()
        certificate = {
            "schema": 1,
            "scope": "Eight specified modules over GF(2), their 64 ordered Hom pairs, and three excluded modules; no infinite census or lattice verification",
            "backend": {"package": "qpa-rust", "version": version("qpa-rust"), "python": platform.python_version()},
            "presentation": PRESENTATION,
            "inputs": specifications,
            "results": calculate(specifications),
        }
        args.certificate.parent.mkdir(parents=True, exist_ok=True)
        args.certificate.write_text(json.dumps(certificate, indent=2) + "\n")
        print(f"Wrote checked finite certificate: {args.certificate}")
    else:
        certificate = json.loads(args.certificate.read_text())
        require(certificate["schema"] == 1, "Unknown certificate schema")
        require(certificate["presentation"] == PRESENTATION, "Unexpected algebra presentation")
        require(calculate(certificate["inputs"]) == certificate["results"], "Certificate results disagree with QPA")
        print(f"Verified finite certificate: {args.certificate}")
    print("Scope: 7-dimensional GF(2) algebra; 8 specified modules; 64 Hom pairs; 3 exclusions.")
    print("The unrestricted classification and lattice statement require the symbolic proof.")


if __name__ == "__main__":
    main()
