#!/usr/bin/env python3
"""Bivariate second-kind q-Gandhi theorem for image-closed linear A.

For the equioriented path algebra k(1 -> ... -> n), image-closed additive
subcategories are intersection-closed collections of intervals.  This script
checks the safe-start extension transfer, compares it with the Han--Zeng
second-kind q-Gandhi recurrence, and independently enumerates all interval
families in a closed finite scope.

All arithmetic is deterministic standard-library integer arithmetic.  This is
an interval-family computation, not a reimplementation of a module category.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
import platform
from collections.abc import Iterable
from datetime import datetime
from pathlib import Path


Interval = tuple[int, int]
Family = frozenset[Interval]
BiPoly = dict[tuple[int, int], int]  # (x degree, q degree) -> coefficient
QPoly = list[int]


def intervals(n: int) -> list[Interval]:
    return [(a, d) for a in range(1, n + 1) for d in range(a, n + 1)]


def intersection_closed(family: Family) -> bool:
    for left in family:
        for right in family:
            a = max(left[0], right[0])
            d = min(left[1], right[1])
            if a <= d and (a, d) not in family:
                return False
    return True


def safe_starts(family: Family, n: int) -> tuple[int, ...]:
    """Starts allowed for an interval ending at the new vertex n+1."""
    safe = []
    for a in range(1, n + 2):
        if all(
            (a, d) in family
            for b, d in family
            if b <= a <= d
        ):
            safe.append(a)
    return tuple(safe)


def extend(family: Family, new_endpoint: int, starts: Iterable[int]) -> Family:
    return family | frozenset((a, new_endpoint) for a in starts)


def closed_families(n: int) -> Iterable[Family]:
    ground = intervals(n)
    for mask in range(1 << len(ground)):
        family = frozenset(
            interval for index, interval in enumerate(ground) if mask >> index & 1
        )
        if intersection_closed(family):
            yield family


def add_qpoly(left: QPoly, right: QPoly) -> QPoly:
    out = [0] * max(len(left), len(right))
    for degree, coefficient in enumerate(left):
        out[degree] += coefficient
    for degree, coefficient in enumerate(right):
        out[degree] += coefficient
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def shift_scale(poly: QPoly, shift: int, scalar: int) -> QPoly:
    return [0] * shift + [scalar * coefficient for coefficient in poly]


def safe_state_transition(states: dict[int, QPoly]) -> dict[int, QPoly]:
    """Adjoin an endpoint, retaining only the number of safe starts."""
    out: dict[int, QPoly] = {}
    for k, source in states.items():
        # Empty new boundary: every old safe start survives, and one is born.
        out[k + 1] = add_qpoly(out.get(k + 1, [0]), source)

        # Nonempty new boundary.  Its least chosen safe start has rank j, and
        # t of the k-j later safe starts are also chosen.
        for j in range(1, k + 1):
            for t in range(0, k - j + 1):
                new_k = j + t + 1
                term = shift_scale(source, 1 + t, math.comb(k - j, t))
                out[new_k] = add_qpoly(out.get(new_k, [0]), term)
    return out


def safe_states(n: int) -> dict[int, QPoly]:
    states: dict[int, QPoly] = {1: [1]}  # empty family on [0]
    for _ in range(n):
        states = safe_state_transition(states)
    return states


def boundary_poly_from_safe_states(n: int) -> BiPoly:
    """Extend families on [n-1] and mark the chosen new boundary by x."""
    out: BiPoly = {}
    for k, source in safe_states(n - 1).items():
        for boundary_size in range(k + 1):
            choices = math.comb(k, boundary_size)
            for old_degree, coefficient in enumerate(source):
                key = (boundary_size, old_degree + boundary_size)
                out[key] = out.get(key, 0) + choices * coefficient
    return out


def gandhi_second_kind_next(poly: BiPoly) -> BiPoly:
    """Apply C -> (1+qx) Delta_q(xC), monomial by monomial."""
    out: BiPoly = {}
    for (x_degree, q_degree), coefficient in poly.items():
        # (1+qx) Delta_q(x^(x_degree+1))
        #   = sum_(r=0)^x_degree x^r(1+qx)^(x_degree-r+1).
        for r in range(x_degree + 1):
            power = x_degree - r + 1
            for s in range(power + 1):
                key = (r + s, q_degree + s)
                out[key] = out.get(key, 0) + coefficient * math.comb(power, s)
    return out


def gandhi_second_kind(index: int) -> BiPoly:
    assert index >= 1
    poly: BiPoly = {(0, 0): 1}  # C_1
    for _ in range(1, index):
        poly = gandhi_second_kind_next(poly)
    return poly


def direct_image_closed_poly(n: int) -> tuple[BiPoly, int]:
    out: BiPoly = {}
    count = 0
    for family in closed_families(n):
        count += 1
        boundary = sum(d == n for _, d in family)
        key = (boundary, len(family))
        out[key] = out.get(key, 0) + 1
    return out, count


def q_coefficients(poly: BiPoly) -> list[int]:
    maximum = max(q_degree for _, q_degree in poly)
    out = [0] * (maximum + 1)
    for (_, q_degree), coefficient in poly.items():
        out[q_degree] += coefficient
    return out


def divide_by_one_plus_q(coefficients: QPoly) -> QPoly:
    """Exact coefficient division by 1+q, asserting zero remainder."""
    assert len(coefficients) >= 2
    quotient = [coefficients[0]]
    for degree in range(1, len(coefficients) - 1):
        quotient.append(coefficients[degree] - quotient[-1])
    assert coefficients[-1] == quotient[-1]
    return quotient


def is_log_concave(coefficients: QPoly) -> bool:
    return all(
        coefficients[i] ** 2 >= coefficients[i - 1] * coefficients[i + 1]
        for i in range(1, len(coefficients) - 1)
    )


def x_slices(poly: BiPoly, max_x: int) -> list[list[int]]:
    maximum_q = max(q_degree for _, q_degree in poly)
    slices = []
    for x_degree in range(max_x + 1):
        row = [poly.get((x_degree, q_degree), 0) for q_degree in range(maximum_q + 1)]
        while len(row) > 1 and row[-1] == 0:
            row.pop()
        slices.append(row)
    return slices


def extension_lemma_check(max_old_n: int) -> dict[str, int | bool]:
    family_count = 0
    extension_count = 0
    for n in range(max_old_n + 1):
        families = [frozenset()] if n == 0 else closed_families(n)
        for family in families:
            family_count += 1
            safe = safe_starts(family, n)
            k = len(safe)
            for bits in range(1 << k):
                chosen = tuple(safe[i] for i in range(k) if bits >> i & 1)
                enlarged = extend(family, n + 1, chosen)
                extension_count += 1
                assert intersection_closed(enlarged)

                new_safe = safe_starts(enlarged, n + 1)
                if not chosen:
                    predicted_size = k + 1
                else:
                    first_rank = min(safe.index(a) for a in chosen) + 1
                    later_chosen = sum(safe.index(a) + 1 > first_rank for a in chosen)
                    predicted_size = first_rank + later_chosen + 1
                assert len(new_safe) == predicted_size

            unsafe = tuple(a for a in range(1, n + 2) if a not in safe)
            for a in unsafe:
                assert not intersection_closed(extend(family, n + 1, (a,)))

    return {
        "max_old_n": max_old_n,
        "closed_families_checked": family_count,
        "valid_extensions_checked": extension_count,
        "all_checks_passed": True,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-n", type=int, default=12)
    parser.add_argument("--direct-check-through", type=int, default=5)
    parser.add_argument("--extension-check-through", type=int, default=4)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(
            "data/type-a-pretorsion-combinatorics/image_closed_q_gandhi_v1.json"
        ),
    )
    parser.add_argument(
        "--markdown",
        type=Path,
        default=Path(
            "results/type-a-pretorsion-combinatorics/image_closed_q_gandhi_v1.md"
        ),
    )
    args = parser.parse_args()

    rows = []
    for n in range(1, args.max_n + 1):
        safe_poly = boundary_poly_from_safe_states(n)
        gandhi_poly = gandhi_second_kind(n + 1)
        assert safe_poly == gandhi_poly

        direct_poly = None
        direct_count = None
        if n <= args.direct_check_through:
            direct_poly, direct_count = direct_image_closed_poly(n)
            assert direct_poly == safe_poly

        rank_coefficients = q_coefficients(safe_poly)
        han_zeng_factor_exponent = n if n % 2 else n + 1
        reduced = rank_coefficients
        for _ in range(han_zeng_factor_exponent):
            reduced = divide_by_one_plus_q(reduced)

        rows.append(
            {
                "n": n,
                "x_slices_q_coefficients_low_to_high": x_slices(safe_poly, n),
                "q_coefficients_at_x_1_low_to_high": rank_coefficients,
                "value_at_x_1_q_1": sum(safe_poly.values()),
                "han_zeng_one_plus_q_factor_exponent": han_zeng_factor_exponent,
                "quotient_by_han_zeng_factor_low_to_high": reduced,
                "quotient_value_at_minus_1": sum(
                    coefficient * (-1) ** degree
                    for degree, coefficient in enumerate(reduced)
                ),
                "rank_coefficients_log_concave": is_log_concave(rank_coefficients),
                "direct_intersection_closed_check": direct_poly is not None,
                "direct_family_count": direct_count,
            }
        )

    extension_check = extension_lemma_check(args.extension_check_through)
    generated_at = datetime.now().astimezone().isoformat(timespec="seconds")
    payload = {
        "schema": "image_closed_q_gandhi_v1",
        "generated_at": generated_at,
        "agent": "codex",
        "python_version": platform.python_version(),
        "orientation": "1->2->...->n",
        "coefficient_field": "arbitrary; computation uses the field-independent interval criterion",
        "question": "sum_(C in L_I(kA_n)) x^#{a:[a,n] in C} q^|C| = C_(n+1)(x,q)",
        "method": "safe-start transfer, Han-Zeng recurrence, and direct intersection-closed enumeration in stated scope",
        "extension_lemma_check": extension_check,
        "rows": rows,
    }

    lines = [
        "# Image-closed rank and second-kind q-Gandhi polynomials",
        "",
        f"Generated: {generated_at}",
        "",
        "For each `n`, the safe-start transfer agrees exactly with `C_(n+1)(x,q)`. Coefficients below specialize `x=1` and are listed in ascending powers of `q`.",
        "",
        "| n | coefficients of R_I(kA_n;q) | `(1+q)` factor | log-concave | total | direct family check |",
        "|---:|---|---:|---|---:|---|",
    ]
    for row in rows:
        lines.append(
            f"| {row['n']} | `{row['q_coefficients_at_x_1_low_to_high']}` "
            f"| `{row['han_zeng_one_plus_q_factor_exponent']}` "
            f"| {'yes' if row['rank_coefficients_log_concave'] else 'NO'} "
            f"| {row['value_at_x_1_q_1']} "
            f"| {'yes' if row['direct_intersection_closed_check'] else '-'} |"
        )
    lines.extend(
        [
            "",
            "## Closed verification scope",
            "",
            f"- Direct enumeration of every interval subset and intersection-closure test: `n<={args.direct_check_through}`.",
            f"- Exhaustive extension-lemma check from every closed family and every valid new boundary: old ranks `0<={args.extension_check_through}`.",
            f"- Closed families checked in the extension audit: `{extension_check['closed_families_checked']}`.",
            f"- Valid extensions checked: `{extension_check['valid_extensions_checked']}`.",
            f"- Exact safe-transfer/Gandhi-recurrence comparison: `n<={args.max_n}`.",
            "",
            "Exact invocation from repository root:",
            "",
            "```text",
            f"bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/image_closed_q_gandhi.py --max-n {args.max_n} --direct-check-through {args.direct_check_through} --extension-check-through {args.extension_check_through}",
            "```",
            "",
            f"Python: `{payload['python_version']}`. The computation is deterministic and uses only standard-library integer arithmetic.",
        ]
    )

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.markdown.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    args.markdown.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
