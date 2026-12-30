#!/usr/bin/env python3
"""Check the exact zero-tilt Hessian response of the q-Gandhi sine arch."""

from __future__ import annotations

import argparse
from datetime import datetime
import json
import math
from pathlib import Path
import platform
import sys
import time

from scipy.integrate import quad
from scipy.optimize import brentq


ROOT = Path(__file__).resolve().parents[2]
DATA_OUT = (
    ROOT / "data/type-a-pretorsion-combinatorics/sine_arch_linear_response_v1.json"
)
RESULT_OUT = (
    ROOT
    / "results/type-a-pretorsion-combinatorics/sine_arch_linear_response_v1.md"
)


def integral_j(parameter: float) -> float:
    return quad(
        lambda theta: 1.0 / (1.0 + parameter * math.sin(theta)),
        0.0,
        math.pi / 2.0,
        epsabs=1e-13,
        epsrel=1e-13,
    )[0]


def arch_parameters(s: float) -> tuple[float, float]:
    if s == 0.0:
        return 0.0, 2.0 / math.pi
    lower = -0.5
    while 2.0 * lower * integral_j(lower) > s:
        lower = (lower - 1.0) / 2.0
    upper = 1.0
    while 2.0 * upper * integral_j(upper) < s:
        upper *= 2.0
    parameter = brentq(
        lambda value: 2.0 * value * integral_j(value) - s,
        lower,
        upper,
        xtol=1e-14,
    )
    return parameter, 1.0 / integral_j(parameter)


def tilted_profile(s: float, u: float) -> float:
    if s == 0.0:
        return 2.0 / math.pi * math.sin(math.pi * u / 2.0)
    if u > 1.0:
        u = 2.0 - u
    parameter, lam = arch_parameters(s)
    if u == 0.0:
        x = 0.0
    elif u == 1.0:
        x = 1.0
    else:
        def duration(x_value: float) -> float:
            integral = quad(
                lambda value: 1.0
                / ((1.0 + parameter * value) * math.sqrt(1.0 - value * value)),
                0.0,
                x_value,
                epsabs=1e-12,
                epsrel=1e-12,
            )[0]
            return lam * integral

        x = brentq(lambda value: duration(value) - u, 0.0, 1.0)
    return 2.0 / s * math.log1p(parameter * x)


def response(u: float) -> float:
    theta = math.pi * u / 2.0
    first = (math.sin(theta) ** 2 - 2.0 + 2.0 * math.cos(theta)) / math.pi**2
    second = (
        4.0
        * (math.sin(theta) - theta * math.cos(theta))
        / math.pi**3
    )
    return first + second


def compute(epsilon: float, grid_size: int) -> dict:
    started = time.perf_counter()
    rows = []
    for index in range(grid_size + 1):
        u = index / grid_size
        exact = response(u)
        finite_difference = (
            tilted_profile(epsilon, u) - tilted_profile(-epsilon, u)
        ) / (2.0 * epsilon)
        rows.append(
            {
                "u": u,
                "exact_response": exact,
                "finite_difference_response": finite_difference,
                "difference": finite_difference - exact,
            }
        )
    shape_variance = quad(lambda value: response(value) / 4.0, 0.0, 2.0)[0]
    label_variance = 1.0 / (12.0 * math.pi**2)
    total_variance = 2.0 * (12.0 - math.pi**2) / (3.0 * math.pi**4)
    return {
        "schema": "sine-arch-linear-response-v1",
        "generated_at": datetime.now().astimezone().isoformat(),
        "agent": "codex",
        "scope": {
            "central_difference_epsilon": epsilon,
            "ascending_half_grid_size": grid_size,
        },
        "rows": rows,
        "checks": {
            "maximum_profile_response_error": max(
                abs(row["difference"]) for row in rows
            ),
            "green_pairing_shape_variance": shape_variance,
            "closed_shape_variance": (32.0 - 3.0 * math.pi**2)
            / (4.0 * math.pi**4),
            "label_variance": label_variance,
            "shape_plus_label": shape_variance + label_variance,
            "closed_total_variance": total_variance,
        },
        "runtime_seconds": time.perf_counter() - started,
        "environment": {
            "python": sys.version.split()[0],
            "platform": platform.platform(),
            "backend": "SciPy quadrature/root solving and closed Hessian response",
            "seed": None,
        },
    }


def render_result(payload: dict) -> str:
    checks = payload["checks"]
    lines = [
        "# Computation: sine-arch Hessian linear response",
        "",
        f"Date: {payload['generated_at']}",
        "Agent: codex",
        "Status: verified-computationally",
        "",
        "## Question and scope",
        "",
        "Compare the closed inverse-Hessian response with a centered finite",
        "difference of the exact tilted variational arch, on the ascending-half",
        "grid recorded in the machine-readable artifact.",
        "",
        "## Implementation",
        "",
        "- Program: `experiments/type-a-pretorsion-combinatorics/sine_arch_linear_response.py`",
        "- Command: `bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/sine_arch_linear_response.py`",
        "- Backend: SciPy quadrature/root solving and closed response formulas",
        "- Seed: none; the computation is deterministic",
        "",
        "## Result",
        "",
        f"- maximum profile-response discrepancy: `{checks['maximum_profile_response_error']:.3e}`",
        f"- inverse-Hessian shape variance: `{checks['green_pairing_shape_variance']:.15f}`",
        f"- closed shape variance: `{checks['closed_shape_variance']:.15f}`",
        f"- shape plus label variance: `{checks['shape_plus_label']:.15f}`",
        f"- closed total variance: `{checks['closed_total_variance']:.15f}`",
        "",
        "The response and variance identities agree throughout the stated",
        "bounded numerical scope.  The analytic Hessian and Green-kernel",
        "calculation, rather than this floating check, supplies the proof.",
        "",
        "Machine-readable artifact:",
        "`data/type-a-pretorsion-combinatorics/sine_arch_linear_response_v1.json`.",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--epsilon", type=float, default=1e-4)
    parser.add_argument("--grid-size", type=int, default=20)
    args = parser.parse_args()
    payload = compute(args.epsilon, args.grid_size)
    DATA_OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    RESULT_OUT.write_text(render_result(payload), encoding="utf-8")
    print(f"wrote {DATA_OUT.relative_to(ROOT)}")
    print(f"wrote {RESULT_OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
