#!/usr/bin/env python3
"""Compare minimal pretorsion partners with Bell permutation classes."""

from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path
from typing import Any

from subcat.qpa_pipeline_lib import REPO_ROOT
from residual_cambrian_fibers import (
    TypeAResidual,
    ort_slots,
    sink_first_order,
    sorting_positions,
)


Permutation = tuple[int, ...]


def support_to_permutation(n: int, orientation: str) -> dict[int, Permutation]:
    residual = TypeAResidual(n, orientation)
    order = sink_first_order(n, orientation)
    slots = ort_slots(n, order)
    all_positions = set(slots)
    result: dict[int, Permutation] = {}
    for permutation in itertools.permutations(range(1, n + 2)):
        present = all_positions - sorting_positions(permutation, order)
        support = sum(1 << residual.index[slots[position]] for position in present)
        if support in result:
            raise RuntimeError("ORT support collision")
        result[support] = permutation
    return result


def qpa_mask_to_interval_mask(case: dict[str, Any], qpa_mask: int) -> int:
    n = len(case["modules"][0]["dimension_vector"])
    residual = TypeAResidual(n, "R" * (n - 1))
    result = 0
    for module in case["modules"]:
        bit = 1 << (module["index"] - 1)
        if not qpa_mask & bit:
            continue
        support = [
            vertex + 1
            for vertex, dimension in enumerate(module["dimension_vector"])
            if dimension
        ]
        if support != list(range(min(support), max(support) + 1)):
            raise RuntimeError("a type-A module does not have interval support")
        result |= 1 << residual.index[(min(support), max(support))]
    return result


def standardize_values(values: tuple[int, ...]) -> tuple[int, ...]:
    ordered = sorted(values)
    rank = {value: index + 1 for index, value in enumerate(ordered)}
    return tuple(rank[value] for value in values)


def contains_vincular(
    permutation: Permutation,
    pattern: tuple[int, int, int],
    adjacent: str,
) -> bool:
    size = len(permutation)
    if adjacent == "left":
        triples = (
            (left, left + 1, right)
            for left in range(size - 1)
            for right in range(left + 2, size)
        )
    elif adjacent == "right":
        triples = (
            (left, right, right + 1)
            for right in range(1, size - 1)
            for left in range(right)
        )
    else:
        raise ValueError(adjacent)
    return any(
        standardize_values(
            (permutation[first], permutation[second], permutation[third])
        )
        == pattern
        for first, second, third in triples
    )


def inverse(permutation: Permutation) -> Permutation:
    result = [0] * len(permutation)
    for position, value in enumerate(permutation, start=1):
        result[value - 1] = position
    return tuple(result)


def descents(permutation: Permutation) -> int:
    return sum(
        permutation[index] > permutation[index + 1]
        for index in range(len(permutation) - 1)
    )


def compose(left: Permutation, right: Permutation) -> Permutation:
    return tuple(left[value - 1] for value in right)


def cycle_partition(permutation: Permutation) -> tuple[tuple[int, ...], ...]:
    unseen = set(range(1, len(permutation) + 1))
    blocks: list[tuple[int, ...]] = []
    while unseen:
        start = min(unseen)
        block: list[int] = []
        value = start
        while value in unseen:
            unseen.remove(value)
            block.append(value)
            value = permutation[value - 1]
        blocks.append(tuple(sorted(block)))
    return tuple(sorted(blocks))


def analyze_case(case: dict[str, Any]) -> dict[str, Any]:
    n = len(case["modules"][0]["dimension_vector"])
    accepted_names = {f"A{n}_linear_hereditary"}
    if n == 2:
        accepted_names.add("A2_hereditary")
    if case["case"] not in accepted_names:
        raise ValueError(case["case"])
    direct_supports = support_to_permutation(n, "R" * (n - 1))
    opposite_supports = support_to_permutation(n, "L" * (n - 1))
    phi_masks = {
        int(mask): int(value)
        for mask, value in case["partner_relation"]["phi_masks"].items()
    }
    phi_map = {
        direct_supports[qpa_mask_to_interval_mask(case, T_mask)]:
        opposite_supports[qpa_mask_to_interval_mask(case, F_mask)]
        for T_mask, F_mask in phi_masks.items()
    }
    image = set(phi_map.values())
    all_permutations = set(itertools.permutations(range(1, n + 2)))
    matches: list[str] = []
    transforms = {"identity": image, "inverse": {inverse(item) for item in image}}
    for transform_name, transformed_image in transforms.items():
        for pattern in itertools.permutations((1, 2, 3)):
            for adjacent in ("left", "right"):
                avoiders = {
                    permutation
                    for permutation in all_permutations
                    if not contains_vincular(permutation, pattern, adjacent)
                }
                if avoiders == transformed_image:
                    pattern_text = "".join(map(str, pattern))
                    label = (
                        f"{pattern_text[:2]}-{pattern_text[2]}"
                        if adjacent == "left"
                        else f"{pattern_text[0]}-{pattern_text[1:]}"
                    )
                    matches.append(f"{transform_name}:{label}")
    longest = tuple(range(n + 1, 0, -1))
    domain_transforms = {
        "w": lambda item: item,
        "inverse(w)": inverse,
        "w0*w": lambda item: compose(longest, item),
        "w*w0": lambda item: compose(item, longest),
        "w0*w*w0": lambda item: compose(longest, compose(item, longest)),
    }
    cycle_matches: list[str] = []
    for label, transform in domain_transforms.items():
        images_by_partition: dict[tuple[tuple[int, ...], ...], set[Permutation]] = {}
        for domain, target in phi_map.items():
            partition = cycle_partition(transform(domain))
            images_by_partition.setdefault(partition, set()).add(target)
        if len(images_by_partition) == len(image) and all(
            len(targets) == 1 for targets in images_by_partition.values()
        ):
            cycle_matches.append(label)
    return {
        "case": case["case"],
        "rank": n,
        "permutation_size": n + 1,
        "phi_image_count": len(image),
        "vincular_avoidance_matches": matches,
        "cycle_partition_quotient_matches": cycle_matches,
        "phi_fiber_sizes": sorted(
            sum(target == image_item for target in phi_map.values())
            for image_item in image
        ),
        "descent_distribution": {
            str(number): sum(descents(item) == number for item in image)
            for number in range(n + 1)
        },
        "phi_image_permutations": [list(item) for item in sorted(image)],
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--data",
        type=Path,
        nargs="+",
        default=[REPO_ROOT / "data" / "pretorsion_residual_qpa.json"],
    )
    parser.add_argument("--summary-only", action="store_true")
    args = parser.parse_args()
    cases: dict[str, dict[str, Any]] = {}
    for path in args.data:
        payload = json.loads(path.read_text(encoding="utf-8"))
        cases.update({case["case"]: case for case in payload["cases"]})
    reports: list[dict[str, Any]] = []
    for n in (2, 3, 4, 5):
        names = [f"A{n}_linear_hereditary"]
        if n == 2:
            names.append("A2_hereditary")
        name = next((candidate for candidate in names if candidate in cases), None)
        if name is None:
            continue
        report = analyze_case(cases[name])
        reports.append(report)
        displayed = (
            {key: value for key, value in report.items() if key != "phi_image_permutations"}
            if args.summary_only
            else report
        )
        print(json.dumps(displayed, separators=(",", ":")))

    for previous, current in zip(reports, reports[1:]):
        previous_image = {
            tuple(item) for item in previous["phi_image_permutations"]
        }
        current_image = {
            tuple(item) for item in current["phi_image_permutations"]
        }
        reductions = {
            "delete_minimum": lambda item: tuple(value for value in item if value != 1),
            "delete_maximum": lambda item: tuple(
                value for value in item if value != len(item)
            ),
            "delete_first_position": lambda item: item[1:],
            "delete_last_position": lambda item: item[:-1],
        }
        diagnostics: dict[str, Any] = {}
        for label, reduction in reductions.items():
            reduced = [standardize_values(reduction(item)) for item in current_image]
            fibers = {
                target: sum(value == target for value in reduced)
                for target in previous_image
            }
            diagnostics[label] = {
                "lands_in_previous": all(item in previous_image for item in reduced),
                "surjective": set(reduced) == previous_image,
                "fiber_multiset": sorted(fibers.values()),
            }
        maximum_fibers = {
            parent: [
                child
                for child in current_image
                if standardize_values(
                    tuple(value for value in child if value != len(child))
                )
                == parent
            ]
            for parent in previous_image
        }
        diagnostics["bell_generating_tree"] = {
            "child_count_is_descents_plus_two": all(
                len(children) == descents(parent) + 2
                for parent, children in maximum_fibers.items()
            ),
            "one_new_block_child": all(
                sum(descents(child) == descents(parent) + 1 for child in children)
                == 1
                for parent, children in maximum_fibers.items()
            ),
            "remaining_children_preserve_descents": all(
                sum(descents(child) == descents(parent) for child in children)
                == descents(parent) + 1
                for parent, children in maximum_fibers.items()
            ),
        }
        print(
            json.dumps(
                {
                    "transition": f"{previous['case']}->{current['case']}",
                    "deletion_diagnostics": diagnostics,
                },
                separators=(",", ":"),
            )
        )

    images = [
        {tuple(item) for item in report["phi_image_permutations"]}
        for report in reports
    ]
    active_children: list[dict[Permutation, list[Permutation]]] = []
    for previous_image, current_image in zip(images, images[1:]):
        active_children.append(
            {
                parent: [
                    child
                    for child in current_image
                    if standardize_values(
                        tuple(value for value in child if value != len(child))
                    )
                    == parent
                ]
                for parent in previous_image
            }
        )
    for level in range(len(active_children) - 1):
        child_counts = {
            child: len(children)
            for child, children in active_children[level + 1].items()
        }
        failures = []
        for parent, children in active_children[level].items():
            label = len(children) - 1
            child_labels = sorted(child_counts[child] - 1 for child in children)
            expected = sorted([label] * label + [label + 1])
            if child_labels != expected:
                failures.append(
                    {
                        "parent": list(parent),
                        "label": label,
                        "child_labels": child_labels,
                        "expected": expected,
                    }
                )
        print(
            json.dumps(
                {
                    "bell_succession": (
                        f"{reports[level]['case']}->{reports[level + 1]['case']}"
                        f"->{reports[level + 2]['case']}"
                    ),
                    "passes": not failures,
                    "failure_count": len(failures),
                    "first_failures": failures[:5],
                },
                separators=(",", ":"),
            )
        )


if __name__ == "__main__":
    main()
