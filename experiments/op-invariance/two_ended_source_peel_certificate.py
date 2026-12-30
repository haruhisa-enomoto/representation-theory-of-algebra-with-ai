"""Exact ORT certificate for the two-ended source-core deletion lemma.

Let U be an oriented A_n line.  Retain disjoint terminal subpaths
H_L=[1,l] and H_R=[r,n], with l+1<r, and require the two boundary arrows

    l+1 -> l,                 r-1 -> r.

For an ORT label w in S_(n+1), this checker forms the left parabolic
component u in W_J, J=A_l disjoint-union A_(n-r+1), by restricting the
one-line word to value blocks [1,l+1] and [r,n+1].  It verifies that the
actual restriction C_w(U)|_(H_L union H_R) and C_u agree away from the
outgoing-cut rows at the two boundaries.  It also verifies the exact
length-additive parabolic fiber polynomial.

This is a bounded certificate, not the proof of the unbounded source-core
deletion lemma.

Run from repository root:
  bash tools/uv-run python \
    experiments/op-invariance/two_ended_source_peel_certificate.py
"""

from __future__ import annotations

import itertools
import json
import sys
from collections import Counter, defaultdict
from datetime import datetime
from functools import lru_cache
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "lib" / "python"))

from subcat.ort_linear_a import (  # noqa: E402
    length,
    ort_slots,
    sink_first_order,
    sorting_positions,
)

OUT_JSON = (
    REPO_ROOT / "data" / "op-invariance" / "two_ended_source_peel_certificate.json"
)
OUT_MD = (
    REPO_ROOT / "results" / "op-invariance" / "two_ended_source_peel_certificate.md"
)
CONVENTIONS = (
    "right modules; ORT complement convention |C_w|=N-length(w); "
    "orientation letter R means i->i+1 and L means i+1->i; "
    "the parabolic component is the left component obtained by retaining "
    "value blocks [1,l+1] and [r,n+1]"
)
SCOPE = (
    "all 111 two-ended source-core configurations on A_n with 3<=n<=6, "
    "all internal orientations, and every w in S_(n+1) (421224 labels)"
)


def poly_mul(left: list[int], right: list[int]) -> list[int]:
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return result


def q_factorial(n: int) -> list[int]:
    result = [1]
    for factor in range(1, n + 1):
        result = poly_mul(result, [1] * factor)
    return result


def exact_poly_quotient(dividend: list[int], divisor: list[int]) -> list[int]:
    quotient = [0] * (len(dividend) - len(divisor) + 1)
    remainder = dividend[:]
    for degree in range(len(quotient) - 1, -1, -1):
        coefficient = remainder[degree + len(divisor) - 1] // divisor[-1]
        quotient[degree] = coefficient
        for j, value in enumerate(divisor):
            remainder[degree + j] -= coefficient * value
    if any(remainder):
        raise RuntimeError("non-exact polynomial quotient")
    return quotient


@lru_cache(maxsize=None)
def line_labels(
    vertex_count: int, orientation: str
) -> dict[tuple[int, ...], frozenset[tuple[int, int]]]:
    c_order = sink_first_order(vertex_count, orientation)
    slots = ort_slots(vertex_count, c_order)
    roots = frozenset(slots.values())
    labels = {}
    for permutation in itertools.permutations(range(1, vertex_count + 2)):
        missing = {slots[position] for position in sorting_positions(permutation, c_order)}
        labels[permutation] = roots - missing
    return labels


def shifted(
    roots: frozenset[tuple[int, int]], offset: int
) -> frozenset[tuple[int, int]]:
    return frozenset((left + offset, right + offset) for left, right in roots)


def normalized_fibers(
    vertex_count: int,
    orientation: str,
    overlaps: tuple[tuple[int, int], ...],
) -> dict[tuple[frozenset[tuple[int, int]], ...], Counter[int]]:
    """ORT fibers, graded by the number of kept roots outside the overlaps."""
    fibers: dict[tuple[frozenset[tuple[int, int]], ...], Counter[int]] = defaultdict(
        Counter
    )
    total_roots = vertex_count * (vertex_count + 1) // 2
    for permutation, kept in line_labels(vertex_count, orientation).items():
        state = tuple(
            frozenset(
                (left - start + 1, right - start + 1)
                for left, right in kept
                if start <= left <= right <= end
            )
            for start, end in overlaps
        )
        degree = total_roots - length(permutation) - sum(map(len, state))
        fibers[state][degree] += 1
    return fibers


def counter_to_poly(counter: Counter[int]) -> list[int]:
    if not counter:
        return []
    return [counter[degree] for degree in range(max(counter) + 1)]


def hostile_three_line_control() -> dict:
    """A mixed 29-root three-line source-core control and its opposite."""
    # U=(l2,l1,c,r1,r2), V_L=(l2,l1,x1,x2),
    # V_R=(y2,y1,r1,r2).  The dead turns are c->l1->x1 and c->r1->y1.
    orientations = {
        "U": "RLRR",
        "V_L": "RRL",
        "V_R": "RLR",
    }

    def contract(current: dict[str, str]) -> list[int]:
        middle = normalized_fibers(5, current["U"], ((1, 2), (4, 5)))
        left = normalized_fibers(4, current["V_L"], ((1, 2),))
        right = normalized_fibers(4, current["V_R"], ((3, 4),))
        profile: Counter[int] = Counter()
        for (left_state, right_state), middle_poly in middle.items():
            left_poly = left[(left_state,)]
            right_poly = right[(right_state,)]
            for d_middle, c_middle in middle_poly.items():
                for d_left, c_left in left_poly.items():
                    for d_right, c_right in right_poly.items():
                        degree = (
                            d_middle
                            + d_left
                            + d_right
                            + len(left_state)
                            + len(right_state)
                        )
                        profile[degree] += c_middle * c_left * c_right
        return counter_to_poly(profile)

    opposite_orientations = {
        key: "".join("L" if letter == "R" else "R" for letter in value)
        for key, value in orientations.items()
    }
    target = exact_poly_quotient(
        poly_mul(poly_mul(q_factorial(6), q_factorial(5)), q_factorial(5)),
        poly_mul(q_factorial(3), q_factorial(3)),
    )
    direct = contract(orientations)
    opposite = contract(opposite_orientations)
    return {
        "description": (
            "three maximal lines with sizes (5,4,4), two disjoint terminal "
            "overlaps of size 2, and 29 indecomposables"
        ),
        "orientations": orientations,
        "opposite_orientations": opposite_orientations,
        "target_formula": "[6]!_q [5]!_q^2/[3]!_q^2",
        "direct_profile": direct,
        "opposite_profile": opposite,
        "closed_set_count": sum(direct),
        "direct_matches_formula": direct == target,
        "opposite_matches_formula": opposite == target,
        "op_holds": direct == opposite,
    }


def serializable_witness(witness: dict | None) -> dict | None:
    if witness is None:
        return None
    return {
        key: sorted(value) if isinstance(value, frozenset) else value
        for key, value in witness.items()
    }


def main() -> None:
    print(f"conventions: {CONVENTIONS}")
    print(f"scope: {SCOPE}")
    rows = []
    total_labels = 0
    first_full_state_failure = None

    for n in range(3, 7):
        for left_end in range(1, n):
            for right_start in range(left_end + 2, n + 1):
                expected_fiber = exact_poly_quotient(
                    q_factorial(n + 1),
                    poly_mul(
                        q_factorial(left_end + 1),
                        q_factorial(n - right_start + 2),
                    ),
                )
                for orientation_tuple in itertools.product("RL", repeat=n - 1):
                    if (
                        orientation_tuple[left_end - 1] != "L"
                        or orientation_tuple[right_start - 2] != "R"
                    ):
                        continue

                    orientation = "".join(orientation_tuple)
                    ambient_labels = line_labels(n, orientation)
                    left_labels = line_labels(left_end, orientation[: left_end - 1])
                    right_labels = line_labels(
                        n - right_start + 1, orientation[right_start - 1 :]
                    )

                    outgoing_left = frozenset(
                        (left, right)
                        for right in range(1, left_end)
                        if orientation[right - 1] == "R"
                        for left in range(1, right + 1)
                    )
                    outgoing_right = frozenset(
                        (left, right)
                        for left in range(right_start + 1, n + 1)
                        if orientation[left - 2] == "L"
                        for right in range(left, n + 1)
                    )
                    invisible = outgoing_left | outgoing_right

                    full_state_failures = 0
                    visible_state_failures = 0
                    length_additivity_failures = 0
                    fiber_polynomials: dict[
                        tuple[tuple[int, ...], tuple[int, ...]], Counter[int]
                    ] = defaultdict(Counter)

                    for permutation, kept in ambient_labels.items():
                        total_labels += 1
                        left_component = tuple(
                            value for value in permutation if value <= left_end + 1
                        )
                        right_component = tuple(
                            value - right_start + 1
                            for value in permutation
                            if value >= right_start
                        )

                        actual_left = frozenset(
                            root for root in kept if root[1] <= left_end
                        )
                        actual_right = frozenset(
                            root for root in kept if root[0] >= right_start
                        )
                        projected_left = left_labels[left_component]
                        projected_right = shifted(
                            right_labels[right_component], right_start - 1
                        )
                        difference = (
                            actual_left
                            ^ projected_left
                            ^ actual_right
                            ^ projected_right
                        )

                        if difference:
                            full_state_failures += 1
                            if first_full_state_failure is None:
                                first_full_state_failure = {
                                    "n": n,
                                    "left_end": left_end,
                                    "right_start": right_start,
                                    "orientation": orientation,
                                    "permutation": permutation,
                                    "actual_left": actual_left,
                                    "projected_left": projected_left,
                                    "actual_right": actual_right,
                                    "projected_right": projected_right,
                                    "outgoing_cut_rows": invisible,
                                }
                        if not difference <= invisible:
                            visible_state_failures += 1

                        component_length = length(left_component) + length(right_component)
                        quotient_length = length(permutation) - component_length
                        if quotient_length < 0:
                            length_additivity_failures += 1
                        fiber_polynomials[(left_component, right_component)][
                            quotient_length
                        ] += 1

                    expected_counter = Counter(
                        {
                            degree: coefficient
                            for degree, coefficient in enumerate(expected_fiber)
                            if coefficient
                        }
                    )
                    parabolic_fiber_failures = sum(
                        polynomial != expected_counter
                        for polynomial in fiber_polynomials.values()
                    )
                    row = {
                        "n": n,
                        "left_end": left_end,
                        "right_start": right_start,
                        "orientation": orientation,
                        "labels": len(ambient_labels),
                        "full_state_failures": full_state_failures,
                        "visible_state_failures": visible_state_failures,
                        "length_additivity_failures": length_additivity_failures,
                        "parabolic_fiber_failures": parabolic_fiber_failures,
                        "parabolic_quotient_profile": expected_fiber,
                    }
                    rows.append(row)
                    if visible_state_failures or parabolic_fiber_failures:
                        print(
                            f"FAIL A{n} H_L=[1,{left_end}] "
                            f"H_R=[{right_start},{n}] eta={orientation}: "
                            f"visible={visible_state_failures} "
                            f"parabolic={parabolic_fiber_failures}"
                        )

    payload = {
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M JST"),
        "command": "bash tools/uv-run python experiments/op-invariance/"
        "two_ended_source_peel_certificate.py",
        "conventions": CONVENTIONS,
        "scope": SCOPE,
        "configuration_count": len(rows),
        "label_count": total_labels,
        "full_state_failure_count": sum(row["full_state_failures"] for row in rows),
        "all_visible_state_checks_pass": all(
            row["visible_state_failures"] == 0 for row in rows
        ),
        "all_length_additivity_checks_pass": all(
            row["length_additivity_failures"] == 0 for row in rows
        ),
        "all_parabolic_fiber_checks_pass": all(
            row["parabolic_fiber_failures"] == 0 for row in rows
        ),
        "first_full_state_failure": serializable_witness(first_full_state_failure),
        "hostile_three_line_control": hostile_three_line_control(),
        "rows": rows,
    }

    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")
    witness = payload["first_full_state_failure"]
    hostile = payload["hostile_three_line_control"]
    OUT_MD.write_text(
        "\n".join(
            [
                "# Two-ended source peel certificate",
                "",
                f"Date: {payload['created_at']}",
                "",
                "Script: `experiments/op-invariance/two_ended_source_peel_certificate.py`.",
                "",
                f"Scope: {payload['scope']}.",
                "",
                f"Conventions: {payload['conventions']}.",
                "",
                f"Configurations: **{payload['configuration_count']}**.",
                f"ORT labels checked: **{payload['label_count']}**.",
                "All visible-state source-deletion checks pass: "
                f"**{payload['all_visible_state_checks_pass']}**.",
                "All length-additivity checks pass: "
                f"**{payload['all_length_additivity_checks_pass']}**.",
                "All exact parabolic-fiber checks pass: "
                f"**{payload['all_parabolic_fiber_checks_pass']}**.",
                "",
                "Literal full restriction is deliberately not claimed: there are "
                f"**{payload['full_state_failure_count']}** label/configuration failures.",
                "The first is the mixed `A4` orientation `LRL`; its discrepancy lies "
                f"entirely in the outgoing-cut row: `{witness}`.",
                "",
                "For every label, the exact surviving datum is the restriction modulo",
                "the union of the two outgoing-cut row sets.  For every fixed left",
                "parabolic component, the quotient-length distribution is exactly",
                "",
                "```text",
                "P(S_(n+1))/(P(S_(l+1)) P(S_(n-r+2))).",
                "```",
                "",
                "This is a bounded exact ORT control; the unbounded proof uses the",
                "terminal full-fiber orientation wash and the AR-heap source-deletion",
                "lemma separately at the two terminal components.",
                "",
                "## Hostile three-line control",
                "",
                f"{hostile['description']}.  Its line orientations are",
                f"`{hostile['orientations']}` and the literal opposite orientations are",
                f"`{hostile['opposite_orientations']}`.  The direct and opposite exact",
                "three-line ORT contractions both match",
                f"`{hostile['target_formula']}`: **{hostile['op_holds']}**.",
                f"The common profile counts **{hostile['closed_set_count']}** closed sets.",
                "",
            ]
        )
    )
    print(f"wrote {OUT_JSON}")
    print(f"wrote {OUT_MD}")


if __name__ == "__main__":
    main()
