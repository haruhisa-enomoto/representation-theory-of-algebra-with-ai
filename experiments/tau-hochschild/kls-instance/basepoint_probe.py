"""Certify base-point-freeness of the recorded GF(41) KLS minimax net."""

from __future__ import annotations

import math
import runpy
import subprocess
from pathlib import Path

from sympy import GF, Poly, symbols


BUILD = Path(__file__).with_name("build.py")
PRIME = 41
SEED = 260800177
DEGREE = 16
MULTIPLICITY = 5


def signed(value: int) -> int:
    value %= PRIME
    return value if value <= PRIME // 2 else value - PRIME


def singular_polynomial(row: tuple[int, ...], monomials: tuple) -> str:
    terms: list[str] = []
    for coefficient, (x_degree, y_degree) in zip(row, monomials, strict=True):
        coefficient = signed(coefficient)
        if not coefficient:
            continue
        z_degree = DEGREE - x_degree - y_degree
        factors = []
        for name, exponent in (("x", x_degree), ("y", y_degree), ("z", z_degree)):
            if exponent == 1:
                factors.append(name)
            elif exponent > 1:
                factors.append(f"{name}^{exponent}")
        monomial = "*".join(factors) or "1"
        terms.append(f"({coefficient})*{monomial}")
    return "+".join(terms)


def leading_jet(
    row: tuple[int, ...], monomials: tuple, point: tuple[int, int]
) -> Poly:
    u, v = symbols("u v")
    x_value, y_value = point
    expression = 0
    for coefficient, (x_degree, y_degree) in zip(row, monomials, strict=True):
        for u_degree in range(x_degree + 1):
            v_degree = MULTIPLICITY - u_degree
            if not 0 <= v_degree <= y_degree:
                continue
            scalar = (
                coefficient
                * math.comb(x_degree, u_degree)
                * pow(x_value, x_degree - u_degree, PRIME)
                * math.comb(y_degree, v_degree)
                * pow(y_value, y_degree - v_degree, PRIME)
            ) % PRIME
            expression += scalar * u**u_degree * v**v_degree
    return Poly(expression, u, v, domain=GF(PRIME))


def main() -> None:
    namespace = runpy.run_path(str(BUILD))
    points = namespace["choose_points"](PRIME, SEED)
    system = namespace["plane_system"](
        DEGREE, [MULTIPLICITY] * 10, points, PRIME
    )
    if system.dimension != 3:
        raise ValueError(f"expected a net, got dimension {system.dimension}")

    jet_gcd_degrees: list[int] = []
    for point in points:
        jets = [leading_jet(row, system.monomials, point) for row in system.basis]
        common = jets[0]
        for jet in jets[1:]:
            common = common.gcd(jet)
        jet_gcd_degrees.append(common.total_degree())
    if any(jet_gcd_degrees):
        raise ValueError(
            f"the strict transforms have exceptional base points: {jet_gcd_degrees}"
        )

    declarations = [
        "ring r=41,(x,y,z),dp;",
        'LIB "elim.lib";',
    ]
    for index, row in enumerate(system.basis):
        declarations.append(
            f"poly f{index}={singular_polynomial(row, system.monomials)};"
        )
    declarations.append("ideal current=f0,f1,f2;")
    for index, (x_value, y_value) in enumerate(points, start=1):
        declarations.extend(
            [
                f"ideal m{index}=x-{x_value}*z,y-{y_value}*z;",
                f"current=sat(current,m{index})[1];",
            ]
        )
    declarations.extend(
        [
            "ideal irrelevant=x,y,z;",
            "current=sat(current,irrelevant)[1];",
            'print("FINAL_STANDARD_BASIS");',
            "print(std(current));",
            'print("FINAL_DIMENSION");',
            "print(dim(std(current)));",
            "exit;",
        ]
    )
    completed = subprocess.run(
        ["Singular", "-q"],
        input="\n".join(declarations),
        text=True,
        capture_output=True,
        check=True,
    )
    expected_tail = "FINAL_STANDARD_BASIS\n1\nFINAL_DIMENSION\n-1"
    if not completed.stdout.strip().endswith(expected_tail):
        raise ValueError(f"unexpected saturation result:\n{completed.stdout}")

    version = subprocess.run(
        ["Singular", "--version"],
        text=True,
        capture_output=True,
        check=True,
    ).stdout.splitlines()[0]
    print(f"singular={version}")
    print(f"points={points}")
    print(f"net_dimension={system.dimension}")
    print(f"exceptional_jet_gcd_degrees={jet_gcd_degrees}")
    print(completed.stdout.strip())


if __name__ == "__main__":
    main()
