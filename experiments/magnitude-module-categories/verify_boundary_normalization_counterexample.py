#!/usr/bin/env python3
"""Verify a terminal counterexample to boundary normalization.

The algebra is the incidence algebra of the poset

    e < u1 < t,  e < u2 < t,  v < t,

presented by the commutative diamond relation a1*b1=a2*b2.  The program
uses QPA right modules and uncapped Auslander--Reiten knitting.  It checks
the boundary labels, the failed signed three-per-mesh bound, and the
surviving two-sided Hall matching over several finite fields.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import sys

import qpa


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.ar_knitting_qpa import isomorphism_class_index, knit_indecomposables  # noqa: E402


VERTICES = ("e", "u1", "u2", "v", "t")


def path(parent, labels):
    value = parent.generator(labels[0])
    for label in labels[1:]:
        value *= parent.generator(label)
    return value


def diamond_with_extra_predecessor(field):
    parent = qpa.PathAlgebra(
        field,
        qpa.Quiver(
            list(VERTICES),
            [
                ("e", "u1", "a1"),
                ("e", "u2", "a2"),
                ("u1", "t", "b1"),
                ("u2", "t", "b2"),
                ("v", "t", "c"),
            ],
        ),
    )
    return parent.quotient(
        [path(parent, ["a1", "b1"]) - path(parent, ["a2", "b2"])]
    )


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


def vector_text(module) -> str:
    return "(" + ",".join(str(entry) for entry in vector(module)) + ")"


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


def arrow_orbits(arrows, tau):
    """Return the arrow orbits for theta(X->Y)=(tau Y->X)."""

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
        visited_back = set()
        while current not in visited_back:
            visited_back.add(current)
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
            if counts[arrow] == 0:
                del counts[arrow]
        result.extend((cyclic, tuple(orbit)) for _ in range(multiplicity))
    return result


def component_profile(left_edges):
    right_neighbors = defaultdict(set)
    for left, rights in left_edges.items():
        for right in rights:
            right_neighbors[right].add(left)

    unseen = set(left_edges)
    profiles = []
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
                for other in right_neighbors[right]:
                    if other not in lefts:
                        lefts.add(other)
                        unseen.discard(other)
                        pending.append(other)
        profiles.append(
            {
                "boundary_demands": sum(left[0] == "boundary" for left in lefts),
                "mesh_demands": sum(left[0] == "mesh" for left in lefts),
                "labels": len(rights),
                "excess": len(rights) - len(lefts),
                "left_degrees": sorted(len(left_edges[left]) for left in lefts),
                "right_degrees": sorted(len(right_neighbors[right]) for right in rights),
            }
        )
    return profiles


def analyze(field_name, field):
    algebra = diamond_with_extra_predecessor(field)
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
    alpha_one = {target for target, value in alpha.items() if value == 1}
    alpha_three = {target for target, value in alpha.items() if value == 3}
    projectives = {index for index, module in enumerate(modules) if module.is_projective}
    injectives = {index for index, module in enumerate(modules) if module.is_injective}
    lengths = [sum(vector(module)) for module in modules]

    assert algebra.dimension() == "11"
    assert algebra.loewy_length == 3
    assert len(modules) == 18
    assert len({vector(module) for module in modules}) == 18
    assert len(arrows) == 25
    assert len(tau) == 13
    assert not (projectives & injectives)
    assert Counter(alpha.values()) == {1: 8, 2: 2, 3: 3}
    assert len(alpha_one) == 8
    assert len(alpha_three) == 3

    def record(pair):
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

    records = {pair: record(pair) for pair in maps_by_pair}

    projective_boundary = []
    injective_boundary = []
    projective_boundary_labels = set()
    injective_boundary_labels = set()
    for source, target in arrows:
        item = records[(source, target)]
        if target in projectives:
            assert item["kind"] == "mono"
            label = item["label"]
            projective_boundary_labels.add(label)
            projective_boundary.append(
                {
                    "source": vector_list(modules[source]),
                    "target": vector_list(modules[target]),
                    "label": vector_list(modules[label]),
                    "label_alpha": alpha[label],
                }
            )
        if source in injectives:
            assert item["kind"] == "epi"
            label = item["label"]
            injective_boundary_labels.add(label)
            injective_boundary.append(
                {
                    "source": vector_list(modules[source]),
                    "target": vector_list(modules[target]),
                    "kernel": vector_list(modules[item["charge"]]),
                    "normalized_label": vector_list(modules[label]),
                    "label_alpha": alpha[label],
                }
            )

    bad_label = next(
        label for label in projective_boundary_labels if label not in alpha_one
    )
    assert vector(modules[bad_label]) == (1, 0, 0, 0, 0)
    assert alpha[bad_label] == 2
    assert len(projective_boundary_labels) == len(injective_boundary_labels) == 4
    assert len(projective_boundary_labels & alpha_one) == 3
    assert injective_boundary_labels <= alpha_one
    assert len(projective_boundary_labels & injective_boundary_labels) == 1

    simple_e = bad_label
    incoming_simple_e = sorted(
        source for source, target in arrows if target == simple_e
    )
    assert {
        vector(modules[source]) for source in incoming_simple_e
    } == {(1, 1, 0, 0, 0), (1, 0, 1, 0, 0)}
    assert vector(modules[tau[simple_e]]) == (1, 1, 1, 0, 0)

    mesh_rows = []
    mesh_candidates = {}
    usable_signed_sizes = []
    expected_types = {
        (0, 1, 1, 1, 2): (3, 3),
        (1, 1, 1, 0, 0): (1, 2),
        (0, 1, 1, 1, 1): (0, 3),
    }
    for target in sorted(alpha_three):
        occurrences = []
        candidates = set()
        usable_signed = set()
        p_value = 0
        q_value = 0
        for source, right in arrows:
            if right != target:
                continue
            for side, pair in (
                ("incoming", (source, target)),
                ("outgoing", (tau[target], source)),
            ):
                item = records[pair]
                label = item["label"]
                if label in alpha_one:
                    candidates.add(label)
                    same_colour_boundary = (
                        item["kind"] == "mono"
                        and label in projective_boundary_labels
                    ) or (
                        item["kind"] == "epi"
                        and label in injective_boundary_labels
                    )
                    if not same_colour_boundary:
                        usable_signed.add((item["kind"], label))
                if item["kind"] == "mono":
                    if side == "incoming":
                        q_value += 1
                    else:
                        p_value += 1
                occurrences.append(
                    {
                        "side": side,
                        "kind": item["kind"],
                        "label": vector_list(modules[label]),
                        "label_alpha": alpha.get(label),
                    }
                )
        assert expected_types[vector(modules[target])] == (p_value, q_value)
        mesh_candidates[("mesh", target)] = candidates
        usable_signed_sizes.append(len(usable_signed))
        mesh_rows.append(
            {
                "target": vector_list(modules[target]),
                "local_type": [p_value, q_value],
                "alpha_one_candidates": sorted(
                    vector_list(modules[label]) for label in candidates
                ),
                "usable_signed_pairs": sorted(
                    {
                        (kind, vector_text(modules[label]))
                        for kind, label in usable_signed
                    }
                ),
                "occurrences": occurrences,
            }
        )
    assert sorted(usable_signed_sizes) == [2, 3, 4]

    orbit_rows = []
    two_sided_edges = {}
    finite_orbits = [item for item in arrow_orbits(arrows, tau) if not item[0]]
    assert len(finite_orbits) == 4
    for orbit_number, (_cyclic, orbit) in enumerate(finite_orbits):
        candidates = {
            records[pair]["label"]
            for pair in (orbit[0], orbit[-1])
            if records[pair]["label"] in alpha_one
        }
        assert candidates
        two_sided_edges[("boundary", orbit_number)] = candidates
        orbit_rows.append(
            {
                "length": len(orbit),
                "first_arrow": [
                    vector_list(modules[orbit[0][0]]),
                    vector_list(modules[orbit[0][1]]),
                ],
                "last_arrow": [
                    vector_list(modules[orbit[-1][0]]),
                    vector_list(modules[orbit[-1][1]]),
                ],
                "alpha_one_candidates": sorted(
                    vector_list(modules[label]) for label in candidates
                ),
            }
        )
    two_sided_edges.update(mesh_candidates)
    matching_size, matching = maximum_matching(two_sided_edges)
    assert len(two_sided_edges) == 7
    assert matching_size == 7
    assert sorted(len(values) for values in two_sided_edges.values()) == [1, 2, 2, 2, 5, 6, 6]
    profiles = component_profile(two_sided_edges)
    assert profiles == [
        {
            "boundary_demands": 4,
            "mesh_demands": 3,
            "labels": 8,
            "excess": 1,
            "left_degrees": [1, 2, 2, 2, 5, 6, 6],
            "right_degrees": [2, 2, 2, 2, 4, 4, 4, 4],
        }
    ]

    ell = sum(target in projectives for _source, target in arrows)
    assert ell == 4
    assert 3 * len(alpha_three) > 2 * (len(alpha_one) - ell)
    assert len(alpha_one) >= ell + len(alpha_three)

    return {
        "field": field_name,
        "algebra_dimension": 11,
        "loewy_length": 3,
        "indecomposables": len(modules),
        "ar_arrows": len(arrows),
        "projective_injectives": [],
        "alpha_profile": {"1": 8, "2": 2, "3": 3},
        "E1": len(alpha_one),
        "E3": len(alpha_three),
        "ell": ell,
        "terminal_surplus_E1_minus_ell_minus_E3": len(alpha_one) - ell - len(alpha_three),
        "failed_stronger_bound": {
            "three_E3": 3 * len(alpha_three),
            "two_times_E1_minus_ell": 2 * (len(alpha_one) - ell),
        },
        "projective_boundary": projective_boundary,
        "injective_boundary": injective_boundary,
        "projective_boundary_alpha_one": len(projective_boundary_labels & alpha_one),
        "injective_boundary_alpha_one": len(injective_boundary_labels & alpha_one),
        "bad_projective_boundary_label": {
            "dimension_vector": vector_list(modules[bad_label]),
            "alpha": alpha[bad_label],
            "tau": vector_list(modules[tau[bad_label]]),
            "middle_summands": [
                vector_list(modules[source]) for source in incoming_simple_e
            ],
        },
        "three_arm_meshes": sorted(mesh_rows, key=lambda item: item["target"]),
        "usable_signed_pair_counts": sorted(usable_signed_sizes),
        "two_sided_hall": {
            "demands": len(two_sided_edges),
            "matching_size": matching_size,
            "component_profiles": profiles,
            "matched_label_vectors": sorted(
                vector_list(modules[label]) for label in matching.values()
            ),
            "boundary_orbits": orbit_rows,
        },
    }


def stable_profile(case):
    return (
        case["algebra_dimension"],
        case["loewy_length"],
        case["indecomposables"],
        case["ar_arrows"],
        tuple(sorted(case["alpha_profile"].items())),
        case["E1"],
        case["E3"],
        case["ell"],
        case["terminal_surplus_E1_minus_ell_minus_E3"],
        case["projective_boundary_alpha_one"],
        case["injective_boundary_alpha_one"],
        tuple(case["bad_projective_boundary_label"]["dimension_vector"]),
        case["bad_projective_boundary_label"]["alpha"],
        tuple(case["usable_signed_pair_counts"]),
        case["two_sided_hall"]["demands"],
        case["two_sided_hall"]["matching_size"],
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
    cases = [analyze(field_name, field) for field_name, field in fields]
    assert len({stable_profile(case) for case in cases}) == 1
    return {
        "algebra": "commutative diamond with one extra predecessor",
        "presentation": {
            "vertices": list(VERTICES),
            "arrows": [
                "a1:e->u1",
                "a2:e->u2",
                "b1:u1->t",
                "b2:u2->t",
                "c:v->t",
            ],
            "relations": ["a1*b1=a2*b2"],
            "module_side": "right",
            "path_composition": "left-to-right",
        },
        "uncapped_knitting": True,
        "field_stable_profile": True,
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
