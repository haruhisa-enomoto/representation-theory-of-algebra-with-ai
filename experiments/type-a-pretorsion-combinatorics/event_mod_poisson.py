#!/usr/bin/env python3
"""Verify the continuous-dual-Hahn event family and its mod-Poisson law."""

from __future__ import annotations

import argparse
from collections import defaultdict
from datetime import datetime
from fractions import Fraction
from functools import cache
import json
import math
from pathlib import Path
import platform
import sys
import time

import mpmath as mp
import sympy as sp


ROOT = Path(__file__).resolve().parents[2]
DATA_OUT = (
    ROOT / "data/type-a-pretorsion-combinatorics/event_mod_poisson_v1.json"
)
RESULT_OUT = (
    ROOT / "results/type-a-pretorsion-combinatorics/event_mod_poisson_v1.md"
)

Polynomial = list[int]
RationalPolynomial = list[Fraction]


def add_polynomial(target: Polynomial, source: Polynomial) -> None:
    if len(target) < len(source):
        target.extend([0] * (len(source) - len(target)))
    for degree, coefficient in enumerate(source):
        target[degree] += coefficient


def multiply_linear(polynomial: Polynomial, constant: int, linear: int) -> Polynomial:
    result = [0] * (len(polynomial) + 1)
    for degree, coefficient in enumerate(polynomial):
        result[degree] += constant * coefficient
        result[degree + 1] += linear * coefficient
    return result


def event_polynomials(maximum_rank: int) -> list[Polynomial]:
    """Return D_(n+1)(1,y,1), 0 <= n <= maximum_rank, exactly."""
    states: dict[int, Polynomial] = {0: [1]}
    rows: list[Polynomial] = []
    for moment_order in range(1, maximum_rank + 2):
        following: dict[int, Polynomial] = {}
        for level, polynomial in states.items():
            # J_(level,level+1)=1.
            add_polynomial(following.setdefault(level + 1, []), polynomial)
            # beta_level=(level+1)(2 level+y).
            horizontal = multiply_linear(
                polynomial, 2 * level * (level + 1), level + 1
            )
            add_polynomial(following.setdefault(level, []), horizontal)
            if level:
                # lambda_level=level^2(level+1)(level-1+y).
                downward = multiply_linear(
                    polynomial,
                    level * level * (level + 1) * (level - 1),
                    level * level * (level + 1),
                )
                add_polynomial(following.setdefault(level - 1, []), downward)
        states = following
        moment = states[0]
        # The S-fraction moment is y D_m(y); remove the mandatory y.
        assert moment[0] == 0
        event_polynomial = moment[1:]
        assert len(event_polynomial) == moment_order
        rows.append(event_polynomial)
    return rows


def alive_transfer_event_polynomials(maximum_rank: int) -> list[Polynomial]:
    """Independent q=1 specialization of Claim 1's alive-state transfer."""
    states: dict[int, Polynomial] = {0: [1]}
    rows = [[1]]
    for _ in range(maximum_rank):
        following: dict[int, Polynomial] = {}
        for alive, polynomial in states.items():
            # Distinguished no-death/newborn-alive event branch.
            event_child = [0] + polynomial
            add_polynomial(following.setdefault(alive + 1, []), event_child)
            # The remaining k+1 newborn-alive labels are event-free.
            add_polynomial(
                following.setdefault(alive + 1, []),
                [(alive + 1) * coefficient for coefficient in polynomial],
            )
            # No old death and a dead newborn.
            add_polynomial(
                following.setdefault(alive, []),
                [(alive + 1) * coefficient for coefficient in polynomial],
            )
            # At least one old row dies.
            for least_rank in range(1, alive + 1):
                for additional_deaths in range(alive - least_rank + 1):
                    multiplicity = (
                        math.comb(alive - least_rank, additional_deaths)
                        * least_rank
                    )
                    # The two branches have different terminal states.
                    contribution = [
                        multiplicity * coefficient for coefficient in polynomial
                    ]
                    add_polynomial(
                        following.setdefault(
                            alive - 1 - additional_deaths, []
                        ),
                        contribution,
                    )
                    add_polynomial(
                        following.setdefault(alive - additional_deaths, []),
                        contribution,
                    )
        states = following
        total: Polynomial = []
        for polynomial in states.values():
            add_polynomial(total, polynomial)
        rows.append(total)
    return rows


def image_closed_totals(maximum_rank: int) -> list[int]:
    """Return C_(n+1)(1,1), 0 <= n <= maximum_rank, exactly."""
    states = {0: 1}
    rows = [1]
    for _ in range(maximum_rank):
        following: dict[int, int] = defaultdict(int)
        for level, multiplicity in states.items():
            following[level + 1] += multiplicity
            following[level] += 2 * (level + 1) ** 2 * multiplicity
            if level:
                following[level - 1] += (
                    level * level * (level + 1) * (level + 1) * multiplicity
                )
        states = dict(following)
        rows.append(states[0])
    return rows


def evaluate_integer_polynomial(polynomial: Polynomial, value: int) -> int:
    result = 0
    for coefficient in reversed(polynomial):
        result = result * value + coefficient
    return result


@cache
def harmonic_number(index: int) -> Fraction:
    """Return H_index exactly, with H_0=0."""
    return sum(
        (Fraction(1, denominator) for denominator in range(1, index + 1)),
        Fraction(0),
    )


def negative_fugacity_closed_form(rank: int, size: int) -> Fraction:
    """Return the confluent dual-Hahn formula for F_rank(-size)."""
    assert rank >= 0 and size >= 1
    total = Fraction(0)
    for index in range(1, size // 2 + 1):
        delta = size + 1 - 2 * index
        node = index * (size + 1 - index)
        multiplicity = math.comb(size - 1, index - 1)
        logarithmic_derivative = (
            harmonic_number(size - index)
            - harmonic_number(index - 1)
            + Fraction(1, index)
            - Fraction(1, size - index + 1)
            - Fraction(2, delta)
        )
        total -= (
            multiplicity
            * delta
            * (rank * delta + node * logarithmic_derivative)
            * node**rank
        )
    if size % 2:
        half = (size + 1) // 2
        total += math.comb(size - 1, half - 1) * half ** (2 * rank + 2)
    return total


def determinant(entries: list[list[int]]) -> int:
    return int(sp.Matrix(entries).det(method="domain-ge"))


def characteristic_polynomial_at_negative_fugacity(size: int) -> Polynomial:
    """Return the characteristic polynomial of the size-s Jacobi block."""
    previous: Polynomial = [0]
    current: Polynomial = [1]
    y_value = -size
    for level in range(size):
        beta = (level + 1) * (2 * level + y_value + 2)
        following = multiply_linear(current, -beta, 1)
        if level:
            lambda_value = level * (level + 1) ** 2 * (level + y_value)
            add_polynomial(
                following,
                [-lambda_value * coefficient for coefficient in previous],
            )
        previous, current = current, following
    return current


def polynomial_from_roots(roots: list[int]) -> Polynomial:
    polynomial = [1]
    for root in roots:
        polynomial = multiply_linear(polynomial, -root, 1)
    return polynomial


def rational_add(*polynomials: RationalPolynomial) -> RationalPolynomial:
    length = max(map(len, polynomials))
    result = [Fraction(0)] * length
    for polynomial in polynomials:
        for degree, coefficient in enumerate(polynomial):
            result[degree] += coefficient
    while result and result[-1] == 0:
        result.pop()
    return result


def rational_scale(
    polynomial: RationalPolynomial, scalar: Fraction
) -> RationalPolynomial:
    return [scalar * coefficient for coefficient in polynomial]


def rational_product(
    left: RationalPolynomial, right: RationalPolynomial
) -> RationalPolynomial:
    result = [Fraction(0)] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    while result and result[-1] == 0:
        result.pop()
    return result


def shifted_linear(r: int, parameter: RationalPolynomial) -> RationalPolynomial:
    result = parameter.copy()
    result[0] += r
    return result


def verify_continuous_dual_hahn(maximum_level: int = 100) -> dict:
    # a=(3-y)/2, b=(y-1)/2, c=(y+1)/2, d=-(y-1)^2/4.
    a = [Fraction(3, 2), Fraction(-1, 2)]
    b = [Fraction(-1, 2), Fraction(1, 2)]
    c = [Fraction(1, 2), Fraction(1, 2)]
    d = [Fraction(-1, 4), Fraction(1, 2), Fraction(-1, 4)]
    christoffel_b = c
    for level in range(maximum_level + 1):
        ra = shifted_linear(level, a)
        rb = shifted_linear(level, b)
        rc = shifted_linear(level, c)
        diagonal = rational_add(
            rational_product(ra, rb),
            rational_product(ra, rc),
            rational_product(rb, rc),
            [Fraction(-level * (level + 1))],
            rational_scale(d, Fraction(-1)),
        )
        assert diagonal == [
            Fraction(2 * level * (level + 1)),
            Fraction(level + 1),
        ]
        if level:
            subdiagonal = rational_scale(
                rational_product(
                    rational_product(
                        shifted_linear(level - 1, rational_add(a, b)),
                        shifted_linear(level - 1, rational_add(a, c)),
                    ),
                    shifted_linear(level - 1, rational_add(b, c)),
                ),
                Fraction(level),
            )
            assert subdiagonal == [
                Fraction(level * level * (level + 1) * (level - 1)),
                Fraction(level * level * (level + 1)),
            ]
        # Add the level to each parameter before taking the products.
        shifted_a = shifted_linear(level, a)
        shifted_b = shifted_linear(level, christoffel_b)
        christoffel_diagonal = rational_add(
            rational_product(shifted_a, shifted_b),
            rational_product(shifted_a, shifted_b),
            rational_product(shifted_b, shifted_b),
            [Fraction(-level * (level + 1))],
            rational_scale(d, Fraction(-1)),
        )
        assert christoffel_diagonal == [
            Fraction(2 * (level + 1) ** 2),
            Fraction(level + 1),
        ]
        if level:
            christoffel_subdiagonal = rational_scale(
                rational_product(
                    rational_product(
                        shifted_linear(
                            level - 1, rational_add(a, christoffel_b)
                        ),
                        shifted_linear(
                            level - 1, rational_add(a, christoffel_b)
                        ),
                    ),
                    shifted_linear(
                        level - 1,
                        rational_add(christoffel_b, christoffel_b),
                    ),
                ),
                Fraction(level),
            )
            assert christoffel_subdiagonal == [
                Fraction(level * level * (level + 1) ** 2),
                Fraction(level * (level + 1) ** 2),
            ]
    return {
        "verified_level_range": [0, maximum_level],
        "parameters": (
            "(a,b,c;d)=((3-y)/2,(y-1)/2,(y+1)/2;-(y-1)^2/4)"
        ),
        "christoffel_parameters": (
            "(a,b,c;d)=((3-y)/2,(y+1)/2,(y+1)/2;-(y-1)^2/4)"
        ),
        "all_exact_coefficient_identities_passed": True,
    }


def verify_hankel_and_negative_spectrum(
    polynomials: list[Polynomial],
    image_totals: list[int],
    symbolic_hankel_through: int,
    integer_hankel_through: int,
    negative_spectrum_through: int,
) -> dict:
    y = sp.symbols("y")
    sympy_rows = [
        sum(
            sp.Integer(coefficient) * y**degree
            for degree, coefficient in enumerate(row)
        )
        for row in polynomials[: 2 * symbolic_hankel_through + 1]
    ]
    for order in range(symbolic_hankel_through + 1):
        matrix = sp.Matrix(
            [
                [sympy_rows[i + j] for j in range(order + 1)]
                for i in range(order + 1)
            ]
        )
        actual = matrix.det(method="domain-ge")
        predicted = sp.prod(
            (
                sp.Integer(level)
                * (level + 1) ** 2
                * (level + y)
            )
            ** (order + 1 - level)
            for level in range(1, order + 1)
        )
        assert sp.Poly(sp.expand(actual - predicted), y).is_zero

    pretorsion_totals = [sum(polynomial) for polynomial in polynomials]
    for order in range(integer_hankel_through + 1):
        image_determinant = determinant(
            [
                [image_totals[i + j] for j in range(order + 1)]
                for i in range(order + 1)
            ]
        )
        pretorsion_determinant = determinant(
            [
                [pretorsion_totals[i + j] for j in range(order + 1)]
                for i in range(order + 1)
            ]
        )
        shifted_image_determinant = determinant(
            [
                [image_totals[i + j + 1] for j in range(order + 1)]
                for i in range(order + 1)
            ]
        )
        assert pretorsion_determinant == (
            math.factorial(order + 1) * image_determinant
        )
        assert shifted_image_determinant == (
            math.factorial(order + 2) * pretorsion_determinant
        )

    for size in range(1, negative_spectrum_through + 1):
        nodes = [index * (size + 1 - index) for index in range(1, size + 1)]
        characteristic = characteristic_polynomial_at_negative_fugacity(size)
        assert characteristic == polynomial_from_roots(nodes)
        values = [
            evaluate_integer_polynomial(polynomial, -size)
            for polynomial in polynomials
        ]
        for rank, value in enumerate(values):
            predicted = negative_fugacity_closed_form(rank, size)
            assert predicted.denominator == 1
            assert predicted.numerator == value
        for start in range(len(values) - size):
            assert sum(
                coefficient * values[start + offset]
                for offset, coefficient in enumerate(characteristic)
            ) == 0

    for rank, polynomial in enumerate(polynomials):
        assert evaluate_integer_polynomial(polynomial, -1) == 1
        assert evaluate_integer_polynomial(polynomial, -2) == (1 - rank) * 2**rank
        assert evaluate_integer_polynomial(polynomial, -3) == (
            8 * 4**rank - (7 + 4 * rank) * 3**rank
        )

    return {
        "event_hankel_formula": (
            "det(F_(i+j)(y))_(0<=i,j<=m)="
            "prod_(r=1)^m[r(r+1)^2(r+y)]^(m+1-r)"
        ),
        "symbolic_polynomial_determinants_checked": [
            0,
            symbolic_hankel_through,
        ],
        "count_determinant_bridges_checked": [0, integer_hankel_through],
        "count_determinant_identities": [
            "det(PT_(i+j))=(m+1)!det(I_(i+j))",
            "det(I_(i+j+1))=(m+2)!det(PT_(i+j))",
        ],
        "negative_integer_fugacities_checked": [1, negative_spectrum_through],
        "negative_recurrence_rank_range": [0, len(polynomials) - 1],
        "negative_spectrum": "{j(s+1-j):1<=j<=s} at y=-s",
        "negative_closed_form": (
            "-sum_j C_j delta_j[n delta_j+x_j L_j]x_j^n+1_(s odd)binom(s-1,h-1)h^(2n+2)"
        ),
        "negative_closed_form_parameters": [
            "C_j=binom(s-1,j-1)",
            "delta_j=s+1-2j",
            "x_j=j(s+1-j)",
            "L_j=H_(s-j)-H_(j-1)+1/j-1/(s-j+1)-2/delta_j",
            "1<=j<=floor(s/2), h=(s+1)/2",
        ],
        "negative_closed_form_rank_range": [0, len(polynomials) - 1],
        "negative_asymptotics": {
            "even_s_2h": ("F_n(-2h)~-binom(2h-1,h-1)n[h(h+1)]^n"),
            "odd_s_2h_minus_1": ("F_n(-(2h-1))~binom(2h-2,h-1)h^(2n+2)"),
        },
        "examples": {
            "F_n(-1)": "1",
            "F_n(-2)": "(1-n)2^n",
            "F_n(-3)": "8*4^n-(7+4n)3^n",
        },
        "all_exact_identities_passed": True,
    }


def evaluate_polynomial(polynomial: Polynomial, value: mp.mpf) -> mp.mpf:
    result = mp.mpf(0)
    for coefficient in reversed(polynomial):
        result = result * value + coefficient
    return result


def distribution_statistics(polynomial: Polynomial, rank: int) -> dict:
    total = sum(polynomial)
    first = sum(e * coefficient for e, coefficient in enumerate(polynomial))
    second = sum(e * e * coefficient for e, coefficient in enumerate(polynomial))
    third = sum(e**3 * coefficient for e, coefficient in enumerate(polynomial))
    mean = mp.mpf(first) / total
    raw_second = mp.mpf(second) / total
    variance = raw_second - mean**2
    third_cumulant = (
        mp.mpf(third) / total - 3 * raw_second * mean + 2 * mean**3
    )
    parameter = mp.log(2 * (rank + 1) / mp.pi)
    normalized_pgf = {}
    for value in (mp.mpf("0"), mp.mpf("0.5"), mp.mpf("1.5"), mp.mpf("2")):
        pgf = evaluate_polynomial(polynomial, value) / total
        ratio = (
            pgf
            * mp.exp(-parameter * (value - 1))
            * mp.gamma(value + 1)
        )
        normalized_pgf[str(value)] = float(ratio)
    fixed_event_ratios = {}
    for events in range(3):
        probability = mp.mpf(polynomial[events]) / total
        poisson_probability = (
            mp.exp(-parameter) * parameter**events / math.factorial(events)
        )
        fixed_event_ratios[str(events)] = float(
            probability / poisson_probability
        )
    return {
        "quiver_rank_n": rank,
        "total_pretorsion_theories": str(total),
        "event_free_theories": str(polynomial[0]),
        "mod_poisson_parameter": float(parameter),
        "mean_minus_parameter": float(mean - parameter),
        "variance_minus_parameter": float(variance - parameter),
        "third_cumulant_minus_parameter": float(third_cumulant - parameter),
        "scaled_event_free_probability_n_times_p0": float(
            rank * mp.mpf(polynomial[0]) / total
        ),
        "normalized_pgf_ratios": normalized_pgf,
        "fixed_event_to_poisson_ratios": fixed_event_ratios,
    }


def residue_bias_statistics(
    polynomial: Polynomial, rank: int, modulus: int
) -> dict:
    """Compare exact event residues with the dominant root-of-unity mode."""
    assert modulus >= 2
    counts = [sum(polynomial[residue::modulus]) for residue in range(modulus)]
    total = sum(polynomial)
    assert sum(counts) == total
    if modulus == 2:
        assert counts[0] - counts[1] == 1
        return {
            "modulus": modulus,
            "exact_even_minus_odd_count": "1",
            "probability_even_minus_odd": mp.nstr(mp.mpf(1) / total, 20),
        }

    theta = 2 * mp.pi / modulus
    root = mp.exp(1j * theta)
    scale = 2 * (rank + 1) / mp.pi
    transform = evaluate_polynomial(polynomial, root) / total
    normalized_transform = (
        transform * mp.gamma(1 + root) * mp.power(scale, 1 - root)
    )
    leading_transform = mp.power(scale, root - 1) / mp.gamma(1 + root)
    decay_exponent = 1 - mp.re(root)
    maximum_scaled_remainder = mp.mpf(0)
    for residue, count in enumerate(counts):
        exact_probability = mp.mpf(count) / total
        leading_probability = (
            mp.mpf(1) / modulus
            + mp.mpf(2)
            / modulus
            * mp.re(root ** (-residue) * leading_transform)
        )
        scaled_remainder = (
            abs(exact_probability - leading_probability)
            * scale**decay_exponent
        )
        maximum_scaled_remainder = max(
            maximum_scaled_remainder, scaled_remainder
        )
    return {
        "modulus": modulus,
        "dominant_decay_exponent": float(decay_exponent),
        "log_frequency": float(mp.im(root)),
        "reciprocal_gamma_amplitude": float(abs(1 / mp.gamma(1 + root))),
        "normalized_fourier_transform": {
            "real": float(mp.re(normalized_transform)),
            "imaginary": float(mp.im(normalized_transform)),
            "absolute_error_from_one": float(abs(normalized_transform - 1)),
        },
        "maximum_scaled_residue_remainder": float(
            maximum_scaled_remainder
        ),
    }


def compute(
    ranks: list[int],
    exact_cross_check_through: int,
    symbolic_hankel_through: int,
    integer_hankel_through: int,
    negative_spectrum_through: int,
    residue_moduli: list[int],
) -> dict:
    started = time.perf_counter()
    maximum_rank = max(ranks)
    contraction = verify_continuous_dual_hahn()
    polynomials = event_polynomials(maximum_rank)
    image_totals = image_closed_totals(maximum_rank + 1)
    alive_rows = alive_transfer_event_polynomials(exact_cross_check_through)
    for rank in range(exact_cross_check_through + 1):
        assert polynomials[rank] == alive_rows[rank]
    for rank, polynomial in enumerate(polynomials):
        assert evaluate_integer_polynomial(polynomial, 0) == image_totals[rank]
        assert 2 * evaluate_integer_polynomial(polynomial, 2) == image_totals[rank + 1]
    hankel_spectrum = verify_hankel_and_negative_spectrum(
        polynomials,
        image_totals,
        symbolic_hankel_through,
        integer_hankel_through,
        negative_spectrum_through,
    )

    mp.mp.dps = 80
    rows = [distribution_statistics(polynomials[rank], rank) for rank in ranks]
    residue_rows = [
        {
            "quiver_rank_n": rank,
            "moduli": [
                residue_bias_statistics(polynomials[rank], rank, modulus)
                for modulus in residue_moduli
            ],
        }
        for rank in ranks
    ]
    return {
        "schema": "event-mod-poisson-v1",
        "generated_at": datetime.now().astimezone().isoformat(),
        "agent": "codex",
        "scope": {
            "reported_quiver_ranks": ranks,
            "exact_event_polynomials_constructed": [0, maximum_rank],
            "independent_alive_transfer_cross_check": [
                0,
                exact_cross_check_through,
            ],
            "decimal_precision": mp.mp.dps,
            "event_residue_moduli": residue_moduli,
        },
        "continuous_dual_hahn_check": contraction,
        "exact_specializations": {
            "verified_quiver_rank_range": [0, maximum_rank],
            "event_polynomial": "F_n(y)=D_(n+1)(1,y,1)",
            "identities": [
                "F_n(0)=#L_I(A_n)",
                "F_n(1)=#PT(A_n)",
                "2F_n(2)=#L_I(A_(n+1))",
            ],
            "all_exact_integer_identities_passed": True,
        },
        "hankel_and_negative_spectrum": hankel_spectrum,
        "asymptotic_prediction": {
            "pgf": (
                "E[y^E_n]=(2(n+1)/pi)^(y-1)/Gamma(y+1)*(1+O(1/n))"
            ),
            "parameter": "lambda_n=log(2(n+1)/pi)",
            "mod_poisson_residue": "1/Gamma(1+exp(z))",
            "mean_minus_parameter": float(mp.euler - 1),
            "variance_minus_parameter": float(mp.euler - mp.pi**2 / 6),
            "third_cumulant_minus_parameter": float(
                mp.euler + 2 * mp.zeta(3) - mp.pi**2 / 2
            ),
            "n_times_event_free_probability": float(mp.pi / 2),
            "event_residue_bias": (
                "Pr(E_n=r mod d)=1/d+(2rho_d/d)A_n^(-alpha_d)"
                "cos(omega_d log A_n+phi_d-2pi r/d)"
                "+o(A_n^(-alpha_d)), d>=3"
            ),
            "event_parity": (
                "Pr(E_n even/odd)=1/2+/-1/(2#PT(A_n))"
            ),
        },
        "rows": rows,
        "residue_bias_rows": residue_rows,
        "runtime_seconds": time.perf_counter() - started,
        "environment": {
            "python": sys.version.split()[0],
            "mpmath": mp.__version__,
            "sympy": sp.__version__,
            "platform": platform.platform(),
            "backend": (
                "exact integer Jacobi and alive-state transfers; "
                "SymPy exact polynomial determinants"
            ),
            "seed": None,
        },
    }


def render_result(payload: dict) -> str:
    prediction = payload["asymptotic_prediction"]
    lines = [
        "# Computation: mod-Poisson law for pretorsion events",
        "",
        f"Date: {payload['generated_at']}",
        "Agent: codex",
        "Status: verified-computationally",
        "",
        "## Exact model and scope",
        "",
        "The event polynomial `D_(n+1)(1,y,1)` is propagated by its exact",
        "continuous-dual-Hahn Jacobi matrix through rank 320.  An independent",
        f"alive-state transfer agrees coefficientwise for every `0<=n<={payload['scope']['independent_alive_transfer_cross_check'][1]}`.",
        "The continuous-dual-Hahn parameter identity is checked exactly through",
        f"Jacobi level `{payload['continuous_dual_hahn_check']['verified_level_range'][1]}`.",
        "",
        "## Exact interpolation",
        "",
        "Writing `F_n(y)=D_(n+1)(1,y,1)`, exact integer transfers verify",
        f"for every `0<=n<={payload['exact_specializations']['verified_quiver_rank_range'][1]}`:",
        "",
        "```text",
        "F_n(0)  = #L_I(A_n),",
        "F_n(1)  = #PT(A_n),",
        "2F_n(2) = #L_I(A_(n+1)).",
        "```",
        "",
        "Thus the same event polynomial interpolates the image-closed count,",
        "the pretorsion count, and half the next image-closed count.",
        "",
        "## Hankel bridge and negative fugacity",
        "",
        "The Christoffel-transformed event moments have Jacobi coefficients",
        "",
        "```text",
        "beta_r=(r+1)(2r+y+2),",
        "lambda_r=r(r+1)^2(r+y).",
        "```",
        "",
        "Consequently the event-polynomial Hankel determinant factors as",
        "",
        "```text",
        "det(F_(i+j)(y))_(0<=i,j<=m)",
        " =product_(r=1)^m [r(r+1)^2(r+y)]^(m+1-r).",
        "```",
        "",
        f"This polynomial identity is checked symbolically for every `0<=m<={payload['hankel_and_negative_spectrum']['symbolic_polynomial_determinants_checked'][1]}`.",
        "The scalar count bridges",
        "",
        "```text",
        "det(PT_(i+j))    =(m+1)! det(I_(i+j)),",
        "det(I_(i+j+1))   =(m+2)! det(PT_(i+j))",
        "```",
        "",
        f"are checked exactly for every `0<=m<={payload['hankel_and_negative_spectrum']['count_determinant_bridges_checked'][1]}`.",
        "",
        "At fugacity `y=-s`, the Jacobi system truncates to size `s` with",
        "quadratic spectrum `{j(s+1-j):1<=j<=s}`.  The characteristic",
        f"factorization and induced recurrences are checked for every `1<=s<={payload['hankel_and_negative_spectrum']['negative_integer_fugacities_checked'][1]}`",
        f"and every available rank through `{payload['hankel_and_negative_spectrum']['negative_recurrence_rank_range'][1]}`.  In particular,",
        "",
        "```text",
        "F_n(-1)=1,",
        "F_n(-2)=(1-n)2^n,",
        "F_n(-3)=8*4^n-(7+4n)3^n.",
        "```",
        "",
        "More generally, put `delta_j=s+1-2j`, `x_j=j(s+1-j)`,",
        "`C_j=binom(s-1,j-1)`, and",
        "",
        "```text",
        "L_j=H_(s-j)-H_(j-1)+1/j-1/(s-j+1)-2/delta_j.",
        "```",
        "",
        "Then the exact confluent dual-Hahn formula is",
        "",
        "```text",
        "F_n(-s)=-sum_(1<=j<=floor(s/2))",
        " C_j delta_j[n delta_j+x_j L_j]x_j^n",
        " +1_(s odd) binom(s-1,(s-1)/2)((s+1)/2)^(2n+2).",
        "```",
        "",
        f"This formula, including integrality, is checked exactly for every `1<=s<={payload['hankel_and_negative_spectrum']['negative_integer_fugacities_checked'][1]}` and `0<=n<={payload['hankel_and_negative_spectrum']['negative_closed_form_rank_range'][1]}`.",
        "For fixed `h`, its leading terms are",
        "",
        "```text",
        "F_n(-2h)       ~-binom(2h-1,h-1)n[h(h+1)]^n,",
        "F_n(-(2h-1))   ~ binom(2h-2,h-1)h^(2n+2).",
        "```",
        "",
        "The proved asymptotic prediction is",
        "",
        "`E[y^E_n] = (2(n+1)/pi)^(y-1)/Gamma(y+1) * (1+O(1/n))`.",
        "",
        "## Moment convergence",
        "",
        "| `n` | mean minus `lambda_n` | variance minus `lambda_n` | third cumulant minus `lambda_n` | `n Pr(E_n=0)` |",
        "|--:|--:|--:|--:|--:|",
    ]
    for row in payload["rows"]:
        lines.append(
            f"| {row['quiver_rank_n']} "
            f"| {row['mean_minus_parameter']:.12f} "
            f"| {row['variance_minus_parameter']:.12f} "
            f"| {row['third_cumulant_minus_parameter']:.12f} "
            f"| {row['scaled_event_free_probability_n_times_p0']:.12f} |"
        )
    lines.extend(
        [
            "",
            "Predicted limits:",
            "",
            f"- mean correction `gamma-1 = {prediction['mean_minus_parameter']:.12f}`;",
            f"- variance correction `gamma-pi^2/6 = {prediction['variance_minus_parameter']:.12f}`;",
            f"- third-cumulant correction `gamma+2 zeta(3)-pi^2/2 = {prediction['third_cumulant_minus_parameter']:.12f}`;",
            f"- `n Pr(E_n=0) -> pi/2 = {prediction['n_times_event_free_probability']:.12f}`.",
            "",
            "## Mod-Poisson transform",
            "",
            "For `y=0,1/2,3/2,2`, the normalized pgf",
            "",
            "`E[y^E_n] exp(-lambda_n(y-1)) Gamma(y+1)`",
            "",
            "approaches one.  At the largest rank the four values are:",
            "",
        ]
    )
    last = payload["rows"][-1]
    for value, ratio in last["normalized_pgf_ratios"].items():
        lines.append(f"- `y={value}`: `{ratio:.12f}`;")
    residue_last = payload["residue_bias_rows"][-1]
    parity = residue_last["moduli"][0]
    lines.extend(
        [
            "",
            "## Event residues and log-periodic bias",
            "",
            "The exact parity imbalance is one theory in every rank:",
            "",
            "```text",
            "Pr(E_n even)=1/2+1/(2#PT(A_n)),",
            "Pr(E_n odd) =1/2-1/(2#PT(A_n)).",
            "```",
            "",
            f"At rank `{residue_last['quiver_rank_n']}`, `Pr(even)-Pr(odd)` is `{parity['probability_even_minus_odd']}`.",
            "For each `d>=3`, the dominant Fourier transform is normalized by",
            "",
            "`Gamma(1+zeta_d) A_n^(1-zeta_d)`,  `A_n=2(n+1)/pi`,",
            "",
            "and should approach one.  The implied residue-class bias is a",
            "cosine in `log A_n` of order `A_n^(-(1-cos(2pi/d)))`.",
            "The largest-rank checks are:",
            "",
            "| `d` | decay exponent | normalized Fourier error | max scaled residue remainder |",
            "|--:|--:|--:|--:|",
        ]
    )
    for row in residue_last["moduli"][1:]:
        lines.append(
            f"| {row['modulus']} "
            f"| {row['dominant_decay_exponent']:.12f} "
            f"| {row['normalized_fourier_transform']['absolute_error_from_one']:.12e} "
            f"| {row['maximum_scaled_residue_remainder']:.12e} |"
        )
    lines.extend(
        [
            "",
            "## Reproduction",
            "",
            "- Program: `experiments/type-a-pretorsion-combinatorics/event_mod_poisson.py`",
            "- Command: `bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/event_mod_poisson.py`",
            f"- Backend: {payload['environment']['backend']}",
            f"- Python `{payload['environment']['python']}`, mpmath `{payload['environment']['mpmath']}`, SymPy `{payload['environment']['sympy']}`",
            "- Seed: none (deterministic)",
            "",
            "Machine-readable artifact:",
            "`data/type-a-pretorsion-combinatorics/event_mod_poisson_v1.json`.",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--ranks", default="10,20,40,80,160,320")
    parser.add_argument("--exact-cross-check-through", type=int, default=20)
    parser.add_argument("--symbolic-hankel-through", type=int, default=6)
    parser.add_argument("--integer-hankel-through", type=int, default=10)
    parser.add_argument("--negative-spectrum-through", type=int, default=40)
    parser.add_argument("--residue-moduli", default="2,3,4,5,6,7,8,9,10,11,12")
    args = parser.parse_args()
    ranks = [int(value) for value in args.ranks.split(",")]
    residue_moduli = sorted(
        {int(value) for value in args.residue_moduli.split(",")}
    )
    if args.exact_cross_check_through > max(ranks):
        parser.error("cross-check range exceeds the constructed rank range")
    if 2 * args.symbolic_hankel_through > max(ranks):
        parser.error("symbolic Hankel range exceeds the constructed rank range")
    if 2 * args.integer_hankel_through + 1 > max(ranks) + 1:
        parser.error("integer Hankel range exceeds the constructed rank range")
    if args.negative_spectrum_through > max(ranks):
        parser.error("negative-spectrum range exceeds the constructed rank range")
    if not residue_moduli or min(residue_moduli) < 2 or 2 not in residue_moduli:
        parser.error("residue moduli must include two and all be at least two")
    payload = compute(
        ranks,
        args.exact_cross_check_through,
        args.symbolic_hankel_through,
        args.integer_hankel_through,
        args.negative_spectrum_through,
        residue_moduli,
    )
    DATA_OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    RESULT_OUT.write_text(render_result(payload), encoding="utf-8")
    print(f"wrote {DATA_OUT.relative_to(ROOT)}")
    print(f"wrote {RESULT_OUT.relative_to(ROOT)}")
    print(f"runtime: {payload['runtime_seconds']:.3f} seconds")


if __name__ == "__main__":
    main()
