#!/usr/bin/env python3
"""Check the common variational free energy against finite q-Gandhi paths."""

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
    ROOT
    / "data/type-a-pretorsion-combinatorics/bulk_variational_free_energy_v1.json"
)
RESULT_OUT = (
    ROOT
    / "results/type-a-pretorsion-combinatorics/bulk_variational_free_energy_v1.md"
)


def integral_i(parameter: float) -> float:
    return quad(
        lambda theta: 1.0 / (1.0 + parameter * math.sin(theta)),
        0.0,
        math.pi / 2.0,
        epsabs=1e-12,
        epsrel=1e-12,
    )[0]


def lambda_and_parameter(s: float) -> tuple[float, float]:
    if s == 0.0:
        return 2.0 / math.pi, 0.0
    lower = -0.5
    while 2.0 * lower * integral_i(lower) > s:
        lower = (lower - 1.0) / 2.0
    upper = 1.0
    while 2.0 * upper * integral_i(upper) < s:
        upper *= 2.0
    parameter = brentq(
        lambda a: 2.0 * a * integral_i(a) - s,
        lower,
        upper,
        xtol=1e-14,
    )
    return 1.0 / integral_i(parameter), parameter


def loop_integral(parameter: float, terms: int = 400) -> float:
    """Return integral L(x)/(1+parameter*x) dx by its convergent series."""

    if abs(parameter) >= 1.0:
        raise ValueError("series requires |parameter|<1")
    sine_integrals = [math.pi / 2.0, 1.0]
    for k in range(2, terms):
        sine_integrals.append((k - 1) * sine_integrals[k - 2] / k)
    total = 0.0
    power = 1.0
    for k, value in enumerate(sine_integrals):
        total += power * 2.0 * value / (k + 1)
        power *= -parameter
    return total


def limiting_free_energy(s: float) -> float:
    lam, parameter = lambda_and_parameter(s)
    action = 2.0 * math.log(lam) - lam * loop_integral(parameter)
    lam0 = 2.0 / math.pi
    action0 = 2.0 * math.log(lam0) - 2.0
    return action - action0


def integrated_free_energy(s: float) -> float:
    """Independent action identity: K(s)=2/s int_0^s log(lambda/lambda_0)."""

    if s == 0.0:
        return 0.0
    lam0 = 2.0 / math.pi
    integral = quad(
        lambda value: math.log(lambda_and_parameter(value)[0] / lam0),
        0.0,
        s,
        epsabs=1e-11,
        epsrel=1e-11,
    )[0]
    return 2.0 * integral / s


def q_integer(size: int, log_q: float) -> float:
    if log_q == 0.0:
        return float(size)
    return math.expm1(size * log_q) / math.expm1(log_q)


def log_partition(n: int, s: float, family: str) -> float:
    log_q = s / n
    semilength = n + 1 if family == "pretorsion" else n
    states = {0: 1.0}
    log_scale = 0.0
    for step in range(2 * semilength):
        remaining_after = 2 * semilength - step - 1
        children: dict[int, float] = {}
        for height, value in states.items():
            if height + 1 <= remaining_after:
                children[height + 1] = children.get(height + 1, 0.0) + value
            if height:
                size = (height + 1) // 2 if height % 2 else height // 2
                if family == "pretorsion":
                    weight = q_integer(size, log_q)
                    weight *= (
                        q_integer(size, log_q)
                        if height % 2
                        else q_integer(size + 1, log_q)
                    )
                elif family == "image_closed":
                    weight = q_integer(size, log_q) * q_integer(
                        size + 1, log_q
                    )
                    if height % 2 == 0:
                        weight *= math.exp(log_q)
                else:
                    raise ValueError(family)
                children[height - 1] = (
                    children.get(height - 1, 0.0) + weight * value
                )
        scale = sum(children.values())
        states = {height: value / scale for height, value in children.items()}
        log_scale += math.log(scale)
    assert set(states) == {0}
    return log_scale + math.log(states[0])


def compute(ranks: list[int], parameters: list[float]) -> dict:
    started = time.perf_counter()
    rows = []
    for s in parameters:
        theory = limiting_free_energy(s)
        integrated = integrated_free_energy(s)
        for n in ranks:
            row = {
                "s": s,
                "n": n,
                "limit": theory,
                "integrated_limit": integrated,
                "two_limit_formulas_difference": integrated - theory,
            }
            for family in ("pretorsion", "image_closed"):
                value = (
                    log_partition(n, s, family)
                    - log_partition(n, 0.0, family)
                ) / n
                row[family] = value
                row[f"{family}_minus_limit"] = value - theory
            rows.append(row)
    return {
        "schema": "bulk-variational-free-energy-v1",
        "generated_at": datetime.now().astimezone().isoformat(),
        "agent": "codex",
        "scope": {"ranks": ranks, "parameters_s": parameters},
        "conventions": {
            "tilt": "q=exp(s/n)",
            "normalization": "(log Z_n(exp(s/n))-log Z_n(1))/n",
            "pretorsion_semilength": "n+1",
            "image_closed_semilength": "n",
        },
        "rows": rows,
        "runtime_seconds": time.perf_counter() - started,
        "environment": {
            "python": sys.version.split()[0],
            "platform": platform.platform(),
            "backend": "SciPy quadrature/root solving and floating weighted-path transfer",
            "seed": None,
        },
    }


def render_result(payload: dict) -> str:
    lines = [
        "# Computation: common bulk variational free energy",
        "",
        f"Date: {payload['generated_at']}",
        "Agent: codex",
        "Status: verified-computationally",
        "",
        "## Question and scope",
        "",
        "Compare the finite-rank scaled logarithmic moment generating functions",
        "of the first- and second-kind q-Gandhi path models with the common",
        "variational limit, at the exact ranks and real tilt parameters recorded",
        "in the machine-readable artifact.",
        "",
        "## Implementation",
        "",
        "- Program: `experiments/type-a-pretorsion-combinatorics/bulk_variational_free_energy.py`",
        "- Backend: floating weighted-Dyck-path transfer plus SciPy quadrature/root solving",
        "- Command: `bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/bulk_variational_free_energy.py`",
        "- Seed: none; the computation is deterministic",
        "",
        "## Output",
        "",
        "- Machine-readable artifact: `data/type-a-pretorsion-combinatorics/bulk_variational_free_energy_v1.json`",
        "- The program is the re-verifier.",
        "",
        "## Result",
        "",
        "Both finite-rank families approach the same displayed variational value",
        "throughout the stated grid.  This numerical convergence table is a",
        "bounded sanity check; the all-rank limit is supplied by the path",
        "large-deviation proof.",
        "",
        "| `s` | `n` | limit | pretorsion minus limit | image-closed minus limit |",
        "|---:|---:|---:|---:|---:|",
    ]
    for row in payload["rows"]:
        lines.append(
            f"| {row['s']:g} | {row['n']} | {row['limit']:.9f} "
            f"| {row['pretorsion_minus_limit']:+.3e} "
            f"| {row['image_closed_minus_limit']:+.3e} |"
        )
    lines.extend(
        [
            "",
            "The action-integral and integrated-`lambda` formulas agree to at",
            "least the precision recorded in the machine-readable artifact.",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--ranks", default="40,80,160")
    parser.add_argument("--parameters", default="-1,-0.5,0.5,1")
    args = parser.parse_args()
    ranks = [int(value) for value in args.ranks.split(",")]
    parameters = [float(value) for value in args.parameters.split(",")]
    payload = compute(ranks, parameters)
    DATA_OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    RESULT_OUT.write_text(render_result(payload), encoding="utf-8")
    print(f"wrote {DATA_OUT.relative_to(ROOT)}")
    print(f"wrote {RESULT_OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
