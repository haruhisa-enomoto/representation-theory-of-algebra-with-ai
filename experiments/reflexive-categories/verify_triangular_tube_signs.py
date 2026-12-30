#!/usr/bin/env python3
"""Audit the exterior and commutative seven-dimensional algebras over GF(3).

This checks eight specified modules and their 64 ordered Hom pairs for each
algebra. The infinite approximation and lattice statements require the proof.
All algebra and module operations use the QPA Python engine.
"""

from __future__ import annotations

import argparse
import json
import platform
from importlib.metadata import version
from pathlib import Path

import qpa


DEFAULT_CERTIFICATE = Path("data/reflexive-categories/triangular-tube-signs.json")
PRESENTATION = {
    "field": "GF(3)",
    "vertices": ["old", "new"],
    "arrows": [["old", "old", "x"], ["old", "old", "y"], ["new", "old", "a"]],
    "common_relations": ["x*x", "y*y", "a*x"],
    "exterior_relation": "x*y+y*x",
    "commutative_relation": "x*y-y*x",
    "modules": "right modules, row action, paths in traversal order",
}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def inputs() -> list[dict]:
    specifications = []
    for eigenvalue in (0, 1, -1):
        for length in (1, 2):
            operator = [
                [eigenvalue * int(i == j) + int(j == i + 1) for j in range(length)]
                for i in range(length)
            ]
            specifications.append({
                "label": f"linear-{eigenvalue}-length-{length}",
                "primary": f"linear-{eigenvalue}",
                "sign_primary": f"linear-{-eigenvalue}",
                "degree": 1,
                "length": length,
                "operator": operator,
            })
    for length, last_row in ((1, [-1, 0]), (2, [-1, 0, -2, 0])):
        dimension = len(last_row)
        operator = [[int(j == i + 1) for j in range(dimension)] for i in range(dimension)]
        operator[-1] = last_row
        specifications.append({
            "label": f"quadratic-length-{length}",
            "primary": "t^2+1",
            "sign_primary": "t^2+1",
            "degree": 2,
            "length": length,
            "operator": operator,
        })
    return specifications


def encoded_module(parent, operator: list[list[int]]):
    dimension = len(operator)
    x = [[0] * (2 * dimension) for _ in range(2 * dimension)]
    y = [[0] * (2 * dimension) for _ in range(2 * dimension)]
    for i in range(dimension):
        x[i][dimension + i] = 1
        for j in range(dimension):
            y[i][dimension + j] = operator[i][j]
    return parent.module_from_integer_matrices([2 * dimension, 0], [("x", x), ("y", y)])


def calculate(specifications: list[dict], exterior: bool) -> dict:
    require(specifications == inputs(), "Unexpected module inputs")
    quiver = qpa.Quiver(PRESENTATION["vertices"], [tuple(a) for a in PRESENTATION["arrows"]])
    path = qpa.PathAlgebra(qpa.Field.prime(3), quiver)
    x, y, a = [path.generator(name) for name in ("x", "y", "a")]
    relation = x * y + y * x if exterior else x * y - y * x
    parent = path.quotient([x * x, y * y, relation, a * x])
    require(parent.dimension() == "7", "Wrong algebra dimension")
    projectives = parent.indecomposable_projectives()
    require([p.dimension_vector for p in projectives] == [[4, 0], [2, 1]], "Wrong projectives")
    modules = [encoded_module(parent, spec["operator"]) for spec in specifications]
    module_results = []
    for spec, module in zip(specifications, modules, strict=True):
        dimension = len(spec["operator"])
        dual = module.star()
        double_dual = dual.star()
        syzygy = module.first_syzygy()
        expected_syzygy = module if exterior else encoded_module(
            parent, [[-entry for entry in row] for row in spec["operator"]]
        )
        entry = {
            "label": spec["label"],
            "dimension_vector": module.dimension_vector,
            "star_dimension_vector": dual.dimension_vector,
            "double_star_dimension_vector": double_dual.dimension_vector,
            "isomorphic_to_double_star": module.isomorphic_to(double_dual),
            "syzygy_is_expected": syzygy.isomorphic_to(expected_syzygy),
            "isomorphic_to_syzygy": module.isomorphic_to(syzygy),
            "ext1_to_projectives": [module.ext1(p).dimension for p in projectives],
        }
        require(entry["star_dimension_vector"] == [2 * dimension, dimension], spec["label"] + ": star")
        require(entry["double_star_dimension_vector"] == [2 * dimension, 0], spec["label"] + ": double star")
        require(entry["isomorphic_to_double_star"], spec["label"] + ": double dual isomorphism")
        require(entry["syzygy_is_expected"], spec["label"] + ": signed syzygy")
        require(entry["isomorphic_to_syzygy"] == (exterior or spec["primary"] == spec["sign_primary"]), spec["label"] + ": period one")
        require(entry["ext1_to_projectives"] == [0, 0], spec["label"] + ": Ext to projectives")
        module_results.append(entry)
    hom_dimensions, factor_dimensions, stable_dimensions = [], [], []
    for source_spec, source in zip(specifications, modules, strict=True):
        hom_row, factor_row, stable_row = [], [], []
        for target_spec, target in zip(specifications, modules, strict=True):
            ordinary = len(source.hom_basis_to(target) or [])
            factoring = len(source.hom_factoring_through_projectives_to(target) or [])
            ordinary_pid = (
                source_spec["degree"] * min(source_spec["length"], target_spec["length"])
                if source_spec["primary"] == target_spec["primary"] else 0
            )
            ext_primary = source_spec["primary"] if exterior else source_spec["sign_primary"]
            ext_pid = (
                source_spec["degree"] * min(source_spec["length"], target_spec["length"])
                if ext_primary == target_spec["primary"] else 0
            )
            label = source_spec["label"] + " -> " + target_spec["label"]
            require(ordinary == len(source_spec["operator"]) * len(target_spec["operator"]) + ordinary_pid, "Ordinary Hom: " + label)
            require(ordinary - factoring == ordinary_pid + ext_pid, "Signed stable Hom: " + label)
            hom_row.append(ordinary)
            factor_row.append(factoring)
            stable_row.append(ordinary - factoring)
        hom_dimensions.append(hom_row)
        factor_dimensions.append(factor_row)
        stable_dimensions.append(stable_row)
    return {
        "algebra_dimension": 7,
        "projective_dimension_vectors": [p.dimension_vector for p in projectives],
        "modules": module_results,
        "hom_dimensions": hom_dimensions,
        "projective_factor_dimensions": factor_dimensions,
        "stable_hom_dimensions": stable_dimensions,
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
            "scope": "GF(3), two algebras, eight specified modules each, 128 ordered Hom pairs in total; no infinite census or lattice verification",
            "backend": {"package": "qpa-rust", "version": version("qpa-rust"), "python": platform.python_version()},
            "presentation": PRESENTATION,
            "inputs": specifications,
            "results": {"exterior": calculate(specifications, True), "commutative": calculate(specifications, False)},
        }
        args.certificate.parent.mkdir(parents=True, exist_ok=True)
        args.certificate.write_text(json.dumps(certificate, indent=2) + "\n")
        print(f"Wrote checked finite certificate: {args.certificate}")
    else:
        certificate = json.loads(args.certificate.read_text())
        require(certificate["schema"] == 1, "Unknown schema")
        require(certificate["presentation"] == PRESENTATION, "Unexpected presentations")
        for label, exterior in (("exterior", True), ("commutative", False)):
            require(calculate(certificate["inputs"], exterior) == certificate["results"][label], label + ": certificate mismatch")
        print(f"Verified finite certificate: {args.certificate}")
    print("Scope: two GF(3) algebras, eight modules each, 128 ordered Hom pairs.")


if __name__ == "__main__":
    main()
