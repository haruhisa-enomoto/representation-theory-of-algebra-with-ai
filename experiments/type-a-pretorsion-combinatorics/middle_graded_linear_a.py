#!/usr/bin/env python3
"""Middle-graded pretorsion polynomials for equioriented type A.

For A = k(1 -> 2 -> ... -> n), quotient-closed subcategories have
row-prefix coordinates beta_a in {a-1,...,n}.  For a fixed beta, put

    E_d = {a <= d : beta_a >= d},
    s_d = min({a : beta_a = d-1}, default=n+1).

The exact alpha/beta partner criterion says that the allowed values of the
column threshold alpha_d are 1 and e+1 for e in E_d with e <= s_d.  The
number of intervals in column d of the middle T_beta intersect F_alpha is

    |E_d|                         if alpha_d = 1,
    #{a in E_d : a > e}          if alpha_d = e+1.

Consequently the fixed-beta weight factors over columns.  This script computes

    H_n(q) = sum_(T,F pretorsion) q^|T intersect F|

both from that direct product and from the alive-row transfer derived in the
type-A pretorsion-combinatorics program.  It also enumerates the event-free
specialization of the trivariate transfer and compares its rank distribution
with the distinct image-closed middles.  No module-category computation is
performed here; this is exact integer polynomial arithmetic on the proved
alpha/beta model.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
import platform
from datetime import datetime
from pathlib import Path


Poly = list[int]


def add(left: Poly, right: Poly) -> Poly:
    out = [0] * max(len(left), len(right))
    for degree, coefficient in enumerate(left):
        out[degree] += coefficient
    for degree, coefficient in enumerate(right):
        out[degree] += coefficient
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def mul(left: Poly, right: Poly) -> Poly:
    out = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[i + j] += a * b
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def scale_shift(poly: Poly, scalar: int, shift: int) -> Poly:
    return [0] * shift + [scalar * coefficient for coefficient in poly]


def q_integer(length: int) -> Poly:
    """Return [length]_q = 1 + q + ... + q^(length-1)."""
    assert length >= 1
    return [1] * length


def transition(states: dict[int, Poly]) -> dict[int, Poly]:
    """Adjoin one row using the q-weighted alive-row transition."""
    out: dict[int, Poly] = {}

    def contribute(state: int, weight: Poly, source: Poly, multiplicity: int = 1) -> None:
        term = [multiplicity * coefficient for coefficient in mul(source, weight)]
        out[state] = add(out.get(state, [0]), term)

    for k, source in states.items():
        # No old row dies.  The newborn is respectively alive or born dead.
        contribute(k + 1, q_integer(k + 2), source)
        contribute(k, q_integer(k + 1), source)

        # The least dying old row has rank j.  Choose t further deaths above it.
        for j in range(1, k + 1):
            for t in range(0, k - j + 1):
                choices = math.comb(k - j, t)

                # Newborn dead: m=k-1-t surviving rows, local weight
                # q^(m-j+1)[j]_q = q^(k-j-t)[j]_q.
                contribute(
                    k - 1 - t,
                    scale_shift(q_integer(j), 1, k - j - t),
                    source,
                    choices,
                )

                # Newborn alive: one more survivor and one more q in the weight.
                contribute(
                    k - t,
                    scale_shift(q_integer(j), 1, k - j - t + 1),
                    source,
                    choices,
                )
    return out


def transfer_states(n: int) -> dict[int, Poly]:
    states: dict[int, Poly] = {0: [1]}
    for _ in range(n):
        states = transition(states)
    return states


def evaluate_x_at_one(states: dict[int, Poly]) -> Poly:
    total = [0]
    for weight in states.values():
        total = add(total, weight)
    return total


def direct_states(n: int) -> dict[int, Poly]:
    states: dict[int, Poly] = {}
    ranges = [range(a - 1, n + 1) for a in range(1, n + 1)]
    for vector in itertools.product(*ranges):
        beta = {a: vector[a - 1] for a in range(1, n + 1)}
        weight = [1]
        for d in range(1, n + 1):
            alive = [a for a in range(1, d + 1) if beta[a] >= d]
            stopper = min(
                (a for a in range(1, n + 1) if beta[a] == d - 1),
                default=n + 1,
            )
            local = [0] * (len(alive) + 1)
            local[len(alive)] += 1  # alpha_d=1
            for e in alive:
                if e <= stopper:
                    local[sum(a > e for a in alive)] += 1
            weight = mul(weight, local)
        terminal_alive = sum(beta[a] == n for a in range(1, n + 1))
        states[terminal_alive] = add(states.get(terminal_alive, [0]), weight)
    return states


def allowed_alphas(beta: tuple[int, ...], n: int) -> list[list[int]]:
    choices = []
    for d in range(1, n + 1):
        alive = [a for a in range(1, d + 1) if beta[a - 1] >= d]
        stopper = min(
            (a for a in range(1, n + 1) if beta[a - 1] == d - 1),
            default=n + 1,
        )
        choices.append([1] + [e + 1 for e in alive if e <= stopper])
    return choices


def middle_mask(beta: tuple[int, ...], alpha: tuple[int, ...], n: int) -> int:
    mask = 0
    bit = 0
    for a in range(1, n + 1):
        for d in range(a, n + 1):
            if d <= beta[a - 1] and a >= alpha[d - 1]:
                mask |= 1 << bit
            bit += 1
    return mask


def distinguished_count(beta: tuple[int, ...], alpha: tuple[int, ...], n: int) -> int:
    return sum(
        alpha[d - 1] == d + 1
        and beta[d - 1] >= d
        and all(beta[a - 1] != d - 1 for a in range(1, d))
        for d in range(1, n + 1)
    )


def event_free_fiber_check(n: int) -> dict[str, int | bool | list[int]]:
    """Compare the y=0 pairs with fixed-middle fibers and middle ranks."""
    fibers: dict[int, list[tuple[tuple[int, ...], tuple[int, ...]]]] = {}
    ranges = [range(a - 1, n + 1) for a in range(1, n + 1)]
    pair_count = 0
    for beta in itertools.product(*ranges):
        for alpha in itertools.product(*allowed_alphas(beta, n)):
            pair_count += 1
            fibers.setdefault(middle_mask(beta, alpha, n), []).append((beta, alpha))

    event_free_count = 0
    unique_event_free = True
    event_free_is_bottom = True
    middle_ranks = [0] * (n * (n + 1) // 2 + 1)
    event_free_ranks = [0] * len(middle_ranks)
    unrepresented_middles = 0
    multiply_represented_middles = 0
    maximum_event_free_multiplicity = 0
    for mask, pairs in fibers.items():
        rank = mask.bit_count()
        middle_ranks[rank] += 1
        event_free = [
            pair for pair in pairs if distinguished_count(pair[0], pair[1], n) == 0
        ]
        event_free_count += len(event_free)
        event_free_ranks[rank] += len(event_free)
        unique_event_free &= len(event_free) == 1
        unrepresented_middles += len(event_free) == 0
        multiply_represented_middles += len(event_free) > 1
        maximum_event_free_multiplicity = max(
            maximum_event_free_multiplicity, len(event_free)
        )

        bottoms = [
            pair
            for pair in pairs
            if all(
                all(left <= right for left, right in zip(pair[0], other[0]))
                and all(left <= right for left, right in zip(pair[1], other[1]))
                for other in pairs
            )
        ]
        event_free_is_bottom &= len(bottoms) == 1 and event_free == bottoms

    return {
        "n": n,
        "pair_count": pair_count,
        "middle_count": len(fibers),
        "event_free_pair_count": event_free_count,
        "one_event_free_pair_per_middle": unique_event_free,
        "event_free_pair_is_fiber_bottom": event_free_is_bottom,
        "middle_rank_coefficients": middle_ranks,
        "event_free_pair_rank_coefficients": event_free_ranks,
        "rank_distributions_equal": middle_ranks == event_free_ranks,
        "unrepresented_middles": unrepresented_middles,
        "multiply_represented_middles": multiply_represented_middles,
        "maximum_event_free_multiplicity": maximum_event_free_multiplicity,
        "maximum_fiber_size": max(map(len, fibers.values())),
    }


def catalan(index: int) -> int:
    return math.comb(2 * index, index) // (index + 1)


def is_log_concave(coefficients: Poly) -> bool:
    return all(
        coefficients[i] ** 2 >= coefficients[i - 1] * coefficients[i + 1]
        for i in range(1, len(coefficients) - 1)
    )


GENOCCHI = {
    1: 3,
    2: 17,
    3: 155,
    4: 2073,
    5: 38227,
    6: 929569,
    7: 28820619,
    8: 1109652905,
}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-n", type=int, default=12)
    parser.add_argument("--direct-check-through", type=int, default=6)
    parser.add_argument("--fiber-check-through", type=int, default=5)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("data/type-a-pretorsion-combinatorics/middle_graded_linear_a_v1.json"),
    )
    parser.add_argument(
        "--markdown",
        type=Path,
        default=Path("results/type-a-pretorsion-combinatorics/middle_graded_linear_a_v1.md"),
    )
    args = parser.parse_args()

    rows = []
    for n in range(1, args.max_n + 1):
        states = transfer_states(n)
        coefficients = evaluate_x_at_one(states)
        direct = direct_states(n) if n <= args.direct_check_through else None
        assert direct is None or direct == states
        assert coefficients[0] == catalan(n + 1)
        assert coefficients[-1] == 1
        assert len(coefficients) - 1 == n * (n + 1) // 2
        if n in GENOCCHI:
            assert sum(coefficients) == GENOCCHI[n]
        rows.append(
            {
                "n": n,
                "x_coefficients_low_to_high": [states.get(k, [0]) for k in range(n + 1)],
                "coefficients_low_to_high": coefficients,
                "degree": len(coefficients) - 1,
                "constant_term": coefficients[0],
                "catalan_C_n_plus_1": catalan(n + 1),
                "value_at_1": sum(coefficients),
                "genocchi_abs_G_2n_plus_4": GENOCCHI.get(n),
                "coefficient_log_concavity": is_log_concave(coefficients),
                "direct_alpha_beta_check": direct is not None,
            }
        )

    generated_at = datetime.now().astimezone().isoformat(timespec="seconds")
    event_checks = [
        event_free_fiber_check(n) for n in range(1, args.fiber_check_through + 1)
    ]
    payload = {
        "schema": "middle_graded_linear_a_v1",
        "generated_at": generated_at,
        "question": "H_n(q)=sum_(T,F in PT(kA_n)) q^|T intersect F|",
        "orientation": "1->2->...->n",
        "coefficient_field": "arbitrary for the alpha/beta theorem; computation is combinatorial",
        "python_version": platform.python_version(),
        "method": "q-weighted alive-row transfer; direct alpha/beta product check in stated scope",
        "bivariate_enumerator": "sum_(T,F) x^#{a:M[a,n] in T} q^|T intersect F|",
        "trivariate_identification": "sum_(T,F) x^b(T) y^e(T,F) q^|T intersect F| = D_(n+1)(x,y,q)",
        "event_definition": "e counts d with alpha_d=d+1, beta_d>=d, and beta_a!=d-1 for every a<d",
        "rows": rows,
        "event_free_fiber_checks": event_checks,
    }

    lines = [
        "# Middle-graded pretorsion polynomials for equioriented `A_n`",
        "",
        f"Generated: {generated_at}",
        "",
        "Coefficient lists are in ascending powers of `q`.",
        "",
        "| n | coefficients of H_n(q) | H_n(0) | H_n(1) | log-concave | direct check |",
        "|---:|---|---:|---:|---|---|",
    ]
    for row in rows:
        lines.append(
            f"| {row['n']} | `{row['coefficients_low_to_high']}` "
            f"| {row['constant_term']} | {row['value_at_1']} "
            f"| {'yes' if row['coefficient_log_concavity'] else 'NO'} "
            f"| {'yes' if row['direct_alpha_beta_check'] else '-'} |"
        )
    lines.extend(
        [
            "",
            "## Event-free pairs versus image-closed middles",
            "",
            "| n | PT pairs | middles | event-free pairs | rank distributions equal | one per fiber | missing middles | multiply hit middles |",
            "|---:|---:|---:|---:|---|---|---:|---:|",
        ]
    )
    for check in event_checks:
        lines.append(
            f"| {check['n']} | {check['pair_count']} | {check['middle_count']} "
            f"| {check['event_free_pair_count']} "
            f"| {'yes' if check['rank_distributions_equal'] else 'NO'} "
            f"| {'yes' if check['one_event_free_pair_per_middle'] else 'no'} "
            f"| {check['unrepresented_middles']} "
            f"| {check['multiply_represented_middles']} |"
        )
    lines.extend(
        [
            "",
            "Exact invocation from repository root:",
            "",
            "```text",
            f"bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/middle_graded_linear_a.py --max-n {args.max_n} --direct-check-through {args.direct_check_through} --fiber-check-through {args.fiber_check_through}",
            "```",
            "",
            "The direct check enumerates all `(n+1)!` row-prefix vectors in each rank through `n=6`; the transfer computes the same polynomial for all displayed ranks.",
            "",
            "The event-free fiber check enumerates every pretorsion pair through the requested rank, compares the event-free and middle rank distributions, and tests (rather than assumes) whether event-free pairs form a canonical fiber section.",
            "",
            f"Python: `{payload['python_version']}`. The computation uses only deterministic standard-library integer arithmetic.",
        ]
    )

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.markdown.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    args.markdown.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
