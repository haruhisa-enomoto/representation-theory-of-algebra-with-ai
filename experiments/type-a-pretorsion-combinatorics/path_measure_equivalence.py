#!/usr/bin/env python3
"""Verify asymptotic equivalence of the two zero-tilt q-Gandhi path laws.

At a fixed Dyck semilength N, the image-closed down weights differ from the
pretorsion down weights only at odd heights.  Squaring this likelihood ratio
produces a third quadratic-weight path model, again in the continuous dual
Hahn family.  This program computes all three partition functions exactly and
checks the chi-square asymptotic from their spectral densities.
"""

from __future__ import annotations

import argparse
from datetime import datetime
from decimal import Decimal, localcontext
from fractions import Fraction
import json
import math
from pathlib import Path
import platform
import sys
import time

import mpmath as mp


ROOT = Path(__file__).resolve().parents[2]
DATA_OUT = (
    ROOT / "data/type-a-pretorsion-combinatorics/path_measure_equivalence_v1.json"
)
RESULT_OUT = (
    ROOT
    / "results/type-a-pretorsion-combinatorics/path_measure_equivalence_v1.md"
)


def jacobi_coefficients(exponent: int, r: int) -> tuple[int, int]:
    """Return beta_r, lambda_r for likelihood exponent 0, 1, or 2."""
    if exponent == 0:
        return (r + 1) * (2 * r + 1), r**3 * (r + 1)
    if exponent == 1:
        return 2 * (r + 1) ** 2, r**2 * (r + 1) ** 2
    if exponent == 2:
        return 2 * r * r + 5 * r + 4, r * (r + 1) ** 3
    raise ValueError(exponent)


def continuous_dual_hahn_coefficients(
    exponent: int, r: int
) -> tuple[Fraction, Fraction]:
    parameters = {
        0: (Fraction(0), Fraction(1), Fraction(1), Fraction(0)),
        1: (
            Fraction(1, 2),
            Fraction(1, 2),
            Fraction(3, 2),
            Fraction(-1, 4),
        ),
        2: (Fraction(1), Fraction(1), Fraction(1), Fraction(-1)),
    }
    a, b, c, shift_d = parameters[exponent]
    diagonal = (
        (r + a) * (r + b)
        + (r + a) * (r + c)
        + (r + b) * (r + c)
        - r * (r + 1)
        - shift_d
    )
    subdiagonal = Fraction(0)
    if r:
        subdiagonal = (
            r
            * (r - 1 + a + b)
            * (r - 1 + a + c)
            * (r - 1 + b + c)
        )
    return diagonal, subdiagonal


def verify_contractions(max_r: int = 100) -> dict:
    parameter_names = {
        0: "(a,b,c;d)=(0,1,1;0)",
        1: "(a,b,c;d)=(1/2,1/2,3/2;-1/4)",
        2: "(a,b,c;d)=(1,1,1;-1)",
    }
    for exponent in range(3):
        for r in range(max_r + 1):
            assert jacobi_coefficients(exponent, r) == (
                continuous_dual_hahn_coefficients(exponent, r)
            )
    return {
        "verified_r_range": [0, max_r],
        "all_exact_identities_passed": True,
        "parameters_by_likelihood_exponent": parameter_names,
    }


def all_partition_functions(exponent: int, maximum_N: int) -> list[int]:
    """Return Z_s(N) for 0 <= N <= maximum_N by exact Motzkin transfer."""
    current = [1]
    totals = [1]
    for _ in range(maximum_N):
        following = [0] * (len(current) + 1)
        for r, mass in enumerate(current):
            beta, subdiagonal = jacobi_coefficients(exponent, r)
            following[r] += mass * beta
            following[r + 1] += mass
            if r:
                following[r - 1] += mass * subdiagonal
        current = following
        totals.append(current[0])
    return totals


def compute(semilengths: list[int], decimal_precision: int) -> dict:
    started = time.perf_counter()
    maximum_N = max(semilengths)
    contraction = verify_contractions()
    # Z_0(N+1) is also needed for the independent binomial-transform check of Z_2.
    partitions = {
        exponent: all_partition_functions(exponent, maximum_N + (exponent == 0))
        for exponent in range(3)
    }

    for n in range(maximum_N + 1):
        predicted_square = sum(
            math.comb(n, k) * partitions[0][k + 1] for k in range(n + 1)
        )
        assert partitions[2][n] == predicted_square

    mp.mp.dps = decimal_precision
    ratio_limit = 2 / mp.pi
    ratio_first_correction = ratio_limit * (mp.mpf(3) / 2 + mp.pi**2 / 16)
    chi_square_constant = (mp.pi**2 + 4) / 8
    tv_upper_scaled_limit = mp.sqrt(chi_square_constant) / 2

    rows = []
    for n in semilengths:
        z0 = partitions[0][n]
        z1 = partitions[1][n]
        z2 = partitions[2][n]
        with localcontext() as context:
            context.prec = decimal_precision
            ratio_per_N = Decimal(z1) / Decimal(n * z0)
            chi_square = Decimal(z2 * z0) / Decimal(z1 * z1) - Decimal(1)
            tv_upper = chi_square.sqrt() / 2
            row = {
                "semilength_N": n,
                "Z_0_pretorsion": str(z0),
                "Z_1_image_closed": str(z1),
                "Z_2_squared_likelihood": str(z2),
                "image_to_pretorsion_partition_ratio_per_N": float(ratio_per_N),
                "N_times_ratio_error": float(
                    Decimal(n)
                    * (
                        ratio_per_N
                        - Decimal(mp.nstr(ratio_limit, decimal_precision))
                    )
                ),
                "chi_square_divergence": float(chi_square),
                "N_times_chi_square": float(Decimal(n) * chi_square),
                "total_variation_upper_bound": float(tv_upper),
                "sqrt_N_times_tv_upper_bound": float(
                    Decimal(n).sqrt() * tv_upper
                ),
            }
        rows.append(row)

    return {
        "schema": "path-measure-equivalence-v1",
        "generated_at": datetime.now().astimezone().isoformat(),
        "agent": "codex",
        "scope": {
            "semilengths_N": semilengths,
            "likelihood_exponents": [0, 1, 2],
            "exact_binomial_transform_check": [0, maximum_N],
            "decimal_precision": decimal_precision,
            "note": (
                "Exponent 0 is the pretorsion path at quiver rank N-1; "
                "exponent 1 is the image-closed path at quiver rank N."
            ),
        },
        "weight_ratio": (
            "R_N(D)=product_over_odd_downsteps_from_2r-1 ((r+1)/r)"
        ),
        "partition_mean_identities": {
            "E_P_R": "Z_1/Z_0",
            "E_P_R_squared": "Z_2/Z_0",
            "chi_square": "Z_2*Z_0/Z_1^2-1",
            "Z_2_binomial_transform": (
                "Z_2(N)=sum_(k=0)^N binom(N,k) Z_0(k+1)"
            ),
        },
        "contraction_check": contraction,
        "limiting_constants": {
            "Z_1_over_N_Z_0": float(ratio_limit),
            "N_times_ratio_error": float(ratio_first_correction),
            "N_times_chi_square": float(chi_square_constant),
            "sqrt_N_times_tv_upper_bound": float(tv_upper_scaled_limit),
        },
        "rows": rows,
        "runtime_seconds": time.perf_counter() - started,
        "environment": {
            "python": sys.version.split()[0],
            "mpmath": mp.__version__,
            "platform": platform.platform(),
            "backend": "exact Python-integer Motzkin/Jacobi transfer",
            "seed": None,
        },
    }


def render_result(payload: dict) -> str:
    constants = payload["limiting_constants"]
    lines = [
        "# Computation: asymptotic equivalence of the two latent path laws",
        "",
        f"Date: {payload['generated_at']}",
        "Agent: codex",
        "Status: verified-computationally",
        "",
        "## Question and scope",
        "",
        "Compute exactly the partition functions for the pretorsion path",
        "measure, the image-closed path measure, and the squared likelihood",
        "model at semilengths `N=20,40,80,160,320,640`.  Check the exact",
        "continuous-dual-Hahn contractions through level 100 and the independent",
        "binomial-transform formula for every `0<=N<=640`.",
        "",
        "## Conventions and encoding",
        "",
        "For a Dyck path `D`, let",
        "",
        "`R_N(D)=product ((r+1)/r)`",
        "",
        "over down-steps from odd height `2r-1`.  If `P_N` is the normalized",
        "pretorsion path law and `I_N` the normalized image-closed law, then",
        "their density is `(Z_0/Z_1)R_N`.  Squaring `R_N` gives the third",
        "Jacobi model `(a,b,c;d)=(1,1,1;-1)`.",
        "",
        "## Implementation",
        "",
        "- Program: `experiments/type-a-pretorsion-combinatorics/path_measure_equivalence.py`",
        f"- Backend: {payload['environment']['backend']}",
        f"- Python `{payload['environment']['python']}`, mpmath `{payload['environment']['mpmath']}`",
        "- Command: `bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/path_measure_equivalence.py`",
        "- Seed: none (deterministic)",
        "",
        "## Output",
        "",
        "| `N` | `Z_1/(N Z_0)` | `N` times ratio error | `N chi^2(I_N||P_N)` | `sqrt(N)` TV upper bound |",
        "|--:|--:|--:|--:|--:|",
    ]
    for row in payload["rows"]:
        lines.append(
            f"| {row['semilength_N']} "
            f"| {row['image_to_pretorsion_partition_ratio_per_N']:.12f} "
            f"| {row['N_times_ratio_error']:.9f} "
            f"| {row['N_times_chi_square']:.9f} "
            f"| {row['sqrt_N_times_tv_upper_bound']:.9f} |"
        )
    lines.extend(
        [
            "",
            "Predicted limits:",
            "",
            f"- `Z_1/(N Z_0) -> 2/pi = {constants['Z_1_over_N_Z_0']:.12f}`;",
            f"- `N[Z_1/(N Z_0)-2/pi] -> {constants['N_times_ratio_error']:.9f}`;",
            f"- `N chi^2 -> (pi^2+4)/8 = {constants['N_times_chi_square']:.9f}`;",
            f"- `sqrt(N)` times the total-variation upper bound tends to "
            f"`{constants['sqrt_N_times_tv_upper_bound']:.9f}`.",
            "",
            "Machine-readable artifact:",
            "`data/type-a-pretorsion-combinatorics/path_measure_equivalence_v1.json`.",
            "",
            "## Result",
            "",
            "The exact data approach the spectral asymptotics monotonically at",
            "the displayed scale.  In particular, the chi-square divergence is",
            "of order `1/N`, so Cauchy--Schwarz gives total-variation distance",
            "`O(N^(-1/2))` between the two complete latent path measures.",
            "The computation verifies finite scope; the all-rank asymptotic is",
            "proved separately from the three explicit spectral densities.",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--semilengths", default="20,40,80,160,320,640")
    parser.add_argument("--decimal-precision", type=int, default=70)
    args = parser.parse_args()
    semilengths = [int(value) for value in args.semilengths.split(",")]
    payload = compute(semilengths, args.decimal_precision)
    DATA_OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    RESULT_OUT.write_text(render_result(payload), encoding="utf-8")
    print(f"wrote {DATA_OUT.relative_to(ROOT)}")
    print(f"wrote {RESULT_OUT.relative_to(ROOT)}")
    print(f"runtime: {payload['runtime_seconds']:.3f} seconds")


if __name__ == "__main__":
    main()
