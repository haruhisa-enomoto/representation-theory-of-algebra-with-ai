"""Verify the exact matrix calculation for the fiber-product ADR family.

The structural proof recorded in the accompanying note reduces the graded
Cartan matrix of the r-component ADR algebra to

    C_r(t) = U(t) + r Delta(t).

The r=1 matrix is taken from the separately reconstructible QPA certificate.
This verifier extracts Delta, checks its recorded value, expands the
determinant over Z[r,t], and verifies the decisive r=7 signs exactly.
"""

from __future__ import annotations

import json
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[2]
SEED_CERTIFICATE = (
    ROOT
    / "data"
    / "cartan-determinant-proof"
    / "adr-radical-cartan-unit-disk-root.json"
)
FAMILY_CERTIFICATE = (
    ROOT
    / "data"
    / "cartan-determinant-proof"
    / "fiber-adr-positive-roots.json"
)


def polynomial_matrix(rows: list[list[str]], t: sp.Symbol) -> sp.Matrix:
    """Parse a matrix of exact polynomial strings."""

    return sp.Matrix(
        [[sp.sympify(entry, locals={"t": t}) for entry in row] for row in rows]
    )


def compute_payload() -> dict[str, object]:
    """Derive and verify the family determinant and the r=7 witness."""

    t, r = sp.symbols("t r")
    seed = json.loads(SEED_CERTIFICATE.read_text(encoding="utf-8"))
    cartan_one = polynomial_matrix(
        seed["computed"]["graded_Cartan_projective_rows"], t
    )

    triangular = sp.Matrix(
        [
            [1, t, t**2, t**3],
            [0, 1, t, t**2],
            [0, 0, 1, t],
            [0, 0, 0, 1],
        ]
    )
    increment = cartan_one - triangular
    expected_increment = sp.Matrix(
        [
            [
                t**2 + t**3 + t**5 + t**6 + t**8,
                t**3 + t**4 + t**6 + t**7,
                t**4 + t**5,
                0,
            ],
            [
                t + t**2 + t**4 + t**5 + t**7,
                t**2 + t**3 + t**5 + t**6,
                t**3 + t**4,
                0,
            ],
            [
                t + t**3 + t**4 + t**6,
                t + t**2 + t**4 + t**5,
                t**2 + t**3,
                0,
            ],
            [t**2 + t**4, t**2 + t**3, 2 * t, 0],
        ]
    )
    assert all(
        sp.expand(increment[i, j] - expected_increment[i, j]) == 0
        for i in range(4)
        for j in range(4)
    )

    family = triangular + r * increment
    family_determinant = sp.factor(family.det())
    assert family_determinant == 1 - r * t**2 + r * t**3

    seven = family.subs(r, 7)
    seven_determinant = sp.expand(seven.det())
    values = {
        "0": seven_determinant.subs(t, 0),
        "1/2": seven_determinant.subs(t, sp.Rational(1, 2)),
        "2/3": seven_determinant.subs(t, sp.Rational(2, 3)),
        "1": seven_determinant.subs(t, 1),
    }
    assert values == {
        "0": 1,
        "1/2": sp.Rational(1, 8),
        "2/3": -sp.Rational(1, 27),
        "1": 1,
    }
    assert seven.subs(t, 1).det() == 1
    assert sum(seven.subs(t, 1)) == 276

    stringify = lambda matrix: [  # noqa: E731
        [str(sp.expand(entry)) for entry in row] for row in matrix.tolist()
    ]
    return {
        "seed_certificate": str(SEED_CERTIFICATE.relative_to(ROOT)),
        "triangular_part": stringify(triangular),
        "single_component_increment": stringify(increment),
        "family_formula": "C_r(t)=U(t)+r*Delta(t)",
        "family_determinant": str(family_determinant),
        "seven_component_witness": {
            "base_dimension": 36,
            "ADR_dimension": 276,
            "graded_Cartan_matrix": stringify(seven),
            "graded_Cartan_determinant": str(seven_determinant),
            "ordinary_Cartan_determinant": int(seven.subs(t, 1).det()),
            "determinant_values": {
                point: str(value) for point, value in values.items()
            },
            "positive_root_intervals": ["(1/2,2/3)", "(2/3,1)"],
        },
    }


def main() -> None:
    certificate = json.loads(FAMILY_CERTIFICATE.read_text(encoding="utf-8"))
    actual = compute_payload()
    if actual != certificate["computed"]:
        raise AssertionError(
            "computed payload differs from the checked certificate"
        )
    print(
        json.dumps(
            {
                "certificate": str(FAMILY_CERTIFICATE.relative_to(ROOT)),
                "family_determinant": actual["family_determinant"],
                "positive_root_intervals": actual[
                    "seven_component_witness"
                ]["positive_root_intervals"],
                "verified": True,
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
