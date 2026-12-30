"""Stable-rank certificate for every recurrent pair of the K_n-e automaton."""

from __future__ import annotations

from itertools import combinations
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib/python"))

from subcat import cyclic_exterior_transport as BASE  # noqa: E402
from subcat import op_one_edge_automaton as SYMBOLIC  # noqa: E402


def main():
    rank = int(sys.argv[1]) if len(sys.argv) > 1 else 9
    formula_only = "--formula-only" in sys.argv
    finite_mode = "--finite" in sys.argv
    minimum_rank = 17 if formula_only else 4 if finite_mode else 9
    if rank < minimum_rank:
        raise ValueError(
            f"this certificate mode requires rank at least {minimum_rank}"
        )
    regular = list(range(2, rank))
    edges = tuple(
        edge for edge in combinations(range(rank), 2) if edge != (0, 1)
    )
    states, table = BASE.canonical_automaton(rank, edges)
    roots = SYMBOLIC.roots_from_vectors(rank)
    ordered_roots = [roots[vector] for vector in sorted(roots)]
    named_roots = SYMBOLIC.named_states(rank)
    named_indices = {}
    for index, automaton_state in enumerate(states):
        decoded = frozenset(
            ordered_roots[root] for root in automaton_state
        )
        if decoded in named_roots:
            named_indices[named_roots[decoded]] = index
    if len(named_indices) != len(named_roots):
        raise AssertionError("named recurrent-state list is incomplete")

    def state(name, *parameters):
        if name == "F4":
            a, b, c = parameters
            parameters = (*sorted((a, b)), c)
        elif name in ("F5", "F6"):
            parameters = tuple(sorted(parameters))
        elif name == "F8":
            p, a, b = parameters
            parameters = (p, *sorted((a, b)))
        return named_indices[(name, tuple(parameters))]

    expected = set()

    def pair(left, right):
        if left == right:
            raise AssertionError("recurrent pair collapsed")
        expected.add(tuple(sorted((left, right))))

    # The 22 C-families.
    for c in regular:
        pair(state("F3", c), state("F2", c))
        pair(state("F0", c), state("F1", c))
        for p in (0, 1):
            pair(state("F16", p, c), state("F3", c))
            pair(state("F16", p, c), state("F15", p, c))
            pair(state("F14", p, c), state("F15", p, c))
            pair(state("F14", p, c), state("F11", p, c))
            pair(state("F15", p, c), state("F13", p, c))
            pair(state("F11", p, c), state("F13", p, c))
            pair(state("F11", p, c), state("F12", p, c))
            pair(state("F7", c), state("F12", p, c))
            pair(state("F13", p, c), state("F10", p, c))
            pair(state("F12", p, c), state("F0", c))
            pair(state("F2", c), state("F10", p, c))
            pair(state("F10", p, c), state("F1", c))
        for a in regular:
            if a == c:
                continue
            pair(state("F17", a, c), state("F5", a, c))
            pair(state("F3", c), state("F9", a, c))
            pair(state("F7", c), state("F6", a, c))
            for p in (0, 1):
                pair(
                    state("F16", p, c),
                    state("F18", p, a, c),
                )
                pair(
                    state("F14", p, a),
                    state("F8", p, a, c),
                )
                pair(
                    state("F17", a, c),
                    state("F18", p, a, c),
                )
                pair(
                    state("F18", p, a, c),
                    state("F9", a, c),
                )
            for b in regular:
                if b in (a, c):
                    continue
                pair(
                    state("F17", a, c),
                    state("F4", a, b, c),
                )

    # Two opposite edges in every four-point D-fiber.
    fibers = []
    for c in regular:
        fibers.append(
            (
                state("F7", c),
                state("F12", 0, c),
                state("F12", 1, c),
                state("F0", c),
            )
        )
        fibers.append(
            (
                state("F2", c),
                state("F10", 0, c),
                state("F10", 1, c),
                state("F1", c),
            )
        )
        for p in (0, 1):
            fibers.append(
                (
                    state("F14", p, c),
                    state("F15", p, c),
                    state("F11", p, c),
                    state("F13", p, c),
                )
            )
        for a in regular:
            if a != c:
                fibers.append(
                    (
                        state("F17", a, c),
                        state("F18", 0, a, c),
                        state("F18", 1, a, c),
                        state("F9", a, c),
                    )
                )
    for fiber in fibers:
        pair(fiber[1], fiber[2])
        pair(fiber[0], fiber[3])

    # Three masks in every endpoint/ordered-pair triangle block.
    for p in (0, 1):
        for a in regular:
            for b in regular:
                if a == b:
                    continue
                pair(state("F18", p, a, b), state("F15", p, b))
                pair(state("F18", p, b, a), state("F5", a, b))
                pair(state("F15", p, a), state("F8", p, a, b))

    # Three masks in each of the two orientations of an ordinary triple.
    for a, b, c in combinations(regular, 3):
        oriented_blocks = (
            (
                (state("F4", a, b, c), state("F5", a, c)),
                (state("F4", a, c, b), state("F5", b, c)),
                (state("F5", a, b), state("F4", b, c, a)),
            ),
            (
                (state("F4", a, b, c), state("F5", b, c)),
                (state("F5", a, b), state("F4", a, c, b)),
                (state("F5", a, c), state("F4", b, c, a)),
            ),
        )
        for block in oriented_blocks:
            for left, right in block:
                pair(left, right)

    r = rank - 2
    d = r * (r + 3)
    c = r * (r - 1) * (r + 4) // 3
    expected_count = r * (r * r + 8 * r + 17) + 2 * d + 3 * c
    if len(expected) != expected_count:
        raise AssertionError(("pair count formula", len(expected), expected_count))

    if formula_only:
        adjacency = {vertex: set() for vertex in named_indices.values()}
        for left, right in expected:
            adjacency[left].add(right)
            adjacency[right].add(left)
        triangles = set()
        for left in adjacency:
            for middle in adjacency[left]:
                if middle <= left:
                    continue
                for right in adjacency[left] & adjacency[middle]:
                    if right > middle:
                        triangles.add((left, middle, right))
        fours = set()
        for triangle in triangles:
            common = set.intersection(
                *(adjacency[vertex] for vertex in triangle)
            )
            for fourth in common:
                if fourth > triangle[-1]:
                    fours.add((*triangle, fourth))
        fives = set()
        for four in fours:
            common = set.intersection(
                *(adjacency[vertex] for vertex in four)
            )
            for fifth in common:
                if fifth > four[-1]:
                    fives.add((*four, fifth))

        expected_triples = set()
        expected_fours = set()
        for fiber in fibers:
            expected_fours.add(tuple(sorted(fiber)))
            expected_triples.update(
                tuple(sorted(face)) for face in combinations(fiber, 3)
            )
        for p in (0, 1):
            for a in regular:
                for b in regular:
                    if a == b:
                        continue
                    block = (
                        (
                            state("F18", p, a, b),
                            state("F16", p, b),
                            state("F15", p, b),
                        ),
                        (
                            state("F18", p, b, a),
                            state("F5", a, b),
                            state("F17", b, a),
                        ),
                        (
                            state("F15", p, a),
                            state("F14", p, a),
                            state("F8", p, a, b),
                        ),
                    )
                    expected_triples.update(
                        tuple(sorted(face)) for face in block
                    )
        for a, b, c0 in combinations(regular, 3):
            blocks = (
                (
                    (
                        state("F4", a, b, c0),
                        state("F17", a, c0),
                        state("F5", a, c0),
                    ),
                    (
                        state("F4", a, c0, b),
                        state("F5", b, c0),
                        state("F17", c0, b),
                    ),
                    (
                        state("F5", a, b),
                        state("F17", b, a),
                        state("F4", b, c0, a),
                    ),
                ),
                (
                    (
                        state("F4", a, b, c0),
                        state("F17", b, c0),
                        state("F5", b, c0),
                    ),
                    (
                        state("F17", a, b),
                        state("F5", a, b),
                        state("F4", a, c0, b),
                    ),
                    (
                        state("F5", a, c0),
                        state("F4", b, c0, a),
                        state("F17", c0, a),
                    ),
                ),
            )
            for block in blocks:
                expected_triples.update(
                    tuple(sorted(face)) for face in block
                )

        extra_triples = set()
        extra_fours = set()
        for a in regular:
            for b in regular:
                if a == b:
                    continue
                extra_triples.add(
                    tuple(
                        sorted(
                            (
                                state("F5", a, b),
                                state("F18", 0, a, b),
                                state("F18", 1, a, b),
                            )
                        )
                    )
                )
                extra_fours.add(
                    tuple(
                        sorted(
                            (
                                state("F17", a, b),
                                state("F5", a, b),
                                state("F18", 0, a, b),
                                state("F18", 1, a, b),
                            )
                        )
                    )
                )
        if triangles != expected_triples | extra_triples:
            raise AssertionError(
                (
                    "triangle classification",
                    len(triangles - expected_triples - extra_triples),
                    len((expected_triples | extra_triples) - triangles),
                )
            )
        if fours != expected_fours | extra_fours:
            raise AssertionError(
                (
                    "four-clique classification",
                    len(fours - expected_fours - extra_fours),
                    len((expected_fours | extra_fours) - fours),
                )
            )
        if fives:
            raise AssertionError(("unexpected five-cliques", len(fives)))
        expected_triple_count = 4 * d + 3 * c
        if len(expected_triples) != expected_triple_count:
            raise AssertionError("recurrent triple count formula")
        if len(expected_fours) != d:
            raise AssertionError("recurrent four count formula")
        print(
            {
                "rank": rank,
                "ordinary_labels": r,
                "pair_graph_vertices": len(adjacency),
                "pair_graph_edges": len(expected),
                "triangles": len(triangles),
                "recurrent_triple_candidates": len(expected_triples),
                "exceptional_nonrecurrent_triangles": len(extra_triples),
                "four_cliques": len(fours),
                "recurrent_four_candidates": len(expected_fours),
                "exceptional_nonrecurrent_fours": len(extra_fours),
                "five_cliques": 0,
                "stable_support_bound": 15,
                "verified": True,
            },
            flush=True,
        )
        return

    recurrent_states = sorted(named_indices.values())
    all_pairs = list(combinations(recurrent_states, 2))
    pair_index = {pair_value: index for index, pair_value in enumerate(all_pairs)}
    successors = []
    for left, right in all_pairs:
        targets = []
        for letter in range(rank):
            left_target = table[left][letter]
            right_target = table[right][letter]
            if (
                left_target is None
                or right_target is None
                or left_target == right_target
            ):
                continue
            targets.append(
                pair_index[tuple(sorted((left_target, right_target)))]
            )
        successors.append(targets)
    recurrent_indices = set()
    nontrivial_components = 0
    for component in BASE.tarjan_sccs(successors):
        cyclic = len(component) > 1 or any(
            state_index in successors[state_index]
            for state_index in component
        )
        if cyclic:
            recurrent_indices.update(component)
            nontrivial_components += 1
    observed = {all_pairs[index] for index in recurrent_indices}
    if observed != expected:
        raise AssertionError(
            {
                "unexpected": len(observed - expected),
                "missing": len(expected - observed),
            }
        )
    print(
        {
            "rank": rank,
            "ordinary_labels": r,
            "automaton_recurrent_states": len(recurrent_states),
            "all_pairs": len(all_pairs),
            "cyclic_sccs": nontrivial_components,
            "recurrent_pairs": len(observed),
            "formula": expected_count,
            "stable_support_bound": 6,
            "fresh_label_available": r >= 7,
            "finite_mode": finite_mode,
            "verified": True,
        },
        flush=True,
    )


if __name__ == "__main__":
    main()
