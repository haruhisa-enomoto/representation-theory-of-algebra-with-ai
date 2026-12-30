#!/usr/bin/env python3
"""Verify the exceptional-boundary obstruction to endpoint-only Hall matching.

The algebra is the incidence algebra of the six-point poset with Hasse arrows

    0->1, 0->2, 1->3, 1->5, 2->3, 2->4.

Thus its only relation is commutativity of the two paths from 0 to 3.  The
program uses QPA right modules and uncapped Auslander--Reiten knitting.  It
checks that the endpoint-only two-sided Hall graph fails, while the graph
obtained by expanding a non-one-arm boundary endpoint through its own support
mesh has a left-saturating matching.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict, deque
from fractions import Fraction
from itertools import product
import json
from pathlib import Path
import sys

import qpa


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.ar_knitting_qpa import isomorphism_class_index, knit_indecomposables  # noqa: E402


VERTICES = tuple(str(vertex) for vertex in range(6))
ARROWS = (
    ("0", "1", "a01"),
    ("0", "2", "a02"),
    ("1", "3", "a13"),
    ("1", "5", "a15"),
    ("2", "3", "a23"),
    ("2", "4", "a24"),
)
TITS_MATRIX_TWICE = (
    (2, -1, -1, 1, 0, 0),
    (-1, 2, 0, -1, 0, -1),
    (-1, 0, 2, -1, -1, 0),
    (1, -1, -1, 2, 0, 0),
    (0, 0, -1, 0, 2, 0),
    (0, -1, 0, 0, 0, 2),
)


def path(parent, labels):
    value = parent.generator(labels[0])
    for label in labels[1:]:
        value *= parent.generator(label)
    return value


def algebra_over(field):
    parent = qpa.PathAlgebra(field, qpa.Quiver(list(VERTICES), list(ARROWS)))
    relation = path(parent, ("a01", "a13")) - path(parent, ("a02", "a23"))
    return parent.quotient([relation])


def starting_maps(module):
    try:
        return module.irreducible_morphisms_starting_in()
    except qpa.InvalidInputError as error:
        if "decompose a zero map source" in str(error):
            return []
        raise


def vector(module) -> tuple[int, ...]:
    return tuple(int(entry) for entry in module.dimension_vector)


def vector_list(module) -> list[int]:
    return list(vector(module))


def determinant(matrix) -> Fraction:
    work = [[Fraction(entry) for entry in row] for row in matrix]
    result = Fraction(1)
    for column in range(len(work)):
        pivot = next(row for row in range(column, len(work)) if work[row][column])
        if pivot != column:
            work[column], work[pivot] = work[pivot], work[column]
            result *= -1
        value = work[column][column]
        result *= value
        for row in range(column + 1, len(work)):
            scale = work[row][column] / value
            for index in range(column, len(work)):
                work[row][index] -= scale * work[column][index]
    return result


def tits_value(value) -> int:
    doubled = sum(
        value[row] * TITS_MATRIX_TWICE[row][column] * value[column]
        for row in range(6)
        for column in range(6)
    )
    assert doubled % 2 == 0
    return doubled // 2


def tits_profile() -> dict[str, object]:
    leading_minors = [
        int(determinant([row[:size] for row in TITS_MATRIX_TWICE[:size]]))
        for size in range(1, 7)
    ]
    assert leading_minors == [2, 3, 4, 4, 4, 3]

    bounded_roots = [
        list(value) for value in product(range(3), repeat=6)
        if tits_value(value) == 1
    ]
    assert len(bounded_roots) == 35
    return {
        "twice_symmetric_matrix": [list(row) for row in TITS_MATRIX_TWICE],
        "leading_principal_minors": leading_minors,
        "determinant": leading_minors[-1],
        "positive_one_roots_in_box_0_to_2": bounded_roots,
    }


def maximum_matching(left_edges):
    right_to_left = {}

    def augment(left, seen):
        for right in sorted(left_edges[left]):
            if right in seen:
                continue
            seen.add(right)
            incumbent = right_to_left.get(right)
            if incumbent is None or augment(incumbent, seen):
                right_to_left[right] = left
                return True
        return False

    size = sum(augment(left, set()) for left in left_edges)
    return size, {left: right for right, left in right_to_left.items()}


def component_profiles(left_edges):
    right_to_left = defaultdict(set)
    for left, rights in left_edges.items():
        for right in rights:
            right_to_left[right].add(left)

    unseen = set(left_edges)
    result = []
    while unseen:
        seed = unseen.pop()
        lefts = {seed}
        rights = set()
        pending = [seed]
        while pending:
            left = pending.pop()
            for right in left_edges[left]:
                if right in rights:
                    continue
                rights.add(right)
                for other in right_to_left[right]:
                    if other not in lefts:
                        lefts.add(other)
                        unseen.discard(other)
                        pending.append(other)
        result.append(
            {
                "boundary_demands": sum(left[0] == "boundary" for left in lefts),
                "mesh_demands": sum(left[0] == "mesh" for left in lefts),
                "labels": len(rights),
                "excess": len(rights) - len(lefts),
                "left_degrees": sorted(len(left_edges[left]) for left in lefts),
                "right_degrees": sorted(len(right_to_left[right]) for right in rights),
            }
        )
    return sorted(result, key=lambda row: (row["labels"], row["boundary_demands"]))


def arrow_orbits(arrows, tau):
    """Return arrow orbits for theta(X->Y)=(tau Y->X), with multiplicity."""

    inverse_tau = {source: target for target, source in tau.items()}
    counts = Counter(arrows)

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
        if cyclic:
            assert current in orbit
        else:
            assert current is None
        for arrow in orbit:
            counts[arrow] -= multiplicity
            if not counts[arrow]:
                del counts[arrow]
        result.extend((cyclic, tuple(orbit)) for _ in range(multiplicity))
    return result


def reachability(pairs, size):
    adjacency = defaultdict(set)
    for source, target in pairs:
        adjacency[source].add(target)
    result = set()
    for source in range(size):
        seen = {source}
        pending = deque([source])
        while pending:
            middle = pending.popleft()
            for target in adjacency[middle] - seen:
                seen.add(target)
                pending.append(target)
        result.update((source, target) for target in seen)
    return result


def analyze(field_name, field, check_directing=False):
    algebra = algebra_over(field)
    knitting = knit_indecomposables(algebra, cap=None)
    assert knitting.exhausted
    modules = list(knitting.modules)

    arrows = []
    maps_by_pair = defaultdict(list)
    for source, module in enumerate(modules):
        for mapping in starting_maps(module):
            target = isomorphism_class_index(modules, mapping.range)
            assert target is not None
            arrows.append((source, target))
            maps_by_pair[(source, target)].append(mapping)
    assert all(len(maps) == 1 for maps in maps_by_pair.values())

    tau = {}
    for target, module in enumerate(modules):
        if module.is_projective:
            continue
        sequence = module.almost_split_sequence()
        assert sequence is not None
        source = isomorphism_class_index(modules, sequence[0].source)
        assert source is not None
        tau[target] = source
    inverse_tau = {source: target for target, source in tau.items()}

    indegrees = Counter(target for _source, target in arrows)
    alpha = {target: indegrees[target] for target in tau}
    alpha_one = {target for target, degree in alpha.items() if degree == 1}
    alpha_three = {target for target, degree in alpha.items() if degree == 3}
    projectives = {index for index, module in enumerate(modules) if module.is_projective}
    injectives = {index for index, module in enumerate(modules) if module.is_injective}

    assert algebra.dimension() == "15"
    assert algebra.loewy_length == 3
    assert len(modules) == 35
    assert len({vector(module) for module in modules}) == 35
    assert {vector(module) for module in modules} == {
        value for value in product(range(3), repeat=6) if tits_value(value) == 1
    }
    assert len(arrows) == 54
    assert len(tau) == 29
    assert not (projectives & injectives)
    assert Counter(alpha.values()) == {1: 13, 2: 12, 3: 4}
    assert all(len(module.hom_basis_to(module) or []) == 1 for module in modules)

    def make_record(pair):
        mapping = maps_by_pair[pair][0]
        if mapping.is_injective and not mapping.is_surjective:
            charge = isomorphism_class_index(modules, mapping.cokernel())
            assert charge is not None
            return {"kind": "mono", "charge": charge, "label": charge}
        if mapping.is_surjective and not mapping.is_injective:
            charge = isomorphism_class_index(modules, mapping.kernel())
            assert charge is not None and charge in inverse_tau
            return {"kind": "epi", "charge": charge, "label": inverse_tau[charge]}
        raise AssertionError((pair, "irreducible map is not a proper mono or epi"))

    records = {pair: make_record(pair) for pair in maps_by_pair}
    assert Counter(record["kind"] for record in records.values()) == {"mono": 24, "epi": 30}

    mesh_edges = {}
    for target in sorted(alpha_three):
        candidates = set()
        for source, right in arrows:
            if right != target:
                continue
            for pair in ((source, target), (tau[target], source)):
                label = records[pair]["label"]
                if label in alpha_one:
                    candidates.add(label)
        mesh_edges[("mesh", target)] = candidates

    finite_orbits = [orbit for cyclic, orbit in arrow_orbits(arrows, tau) if not cyclic]
    assert len(finite_orbits) == 5
    original_edges = dict(mesh_edges)
    orbit_rows = []
    for number, orbit in enumerate(finite_orbits):
        endpoint_labels = [records[pair]["label"] for pair in (orbit[0], orbit[-1])]
        candidates = {label for label in endpoint_labels if label in alpha_one}
        original_edges[("boundary", number)] = candidates
        orbit_rows.append(
            {
                "number": number,
                "length": len(orbit),
                "endpoint_labels": [
                    {"dimension_vector": vector_list(modules[label]), "alpha": alpha[label]}
                    for label in endpoint_labels
                ],
                "alpha_one_candidates": sorted(vector_list(modules[label]) for label in candidates),
                "arrows": [
                    [vector_list(modules[source]), vector_list(modules[target])]
                    for source, target in orbit
                ],
            }
        )

    original_size, _original_matching = maximum_matching(original_edges)
    assert len(original_edges) == 9
    assert original_size == 8
    empty_orbits = [
        number for number in range(len(finite_orbits))
        if not original_edges[("boundary", number)]
    ]
    assert len(empty_orbits) == 1
    bad_number = empty_orbits[0]
    bad_orbit = finite_orbits[bad_number]
    bad_labels = [records[pair]["label"] for pair in (bad_orbit[0], bad_orbit[-1])]
    assert {vector(modules[label]) for label in bad_labels} == {
        (0, 1, 1, 1, 1, 1),
        (1, 0, 0, 0, 0, 0),
    }
    assert {alpha[label] for label in bad_labels} == {2}

    def support_candidates(label):
        if label in alpha_one:
            return {label}
        assert label in tau
        result = set()
        for source, target in arrows:
            if target != label:
                continue
            for pair in ((source, target), (tau[target], source)):
                candidate = records[pair]["label"]
                if candidate in alpha_one:
                    result.add(candidate)
        return result

    expanded_edges = dict(mesh_edges)
    for number, orbit in enumerate(finite_orbits):
        candidates = set()
        for pair in (orbit[0], orbit[-1]):
            candidates.update(support_candidates(records[pair]["label"]))
        expanded_edges[("boundary", number)] = candidates

    expanded_size, expanded_matching = maximum_matching(expanded_edges)
    assert expanded_size == len(expanded_edges) == 9
    assert len(expanded_edges[("boundary", bad_number)]) == 4
    expanded_profiles = component_profiles(expanded_edges)
    assert expanded_profiles == [
        {
            "boundary_demands": 5,
            "mesh_demands": 4,
            "labels": 13,
            "excess": 4,
            "left_degrees": [2, 2, 2, 2, 4, 5, 5, 6, 6],
            "right_degrees": [2, 2, 2, 2, 2, 2, 2, 3, 3, 3, 3, 4, 4],
        }
    ], expanded_profiles

    exceptional_rows = []
    for label in bad_labels:
        middle = sorted(source for source, target in arrows if target == label)
        exceptional_rows.append(
            {
                "label": vector_list(modules[label]),
                "alpha": alpha[label],
                "tau": vector_list(modules[tau[label]]),
                "middle_summands": [vector_list(modules[source]) for source in middle],
                "expanded_alpha_one_candidates": sorted(
                    vector_list(modules[candidate]) for candidate in support_candidates(label)
                ),
            }
        )

    directing_failures = None
    if check_directing:
        nonzero_hom = {
            (source, target)
            for source, module in enumerate(modules)
            for target, other in enumerate(modules)
            if module.hom_basis_to(other)
        }
        leq = reachability(nonzero_hom, len(modules))
        directing_failures = [
            [vector_list(modules[index]), vector_list(modules[target])]
            for index in range(len(modules))
            for target, tau_target in tau.items()
            if (index, tau_target) in leq and (target, index) in leq
        ]
        assert not directing_failures

    ell = sum(target in projectives for _source, target in arrows)
    assert ell == 5
    assert len(alpha_one) - ell - len(alpha_three) == 4

    return {
        "field": field_name,
        "algebra_dimension": 15,
        "loewy_length": 3,
        "indecomposables": len(modules),
        "ar_arrows": len(arrows),
        "tau_meshes": len(tau),
        "projective_injectives": [],
        "alpha_profile": {str(key): value for key, value in sorted(Counter(alpha.values()).items())},
        "E1": len(alpha_one),
        "E3": len(alpha_three),
        "ell": ell,
        "terminal_surplus_E1_minus_ell_minus_E3": len(alpha_one) - ell - len(alpha_three),
        "irreducible_map_types": dict(Counter(record["kind"] for record in records.values())),
        "all_endomorphism_dimensions": 1,
        "directing_failures": directing_failures,
        "projective_dimension_vectors": sorted(vector_list(modules[index]) for index in projectives),
        "injective_dimension_vectors": sorted(vector_list(modules[index]) for index in injectives),
        "endpoint_only_hall": {
            "demands": len(original_edges),
            "matching_size": original_size,
            "component_profiles": component_profiles(original_edges),
            "boundary_orbits": orbit_rows,
            "empty_boundary_orbit": bad_number,
        },
        "exceptional_support_expanded_hall": {
            "demands": len(expanded_edges),
            "matching_size": expanded_size,
            "component_profiles": expanded_profiles,
            "bad_orbit_expanded_candidates": sorted(
                vector_list(modules[label])
                for label in expanded_edges[("boundary", bad_number)]
            ),
            "matched_label_vectors": sorted(
                vector_list(modules[label]) for label in expanded_matching.values()
            ),
        },
        "exceptional_endpoint_support_meshes": sorted(
            exceptional_rows, key=lambda row: row["label"]
        ),
    }


def stable_profile(case):
    return (
        case["algebra_dimension"],
        case["loewy_length"],
        case["indecomposables"],
        case["ar_arrows"],
        case["tau_meshes"],
        tuple(sorted(case["alpha_profile"].items())),
        case["E1"],
        case["E3"],
        case["ell"],
        case["terminal_surplus_E1_minus_ell_minus_E3"],
        case["endpoint_only_hall"]["demands"],
        case["endpoint_only_hall"]["matching_size"],
        case["exceptional_support_expanded_hall"]["matching_size"],
        tuple(
            tuple(row["label"])
            for row in case["exceptional_endpoint_support_meshes"]
        ),
    )


def verify() -> dict[str, object]:
    fields = [
        ("GF(2)", qpa.Field.prime(2)),
        ("GF(4)", qpa.Field.extension(2, 2)),
        ("GF(8)", qpa.Field.extension(2, 3)),
        ("GF(3)", qpa.Field.prime(3)),
        ("GF(9)", qpa.Field.extension(3, 2)),
        ("GF(5)", qpa.Field.prime(5)),
        ("GF(25)", qpa.Field.extension(5, 2)),
    ]
    cases = [
        analyze(field_name, field, check_directing=field_name == "GF(2)")
        for field_name, field in fields
    ]
    assert len({stable_profile(case) for case in cases}) == 1
    return {
        "algebra": "six-point double fork incidence algebra",
        "presentation": {
            "vertices": list(VERTICES),
            "arrows": [f"{label}:{source}->{target}" for source, target, label in ARROWS],
            "relations": ["a01*a13=a02*a23"],
            "module_side": "right",
            "path_composition": "left-to-right",
        },
        "uncapped_knitting": True,
        "field_stable_profile": True,
        "tits_form": tits_profile(),
        "cases": cases,
    }


def main() -> None:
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
