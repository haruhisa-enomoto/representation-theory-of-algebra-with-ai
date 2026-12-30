#!/usr/bin/env python3
"""Test the rank-two singular atom under a bounded Chang--Tang unrolling.

The atom is the radical-square-zero algebra with one arrow a -> b and two
arrows b -> a.  We realize its indecomposable minimal complexes with connected
support and one indecomposable projective in each occupied degree as modules
over the three-layer tensor algebra, impose Ext vanishing in both positive
degrees, and inspect all partial basic sums from this finite structured pool.
"""

from __future__ import annotations

import argparse
from collections import Counter
import json
from pathlib import Path
import sys
import tomllib

import qpa


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPOSITORY_ROOT))

from lib.ar_map_qpa import (  # noqa: E402
    FiniteSummandResolution,
    InfiniteSummandCycle,
    UnresolvedSummandResolution,
    projective_resolution_via_summands,
)


ATOM_VERTICES = ("a", "b")
ATOM_ARROWS = (
    ("a", "b", "x"),
    ("b", "a", "y"),
    ("b", "a", "z"),
)


def determinant(matrix: list[list[int]]) -> int:
    if not matrix:
        return 1
    return sum(
        (-1) ** column
        * matrix[0][column]
        * determinant([row[:column] + row[column + 1 :] for row in matrix[1:]])
        for column in range(len(matrix))
    )


def integer_matrix(matrix) -> list[list[int]]:
    return [[0 if entry.is_zero else 1 for entry in row] for row in matrix]


def sum_maps(maps):
    answer = maps[0]
    for mapping in maps[1:]:
        answer = answer.add(mapping)
    return answer


def nonzero_maps(source, target):
    basis = source.hom_basis_to(target)
    return [
        (
            mask,
            sum_maps(
                [mapping for index, mapping in enumerate(basis) if mask >> index & 1]
            ),
        )
        for mask in range(1, 1 << len(basis))
    ]


def build_atom():
    field = qpa.Field.prime(2)
    parent = qpa.PathAlgebra(field, qpa.Quiver(list(ATOM_VERTICES), list(ATOM_ARROWS)))
    generators = {name: parent.generator(name) for _, _, name in ATOM_ARROWS}
    relations = [generators["x"] * generators[reverse] for reverse in ("y", "z")] + [
        generators[reverse] * generators["x"] for reverse in ("y", "z")
    ]
    quotient = parent.quotient(relations)
    assert quotient.dimension() == "5"
    return quotient


def build_three_layer_tensor():
    field = qpa.Field.prime(2)
    vertices = [f"{vertex}_{degree}" for degree in range(3) for vertex in ATOM_VERTICES]
    arrows = []
    for degree in range(3):
        arrows.extend(
            (f"{source}_{degree}", f"{target}_{degree}", f"{name}_{degree}")
            for source, target, name in ATOM_ARROWS
        )
    for degree in range(2):
        arrows.extend(
            (
                f"{vertex}_{degree}",
                f"{vertex}_{degree + 1}",
                f"{vertex}t_{degree}",
            )
            for vertex in ATOM_VERTICES
        )

    parent = qpa.PathAlgebra(field, qpa.Quiver(vertices, arrows))
    generators = {name: parent.generator(name) for _, _, name in arrows}
    relations = []
    for degree in range(3):
        for reverse in ("y", "z"):
            relations.extend(
                (
                    generators[f"x_{degree}"] * generators[f"{reverse}_{degree}"],
                    generators[f"{reverse}_{degree}"] * generators[f"x_{degree}"],
                )
            )
    relations.extend(
        (
            generators["at_0"] * generators["at_1"],
            generators["bt_0"] * generators["bt_1"],
        )
    )
    for degree in range(2):
        relations.append(
            generators[f"x_{degree}"] * generators[f"bt_{degree}"]
            - generators[f"at_{degree}"] * generators[f"x_{degree + 1}"]
        )
        for reverse in ("y", "z"):
            relations.append(
                generators[f"{reverse}_{degree}"] * generators[f"at_{degree}"]
                - generators[f"bt_{degree}"] * generators[f"{reverse}_{degree + 1}"]
            )
    quotient = parent.quotient(relations)
    assert quotient.dimension() == "25"
    return quotient


def complex_module(ambient, atom_projectives, terms, differentials):
    dimensions = []
    actions = []
    for degree in range(3):
        projective_type = terms.get(degree)
        if projective_type is None:
            dimensions.extend((0, 0))
            continue
        projective = atom_projectives[projective_type]
        dimensions.extend(projective.dimension_vector)
        for name, matrix in zip(
            ("x", "y", "z"), projective.arrow_matrices, strict=True
        ):
            entries = integer_matrix(matrix)
            if any(entry for row in entries for entry in row):
                actions.append((f"{name}_{degree}", entries))

    for degree, differential in differentials.items():
        for vertex, matrix in zip(
            ATOM_VERTICES, differential.vertex_matrices, strict=True
        ):
            entries = integer_matrix(matrix)
            if any(entry for row in entries for entry in row):
                actions.append((f"{vertex}t_{degree}", entries))
    return ambient.module_from_integer_matrices(dimensions, actions)


def structured_pool(ambient, atom_projectives):
    pool = {}
    for degree in range(3):
        for projective_type in range(2):
            pool[f"P{projective_type}[{degree}]"] = complex_module(
                ambient, atom_projectives, {degree: projective_type}, {}
            )

    for degree in range(2):
        for source_type in range(2):
            target_type = 1 - source_type
            for mask, differential in nonzero_maps(
                atom_projectives[source_type], atom_projectives[target_type]
            ):
                pool[f"P{source_type}->{target_type}[{degree};{mask}]"] = (
                    complex_module(
                        ambient,
                        atom_projectives,
                        {degree: source_type, degree + 1: target_type},
                        {degree: differential},
                    )
                )

    for source_type in range(2):
        middle_type = 1 - source_type
        for first_mask, first in nonzero_maps(
            atom_projectives[source_type], atom_projectives[middle_type]
        ):
            for second_mask, second in nonzero_maps(
                atom_projectives[middle_type], atom_projectives[source_type]
            ):
                pool[
                    f"P{source_type}->{middle_type}->{source_type}"
                    f"[{first_mask},{second_mask}]"
                ] = complex_module(
                    ambient,
                    atom_projectives,
                    {0: source_type, 1: middle_type, 2: source_type},
                    {0: first, 1: second},
                )
    assert len(pool) == 20
    return pool


def ext_dimension(source, target, degree: int) -> int:
    assert degree in (1, 2)
    if degree == 1:
        return source.ext1(target).dimension
    return source.first_syzygy().ext1(target).dimension


def hom_matrix(modules) -> list[list[int]]:
    return [
        [len(source.hom_basis_to(target)) for target in modules] for source in modules
    ]


def all_compatible_subsets(labels, modules, compatible):
    def extend(prefix, candidates):
        for offset, index in enumerate(candidates):
            new_prefix = prefix + (index,)
            yield new_prefix
            yield from extend(
                new_prefix,
                [
                    later
                    for later in candidates[offset + 1 :]
                    if all(compatible[later][earlier] for earlier in new_prefix)
                ],
            )

    yield from extend((), list(range(len(labels))))


def classify_endomorphism(modules, conversion_bound: int, class_bound: int):
    converted = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(
        modules, conversion_bound
    )
    if converted.relations_may_be_incomplete:
        return {
            "status": "unresolved_incomplete_relations",
            "conversion_bound": conversion_bound,
        }
    quotient = converted.quotient_algebra
    if quotient is None:
        raise RuntimeError(
            "expected a quotient presentation of the endomorphism algebra"
        )

    outcomes = []
    finite_dimensions = []
    infinite_simple = None
    unresolved_simple = None
    for simple_index, simple in enumerate(quotient.simple_modules()):
        behavior = projective_resolution_via_summands(simple, class_bound)
        if isinstance(behavior, FiniteSummandResolution):
            outcome = {
                "simple_index": simple_index,
                "status": "finite",
                "projective_dimension": behavior.degree,
            }
            finite_dimensions.append(behavior.degree)
        elif isinstance(behavior, InfiniteSummandCycle):
            outcome = {
                "simple_index": simple_index,
                "status": "infinite_summand_cycle",
                "explored_classes": behavior.explored_classes,
            }
            if infinite_simple is None:
                infinite_simple = simple_index
        else:
            assert isinstance(behavior, UnresolvedSummandResolution)
            outcome = {
                "simple_index": simple_index,
                "status": "unresolved_class_bound",
                "explored_classes": behavior.explored_classes,
                "class_bound": class_bound,
            }
            if unresolved_simple is None:
                unresolved_simple = simple_index
        outcomes.append(outcome)

    endomorphism_cartan = [
        list(map(int, projective.dimension_vector))
        for projective in quotient.indecomposable_projectives()
    ]
    assert determinant(endomorphism_cartan) == -1
    record = {
        "endomorphism_dimension": int(quotient.dimension()),
        "converted_cartan": endomorphism_cartan,
        "relations_complete_at_bound": conversion_bound,
        "simple_resolution_outcomes": outcomes,
    }
    if infinite_simple is not None:
        record.update(
            {
                "status": "infinite_global_dimension",
                "witness_simple_index": infinite_simple,
            }
        )
    elif unresolved_simple is not None:
        record.update(
            {
                "status": "unresolved_class_bound",
                "witness_simple_index": unresolved_simple,
            }
        )
    else:
        record.update(
            {
                "status": "finite_global_dimension",
                "global_dimension": max(finite_dimensions, default=0),
            }
        )
    return record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--conversion-bound", type=int, default=8)
    parser.add_argument("--class-bound", type=int, default=128)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.conversion_bound <= 0 or args.class_bound <= 0:
        parser.error("conversion and class bounds must be positive")

    atom = build_atom()
    atom_projectives = atom.indecomposable_projectives()
    atom_cartan = hom_matrix(atom_projectives)
    assert atom_cartan == [[1, 2], [1, 1]]
    assert determinant(atom_cartan) == -1

    ambient = build_three_layer_tensor()
    ambient_projectives = ambient.indecomposable_projectives()
    disks = ambient_projectives[:4]
    pool = structured_pool(ambient, atom_projectives)

    catalog_labels = [f"D{index}" for index in range(4)] + list(pool)
    catalog_modules = disks + list(pool.values())
    pool_summary = {}
    for label, module in pool.items():
        self_ext = [ext_dimension(module, module, degree) for degree in (1, 2)]
        pool_summary[label] = {
            "dimension_vector": list(module.dimension_vector),
            "projective_dimension": module.projective_dimension(3),
            "endomorphism_dimension": len(module.hom_basis_to(module)),
            "self_ext_dimensions": self_ext,
        }
        assert len(module.decompose()) == 1
        assert pool_summary[label]["endomorphism_dimension"] == 1

    compatible = [[False for _ in catalog_labels] for _ in catalog_labels]
    for left, left_module in enumerate(catalog_modules):
        for right in range(left + 1):
            right_module = catalog_modules[right]
            basic = not (
                left_module.dimension_vector == right_module.dimension_vector
                and left_module.isomorphic_to(right_module)
            )
            ext_zero = all(
                ext_dimension(source, target, degree) == 0
                for source, target in (
                    (left_module, right_module),
                    (right_module, left_module),
                )
                for degree in (1, 2)
            )
            value = basic and ext_zero
            compatible[left][right] = value
            compatible[right][left] = value

    eligible = [
        index
        for index, module in enumerate(catalog_modules)
        if all(ext_dimension(module, module, degree) == 0 for degree in (1, 2))
    ]
    eligible_labels = [catalog_labels[index] for index in eligible]
    eligible_modules = [catalog_modules[index] for index in eligible]
    eligible_compatible = [
        [compatible[left][right] for right in eligible] for left in eligible
    ]

    subset_counts = Counter()
    determinant_counts = Counter()
    negative_records = []
    maximum_size = 0
    for subset in all_compatible_subsets(
        eligible_labels, eligible_modules, eligible_compatible
    ):
        if len(subset) < 2:
            continue
        maximum_size = max(maximum_size, len(subset))
        modules = [eligible_modules[index] for index in subset]
        matrix = hom_matrix(modules)
        determinant_value = determinant(matrix)
        subset_counts[len(subset)] += 1
        determinant_counts[determinant_value] += 1
        if determinant_value == -1:
            negative_records.append(
                {
                    "labels": [eligible_labels[index] for index in subset],
                    "rank": len(subset),
                    "endomorphism_cartan": matrix,
                    "global_dimension_test": classify_endomorphism(
                        modules, args.conversion_bound, args.class_bound
                    ),
                }
            )

    full_rank_records = [record for record in negative_records if record["rank"] == 6]
    assert len(full_rank_records) == 9
    classification_counts = Counter(
        record["global_dimension_test"]["status"] for record in negative_records
    )

    qpa_root = Path(qpa.__file__).resolve().parents[2]
    with (qpa_root / "pyproject.toml").open("rb") as handle:
        qpa_version = tomllib.load(handle)["project"]["version"]
    result = {
        "backend": "qpa Python binding",
        "qpa_version": qpa_version,
        "field": "GF(2)",
        "module_side": "right",
        "path_product_convention": "left-to-right",
        "atom": {
            "description": "radical-square-zero one-forward/two-backward rank-two algebra",
            "dimension": 5,
            "cartan_matrix": atom_cartan,
            "cartan_determinant": -1,
            "global_dimension": "infinite (oriented two-cycles with radical square zero)",
        },
        "bounded_unrolling": {
            "description": "three-layer tensor presentation with radical-square-zero vertical line",
            "dimension": 25,
            "disk_projective_indices": [0, 1, 2, 3],
        },
        "pool_scope": (
            "all indecomposable minimal complexes with connected support in "
            "degrees 0,1,2, at most one indecomposable projective in each "
            "occupied degree, and nonzero differentials"
        ),
        "pool": pool_summary,
        "eligible_self_orthogonal_catalog_labels": eligible_labels,
        "compatible_subset_counts_by_rank": {
            str(rank): count for rank, count in sorted(subset_counts.items())
        },
        "endomorphism_cartan_determinant_counts": {
            str(value): count for value, count in sorted(determinant_counts.items())
        },
        "maximum_compatible_subset_rank": maximum_size,
        "negative_determinant_records": negative_records,
        "negative_determinant_count": len(negative_records),
        "negative_full_rank_count": len(full_rank_records),
        "negative_candidate_global_dimension_status_counts": dict(
            sorted(classification_counts.items())
        ),
        "conversion_bound": args.conversion_bound,
        "syzygy_summand_class_bound": args.class_bound,
    }
    encoded = json.dumps(result, indent=2, sort_keys=True) + "\n"
    print(encoded, end="")
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(encoded)


if __name__ == "__main__":
    main()
