"""Exact ORT/Weyl audit of the three outward-D4 arm-hit predicates.

This targeted certificate reads the already certified D4 Horn rules, rebuilds
the 192 quotient- and submodule-closed families, identifies both with W(D4)
using the exact leftmost-word convention of Oppermann--Reiten--Thomas, and
checks the Bruhat-interval proof of the inversion pairing.

It is not a Coxeter-group or algebra census.
"""
from __future__ import annotations

import hashlib
import json
from collections import defaultdict, deque
from datetime import datetime
from itertools import permutations
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
INPUT_JSON = ROOT / "data/op-invariance/leaf_boundary_rotation_probe.json"
OUT_JSON = ROOT / "data/op-invariance/d4_ort_weyl_boundary_probe.json"
OUT_MD = ROOT / "results/op-invariance/d4_ort_weyl_boundary_probe.md"

N_MODULES = 12
CENTRE = 0
ARMS = (1, 2, 3)

# Modules use the deterministic numbering of leaf_boundary_rotation_probe.
MODULES = {
    0: "(1,1,1,1)",
    1: "S1=(0,1,0,0)",
    2: "S2=(0,0,1,0)",
    3: "S3=(0,0,0,1)",
    4: "S0=(1,0,0,0)",
    5: "(1,1,0,0)",
    6: "(1,0,1,0)",
    7: "(1,0,0,1)",
    8: "(2,1,1,1)",
    9: "(1,0,1,1)",
    10: "(1,1,0,1)",
    11: "(1,1,1,0)",
}

ACTIVE_MODULES = {
    1: frozenset({0, 5, 8, 10, 11}),
    2: frozenset({0, 6, 8, 9, 11}),
    3: frozenset({0, 7, 8, 9, 10}),
}

# ORT order for the outward star: the three outer projectives first, then the
# centre.  The rows are the P, tau^-P, tau^-2P layers.
Q_C_ORDER = (1, 2, 3, 0)
Q_SLOT_MODULES = (1, 2, 3, 0, 9, 10, 11, 8, 5, 6, 7, 4)

# On the opposite star take the literal inverse word.  After dualizing back,
# both the letters and root/module slots are the reverse of the Q sequence.
S_C_ORDER = (0, 3, 2, 1)
S_SLOT_MODULES = tuple(reversed(Q_SLOT_MODULES))


def close(seed: frozenset[int], rules: list[tuple[list[int], int]]) -> frozenset[int]:
    state = set(seed)
    changed = True
    while changed:
        changed = False
        for premise, target in rules:
            if target not in state and set(premise) <= state:
                state.add(target)
                changed = True
    return frozenset(state)


def closed_family(rules: list[tuple[list[int], int]]) -> set[frozenset[int]]:
    bottom = close(frozenset(), rules)
    family = {bottom}
    queue = deque([bottom])
    while queue:
        state = queue.popleft()
        for module in range(N_MODULES):
            extension = close(state | {module}, rules)
            if extension not in family:
                family.add(extension)
                queue.append(extension)
    return family


# Even signed permutations.  The generators have D4 diagram with central s0:
# s0 swaps positions 2,3; s1 is the signed swap of positions 1,2; s2 is the
# ordinary swap of positions 1,2; s3 swaps positions 3,4.
SignedPermutation = tuple[int, int, int, int]
IDENTITY: SignedPermutation = (1, 2, 3, 4)


def right_multiply_simple(w: SignedPermutation, simple: int) -> SignedPermutation:
    if simple == 0:
        return (w[0], w[2], w[1], w[3])
    if simple == 1:
        return (-w[1], -w[0], w[2], w[3])
    if simple == 2:
        return (w[1], w[0], w[2], w[3])
    if simple == 3:
        return (w[0], w[1], w[3], w[2])
    raise ValueError(simple)


def build_weyl_group() -> tuple[
    dict[SignedPermutation, int], dict[SignedPermutation, tuple[int, ...]]
]:
    length = {IDENTITY: 0}
    reduced_word = {IDENTITY: ()}
    queue = deque([IDENTITY])
    while queue:
        w = queue.popleft()
        for simple in range(4):
            target = right_multiply_simple(w, simple)
            if target not in length:
                length[target] = length[w] + 1
                reduced_word[target] = reduced_word[w] + (simple,)
                queue.append(target)
    if len(length) != 192 or max(length.values()) != 12:
        raise AssertionError("signed-permutation model is not W(D4)")
    return length, reduced_word


LENGTH, REDUCED_WORD = build_weyl_group()
SIMPLE = {
    simple: right_multiply_simple(IDENTITY, simple) for simple in range(4)
}


def multiply(x: SignedPermutation, y: SignedPermutation) -> SignedPermutation:
    for simple in REDUCED_WORD[y]:
        x = right_multiply_simple(x, simple)
    return x


def from_word(word: tuple[int, ...] | list[int]) -> SignedPermutation:
    value = IDENTITY
    for simple in word:
        value = right_multiply_simple(value, simple)
    return value


def inverse(w: SignedPermutation) -> SignedPermutation:
    return from_word(tuple(reversed(REDUCED_WORD[w])))


W0 = next(w for w, length in LENGTH.items() if length == 12)
if W0 != (-1, -2, -3, -4):
    raise AssertionError("unexpected D4 longest element")


def left_multiply_simple(simple: int, w: SignedPermutation) -> SignedPermutation:
    return multiply(SIMPLE[simple], w)


def sorting_positions(w: SignedPermutation, c_order: tuple[int, ...]) -> frozenset[int]:
    """Positions of the ORT leftmost reduced subword in c^infinity."""
    current = w
    selected: set[int] = set()
    position = 0
    while LENGTH[current]:
        changed = False
        for simple in c_order:
            candidate = left_multiply_simple(simple, current)
            if LENGTH[candidate] < LENGTH[current]:
                current = candidate
                selected.add(position)
                changed = True
            position += 1
        if not changed:
            raise RuntimeError("c-sorting scan stalled")
    if selected and max(selected) >= N_MODULES:
        raise AssertionError("D4 sorting word escaped c^3")
    return frozenset(selected)


def state_from_w(
    w: SignedPermutation,
    c_order: tuple[int, ...],
    slot_modules: tuple[int, ...],
) -> frozenset[int]:
    missing_positions = sorting_positions(w, c_order)
    missing_modules = {slot_modules[position] for position in missing_positions}
    if len(missing_modules) != LENGTH[w]:
        raise AssertionError("ORT slots repeated a module")
    return frozenset(set(range(N_MODULES)) - missing_modules)


def bruhat_lower(y: SignedPermutation) -> set[SignedPermutation]:
    """Subword criterion applied to one fixed reduced expression of y."""
    lower = {IDENTITY}
    for simple in REDUCED_WORD[y]:
        lower |= {right_multiply_simple(x, simple) for x in tuple(lower)}
    return lower


BRUHAT_LOWER = {w: bruhat_lower(w) for w in LENGTH}


def bruhat_le(x: SignedPermutation, y: SignedPermutation) -> bool:
    return x in BRUHAT_LOWER[y]


def hit_bits(state: frozenset[int]) -> tuple[bool, bool, bool]:
    return tuple(bool(state & ACTIVE_MODULES[arm]) for arm in ARMS)


def rank_profile(states: list[frozenset[int]]) -> list[int]:
    return [sum(len(state) == rank for state in states) for rank in range(13)]


def bit_string(bits: tuple[bool, bool, bool]) -> str:
    return "".join("1" if bit else "0" for bit in bits)


def diagram_automorphism(
    w: SignedPermutation, arm_permutation: tuple[int, int, int]
) -> SignedPermutation:
    image = {0: 0, **dict(zip(ARMS, arm_permutation, strict=True))}
    return from_word(tuple(image[simple] for simple in REDUCED_WORD[w]))


def main() -> None:
    input_bytes = INPUT_JSON.read_bytes()
    source = json.loads(input_bytes)
    d4 = source["D4_out_arm_a"]
    q_rules = [(premise, target) for premise, target in d4["Q_rules"]]
    s_rules = [(premise, target) for premise, target in d4["S_rules"]]
    q_family = closed_family(q_rules)
    s_family = closed_family(s_rules)
    if len(q_family) != 192 or len(s_family) != 192:
        raise AssertionError("D4 Horn family no longer has Weyl-group size")

    if from_word(Q_C_ORDER * 3) != W0 or from_word(S_C_ORDER * 3) != W0:
        raise AssertionError("the displayed c^3 words are not w0")
    if from_word(S_C_ORDER) != inverse(from_word(Q_C_ORDER)):
        raise AssertionError("opposite Coxeter word is not c^{-1}")

    q_state = {
        w: state_from_w(w, Q_C_ORDER, Q_SLOT_MODULES) for w in LENGTH
    }
    s_state = {
        w: state_from_w(w, S_C_ORDER, S_SLOT_MODULES) for w in LENGTH
    }
    if set(q_state.values()) != q_family:
        raise AssertionError("Q Horn family does not equal the ORT family")
    if set(s_state.values()) != s_family:
        raise AssertionError("S Horn family does not equal dual-op ORT family")
    for w in LENGTH:
        if len(q_state[w]) != 12 - LENGTH[w]:
            raise AssertionError("Q rank convention regressed")
        if len(s_state[w]) != 12 - LENGTH[w]:
            raise AssertionError("S rank convention regressed")

    q_bits = {w: hit_bits(q_state[w]) for w in LENGTH}
    s_bits = {w: hit_bits(s_state[w]) for w in LENGTH}

    arm_records = {}
    q_thresholds: dict[int, SignedPermutation] = {}
    common_interval_profile = None
    for arm in ARMS:
        active = ACTIVE_MODULES[arm]
        q_positions = frozenset(
            position
            for position, module in enumerate(Q_SLOT_MODULES)
            if module in active
        )
        s_positions = frozenset(
            position
            for position, module in enumerate(S_SLOT_MODULES)
            if module in active
        )
        if s_positions != frozenset(11 - position for position in q_positions):
            raise AssertionError("opposite active slots are not reversed")

        q_word = tuple(Q_C_ORDER[position % 4] for position in sorted(q_positions))
        s_word = tuple(S_C_ORDER[position % 4] for position in sorted(s_positions))
        u = from_word(q_word)
        v = from_word(s_word)
        q_thresholds[arm] = u
        if LENGTH[u] != 5 or LENGTH[v] != 5 or v != inverse(u):
            raise AssertionError("arm threshold words are not inverse length-five elements")

        q_no_hit = {w for w in LENGTH if not q_bits[w][arm - 1]}
        s_no_hit = {w for w in LENGTH if not s_bits[w][arm - 1]}
        q_interval = {w for w in LENGTH if bruhat_le(u, w)}
        s_interval = {w for w in LENGTH if bruhat_le(v, w)}
        if q_no_hit != q_interval or s_no_hit != s_interval:
            raise AssertionError("arm no-hit predicate is not the claimed Bruhat interval")

        interval_profile = [
            sum(LENGTH[w] - 5 == degree for w in q_interval) for degree in range(8)
        ]
        if interval_profile != [1, 4, 8, 11, 11, 8, 4, 1]:
            raise AssertionError("arm interval polynomial regressed")
        if common_interval_profile is None:
            common_interval_profile = interval_profile
        elif common_interval_profile != interval_profile:
            raise AssertionError("triality failed on interval profiles")

        arm_records[str(arm)] = {
            "active_modules": sorted(active),
            "Q_active_sorting_positions": sorted(q_positions),
            "Q_threshold_word": list(q_word),
            "Q_threshold_signed_permutation": list(u),
            "S_active_sorting_positions": sorted(s_positions),
            "S_threshold_word": list(s_word),
            "S_threshold_signed_permutation": list(v),
            "thresholds_are_inverse": True,
            "no_hit_count_each_side": len(q_no_hit),
            "upper_Bruhat_interval_profile_from_threshold": interval_profile,
            "Q_no_hit_equals_upper_Bruhat_interval": True,
            "S_no_hit_equals_inverse_upper_Bruhat_interval": True,
        }

    displayed_lower_word = (1, 2, 3, 0, 2, 3, 0)
    displayed_lower_element = from_word(displayed_lower_word)
    if LENGTH[displayed_lower_element] != 7:
        raise AssertionError("displayed w0*u1 word is not reduced")
    if displayed_lower_element != multiply(W0, q_thresholds[1]):
        raise AssertionError("displayed lower interval is not w0*u1")
    displayed_lower_profile = [
        sum(LENGTH[x] == degree for x in BRUHAT_LOWER[displayed_lower_element])
        for degree in range(8)
    ]
    if displayed_lower_profile != common_interval_profile:
        raise AssertionError("displayed lower Bruhat recurrence regressed")

    if any(LENGTH[inverse(w)] != LENGTH[w] for w in LENGTH):
        raise AssertionError("inversion failed to preserve Coxeter length")
    inversion_failures = [
        w for w in LENGTH if q_bits[w] != s_bits[inverse(w)]
    ]
    if inversion_failures:
        raise AssertionError(("inversion lost an arm-hit bit", inversion_failures[0]))

    # Triality makes the one-arm Bruhat calculation simultaneous.  It also
    # shows that composing inversion with a nontrivial arm permutation merely
    # permutes, rather than fixes, the labelled hit vector.
    triality_records = {}
    for arm_permutation in permutations(ARMS):
        transformed = {
            w: diagram_automorphism(w, arm_permutation) for w in LENGTH
        }
        if len(set(transformed.values())) != 192:
            raise AssertionError("diagram automorphism is not bijective")
        if any(LENGTH[transformed[w]] != LENGTH[w] for w in LENGTH):
            raise AssertionError("diagram automorphism changed length")
        for w in LENGTH:
            for old_arm, new_arm in zip(ARMS, arm_permutation, strict=True):
                if q_bits[transformed[w]][new_arm - 1] != q_bits[w][old_arm - 1]:
                    raise AssertionError("Q triality failed on hit bits")
                if s_bits[transformed[w]][new_arm - 1] != s_bits[w][old_arm - 1]:
                    raise AssertionError("S triality failed on hit bits")
        exact_failures = sum(
            q_bits[w] != s_bits[transformed[inverse(w)]] for w in LENGTH
        )
        triality_records["".join(map(str, arm_permutation))] = {
            "labelled_hit_failures_after_inversion": exact_failures,
            "preserves_hits_up_to_this_arm_permutation": True,
        }

    identity_bad = sorted(
        (w for w in LENGTH if q_bits[w] != s_bits[w]),
        key=lambda w: (LENGTH[w], REDUCED_WORD[w], w),
    )
    if len(identity_bad) != 80 or LENGTH[identity_bad[0]] != 5:
        raise AssertionError("identity-map obstruction regressed")
    identity_witness = identity_bad[0]

    if any(multiply(multiply(W0, w), W0) != w for w in LENGTH):
        raise AssertionError("w0 should be central in D4")

    simple_conjugation = {}
    for simple in range(4):
        conjugated = {
            w: multiply(multiply(SIMPLE[simple], w), SIMPLE[simple]) for w in LENGTH
        }
        simple_conjugation[str(simple)] = {
            "length_failures": sum(LENGTH[conjugated[w]] != LENGTH[w] for w in LENGTH),
            "hit_failures": sum(q_bits[w] != s_bits[conjugated[w]] for w in LENGTH),
        }
    if any(row["length_failures"] != 88 for row in simple_conjugation.values()):
        raise AssertionError("simple-conjugation length obstruction regressed")

    pattern_profiles_q: dict[str, list[int]] = {}
    pattern_profiles_s: dict[str, list[int]] = {}
    for pattern in sorted(set(q_bits.values())):
        label = bit_string(pattern)
        pattern_profiles_q[label] = rank_profile(
            [q_state[w] for w in LENGTH if q_bits[w] == pattern]
        )
        pattern_profiles_s[label] = rank_profile(
            [s_state[w] for w in LENGTH if s_bits[w] == pattern]
        )
    if pattern_profiles_q != pattern_profiles_s:
        raise AssertionError("three-bit refined rank profiles differ")

    now = datetime.now().astimezone().isoformat(timespec="seconds")
    command = (
        "bash tools/uv-run python "
        "experiments/op-invariance/d4_ort_weyl_boundary_probe.py"
    )
    payload = {
        "date": now,
        "command": command,
        "scope": (
            "exact outward hereditary D4 ORT/Weyl reconstruction from the "
            "certified Horn rules; no family census"
        ),
        "field_scope": "split hereditary D4; Horn and Weyl calculation is field-independent",
        "module_convention": "right modules",
        "ORT_rank_convention": "closed-set size = 12 - Coxeter length on both missing-set sides",
        "input_artifact": str(INPUT_JSON.relative_to(ROOT)),
        "input_sha256": hashlib.sha256(input_bytes).hexdigest(),
        "modules": {str(key): value for key, value in MODULES.items()},
        "W_D4": {
            "order": len(LENGTH),
            "longest_length": LENGTH[W0],
            "w0_signed_permutation": list(W0),
            "w0_is_central": True,
        },
        "ORT_coordinates": {
            "Q_c_word": list(Q_C_ORDER),
            "Q_cubed_slot_modules": list(Q_SLOT_MODULES),
            "S_c_inverse_word": list(S_C_ORDER),
            "S_c_inverse_cubed_slot_modules": list(S_SLOT_MODULES),
            "S_slots_are_literal_reverse_of_Q_slots": True,
            "Q_family_matches_Horn_family": True,
            "S_family_matches_Horn_family": True,
        },
        "arm_predicates": arm_records,
        "arm_interval_count_control": {
            "w0_u1_reduced_word": list(displayed_lower_word),
            "lower_Bruhat_interval_profile": displayed_lower_profile,
            "factorization": "(1+t)^3 (1+t^2) (1+t+t^2)",
        },
        "canonical_pairing": {
            "missing_set_coordinates": "Q_w maps to S_(w^{-1})",
            "direct_subclosed_coordinates": "Q_w maps to C(Pi/I_(w w0))",
            "length_failures": 0,
            "three_bit_hit_failures": 0,
            "statewise_equal_images": sum(
                q_state[w] == s_state[inverse(w)] for w in LENGTH
            ),
            "three_bit_rank_profiles": pattern_profiles_q,
        },
        "other_canonical_maps": {
            "identity_hit_failures": len(identity_bad),
            "minimal_identity_failure": {
                "length": LENGTH[identity_witness],
                "reduced_word": list(REDUCED_WORD[identity_witness]),
                "signed_permutation": list(identity_witness),
                "Q_state": sorted(q_state[identity_witness]),
                "Q_hit_bits": list(q_bits[identity_witness]),
                "S_state": sorted(s_state[identity_witness]),
                "S_hit_bits": list(s_bits[identity_witness]),
            },
            "w0_conjugation": "identity because w0=-1 is central; same 80 hit failures",
            "w0_left_or_right_multiplication_in_missing_coordinates": (
                "reverses length: ell(w0*w)=12-ell(w), so it is not rank-preserving"
            ),
            "simple_conjugation": simple_conjugation,
            "triality_after_inversion": triality_records,
        },
        "braid_verdict": (
            "Inversion intertwines left simple multiplication on Q coordinates "
            "with right simple multiplication on S coordinates, so Coxeter "
            "relations hold ambiently; simple moves change length and hit bits, "
            "so they do not act within the rank-and-three-bit refined boundary."
        ),
    }

    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    OUT_MD.write_text(
        f"""# Outward D4 ORT/Weyl boundary pairing

Date: `{now}`

Command: `{command}`

Scope: exact outward hereditary `D4`, reconstructed from the certified Horn
rules in `{INPUT_JSON.relative_to(ROOT)}`.  Right-module convention.  On both
sides the ORT label is the missing-set label, so
`closed-set size = 12 - ell(w)`.

Let `0` be the central node and `1,2,3` the arms.  The outward ORT Coxeter
word and its opposite are

`c_Q=s1 s2 s3 s0`,  `c_S=c_Q^-1=s0 s3 s2 s1`.

The module slots in `c_Q^3` are

`[1,2,3,0 | 9,10,11,8 | 5,6,7,4]`;

the `c_S^3` slots are their literal reverse.

For arm `r`, let `u_r` be the ordered product of the five `c_Q^3` positions
whose modules are active on that arrow.  The calculation gives

| arm | active Q positions | `u_r` | active S positions | S threshold |
|---:|---|---|---|---|
| 1 | `3,5,6,7,8` | `s0 s2 s3 s0 s1` | `3,4,5,6,8` | `u_1^-1` |
| 2 | `3,4,6,7,9` | `s0 s1 s3 s0 s2` | `2,4,5,7,8` | `u_2^-1` |
| 3 | `3,4,5,7,10` | `s0 s1 s2 s0 s3` | `1,4,6,7,8` | `u_3^-1` |

Each threshold has length five.  Exactly:

`arm r is not hit by Q_w  iff  u_r <=_Bruhat w`,

`arm r is not hit by S_y  iff  u_r^-1 <=_Bruhat y`.

Every interval has 48 elements and relative-length profile
`[1,4,8,11,11,8,4,1]`, the `A3 disjoint-union A1` Poincare profile.

Since inversion preserves Coxeter length and Bruhat order, the canonical map

`Q_w -> S_(w^-1)`

preserves rank and the complete labelled three-bit arm-hit vector on all 192
Weyl elements.  It therefore preserves every exact Boolean hit pattern,
including the all-three-arms-hit locus.

In ORT's direct subclosed coordinate `x -> C(Pi/I_x)`, the same target is
`x=w w0`.  This uses direct-side size `ell(x)`; multiplication by `w0` must
not be mistaken for a rank-preserving map when both sides use missing-set
coordinates.

Controls: identity fails the hit vector on 80 of 192 elements, and
`w0`-conjugation is identity because `w0=-1` is central.  Conjugation by any
simple reflection changes length on 88 elements.  The successful inversion
pairing is global and necessarily nonmonotone; it is not a composition of
three leaf rotations.

Inversion intertwines left multiplication on Q labels with right
multiplication on S labels: `(s_i w)^-1=w^-1 s_i`.  Thus Coxeter braid
relations survive on the ambient 192 labels, but the generators change rank
and can change arm-hit bits, so they do not act on the rank-and-hit refined
boundary itself.
""",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
