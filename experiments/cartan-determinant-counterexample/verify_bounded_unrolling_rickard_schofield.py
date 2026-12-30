#!/usr/bin/env python3
"""Verify two noncompletable bounded-unrolling inputs.

The three-term complex is the minimal projective resolution of the
Rickard--Schofield exceptional simple over the nine-dimensional algebra
1 -> 2 => 3 -> 1 with relations ab=cd=da=0.  The exact base scopes
``(length,start)=(2,0),(3,0),(3,1)`` control every longer padding by the
triangular-extension argument recorded in the owning thread note.
The optional Liu--Zhou input is the directed three-vertex example whose
minimal projective resolution gives only determinant-positive boundaries.
"""

from __future__ import annotations

import argparse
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


VERTICES = ("v1", "v2", "v3")
ARROWS = (
    ("v1", "v2", "a"),
    ("v2", "v3", "b"),
    ("v2", "v3", "c"),
    ("v3", "v1", "d"),
)
ATOM_KIND = "rickard-schofield"
N = 2
START = 0


def determinant(matrix):
    if not matrix:
        return 1
    size = len(matrix)
    work = [row[:] for row in matrix]
    previous = 1
    sign = 1
    for pivot_index in range(size - 1):
        if work[pivot_index][pivot_index] == 0:
            swap = next(
                (
                    row
                    for row in range(pivot_index + 1, size)
                    if work[row][pivot_index]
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


def build_atom():
    parent = qpa.PathAlgebra(
        qpa.Field.prime(3), qpa.Quiver(list(VERTICES), list(ARROWS))
    )
    arrow = {name: parent.generator(name) for _, _, name in ARROWS}
    if ATOM_KIND == "rickard-schofield":
        relations = [
            arrow["a"] * arrow["b"],
            arrow["c"] * arrow["d"],
            arrow["d"] * arrow["a"],
        ]
    else:
        relations = [arrow["x1"] * arrow["x2"], arrow["y1"] * arrow["y2"]]
    quotient = parent.quotient(relations)
    assert quotient.dimension() == "9"
    if ATOM_KIND == "rickard-schofield":
        module = quotient.module_from_integer_matrices([1, 0, 0], [])
    else:
        module = quotient.module_from_integer_matrices(
            [1, 1, 1], [("x1", [[1]]), ("y2", [[1]])]
        )
    assert module.projective_dimension(3) == 2
    assert module.ext1(module).dimension == 0
    assert module.first_syzygy().ext1(module).dimension == 0
    assert len(module.decompose()) == 1
    return quotient, module


def build_unrolling():
    field = qpa.Field.prime(3)
    vertices = [
        f"{vertex}_{degree}" for degree in range(N + 1) for vertex in VERTICES
    ]
    arrows = []
    for degree in range(N + 1):
        arrows.extend(
            (f"{source}_{degree}", f"{target}_{degree}", f"{name}_{degree}")
            for source, target, name in ARROWS
        )
    for degree in range(N):
        arrows.extend(
            (
                f"{vertex}_{degree}",
                f"{vertex}_{degree + 1}",
                f"{vertex}u{degree}",
            )
            for vertex in VERTICES
        )
    parent = qpa.PathAlgebra(field, qpa.Quiver(vertices, arrows))
    arrow = {name: parent.generator(name) for _, _, name in arrows}
    relations = []
    for degree in range(N + 1):
        if ATOM_KIND == "rickard-schofield":
            relations.extend(
                (
                    arrow[f"a_{degree}"] * arrow[f"b_{degree}"],
                    arrow[f"c_{degree}"] * arrow[f"d_{degree}"],
                    arrow[f"d_{degree}"] * arrow[f"a_{degree}"],
                )
            )
        else:
            relations.extend(
                (
                    arrow[f"x1_{degree}"] * arrow[f"x2_{degree}"],
                    arrow[f"y1_{degree}"] * arrow[f"y2_{degree}"],
                )
            )
    for degree in range(N):
        for source, target, name in ARROWS:
            relations.append(
                arrow[f"{name}_{degree}"] * arrow[f"{target}u{degree}"]
                - arrow[f"{source}u{degree}"] * arrow[f"{name}_{degree + 1}"]
            )
    for vertex in VERTICES:
        for degree in range(N - 1):
            relations.append(
                arrow[f"{vertex}u{degree}"] * arrow[f"{vertex}u{degree + 1}"]
            )
    quotient = parent.quotient(relations)
    assert quotient.dimension() == str(9 * (2 * N + 1))
    return quotient


def integer_matrix(matrix):
    return [[entry.representative for entry in row] for row in matrix]


def resolution_complex(ambient, module):
    cover0 = module.projective_cover()
    syzygy1 = cover0.kernel()
    cover1 = syzygy1.projective_cover()
    differential1 = cover1.compose(cover0.kernel_inclusion())
    syzygy2 = cover1.kernel()
    cover2 = syzygy2.projective_cover()
    differential2 = cover2.compose(cover1.kernel_inclusion())
    assert cover2.kernel().is_zero
    terms = {
        START: cover2.source,
        START + 1: cover1.source,
        START + 2: cover0.source,
    }
    differentials = {START: differential2, START + 1: differential1}

    dimensions = []
    actions = []
    for degree in range(N + 1):
        term = terms.get(degree)
        if term is None:
            dimensions.extend((0,) * len(VERTICES))
            continue
        dimensions.extend(term.dimension_vector)
        for (_, _, name), matrix in zip(ARROWS, term.arrow_matrices, strict=True):
            entries = integer_matrix(matrix)
            if any(entry for row in entries for entry in row):
                actions.append((f"{name}_{degree}", entries))
    for degree, differential in differentials.items():
        for vertex, matrix in zip(VERTICES, differential.vertex_matrices, strict=True):
            entries = integer_matrix(matrix)
            if any(entry for row in entries for entry in row):
                actions.append((f"{vertex}u{degree}", entries))
    return ambient.module_from_integer_matrices(dimensions, actions)


def hom_matrix(modules):
    return [
        [len(source.hom_basis_to(target)) for target in modules]
        for source in modules
    ]


def ext_dimension(source, target, degree):
    return source.nth_syzygy(degree - 1).ext1(target).dimension


def classify_endomorphism(modules, conversion_bound=10, class_bound=256):
    converted = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(
        modules, conversion_bound
    )
    assert converted.relations_may_be_incomplete is False
    quotient = converted.quotient_algebra
    assert quotient is not None
    outcomes = []
    finite_dimensions = []
    for simple_index, simple in enumerate(quotient.simple_modules()):
        behavior = projective_resolution_via_summands(simple, class_bound)
        if isinstance(behavior, FiniteSummandResolution):
            finite_dimensions.append(behavior.degree)
            outcomes.append((simple_index, "finite", behavior.degree))
        elif isinstance(behavior, InfiniteSummandCycle):
            outcomes.append(
                (simple_index, "infinite_cycle", behavior.explored_classes)
            )
        else:
            assert isinstance(behavior, UnresolvedSummandResolution)
            outcomes.append(
                (simple_index, "unresolved", behavior.explored_classes)
            )
    if all(status == "finite" for _, status, _ in outcomes):
        status = ("FINITE_GLOBAL_DIMENSION", max(finite_dimensions, default=0))
    elif any(status == "infinite_cycle" for _, status, _ in outcomes):
        status = ("infinite_global_dimension", None)
    else:
        status = ("unresolved", None)
    return {
        "status": status,
        "dimension": int(quotient.dimension()),
        "cartan": [
            list(map(int, projective.dimension_vector))
            for projective in quotient.indecomposable_projectives()
        ],
        "outcomes": outcomes,
    }


def main():
    global N, START, ATOM_KIND, ARROWS
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--atom",
        choices=("rickard-schofield", "liu-zhou"),
        default="rickard-schofield",
    )
    parser.add_argument("--length", type=int, default=2)
    parser.add_argument("--start", type=int, default=0)
    parser.add_argument("--conversion-bound", type=int, default=10)
    parser.add_argument("--class-bound", type=int, default=256)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    ATOM_KIND = args.atom
    if ATOM_KIND == "liu-zhou":
        ARROWS = (
            ("v1", "v2", "x1"),
            ("v1", "v2", "y1"),
            ("v2", "v3", "x2"),
            ("v2", "v3", "y2"),
        )
    N = args.length
    START = args.start
    if N < 2 or START < 0 or START + 2 > N:
        parser.error("require length >= 2 and 0 <= start <= length-2")

    atom, exceptional = build_atom()
    ambient = build_unrolling()
    complex_object = resolution_complex(ambient, exceptional)
    assert complex_object.projective_dimension(N + 1) is not None
    assert len(complex_object.decompose()) == 1
    ambient_projectives = ambient.indecomposable_projectives()
    compatible_projectives = [
        projective
        for projective in ambient_projectives
        if all(
            ext_dimension(complex_object, projective, degree) == 0
            for degree in range(1, N + 1)
        )
    ]
    compatible_projective_indices = [
        index
        for index, projective in enumerate(ambient_projectives)
        if projective in compatible_projectives
    ]
    catalog = compatible_projectives + [complex_object]
    labels = [f"Q{index}" for index in compatible_projective_indices] + ["X"]

    atom_cartan = hom_matrix(atom.indecomposable_projectives())
    if ATOM_KIND == "rickard-schofield":
        assert atom_cartan == [[1, 1, 1], [1, 1, 0], [1, 2, 1]]
        assert determinant(atom_cartan) == 1
    else:
        assert determinant(atom_cartan) == 1
    ambient_cartan_determinant = determinant(hom_matrix(ambient_projectives))
    assert ambient_cartan_determinant == 1
    assert len(complex_object.hom_basis_to(complex_object)) == 1
    nonzero_ext = [
        (labels[i], labels[j], degree, ext_dimension(source, target, degree))
        for i, source in enumerate(catalog)
        for j, target in enumerate(catalog)
        for degree in range(1, N + 1)
        if ext_dimension(source, target, degree)
    ]
    assert not nonzero_ext

    full_hom = hom_matrix(catalog)
    negatives = []
    distribution = {}
    boundary_rank = len(compatible_projectives)
    for size in range(boundary_rank + 1):
        for disk_set in itertools.combinations(range(boundary_rank), size):
            for include_x in (False, True):
                selected = tuple(disk_set) + ((boundary_rank,) if include_x else ())
                if len(selected) < 2:
                    continue
                matrix = [[full_hom[i][j] for j in selected] for i in selected]
                value = determinant(matrix)
                distribution[value] = distribution.get(value, 0) + 1
                if value == -1:
                    negatives.append(
                        ([labels[index] for index in selected], selected, matrix)
                    )
    classification_counts = {}
    max_cycle_classes = 0
    for record in negatives:
        labels_record, selected, matrix = record
        classification = classify_endomorphism(
            [catalog[index] for index in selected],
            args.conversion_bound,
            args.class_bound,
        )
        assert determinant(classification["cartan"]) == -1
        status = classification["status"][0]
        classification_counts[status] = classification_counts.get(status, 0) + 1
        assert status == "infinite_global_dimension", (
            labels_record,
            matrix,
            classification,
        )
        max_cycle_classes = max(
            max_cycle_classes,
            max(
                explored
                for _, outcome, explored in classification["outcomes"]
                if outcome == "infinite_cycle"
            ),
        )

    with (REPOSITORY_ROOT / "pyproject.toml").open("rb") as handle:
        qpa_version = tomllib.load(handle)["project"]["version"]
    result = {
        "engine": "qpa Python binding",
        "qpa_version": qpa_version,
        "field": "GF(3)",
        "module_side": "right",
        "path_products": "QPA left-to-right traversal convention",
        "atom": ATOM_KIND,
        "line_length": N,
        "complex_start": START,
        "host_dimension": int(atom.dimension()),
        "ambient_dimension": int(ambient.dimension()),
        "ambient_cartan_determinant": ambient_cartan_determinant,
        "exceptional_module_projective_dimension": exceptional.projective_dimension(3),
        "compatible_projective_indices": compatible_projective_indices,
        "selection_determinants": dict(sorted(distribution.items())),
        "negative_total": len(negatives),
        "classifications": classification_counts,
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
