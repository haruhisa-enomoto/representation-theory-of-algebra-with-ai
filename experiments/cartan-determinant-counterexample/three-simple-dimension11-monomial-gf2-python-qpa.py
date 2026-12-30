#!/usr/bin/env python3
"""Exhaust the dimension-11 monomial languages on the three-simple frontier."""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import sys
from collections import Counter, defaultdict, deque
from importlib.metadata import version
from pathlib import Path

import qpa

Word = tuple[int, ...]

EXPECTED_PAIR_COUNTS = (
    (4, 2),
    (2, 1),
    (1, 1),
    (1, 1),
    (2, 1),
    (0, 0),
    (2, 1),
    (1, 1),
    (1, 1),
    (2, 1),
    (2, 1),
    (1, 1),
    (1, 1),
)
EXPECTED_TOTALS = {
    "pair_patterns": 13,
    "realized_pair_patterns": 12,
    "raw_labeled_languages": 20,
    "safe_symmetry_orbits": 13,
    "qpa_realizations_checked": 20,
    "qpa_direct_cycles": 20,
    "qpa_opposite_cycles": 20,
}


def determinant(matrix: list[list[int]]) -> int:
    a, b, c = matrix[0]
    d, e, f = matrix[1]
    g, h, i = matrix[2]
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def directed_cycle(adjacency: list[set[int]]):
    state = [0] * len(adjacency)
    stack = []
    positions = {}

    def visit(vertex):
        state[vertex] = 1
        positions[vertex] = len(stack)
        stack.append(vertex)
        for target in sorted(adjacency[vertex]):
            if state[target] == 0:
                answer = visit(target)
                if answer is not None:
                    return answer
            elif state[target] == 1:
                return stack[positions[target] :] + [target]
        stack.pop()
        positions.pop(vertex)
        state[vertex] = 2
        return None

    for vertex in range(len(adjacency)):
        if state[vertex] == 0:
            answer = visit(vertex)
            if answer is not None:
                return answer
    return None


def access_path(parents, vertex):
    answer = []
    while True:
        answer.append(vertex)
        if parents[vertex] is None:
            return list(reversed(answer))
        vertex = parents[vertex]


def cycle_certificate(algebra, max_nodes=128, max_expansions=128):
    modules = []
    buckets = {}
    adjacency = []
    multiplicities = Counter()
    parents = []
    depths = []
    roots = []
    queue = deque()
    bound_reason = None

    def intern(module, parent, depth, root):
        nonlocal bound_reason
        dimension = tuple(module.dimension_vector)
        for index in buckets.get(dimension, []):
            if module.isomorphic_to(modules[index]):
                return index
        if len(modules) >= max_nodes:
            bound_reason = "max_nodes"
            return -1
        index = len(modules)
        modules.append(module)
        buckets.setdefault(dimension, []).append(index)
        adjacency.append(set())
        parents.append(parent)
        depths.append(depth)
        roots.append(root)
        queue.append(index)
        return index

    for simple_index, simple in enumerate(algebra.simple_modules()):
        if not simple.is_projective:
            assert intern(simple, None, 0, simple_index) >= 0

    cycle = None
    expansions = 0
    while queue and cycle is None and bound_reason is None:
        if expansions >= max_expansions:
            bound_reason = "max_expansions"
            break
        source = queue.popleft()
        expansions += 1
        syzygy = modules[source].first_syzygy()
        if syzygy.is_zero or syzygy.is_projective:
            continue
        parts = syzygy.decompose()
        assert all(part.is_indecomposable is True for part in parts)
        assert [
            sum(part.dimension_vector[index] for part in parts)
            for index in range(len(syzygy.dimension_vector))
        ] == list(syzygy.dimension_vector)
        for part in parts:
            if part.is_projective:
                continue
            target = intern(part, source, depths[source] + 1, roots[source])
            if target < 0:
                break
            adjacency[source].add(target)
            multiplicities[(source, target)] += 1
        if bound_reason is None:
            cycle = directed_cycle(adjacency)

    access = access_path(parents, cycle[0]) if cycle else None
    witness_pairs = []
    if cycle:
        for pair in [*zip(access, access[1:]), *zip(cycle, cycle[1:])]:
            if pair not in witness_pairs:
                witness_pairs.append(pair)
        rechecks = {}
        for source, target in witness_pairs:
            rechecks.setdefault(source, modules[source].first_syzygy())
            assert modules[target].is_direct_summand_of(rechecks[source])
    return {
        "status": "cycle_certified"
        if cycle
        else ("bound" if bound_reason else "exhausted_acyclic"),
        "bound_reason": bound_reason,
        "root_simple_index": roots[cycle[0]] if cycle else None,
        "access_path": access,
        "cycle": cycle,
        "cycle_length": len(cycle) - 1 if cycle else None,
        "witness_edges": [[s, t, multiplicities[(s, t)]] for s, t in witness_pairs],
        "witness_edges_reverified_as_direct_summands": cycle is not None,
        "node_dimensions": [
            [i, list(modules[i].dimension_vector)]
            for i in sorted({x for pair in witness_pairs for x in pair})
        ],
        "node_count": len(modules),
        "expansions": expansions,
        "maximum_depth": max(depths, default=0),
    }


def transpose(matrix):
    return [list(row) for row in zip(*matrix)]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def arrows_for(matrix):
    arrows = []
    for source in range(3):
        for target in range(3):
            for parallel_index in range(matrix[source][target]):
                arrows.append((source, target, parallel_index, f"a{len(arrows)}"))
    return arrows


def composable_words(arrows, length):
    answer = []
    for word in itertools.product(range(len(arrows)), repeat=length):
        if all(arrows[word[i]][1] == arrows[word[i + 1]][0] for i in range(length - 1)):
            answer.append(word)
    return tuple(answer)


def cartan_of_language(arrows, length_two, length_three):
    cartan = [[int(i == j) for j in range(3)] for i in range(3)]
    for word in [*((i,) for i in range(len(arrows))), *length_two, *length_three]:
        source = arrows[word[0]][0]
        target = arrows[word[-1]][1]
        cartan[target][source] += 1
    return cartan


def enumerate_languages(cartan, arrow_matrix):
    arrows = arrows_for(arrow_matrix)
    higher_budget = 11 - 3 - len(arrows)
    words_two = composable_words(arrows, 2)
    languages = []
    for count_two in range(higher_budget):
        count_three = higher_budget - count_two
        if count_three < 1:
            continue
        for chosen_two in itertools.combinations(words_two, count_two):
            chosen_two_set = set(chosen_two)
            allowed_three = tuple(
                word
                for word in composable_words(arrows, 3)
                if word[:2] in chosen_two_set and word[1:] in chosen_two_set
            )
            for chosen_three in itertools.combinations(allowed_three, count_three):
                if cartan_of_language(arrows, chosen_two, chosen_three) == cartan:
                    languages.append(
                        (tuple(sorted(chosen_two)), tuple(sorted(chosen_three)))
                    )
    assert len(languages) == len(set(languages))
    return arrows, tuple(languages)


def transformed_pair(cartan, arrow_matrix, old_to_new, opposite):
    new_cartan = [[0] * 3 for _ in range(3)]
    new_arrows = [[0] * 3 for _ in range(3)]
    for source in range(3):
        for target in range(3):
            if opposite:
                new_cartan[old_to_new[target]][old_to_new[source]] = cartan[source][
                    target
                ]
                new_arrows[old_to_new[target]][old_to_new[source]] = arrow_matrix[
                    source
                ][target]
            else:
                new_cartan[old_to_new[source]][old_to_new[target]] = cartan[source][
                    target
                ]
                new_arrows[old_to_new[source]][old_to_new[target]] = arrow_matrix[
                    source
                ][target]
    return new_cartan, new_arrows


def stabilizer_actions(cartan, arrow_matrix, arrows):
    by_endpoints = defaultdict(list)
    for index, (source, target, _parallel_index, _name) in enumerate(arrows):
        by_endpoints[(source, target)].append(index)

    actions = []
    for old_to_new in itertools.permutations(range(3)):
        for opposite in (False, True):
            if transformed_pair(cartan, arrow_matrix, old_to_new, opposite) != (
                cartan,
                arrow_matrix,
            ):
                continue
            group_choices = []
            old_groups = []
            for endpoints, old_indices in sorted(by_endpoints.items()):
                source, target = endpoints
                new_endpoints = (
                    (old_to_new[target], old_to_new[source])
                    if opposite
                    else (old_to_new[source], old_to_new[target])
                )
                targets = by_endpoints[new_endpoints]
                assert len(targets) == len(old_indices)
                old_groups.append(old_indices)
                group_choices.append(tuple(itertools.permutations(targets)))
            for choices in itertools.product(*group_choices):
                arrow_map = [-1] * len(arrows)
                for old_indices, targets in zip(old_groups, choices, strict=True):
                    for old_index, new_index in zip(old_indices, targets, strict=True):
                        arrow_map[old_index] = new_index
                assert min(arrow_map) >= 0
                actions.append((opposite, tuple(arrow_map)))
    actions = tuple(sorted(set(actions)))
    assert actions
    return actions


def transform_language(language, action):
    opposite, arrow_map = action

    def transform_word(word):
        ordered = reversed(word) if opposite else word
        return tuple(arrow_map[index] for index in ordered)

    return tuple(
        tuple(sorted(transform_word(word) for word in words)) for words in language
    )


def language_orbits(languages, actions):
    universe = set(languages)
    canonical = {}
    for language in languages:
        images = {transform_language(language, action) for action in actions}
        assert images <= universe
        canonical[language] = min(images)
    groups = defaultdict(list)
    for language in languages:
        groups[canonical[language]].append(language)
    return {key: tuple(sorted(value)) for key, value in sorted(groups.items())}


def minimal_tips(arrows, language):
    length_two, length_three = map(set, language)
    tips = set(composable_words(arrows, 2)) - length_two
    tips.update(
        word
        for word in composable_words(arrows, 3)
        if word[:2] in length_two
        and word[1:] in length_two
        and word not in length_three
    )
    tips.update(
        word
        for word in composable_words(arrows, 4)
        if word[:3] in length_three and word[1:] in length_three
    )
    return tuple(sorted(tips, key=lambda word: (len(word), word)))


def word_name(word, arrows):
    return "*".join(arrows[index][3] for index in word)


def qpa_certificate(cartan, arrows, language):
    vertices = ["v0", "v1", "v2"]
    qpa_arrows = [
        (f"v{source}", f"v{target}", name) for source, target, _k, name in arrows
    ]
    parent = qpa.PathAlgebra(qpa.Field.prime(2), qpa.Quiver(vertices, qpa_arrows))
    generators = {name: parent.generator(name) for _source, _target, name in qpa_arrows}

    def qpa_path(word):
        value = generators[arrows[word[0]][3]]
        for index in word[1:]:
            value = value * generators[arrows[index][3]]
        return value

    tips = minimal_tips(arrows, language)
    quotient = parent.quotient([qpa_path(word) for word in tips])
    reduced = quotient.groebner_basis.completely_reduced_basis()
    reduced_basis = reduced.as_list
    actual_tips = sorted(
        str(parent.tip_monomial_and_coefficient_of_vector([relation])[1])
        for relation in reduced_basis
    )
    expected_tips = sorted(word_name(word, arrows) for word in tips)
    expected_nontips = sorted(
        [
            *vertices,
            *(arrow[3] for arrow in arrows),
            *(word_name(word, arrows) for words in language for word in words),
        ]
    )
    actual_nontips = sorted(str(value) for value in reduced.nontips())
    dimension = quotient.dimension()
    dimension = int(dimension) if dimension is not None else None
    actual_cartan = qpa.QuiverAlgebra.from_quotient_algebra(quotient).cartan_matrix()
    assertions = {
        "dimension_11": dimension == 11,
        "admissible": quotient.is_admissible,
        "reduced_tips_exact": actual_tips == expected_tips,
        "nontips_exact": actual_nontips == expected_nontips,
        "cartan_exact_up_to_qpa_right_module_transpose": actual_cartan
        == transpose(cartan),
        "determinant_minus_one": determinant(actual_cartan) == -1,
    }
    assert all(assertions.values()), (
        assertions,
        actual_tips,
        expected_tips,
        actual_nontips,
        expected_nontips,
        actual_cartan,
        cartan,
    )
    direct = cycle_certificate(quotient)
    opposite = cycle_certificate(quotient.opposite())
    assert direct["status"] == "cycle_certified", direct
    assert opposite["status"] == "cycle_certified", opposite
    return {
        "relations": expected_tips,
        "dimension": dimension,
        "cartan_qpa_right_module_convention": actual_cartan,
        "assertions": assertions,
        "direct_cycle": direct,
        "opposite_cycle": opposite,
    }


def json_language(language, arrows):
    return {
        "length_two": [word_name(word, arrows) for word in language[0]],
        "length_three": [word_name(word, arrows) for word in language[1]],
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--frontier", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    frontier = json.loads(args.frontier.read_text())
    assert frontier["scope"]["dimensions"] == list(range(3, 12))
    strata = {row["dimension"]: row for row in frontier["strata"]}
    assert all(strata[dimension]["pair_orbits"] == 0 for dimension in range(3, 11))
    assert strata[11]["pair_orbits"] == 13

    totals = Counter()
    pair_rows = []
    for pair_index, pair in enumerate(strata[11]["rows"]):
        cartan = pair["cartan"]
        arrow_matrix = pair["arrow_multiplicities"]
        arrows, languages = enumerate_languages(cartan, arrow_matrix)
        actions = stabilizer_actions(cartan, arrow_matrix, arrows)
        orbits = language_orbits(languages, actions)
        orbit_indices = {
            language: index
            for index, members in enumerate(orbits.values())
            for language in members
        }
        totals["pair_patterns"] += 1
        totals["realized_pair_patterns"] += bool(languages)
        totals["raw_labeled_languages"] += len(languages)
        totals["safe_symmetry_orbits"] += len(orbits)
        realization_rows = []
        for realization_index, language in enumerate(languages):
            certificate = qpa_certificate(cartan, arrows, language)
            totals["qpa_realizations_checked"] += 1
            totals["qpa_direct_cycles"] += (
                certificate["direct_cycle"]["status"] == "cycle_certified"
            )
            totals["qpa_opposite_cycles"] += (
                certificate["opposite_cycle"]["status"] == "cycle_certified"
            )
            realization_rows.append(
                {
                    "realization_index": realization_index,
                    "safe_symmetry_orbit": orbit_indices[language],
                    "language": json_language(language, arrows),
                    "qpa": certificate,
                }
            )
        pair_rows.append(
            {
                "pair_index": pair_index,
                "cartan": cartan,
                "arrow_multiplicities": arrow_matrix,
                "arrows": [
                    {
                        "index": index,
                        "source": source,
                        "target": target,
                        "parallel_index": parallel,
                        "name": name,
                    }
                    for index, (source, target, parallel, name) in enumerate(arrows)
                ],
                "higher_path_budget": 11 - 3 - len(arrows),
                "raw_labeled_language_count": len(languages),
                "stabilizer_action_count": len(actions),
                "safe_symmetry_orbit_count": len(orbits),
                "safe_symmetry_orbit_sizes": [
                    len(members) for members in orbits.values()
                ],
                "realizations": realization_rows,
            }
        )

    assert dict(totals) == EXPECTED_TOTALS
    assert (
        tuple(
            (row["raw_labeled_language_count"], row["safe_symmetry_orbit_count"])
            for row in pair_rows
        )
        == EXPECTED_PAIR_COUNTS
    )

    script_path = Path(__file__).resolve()
    result = {
        "schema": "cartan-three-simple-dimension11-monomial-gf2-v1",
        "status": "verified-computationally",
        "engine": "qpa-rust Python binding",
        "engine_version": version("qpa-rust"),
        "field": "GF(2)",
        "module_side": "right modules for A and A^op",
        "path_product_convention": "left to right",
        "path_order": "QPA default",
        "scope": {
            "frontier_pair_orbits": 13,
            "coefficient_field": "GF(2); monomial presentations are field-independent",
            "module_side": "QPA right modules; quotient.opposite() checks the other side",
            "language": "finite factorial languages of normal paths realizing exactly dimension 11 and the specified Cartan and ordinary-quiver matrices",
            "safe_symmetries": "stabilizer of each representative pair under vertex relabeling, opposite, and arbitrary parallel-arrow permutations",
            "exhaustiveness_argument": [
                "There are 3 primitive idempotents and 4 or 5 arrows, leaving respectively 4 or 3 normal paths of length at least 2.",
                "A normal path of length at least 4 in a loopless quiver has at least two distinct length-2 subpaths, two distinct length-3 subpaths, and itself, requiring at least 5 higher normal paths.",
                "Hence every language has maximum normal-path length 3; J^3 nonzero requires at least one length-3 word, and factorial closure requires its two length-2 subwords.",
            ],
        },
        "reproduction": {
            "preflight_command": "uv run python tools/research_preflight.py --profile qpa",
            "command": (
                "uv run python experiments/cartan-determinant-counterexample/"
                "three-simple-dimension11-monomial-gf2-python-qpa.py "
                "--frontier data/cartan-determinant-counterexample/"
                "three-simple-low-dimension-frontier.json "
                "--output data/cartan-determinant-counterexample/"
                "three-simple-dimension11-monomial-gf2.json"
            ),
            "python": sys.version,
            "qpa_rust_python_package": version("qpa-rust"),
            "script_sha256": sha256(script_path),
            "frontier_sha256": sha256(args.frontier),
        },
        "totals": dict(sorted(totals.items())),
        "pair_rows": pair_rows,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result["totals"], sort_keys=True))
    print(
        json.dumps(
            [
                {
                    "pair_index": row["pair_index"],
                    "raw": row["raw_labeled_language_count"],
                    "orbits": row["safe_symmetry_orbit_count"],
                    "stabilizer": row["stabilizer_action_count"],
                }
                for row in pair_rows
            ]
        )
    )


if __name__ == "__main__":
    main()
