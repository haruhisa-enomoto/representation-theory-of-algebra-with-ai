#!/usr/bin/env python3
"""Exact Bruhat-subword model for the nonhereditary binomial D5 control.

For the unique five-simple, fifteen-indecomposable binomial presentation from
the fixed n=15 classification, this script reconstructs the Tits roots and
the quotient/submodule closure families.  It then exhausts the D5 Weyl group,
all compatible chambers, and all reduced expressions of the resulting
length-fifteen element.  It checks that precisely the Hom-compatible root
orders identify Q closure with leftmost subwords and S closure with rightmost
subwords.  This is a mechanism certificate, not a general theorem.
"""

from __future__ import annotations

from collections import deque
import functools
import hashlib
import itertools
import json
import os
from pathlib import Path

import numpy as np


ROOT = Path(
    os.environ.get("SUBCAT_RESEARCH_ROOT", Path(__file__).absolute().parents[2])
)
DATA_PATH = ROOT / "data/op-invariance/representation_directed_d5_bruhat_control.json"
RESULT_PATH = ROOT / "results/op-invariance/representation_directed_d5_bruhat_control.md"

ARROWS = [(0, 1), (2, 1), (3, 2), (3, 0), (4, 0)]
RELATION_ENDPOINTS = [(3, 1), (4, 1)]
TITS_MATRIX = np.array(
    [
        [2, -1, 0, -1, -1],
        [-1, 2, -1, 1, 1],
        [0, -1, 2, -1, 0],
        [-1, 1, -1, 2, 0],
        [-1, 1, 0, 0, 2],
    ],
    dtype=int,
)
EXPECTED_KEPT_PROFILE = [
    1, 5, 15, 33, 58, 86, 110, 123, 121, 105, 80, 53, 30, 14, 5, 1
]


def module_roots() -> list[tuple[int, ...]]:
    return sorted(
        vector
        for vector in itertools.product((0, 1), repeat=5)
        if vector != (0, 0, 0, 0, 0)
        and np.array(vector) @ TITS_MATRIX @ np.array(vector) == 2
    )


def detected_support(source: frozenset[int], target: frozenset[int]) -> frozenset[int]:
    """Union of the supports of images of all thin-module maps source -> target."""

    common = source & target
    forced_zero: set[int] = set()
    equalities: list[tuple[int, int]] = []
    for u, v in ARROWS:
        if u not in source or v not in target:
            continue
        left = u if u in common and v in target else None
        right = v if v in common and u in source else None
        if left is not None and right is not None:
            equalities.append((left, right))
        elif left is not None:
            forced_zero.add(left)
        elif right is not None:
            forced_zero.add(right)

    adjacency = {vertex: set() for vertex in common}
    for u, v in equalities:
        adjacency[u].add(v)
        adjacency[v].add(u)
    detected: set[int] = set()
    unseen = set(common)
    while unseen:
        seed = unseen.pop()
        component = {seed}
        stack = [seed]
        while stack:
            u = stack.pop()
            for v in adjacency[u] - component:
                component.add(v)
                unseen.discard(v)
                stack.append(v)
        if component.isdisjoint(forced_zero):
            detected.update(component)
    return frozenset(detected)


def hom_dimension(source: frozenset[int], target: frozenset[int]) -> int:
    common = source & target
    forced_zero: set[int] = set()
    equalities: list[tuple[int, int]] = []
    for u, v in ARROWS:
        if u not in source or v not in target:
            continue
        left = u if u in common and v in target else None
        right = v if v in common and u in source else None
        if left is not None and right is not None:
            equalities.append((left, right))
        elif left is not None:
            forced_zero.add(left)
        elif right is not None:
            forced_zero.add(right)
    adjacency = {vertex: set() for vertex in common}
    for u, v in equalities:
        adjacency[u].add(v)
        adjacency[v].add(u)
    dimension = 0
    unseen = set(common)
    while unseen:
        seed = unseen.pop()
        component = {seed}
        stack = [seed]
        while stack:
            u = stack.pop()
            for v in adjacency[u] - component:
                component.add(v)
                unseen.discard(v)
                stack.append(v)
        dimension += int(component.isdisjoint(forced_zero))
    return dimension


def closed_families(modules: list[frozenset[int]]) -> tuple[set[int], set[int]]:
    supports = [sum(1 << i for i in module) for module in modules]
    answer = []
    for quotient in (True, False):
        contribution = [[0] * 15 for _ in range(15)]
        for source in range(15):
            for target in range(15):
                detected = (
                    detected_support(modules[source], modules[target])
                    if quotient
                    else detected_support(modules[target], modules[source])
                )
                contribution[source][target] = sum(1 << i for i in detected)
        coverage = [[0] * 15 for _ in range(1 << 15)]
        closed: set[int] = set()
        for state in range(1 << 15):
            if state:
                bit = state & -state
                source = bit.bit_length() - 1
                previous = state ^ bit
                coverage[state] = [
                    coverage[previous][target] | contribution[source][target]
                    for target in range(15)
                ]
            if all(
                state >> target & 1 or coverage[state][target] != supports[target]
                for target in range(15)
            ):
                closed.add(state)
        answer.append(closed)
    return answer[0], answer[1]


def first_d5_basis() -> np.ndarray:
    roots = [
        np.array(vector, dtype=int)
        for vector in itertools.product((-1, 0, 1), repeat=5)
        if vector != (0, 0, 0, 0, 0)
        and np.array(vector) @ TITS_MATRIX @ np.array(vector) == 2
    ]
    pairing = lambda x, y: int(x @ TITS_MATRIX @ y)
    for a2 in roots:
        neighbors = [root for root in roots if pairing(a2, root) == -1]
        for a1, a3, a4 in itertools.permutations(neighbors, 3):
            if any((pairing(a1, a3), pairing(a1, a4), pairing(a3, a4))):
                continue
            for a0 in roots:
                if (
                    pairing(a0, a1) == -1
                    and pairing(a0, a2) == pairing(a0, a3) == pairing(a0, a4) == 0
                ):
                    basis = np.column_stack([a0, a1, a2, a3, a4])
                    if abs(round(np.linalg.det(basis))) == 1:
                        return basis
    raise AssertionError("no integral D5 root basis")


def d5_group():
    basis = first_d5_basis()
    cartan = basis.T @ TITS_MATRIX @ basis
    expected = np.array(
        [[2, -1, 0, 0, 0], [-1, 2, -1, 0, 0], [0, -1, 2, -1, -1],
         [0, 0, -1, 2, 0], [0, 0, -1, 0, 2]],
        dtype=int,
    )
    assert np.array_equal(cartan, expected)
    reflections = []
    for i in range(5):
        reflection = np.eye(5, dtype=int)
        reflection[i, :] -= cartan[:, i]
        reflections.append(reflection)
    identity = np.eye(5, dtype=int)
    identity_key = tuple(identity.flat)
    matrices = {identity_key: identity}
    words = {identity_key: ()}
    queue = deque([identity_key])
    while queue:
        key = queue.popleft()
        matrix = matrices[key]
        for i, reflection in enumerate(reflections):
            following = matrix @ reflection
            following_key = tuple(following.flat)
            if following_key not in matrices:
                matrices[following_key] = following
                words[following_key] = words[key] + (i,)
                queue.append(following_key)
    assert len(matrices) == 1920 and max(map(len, words.values())) == 20
    return basis, reflections, identity, matrices, words


def inversion_set(word, reflections, identity) -> frozenset[tuple[int, ...]]:
    prefix = identity
    roots = []
    for i in word:
        root = tuple(int(value) for value in prefix @ identity[:, i])
        assert all(value >= 0 for value in root)
        roots.append(root)
        prefix = prefix @ reflections[i]
    return frozenset(roots)


def greedy_families(word, module_order, reflections, identity, length):
    identity_key = tuple(identity.flat)
    left = {identity_key: ()}
    right = {identity_key: ()}
    for position, i in enumerate(word):
        for family, choose in ((left, min), (right, max)):
            for key, positions in list(family.items()):
                following = np.array(key).reshape(5, 5) @ reflections[i]
                following_key = tuple(following.flat)
                if length[following_key] != length[key] + 1:
                    continue
                candidate = positions + (position,)
                if following_key not in family:
                    family[following_key] = candidate
                else:
                    family[following_key] = choose(family[following_key], candidate)
    full = (1 << 15) - 1
    masks = []
    for family in (left, right):
        kept = set()
        for positions in family.values():
            deleted = sum(1 << module_order[position] for position in positions)
            kept.add(full ^ deleted)
        masks.append(kept)
    return masks[0], masks[1], left


def hom_linear_extensions(hom_edges: set[tuple[int, int]]) -> set[tuple[int, ...]]:
    predecessors = [
        sum(1 << source for source, target2 in hom_edges if target2 == target)
        for target in range(15)
    ]
    extensions: set[tuple[int, ...]] = set()

    def extend(state: int, order: tuple[int, ...]) -> None:
        if state == (1 << 15) - 1:
            extensions.add(order)
            return
        for target in range(15):
            if not (state >> target & 1) and not (predecessors[target] & ~state):
                extend(state | (1 << target), order + (target,))

    extend(0, ())
    return extensions


def analyze() -> dict:
    roots = module_roots()
    assert len(roots) == 15
    modules = [frozenset(i for i, entry in enumerate(root) if entry) for root in roots]
    q_closed, s_closed = closed_families(modules)
    assert len(q_closed) == len(s_closed) == 840
    q_profile = [sum(state.bit_count() == degree for state in q_closed) for degree in range(16)]
    s_profile = [sum(state.bit_count() == degree for state in s_closed) for degree in range(16)]
    assert q_profile == s_profile == EXPECTED_KEPT_PROFILE

    full_mask = (1 << 15) - 1
    q_coatoms = {i for i in range(15) if full_mask ^ (1 << i) in q_closed}
    s_coatoms = {i for i in range(15) if full_mask ^ (1 << i) in s_closed}
    hom_edges = {
        (source, target)
        for source in range(15)
        for target in range(15)
        if source != target and detected_support(modules[source], modules[target])
    }
    hom_extensions = hom_linear_extensions(hom_edges)
    assert len(hom_extensions) == 492

    base, reflections, identity, matrices, words = d5_group()
    length = {key: len(word) for key, word in words.items()}
    inversion_to_key = {
        inversion_set(word, reflections, identity): key for key, word in words.items()
    }
    module_root_set = frozenset(roots)
    root_index = {root: i for i, root in enumerate(roots)}
    candidates = []
    for group_element in matrices.values():
        chamber = base @ group_element
        inverse = np.rint(np.linalg.inv(chamber)).astype(int)
        module_coordinates = frozenset(
            tuple(int(value) for value in inverse @ np.array(root))
            for root in roots
        )
        if (
            all(all(value >= 0 for value in root) for root in module_coordinates)
            and module_coordinates in inversion_to_key
        ):
            candidates.append((chamber, inversion_to_key[module_coordinates]))
    assert len(candidates) == 2

    candidate_records = []
    full_hits = []
    for candidate_index, (chamber, target) in enumerate(candidates):
        @functools.lru_cache(None)
        def reduced_word_count(key):
            if length[key] == 0:
                return 1
            matrix = matrices[key]
            return sum(
                reduced_word_count(tuple((matrix @ reflections[i]).flat))
                for i in range(5)
                if length[tuple((matrix @ reflections[i]).flat)] == length[key] - 1
            )

        boundary_count = 0

        def walk(key, suffix):
            nonlocal boundary_count
            if length[key] == 0:
                word = tuple(reversed(suffix))
                prefix = identity
                module_order = []
                for i in word:
                    root = tuple(
                        int(value) for value in chamber @ (prefix @ identity[:, i])
                    )
                    if root not in root_index:
                        return
                    module_order.append(root_index[root])
                    prefix = prefix @ reflections[i]
                first = {
                    module_order[next(j for j, letter in enumerate(word) if letter == i)]
                    for i in set(word)
                }
                last = {
                    module_order[max(j for j, letter in enumerate(word) if letter == i)]
                    for i in set(word)
                }
                if first != q_coatoms or last != s_coatoms:
                    return
                boundary_count += 1
                left, right, interval = greedy_families(
                    word, tuple(module_order), reflections, identity, length
                )
                if left == q_closed and right == s_closed:
                    full_hits.append(
                        (candidate_index, chamber, word, tuple(module_order), interval)
                    )
                return
            matrix = matrices[key]
            for i in range(5):
                following_key = tuple((matrix @ reflections[i]).flat)
                if length[following_key] == length[key] - 1:
                    walk(following_key, suffix + (i,))

        walk(target, ())
        candidate_records.append(
            {
                "candidate": candidate_index,
                "length": length[target],
                "reduced_expressions": reduced_word_count(target),
                "projective_injective_boundary_adapted": boundary_count,
            }
        )

    assert [record["reduced_expressions"] for record in candidate_records] == [31376, 31376]
    assert [record["projective_injective_boundary_adapted"] for record in candidate_records] == [0, 582]
    assert len(full_hits) == 492
    hit_orders = {hit[3] for hit in full_hits}
    assert hit_orders == hom_extensions

    canonical = min(full_hits, key=lambda hit: (hit[2], hit[3]))
    candidate_index, chamber, word, module_order, interval = canonical
    assert candidate_index == 1
    position_roots = []
    prefix = identity
    for i in word:
        position_roots.append(
            tuple(int(value) for value in chamber @ (prefix @ identity[:, i]))
        )
        prefix = prefix @ reflections[i]
    assert frozenset(position_roots) == module_root_set
    assert tuple(root_index[root] for root in position_roots) == module_order

    deleted_profile = [
        sum(length[key] == degree for key in interval)
        for degree in range(16)
    ]
    assert deleted_profile == list(reversed(EXPECTED_KEPT_PROFILE))

    # The successful root order is intrinsic: it is Hom-compatible and convex.
    position = {module: i for i, module in enumerate(module_order)}
    assert all(position[source] < position[target] for source, target in hom_edges)
    convex_violations = []
    for i, source in enumerate(module_order):
        for target in module_order[i + 1:]:
            total = tuple(a + b for a, b in zip(roots[source], roots[target]))
            if total in root_index:
                middle = root_index[total]
                if not (i < position[middle] < position[target]):
                    convex_violations.append((source, middle, target))
    assert not convex_violations

    # On the forward part of this order, Hom is the Euler pairing.
    euler = np.eye(5, dtype=int)
    for source, target in ARROWS:
        euler[source, target] -= 1
    for source, target in RELATION_ENDPOINTS:
        euler[source, target] += 1
    assert np.array_equal(euler + euler.T, TITS_MATRIX)
    hom = np.array(
        [[hom_dimension(modules[i], modules[j]) for j in module_order] for i in module_order]
    )
    euler_pairing = np.array(
        [[np.array(roots[i]) @ euler @ np.array(roots[j]) for j in module_order] for i in module_order]
    )
    assert np.all(np.tril(hom, -1) == 0)
    assert all(hom[i, j] == euler_pairing[i, j] for i in range(15) for j in range(i, 15))

    # The actual AR mesh is the standard mesh attached to this reduced word.
    inverse_hom = np.rint(np.linalg.inv(hom)).astype(int)
    assert np.array_equal(hom @ inverse_hom, np.eye(15, dtype=int))
    word_mesh = np.eye(15, dtype=int)
    cartan = chamber.T @ TITS_MATRIX @ chamber
    for j, letter in enumerate(word):
        previous = max(
            (position for position in range(j) if word[position] == letter),
            default=None,
        )
        if previous is not None:
            word_mesh[previous, j] += 1
        left_wall = 0 if previous is None else previous + 1
        for adjacent in range(5):
            if cartan[letter, adjacent] != -1:
                continue
            occurrences = [
                position
                for position in range(left_wall, j)
                if word[position] == adjacent
            ]
            if occurrences:
                word_mesh[max(occurrences), j] -= 1
    assert np.array_equal(inverse_hom, word_mesh)

    hit_lines = [
        f"{candidate_index}:{','.join(str(i + 1) for i in hit_word)}:"
        f"{','.join(map(str, order))}"
        for candidate_index, _chamber, hit_word, order, _interval in full_hits
    ]
    hit_hash = hashlib.sha256("\n".join(sorted(hit_lines)).encode()).hexdigest()
    return {
        "presentation": {
            "arrows": ARROWS,
            "relations": ["(3->0->1)=(3->2->1)", "(4->0->1)=0"],
            "symmetrized_Tits_matrix": TITS_MATRIX.tolist(),
        },
        "module_roots": [list(root) for root in roots],
        "closed_family_sizes": {"Q": len(q_closed), "S": len(s_closed)},
        "kept_profile": EXPECTED_KEPT_PROFILE,
        "deleted_Bruhat_profile": deleted_profile,
        "Q_coatom_module_indices": sorted(q_coatoms),
        "S_coatom_module_indices": sorted(s_coatoms),
        "W_D5": {"order": len(matrices), "longest_length": max(length.values())},
        "inversion_set_chamber_candidates": candidate_records,
        "full_left_right_family_models": len(full_hits),
        "Hom_order_linear_extensions": len(hom_extensions),
        "full_models_equal_Hom_linear_extensions": hit_orders == hom_extensions,
        "full_model_sha256": hit_hash,
        "canonical_model": {
            "D5_simple_root_basis_in_original_coordinates": chamber.tolist(),
            "reduced_word_one_based": [i + 1 for i in word],
            "root_sequence_module_indices": list(module_order),
            "root_sequence_original_coordinates": [list(root) for root in position_roots],
            "Hom_compatible": True,
            "convex_root_order": True,
            "Q_is_complement_of_leftmost_subwords": True,
            "S_is_complement_of_rightmost_subwords": True,
            "upper_Hom_equals_Euler_pairing": True,
            "inverse_Hom_equals_Coxeter_word_mesh": True,
            "Coxeter_word_mesh_matrix": word_mesh.tolist(),
        },
    }


def write_result(case: dict) -> None:
    model = case["canonical_model"]
    RESULT_PATH.write_text(
        "\n".join(
            [
                "# D5 Bruhat-subword model for the binomial representation-directed control",
                "",
                "Date: `2026-07-17`",
                "",
                "Scope: exact Weyl-group, reduced-word, symbolic-Hom, and all-subset calculation on the fixed nonhereditary binomial five-simple fifteen-module control; mechanism discriminator, not census.",
                "",
                "Conventions: profiles use kept-set cardinality while Bruhat length uses deleted-set cardinality; leftmost/rightmost means the lexicographically first/last position tuple among reduced subwords for the same Weyl element; module indices use lexicographic order of the stored binary dimension vectors.",
                "",
                "Script: `experiments/op-invariance/representation_directed_d5_bruhat_control.py`",
                "",
                "Command: `SUBCAT_RESEARCH_ROOT=<local-path> bash tools/uv-run python experiments/op-invariance/representation_directed_d5_bruhat_control.py`.",
                "",
                "For the unique five-simple, fifteen-indecomposable binomial control, the fifteen nonnegative Tits roots form the inversion set of a length-15 element of `W(D5)` after an explicit integral root-basis change.",
                "",
                f"There are `{case['full_left_right_family_models']}` adapted reduced expressions. Their root orders are exactly the `{case['Hom_order_linear_extensions']}` linear extensions of the nonzero-Hom order.",
                "",
                "For every adapted expression, complements of leftmost reduced subwords are exactly all `840` quotient-closed subsets, and complements of rightmost reduced subwords are exactly all `840` submodule-closed subsets. Sliding an element from its leftmost to rightmost embedding is therefore an explicit cardinality-preserving bijection on this genuinely nonhereditary control.",
                "",
                f"A canonical working word is `{model['reduced_word_one_based']}`, with module-root order `{model['root_sequence_module_indices']}`. The deleted-set Bruhat profile is `{case['deleted_Bruhat_profile']}`, the reverse of the kept-set profile as required by the ORT grading convention.",
                "",
                "In this order the actual inverse Hom matrix is exactly the standard Coxeter-word mesh: each column is its current position plus the previous occurrence of the same letter, minus the last intervening occurrence of every adjacent letter.",
                "",
                "This is an exact finite mechanism certificate, not a proof for arbitrary representation-directed algebras.",
            ]
        )
        + "\n"
    )


def main() -> None:
    case = analyze()
    payload = {
        "date": "2026-07-17",
        "scope": "exact Weyl-group, reduced-word, symbolic-Hom, and all-subset calculation on the fixed nonhereditary binomial five-simple fifteen-module control; mechanism discriminator, not census",
        "conventions": {
            "profiles": "kept-set cardinality; Bruhat length is deleted-set cardinality",
            "leftmost_rightmost": "lexicographically first/last position tuple among reduced subwords for the same Weyl element",
            "module_index": "lexicographic order of the listed binary dimension vectors",
        },
        "case": case,
    }
    DATA_PATH.write_text(json.dumps(payload, indent=2) + "\n")
    write_result(case)


if __name__ == "__main__":
    main()
