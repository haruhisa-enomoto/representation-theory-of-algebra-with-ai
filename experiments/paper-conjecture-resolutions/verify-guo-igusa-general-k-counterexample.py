#!/usr/bin/env python3
"""Verify a k=2 counterexample to Guo--Igusa's general-k comparison.

For A=k<x,y>/(x^2,y^2,yxy), the unique simple right module S satisfies

    2-sub-ddell S = 0 < 2-ddell S.

The certificate records exact structural invariants over three finite fields.
The accompanying mathematical note separates the field-independent
sub-derived certificate from the field-specific stable-syzygy decisions.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import qpa


DEFAULT_CERTIFICATE = Path(
    "data/paper-conjecture-resolutions/"
    "guo-igusa-general-k-counterexample.json"
)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def field_from_record(record: dict[str, Any]) -> qpa.Field:
    if record["kind"] == "prime":
        return qpa.Field.prime(int(record["characteristic"]))
    raise ValueError(f"unsupported field record: {record}")


def build_algebra(field: qpa.Field, presentation: dict[str, Any]):
    parent = qpa.PathAlgebra(
        field,
        qpa.Quiver(
            presentation["vertices"],
            [tuple(arrow) for arrow in presentation["arrows"]],
        ),
    )
    x = parent.generator("x")
    y = parent.generator("y")
    algebra = parent.quotient([x * x, y * y, y * x * y])
    return algebra


def one_isomorphism_class(modules: list[qpa.MatrixModule]) -> bool:
    return bool(modules) and all(
        module.isomorphic_to(modules[0]) for module in modules[1:]
    )


def verify_field(
    certificate: dict[str, Any], field_record: dict[str, Any]
) -> dict[str, Any]:
    name = field_record["name"]
    field = field_from_record(field_record)
    expected = certificate["expected"]
    algebra = build_algebra(field, certificate["presentation"])

    basis = algebra.canonical_basis()
    require(basis is not None, f"{name}: no finite canonical basis")
    require(len(basis) == expected["algebra_dimension"], f"{name}: dimension")

    x = algebra.generator("x")
    y = algebra.generator("y")
    xy = x * y
    yx = y * x
    xyx = x * y * x
    expected_basis = [algebra.generator("v"), x, y, xy, yx, xyx]
    require(basis == expected_basis, f"{name}: canonical path basis")

    # These products audit the field-independent quotient calculations.  The
    # stable second-syzygy obstruction itself is decided exactly below.
    require(
        [element * yx for element in basis]
        == [
            yx,
            xyx,
            algebra.zero(),
            algebra.zero(),
            algebra.zero(),
            algebra.zero(),
        ],
        f"{name}: left annihilator of yx",
    )
    require(
        all((element * y).is_zero for element in basis[2:]),
        f"{name}: y is not separated in A/(yx)",
    )
    require(
        [element * xyx for element in basis]
        == [
            xyx,
            algebra.zero(),
            algebra.zero(),
            algebra.zero(),
            algebra.zero(),
            algebra.zero(),
        ],
        f"{name}: left annihilator of xyx",
    )
    require(
        all((element * xy).is_zero for element in basis[1:]),
        f"{name}: xy is not separated in A/(xyx)",
    )

    simples = algebra.simple_modules()
    projectives = algebra.indecomposable_projectives()
    injectives = algebra.indecomposable_injectives()
    require(len(simples) == 1, f"{name}: algebra is not local")
    require(len(projectives) == 1 and len(injectives) == 1, f"{name}: local covers")
    simple = simples[0]
    projective = projectives[0]
    injective = injectives[0]

    require(simple.is_nth_syzygy(1), f"{name}: S is not torsionless")
    require(not simple.is_nth_syzygy(2), f"{name}: S is a second syzygy")

    zero = field.element(0)
    one = field.element(1)
    socle_inclusion = simple.homomorphism_to(
        projective, [[[zero, zero, zero, zero, one, zero]]]
    )
    require(socle_inclusion.is_injective, f"{name}: yx inclusion")
    quotient = socle_inclusion.cokernel()
    require(quotient.dimension == expected["quotient_dimension"], f"{name}: A/(yx)")

    envelope = quotient.injective_envelope()
    injective_square = qpa.MatrixModule.direct_sum([injective, injective])
    require(injective_square is not None, f"{name}: injective square")
    require(
        envelope.range.isomorphic_to(injective_square),
        f"{name}: injective envelope of A/(yx)",
    )
    require(envelope.cokernel().dimension == expected["tail_dimension"], f"{name}: tail")

    omega_injective = injective.first_syzygy()
    omega_injective_parts = omega_injective.decompose()
    require(
        [part.dimension for part in omega_injective_parts]
        == expected["omega_injective_summand_dimensions"],
        f"{name}: Omega(D(A)) decomposition",
    )
    require(
        one_isomorphism_class(omega_injective_parts),
        f"{name}: Omega(D(A)) summands are not one class",
    )

    omega2_simple_parts = simple.nth_syzygy(2).decompose()
    require(
        sorted(part.dimension for part in omega2_simple_parts)
        == expected["omega2_simple_summand_dimensions"],
        f"{name}: Omega^2(S) decomposition",
    )
    matching_parts = [
        part
        for part in omega2_simple_parts
        if part.isomorphic_to(omega_injective_parts[0])
    ]
    require(
        len(matching_parts) == expected["omega2_simple_matching_u_count"],
        f"{name}: copies of U in Omega^2(S)",
    )
    require(
        omega_injective.is_nth_syzygy(2),
        f"{name}: Omega(D(A)) is not a second syzygy",
    )

    return {
        "field": name,
        "algebra_dimension": len(basis),
        "simple_is_second_syzygy": False,
        "quotient_dimension": quotient.dimension,
        "injective_envelope_dimension": envelope.range.dimension,
        "tail_dimension": envelope.cokernel().dimension,
        "omega_injective_summand_dimensions": [
            part.dimension for part in omega_injective_parts
        ],
        "omega2_simple_summand_dimensions": sorted(
            part.dimension for part in omega2_simple_parts
        ),
        "omega2_simple_matching_u_count": len(matching_parts),
    }


def verify(certificate: dict[str, Any]) -> dict[str, Any]:
    require(certificate.get("schema_version") == 1, "unsupported certificate schema")
    require(certificate.get("module_side") == "right", "module-side mismatch")
    require(
        certificate.get("path_multiplication") == "left-to-right",
        "path convention mismatch",
    )
    return {
        "status": "verified",
        "target": certificate["target"],
        "conclusion": "2-sub-ddell(A)=0<2-ddell(A)",
        "fields": [
            verify_field(certificate, field_record)
            for field_record in certificate["fields"]
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("certificate", nargs="?", type=Path, default=DEFAULT_CERTIFICATE)
    args = parser.parse_args()
    certificate = json.loads(args.certificate.read_text(encoding="utf-8"))
    print(json.dumps(verify(certificate), indent=2))


if __name__ == "__main__":
    main()
