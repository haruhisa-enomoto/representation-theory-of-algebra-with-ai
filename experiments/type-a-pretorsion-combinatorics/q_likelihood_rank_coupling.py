#!/usr/bin/env python3
"""Verify the q-likelihood closure and screen rank/event likelihood order.

The first-, second-, and squared-likelihood Stieltjes weights are propagated
with exact integer coefficient arrays.  The same computation checks two
rank-distribution likelihood-ratio orders and the stronger reverse-TP2
property of the joint event/rank coefficient array in closed finite scope.
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from datetime import datetime
import json
import math
from pathlib import Path
import platform
import sys
import time


ROOT = Path(__file__).resolve().parents[2]
DATA_OUT = (
    ROOT / "data/type-a-pretorsion-combinatorics/q_likelihood_rank_coupling_v1.json"
)
RESULT_OUT = (
    ROOT
    / "results/type-a-pretorsion-combinatorics/q_likelihood_rank_coupling_v1.md"
)

Polynomial = list[int]


def polynomial_product(left: Polynomial, right: Polynomial) -> Polynomial:
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return result


def add_polynomial(target: Polynomial, source: Polynomial) -> None:
    if len(target) < len(source):
        target.extend([0] * (len(source) - len(target)))
    for degree, coefficient in enumerate(source):
        target[degree] += coefficient


def q_integer(size: int) -> Polynomial:
    return [1] * size


def down_weight(height: int, family: str) -> Polynomial:
    """Return a first-, second-, or squared-likelihood down weight."""
    if height % 2:
        r = (height + 1) // 2
        if family == "pretorsion":
            return polynomial_product(q_integer(r), q_integer(r))
        if family == "image_closed":
            return polynomial_product(q_integer(r), q_integer(r + 1))
        if family == "likelihood_square":
            return polynomial_product(q_integer(r + 1), q_integer(r + 1))
    else:
        r = height // 2
        base = polynomial_product(q_integer(r), q_integer(r + 1))
        if family == "pretorsion":
            return base
        if family == "image_closed":
            return [0] + base
        if family == "likelihood_square":
            return [0, 0] + base
    raise ValueError((height, family))


def all_dyck_rows(maximum_semilength: int, family: str) -> list[Polynomial]:
    """Return all weighted Dyck moments through the requested semilength."""
    states: dict[int, Polynomial] = {0: [1]}
    rows = [[1]]
    for step in range(1, 2 * maximum_semilength + 1):
        children: dict[int, Polynomial] = {}
        for height, polynomial in states.items():
            add_polynomial(children.setdefault(height + 1, []), polynomial)
            if height:
                weighted = polynomial_product(
                    polynomial, down_weight(height, family)
                )
                add_polynomial(children.setdefault(height - 1, []), weighted)
        states = children
        if step % 2 == 0:
            rows.append(states.get(0, []))
    assert len(rows) == maximum_semilength + 1
    return rows


def padded(left: Polynomial, right: Polynomial) -> tuple[Polynomial, Polynomial]:
    width = max(len(left), len(right))
    return left + [0] * (width - len(left)), right + [0] * (width - len(right))


def likelihood_ratio_audit(base: Polynomial, tilted: Polynomial) -> dict:
    """Check that tilted/base coefficient ratios are nondecreasing."""
    base, tilted = padded(base, tilted)
    adjacent_margins = [
        tilted[k + 1] * base[k] - tilted[k] * base[k + 1]
        for k in range(len(base) - 1)
    ]
    assert all(margin >= 0 for margin in adjacent_margins)

    total_base = sum(base)
    total_tilted = sum(tilted)
    cumulative_base = 0
    cumulative_tilted = 0
    cdf_margins = []
    for base_coefficient, tilted_coefficient in zip(base, tilted):
        cumulative_base += base_coefficient
        cumulative_tilted += tilted_coefficient
        # Nonnegative means the tilted variable is stochastically larger.
        cdf_margins.append(
            cumulative_base * total_tilted
            - cumulative_tilted * total_base
        )
    assert all(margin >= 0 for margin in cdf_margins)
    return {
        "degree_base": max(i for i, value in enumerate(base) if value),
        "degree_tilted": max(i for i, value in enumerate(tilted) if value),
        "adjacent_mlr_comparisons": len(adjacent_margins),
        "all_adjacent_mlr_margins_nonnegative": True,
        "cdf_comparisons": len(cdf_margins),
        "all_stochastic_dominance_margins_nonnegative": True,
        "total_base": str(total_base),
        "total_tilted": str(total_tilted),
    }


def local_event_transitions(k: int):
    """Yield (new state, event increment, q increment, multiplicity)."""
    # The distinguished constant branch is the only event branch.
    yield k + 1, 1, 0, 1
    for degree in range(1, k + 2):
        yield k + 1, 0, degree, 1
    # No old row dies and the newborn row is dead.
    for degree in range(k + 1):
        yield k, 0, degree, 1
    # The least dying old row has rank j; t additional old rows die.
    for j in range(1, k + 1):
        for t in range(k - j + 1):
            multiplicity = math.comb(k - j, t)
            shift = k - j - t
            for degree in range(j):
                yield k - 1 - t, 0, shift + degree, multiplicity
                yield k - t, 0, shift + degree + 1, multiplicity


def event_rank_table(states: dict[tuple[int, int, int], int]) -> dict:
    table: dict[tuple[int, int], int] = defaultdict(int)
    for (_, events, rank), count in states.items():
        table[events, rank] += count
    return dict(table)


def reverse_tp2_audit(table: dict[tuple[int, int], int]) -> dict:
    max_event = max(events for events, _ in table)
    max_rank = max(rank for _, rank in table)
    comparisons = 0
    strict_comparisons = 0
    for e1 in range(max_event + 1):
        for e2 in range(e1 + 1, max_event + 1):
            for k1 in range(max_rank + 1):
                for k2 in range(k1 + 1, max_rank + 1):
                    minor = (
                        table.get((e1, k1), 0) * table.get((e2, k2), 0)
                        - table.get((e1, k2), 0) * table.get((e2, k1), 0)
                    )
                    comparisons += 1
                    strict_comparisons += minor < 0
                    assert minor <= 0
    return {
        "maximum_event_count": max_event,
        "maximum_rank": max_rank,
        "nonzero_cells": len(table),
        "all_two_by_two_minors_checked": comparisons,
        "strictly_negative_minors": strict_comparisons,
        "all_minors_nonpositive": True,
    }


def convolve_event_rank(
    left: dict[tuple[int, int], int],
    right: dict[tuple[int, int], int],
) -> dict[tuple[int, int], int]:
    result: dict[tuple[int, int], int] = defaultdict(int)
    for (e1, k1), a in left.items():
        for (e2, k2), b in right.items():
            result[e1 + e2, k1 + k2] += a * b
    return dict(result)


def fixed_path_event_rank_array(down_heights: tuple[int, ...]) -> dict:
    """Joint event/rank weight for one trivariate q-Gandhi Dyck path."""
    result = {(0, 0): 1}
    omitted_mandatory_height_one_event = False
    for height in down_heights:
        if height % 2:
            r = (height + 1) // 2
            result = convolve_event_rank(
                result, {(0, degree): 1 for degree in range(r)}
            )
            if r == 1 and not omitted_mandatory_height_one_event:
                omitted_mandatory_height_one_event = True
            else:
                event_factor = {(1, 0): 1}
                event_factor.update({(0, degree): 1 for degree in range(1, r)})
                result = convolve_event_rank(result, event_factor)
        else:
            r = height // 2
            result = convolve_event_rank(
                result, {(0, degree): 1 for degree in range(r)}
            )
            result = convolve_event_rank(
                result, {(0, degree): 1 for degree in range(r + 1)}
            )
    assert omitted_mandatory_height_one_event
    return result


def fixed_path_mixture_obstruction() -> dict:
    first_heights = (3, 3, 2, 1)
    second_heights = (2, 2, 2, 1)
    first = fixed_path_event_rank_array(first_heights)
    second = fixed_path_event_rank_array(second_heights)
    assert reverse_tp2_audit(first)["all_minors_nonpositive"]
    assert reverse_tp2_audit(second)["all_minors_nonpositive"]
    mixture = first.copy()
    for key, value in second.items():
        mixture[key] = mixture.get(key, 0) + value
    witness_minor = (
        mixture.get((0, 0), 0) * mixture.get((1, 1), 0)
        - mixture.get((0, 1), 0) * mixture.get((1, 0), 0)
    )
    assert witness_minor == 2
    return {
        "first_down_height_sequence": list(first_heights),
        "second_down_height_sequence": list(second_heights),
        "each_fixed_path_is_reverse_tp2": True,
        "violating_minor_indices": {
            "event_rows": [0, 1],
            "rank_columns": [0, 1],
        },
        "minor_of_two_path_sum": witness_minor,
        "conclusion": "reverse TP2 is not preserved by arbitrary path mixing",
    }


def joint_event_rank_audits(
    maximum_rank: int,
    pretorsion_rows: list[Polynomial],
    image_rows: list[Polynomial],
) -> list[dict]:
    states: dict[tuple[int, int, int], int] = {(0, 0, 0): 1}
    audits = []
    transition_cache: dict[int, list[tuple[int, int, int, int]]] = {}
    for n in range(1, maximum_rank + 1):
        children: dict[tuple[int, int, int], int] = defaultdict(int)
        for (k, events, rank), count in states.items():
            transitions = transition_cache.setdefault(
                k, list(local_event_transitions(k))
            )
            for new_k, event_increment, rank_increment, multiplicity in transitions:
                children[
                    new_k, events + event_increment, rank + rank_increment
                ] += count * multiplicity
        states = dict(children)
        table = event_rank_table(states)

        event_free = [table.get((0, k), 0) for k in range(max(k for _, k in table) + 1)]
        while event_free and event_free[-1] == 0:
            event_free.pop()
        total = [
            sum(table.get((events, k), 0) for events in range(n + 1))
            for k in range(max(k for _, k in table) + 1)
        ]
        while total and total[-1] == 0:
            total.pop()
        assert event_free == image_rows[n]
        assert total == pretorsion_rows[n + 1]

        audit = reverse_tp2_audit(table)
        audit.update(
            {
                "quiver_rank_n": n,
                "event_free_row_equals_image_closed_row": True,
                "event_sum_equals_pretorsion_row": True,
            }
        )
        audits.append(audit)
    return audits


def compute(maximum_rank: int, joint_maximum_rank: int) -> dict:
    started = time.perf_counter()
    pretorsion_rows = all_dyck_rows(maximum_rank + 1, "pretorsion")
    image_rows = all_dyck_rows(maximum_rank, "image_closed")
    square_rows = all_dyck_rows(maximum_rank, "likelihood_square")

    aligned_audits = []
    same_rank_audits = []
    square_audits = []
    selected_rows = {1, 2, 3, 5, 10, maximum_rank}
    report_rows = []
    for n in range(1, maximum_rank + 1):
        # Same semilength: pretorsion A_(n-1) versus image-closed A_n.
        aligned = likelihood_ratio_audit(pretorsion_rows[n], image_rows[n])
        aligned["semilength_N"] = n
        aligned_audits.append(aligned)

        # Same quiver rank: all pretorsion theories versus event-free ones.
        same_rank = likelihood_ratio_audit(
            pretorsion_rows[n + 1], image_rows[n]
        )
        same_rank["quiver_rank_n"] = n
        same_rank_audits.append(same_rank)

        predicted_square_total = sum(
            math.comb(n, k) * sum(pretorsion_rows[k + 1])
            for k in range(n + 1)
        )
        assert sum(square_rows[n]) == predicted_square_total
        square_audits.append(
            {
                "semilength_N": n,
                "degree": len(square_rows[n]) - 1,
                "total_at_q_1": str(sum(square_rows[n])),
                "q_1_binomial_transform_identity": True,
            }
        )

        if n in selected_rows:
            pretorsion_mean_aligned = (
                sum(k * coefficient for k, coefficient in enumerate(pretorsion_rows[n]))
                / sum(pretorsion_rows[n])
            )
            image_mean = (
                sum(k * coefficient for k, coefficient in enumerate(image_rows[n]))
                / sum(image_rows[n])
            )
            report_rows.append(
                {
                    "n": n,
                    "pretorsion_total_same_rank": str(sum(pretorsion_rows[n + 1])),
                    "event_free_total": str(sum(image_rows[n])),
                    "event_free_probability": (
                        sum(image_rows[n]) / sum(pretorsion_rows[n + 1])
                    ),
                    "aligned_mean_difference_over_N": (
                        image_mean - pretorsion_mean_aligned
                    )
                    / n,
                    "same_rank_mlr": True,
                    "aligned_mlr": True,
                }
            )

    joint_audits = joint_event_rank_audits(
        joint_maximum_rank, pretorsion_rows, image_rows
    )
    chi_constant = (math.pi**2 + 4) / 8
    return {
        "schema": "q-likelihood-rank-coupling-v1",
        "generated_at": datetime.now().astimezone().isoformat(),
        "agent": "codex",
        "scope": {
            "rank_mlr_checks": [1, maximum_rank],
            "joint_reverse_tp2_checks": [1, joint_maximum_rank],
            "coefficient_arithmetic": "exact Python integers",
        },
        "q_likelihood_weights": {
            "pretorsion_odd": "[r]_q^2",
            "pretorsion_even": "[r]_q[r+1]_q",
            "image_closed_odd": "[r]_q[r+1]_q",
            "image_closed_even": "q[r]_q[r+1]_q",
            "squared_likelihood_odd": "[r+1]_q^2",
            "squared_likelihood_even": "q^2[r]_q[r+1]_q",
        },
        "proved_asymptotic_constants": {
            "N_times_path_chi_square": chi_constant,
            "common_center_BL_upper_bound_sqrt_N_constant": (
                2 + math.sqrt(chi_constant)
            ),
            "mean_shift_over_N": 0.5 + 2 / math.pi**2,
        },
        "aligned_rank_likelihood_ratio_audits": aligned_audits,
        "same_rank_event_free_likelihood_ratio_audits": same_rank_audits,
        "squared_likelihood_audits": square_audits,
        "joint_event_rank_reverse_tp2_audits": joint_audits,
        "fixed_path_mixture_obstruction": fixed_path_mixture_obstruction(),
        "report_rows": report_rows,
        "runtime_seconds": time.perf_counter() - started,
        "environment": {
            "python": sys.version.split()[0],
            "platform": platform.platform(),
            "backend": "exact polynomial Dyck/alive-state transfer",
            "seed": None,
        },
    }


def render_result(payload: dict) -> str:
    lines = [
        "# Computation: q-likelihood closure and event-free likelihood order",
        "",
        f"Date: {payload['generated_at']}",
        "Agent: codex",
        "Status: verified-computationally",
        "",
        "## Scope",
        "",
        "The computation uses exact integer coefficient arrays to check:",
        "",
        f"- both rank-distribution monotone-likelihood-ratio inequalities for every `1<=n<={payload['scope']['rank_mlr_checks'][1]}`;",
        f"- every two-by-two minor of the joint event/rank array for every `1<=n<={payload['scope']['joint_reverse_tp2_checks'][1]}`;",
        "- the three q-Stieltjes transfers and the q=1 binomial-transform identity for the squared-likelihood model.",
        "",
        "The finite likelihood-ratio and reverse-TP2 assertions remain conjectural beyond this scope.",
        "",
        "## Exact q-likelihood closure",
        "",
        "For a down-step from height `2r-1` or `2r`, the three weight systems are",
        "",
        "| model | odd weight | even weight |",
        "|---|---:|---:|",
        "| pretorsion | `[r]_q^2` | `[r]_q[r+1]_q` |",
        "| image-closed | `[r]_q[r+1]_q` | `q[r]_q[r+1]_q` |",
        "| squared likelihood | `[r+1]_q^2` | `q^2[r]_q[r+1]_q` |",
        "",
        "The third row is obtained exactly as `w_I(q)^2/w_P(q)` path by path.",
        "",
        "## Selected finite rows",
        "",
        "| `n` | event-free probability in rank `n` | aligned mean difference / `n` | same-rank MLR | aligned MLR |",
        "|--:|--:|--:|:--:|:--:|",
    ]
    for row in payload["report_rows"]:
        lines.append(
            f"| {row['n']} | {row['event_free_probability']:.12g} "
            f"| {row['aligned_mean_difference_over_N']:.12g} "
            f"| {'yes' if row['same_rank_mlr'] else 'no'} "
            f"| {'yes' if row['aligned_mlr'] else 'no'} |"
        )
    joint = payload["joint_event_rank_reverse_tp2_audits"][-1]
    obstruction = payload["fixed_path_mixture_obstruction"]
    lines.extend(
        [
            "",
            "At the largest joint check,",
            "",
            f"- quiver rank: `{joint['quiver_rank_n']}`;",
            f"- nonzero event/rank cells: `{joint['nonzero_cells']}`;",
            f"- exact two-by-two minors checked: `{joint['all_two_by_two_minors_checked']}`;",
            f"- all minors nonpositive: `{joint['all_minors_nonpositive']}`.",
            "",
            "Thus, in checked scope, higher event count shifts the rank downward in",
            "monotone-likelihood-ratio order.  In particular, conditioning on zero",
            "events shifts the pretorsion middle size upward.",
            "",
            "Every fixed-path event/rank array is reverse-TP2 by the proved",
            "convolution lemma, but arbitrary mixing does not preserve the property.",
            f"The two down-height sequences `{obstruction['first_down_height_sequence']}` and",
            f"`{obstruction['second_down_height_sequence']}` have a two-path sum whose",
            f"minor on event rows `0,1` and rank columns `0,1` is `{obstruction['minor_of_two_path_sum']}`.",
            "Thus the all-path finite pattern requires a genuinely global argument.",
            "",
            "## Reproduction",
            "",
            "- Program: `experiments/type-a-pretorsion-combinatorics/q_likelihood_rank_coupling.py`",
            "- Command: `bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/q_likelihood_rank_coupling.py`",
            f"- Python `{payload['environment']['python']}`; backend: {payload['environment']['backend']}",
            "- Seed: none (deterministic)",
            "",
            "Machine-readable artifact:",
            "`data/type-a-pretorsion-combinatorics/q_likelihood_rank_coupling_v1.json`.",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--maximum-rank", type=int, default=20)
    parser.add_argument("--joint-maximum-rank", type=int, default=13)
    args = parser.parse_args()
    if args.joint_maximum_rank > args.maximum_rank:
        parser.error("joint maximum rank cannot exceed maximum rank")
    payload = compute(args.maximum_rank, args.joint_maximum_rank)
    DATA_OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    RESULT_OUT.write_text(render_result(payload), encoding="utf-8")
    print(f"wrote {DATA_OUT.relative_to(ROOT)}")
    print(f"wrote {RESULT_OUT.relative_to(ROOT)}")
    print(f"runtime: {payload['runtime_seconds']:.3f} seconds")


if __name__ == "__main__":
    main()
