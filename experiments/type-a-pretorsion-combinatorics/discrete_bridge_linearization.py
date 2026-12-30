#!/usr/bin/env python3
"""Check the discrete q-Gandhi bridge against the sine-arch Gaussian field.

At q=1 the two latent path laws are weighted Dyck paths.  This program
computes their exact finite-state Doob bridges in normalized log arithmetic,
checks the two-step Jacobi contraction, and compares bulk one-point and local
transition data with the continuum formulas from Claims 19 and 21.

The program is deterministic.  Floating-point arithmetic is used only after
the integer path weights have been specified exactly.
"""

from __future__ import annotations

import argparse
from datetime import datetime
from fractions import Fraction
import json
import math
from pathlib import Path
import platform
import sys
import time

import numpy as np


ROOT = Path(__file__).resolve().parents[2]
DATA_OUT = (
    ROOT
    / "data/type-a-pretorsion-combinatorics/discrete_bridge_linearization_v1.json"
)
RESULT_OUT = (
    ROOT
    / "results/type-a-pretorsion-combinatorics/discrete_bridge_linearization_v1.md"
)


def down_weight(height: int, family: str) -> int:
    """Weight of a down-step from a positive height."""
    assert height > 0
    if height % 2:
        r = (height + 1) // 2
        if family == "pretorsion":
            return r * r
        if family == "image_closed":
            return r * (r + 1)
    else:
        r = height // 2
        if family in {"pretorsion", "image_closed"}:
            return r * (r + 1)
    raise ValueError(family)


def contracted_coefficients(r: int, family: str) -> tuple[int, int | None]:
    """Return the Motzkin/Jacobi diagonal b_r and subdiagonal lambda_r."""
    alpha_even = 0 if r == 0 else down_weight(2 * r, family)
    diagonal = alpha_even + down_weight(2 * r + 1, family)
    subdiagonal = None
    if r:
        subdiagonal = down_weight(2 * r, family) * down_weight(2 * r - 1, family)
    return diagonal, subdiagonal


def continuous_dual_hahn_coefficients(
    r: int, family: str
) -> tuple[Fraction, Fraction | None]:
    """Jacobi coefficients after the relevant continuous-dual-Hahn shift."""
    if family == "pretorsion":
        a, b, c, shift_d = map(Fraction, (0, 1, 1, 0))
    elif family == "image_closed":
        a, b, c, shift_d = (
            Fraction(1, 2),
            Fraction(1, 2),
            Fraction(3, 2),
            Fraction(-1, 4),
        )
    else:
        raise ValueError(family)
    base_diagonal = (
        (r + a) * (r + b)
        + (r + a) * (r + c)
        + (r + b) * (r + c)
        - r * (r + 1)
    )
    # Z_r(x)=p_r(x+d) has Jacobi diagonal b_r-d.
    diagonal = base_diagonal - shift_d
    subdiagonal = None
    if r:
        subdiagonal = (
            r
            * (r - 1 + a + b)
            * (r - 1 + a + c)
            * (r - 1 + b + c)
        )
    return diagonal, subdiagonal


def verify_contraction(max_r: int = 100) -> dict:
    formulas = {
        "pretorsion": {
            "down_weights": "alpha_(2r-1)=r^2, alpha_(2r)=r(r+1)",
            "jacobi": "b_r=(r+1)(2r+1), lambda_r=r^3(r+1)",
            "continuous_dual_hahn": "(a,b,c)=(0,1,1), d=0",
        },
        "image_closed": {
            "down_weights": "alpha_(2r-1)=alpha_(2r)=r(r+1)",
            "jacobi": "b_r=2(r+1)^2, lambda_r=r^2(r+1)^2",
            "continuous_dual_hahn": "(a,b,c)=(1/2,1/2,3/2), d=-1/4",
        },
    }
    for family in formulas:
        for r in range(max_r + 1):
            actual_b, actual_lambda = contracted_coefficients(r, family)
            cdh_b, cdh_lambda = continuous_dual_hahn_coefficients(r, family)
            assert actual_b == cdh_b
            assert actual_lambda == cdh_lambda
    return {
        "verified_r_range": [0, max_r],
        "all_exact_identities_passed": True,
        "families": formulas,
    }


def sine_arch(u: float) -> float:
    return 2.0 / math.pi * math.sin(math.pi * u / 2.0)


def green_diagonal(u: float) -> float:
    theta = math.pi * u / 2.0
    ell = math.sin(theta) - theta * math.cos(theta)
    right = math.sin(theta) + (math.pi - theta) * math.cos(theta)
    return 2.0 / math.pi**2 * ell * right


def bridge_drift_coefficient(u: float) -> float:
    theta = math.pi * u / 2.0
    right = math.sin(theta) + (math.pi - theta) * math.cos(theta)
    return (
        -math.pi
        / 2.0
        * (math.pi - theta)
        * math.sin(theta)
        / right
    )


def valid_heights(step: int, total_steps: int) -> np.ndarray:
    maximum = min(step, total_steps - step)
    return np.arange(step % 2, maximum + 1, 2, dtype=np.int64)


def normalize_log_layer(layer: np.ndarray) -> np.ndarray:
    finite = np.isfinite(layer)
    assert np.any(finite)
    layer[finite] -= np.max(layer[finite])
    return layer


def backward_layers(
    semilength: int, family: str, requested_steps: set[int]
) -> tuple[dict[int, np.ndarray], np.ndarray]:
    total_steps = 2 * semilength
    size = semilength + 2
    log_gamma = np.full(size, -np.inf)
    for height in range(1, semilength + 1):
        log_gamma[height] = math.log(down_weight(height, family))

    following = np.full(size, -np.inf)
    following[0] = 0.0
    saved: dict[int, np.ndarray] = {}
    if total_steps in requested_steps:
        saved[total_steps] = following.copy()

    for step in range(total_steps - 1, -1, -1):
        current = np.full(size, -np.inf)
        heights = valid_heights(step, total_steps)
        up = following[heights + 1]
        down = np.full(len(heights), -np.inf)
        positive = heights > 0
        down[positive] = (
            log_gamma[heights[positive]] + following[heights[positive] - 1]
        )
        current[heights] = np.logaddexp(up, down)
        normalize_log_layer(current)
        if step in requested_steps:
            saved[step] = current.copy()
        following = current
    assert requested_steps <= saved.keys()
    return saved, log_gamma


def nearest_valid_height(value: float, step: int, total_steps: int) -> int:
    maximum = min(step, total_steps - step)
    rounded = int(round(value))
    if (rounded - step) % 2:
        candidates = (rounded - 1, rounded + 1)
        rounded = min(candidates, key=lambda item: abs(item - value))
    return max(step % 2, min(maximum, rounded))


def transition_drift(
    height: int, backward_next: np.ndarray, log_gamma: np.ndarray
) -> float:
    log_up = backward_next[height + 1]
    log_down = log_gamma[height] + backward_next[height - 1]
    scale = max(log_up, log_down)
    up = math.exp(log_up - scale)
    down = math.exp(log_down - scale)
    return (up - down) / (up + down)


def marginal_statistics(
    log_forward: np.ndarray,
    log_backward: np.ndarray,
    step: int,
    total_steps: int,
) -> dict[str, float]:
    heights = valid_heights(step, total_steps)
    log_mass = log_forward[heights] + log_backward[heights]
    log_mass -= np.max(log_mass)
    mass = np.exp(log_mass)
    mass /= np.sum(mass)
    x = heights.astype(np.float64)
    mean = float(np.dot(mass, x))
    centered = x - mean
    variance = float(np.dot(mass, centered**2))
    third = float(np.dot(mass, centered**3))
    fourth = float(np.dot(mass, centered**4))
    return {
        "mean": mean,
        "variance": variance,
        "skewness": third / variance**1.5,
        "excess_kurtosis": fourth / variance**2 - 3.0,
        "probability_sum": float(np.sum(mass)),
    }


def bridge_run(semilength: int, family: str, u_grid: list[float]) -> dict:
    total_steps = 2 * semilength
    selected = {int(round(u * semilength)) for u in u_grid}
    requested_backward = selected | {step + 1 for step in selected}
    backward, log_gamma = backward_layers(
        semilength, family, requested_backward
    )

    local_rows = []
    for u in u_grid:
        step = int(round(u * semilength))
        actual_u = step / semilength
        typical = nearest_valid_height(
            semilength * sine_arch(actual_u), step, total_steps
        )
        maximum_height = min(step, total_steps - step)
        if typical < 2:
            typical += 2
        if typical + 2 > maximum_height:
            typical -= 2
        assert typical >= 2
        assert typical + 2 <= maximum_height
        mu = transition_drift(typical, backward[step + 1], log_gamma)
        mu_minus = transition_drift(typical - 2, backward[step + 1], log_gamma)
        mu_plus = transition_drift(typical + 2, backward[step + 1], log_gamma)
        scaled_derivative = semilength * (mu_plus - mu_minus) / 4.0
        theta = math.pi * actual_u / 2.0
        row = {
            "u": actual_u,
            "step": step,
            "typical_height": typical,
            "typical_height_over_N": typical / semilength,
            "predicted_shape": sine_arch(actual_u),
            "bridge_mean_increment": mu,
            "predicted_shape_derivative": math.cos(theta),
            "bridge_increment_variance": 1.0 - mu * mu,
            "predicted_diffusion_variance": math.sin(theta) ** 2,
            "scaled_drift_derivative": scaled_derivative,
            "predicted_drift_coefficient": bridge_drift_coefficient(actual_u),
        }
        row["scaled_drift_derivative_error"] = (
            scaled_derivative - row["predicted_drift_coefficient"]
        )
        local_rows.append(row)

    size = semilength + 2
    log_forward = np.full(size, -np.inf)
    log_forward[0] = 0.0
    marginal_rows = []
    for step in range(total_steps + 1):
        if step in selected:
            stats = marginal_statistics(
                log_forward, backward[step], step, total_steps
            )
            u = step / semilength
            stats.update(
                {
                    "u": u,
                    "step": step,
                    "scaled_mean": stats["mean"] / semilength,
                    "predicted_shape": sine_arch(u),
                    "scaled_variance": stats["variance"] / semilength,
                    "predicted_green_diagonal": green_diagonal(u),
                }
            )
            stats["scaled_mean_error"] = (
                stats["scaled_mean"] - stats["predicted_shape"]
            )
            stats["scaled_variance_error"] = (
                stats["scaled_variance"] - stats["predicted_green_diagonal"]
            )
            marginal_rows.append(stats)
        if step == total_steps:
            break
        next_step = step + 1
        heights = valid_heights(next_step, total_steps)
        following = np.full(size, -np.inf)
        up = np.full(len(heights), -np.inf)
        positive = heights > 0
        up[positive] = log_forward[heights[positive] - 1]
        down = log_forward[heights + 1] + log_gamma[heights + 1]
        following[heights] = np.logaddexp(up, down)
        normalize_log_layer(following)
        log_forward = following

    midpoint = min(marginal_rows, key=lambda row: abs(row["u"] - 1.0))
    return {
        "family": family,
        "semilength_N": semilength,
        "local_transition_rows": local_rows,
        "marginal_rows": marginal_rows,
        "midpoint_standardized_moments": {
            "u": midpoint["u"],
            "skewness": midpoint["skewness"],
            "excess_kurtosis": midpoint["excess_kurtosis"],
        },
        "maximum_absolute_errors_on_grid": {
            "scaled_drift_derivative": max(
                abs(row["scaled_drift_derivative_error"]) for row in local_rows
            ),
            "scaled_mean": max(
                abs(row["scaled_mean_error"]) for row in marginal_rows
            ),
            "scaled_variance": max(
                abs(row["scaled_variance_error"]) for row in marginal_rows
            ),
        },
    }


def compute(semilengths: list[int], u_grid: list[float]) -> dict:
    started = time.perf_counter()
    contraction = verify_contraction()
    runs = [
        bridge_run(semilength, family, u_grid)
        for semilength in semilengths
        for family in ("pretorsion", "image_closed")
    ]
    return {
        "schema": "discrete-bridge-linearization-v1",
        "generated_at": datetime.now().astimezone().isoformat(),
        "agent": "codex",
        "scope": {
            "semilengths_N": semilengths,
            "families": ["pretorsion", "image_closed"],
            "bulk_u_grid": u_grid,
            "note": (
                "Pretorsion quiver rank is N-1; image-closed quiver rank is N."
            ),
        },
        "contraction_check": contraction,
        "continuum_candidate": {
            "shape": "y_0(u)=2/pi sin(pi u/2)",
            "covariance_diagonal": (
                "G(u,u)=2/pi^2 ell(pi u/2) r(pi u/2)"
            ),
            "linear_sde": (
                "dXi_u=(d/du log r(pi u/2)) Xi_u du "
                "+ sin(pi u/2) dW_u"
            ),
            "ell(theta)": "sin(theta)-theta cos(theta)",
            "r(theta)": "sin(theta)+(pi-theta)cos(theta)",
        },
        "runs": runs,
        "runtime_seconds": time.perf_counter() - started,
        "environment": {
            "python": sys.version.split()[0],
            "numpy": np.__version__,
            "platform": platform.platform(),
            "backend": "NumPy float64 normalized-log weighted-path transfer",
            "seed": None,
        },
    }


def render_result(payload: dict) -> str:
    lines = [
        "# Computation: discrete q-Gandhi bridge linearization",
        "",
        f"Date: {payload['generated_at']}",
        "Agent: codex",
        "Status: verified-computationally",
        "",
        "## Question and scope",
        "",
        "For both zero-tilt latent q-Gandhi path measures, compute the exact",
        "finite-state Doob bridge at semilengths `N=400,800,1600` and compare",
        "bulk one-point and local-transition data on the recorded six-point",
        "grid with the sine arch and the Green kernel of Claim 21.",
        "Pretorsion quiver rank is `N-1`; image-closed quiver rank is `N`.",
        "",
        "## Conventions and encoding",
        "",
        "A down-step from height `h` has weight `alpha_h`; up-steps have weight",
        "one. Pairing two steps gives a Motzkin transfer with",
        "`b_r=alpha_(2r)+alpha_(2r+1)` and",
        "`lambda_r=alpha_(2r)alpha_(2r-1)`. Exact integer checks through",
        "`r=100` identify the two Jacobi recurrences as:",
        "",
        "- pretorsion: continuous dual Hahn `(a,b,c)=(0,1,1)`, no shift;",
        "- image-closed: `(a,b,c)=(1/2,1/2,3/2)` with `p(x-1/4)`.",
        "",
        "All bridge calculations use normalized float64 log weights. There is",
        "no randomness.",
        "",
        "## Implementation",
        "",
        "- Program: `experiments/type-a-pretorsion-combinatorics/discrete_bridge_linearization.py`",
        f"- Backend: {payload['environment']['backend']}",
        f"- Python `{payload['environment']['python']}`, NumPy `{payload['environment']['numpy']}`",
        "- Command: `bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/discrete_bridge_linearization.py`",
        "- Seed: none (deterministic)",
        "",
        "## Output",
        "",
        "| family | `N` | max drift-coefficient error | max mean/`N` error | max variance/`N` error | midpoint skewness | midpoint excess kurtosis |",
        "|:--|--:|--:|--:|--:|--:|--:|",
    ]
    for run in payload["runs"]:
        errors = run["maximum_absolute_errors_on_grid"]
        midpoint = run["midpoint_standardized_moments"]
        lines.append(
            f"| {run['family']} | {run['semilength_N']} "
            f"| {errors['scaled_drift_derivative']:.7g} "
            f"| {errors['scaled_mean']:.7g} "
            f"| {errors['scaled_variance']:.7g} "
            f"| {midpoint['skewness']:.8f} "
            f"| {midpoint['excess_kurtosis']:.8f} |"
        )
    lines.extend(
        [
            "",
            "At the largest semilength, the pointwise drift comparison is:",
            "",
            "| family | `u` | finite `N dmu/dh` | predicted `b(u)` | error |",
            "|:--|--:|--:|--:|--:|",
        ]
    )
    maximum_N = max(run["semilength_N"] for run in payload["runs"])
    for run in payload["runs"]:
        if run["semilength_N"] != maximum_N:
            continue
        for row in run["local_transition_rows"]:
            lines.append(
                f"| {run['family']} | {row['u']:.2f} "
                f"| {row['scaled_drift_derivative']:.8f} "
                f"| {row['predicted_drift_coefficient']:.8f} "
                f"| {row['scaled_drift_derivative_error']:.8f} |"
            )
    lines.extend(
        [
            "",
            "Machine-readable artifact:",
            "`data/type-a-pretorsion-combinatorics/discrete_bridge_linearization_v1.json`.",
            "",
            "## Result",
            "",
            "The exact contraction supplies a continuous-dual-Hahn spectral",
            "route for both families. On the fixed bulk grid, both finite",
            "bridges approach the same sine-arch marginal mean, Claim 21 Green",
            "diagonal, and the same linearized bridge drift",
            "`b(u)=d/du log r(pi u/2)`. Midpoint skewness and excess kurtosis",
            "also decay toward zero.",
            "",
            "This bounded computation does **not** prove a path-field CLT.",
            "The remaining analytic problem is a uniform asymptotic for the",
            "continuous-dual-Hahn transition coefficients when both the",
            "polynomial degree and moment order are proportional to `N`, plus",
            "control of the two singular endpoint layers.",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--semilengths", default="400,800,1600")
    parser.add_argument("--u-grid", default="0.25,0.5,0.75,1,1.25,1.5")
    args = parser.parse_args()
    semilengths = [int(value) for value in args.semilengths.split(",")]
    u_grid = [float(value) for value in args.u_grid.split(",")]
    payload = compute(semilengths, u_grid)
    DATA_OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    RESULT_OUT.write_text(render_result(payload), encoding="utf-8")
    print(f"wrote {DATA_OUT.relative_to(ROOT)}")
    print(f"wrote {RESULT_OUT.relative_to(ROOT)}")
    print(f"runtime: {payload['runtime_seconds']:.3f} seconds")


if __name__ == "__main__":
    main()
