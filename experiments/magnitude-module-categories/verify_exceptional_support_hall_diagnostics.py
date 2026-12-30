#!/usr/bin/env python3
"""Exhaust the five- and six-point positive-definite incidence diagnostics.

Connected posets are enumerated up to isomorphism.  Their incidence algebras
are built over GF(2), all nonsimple projective--injectives are rejected in
every possible order, and the exceptional-support expanded Hall graph is
tested at every terminal state.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, permutations
import importlib.util
import json
from pathlib import Path
import sys

import qpa


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.ar_knitting_qpa import isomorphism_class_index  # noqa: E402


def load(name, source):
    spec = importlib.util.spec_from_file_location(name, source)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


terminal = load(
    "exceptional_support_terminal",
    ROOT / "experiments/magnitude-module-categories/verify_iyama_xde3_terminal.py",
)


def starting_maps(module):
    try:
        return module.irreducible_morphisms_starting_in()
    except qpa.InvalidInputError as error:
        if "decompose a zero map source" in str(error):
            return []
        raise


def transitive(relation):
    return all(
        (left, right) in relation
        for left, middle in relation
        for source, right in relation
        if source == middle
    )


def connected(n, relation):
    neighbors = [set() for _ in range(n)]
    for left, right in relation:
        neighbors[left].add(right)
        neighbors[right].add(left)
    seen = {0}
    pending = [0]
    while pending:
        vertex = pending.pop()
        for other in neighbors[vertex] - seen:
            seen.add(other)
            pending.append(other)
    return len(seen) == n


def canonical(n, relation):
    values = []
    for permutation in permutations(range(n)):
        value = 0
        for left, right in relation:
            value |= 1 << (permutation[left] * n + permutation[right])
        values.append(value)
    return min(values)


def connected_posets(n):
    pairs = [(left, right) for left in range(n) for right in range(left + 1, n)]
    seen = set()
    result = []
    for mask in range(1 << len(pairs)):
        relation = {pair for index, pair in enumerate(pairs) if mask & (1 << index)}
        if not transitive(relation) or not connected(n, relation):
            continue
        key = canonical(n, relation)
        if key in seen:
            continue
        seen.add(key)
        result.append(relation)
    return result


def covers(n, relation):
    return sorted(
        (left, right)
        for left, right in relation
        if not any(
            (left, middle) in relation and (middle, right) in relation
            for middle in range(n)
        )
    )


def interval_components(n, relation, source, target):
    vertices = {
        middle
        for middle in range(n)
        if (source, middle) in relation and (middle, target) in relation
    }
    seen = set()
    components = 0
    for seed in vertices:
        if seed in seen:
            continue
        components += 1
        seen.add(seed)
        pending = [seed]
        while pending:
            left = pending.pop()
            for right in vertices - seen:
                if (left, right) in relation or (right, left) in relation:
                    seen.add(right)
                    pending.append(right)
    return components


def positive_definite_tits(n, relation):
    hasse = set(covers(n, relation))
    matrix = [[Fraction(0) for _ in range(n)] for _ in range(n)]
    for index in range(n):
        matrix[index][index] = Fraction(2)
    for left in range(n):
        for right in range(left + 1, n):
            coefficient = -int((left, right) in hasse)
            if (left, right) in relation:
                coefficient += max(
                    0, interval_components(n, relation, left, right) - 1
                )
            matrix[left][right] = matrix[right][left] = Fraction(coefficient)
    diagonal = []
    lower = [[Fraction(0) for _ in range(n)] for _ in range(n)]
    for row in range(n):
        lower[row][row] = Fraction(1)
        pivot = matrix[row][row] - sum(
            lower[row][column] ** 2 * diagonal[column] for column in range(row)
        )
        if pivot <= 0:
            return False
        diagonal.append(pivot)
        for next_row in range(row + 1, n):
            lower[next_row][row] = (
                matrix[next_row][row]
                - sum(
                    lower[next_row][column]
                    * lower[row][column]
                    * diagonal[column]
                    for column in range(row)
                )
            ) / pivot
    return True


def paths_between(adjacency, source, target):
    result = []

    def visit(vertex, labels):
        if vertex == target:
            result.append(tuple(labels))
            return
        for right, label in adjacency[vertex]:
            visit(right, [*labels, label])

    visit(source, [])
    return result


def multiply(parent, labels):
    value = parent.generator(labels[0])
    for label in labels[1:]:
        value *= parent.generator(label)
    return value


def incidence_algebra(n, relation):
    hasse = covers(n, relation)
    arrows = [
        (str(left), str(right), f"a{number}")
        for number, (left, right) in enumerate(hasse)
    ]
    parent = qpa.PathAlgebra(
        qpa.Field.prime(2),
        qpa.Quiver([str(vertex) for vertex in range(n)], arrows),
    )
    adjacency = [[] for _ in range(n)]
    for left, right, label in arrows:
        adjacency[int(left)].append((int(right), label))
    relations = []
    for source, target in sorted(relation):
        paths = paths_between(adjacency, source, target)
        if len(paths) < 2:
            continue
        base = multiply(parent, paths[0])
        relations.extend(multiply(parent, path) - base for path in paths[1:])
    algebra = parent.quotient(relations)
    assert algebra.dimension() == str(n + len(relation))
    return algebra


def terminal_states(state, lengths):
    pending = [state]
    seen = set()
    result = set()
    while pending:
        current = pending.pop()
        if current in seen:
            continue
        seen.add(current)
        choices = sorted(
            vertex
            for vertex in current.projectives & current.injectives
            if lengths[vertex] > 1
        )
        if choices:
            pending.extend(terminal.reject(current, vertex) for vertex in choices)
        else:
            result.add(current)
    return result


def map_records(modules):
    records = defaultdict(list)
    for source, module in enumerate(modules):
        for mapping in starting_maps(module):
            target = isomorphism_class_index(modules, mapping.range)
            assert target is not None
            if mapping.is_injective and not mapping.is_surjective:
                kind = "mono"
                charge = mapping.cokernel()
            elif mapping.is_surjective and not mapping.is_injective:
                kind = "epi"
                charge = mapping.kernel()
            else:
                raise AssertionError((source, target, "bad irreducible map"))
            charge_index = isomorphism_class_index(modules, charge)
            assert charge_index is not None
            records[(source, target)].append({"kind": kind, "charge": charge_index})
    return records


def active_records(state, records):
    cursors = Counter()
    result = {}
    for source, target in state.arrows:
        occurrence = cursors[(source, target)]
        cursors[(source, target)] += 1
        assert (source, target) not in result
        result[(source, target)] = records[(source, target)][occurrence]
    return result


def arrow_orbits(state):
    tau = dict(state.tau)
    inverse_tau = {source: target for target, source in state.tau}
    counts = Counter(state.arrows)

    def theta(arrow):
        source, target = arrow
        return (tau[target], source) if target in tau else None

    def theta_inverse(arrow):
        source, target = arrow
        return (target, inverse_tau[source]) if source in inverse_tau else None

    result = []
    while counts:
        seed = next(iter(counts))
        multiplicity = counts[seed]
        current = seed
        visited = set()
        while current not in visited:
            visited.add(current)
            previous = theta_inverse(current)
            if previous is None:
                start = current
                cyclic = False
                break
            current = previous
        else:
            start = current
            cyclic = True
        orbit = []
        current = start
        while current is not None and current not in orbit:
            assert counts[current] >= multiplicity
            orbit.append(current)
            current = theta(current)
        for arrow in orbit:
            counts[arrow] -= multiplicity
            if not counts[arrow]:
                del counts[arrow]
        result.extend((cyclic, tuple(orbit)) for _ in range(multiplicity))
    return result


def expanded_graph_and_profiles(state, records):
    tau = dict(state.tau)
    inverse_tau = {source: target for target, source in state.tau}
    indegrees = Counter(target for _source, target in state.arrows)
    alpha_one = {target for target in tau if indegrees[target] == 1}
    active = active_records(state, records)

    def endpoint(record):
        if record["kind"] == "mono":
            return record["charge"]
        return inverse_tau.get(record["charge"])

    def support(label):
        if label in alpha_one:
            return {label}
        assert label in tau
        result = set()
        for source, target in state.arrows:
            if target != label:
                continue
            for pair in ((source, target), (tau[target], source)):
                candidate = endpoint(active[pair])
                if candidate in alpha_one:
                    result.add(candidate)
        return result

    edges = {}
    exceptional_profiles = []
    boundary_number = 0
    for cyclic, orbit in arrow_orbits(state):
        if cyclic:
            continue
        candidates = set()
        for pair in (orbit[0], orbit[-1]):
            label = endpoint(active[pair])
            if label not in alpha_one:
                support_degrees = []
                for source, target in state.arrows:
                    if target != label:
                        continue
                    for support_pair in ((source, target), (tau[target], source)):
                        candidate = endpoint(active[support_pair])
                        support_degrees.append(indegrees.get(candidate))
                exceptional_profiles.append(
                    (indegrees.get(label), tuple(sorted(support_degrees)))
                )
            candidates.update(support(label))
        edges[("boundary", boundary_number)] = candidates
        boundary_number += 1
    for target in tau:
        if indegrees[target] != 3:
            continue
        candidates = set()
        for source, right in state.arrows:
            if right != target:
                continue
            for pair in ((source, target), (tau[target], source)):
                label = endpoint(active[pair])
                if label in alpha_one:
                    candidates.add(label)
        edges[("mesh", target)] = candidates
    return edges, exceptional_profiles


def maximum_matching(edges):
    right_to_left = {}

    def augment(left, seen):
        for right in sorted(edges[left]):
            if right in seen:
                continue
            seen.add(right)
            incumbent = right_to_left.get(right)
            if incumbent is None or augment(incumbent, seen):
                right_to_left[right] = left
                return True
        return False

    return sum(augment(left, set()) for left in edges)


def hall_minimums(edges):
    lefts = list(edges)
    rows = []
    for size in range(1, len(lefts) + 1):
        for subset in combinations(lefts, size):
            neighbors = set().union(*(edges[left] for left in subset))
            rows.append(
                (
                    len(neighbors) - size,
                    any(left[0] == "mesh" for left in subset),
                )
            )
    return (
        min((slack for slack, _has_mesh in rows), default=None),
        min((slack for slack, has_mesh in rows if has_mesh), default=None),
    )


def inspect_size(n):
    posets = connected_posets(n)
    positive = [relation for relation in posets if positive_definite_tits(n, relation)]
    counts = Counter()
    support_profiles = Counter()
    minimums = Counter()
    failures = []
    strict_failures = []
    for number, relation in enumerate(positive):
        algebra = incidence_algebra(n, relation)
        modules, lengths, _vectors, initial = terminal.initial_state(
            algebra, starting_maps=starting_maps
        )
        records = map_records(modules)
        counts["exhausted"] += 1
        for state in terminal_states(initial, lengths):
            counts["terminal"] += 1
            edges, profiles = expanded_graph_and_profiles(state, records)
            support_profiles.update(profiles)
            size = maximum_matching(edges)
            minimum = hall_minimums(edges)
            minimums[minimum] += 1
            if size != len(edges):
                failures.append(number)
            if minimum[1] is not None and minimum[1] < 1:
                strict_failures.append(number)
    return {
        "vertices": n,
        "connected_unlabelled_posets": len(posets),
        "positive_definite_tits": len(positive),
        "exhausted": counts["exhausted"],
        "terminal_states": counts["terminal"],
        "expanded_hall_failures": failures,
        "strict_mesh_subset_failures": strict_failures,
        "exceptional_boundary_support_profiles": {
            str(key): value for key, value in sorted(support_profiles.items())
        },
        "hall_minimum_profiles": {
            str(key): value for key, value in sorted(minimums.items(), key=str)
        },
    }


def verify():
    rows = [inspect_size(5), inspect_size(6)]
    assert [(row["connected_unlabelled_posets"], row["positive_definite_tits"]) for row in rows] == [
        (44, 29),
        (238, 102),
    ]
    assert all(not row["expanded_hall_failures"] for row in rows)
    assert all(not row["strict_mesh_subset_failures"] for row in rows)
    assert rows[0]["exceptional_boundary_support_profiles"] == {
        "(2, (1, 1, 1, 1))": 6
    }
    assert rows[1]["exceptional_boundary_support_profiles"] == {
        "(2, (1, 1, 1, 1))": 48,
        "(3, (1, 1, 1, 1, 1, 1))": 2,
    }
    return {
        "field": "GF(2)",
        "module_side": "right",
        "path_composition": "left-to-right",
        "uncapped_knitting": True,
        "poset_sizes": rows,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    rendered = json.dumps(verify(), indent=2, sort_keys=True) + "\n"
    if args.output is not None:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")


if __name__ == "__main__":
    main()
