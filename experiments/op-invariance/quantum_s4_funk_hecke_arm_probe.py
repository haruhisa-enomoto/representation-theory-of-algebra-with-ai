"""Exact rational audit of the quantum-S4 Funk--Hecke arm multiplier.

Coulembier's quantum Funk--Hecke theorem (arXiv:1105.0585v2,
Theorem 9) gives the multiplier ``alpha_{k,l}`` of the generalized
inner-product power of degree ``l`` on degree-``k`` harmonics.  In quantum
dimension five, the q-binomial kernel below has normalized multiplier

    Gaussian(M,k)_q / Gaussian(M+k+3,k)_q.

For the four-arm conjecture, ``M=x+1``, so this is exactly ``F_x(k)``.
The common sphere-volume factor in Coulembier's formula is omitted because
all checks divide by the degree-zero multiplier.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = ROOT / "data/op-invariance/quantum_s4_funk_hecke_arm_probe.json"
RESULT_PATH = ROOT / "results/op-invariance/quantum_s4_funk_hecke_arm_probe.md"
COMMAND = (
    "bash tools/uv-run python "
    "experiments/op-invariance/quantum_s4_funk_hecke_arm_probe.py"
)


def q_integer(n: int, q: Fraction) -> Fraction:
    return (q**n - 1) / (q - 1)


def q_factorial(n: int, q: Fraction) -> Fraction:
    answer = Fraction(1)
    for j in range(1, n + 1):
        answer *= q_integer(j, q)
    return answer


def q_binomial(n: int, k: int, q: Fraction) -> Fraction:
    return q_factorial(n, q) / (q_factorial(k, q) * q_factorial(n - k, q))


def q2_gamma_half(twice_argument: int, q: Fraction) -> Fraction:
    """Gamma_{q^2}(twice_argument/2), with Gamma_{q^2}(1/2)=1."""

    answer = Fraction(1)
    for odd in range(1, twice_argument, 2):
        answer *= (q**odd - 1) / (q**2 - 1)
    return answer


def coulembier_alpha(k: int, ell: int, q: Fraction) -> Fraction:
    """Theorem-9 multiplier in dimension five, modulo a common factor."""

    if ell < k or (ell + k) % 2:
        return Fraction(0)
    radial = (ell - k) // 2
    mu = 1 + q ** (-3)  # 1+q^(2-m), m=5
    return q_factorial(ell, q) / (
        mu**ell
        * q_factorial(radial, q**2)
        * q2_gamma_half(k + ell + 5, q)
    )


def kernel_coefficient(M: int, ell: int, q: Fraction) -> Fraction:
    z = (q**2 - q + 1) * q ** (-(M + 2))
    return q_binomial(M, ell, q) * q ** (ell * (ell - 1) // 2) * z**ell


def multiplier(M: int, k: int, q: Fraction) -> Fraction:
    return sum(
        kernel_coefficient(M, ell, q) * coulembier_alpha(k, ell, q)
        for ell in range(M + 1)
    )


def target(M: int, k: int, q: Fraction) -> Fraction:
    if k > M:
        return Fraction(0)
    return q_binomial(M, k, q) / q_binomial(M + k + 3, k, q)


def encode(value: Fraction) -> dict[str, int]:
    return {"numerator": value.numerator, "denominator": value.denominator}


def build_payload() -> dict:
    q_values = (Fraction(1, 2), Fraction(2, 3), Fraction(3, 2), Fraction(2))
    max_M = 9
    runs = []
    for q in q_values:
        checked = 0
        for M in range(max_M + 1):
            trivial = multiplier(M, 0, q)
            for k in range(M + 1):
                actual = multiplier(M, k, q) / trivial
                expected = target(M, k, q)
                if actual != expected:
                    raise AssertionError((q, M, k, actual, expected))
                checked += 1
        sample_M = 3
        trivial = multiplier(sample_M, 0, q)
        runs.append(
            {
                "q": encode(q),
                "max_M": max_M,
                "checked_M_k_pairs": checked,
                "M3_normalized_multipliers": [
                    encode(multiplier(sample_M, k, q) / trivial)
                    for k in range(sample_M + 1)
                ],
            }
        )
    return {
        "schema": "op_invariance_quantum_s4_funk_hecke_arm_probe_v1",
        "date": "2026-07-13",
        "command": COMMAND,
        "source": {
            "paper": "Kevin Coulembier, The Fourier Transform on Quantum Euclidean Space, arXiv:1105.0585v2",
            "local_tex": "references/items/arxiv/1105.0585v2/source/sigma11-047.tex",
            "theorem_lines": "1110-1148",
        },
        "dimension": 5,
        "kernel": (
            "K_M=sum_l Gaussian(M,l)_q q^(l(l-1)/2) z_M^l "
            "<X|Y>^(l), z_M=(q^2-q+1)q^(-M-2)"
        ),
        "identity": (
            "lambda_(M,k)/lambda_(M,0)="
            "Gaussian(M,k)_q/Gaussian(M+k+3,k)_q"
        ),
        "runs": runs,
        "verified_scope": (
            "exact rational arithmetic for q in {1/2,2/3,3/2,2}, "
            "0<=M<=9, and every 0<=k<=M"
        ),
    }


def render(payload: dict) -> str:
    return f"""# Quantum-S4 Funk--Hecke arm probe

Date: {payload['date']}

Command: `{payload['command']}`

Using Coulembier's quantum Funk--Hecke multiplier in dimension five, the
kernel

```text
{payload['kernel']}
```

has normalized degree-`k` multiplier

```text
{payload['identity']}.
```

With `M=x+1`, this is the four-arm factor `F_x(k)`.  The classical limit
of the kernel is `(1+<X,Y>)^M`.

Verified scope: {payload['verified_scope']}.

This checks the arm-level harmonic dictionary only.  It does not identify
the normalized ORT four-cycle with the corresponding twisted quantum-sphere
trace.
"""


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    payload = build_payload()
    markdown = render(payload)
    if args.write:
        DATA_PATH.write_text(json.dumps(payload, indent=2) + "\n")
        RESULT_PATH.write_text(markdown)
    else:
        if payload != json.loads(DATA_PATH.read_text()):
            raise AssertionError("fresh payload differs from paired JSON")
        if markdown != RESULT_PATH.read_text():
            raise AssertionError("fresh summary differs from paired Markdown")
    print(payload["verified_scope"])


if __name__ == "__main__":
    main()
