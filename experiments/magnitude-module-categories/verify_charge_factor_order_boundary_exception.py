"""Verify the boundary exception in the fixed-charge factor orders.

The algebra is the GF(2) bound quiver algebra

    a loop at 1,  b:1->2,  c:2->3,
    a^3=a^2b=abc=0.

AR knitting exhausts at 24 indecomposables.  The program constructs every
irreducible map, orders fixed kernel inclusions and fixed cokernel quotients
by factorization, and checks the alpha-two and alpha-three assertions used in
the cover-free magnitude campaign.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from pathlib import Path
import sys

import qpa


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.ar_knitting_qpa import isomorphism_class_index, knit_indecomposables  # noqa: E402


def path(parent, labels):
    value = parent.generator(labels[0])
    for label in labels[1:]:
        value = value * parent.generator(label)
    return value


def algebra():
    quiver = qpa.Quiver(
        ["1", "2", "3"],
        [("1", "1", "a"), ("1", "2", "b"), ("2", "3", "c")],
    )
    parent = qpa.PathAlgebra(qpa.Field.prime(2), quiver)
    return parent.quotient(
        [
            path(parent, ["a", "a", "a"]),
            path(parent, ["a", "a", "b"]),
            path(parent, ["a", "b", "c"]),
        ]
    )


def starting_maps(module):
    try:
        return module.irreducible_morphisms_starting_in()
    except qpa.InvalidInputError as error:
        if "decompose a zero map source" in str(error):
            return []
        raise


def bits(values) -> int:
    result = 0
    for index, value in enumerate(values):
        representative = value.representative
        if representative is None:
            raise RuntimeError(f"expected GF(2) scalar, got {value}")
        if representative % 2:
            result |= 1 << index
    return result


def in_span(target: int, vectors: list[int]) -> bool:
    pivots: dict[int, int] = {}
    for vector in vectors:
        while vector:
            pivot = vector.bit_length() - 1
            if pivot in pivots:
                vector ^= pivots[pivot]
            else:
                pivots[pivot] = vector
                break
    while target:
        pivot = target.bit_length() - 1
        if pivot not in pivots:
            return False
        target ^= pivots[pivot]
    return True


def epi_factors(left, right) -> bool:
    """Return whether right's kernel inclusion factors through left's."""

    hom_space = left["middle"].hom_basis_to(right["middle"]) or []
    ambient = left["charge"].hom_basis_with_coefficients_to(right["middle"])
    if ambient is None:
        return False
    target = ambient.coefficients(right["charge_map"])
    assert target is not None
    composites = []
    for mapping in hom_space:
        coordinates = ambient.coefficients(left["charge_map"].compose(mapping))
        assert coordinates is not None
        composites.append(bits(coordinates))
    return in_span(bits(target), composites)


def mono_factors(left, right) -> bool:
    """Return whether left's cokernel quotient factors through right's."""

    hom_space = left["middle"].hom_basis_to(right["middle"]) or []
    ambient = left["middle"].hom_basis_with_coefficients_to(left["charge"])
    if ambient is None:
        return False
    target = ambient.coefficients(left["charge_map"])
    assert target is not None
    composites = []
    for mapping in hom_space:
        coordinates = ambient.coefficients(mapping.compose(right["charge_map"]))
        assert coordinates is not None
        composites.append(bits(coordinates))
    return in_span(bits(target), composites)


def main() -> None:
    knitting = knit_indecomposables(algebra(), cap=None)
    assert knitting.exhausted
    modules = list(knitting.modules)
    assert len(modules) == 24

    maps_by_pair = defaultdict(list)
    arrows = []
    for source, module in enumerate(modules):
        for mapping in starting_maps(module):
            target = isomorphism_class_index(modules, mapping.range)
            assert target is not None
            arrows.append((source, target))
            maps_by_pair[(source, target)].append(mapping)
    assert all(len(values) == 1 for values in maps_by_pair.values())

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
    alpha_one = {target for target in tau if indegrees[target] == 1}
    alpha_three = {target for target in tau if indegrees[target] == 3}
    projectives = {index for index, module in enumerate(modules) if module.is_projective}
    injectives = {index for index, module in enumerate(modules) if module.is_injective}
    lengths = [sum(int(x) for x in module.dimension_vector) for module in modules]
    assert all(lengths[index] == 1 for index in projectives & injectives)

    occurrences = {}
    for source, target in arrows:
        mapping = maps_by_pair[(source, target)][0]
        if mapping.is_surjective and not mapping.is_injective:
            kind = "epi"
            raw_charge = mapping.kernel()
            charge_index = isomorphism_class_index(modules, raw_charge)
            assert charge_index is not None
            label = inverse_tau.get(charge_index)
            inclusion = mapping.kernel_inclusion()
            identification = modules[charge_index].isomorphism_to(inclusion.source)
            assert identification is not None
            charge_map = identification.compose(inclusion)
            middle = mapping.source
        elif mapping.is_injective and not mapping.is_surjective:
            kind = "mono"
            raw_charge = mapping.cokernel()
            charge_index = isomorphism_class_index(modules, raw_charge)
            assert charge_index is not None
            label = charge_index
            projection = mapping.cokernel_projection()
            identification = projection.range.isomorphism_to(modules[charge_index])
            assert identification is not None
            charge_map = projection.compose(identification)
            middle = mapping.range
        else:
            raise AssertionError((source, target, "irreducible is not proper mono or epi"))
        assert label in alpha_one
        marks = []
        if target in alpha_three:
            marks.append(("in", target))
        left_mesh = inverse_tau.get(source)
        if left_mesh in alpha_three:
            marks.append(("out", left_mesh))
        if source not in inverse_tau:
            marks.append(("I", source))
        if target not in tau:
            marks.append(("P", target))
        occurrences[(source, target)] = {
            "pair": (source, target),
            "kind": kind,
            "label": label,
            "charge_index": charge_index,
            "charge": modules[charge_index],
            "charge_map": charge_map,
            "middle": middle,
            "marks": tuple(marks),
        }

    groups = defaultdict(list)
    for occurrence in occurrences.values():
        groups[(occurrence["kind"], occurrence["charge_index"])].append(occurrence)

    positions = {}
    orders = []
    non_total = []
    equivalent = []
    for key, group in groups.items():
        relation = epi_factors if key[0] == "epi" else mono_factors
        predecessor_count = Counter()
        for left_index, left in enumerate(group):
            for right_index in range(left_index + 1, len(group)):
                right = group[right_index]
                left_right = relation(left, right)
                right_left = relation(right, left)
                if not left_right and not right_left:
                    non_total.append((key, left["pair"], right["pair"]))
                elif left_right and right_left:
                    equivalent.append((key, left["pair"], right["pair"]))
                elif left_right:
                    predecessor_count[right_index] += 1
                else:
                    predecessor_count[left_index] += 1
        ordered = sorted(
            enumerate(group), key=lambda item: predecessor_count[item[0]]
        )
        orders.append((key, tuple(item for _index, item in ordered)))
        for position, (_index, occurrence) in enumerate(ordered):
            positions[occurrence["pair"]] = position
    assert not non_total
    assert not equivalent

    alpha_two_rows = []
    for target in tau:
        incoming = sorted(pair for pair in occurrences if pair[1] == target)
        if len(incoming) != 2:
            continue
        outgoing = [(tau[target], source) for source, _target in incoming]
        for left, right in ((incoming[0], outgoing[1]), (incoming[1], outgoing[0])):
            alpha_two_rows.append(
                (
                    occurrences[left]["kind"] == occurrences[right]["kind"],
                    occurrences[left]["label"] == occurrences[right]["label"],
                    abs(positions[left] - positions[right]) == 1,
                )
            )
    assert len(alpha_two_rows) == 14
    assert all(row == (True, True, True) for row in alpha_two_rows)

    boundary_labels = {
        occurrence["label"]
        for occurrence in occurrences.values()
        if any(mark[0] in {"I", "P"} for mark in occurrence["marks"])
    }
    ell = sum(target in projectives for _source, target in arrows)
    assert len(alpha_one) == 10
    assert len(alpha_three) == 4
    assert ell == 3
    assert len(boundary_labels) == ell

    alpha_three_by_label = Counter()
    nonextremal = []
    free_nonextremal = []
    for _key, order in orders:
        for position, occurrence in enumerate(order):
            for mark in occurrence["marks"]:
                if mark[0] not in {"in", "out"}:
                    continue
                label = occurrence["label"]
                alpha_three_by_label[label] += 1
                if position not in {0, len(order) - 1}:
                    row = (occurrence["pair"], label, mark, position, len(order))
                    nonextremal.append(row)
                    if label not in boundary_labels:
                        free_nonextremal.append(row)
    assert len(nonextremal) == 7
    assert not free_nonextremal
    assert max(alpha_three_by_label.values()) == 4
    assert max(
        count
        for label, count in alpha_three_by_label.items()
        if label not in boundary_labels
    ) == 2
    assert sorted(
        count
        for label, count in alpha_three_by_label.items()
        if count == 4
    ) == [4, 4]

    free_counts = []
    for target in sorted(alpha_three):
        labels = []
        for source, right in arrows:
            if right != target:
                continue
            labels.append(occurrences[(source, target)]["label"])
            labels.append(occurrences[(tau[target], source)]["label"])
        free_counts.append(len(set(labels) - boundary_labels))
    assert sorted(free_counts) == [3, 3, 4, 4]
    assert 3 * len(alpha_three) <= 2 * (len(alpha_one) - ell)

    print("indecomposables", len(modules))
    print("terminal_counts", {"E1": len(alpha_one), "E3": len(alpha_three), "ell": ell})
    print("factor_orders", {"groups": len(groups), "non_total": 0, "equivalent": 0})
    print("alpha_two", {"pairs": len(alpha_two_rows), "consecutive": len(alpha_two_rows)})
    print(
        "alpha_three",
        {
            "nonextremal": len(nonextremal),
            "free_nonextremal": len(free_nonextremal),
            "max_label_degree": max(alpha_three_by_label.values()),
            "max_free_label_degree": 2,
            "free_neighbors_per_mesh": sorted(free_counts),
        },
    )
    print("strong_count", {"left": 3 * len(alpha_three), "right": 2 * (len(alpha_one) - ell)})


if __name__ == "__main__":
    main()
