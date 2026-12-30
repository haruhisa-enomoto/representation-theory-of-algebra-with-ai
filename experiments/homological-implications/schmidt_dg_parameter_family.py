#!/usr/bin/env python3
"""Check integer data for the Schmidt compact-DG-module parameter family.

This is a finite combinatorial certificate, not a DG-module implementation.
The accompanying symbolic proof establishes the orbit classification and the
dimension formulas.  No algebra/module operations or numerical approximations
are performed here, and there is no discovery search in this program.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import platform


DEFAULT = Path(
    "data/homological-implications/schmidt-dg-parameter-family/certificate.json"
)


def expected_certificate() -> dict:
    p = [3, 0, 0, 3, 1, 0, 1] * 4
    arrows = []
    for source, multiplicity in enumerate(p):
        for distance, representative in (
            (3, "top_to_top"),
            (4, "bottom_to_top"),
        ):
            target = source - distance
            if target >= 0 and multiplicity and p[target]:
                arrows.append(
                    {
                        "source": source,
                        "target": target,
                        "representative": representative,
                        "rows": p[target],
                        "columns": multiplicity,
                    }
                )
    generator_dimensions = []
    for degree in range(-1, len(p)):
        top = p[degree] if 0 <= degree < len(p) else 0
        bottom = p[degree + 1] if 0 <= degree + 1 < len(p) else 0
        if top + bottom:
            generator_dimensions.append([degree, top + bottom])
    return {
        "schema": "schmidt-dg-parameter-family-v1",
        "field": "C",
        "algebra": {"generator": "x", "degree": 2, "relation": "x^3=0"},
        "multiplicities": p,
        "graded_generator_dimensions": generator_dimensions,
        "parameter_blocks": arrows,
        "expected": {
            "multiplicity_sum": 32,
            "square_sum": 80,
            "adjacent_product_sum": 21,
            "distance_three_product_sum": 57,
            "distance_four_product_sum": 48,
            "free_generator_count": 64,
            "underlying_complex_total_dimension": 192,
            "parameter_space_dimension": 105,
            "change_of_basis_group_dimension": 101,
            "orbit_codimension_lower_bound": 4,
        },
    }


def check(certificate: dict) -> list[str]:
    checks = []

    def require(condition: bool, label: str) -> None:
        if not condition:
            raise ValueError(f"Certificate failed: {label}")
        checks.append(label)

    witness = expected_certificate()
    require(certificate["schema"] == witness["schema"], "schema")
    require(certificate["field"] == "C", "coefficient-field declaration")
    require(certificate["algebra"] == witness["algebra"], "DG-algebra declaration")
    p = certificate["multiplicities"]
    require(p == [3, 0, 0, 3, 1, 0, 1] * 4, "fixed multiplicity vector")
    require(all(type(v) is int and v >= 0 for v in p), "nonnegative integer multiplicities")
    require(
        certificate["graded_generator_dimensions"]
        == witness["graded_generator_dimensions"],
        "graded generator dimensions",
    )
    require(
        certificate["parameter_blocks"] == witness["parameter_blocks"],
        "parameter-block list",
    )
    expected = certificate["expected"]
    sums = {
        "multiplicity_sum": sum(p),
        "square_sum": sum(v * v for v in p),
        "adjacent_product_sum": sum(a * b for a, b in zip(p, p[1:])),
        "distance_three_product_sum": sum(a * b for a, b in zip(p, p[3:])),
        "distance_four_product_sum": sum(a * b for a, b in zip(p, p[4:])),
    }
    for key, value in sums.items():
        require(value == expected[key] == witness["expected"][key], key)
    free_rank = 2 * sums["multiplicity_sum"]
    require(free_rank == expected["free_generator_count"] == 64, "f equals 64 by the proof's formula")
    require(
        sum(n for _, n in certificate["graded_generator_dimensions"]) == free_rank,
        "graded free rank agrees",
    )
    require(3 * free_rank == expected["underlying_complex_total_dimension"] == 192, "underlying vector-space dimension")
    parameter_dimension = (
        sums["distance_three_product_sum"] + sums["distance_four_product_sum"]
    )
    require(
        parameter_dimension == expected["parameter_space_dimension"] == 105,
        "parameter-space dimension",
    )
    require(
        sum(block["rows"] * block["columns"] for block in certificate["parameter_blocks"])
        == parameter_dimension,
        "parameter blocks account for all 105 coordinates",
    )
    group_dimension = sums["square_sum"] + sums["adjacent_product_sum"]
    require(
        group_dimension == expected["change_of_basis_group_dimension"] == 101,
        "change-of-basis group dimension",
    )
    require(
        parameter_dimension - group_dimension
        == expected["orbit_codimension_lower_bound"] == 4,
        "positive orbit codimension bound",
    )
    return checks


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--certificate", type=Path, default=DEFAULT)
    parser.add_argument("--write-certificate", action="store_true")
    args = parser.parse_args()
    if args.write_certificate:
        args.certificate.parent.mkdir(parents=True, exist_ok=True)
        args.certificate.write_text(
            json.dumps(expected_certificate(), indent=2, ensure_ascii=False) + "\n"
        )
    raw = args.certificate.read_bytes()
    checks = check(json.loads(raw))
    print(
        json.dumps(
            {
                "status": "passed",
                "checks": len(checks),
                "verified_scope": "fixed-vector integer dimension counts only",
                "python": platform.python_version(),
                "backend": "Python standard-library exact integer arithmetic",
                "certificate": str(args.certificate),
                "sha256": hashlib.sha256(raw).hexdigest(),
                "f": 64,
                "parameter_dimension": 105,
                "group_dimension": 101,
                "orbit_codimension_lower_bound": 4,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
