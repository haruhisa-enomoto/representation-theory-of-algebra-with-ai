"""Exhaust the five-ground antimatroid contact states above two direct roots.

This is a safe combinatorial over-approximation of the actual-AR contact
boundary.  It fixes the mandatory root bases and literal root-chart cover,
then enumerates every accessible union-closed feasible family.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from datetime import datetime
from fractions import Fraction
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
DATA_OUT = ROOT / "data/op-invariance/c5_two_root_contact_antimatroid_spectrum.json"
RESULT_OUT = ROOT / "results/op-invariance/c5_two_root_contact_antimatroid_spectrum.md"

P, R, Q, A, D = (1 << index for index in range(5))
BITS = (P, R, Q, A, D)
E = Fraction(1, 6)
MANDATORY = {0, P, R, P | R, P | Q, R | Q, P | R | Q}
BASELINE_LOWER = {0, P, R, P | R}


def weight(size: int, degree: int) -> Fraction:
    table = {
        (4, 1): Fraction(1),
        (3, 1): Fraction(1, 2),
        (2, 1): Fraction(1, 6),
        (2, 2): Fraction(-1, 6),
        (1, 2): Fraction(-1, 6),
    }
    return table.get((size, degree), Fraction(0))


def clauses() -> list[tuple[int, ...]]:
    result: list[tuple[int, ...]] = []

    # Positive literal is mask+1; negative literal is -(mask+1).
    for mask in MANDATORY:
        result.append((mask + 1,))

    # Literal root-chart cover: q-containing bases have P or R.
    for mask in range(32):
        if mask & Q and not mask & (P | R):
            result.append((-(mask + 1),))

    # Accessibility.
    for mask in range(1, 32):
        predecessors = tuple((mask ^ bit) + 1 for bit in BITS if mask & bit)
        result.append((-(mask + 1), *predecessors))

    # Union closure.
    for left in range(32):
        for right in range(left, 32):
            result.append((-(left + 1), -(right + 1), (left | right) + 1))
    return result


CLAUSES = clauses()


def propagate(values: list[int]) -> bool:
    changed = True
    while changed:
        changed = False
        for clause in CLAUSES:
            unknown = []
            satisfied = False
            for literal in clause:
                variable = abs(literal) - 1
                value = values[variable]
                if value < 0:
                    unknown.append(literal)
                elif (literal > 0 and value == 1) or (literal < 0 and value == 0):
                    satisfied = True
                    break
            if satisfied:
                continue
            if not unknown:
                return False
            if len(unknown) == 1:
                literal = unknown[0]
                variable = abs(literal) - 1
                forced = int(literal > 0)
                if values[variable] >= 0 and values[variable] != forced:
                    return False
                if values[variable] < 0:
                    values[variable] = forced
                    changed = True
    return True


def choose(values: list[int]) -> int | None:
    candidates = [mask for mask, value in enumerate(values) if value < 0]
    if not candidates:
        return None
    return min(candidates, key=lambda mask: (mask.bit_count(), mask))


def check_family(feasible: set[int]) -> None:
    assert MANDATORY <= feasible
    assert all(not (mask & Q) or mask & (P | R) for mask in feasible)
    assert all(
        mask == 0 or any(mask ^ bit in feasible for bit in BITS if mask & bit)
        for mask in feasible
    )
    assert all(left | right in feasible for left in feasible for right in feasible)


def contact_delta(feasible: set[int]) -> tuple[Fraction, frozenset[int]]:
    lower = frozenset(mask for mask in feasible if not mask & Q)
    current = Fraction(0)
    for base in lower:
        degree = sum(
            1 for bit in BITS if not base & bit and base | bit in feasible
        )
        current += weight(base.bit_count(), degree)
    return current + E, lower


def enumerate_families() -> dict:
    model_count = 0
    delta_counts: Counter[Fraction] = Counter()
    added_delta_counts: dict[frozenset[int], Counter[Fraction]] = defaultdict(Counter)
    lower_family_deltas: dict[frozenset[int], set[Fraction]] = defaultdict(set)

    def consume(values: list[int]) -> None:
        nonlocal model_count
        feasible = {mask for mask, value in enumerate(values) if value == 1}
        check_family(feasible)
        delta, lower = contact_delta(feasible)
        added = frozenset(lower - BASELINE_LOWER)
        model_count += 1
        delta_counts[delta] += 1
        added_delta_counts[added][delta] += 1
        lower_family_deltas[lower].add(delta)

    def search(values: list[int]) -> None:
        values = values.copy()
        if not propagate(values):
            return
        variable = choose(values)
        if variable is None:
            consume(values)
            return
        for value in (0, 1):
            child = values.copy()
            child[variable] = value
            search(child)

    search([-1] * 32)

    nonzero_patterns = {
        added: counts
        for added, counts in added_delta_counts.items()
        if any(delta != 0 for delta in counts)
    }
    minimal_patterns = [
        (added, counts)
        for added, counts in nonzero_patterns.items()
        if not any(other < added for other in nonzero_patterns)
    ]
    rooted_lower = {
        lower: next(iter(deltas))
        for lower, deltas in lower_family_deltas.items()
        if all(mask == 0 or mask & (P | R) for mask in lower)
    }

    return {
        "model_count": model_count,
        "delta_counts": delta_counts,
        "added_delta_counts": added_delta_counts,
        "lower_family_deltas": lower_family_deltas,
        "rooted_lower": rooted_lower,
        "minimal_patterns": minimal_patterns,
    }


def mask_name(mask: int) -> str:
    names = ((P, "P"), (R, "R"), (Q, "q"), (A, "a"), (D, "d"))
    return "".join(name for bit, name in names if mask & bit) or "empty"


def fraction_rows(counter: Counter[Fraction]) -> list[dict]:
    return [
        {"delta_contact": str(value), "count": count}
        for value, count in sorted(counter.items())
    ]


def build_payload(raw: dict) -> dict:
    minimal = []
    for added, counts in sorted(
        raw["minimal_patterns"],
        key=lambda item: (len(item[0]), tuple(sorted(item[0]))),
    ):
        minimal.append({
            "added_q_free_bases": [mask_name(mask) for mask in sorted(added)],
            "nonzero_delta_counts": [
                {"delta_contact": str(delta), "count": count}
                for delta, count in sorted(counts.items())
                if delta
            ],
        })

    rooted_spectrum = Counter(raw["rooted_lower"].values())
    payload = {
        "name": "c5_two_root_contact_antimatroid_spectrum",
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": (
            "uv run python "
            "experiments/op-invariance/c5_two_root_contact_antimatroid_spectrum.py"
        ),
        "scope": {
            "ground": ["P", "R", "q", "a", "d"],
            "mandatory_good_bases": [
                "empty", "P", "R", "PR", "Pq", "Rq", "PRq"
            ],
            "root_cover": "every q-containing good base contains P or R",
            "axioms": ["accessibility", "union closure"],
            "warning": "abstract antimatroid over-approximation; not every model is actual-AR realizable",
        },
        "model_count": raw["model_count"],
        "delta_contact_spectrum_all_models": fraction_rows(raw["delta_counts"]),
        "unique_q_free_families": len(raw["lower_family_deltas"]),
        "q_free_families_with_more_than_one_delta": sum(
            len(deltas) > 1 for deltas in raw["lower_family_deltas"].values()
        ),
        "baseline_q_free_family": ["empty", "P", "R", "PR"],
        "baseline_delta_counts": fraction_rows(
            raw["added_delta_counts"][frozenset()]
        ),
        "inclusion_minimal_nonzero_additions": minimal,
        "rooted_q_free_family_count": len(raw["rooted_lower"]),
        "rooted_q_free_delta_spectrum": fraction_rows(rooted_spectrum),
    }

    assert payload["model_count"] == 1093
    assert payload["unique_q_free_families"] == 102
    assert payload["q_free_families_with_more_than_one_delta"] == 0
    assert payload["baseline_delta_counts"] == [
        {"delta_contact": "0", "count": 63}
    ]
    assert payload["inclusion_minimal_nonzero_additions"] == [
        {
            "added_q_free_bases": ["PRa"],
            "nonzero_delta_counts": [{"delta_contact": "1/6", "count": 49}],
        },
        {
            "added_q_free_bases": ["PRd"],
            "nonzero_delta_counts": [{"delta_contact": "1/6", "count": 49}],
        },
    ]
    assert [row["delta_contact"] for row in payload["delta_contact_spectrum_all_models"]] == [
        "0", "1/6", "1/2", "2/3", "5/6", "1", "7/6"
    ]
    return payload


def render(payload: dict) -> str:
    lines = [
        "# Two-root contact antimatroid spectrum",
        "",
        f"Date: `{payload['date']}`",
        "",
        "Command:",
        "",
        "```text",
        payload["command"],
        "```",
        "",
        "This exact finite check fixes the mandatory bases",
        "",
        "```text",
        "empty, P, R, PR, Pq, Rq, PRq",
        "```",
        "",
        "requires every `q`-containing feasible base to contain `P` or `R`, "
        "and exhausts all accessible union-closed families on "
        "`{P,R,q,a,d}`.  It is a safe abstract-antimatroid over-approximation; "
        "actual AR morphology imposes additional filters.",
        "",
        f"There are `{payload['model_count']}` models and "
        f"`{payload['unique_q_free_families']}` distinct q-free families.  "
        "For `delta_contact=K_<q+1/6`, the complete model spectrum is:",
        "",
        "| delta_contact | models |",
        "|---:|---:|",
    ]
    for row in payload["delta_contact_spectrum_all_models"]:
        lines.append(f"| {row['delta_contact']} | {row['count']} |")
    lines.extend([
        "",
        "The contact defect depends only on the q-free feasible family: no "
        "q-free family occurs with two different deltas.  If that family "
        "remains exactly `empty,P,R,PR`, all 63 upper-chart completions have "
        "`delta_contact=0`.",
        "",
        "The only inclusion-minimal nonzero q-free changes are the collective "
        "bases `PRa` and `PRd`, with both singleton root faces absent.  Each "
        "has `delta_contact=1/6`.  These are precisely the abstract collective "
        "activation rows where a root-by-activation product differential lacks "
        "both faces.",
        "",
        "After imposing the actual rootedness necessity that every nonempty "
        "q-free good base contain `P` or `R`, 63 q-free families remain.  Their "
        "delta spectrum is nonnegative and omits `1/2`; this is a finite "
        "control, not an actual-AR realization theorem.",
    ])
    return "\n".join(lines) + "\n"


def main() -> None:
    payload = build_payload(enumerate_families())
    DATA_OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    RESULT_OUT.write_text(render(payload), encoding="utf-8")
    print(json.dumps({
        "models": payload["model_count"],
        "unique_q_free_families": payload["unique_q_free_families"],
        "delta_spectrum": [
            row["delta_contact"]
            for row in payload["delta_contact_spectrum_all_models"]
        ],
        "minimal_nonzero": payload["inclusion_minimal_nonzero_additions"],
        "data": str(DATA_OUT.relative_to(ROOT)),
        "result": str(RESULT_OUT.relative_to(ROOT)),
    }, indent=2))


if __name__ == "__main__":
    main()
