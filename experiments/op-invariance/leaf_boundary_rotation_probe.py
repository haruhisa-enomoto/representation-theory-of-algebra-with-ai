"""Verify the conditional leaf rotation for the x^2 lollipop boundary.

The input is the exact minimal Horn presentation independently obtained by
``bridge_boundary_fiber_probe.py`` from QPA.  This small checker enumerates the
closure systems, proves the displayed piecewise permutation and its inverse
on the x^2 boundary, checks preservation of both minimal-ideal hit events, and
records the inclusion-poset obstruction.  The outward A3 arm is included as
the first-contact deletion--contraction comparison, and the outward D4 arm as
the overlap gate for monotone leaf rotations.
"""
from __future__ import annotations

import argparse
import json
from collections import deque
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
DEFAULT_JSON = ROOT / "data/op-invariance/leaf_boundary_rotation_probe.json"
DEFAULT_MD = ROOT / "results/op-invariance/leaf_boundary_rotation_probe.md"


LOLLIPOP_MODULES = {
    0: "P1[dv=1,1]",
    1: "P2[dv=0,3]",
    2: "I1=S1[dv=1,0]",
    3: "I2[dv=1,3]",
    4: "S2[dv=0,1]",
    5: "N2=P2(B)[dv=0,2]",
    6: "I2(B)[dv=1,2]",
}

# Non-tautological minimal implications.  A tuple (premise, target) means
# that selection of every member of premise forces target.
LOLLIPOP_Q_RULES = [
    ((0,), 2),
    ((3,), 2),
    ((6,), 2),
    ((0, 1), 3),
    ((1, 6), 3),
    ((1,), 4),
    ((3,), 4),
    ((5,), 4),
    ((6,), 4),
    ((1,), 5),
    ((3,), 5),
    ((0, 1), 6),
    ((0, 3), 6),
    ((0, 5), 6),
]
LOLLIPOP_S_RULES = [
    ((3,), 0),
    ((6,), 0),
    ((3,), 1),
    ((0,), 4),
    ((1,), 4),
    ((3,), 4),
    ((5,), 4),
    ((6,), 4),
    ((1,), 5),
    ((3,), 5),
    ((6,), 5),
    ((3,), 6),
]

A3_Q_RULES = [
    ((0,), 3),
    ((4,), 3),
    ((5,), 3),
    ((0,), 4),
    ((0,), 5),
]
A3_S_RULES = [
    ((4, 5), 0),
    ((0,), 1),
    ((4,), 1),
    ((0,), 2),
    ((5,), 2),
]

D4_Q_RULES = [
    ((0,), 4), ((5,), 4), ((6,), 4), ((7,), 4), ((8,), 4),
    ((9,), 4), ((10,), 4), ((11,), 4),
    ((0,), 5), ((8,), 5), ((10,), 5), ((11,), 5),
    ((0,), 6), ((8,), 6), ((9,), 6), ((11,), 6),
    ((0,), 7), ((8,), 7), ((9,), 7), ((10,), 7),
    ((0,), 8), ((9, 10), 8), ((9, 11), 8), ((10, 11), 8),
    ((0,), 9), ((0,), 10), ((0,), 11),
]
D4_S_RULES = [
    ((8,), 0), ((5, 9), 0), ((6, 10), 0), ((9, 10), 0),
    ((7, 11), 0), ((9, 11), 0), ((10, 11), 0), ((5, 6, 7), 0),
    ((0,), 1), ((5,), 1), ((8,), 1), ((10,), 1), ((11,), 1),
    ((0,), 2), ((6,), 2), ((8,), 2), ((9,), 2), ((11,), 2),
    ((0,), 3), ((7,), 3), ((8,), 3), ((9,), 3), ((10,), 3),
    ((5, 6, 7), 8), ((8,), 9), ((6, 7), 9),
    ((8,), 10), ((5, 7), 10), ((8,), 11), ((5, 6), 11),
]


def close(seed: frozenset[int], rules: list[tuple[tuple[int, ...], int]]):
    state = set(seed)
    changed = True
    while changed:
        changed = False
        for premise, target in rules:
            if target not in state and set(premise) <= state:
                state.add(target)
                changed = True
    return frozenset(state)


def closed_family(n: int, rules: list[tuple[tuple[int, ...], int]]):
    bottom = close(frozenset(), rules)
    family = {bottom}
    queue = deque([bottom])
    while queue:
        state = queue.popleft()
        for element in range(n):
            if element in state:
                continue
            extension = close(state | {element}, rules)
            if extension not in family:
                family.add(extension)
                queue.append(extension)
    return family


def profile(family: set[frozenset[int]]) -> list[int]:
    n = max(map(len, family), default=0)
    return [sum(len(state) == rank for state in family) for rank in range(n + 1)]


def masks(family: set[frozenset[int]]) -> list[list[int]]:
    return [
        sorted(state)
        for state in sorted(family, key=lambda state: (len(state), tuple(state)))
    ]


def poset_invariants(family: set[frozenset[int]]) -> dict:
    strict_pairs = [(x, y) for x in family for y in family if x < y]
    covers = [
        (x, y)
        for x, y in strict_pairs
        if not any(x < z < y for z in family)
    ]
    minima = [x for x in family if not any(y < x for y in family)]
    return {
        "elements": len(family),
        "minima": masks(set(minima)),
        "strict_comparable_pairs": len(strict_pairs),
        "covers": len(covers),
    }


def comparability_vector(
    state: frozenset[int], family: set[frozenset[int]], n: int
) -> tuple[list[int], list[int]]:
    lower = [
        sum(other < state and len(other) == rank for other in family)
        for rank in range(len(state))
    ]
    upper = [
        sum(state < other and len(other) == rank for other in family)
        for rank in range(len(state) + 1, n + 1)
    ]
    return lower, upper


def can_dominate_comparabilities(
    source_state: frozenset[int],
    source: set[frozenset[int]],
    target_state: frozenset[int],
    target: set[frozenset[int]],
    n: int,
) -> bool:
    source_lower, source_upper = comparability_vector(source_state, source, n)
    target_lower, target_upper = comparability_vector(target_state, target, n)
    return all(a <= b for a, b in zip(source_lower, target_lower)) and all(
        a <= b for a, b in zip(source_upper, target_upper)
    )


def permute(state: frozenset[int], permutation: dict[int, int]):
    return frozenset(permutation[element] for element in state)


def polynomial_by_exact_hit(
    family: set[frozenset[int]], hit: frozenset[int]
) -> dict[str, list[int]]:
    result = {}
    for exact in sorted(
        {state & hit for state in family if state & hit},
        key=lambda state: (len(state), tuple(state)),
    ):
        result[",".join(map(str, sorted(exact)))] = profile(
            {state for state in family if state & hit == exact}
        )
    return result


def first_order_failure(
    source: set[frozenset[int]], mutation
) -> dict[str, list[int]] | None:
    for smaller in source:
        for larger in source:
            if smaller < larger and not mutation(smaller) < mutation(larger):
                return {
                    "source_smaller": sorted(smaller),
                    "source_larger": sorted(larger),
                    "image_smaller": sorted(mutation(smaller)),
                    "image_larger": sorted(mutation(larger)),
                }
    return None


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out-json", type=Path, default=DEFAULT_JSON)
    parser.add_argument("--out-md", type=Path, default=DEFAULT_MD)
    args = parser.parse_args()

    q_all = closed_family(7, LOLLIPOP_Q_RULES)
    s_all = closed_family(7, LOLLIPOP_S_RULES)
    if profile(q_all) != [1, 2, 3, 4, 4, 3, 2, 1]:
        raise AssertionError("lollipop Q profile regression")
    if profile(s_all) != profile(q_all):
        raise AssertionError("lollipop OP profile regression")

    hit_x2 = frozenset({1, 3})
    hit_a = frozenset({0, 3, 6})
    q_boundary = {state for state in q_all if state & hit_x2}
    s_boundary = {state for state in s_all if state & hit_x2}
    expected_boundary_profile = [0, 0, 0, 1, 2, 2, 2, 1]
    if profile(q_boundary) != expected_boundary_profile:
        raise AssertionError("lollipop Q boundary regression")
    if profile(s_boundary) != expected_boundary_profile:
        raise AssertionError("lollipop S boundary regression")

    # p=(P1 I2 P2 I1)=(0 3 1 2), fixing the three remaining modules.
    p = {0: 3, 3: 1, 1: 2, 2: 0, 4: 4, 5: 5, 6: 6}
    p_inverse = {value: key for key, value in p.items()}

    def mutation(state: frozenset[int]):
        return permute(state, p) if 3 in state else state

    def inverse(state: frozenset[int]):
        return permute(state, p_inverse) if 0 in state else state

    images = {mutation(state) for state in q_boundary}
    if images != s_boundary or len(images) != len(q_boundary):
        raise AssertionError("conditional rotation is not a boundary bijection")
    if any(inverse(mutation(state)) != state for state in q_boundary):
        raise AssertionError("displayed inverse fails on Q boundary")
    if any(mutation(inverse(state)) != state for state in s_boundary):
        raise AssertionError("displayed inverse fails on S boundary")
    if any(len(mutation(state)) != len(state) for state in q_boundary):
        raise AssertionError("rotation does not preserve rank")

    # This is load-bearing for using the leaf rotation inside the faithful
    # all-bridges-hit cell: it preserves both displayed minimal-ideal events.
    for hit in (hit_x2, hit_a):
        if any(bool(state & hit) != bool(mutation(state) & hit) for state in q_boundary):
            raise AssertionError(f"rotation fails to preserve hit event {hit}")

    q_no_i2 = {state for state in q_boundary if 3 not in state}
    q_with_i2 = q_boundary - q_no_i2
    s_no_p1 = {state for state in s_boundary if 0 not in state}
    s_with_p1 = s_boundary - s_no_p1
    if q_no_i2 != s_no_p1:
        raise AssertionError("identity sector mismatch")
    if {permute(state, p) for state in q_with_i2} != s_with_p1:
        raise AssertionError("rotated sector mismatch")

    # First-contact A3 boundary and its non-isomorphic inclusion posets.
    a3_q = closed_family(6, A3_Q_RULES)
    a3_s = closed_family(6, A3_S_RULES)
    a3_hit = frozenset({0, 4})
    a3_q_boundary = {state for state in a3_q if state & a3_hit}
    a3_s_boundary = {state for state in a3_s if state & a3_hit}
    if profile(a3_q_boundary) != [0, 0, 1, 3, 4, 3, 1]:
        raise AssertionError("A3 Q boundary regression")
    if profile(a3_s_boundary) != profile(a3_q_boundary):
        raise AssertionError("A3 boundary identity regression")

    lollipop_q_poset = poset_invariants(q_boundary)
    lollipop_s_poset = poset_invariants(s_boundary)
    a3_q_poset = poset_invariants(a3_q_boundary)
    a3_s_poset = poset_invariants(a3_s_boundary)
    expected_posets = (
        (2, 19, 9),
        (1, 22, 10),
        (1, 42, 20),
        (2, 36, 18),
    )
    actual_posets = tuple(
        (
            len(row["minima"]),
            row["strict_comparable_pairs"],
            row["covers"],
        )
        for row in (lollipop_q_poset, lollipop_s_poset, a3_q_poset, a3_s_poset)
    )
    if actual_posets != expected_posets:
        raise AssertionError((actual_posets, expected_posets))

    # D4 overlap gate.  The three arm edges meet at the same separated-socle
    # vertex.  Already one arm boundary admits no rank-preserving monotone
    # bijection in either direction, so a monotone toggle braid cannot start.
    d4_q = closed_family(12, D4_Q_RULES)
    d4_s = closed_family(12, D4_S_RULES)
    d4_hit_a = frozenset({0, 5, 8, 10, 11})
    d4_q_boundary = {state for state in d4_q if state & d4_hit_a}
    d4_s_boundary = {state for state in d4_s if state & d4_hit_a}
    d4_expected_profile = [0, 0, 1, 5, 12, 20, 26, 27, 23, 16, 9, 4, 1]
    if profile(d4_q_boundary) != d4_expected_profile:
        raise AssertionError("D4 Q boundary regression")
    if profile(d4_s_boundary) != d4_expected_profile:
        raise AssertionError("D4 S boundary regression")
    d4_q_poset = poset_invariants(d4_q_boundary)
    d4_s_poset = poset_invariants(d4_s_boundary)
    if (
        d4_q_poset["strict_comparable_pairs"],
        d4_s_poset["strict_comparable_pairs"],
    ) != (3339, 2916):
        raise AssertionError("D4 comparability regression")
    # Q -> S is impossible because every strict comparison would have to map
    # to a distinct strict comparison, but 3339 > 2916.  For S -> Q, this
    # rank-five state has no same-rank target with enough lower and upper
    # comparabilities in every rank.
    d4_witness = frozenset({0, 1, 2, 3, 10})
    if d4_witness not in d4_s_boundary:
        raise AssertionError("missing D4 monotonicity witness")
    d4_candidates = [
        state
        for state in d4_q_boundary
        if len(state) == len(d4_witness)
        and can_dominate_comparabilities(
            d4_witness, d4_s_boundary, state, d4_q_boundary, 12
        )
    ]
    if d4_candidates:
        raise AssertionError(("D4 witness gained a monotone target", d4_candidates))
    d4_witness_lower, d4_witness_upper = comparability_vector(
        d4_witness, d4_s_boundary, 12
    )

    order_failure = first_order_failure(q_boundary, mutation)
    if order_failure is not None:
        raise AssertionError(("conditional rotation is not monotone", order_failure))
    inverse_order_failure = first_order_failure(s_boundary, inverse)
    if inverse_order_failure is None:
        raise AssertionError("inverse unexpectedly preserves order")

    now = datetime.now().astimezone().isoformat(timespec="seconds")
    command = (
        "bash tools/uv-run python "
        "experiments/op-invariance/leaf_boundary_rotation_probe.py"
    )
    payload = {
        "date": now,
        "command": command,
        "field_and_scope": (
            "Horn rules are field-independent for the displayed split A3, D4, "
            "and lollipop modules; exact finite closure verification"
        ),
        "module_convention": "right modules",
        "lollipop": {
            "presentation": "1-a->2, x:2->2, ax=0, x^3=0",
            "ideal": "I=k*x^2",
            "modules": LOLLIPOP_MODULES,
            "Q_rules": LOLLIPOP_Q_RULES,
            "S_rules": LOLLIPOP_S_RULES,
            "active_x2": sorted(hit_x2),
            "active_a": sorted(hit_a),
            "Q_boundary": masks(q_boundary),
            "S_boundary": masks(s_boundary),
            "boundary_profile": expected_boundary_profile,
            "permutation": p,
            "forward_trigger": "3=I2 is selected",
            "inverse_trigger": "0=P1 is selected",
            "identity_sector": masks(q_no_i2),
            "rotated_source_sector": masks(q_with_i2),
            "rotated_target_sector": masks(s_with_p1),
            "preserves_x2_hit": True,
            "preserves_a_hit": True,
            "exact_hit_profiles_Q": polynomial_by_exact_hit(q_boundary, hit_x2),
            "exact_hit_profiles_S": polynomial_by_exact_hit(s_boundary, hit_x2),
            "Q_boundary_poset": lollipop_q_poset,
            "S_boundary_poset": lollipop_s_poset,
            "forward_is_monotone": True,
            "inverse_order_failure_witness": inverse_order_failure,
            "polynomial_identity": (
                "q^3(1+q) + q^4[3]_q + q^5[3]_q "
                "= q^3(1+q)[3]_q + q^6(1+q) "
                "= q^3[2]_q[4]_q"
            ),
        },
        "A3_out_arm": {
            "Q_rules": A3_Q_RULES,
            "S_rules": A3_S_RULES,
            "Q_boundary": masks(a3_q_boundary),
            "S_boundary": masks(a3_s_boundary),
            "boundary_profile": profile(a3_q_boundary),
            "Q_boundary_poset": a3_q_poset,
            "S_boundary_poset": a3_s_poset,
            "polynomial_identity": (
                "q^2(1+q)^3 + q^4(1+q)^2 "
                "= q^2(1+q)^2 + q^3(1+q)^2 + q^4(1+q)^2"
            ),
        },
        "D4_out_arm_a": {
            "Q_rules": D4_Q_RULES,
            "S_rules": D4_S_RULES,
            "active_modules": sorted(d4_hit_a),
            "boundary_profile": d4_expected_profile,
            "Q_boundary_poset": d4_q_poset,
            "S_boundary_poset": d4_s_poset,
            "Q_to_S_monotone_bijection_impossible": (
                "3339 source comparisons exceed 2916 target comparisons"
            ),
            "S_to_Q_monotone_bijection_impossible": True,
            "S_to_Q_witness": sorted(d4_witness),
            "witness_lower_counts_by_rank": d4_witness_lower,
            "witness_upper_counts_by_rank": d4_witness_upper,
            "same_rank_Q_targets_dominating_both_vectors": [],
            "overlap_verdict": (
                "No monotone single-edge rotation exists in either direction; "
                "therefore no monotone rotation braid can be assigned to the "
                "three overlapping D4 arm leaves."
            ),
        },
    }

    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_md.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    markdown = f"""# Conditional leaf-boundary rotation probe

Date: `{now}`

Command: `{command}`

Conventions: right modules.  The input Horn rules are the exact minimal rules
for the displayed split modules and use generation by direct sums on the Fac
side and joint kernels on the Sub side.

For the lollipop `1-a->2`, `x:2->2`, `ax=x^3=0` and `I=k*x^2`, number the
modules as in the JSON.  The cycle

`p=(P1 I2 P2 I1)=(0 3 1 2)`

fixes modules `4,5,6`.  On an `I`-boundary Q-class `C`, set

`mu(C)=C` if `I2` is absent, and `mu(C)=p(C)` if `I2` is present.

This is a cardinality-preserving bijection to the Sub boundary.  Its inverse
is the identity when `P1` is absent and `p^-1` when `P1` is present.  It
preserves both minimal-ideal hit events (`x^2` and `a`), including their
intersection.  The forward map preserves inclusion, but its inverse does not;
thus the nonisomorphic boundary posets are related by a bijective monotone
map, not a poset isomorphism.  The common polynomial is

`q^3[2]_q[4]_q`.

| boundary poset | minima | strict comparable pairs | covers |
|---|---:|---:|---:|
| lollipop Q | {len(lollipop_q_poset['minima'])} | {lollipop_q_poset['strict_comparable_pairs']} | {lollipop_q_poset['covers']} |
| lollipop S | {len(lollipop_s_poset['minima'])} | {lollipop_s_poset['strict_comparable_pairs']} | {lollipop_s_poset['covers']} |
| outward A3 Q | {len(a3_q_poset['minima'])} | {a3_q_poset['strict_comparable_pairs']} | {a3_q_poset['covers']} |
| outward A3 S | {len(a3_s_poset['minima'])} | {a3_s_poset['strict_comparable_pairs']} | {a3_s_poset['covers']} |
| outward D4 arm Q | {len(d4_q_poset['minima'])} | {d4_q_poset['strict_comparable_pairs']} | {d4_q_poset['covers']} |
| outward D4 arm S | {len(d4_s_poset['minima'])} | {d4_s_poset['strict_comparable_pairs']} | {d4_s_poset['covers']} |

Thus even the smallest leaf boundaries require a state-dependent migration;
they are not related by an inclusion-poset or closure-system isomorphism.

The D4 overlap gate is sharper.  A monotone Q-to-S bijection is impossible
because it would inject 3,339 strict source comparisons into only 2,916 target
comparisons.  A monotone S-to-Q bijection is also impossible: the certified
rank-five witness `{sorted(d4_witness)}` has no same-rank Q target whose lower
and upper comparability counts dominate it rank by rank.  Thus the three
overlapping D4 arm leaves cannot support a monotone rotation braid of the
lollipop kind.
"""
    args.out_md.write_text(markdown, encoding="utf-8")


if __name__ == "__main__":
    main()
