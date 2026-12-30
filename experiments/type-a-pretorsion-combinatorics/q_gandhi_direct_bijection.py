#!/usr/bin/env python3
"""Verify the direct q-Gandhi bijection in a closed finite scope.

The bijection matches intersection-closed interval families for equioriented
type A with event-free alpha/beta pretorsion pairs.  Both sides use the same
recursive label (r,U), where 0 <= r <= k and U is a subset of the k-r old
tail slots together with one newborn slot.

This is deterministic standard-library combinatorics.  It audits an all-rank
proof; finite verification is not used as a substitute for that proof.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
import platform
from datetime import datetime
from pathlib import Path


Interval = tuple[int, int]
Family = frozenset[Interval]
Beta = tuple[int, ...]
Alpha = tuple[int, ...]
Pair = tuple[Beta, Alpha]
Label = tuple[int, tuple[int, ...]]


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


def labels(k: int):
    for r in range(k + 1):
        slots = tuple(range(r + 1, k + 2))
        for bits in range(1 << len(slots)):
            chosen = tuple(slot for i, slot in enumerate(slots) if bits >> i & 1)
            yield r, chosen


def image_child(family: Family, n: int, label: Label) -> Family:
    """Construct a rank-n child from a family on [n-1]."""
    r, chosen = label
    old_endpoint = n - 1
    boundary = sorted(a for a, d in family if d == old_endpoint) if n > 1 else []
    k = len(boundary)
    assert 0 <= r <= k
    assert set(chosen) <= set(range(r + 1, k + 2))

    interior = frozenset((a, d) for a, d in family if d < old_endpoint)
    retained = boundary[r:]
    new_boundary = list(boundary[:r])
    new_boundary.extend(boundary[slot - 1] for slot in chosen if slot <= k)
    if k + 1 in chosen:
        new_boundary.append(n)

    child = interior
    if n > 1:
        child |= frozenset((a, old_endpoint) for a in retained)
    child |= frozenset((a, n) for a in new_boundary)
    return child


def image_parent(family: Family, n: int) -> tuple[Family, Label]:
    """Recover the unique parent and recursive label of a rank-n family."""
    old_endpoint = n - 1
    interior = frozenset((a, d) for a, d in family if d < old_endpoint)
    retained = sorted(a for a, d in family if d == old_endpoint) if n > 1 else []
    new_boundary = {a for a, d in family if d == n}

    shifted = sorted(new_boundary - set(retained) - {n})
    parent_boundary = sorted(set(retained) | set(shifted))
    r = len(shifted)
    assert shifted == parent_boundary[:r]
    assert retained == parent_boundary[r:]

    chosen = [
        index
        for index, a in enumerate(parent_boundary, start=1)
        if index > r and a in new_boundary
    ]
    if n in new_boundary:
        chosen.append(len(parent_boundary) + 1)

    parent = interior
    if n > 1:
        parent |= frozenset((a, old_endpoint) for a in parent_boundary)
    return parent, (r, tuple(chosen))


def event_child(pair: Pair, n: int, label: Label) -> Pair:
    """Construct the matching event-free alpha/beta child in rank n."""
    beta, alpha = pair
    r, chosen = label
    old_alive = [a for a in range(1, n) if beta[a - 1] == n - 1]
    k = len(old_alive)
    assert 0 <= r <= k
    assert set(chosen) <= set(range(r + 1, k + 2))

    survivor_slots = set(chosen)
    if r:
        survivor_slots.update(range(1, r + 1))

    new_beta = list(beta)
    for slot, a in enumerate(old_alive, start=1):
        new_beta[a - 1] = n if slot in survivor_slots else n - 1
    new_beta.append(n if k + 1 in survivor_slots else n - 1)

    new_alpha = list(alpha)
    new_alpha.append(1 if r == 0 else old_alive[r - 1] + 1)
    return tuple(new_beta), tuple(new_alpha)


def event_parent(pair: Pair, n: int) -> tuple[Pair, Label]:
    """Recover the unique parent and label of an event-free rank-n pair."""
    beta, alpha = pair
    old_alive = [a for a in range(1, n) if beta[a - 1] >= n - 1]
    k = len(old_alive)
    parent_beta = tuple(min(beta[a - 1], n - 1) for a in range(1, n))
    parent_alpha = alpha[:-1]

    if alpha[-1] == 1:
        r = 0
    else:
        pivot = alpha[-1] - 1
        assert pivot in old_alive
        r = old_alive.index(pivot) + 1
        assert r <= k
        assert all(beta[a - 1] == n for a in old_alive[:r])

    chosen = [
        slot
        for slot, a in enumerate(old_alive, start=1)
        if slot > r and beta[a - 1] == n
    ]
    if beta[-1] == n:
        chosen.append(k + 1)
    return (parent_beta, parent_alpha), (r, tuple(chosen))


def allowed_alphas(beta: Beta, n: int) -> list[list[int]]:
    choices = []
    for d in range(1, n + 1):
        alive = [a for a in range(1, d + 1) if beta[a - 1] >= d]
        stopper = min(
            (a for a in range(1, n + 1) if beta[a - 1] == d - 1),
            default=n + 1,
        )
        choices.append([1] + [a + 1 for a in alive if a <= stopper])
    return choices


def is_pretorsion_pair(pair: Pair, n: int) -> bool:
    beta, alpha = pair
    return all(alpha[d - 1] in allowed_alphas(beta, n)[d - 1] for d in range(1, n + 1))


def event_count(pair: Pair, n: int) -> int:
    beta, alpha = pair
    return sum(
        alpha[d - 1] == d + 1
        and beta[d - 1] >= d
        and all(beta[a - 1] != d - 1 for a in range(1, d))
        for d in range(1, n + 1)
    )


def middle(pair: Pair, n: int) -> Family:
    beta, alpha = pair
    return frozenset(
        (a, d)
        for a in range(1, n + 1)
        for d in range(a, n + 1)
        if d <= beta[a - 1] and a >= alpha[d - 1]
    )


def first_half(pair: Pair, n: int) -> Family:
    beta = pair[0]
    return frozenset(
        (a, d)
        for a in range(1, n + 1)
        for d in range(a, n + 1)
        if d <= beta[a - 1]
    )


def boundary_size(family: Family, n: int) -> int:
    return sum(d == n for _, d in family)


def alive_size(pair: Pair, n: int) -> int:
    return sum(value == n for value in pair[0])


def direct_closed_families(n: int) -> set[Family]:
    ground = intervals(n)
    out = set()
    for mask in range(1 << len(ground)):
        family = frozenset(
            interval for index, interval in enumerate(ground) if mask >> index & 1
        )
        if intersection_closed(family):
            out.add(family)
    return out


def direct_event_free_pairs(n: int) -> set[Pair]:
    out = set()
    ranges = [range(a - 1, n + 1) for a in range(1, n + 1)]
    for beta in itertools.product(*ranges):
        for alpha in itertools.product(*allowed_alphas(beta, n)):
            pair = (beta, alpha)
            if event_count(pair, n) == 0:
                out.add(pair)
    return out


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-n", type=int, default=5)
    parser.add_argument("--direct-check-through", type=int, default=5)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(
            "data/type-a-pretorsion-combinatorics/q_gandhi_direct_bijection_v1.json"
        ),
    )
    parser.add_argument(
        "--markdown",
        type=Path,
        default=Path(
            "results/type-a-pretorsion-combinatorics/q_gandhi_direct_bijection_v1.md"
        ),
    )
    args = parser.parse_args()

    mapping: dict[Family, Pair] = {frozenset(): (tuple(), tuple())}
    rows = []
    for n in range(1, args.max_n + 1):
        next_mapping: dict[Family, Pair] = {}
        pair_seen: set[Pair] = set()
        transition_count = 0

        for family, pair in mapping.items():
            k = boundary_size(family, n - 1) if n > 1 else 0
            assert k == (alive_size(pair, n - 1) if n > 1 else 0)
            for label in labels(k):
                transition_count += 1
                child_family = image_child(family, n, label)
                child_pair = event_child(pair, n, label)

                assert intersection_closed(child_family)
                assert is_pretorsion_pair(child_pair, n)
                assert event_count(child_pair, n) == 0
                assert boundary_size(child_family, n) == alive_size(child_pair, n)
                assert len(child_family) == len(middle(child_pair, n))
                assert image_parent(child_family, n) == (family, label)
                assert event_parent(child_pair, n) == (pair, label)
                assert child_family not in next_mapping
                assert child_pair not in pair_seen
                next_mapping[child_family] = child_pair
                pair_seen.add(child_pair)

        direct_checked = n <= args.direct_check_through
        if direct_checked:
            assert set(next_mapping) == direct_closed_families(n)
            assert pair_seen == direct_event_free_pairs(n)

        exact_pairs = [
            pair for family, pair in next_mapping.items() if family == middle(pair, n)
        ]
        exact_middle_matches = len(exact_pairs)
        exact_match_distinct_first_halves = len({pair[0] for pair in exact_pairs})
        exact_matches_are_top_section = all(
            alpha == (1,) * n
            and family == first_half(pair, n)
            and family == middle(pair, n)
            for family, pair in next_mapping.items()
            if family == middle(pair, n)
            for alpha in [pair[1]]
        ) and all(
            (family == middle(pair, n)) == (pair[1] == (1,) * n)
            for family, pair in next_mapping.items()
        )
        assert exact_matches_are_top_section
        rows.append(
            {
                "n": n,
                "objects": len(next_mapping),
                "labelled_transitions": transition_count,
                "direct_coverage_check": direct_checked,
                "exact_middle_matches": exact_middle_matches,
                "exact_match_distinct_first_halves": exact_match_distinct_first_halves,
                "all_first_halves": math.factorial(n + 1),
                "one_exact_match_per_first_half": exact_middle_matches
                == exact_match_distinct_first_halves
                == math.factorial(n + 1),
                "exact_matches_are_top_section": exact_matches_are_top_section,
                "non_middle_matches": len(next_mapping) - exact_middle_matches,
            }
        )
        mapping = next_mapping

    generated_at = datetime.now().astimezone().isoformat(timespec="seconds")
    payload = {
        "schema": "q_gandhi_direct_bijection_v1",
        "generated_at": generated_at,
        "agent": "codex",
        "python_version": platform.python_version(),
        "orientation": "1->2->...->n",
        "coefficient_field": "arbitrary; alpha/beta and interval models are field-independent",
        "question": "direct boundary-and-middle-rank preserving bijection between L_I(kA_n) and event-free pretorsion pairs",
        "method": "common recursive (r,U) labels with independently checked inverse maps",
        "rows": rows,
    }

    lines = [
        "# Direct q-Gandhi bijection audit",
        "",
        f"Generated: {generated_at}",
        "",
        "The recursive map preserves image-family size versus middle size and terminal boundary versus alive-row count. It is intentionally not the middle map.",
        "",
        "| n | objects | labelled transitions | direct coverage | exact middle matches | one per first half | non-middle matches |",
        "|---:|---:|---:|---|---:|---|---:|",
    ]
    for row in rows:
        lines.append(
            f"| {row['n']} | {row['objects']} | {row['labelled_transitions']} "
            f"| {'yes' if row['direct_coverage_check'] else '-'} "
            f"| {row['exact_middle_matches']} "
            f"| {'yes' if row['one_exact_match_per_first_half'] else 'NO'} "
            f"| {row['non_middle_matches']} |"
        )
    lines.extend(
        [
            "",
            "For every generated object, the audit checks intersection closure, the exact alpha/beta pretorsion criterion, event-freeness, both inverse algorithms, injectivity on both sides, and the two preserved statistics.",
            "",
            f"Direct exhaustive coverage of both independently enumerated classes is checked through `n<={args.direct_check_through}`; the recursive bijection itself is checked through `n<={args.max_n}`.",
            "",
            "Exact invocation from repository root:",
            "",
            "```text",
            f"bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/q_gandhi_direct_bijection.py --max-n {args.max_n} --direct-check-through {args.direct_check_through}",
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
