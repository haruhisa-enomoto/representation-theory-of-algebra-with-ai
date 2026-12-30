"""Evaluate the special biserial counting formulas, using integer arithmetic."""

import argparse
import json
from functools import cache
from math import comb, factorial, gcd, lcm
from pathlib import Path


@cache
def phi(n):
    return sum(gcd(n, i) == 1 for i in range(n))


def bare_cycles(n):
    rotations = sum(2 ** gcd(n, i) for i in range(n))
    reflections = (n // 2) * 2 ** (n // 2) if n % 2 == 0 else 0
    return (rotations + reflections) // (2 * n) - 1


def bare_bells(n, general):
    twice = 0
    for r in range(1, n + 1):
        for s in range(1, n + 2 - r):
            b = n + 1 - r - s
            if b == 0 and not general:
                continue
            left, right = 2 ** max(0, r - 2), 2 ** max(0, s - 2)
            twice += left * right * (2**b if general else 2**b - 2)
            if r == s and b % 2 == 0:
                twice += left * 2 ** (b // 2)
            if b == 0:
                twice -= 1 + (r == s)
    assert twice % 2 == 0
    return twice // 2


@cache
def match(d, i, j):
    return [comb(i, u) * comb(j, u) * factorial(u) * d**u for u in range(min(i, j) + 1)]


def counts(limit):
    # Common denominator for all group averages.
    den = 4 * lcm(*range(1, 2 * limit + 1))
    cycles, bells, wheels, cycles0, bells0 = [[0] * (limit + 1) for _ in range(5)]

    def term(part, before, d, i, j, weight, extra_pair=False, bare=None):
        if bare is not None and before <= limit:
            bare[before] += weight
        for u, ways in enumerate(match(d, i, j)):
            n = before - d * u
            if n <= limit:
                assert n >= 1
                part[n] += weight * ways
            if extra_pair and n - 1 <= limit:
                assert n >= 2
                part[n - 1] += weight * ways

    for size in range(2, 2 * limit + 1):
        # Rotations. A base circuit has an even positive number of switches.
        for d in range(1, size // 2 + 1):
            if size % d:
                continue
            f = size // d
            for a in range(1, f // 2 + 1):
                term(
                    cycles,
                    size,
                    d,
                    a,
                    a,
                    (den // size) * phi(d) * comb(f, 2 * a),
                    bare=cycles0,
                )
        if size % 2 == 0:
            # Reflection through two vertices. Count the switches in the half word.
            f = size // 2
            for h in range(f):
                term(
                    cycles,
                    size,
                    2,
                    h // 2,
                    (h + 1) // 2,
                    (den // 2) * comb(f - 1, h),
                    h % 2 == 0,
                    cycles0,
                )

        # Ordered barbell and exchange. [z^(size+1)] (z/(1-z))^l = C(size,l-1).
        for a in range((size + 1) // 2):
            w = den * comb(a + 2, 2)
            term(bells, size, 1, a + 1, a + 1, w * comb(size, 4 + 2 * a), bare=bells0)
            term(bells, size, 1, a, a + 1, w * comb(size, 3 + 2 * a), bare=bells0)
            if size % 2 == 1:
                f = (size + 1) // 2
                term(
                    bells,
                    size,
                    2,
                    a,
                    a,
                    den * (a + 1) * comb(f - 1, 1 + 2 * a),
                    bare=bells0,
                )
                term(
                    bells,
                    size,
                    2,
                    a,
                    a + 1,
                    den * (a + 1) * comb(f - 1, 2 + 2 * a),
                    bare=bells0,
                )

        # Wheels. Group by rotation order d, t positive bars per period,
        # a internal sources per period and l positive blocks of bar signs.
        for d in range(1, size // 2 + 1):
            if size % d:
                continue
            f = size // d
            for t in range(1, f // 2 + 1):
                factor = phi(d) * d**t * factorial(t)
                for a in range(f // 2 - t + 1):
                    if size - d * a > limit:
                        continue
                    signs = sum(
                        (den // (d * ell))
                        * comb(t - 1, ell - 1) ** 2
                        * comb(2 * t + a - t + ell - 1, a - t + ell)
                        for ell in range(max(1, t - a), t + 1)
                    )
                    term(
                        wheels,
                        size,
                        d,
                        a,
                        a,
                        signs * factor * comb(f + t - 1, 3 * t + 2 * a - 1),
                    )

    assert all(
        v % den == 0 for part in (cycles, bells, wheels, cycles0, bells0) for v in part
    )
    rows = []
    for n in range(1, limit + 1):
        c, b, w, c0, b0 = (
            part[n] // den for part in (cycles, bells, wheels, cycles0, bells0)
        )
        assert c0 == bare_cycles(n) and b0 == bare_bells(n, False)
        tau_inf = c0 + b0
        tau_min = c0 + bare_bells(n, True)
        assert c >= c0 and b >= b0 and tau_min >= tau_inf
        rows.append(
            dict(
                n=n,
                cycles=c,
                barbells=b,
                wheels=w,
                cycles0=c0,
                barbells0=b0,
                rep_min_tau_fin=c + b + w - tau_inf,
                rep_min_tau_inf=tau_inf,
                tau_min=tau_min,
            )
        )
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("limit", type=int)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("choose a positive rank bound")
    rows = counts(args.limit)
    args.output.parent.mkdir(exist_ok=True, parents=True)
    args.output.write_text(json.dumps(rows, indent=2) + "\n")
