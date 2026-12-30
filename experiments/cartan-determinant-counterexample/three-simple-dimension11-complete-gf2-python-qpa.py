#!/usr/bin/env python3
"""Close every dimension-11 three-simple coefficient cell over GF(2)."""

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
AnfMonomial = frozenset[int]
Anf = frozenset[AnfMonomial]

EXPECTED_LANGUAGE_COUNTS = (4, 2, 3, 1, 6, 0, 2, 3, 2, 2, 2, 1, 1)
EXPECTED_TOTALS = {
    "pair_patterns": 13,
    "realized_pair_patterns": 12,
    "fixed_label_cells": 29,
    "cubic_normal_cells": 20,
    "pure_quadratic_cells": 9,
    "ambient_gf2_points": 71,
    "fixed_tip_dimension_11_points": 62,
    "changed_tip_dimension_10_points": 9,
    "path_length_homogeneous_points": 46,
    "inhomogeneous_points": 16,
    "direct_cycle_points": 16,
    "opposite_cycle_points": 16,
}


def determinant(matrix):
    a, b, c = matrix[0]
    d, e, f = matrix[1]
    g, h, i = matrix[2]
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def transpose(matrix):
    return [list(row) for row in zip(*matrix)]


def arrows_for(matrix):
    arrows = []
    for source in range(3):
        for target in range(3):
            for parallel_index in range(matrix[source][target]):
                arrows.append((source, target, parallel_index, f"a{len(arrows)}"))
    return tuple(arrows)


def composable_words(arrows, length):
    answer = [()]
    for _ in range(length):
        answer = [
            (*prefix, arrow)
            for prefix in answer
            for arrow in range(len(arrows))
            if not prefix or arrows[prefix[-1]][1] == arrows[arrow][0]
        ]
    return tuple(answer)


def endpoints(arrows, word):
    return arrows[word[0]][0], arrows[word[-1]][1]


def higher_subpaths(word):
    return frozenset(
        word[start:stop]
        for start in range(len(word))
        for stop in range(start + 2, len(word) + 1)
    )


def cartan_of_language(arrows, length_two, length_three):
    cartan = [[int(i == j) for j in range(3)] for i in range(3)]
    for word in [*((i,) for i in range(len(arrows))), *length_two, *length_three]:
        source, target = endpoints(arrows, word)
        cartan[target][source] += 1
    return cartan


def enumerate_languages(cartan, arrow_matrix):
    arrows = arrows_for(arrow_matrix)
    higher_budget = 11 - 3 - len(arrows)
    # A factorial language containing a length-four word contains every
    # contiguous subword of length at least two.  In these loopless quivers
    # that closure always has at least five distinct higher paths, while the
    # prescribed Cartan matrices leave only three or four higher-path slots.
    # This also excludes all longer normal words.
    for word in composable_words(arrows, 4):
        assert len(higher_subpaths(word)) >= 5
        assert len(higher_subpaths(word)) > higher_budget
    words_two = composable_words(arrows, 2)
    languages = []
    for count_two in range(higher_budget + 1):
        count_three = higher_budget - count_two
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


def minimal_tips(arrows, normal):
    maximum_normal_length = max(map(len, normal))
    tips = set()
    for length in range(2, maximum_normal_length + 2):
        for word in composable_words(arrows, length):
            if word in normal:
                continue
            if all(
                word[:cut] in normal and word[cut:] in normal
                for cut in range(1, length)
            ):
                tips.add(word)
    return tuple(sorted(tips, key=lambda word: (len(word), word)))


def tail_coordinates(arrows, normal, tips):
    coordinates = []
    for tip in tips:
        tails = sorted(
            (
                word
                for word in normal
                if len(word) >= 2
                and endpoints(arrows, word) == endpoints(arrows, tip)
                and (len(word), word) < (len(tip), tip)
            ),
            key=lambda word: (len(word), word),
        )
        coordinates.extend((tip, tail) for tail in tails)
    return tuple(coordinates)


def word_name(word, arrows):
    return "*".join(arrows[index][3] for index in word)


def anf_add(left: Anf, right: Anf) -> Anf:
    return left.symmetric_difference(right)


def anf_mul(left: Anf, right: Anf) -> Anf:
    answer: set[AnfMonomial] = set()
    for a in left:
        for b in right:
            product = a | b
            if product in answer:
                answer.remove(product)
            else:
                answer.add(product)
    return frozenset(answer)


def anf_variable(index: int) -> Anf:
    return frozenset({frozenset({index})})


def anf_evaluate(poly: Anf, values) -> int:
    return sum(all(values[index] for index in term) for term in poly) % 2


def anf_name(poly: Anf) -> str:
    if not poly:
        return "0"
    return "+".join(
        "1" if not term else "*".join(f"x{index}" for index in sorted(term))
        for term in sorted(poly, key=lambda term: (len(term), tuple(sorted(term))))
    )


def find_reduction(word, tips):
    candidates = []
    for tip in tips:
        for position in range(len(word) - len(tip) + 1):
            if word[position : position + len(tip)] == tip:
                candidates.append((position, tip))
    return min(candidates, default=None, key=lambda item: (item[0], len(item[1]), item[1]))


def reduce_symbolic(polynomial, tips, tails):
    polynomial = dict(polynomial)
    while True:
        reducible = [word for word in polynomial if find_reduction(word, tips)]
        if not reducible:
            return polynomial
        word = max(reducible, key=lambda value: (len(value), value))
        coefficient = polynomial.pop(word)
        position, tip = find_reduction(word, tips)
        prefix = word[:position]
        suffix = word[position + len(tip) :]
        for tail, variable in tails[tip]:
            replacement = prefix + tail + suffix
            value = anf_mul(coefficient, anf_variable(variable))
            value = anf_add(polynomial.get(replacement, frozenset()), value)
            if value:
                polynomial[replacement] = value
            else:
                polynomial.pop(replacement, None)


def proper_overlaps(left, right):
    for length in range(1, min(len(left), len(right))):
        if left[-length:] == right[:length]:
            yield length


def overlap_equations(tips, coordinates):
    tails = {tip: [] for tip in tips}
    for variable, (tip, tail) in enumerate(coordinates):
        tails[tip].append((tail, variable))
    equations = set()
    for left in tips:
        for right in tips:
            for overlap_length in proper_overlaps(left, right):
                prefix = left[:-overlap_length]
                suffix = right[overlap_length:]
                composition = {}
                for tail, variable in tails[left]:
                    word = tail + suffix
                    composition[word] = anf_add(
                        composition.get(word, frozenset()), anf_variable(variable)
                    )
                for tail, variable in tails[right]:
                    word = prefix + tail
                    composition[word] = anf_add(
                        composition.get(word, frozenset()), anf_variable(variable)
                    )
                remainder = reduce_symbolic(
                    {word: value for word, value in composition.items() if value},
                    tips,
                    tails,
                )
                equations.update(remainder.values())
    equations.discard(frozenset())
    return tuple(sorted(equations, key=anf_name))


def path_element(generators, word):
    answer = generators[word[0]]
    for arrow in word[1:]:
        answer = answer * generators[arrow]
    return answer


def build_quotient(arrows, tips, coordinates, values):
    vertices = ["v0", "v1", "v2"]
    specifications = [
        (f"v{source}", f"v{target}", name)
        for source, target, _parallel, name in arrows
    ]
    parent = qpa.PathAlgebra(
        qpa.Field.prime(2), qpa.Quiver(vertices, specifications)
    )
    generators = tuple(parent.generator(name) for *_rest, name in arrows)
    tails = {tip: [] for tip in tips}
    for coefficient, (tip, tail) in zip(values, coordinates, strict=True):
        if coefficient:
            tails[tip].append(tail)
    relations = []
    for tip in tips:
        relation = path_element(generators, tip)
        for tail in tails[tip]:
            relation = relation + path_element(generators, tail)
        relations.append(relation)
    return parent, parent.quotient(relations)


def reduced_data(parent, quotient):
    reduced = quotient.groebner_basis.completely_reduced_basis()
    relations = reduced.as_list
    return {
        "basis": reduced,
        "tips": {
            str(parent.tip_monomial_and_coefficient_of_vector([relation])[1])
            for relation in relations
        },
        "nontips": {str(path) for path in reduced.nontips()},
        "path_length_homogeneous": all(
            len({int(path.length) for path, _coefficient in relation.terms}) <= 1
            for relation in relations
        ),
    }


def directed_cycle(adjacency):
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


def cycle_certificate(algebra, max_nodes, max_expansions):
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
            [index, list(modules[index].dimension_vector)]
            for index in sorted({vertex for pair in witness_pairs for vertex in pair})
        ],
        "node_count": len(modules),
        "expansions": expansions,
        "maximum_depth": max(depths, default=0),
    }


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--frontier", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--max-nodes", type=int, default=128)
    parser.add_argument("--max-expansions", type=int, default=128)
    args = parser.parse_args()

    frontier = json.loads(args.frontier.read_text())
    pair_rows = next(
        row for row in frontier["strata"] if row["dimension"] == 11
    )["rows"]
    assert len(pair_rows) == 13

    totals = Counter(pair_patterns=len(pair_rows))
    coordinate_distribution = Counter()
    pair_counters = defaultdict(Counter)
    cells = []
    inhomogeneous_points = []
    changed_tip_points = []
    language_counts = []

    for pair_index, pair in enumerate(pair_rows):
        arrows, languages = enumerate_languages(
            pair["cartan"], pair["arrow_multiplicities"]
        )
        language_counts.append(len(languages))
        totals["realized_pair_patterns"] += bool(languages)
        pair_counters[pair_index]["cells"] = len(languages)
        arrow_normal = frozenset((index,) for index in range(len(arrows)))
        for realization_index, (length_two, length_three) in enumerate(languages):
            normal = arrow_normal | frozenset((*length_two, *length_three))
            tips = minimal_tips(arrows, normal)
            coordinates = tail_coordinates(arrows, normal, tips)
            equations = overlap_equations(tips, coordinates)
            cell_kind = "cubic_normal" if length_three else "pure_quadratic"
            totals["fixed_label_cells"] += 1
            totals[f"{cell_kind}_cells"] += 1
            coordinate_distribution[len(coordinates)] += 1
            cell_counter = Counter()
            accepted_values = []
            for values in itertools.product((0, 1), repeat=len(coordinates)):
                totals["ambient_gf2_points"] += 1
                pair_counters[pair_index]["ambient_gf2_points"] += 1
                cell_counter["ambient_gf2_points"] += 1
                parent, quotient = build_quotient(arrows, tips, coordinates, values)
                reduced = reduced_data(parent, quotient)
                expected_tips = {word_name(tip, arrows) for tip in tips}
                expected_nontips = {
                    "v0",
                    "v1",
                    "v2",
                    *(arrow[3] for arrow in arrows),
                    *(word_name(word, arrows) for word in (*length_two, *length_three)),
                }
                fixed_tip = (
                    reduced["tips"] == expected_tips
                    and reduced["nontips"] == expected_nontips
                )
                equations_zero = all(
                    anf_evaluate(equation, values) == 0 for equation in equations
                )
                assert fixed_tip == equations_zero
                dimension = int(quotient.dimension())
                assert quotient.is_admissible
                actual_cartan = qpa.QuiverAlgebra.from_quotient_algebra(
                    quotient
                ).cartan_matrix()
                if not fixed_tip:
                    assert dimension == 10
                    totals["changed_tip_dimension_10_points"] += 1
                    pair_counters[pair_index]["changed_tip_dimension_10_points"] += 1
                    cell_counter["changed_tip_dimension_10_points"] += 1
                    changed_tip_points.append(
                        {
                            "pair_index": pair_index,
                            "realization_index": realization_index,
                            "values": list(values),
                            "dimension": dimension,
                        }
                    )
                    continue

                assert dimension == 11
                assert actual_cartan == transpose(pair["cartan"])
                assert determinant(actual_cartan) == -1
                totals["fixed_tip_dimension_11_points"] += 1
                pair_counters[pair_index]["fixed_tip_dimension_11_points"] += 1
                cell_counter["fixed_tip_dimension_11_points"] += 1
                accepted_values.append(list(values))
                if reduced["path_length_homogeneous"]:
                    totals["path_length_homogeneous_points"] += 1
                    pair_counters[pair_index]["path_length_homogeneous_points"] += 1
                    cell_counter["path_length_homogeneous_points"] += 1
                    continue

                assert not length_three
                inhomogeneous_coordinates = [
                    index
                    for index, (tip, tail) in enumerate(coordinates)
                    if len(tip) != len(tail)
                ]
                assert len(inhomogeneous_coordinates) == 1
                assert values[inhomogeneous_coordinates[0]] == 1
                totals["inhomogeneous_points"] += 1
                pair_counters[pair_index]["inhomogeneous_points"] += 1
                cell_counter["inhomogeneous_points"] += 1
                direct = cycle_certificate(
                    quotient, args.max_nodes, args.max_expansions
                )
                opposite = cycle_certificate(
                    quotient.opposite(), args.max_nodes, args.max_expansions
                )
                assert direct["status"] == "cycle_certified"
                assert opposite["status"] == "cycle_certified"
                totals["direct_cycle_points"] += 1
                totals["opposite_cycle_points"] += 1
                inhomogeneous_points.append(
                    {
                        "pair_index": pair_index,
                        "realization_index": realization_index,
                        "values": list(values),
                        "inhomogeneous_coordinate_index": inhomogeneous_coordinates[0],
                        "direct_cycle": direct,
                        "opposite_cycle": opposite,
                    }
                )

            cells.append(
                {
                    "pair_index": pair_index,
                    "realization_index": realization_index,
                    "kind": cell_kind,
                    "normal_higher_paths": [
                        word_name(word, arrows) for word in (*length_two, *length_three)
                    ],
                    "minimal_tips": [word_name(tip, arrows) for tip in tips],
                    "tail_coordinates": [
                        {
                            "tip": word_name(tip, arrows),
                            "tail": word_name(tail, arrows),
                        }
                        for tip, tail in coordinates
                    ],
                    "coordinate_count": len(coordinates),
                    "overlap_equations_gf2": [anf_name(value) for value in equations],
                    "accepted_values": accepted_values,
                    "counts": dict(cell_counter),
                }
            )

    assert tuple(language_counts) == EXPECTED_LANGUAGE_COUNTS
    assert dict(totals) == EXPECTED_TOTALS, (dict(totals), EXPECTED_TOTALS)
    script_path = Path(__file__).resolve()
    output = {
        "schema": "cartan-three-simple-dimension11-complete-gf2-v1",
        "status": "verified-computationally",
        "engine": "qpa-rust Python binding",
        "engine_version": version("qpa-rust"),
        "field": "GF(2)",
        "module_side": "QPA right modules for A and A^op",
        "path_product_convention": "left to right",
        "path_order": "QPA default length-left-lexicographic order",
        "scope": {
            "pair_patterns": 13,
            "dimension": 11,
            "split_basic_simples": 3,
            "cartan_determinant": -1,
            "language_exhaustiveness": (
                "All factorial normal-path languages with the prescribed Cartan "
                "and arrow matrices; both cubic-normal and pure-quadratic languages. "
                "A length-four normal word would force at least five distinct normal "
                "subpaths of length at least two, but every pair pattern has only "
                "three or four higher-path slots, so no longer words can occur."
            ),
            "cell_definition": (
                "One monic completely reduced relation per minimal tip; tails are "
                "all lower normal paths of length at least two with the same endpoints."
            ),
            "homogeneous_exclusion": (
                "The 46 path-length-homogeneous admissible determinant-negative "
                "points are excluded by Wilson's grading theorem as recorded in claim 10."
            ),
            "cycle_definition": (
                "An edge M->N means QPA decomposed Omega(M), found N as a "
                "nonprojective indecomposable direct summand, and rechecked every "
                "displayed access/cycle edge with the direct-summand predicate."
            ),
            "max_nodes_per_orientation": args.max_nodes,
            "max_expansions_per_orientation": args.max_expansions,
        },
        "totals": dict(totals),
        "language_counts_by_pair": language_counts,
        "unrealized_pair_indices": [
            index for index, count in enumerate(language_counts) if not count
        ],
        "coordinate_distribution": dict(sorted(coordinate_distribution.items())),
        "per_pair": [
            {"pair_index": index, **dict(pair_counters[index])}
            for index in range(len(pair_rows))
        ],
        "cells": cells,
        "changed_tip_points": changed_tip_points,
        "inhomogeneous_cycle_points": inhomogeneous_points,
        "reproduction": {
            "preflight_command": "uv run python tools/research_preflight.py --profile qpa",
            "command": (
                f"uv run python {script_path.relative_to(Path.cwd())} "
                f"--frontier {args.frontier} --output {args.output} "
                f"--max-nodes {args.max_nodes} "
                f"--max-expansions {args.max_expansions}"
            ),
            "python": sys.version,
            "qpa_rust_python_package": version("qpa-rust"),
            "script_sha256": sha256(script_path),
            "frontier_sha256": sha256(args.frontier),
        },
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2, sort_keys=True) + "\n")
    print(json.dumps(output["totals"], sort_keys=True))
    print(json.dumps(output["language_counts_by_pair"]))
    print(json.dumps(output["coordinate_distribution"], sort_keys=True))


if __name__ == "__main__":
    main()
