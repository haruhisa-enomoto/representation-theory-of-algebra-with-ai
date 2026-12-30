#!/usr/bin/env python3
"""Exact one-break rank-four gap and finite second-extremal certificate.

The script uses Claim 64's integral Fourier kernel, scaled by 7680.  It
certifies the four parity-polynomial formulas on the total-degree-eight
unisolvent grid supplied by Claim 65, checks their positivity and exact
one-break minimizers symbolically, and exhausts all orientations through A_20.

Run from the repository root:

    bash tools/uv-run python \
      experiments/type-a-pretorsion-combinatorics/rank_four_one_break_gap.py
"""

from __future__ import annotations

import json
import platform
from fractions import Fraction
from pathlib import Path

import sympy as sp
from subcat.type_a_rank_four import (
    FOURIER_SCALE,
    scaled_fourier_terms,
    scaled_single_break_gaps,
    second_extremal_candidate_gap,
    walsh_transform,
)


REPO = Path(__file__).resolve().parents[2]
DATA = REPO / "data/type-a-pretorsion-combinatorics/rank_four_one_break_gap_v1.json"
RESULTS = REPO / "results/type-a-pretorsion-combinatorics/rank_four_one_break_gap_v1.md"
COMMAND = (
    "bash tools/uv-run python "
    "experiments/type-a-pretorsion-combinatorics/rank_four_one_break_gap.py"
)
SCALE = FOURIER_SCALE


a, b, c, m = sp.symbols("a b c m", integer=True, nonnegative=True)

P_OO = (
    186*a**4 + 575*a**3*b + 1734*a**3 + 820*a**2*b**2
    + 4275*a**2*b + 4616*a**2 + 575*a*b**3 + 4275*a*b**2
    + 9340*a*b + 3664*a + 186*b**4 + 1734*b**3 + 4616*b**2
    + 3664*b + 720
)
P_OE = (
    186*a**4 + 575*a**3*b + 2184*a**3 + 820*a**2*b**2
    + 5095*a**2*b + 7906*a**2 + 575*a*b**3 + 5215*a*b**2
    + 14420*a*b + 11204*a + 186*b**4 + 2004*b**3 + 7406*b**2
    + 10684*b + 4800
)
P_EE = (
    186*a**4 + 575*a**3*b + 2454*a**3 + 820*a**2*b**2
    + 6035*a**2*b + 11776*a**2 + 575*a*b**3 + 6035*a*b**2
    + 20700*a*b + 23504*a + 186*b**4 + 2454*b**3 + 11776*b**2
    + 23504*b + 16080
)

PARITY_POLYNOMIALS = {
    (1, 1): P_OO,
    (1, 0): P_OE,
    (0, 1): P_OE.xreplace({a: b, b: a}),
    (0, 0): P_EE,
}


def parity_parameters(length: int) -> tuple[int, int]:
    if length % 2:
        return 1, (length - 1) // 2
    return 0, length // 2 - 1


def predicted_scaled_gap(left: int, right: int) -> int:
    left_parity, left_half = parity_parameters(left)
    right_parity, right_half = parity_parameters(right)
    polynomial = PARITY_POLYNOMIALS[left_parity, right_parity]
    value = 32 * (a + 1) * (b + 1) * polynomial
    return int(value.subs({a: left_half, b: right_half}))


def positive_coefficients(expression: sp.Expr, *variables: sp.Symbol) -> bool:
    return all(value > 0 for value in sp.Poly(sp.expand(expression), *variables).coeffs())


def transition_pattern(mask: int, n: int) -> tuple[int, ...]:
    y = [
        1 if ((mask >> (i - 1)) & 1) == (i % 2) else -1
        for i in range(1, n)
    ]
    return tuple(i for i in range(1, n - 1) if y[i - 1] != y[i])


def exhaustive_spectrum(n: int) -> dict:
    arrow_count = n - 1
    fourier = [0] * (1 << arrow_count)
    for support, coefficient in scaled_fourier_terms(n):
        mask = sum(1 << (position - 1) for position in support)
        fourier[mask] = coefficient
    values = walsh_transform(fourier)
    bipartite_mask = sum(1 << (i - 1) for i in range(1, n) if i % 2)
    base = values[bipartite_mask]
    gaps = [value - base for value in values]
    assert min(gaps) == 0
    assert gaps.count(0) == 2
    second = min(value for value in gaps if value > 0)
    minimizers = [mask for mask, value in enumerate(gaps) if value == second]
    patterns = sorted({transition_pattern(mask, n) for mask in minimizers})
    expected_patterns = sorted({(1,), (n - 2,)}) if n % 2 == 0 else sorted({(2,), (n - 3,)})
    assert patterns == expected_patterns
    assert Fraction(second, SCALE) == second_extremal_candidate_gap(n)
    return {
        "n": n,
        "orientations": 1 << arrow_count,
        "second_gap": second // SCALE,
        "second_gap_scaled": second,
        "multiplicity": len(minimizers),
        "phase_break_patterns": [list(pattern) for pattern in patterns],
    }


def main() -> None:
    # Claim 65 gives total degree at most eight in (a,b) on each parity chamber.
    # The triangular grid a+b<=8 is therefore unisolvent.
    unisolvent_checks = 0
    gaps_by_n = {n: scaled_single_break_gaps(n) for n in range(3, 22)}
    for left_parity in (1, 2):
        for right_parity in (1, 2):
            for left_half in range(9):
                for right_half in range(9 - left_half):
                    left = 2 * left_half + left_parity
                    right = 2 * right_half + right_parity
                    n = left + right + 1
                    actual = gaps_by_n[n][left - 1]
                    assert actual == predicted_scaled_gap(left, right)
                    unisolvent_checks += 1
    assert unisolvent_checks == 180

    # Targeted checks outside the determining grid.
    outside_checks = 0
    for n in range(22, 25):
        actual = scaled_single_break_gaps(n)
        for left, value in enumerate(actual, start=1):
            assert value == predicted_scaled_gap(left, n - 1 - left)
            outside_checks += 1

    assert all(
        positive_coefficients(polynomial, a, b)
        for polynomial in PARITY_POLYNOMIALS.values()
    )

    G_OO = sp.expand((a + 1) * (b + 1) * P_OO)
    G_OE = sp.expand((a + 1) * (b + 1) * P_OE)
    G_EE = sp.expand((a + 1) * (b + 1) * P_EE)
    odd_even_difference = sp.expand(
        (G_OE - G_OE.subs({a: 0, b: a + b}, simultaneous=True)).subs(a, c + 1)
    )
    even_even_difference = sp.expand(
        (G_EE - G_EE.subs({a: 0, b: a + b}, simultaneous=True)).subs(a, c + 1)
    )
    odd_odd_difference = sp.expand(
        (G_OO - G_EE.subs({a: 0, b: a + b - 1}, simultaneous=True)).subs(a, c + 1)
    )
    assert sp.rem(odd_even_difference, c + 1, c) == 0
    assert positive_coefficients(sp.cancel(odd_even_difference / (c + 1)), b, c)
    assert sp.rem(even_even_difference, b * (c + 1), c) == 0
    assert positive_coefficients(sp.cancel(even_even_difference / (b * (c + 1))), b, c)
    assert positive_coefficients(odd_odd_difference, b, c)

    even_formula = sp.factor(
        (32 * (a + 1) * (b + 1) * P_OE / SCALE).subs({a: 0, b: m - 1})
    )
    odd_formula = sp.factor(
        (32 * (a + 1) * (b + 1) * P_EE / SCALE).subs({a: 0, b: m - 1})
    )
    assert even_formula == m*(m + 1)*(93*m**3 + 537*m**2 + 718*m - 148)/120
    assert odd_formula == m*(93*m**4 + 855*m**3 + 2765*m**2 + 3285*m + 1042)/120

    spectrum = [exhaustive_spectrum(n) for n in range(4, 21)]
    formulas = {
        "odd_odd": str(sp.factor((a + 1) * (b + 1) * P_OO / 240)),
        "odd_even": str(sp.factor((a + 1) * (b + 1) * P_OE / 240)),
        "even_odd": str(sp.factor((a + 1) * (b + 1) * PARITY_POLYNOMIALS[0, 1] / 240)),
        "even_even": str(sp.factor((a + 1) * (b + 1) * P_EE / 240)),
        "even_n_candidate": str(even_formula),
        "odd_n_candidate": str(odd_formula),
    }
    payload = {
        "name": "rank_four_one_break_gap_v1",
        "date": "2026-08-12",
        "agent": "codex",
        "command": COMMAND,
        "python": platform.python_version(),
        "sympy": sp.__version__,
        "scale": SCALE,
        "method": "Claim 64 exact Fourier kernel and Claim 65 parity-chamber polynomiality",
        "unisolvent_checks": unisolvent_checks,
        "outside_grid_checks": outside_checks,
        "parity_gap_formulas": formulas,
        "exhaustive_second_spectrum": spectrum,
    }
    DATA.parent.mkdir(parents=True, exist_ok=True)
    RESULTS.parent.mkdir(parents=True, exist_ok=True)
    DATA.write_text(json.dumps(payload, indent=1) + "\n")

    lines = [
        "# Rank-four one-break gap and second spectrum",
        "",
        f"- Command: `{COMMAND}`",
        f"- Python: `{payload['python']}`; SymPy: `{payload['sympy']}`.",
        f"- Method: {payload['method']}.",
        "- The four one-break parity formulas were checked on all 180 points of the total-degree-eight unisolvent grids.",
        f"- An additional {outside_checks} values outside those grids were checked.",
        "- Every coefficient in each one-break positivity polynomial is positive.",
        "- The symbolic fixed-total comparisons prove the endpoint minimizer in the complete one-break family.",
        "- The second-extremal statement was exhaustively verified over all orientations of `A_n` for `4<=n<=20`.",
        "",
        "| n | orientations | second gap | multiplicity | phase-break positions |",
        "|---:|---:|---:|---:|:---|",
    ]
    for row in spectrum:
        positions = ", ".join(str(pattern[0]) for pattern in row["phase_break_patterns"])
        lines.append(
            f"| {row['n']} | {row['orientations']} | {row['second_gap']} | "
            f"{row['multiplicity']} | {positions} |"
        )
    RESULTS.write_text("\n".join(lines) + "\n")
    print(json.dumps(payload, indent=1))


if __name__ == "__main__":
    main()
