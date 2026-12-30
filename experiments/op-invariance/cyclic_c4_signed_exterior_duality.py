"""Exact signed-exterior reversal certificate for the canonical C4 automaton.

The full exterior spaces have dimension binomial(125, k), so this verifier
first enumerates the finite transition semigroup.  A recurrent exterior
basis state is exactly a union of cycles of a nonempty semigroup element.
Only those recurrent states can occur in nontrivial diagonal SCC blocks.

Every such block is then paired with a reverse-transpose block by an
invertible signed Laurent transport.  Short-word character signatures at two
finite-field specializations are only a candidate index; each accepted pair
is certified by the exact Laurent transport equations and a nonzero
specialized determinant.

Full reproduction from repository root:

    uv run python experiments/op-invariance/cyclic_c4_signed_exterior_duality.py

Individual degrees can be checked with ``--degree K``.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict, deque
import importlib.util
from itertools import product
import json
from pathlib import Path

import numpy


ROOT = Path(__file__).resolve().parents[2]
BASE_SOURCE = (
    ROOT / "experiments/op-invariance/cyclic_signed_exterior_block_duality.py"
)
CERTIFICATE = (
    ROOT / "data/op-invariance/cyclic_c4_signed_exterior_duality.json"
)

SPEC = importlib.util.spec_from_file_location("signed_exterior_base", BASE_SOURCE)
BASE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(BASE)

RANK = 4
EDGES = ((0, 1), (1, 2), (2, 3), (3, 0))
SIGNATURE_SPECIALIZATIONS = ((101, 10007), (307, 10009))


def recurrent_masks(table):
    """Enumerate the semigroup and all nonempty unions of its cycles."""

    identity = tuple(range(len(table)))
    seen = {identity}
    queue = deque([identity])
    masks_by_degree = defaultdict(set)
    while queue:
        transformation = queue.popleft()
        for letter in range(RANK):
            target = tuple(
                -1
                if vertex < 0 or table[vertex][letter] is None
                else table[vertex][letter]
                for vertex in transformation
            )
            if target not in seen:
                seen.add(target)
                queue.append(target)
            cycles = BASE.transition_cycles(target)
            for chosen in product((0, 1), repeat=len(cycles)):
                if not any(chosen):
                    continue
                mask = 0
                for use, cycle in zip(chosen, cycles):
                    if use:
                        for vertex in cycle:
                            mask |= 1 << vertex
                masks_by_degree[mask.bit_count()].add(mask)
    return seen, masks_by_degree


def degree_action(table, masks):
    """Build the exterior action restricted to all recurrent masks."""

    masks = sorted(masks)
    index = {mask: position for position, mask in enumerate(masks)}
    degree = masks[0].bit_count()
    action = []
    for letter in range(RANK):
        entries = []
        for mask in masks:
            subset = [
                vertex for vertex in range(len(table)) if mask >> vertex & 1
            ]
            images = [table[vertex][letter] for vertex in subset]
            if any(target is None for target in images):
                entries.append((0, None, 0))
            elif len(set(images)) < degree:
                entries.append((1, None, 0))
            else:
                inversions = sum(
                    images[left] > images[right]
                    for left in range(degree)
                    for right in range(left + 1, degree)
                )
                target_mask = sum(1 << target for target in images)
                entries.append(
                    (
                        1,
                        index.get(target_mask),
                        -1 if inversions % 2 else 1,
                    )
                )
        action.append(entries)
    successors = [
        [
            target
            for letter in range(RANK)
            for _, target, _ in [action[letter][state]]
            if target is not None
        ]
        for state in range(len(masks))
    ]
    blocks = [
        block
        for block in BASE.tarjan_sccs(successors)
        if len(block) > 1
    ]
    blocks.sort(key=lambda block: (len(block), block))
    return action, blocks


def character_signature(block, action, words):
    """Return a fast two-specialization signature for candidate lookup."""

    position = {state: index for index, state in enumerate(block)}
    size = len(block)
    values = []
    for q_value, prime in SIGNATURE_SPECIALIZATIONS:
        family = []
        for letter in range(RANK):
            matrix = numpy.zeros((size, size), dtype=numpy.int64)
            for state in block:
                source = position[state]
                readable, target, sign = action[letter][state]
                if readable:
                    matrix[source, source] = 1
                if target in position:
                    matrix[position[target], source] = q_value * sign % prime
            family.append(matrix)
        products = {(): numpy.eye(size, dtype=numpy.int64)}
        for word in words:
            products[word] = (
                family[word[-1]] @ products[word[:-1]]
            ) % prime
            values.append(int(numpy.trace(products[word]) % prime))
    return tuple(values)


def analyze_degree(degree, masks, table):
    action, blocks = degree_action(table, masks)
    words = [
        word
        for length in range(1, 4)
        for word in product(range(RANK), repeat=length)
    ]
    word_index = {word: index for index, word in enumerate(words)}
    reverse_index = {
        word: word_index[tuple(reversed(word))] for word in words
    }
    signatures = {
        index: character_signature(block, action, words)
        for index, block in enumerate(blocks)
    }
    groups = defaultdict(list)
    for index, block in enumerate(blocks):
        groups[(len(block), signatures[index])].append(index)

    remaining = set(range(len(blocks)))
    self_dual = 0
    paired = 0
    values_per_specialization = len(words)
    while remaining:
        left = min(remaining)
        signature = signatures[left]
        reverse_signature = tuple(
            signature[offset + reverse_index[word]]
            for offset in (0, values_per_specialization)
            for word in words
        )
        candidates = groups.get((len(blocks[left]), reverse_signature), [])
        found = None
        for right in candidates:
            if right == left or right not in remaining:
                continue
            certificate = BASE.direct_certificate(
                blocks[left],
                blocks[right],
                action,
                RANK,
                20_000_033 * degree + 101 * left + right,
            )
            if certificate is not None:
                found = right
                break
        if found is None and left in candidates:
            certificate = BASE.direct_certificate(
                blocks[left],
                blocks[left],
                action,
                RANK,
                10_000_019 * degree + left,
            )
            if certificate is not None:
                found = left
        if found is None:
            raise AssertionError(
                f"unpaired recurrent block in degree {degree}: {left}"
            )
        remaining.remove(left)
        if found == left:
            self_dual += 1
        else:
            remaining.remove(found)
            paired += 1

    return {
        "recurrent_subsets": len(masks),
        "nontrivial_scc_sizes": {
            str(size): count
            for size, count in sorted(Counter(map(len, blocks)).items())
        },
        "self_dual_blocks": self_dual,
        "paired_block_pairs": paired,
    }


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--degree",
        type=int,
        action="append",
        help="verify only this exterior degree; repeat for several degrees",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    states, table = BASE.canonical_automaton(RANK, EDGES)
    semigroup, masks_by_degree = recurrent_masks(table)
    expected = json.loads(CERTIFICATE.read_text())
    requested = (
        sorted(set(args.degree))
        if args.degree
        else sorted(masks_by_degree)
    )
    if not requested or any(degree not in masks_by_degree for degree in requested):
        raise AssertionError(("invalid recurrent degree", requested))

    observed_degrees = {}
    for degree in requested:
        observed = analyze_degree(degree, masks_by_degree[degree], table)
        expected_degree = expected["degrees"][str(degree)]
        if observed != expected_degree:
            raise AssertionError((degree, observed, expected_degree))
        observed_degrees[str(degree)] = observed
        print(json.dumps({"verified_degree": degree, **observed}), flush=True)

    summary = {
        "automaton_states": len(states),
        "transition_semigroup_size": len(semigroup),
        "maximum_recurrent_points": max(masks_by_degree),
    }
    for key, value in summary.items():
        if value != expected[key]:
            raise AssertionError((key, value, expected[key]))
    print(
        json.dumps(
            {
                "verified": True,
                **summary,
                "degrees": observed_degrees,
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
