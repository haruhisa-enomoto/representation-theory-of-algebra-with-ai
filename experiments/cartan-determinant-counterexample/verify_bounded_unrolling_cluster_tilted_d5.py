#!/usr/bin/env python3
"""Exhaust the two-term cluster-tilted D5 bounded-unrolling boundary."""

from __future__ import annotations

import argparse
from collections import Counter
import itertools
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


VERTICES = ("c", "x", "y", "z", "t")
ARROWS = (
    ("c", "x", "a"),
    ("x", "z", "b"),
    ("c", "y", "d"),
    ("y", "z", "e"),
    ("z", "c", "f"),
    ("z", "t", "g"),
)


def determinant(matrix):
    """Fraction-free Bareiss determinant."""
    size = len(matrix)
    if size == 0:
        return 1
    work = [row[:] for row in matrix]
    sign = 1
    previous = 1
    for pivot_index in range(size - 1):
        if work[pivot_index][pivot_index] == 0:
            swap = next(
                (
                    row
                    for row in range(pivot_index + 1, size)
                    if work[row][pivot_index] != 0
                ),
                None,
            )
            if swap is None:
                return 0
            work[pivot_index], work[swap] = work[swap], work[pivot_index]
            sign *= -1
        pivot = work[pivot_index][pivot_index]
        for row in range(pivot_index + 1, size):
            for column in range(pivot_index + 1, size):
                numerator = (
                    work[row][column] * pivot
                    - work[row][pivot_index] * work[pivot_index][column]
                )
                assert numerator % previous == 0
                work[row][column] = numerator // previous
        previous = pivot
    return sign * work[-1][-1]


def build_host():
    parent = qpa.PathAlgebra(
        qpa.Field.prime(3), qpa.Quiver(list(VERTICES), list(ARROWS))
    )
    arrow = {name: parent.generator(name) for _, _, name in ARROWS}
    relations = [
        arrow["b"] * arrow["f"],
        arrow["f"] * arrow["a"],
        arrow["e"] * arrow["f"],
        arrow["f"] * arrow["d"],
        arrow["a"] * arrow["b"] + arrow["d"] * arrow["e"],
    ]
    quotient = parent.quotient(relations)
    assert quotient.dimension() == "15"
    return quotient, qpa.QuiverAlgebra.from_quotient_algebra(quotient)


def build_unrolling():
    field = qpa.Field.prime(3)
    vertices = [f"{vertex}_{degree}" for degree in range(2) for vertex in VERTICES]
    arrows = []
    for degree in range(2):
        arrows.extend(
            (f"{source}_{degree}", f"{target}_{degree}", f"{name}_{degree}")
            for source, target, name in ARROWS
        )
    arrows.extend(
        (f"{vertex}_0", f"{vertex}_1", f"{vertex}u") for vertex in VERTICES
    )
    parent = qpa.PathAlgebra(field, qpa.Quiver(vertices, arrows))
    arrow = {name: parent.generator(name) for _, _, name in arrows}
    relations = []
    for degree in range(2):
        relations.extend(
            (
                arrow[f"b_{degree}"] * arrow[f"f_{degree}"],
                arrow[f"f_{degree}"] * arrow[f"a_{degree}"],
                arrow[f"e_{degree}"] * arrow[f"f_{degree}"],
                arrow[f"f_{degree}"] * arrow[f"d_{degree}"],
                arrow[f"a_{degree}"] * arrow[f"b_{degree}"]
                + arrow[f"d_{degree}"] * arrow[f"e_{degree}"],
            )
        )
    for source, target, name in ARROWS:
        relations.append(
            arrow[f"{name}_0"] * arrow[f"{target}u"]
            - arrow[f"{source}u"] * arrow[f"{name}_1"]
        )
    quotient = parent.quotient(relations)
    assert quotient.dimension() == "45"
    return quotient


def integer_matrix(matrix):
    return [[entry.representative for entry in row] for row in matrix]


def complex_module(ambient, terms, differential=None):
    dimensions = []
    actions = []
    for degree in range(2):
        term = terms.get(degree)
        if term is None:
            dimensions.extend((0,) * len(VERTICES))
            continue
        dimensions.extend(term.dimension_vector)
        for (_, _, name), matrix in zip(ARROWS, term.arrow_matrices, strict=True):
            entries = integer_matrix(matrix)
            if any(entry for row in entries for entry in row):
                actions.append((f"{name}_{degree}", entries))
    if differential is not None:
        for vertex, matrix in zip(VERTICES, differential.vertex_matrices, strict=True):
            entries = integer_matrix(matrix)
            if any(entry for row in entries for entry in row):
                actions.append((f"{vertex}u", entries))
    return ambient.module_from_integer_matrices(dimensions, actions)


def presentation_complex(ambient, module):
    cover = module.projective_cover()
    kernel = cover.kernel()
    if kernel.is_zero:
        return complex_module(ambient, {1: cover.source})
    kernel_cover = kernel.projective_cover()
    differential = kernel_cover.compose(cover.kernel_inclusion())
    return complex_module(
        ambient, {0: kernel_cover.source, 1: cover.source}, differential
    )


def hom_matrix(modules):
    return [
        [len(source.hom_basis_to(target)) for target in modules]
        for source in modules
    ]


def compatible_subsets(vertices, compatible, target_size=None):
    def extend(prefix, candidates):
        if target_size is None and prefix:
            yield prefix
        if target_size is not None and len(prefix) == target_size:
            yield prefix
            return
        for offset, vertex in enumerate(candidates):
            if target_size is not None and len(prefix) + len(candidates) < target_size:
                return
            later = [
                candidate
                for candidate in candidates[offset + 1 :]
                if compatible[vertex][candidate]
            ]
            yield from extend(prefix + (vertex,), later)

    yield from extend((), list(vertices))


def classify_endomorphism(modules, conversion_bound=10, class_bound=256):
    converted = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(
        modules, conversion_bound
    )
    if converted.relations_may_be_incomplete:
        return ("incomplete_relations", None)
    quotient = converted.quotient_algebra
    assert quotient is not None
    unresolved = None
    finite_dimensions = []
    for simple_index, simple in enumerate(quotient.simple_modules()):
        behavior = projective_resolution_via_summands(simple, class_bound)
        if isinstance(behavior, InfiniteSummandCycle):
            return (
                "infinite_global_dimension",
                (simple_index, behavior.explored_classes, int(quotient.dimension())),
            )
        if isinstance(behavior, UnresolvedSummandResolution):
            unresolved = (simple_index, behavior.explored_classes)
        else:
            assert isinstance(behavior, FiniteSummandResolution)
            finite_dimensions.append(behavior.degree)
    if unresolved is not None:
        return ("unresolved_class_bound", unresolved)
    return (
        "finite_global_dimension",
        (max(finite_dimensions, default=0), int(quotient.dimension())),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--conversion-bound", type=int, default=10)
    parser.add_argument("--class-bound", type=int, default=256)
    args = parser.parse_args()
    host, host_category = build_host()
    modules = host_category.all_indec_modules_of_length_at_most(6)
    assert len(modules) == 20
    assert all(module.is_tau_rigid for module in modules)
    ambient = build_unrolling()
    atom_projectives = host.indecomposable_projectives()
    ambient_projectives = ambient.indecomposable_projectives()
    disks = ambient_projectives[:5]

    pool_labels = [f"M{index}" for index in range(20)] + [
        f"P{index}[1]" for index in range(5)
    ]
    pool = [presentation_complex(ambient, module) for module in modules]
    pool.extend(complex_module(ambient, {0: projective}) for projective in atom_projectives)
    assert len(pool) == 25
    for label, module in zip(pool_labels, pool, strict=True):
        assert len(module.decompose()) == 1
        assert module.ext1(module).dimension == 0

    compatible = [[False] * 25 for _ in range(25)]
    for left in range(25):
        for right in range(left + 1):
            value = (
                left != right
                and pool[left].ext1(pool[right]).dimension == 0
                and pool[right].ext1(pool[left]).dimension == 0
            )
            compatible[left][right] = value
            compatible[right][left] = value
    clusters = list(compatible_subsets(range(25), compatible, target_size=5))
    assert len(clusters) == 182

    catalog = disks + pool
    catalog_hom = hom_matrix(catalog)
    determinant_counts = Counter()
    negative = []
    disk_sets = [
        subset
        for size in range(6)
        for subset in itertools.combinations(range(5), size)
    ]
    for cluster in clusters:
        pool_indices = tuple(5 + index for index in cluster)
        for disk_set in disk_sets:
            selected = tuple(disk_set) + pool_indices
            matrix = [[catalog_hom[i][j] for j in selected] for i in selected]
            value = determinant(matrix)
            determinant_counts[value] += 1
            if value == -1:
                negative.append(
                    {
                        "cluster": [pool_labels[index] for index in cluster],
                        "disks": list(disk_set),
                        "selected": selected,
                        "cartan": matrix,
                    }
                )
    assert not negative

    face_counts = Counter()
    face_determinant_counts = Counter()
    face_negative_counts = Counter()
    face_negative = []
    for face in compatible_subsets(range(25), compatible):
        face_counts[len(face)] += 1
        pool_indices = tuple(5 + index for index in face)
        for disk_set in disk_sets:
            if len(face) + len(disk_set) < 2:
                continue
            selected = tuple(disk_set) + pool_indices
            matrix = [[catalog_hom[i][j] for j in selected] for i in selected]
            value = determinant(matrix)
            face_determinant_counts[value] += 1
            if value == -1:
                face_negative_counts[len(selected)] += 1
                face_negative.append(
                    {
                        "face": face,
                        "face_labels": [pool_labels[index] for index in face],
                        "disks": disk_set,
                        "selected": selected,
                        "cartan": matrix,
                    }
                )
    classifications = Counter()
    classifications_by_rank = Counter()
    max_cycle_classes = 0
    for number, record in enumerate(face_negative, start=1):
        selected_modules = [catalog[index] for index in record["selected"]]
        status, detail = classify_endomorphism(
            selected_modules, args.conversion_bound, args.class_bound
        )
        classifications[status] += 1
        classifications_by_rank[len(record["selected"]), status] += 1
        assert status == "infinite_global_dimension", (number, status, detail, record)
        max_cycle_classes = max(max_cycle_classes, detail[1])

    with (REPOSITORY_ROOT / "pyproject.toml").open("rb") as handle:
        qpa_version = tomllib.load(handle)["project"]["version"]
    result = {
        "engine": "qpa Python binding",
        "qpa_version": qpa_version,
        "field": "GF(3)",
        "module_side": "right",
        "host_dimension": int(host.dimension()),
        "ambient_dimension": int(ambient.dimension()),
        "indecomposable_host_modules": len(modules),
        "two_term_presilting_atoms": len(pool),
        "full_clusters": len(clusters),
        "full_cluster_determinants": dict(sorted(determinant_counts.items())),
        "face_counts": dict(sorted(face_counts.items())),
        "all_boundary_determinants": dict(sorted(face_determinant_counts.items())),
        "negative_counts_by_rank": dict(sorted(face_negative_counts.items())),
        "negative_total": len(face_negative),
        "classifications": dict(classifications),
        "classifications_by_rank": {
            f"{rank}:{status}": count
            for (rank, status), count in sorted(classifications_by_rank.items())
        },
        "maximum_cycle_classes": max_cycle_classes,
        "conversion_bound": args.conversion_bound,
        "class_bound": args.class_bound,
    }
    encoded = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(encoded)
    else:
        print(encoded, end="")


if __name__ == "__main__":
    main()
