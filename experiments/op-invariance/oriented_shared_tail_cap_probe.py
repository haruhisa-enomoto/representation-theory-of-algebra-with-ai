"""Exact ORT probe for orientation changes on a shared double-fork tail.

The two hereditary lines

    H--5--y_1--...--y_s        and        H--4

share H=x_r--...--x_1--2->v->w.  At w the boundary arrows are
4->w->5 and their composite is zero.  The script contracts pairs of ORT
line states which agree on every interval of H, retaining the exact states
on C_+=(v,w,5,y_1,...,y_s) and C_-=(v,w,4).  This is the normalized cap
tensor used when the remaining two maximal strings are glued on the left.

It checks finite orientation-independence of that entire tensor and records
an A3 source-zigzag counterexample to composing the same-Weyl-label terminal
wash pointwise across the shared tail.

Run from the repository root:

    bash tools/uv-run python \
      experiments/op-invariance/oriented_shared_tail_cap_probe.py
"""

from __future__ import annotations

import hashlib
import json
import sys
from collections import defaultdict
from functools import cache
from itertools import permutations, product
from pathlib import Path

sys.path.insert(0, "lib/python")

from subcat.ort_linear_a import ort_slots, sink_first_order, sorting_positions


ROOT = Path(__file__).resolve().parents[2]
EXPECTED = ROOT / "data/op-invariance/oriented_shared_tail_cap_probe.json"

CONVENTIONS = (
    "Finite-dimensional right modules; quotient closure means Fac(add C), "
    "including quotients of arbitrary finite direct sums; grading is "
    "q^{|C|}. ORT calculations are over an algebraically closed field. "
    "A path word is read from the far tail toward the fork, with R meaning "
    "an arrow in the displayed vertex order."
)


def canon(path):
    path = tuple(path)
    return min(path, tuple(reversed(path)))


@cache
def interval_keys(vertices):
    return frozenset(
        canon(vertices[left:right])
        for left in range(len(vertices))
        for right in range(left + 1, len(vertices) + 1)
    )


@cache
def closed_codes(size, orientation):
    order = sink_first_order(size, orientation)
    slots = ort_slots(size, order)
    result = []
    for permutation in permutations(range(1, size + 2)):
        fired = sorting_positions(permutation, order)
        result.append(
            frozenset(root for position, root in slots.items() if position not in fired)
        )
    if len(result) != len(set(result)):
        raise AssertionError("ORT labels did not give distinct line states")
    return tuple(result)


def line_family(vertices, orientation):
    return tuple(
        frozenset(canon(vertices[left - 1 : right]) for left, right in code)
        for code in closed_codes(len(vertices), orientation)
    )


def restrict(state, vertices):
    return state & interval_keys(tuple(vertices))


def poly_add(left, right):
    size = max(len(left), len(right))
    answer = tuple(
        (left[index] if index < len(left) else 0)
        + (right[index] if index < len(right) else 0)
        for index in range(size)
    )
    while answer and answer[-1] == 0:
        answer = answer[:-1]
    return answer


def poly_shift(poly, amount):
    return (0,) * amount + poly


def cap_specs(incoming, outgoing, word):
    tail = tuple(f"x{index}" for index in range(incoming, 0, -1)) + (
        "2",
        "v",
        "w",
    )
    positive = ("v", "w", "5") + tuple(
        f"y{index}" for index in range(1, outgoing + 1)
    )
    negative = ("v", "w", "4")
    lines = (
        (tail + positive[2:], word + "RR" + "R" * (outgoing + 1)),
        (tail + negative[2:], word + "RRL"),
    )
    return tail, positive, negative, lines


def cap_tensor(incoming, outgoing, word):
    tail, positive, negative, lines = cap_specs(incoming, outgoing, word)
    groups = []
    for vertices, orientation in lines:
        grouped = defaultdict(list)
        for state in line_family(vertices, orientation):
            grouped[restrict(state, tail)].append(state)
        groups.append(grouped)

    answer = defaultdict(tuple)
    compatible_pairs = 0
    for common_state in groups[0]:
        for first, second in product(groups[0][common_state], groups[1][common_state]):
            exposed_first = restrict(first, positive)
            exposed_second = restrict(second, negative)
            exposed_union = exposed_first | exposed_second
            key = (exposed_first, exposed_second)
            answer[key] = poly_add(
                answer[key],
                poly_shift((1,), len((first | second) - exposed_union)),
            )
            compatible_pairs += 1
    return dict(answer), compatible_pairs


def state_json(state):
    return [list(module) for module in sorted(state)]


def tensor_digest(tensor):
    rows = []
    for (first, second), polynomial in tensor.items():
        rows.append([state_json(first), state_json(second), list(polynomial)])
    rows.sort(key=lambda row: json.dumps(row[:2], separators=(",", ":")))
    payload = json.dumps(rows, separators=(",", ":"), sort_keys=True).encode()
    return hashlib.sha256(payload).hexdigest()


def all_words(length):
    return ("".join(letters) for letters in product("LR", repeat=length))


def verify_tensor_case(incoming, outgoing):
    tensors = {}
    pair_counts = {}
    for word in all_words(incoming):
        tensor, pair_count = cap_tensor(incoming, outgoing, word)
        tensors[word] = tensor
        pair_counts[word] = pair_count

    reference_word = "R" * incoming
    reference = tensors[reference_word]
    if any(tensor != reference for tensor in tensors.values()):
        raise AssertionError(
            f"the cap tensor changed orientation at (r,s)=({incoming},{outgoing})"
        )
    if len(set(pair_counts.values())) != 1:
        raise AssertionError("the number of compatible cap categories changed")

    fixed_attachment_words = [word for word in tensors if word.endswith("R")]
    return {
        "incoming_tail_length_r": incoming,
        "outgoing_arm_length_s": outgoing,
        "orientations_checked": len(tensors),
        "fixed_attachment_orientations_checked": len(fixed_attachment_words),
        "boundary_state_pairs": len(reference),
        "compatible_cap_categories": pair_counts[reference_word],
        "tensor_sha256": tensor_digest(reference),
        "all_full_orientation_tensors_equal": True,
        "all_fixed_attachment_tensors_equal": True,
    }


def state_at_label(vertices, orientation, label):
    labels = list(permutations(range(1, len(vertices) + 2)))
    return line_family(vertices, orientation)[labels.index(tuple(label))]


def verify_wash_counterexample():
    incoming = 2
    outgoing = 0
    old_word = "RR"
    new_word = "LR"
    tail, positive, negative, old_lines = cap_specs(incoming, outgoing, old_word)
    _, _, _, new_lines = cap_specs(incoming, outgoing, new_word)

    labels = (
        (3, 4, 1, 2, 5, 6, 7),
        (3, 2, 1, 4, 5, 6, 7),
    )
    old_states = []
    new_states = []
    exposed = (positive, negative)
    for index in range(2):
        old_states.append(state_at_label(*old_lines[index], labels[index]))
        new_states.append(state_at_label(*new_lines[index], labels[index]))

    old_common = [restrict(state, tail) for state in old_states]
    new_common = [restrict(state, tail) for state in new_states]
    if old_common[0] != old_common[1]:
        raise AssertionError("the displayed old line states were not compatible")
    if new_common[0] == new_common[1]:
        raise AssertionError("the displayed wash counterexample disappeared")
    exposed_preserved = all(
        restrict(old_states[index], exposed[index])
        == restrict(new_states[index], exposed[index])
        for index in range(2)
    )
    if not exposed_preserved:
        raise AssertionError("same-label terminal wash did not preserve the exposed state")
    if any(len(old_states[index]) != len(new_states[index]) for index in range(2)):
        raise AssertionError("same-label wash did not preserve the ORT rank")

    first_only = new_common[0] - new_common[1]
    second_only = new_common[1] - new_common[0]
    if first_only != {canon(("x2",))} or second_only:
        raise AssertionError("unexpected common-state discrepancy in the A3 killer")

    return {
        "old_tail_orientation": "RR (x2->x1->2)",
        "new_tail_orientation": "LR (x2<-x1->2, the A3 source zigzag)",
        "line_labels": [list(label) for label in labels],
        "old_common_state": state_json(old_common[0]),
        "new_common_state_line_0": state_json(new_common[0]),
        "new_common_state_line_1": state_json(new_common[1]),
        "new_common_symmetric_difference": state_json(
            new_common[0] ^ new_common[1]
        ),
        "same_label_preserves_each_exposed_state": True,
        "same_label_preserves_each_rank": True,
        "same_label_does_not_preserve_shared_stem_compatibility": True,
    }


def local_operator_diagnostic():
    small = list(permutations(range(3)))

    def diagonal_step(pair, index):
        descents = (
            pair[0][index] > pair[0][index + 1],
            pair[1][index] > pair[1][index + 1],
        )
        if descents[0] != descents[1]:
            return None
        output = [list(pair[0]), list(pair[1])]
        if descents[0]:
            for side in (0, 1):
                output[side][index], output[side][index + 1] = (
                    output[side][index + 1],
                    output[side][index],
                )
        return (tuple(output[0]), tuple(output[1])), int(not descents[0])

    def single_step(pair, index):
        output = [list(pair[0]), list(pair[1])]
        descent = output[0][index] > output[0][index + 1]
        if descent:
            output[0][index], output[0][index + 1] = (
                output[0][index + 1],
                output[0][index],
            )
        return (tuple(output[0]), tuple(output[1])), int(not descent)

    def apply_word(pair, word):
        kept = 0
        for kind, index in word:
            result = (
                diagonal_step(pair, index)
                if kind == "D"
                else single_step(pair, index)
            )
            if result is None:
                return None
            pair, bit = result
            kept += bit
        return pair, kept

    diagonal_words = (
        (("D", 0), ("D", 1), ("D", 0)),
        (("D", 1), ("D", 0), ("D", 1)),
    )
    diagonal_failures = sum(
        apply_word(pair, diagonal_words[0]) != apply_word(pair, diagonal_words[1])
        for pair in product(small, repeat=2)
    )

    mixed_words = (
        (("D", 0), ("A", 1), ("D", 0)),
        (("A", 1), ("D", 0), ("A", 1)),
    )
    mixed_failures = sum(
        apply_word(pair, mixed_words[0]) != apply_word(pair, mixed_words[1])
        for pair in product(small, repeat=2)
    )
    if diagonal_failures != 0 or mixed_failures != 6:
        raise AssertionError("unexpected doubled 0-Hecke local diagnostic")
    return {
        "relative_input_pairs": 36,
        "pure_diagonal_121_212_failures": diagonal_failures,
        "naive_mixed_DAD_ADA_failures": mixed_failures,
        "interpretation": (
            "The equal-common-bit doubled braid is exact, but it is not a "
            "congruence through the first branch-specific comparator. A proof "
            "of the cap identity needs a larger aggregate/Gram addition law."
        ),
    }


def report():
    cases = [verify_tensor_case(*case) for case in ((2, 0), (3, 0), (2, 1))]
    return {
        "schema": "op_invariance_oriented_shared_tail_cap_probe_v1",
        "date": "2026-07-13",
        "command": (
            "bash tools/uv-run python experiments/op-invariance/"
            "oriented_shared_tail_cap_probe.py"
        ),
        "conventions": CONVENTIONS,
        "cap_tensor_definition": (
            "For exposed quotient states E_+ on (v,w,5,y_1,...,y_s) and "
            "E_- on (v,w,4), sum q^{|C_+ union C_-|-|E_+ union E_-|} "
            "over pairs of hereditary-line ORT states restricting to E_+,E_- "
            "and agreeing on every interval of the common stem "
            "H=(x_r,...,x_1,2,v,w)."
        ),
        "finite_tensor_checks": cases,
        "pointwise_terminal_wash_counterexample": verify_wash_counterexample(),
        "local_doubled_0_hecke_diagnostic": local_operator_diagnostic(),
        "status": (
            "The exact aggregate cap tensor is orientation-independent on the "
            "displayed finite scope. This is verified-computationally, not an "
            "all-length theorem. The same-label pointwise composition is refuted."
        ),
    }


def main():
    actual = report()
    if not EXPECTED.exists():
        print(json.dumps(actual, indent=2))
        raise SystemExit(f"missing checked certificate: {EXPECTED}")
    expected = json.loads(EXPECTED.read_text(encoding="utf-8"))
    if actual != expected:
        raise AssertionError("recomputed report differs from checked certificate")
    print(f"conventions: {actual['conventions']}")
    print(f"verified schema: {actual['schema']}")
    for case in actual["finite_tensor_checks"]:
        print(
            "cap (r,s)=({incoming_tail_length_r},{outgoing_arm_length_s}): "
            "{orientations_checked} orientations, {boundary_state_pairs} "
            "boundary pairs, hash {tensor_sha256}".format(**case)
        )
    print("same-label wash compatibility: REFUTED by the stored A3 zigzag")
    print(f"matched {EXPECTED}")


if __name__ == "__main__":
    main()
