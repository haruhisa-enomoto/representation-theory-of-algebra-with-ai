#!/usr/bin/env python3
"""Classify and search paired quadratic relation planes on the 2-by-2 cycle."""

from __future__ import annotations

import argparse
import itertools
import json
import sys
import time
from collections import Counter
from importlib.metadata import version
from pathlib import Path

import qpa


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from lib.boundedness_qpa import (  # noqa: E402
    mutually_orthogonal,
    self_orthogonal_closure,
)


ARROWS = (
    ("v0", "v1", "a"),
    ("v0", "v1", "b"),
    ("v1", "v0", "c"),
    ("v1", "v0", "d"),
)


def matrix(mask):
    return (
        (mask >> 0 & 1, mask >> 1 & 1),
        (mask >> 2 & 1, mask >> 3 & 1),
    )


def matrix_mask(value):
    return sum(
        value[row][column] << (2 * row + column)
        for row in range(2)
        for column in range(2)
    )


def matrix_product(left, right):
    return tuple(
        tuple(
            sum(
                left[row][middle] * right[middle][column]
                for middle in range(2)
            )
            % 2
            for column in range(2)
        )
        for row in range(2)
    )


def transpose(value):
    return tuple(
        tuple(value[column][row] for column in range(2)) for row in range(2)
    )


def determinant(value):
    return (
        value[0][0] * value[1][1] + value[0][1] * value[1][0]
    ) % 2


GL2 = tuple(matrix(mask) for mask in range(16) if determinant(matrix(mask)))


def plane(first, second):
    return frozenset((0, first, second, first ^ second))


def transform_mask(mask, left, right):
    return matrix_mask(
        matrix_product(matrix_product(left, matrix(mask)), transpose(right))
    )


def all_planes():
    planes = {
        plane(first, second)
        for first, second in itertools.combinations(range(1, 16), 2)
    }
    assert len(planes) == 35
    return sorted(planes, key=lambda value: tuple(sorted(value)))


def subspace_basis(space):
    """Return a deterministic GF(2)-basis of a subspace of GF(2)^4."""
    basis = []
    span = {0}
    for mask in sorted(space - {0}):
        if mask in span:
            continue
        basis.append(mask)
        span |= {value ^ mask for value in tuple(span)}
    assert span == set(space)
    return basis


def subspace_dimension(space):
    size = len(space)
    assert size > 0 and size & (size - 1) == 0
    return size.bit_length() - 1


def all_subspaces():
    spaces = {frozenset((0,)), frozenset(range(16))}
    spaces |= {frozenset((0, mask)) for mask in range(1, 16)}
    spaces |= set(all_planes())
    spaces |= {
        frozenset(
            mask
            for mask in range(16)
            if (mask & functional).bit_count() % 2 == 0
        )
        for functional in range(1, 16)
    }
    assert len(spaces) == 67
    assert Counter(subspace_dimension(space) for space in spaces) == {
        0: 1,
        1: 15,
        2: 35,
        3: 15,
        4: 1,
    }
    return sorted(
        spaces,
        key=lambda value: (subspace_dimension(value), tuple(sorted(value))),
    )


def orbit_representatives(left_spaces=None, right_spaces=None):
    if left_spaces is None:
        left_spaces = all_planes()
    if right_spaces is None:
        right_spaces = all_planes()
    unseen = {
        (left, right) for left in left_spaces for right in right_spaces
    }
    rows = []
    while unseen:
        representative = min(
            unseen,
            key=lambda pair: (
                tuple(sorted(pair[0])),
                tuple(sorted(pair[1])),
            ),
        )
        orbit = {
            (
                frozenset(
                    transform_mask(mask, left, right)
                    for mask in representative[0]
                ),
                frozenset(
                    transform_mask(mask, right, left)
                    for mask in representative[1]
                ),
            )
            for left, right in itertools.product(GL2, repeat=2)
        }
        unseen -= orbit
        rows.append((representative[0], representative[1], len(orbit)))
    assert sum(size for _, _, size in rows) == (
        len(left_spaces) * len(right_spaces)
    )
    if set(left_spaces) == set(all_planes()) and set(right_spaces) == set(
        all_planes()
    ):
        assert len(rows) == 58
    return rows


def paths(parent, length):
    current = [
        (name, target, parent.generator(name)) for _, target, name in ARROWS
    ]
    for _ in range(1, length):
        current = [
            (word + name, target, element * parent.generator(name))
            for word, middle, element in current
            for source, target, name in ARROWS
            if middle == source
        ]
    return dict((word, element) for word, _, element in current)


def relation(path_list, mask):
    answer = None
    for index, path in enumerate(path_list):
        if mask >> index & 1:
            answer = path if answer is None else answer + path
    assert answer is not None
    return answer


def build(left_plane, right_plane, loewy_cutoff=4):
    parent = qpa.PathAlgebra(
        qpa.Field.prime(2),
        qpa.Quiver(["v0", "v1"], list(ARROWS)),
    )
    table2 = paths(parent, 2)
    cutoff_paths = paths(parent, loewy_cutoff)
    left_paths = [table2[word] for word in ("ac", "ad", "bc", "bd")]
    right_paths = [table2[word] for word in ("ca", "cb", "da", "db")]
    relations = [
        relation(left_paths, mask)
        for mask in subspace_basis(left_plane)
    ]
    relations += [
        relation(right_paths, mask)
        for mask in subspace_basis(right_plane)
    ]
    relations += list(cutoff_paths.values())
    return parent.quotient(relations)


def append(modules, labels, label, module):
    if module.is_zero:
        return
    for old in modules:
        if (
            old.dimension_vector == module.dimension_vector
            and old.isomorphic_to(module)
        ):
            return
    modules.append(module)
    labels.append(label)


def syzygy_chain(module, degrees):
    answer = []
    current = module
    for _ in range(degrees):
        answer.append(current)
        if not current.is_zero:
            current = current.first_syzygy()
    return answer


def profile(source_chain, target):
    return [
        0 if source.is_zero else source.ext1(target).dimension
        for source in source_chain
    ]


def maximum_clique(vertices, adjacency):
    best = []

    def expand(clique, candidates):
        nonlocal best
        if len(clique) + len(candidates) <= len(best):
            return
        while candidates:
            vertex = candidates.pop()
            next_clique = clique + [vertex]
            if len(next_clique) > len(best):
                best = next_clique
            expand(
                next_clique,
                [other for other in candidates if other in adjacency[vertex]],
            )

    expand([], list(vertices))
    return best


def search(quotient, module_bound, projective_dimension_bound=4):
    simples = quotient.simple_modules()
    projective_dimensions = [
        simple.projective_dimension(projective_dimension_bound)
        for simple in simples
    ]
    assert all(isinstance(value, int) for value in projective_dimensions)
    global_dimension = max(projective_dimensions)
    algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
    started = time.perf_counter()
    modules = algebra.all_indec_modules_of_length_at_most(module_bound)
    enumeration_seconds = time.perf_counter() - started
    labels = [f"M{index}" for index in range(len(modules))]
    for prefix, family in (
        ("P", quotient.indecomposable_projectives()),
        ("I", quotient.indecomposable_injectives()),
    ):
        for index, module in enumerate(family):
            append(modules, labels, f"{prefix}{index}", module)
    for index, simple in enumerate(simples):
        append(modules, labels, f"tauS{index}", simple.d_tr())
        append(modules, labels, f"tau^-S{index}", simple.tr_d())

    chains = [
        syzygy_chain(module, global_dimension) for module in modules
    ]
    self_orthogonal = [
        index
        for index, module in enumerate(modules)
        if not any(profile(chains[index], module))
    ]
    adjacency = {index: set() for index in self_orthogonal}
    for left, right in itertools.combinations(self_orthogonal, 2):
        if any(profile(chains[left], modules[right])):
            continue
        if any(profile(chains[right], modules[left])):
            continue
        adjacency[left].add(right)
        adjacency[right].add(left)
    clique = maximum_clique(self_orthogonal, adjacency)
    return {
        "simple_projective_dimensions": projective_dimensions,
        "indecomposables_with_completion": len(modules),
        "enumeration_seconds": round(enumeration_seconds, 3),
        "self_orthogonal": [
            {
                "label": labels[index],
                "dimension_vector": modules[index].dimension_vector,
            }
            for index in self_orthogonal
        ],
        "compatible_edges": [
            [labels[left], labels[right]]
            for left, right in itertools.combinations(self_orthogonal, 2)
            if right in adjacency[left]
        ],
        "maximum_clique": len(clique),
        "clique": [
            {
                "label": labels[index],
                "dimension_vector": modules[index].dimension_vector,
            }
            for index in clique
        ],
    }


def universal_middle(source, target):
    ext = source.ext1(target)
    assert ext.dimension > 0
    target_sum = qpa.MatrixModule.direct_sum([target] * ext.dimension)
    assert target_sum is not None
    inclusions = target_sum.direct_sum_inclusions()
    terms = [
        basis.compose(inclusion)
        for basis, inclusion in zip(ext.basis, inclusions)
    ]
    cocycle = terms[0]
    for term in terms[1:]:
        cocycle = cocycle.add(term)
    pushout = ext.syzygy_inclusion.push_out_with(cocycle)
    if pushout is None:
        raise RuntimeError("universal extension pushout failed")
    return ext.dimension, pushout[0].range


def universal_extension_search(quotient):
    """Probe two exact universal-extension rounds in the (0,4) orbit."""
    algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
    modules = algebra.all_indec_modules_of_length_at_most(5)
    labels = [f"M{index}" for index in range(len(modules))]
    for prefix, family in (
        ("P", quotient.indecomposable_projectives()),
        ("I", quotient.indecomposable_injectives()),
    ):
        for index, module in enumerate(family):
            append(modules, labels, f"{prefix}{index}", module)
    for index, simple in enumerate(quotient.simple_modules()):
        append(modules, labels, f"tauS{index}", simple.d_tr())
        append(modules, labels, f"tau^-S{index}", simple.tr_d())

    chains = [syzygy_chain(module, 2) for module in modules]
    rigid_indices = [
        index
        for index, module in enumerate(modules)
        if not any(profile(chains[index], module))
    ]
    pool = [modules[index] for index in rigid_indices]
    pool_labels = [labels[index] for index in rigid_indices]
    assert pool_labels == [
        "M0",
        "M8",
        "M20",
        "M125",
        "P0",
        "I0",
        "tauS1",
        "tau^-S1",
    ]

    def get(label):
        return pool[pool_labels.index(label)]

    def classify_middle(source_label, target_label, new_label=None):
        ext_dimension, middle = universal_middle(
            get(source_label), get(target_label)
        )
        middle_profile = profile(syzygy_chain(middle, 2), middle)
        assert not any(middle_profile)
        parts = middle.decompose_via_char_poly()
        assert parts
        assert all(part.is_indecomposable is True for part in parts)
        representatives = []
        for part in parts:
            if not any(part.isomorphic_to(old) for old in representatives):
                representatives.append(part)
        assert len(representatives) == 1
        part = representatives[0]
        matching = [
            label
            for label, old in zip(pool_labels, pool)
            if part.dimension_vector == old.dimension_vector
            and part.isomorphic_to(old)
        ]
        if matching:
            basic_label = matching[0]
            assert new_label is None
        else:
            assert new_label is not None
            pool.append(part)
            pool_labels.append(new_label)
            basic_label = new_label
        return {
            "source": source_label,
            "target": target_label,
            "ext1_dimension": ext_dimension,
            "middle_dimension_vector": middle.dimension_vector,
            "middle_self_ext_1_2": middle_profile,
            "basic_type": basic_label,
            "basic_dimension_vector": part.dimension_vector,
            "multiplicity": len(parts),
            "nonisomorphic_summands": len(representatives),
        }

    first_round_specs = [
        ("M0", "M20", None),
        ("M0", "P0", None),
        ("M0", "tau^-S1", "U1"),
        ("M8", "M0", None),
        ("M8", "M125", "U2"),
        ("M8", "tauS1", None),
        ("M125", "M20", None),
        ("M125", "P0", None),
        ("M125", "tau^-S1", None),
        ("I0", "M0", None),
        ("I0", "M125", None),
        ("tauS1", "M0", None),
        ("tauS1", "M125", None),
        ("tau^-S1", "M20", None),
    ]
    first_round_pairs = [
        (source_label, target_label)
        for source_label, target_label in itertools.permutations(
            pool_labels, 2
        )
        if 0 < get(source_label).ext1(get(target_label)).dimension <= 5
        and not any(
            profile(
                syzygy_chain(get(target_label), 2), get(source_label)
            )
        )
    ]
    assert set(first_round_pairs) == {
        (source, target) for source, target, _ in first_round_specs
    }
    first_round = [classify_middle(*spec) for spec in first_round_specs]
    second_round_specs = [
        ("M0", "U1", "W1"),
        ("U1", "M20", None),
        ("U1", "P0", None),
        ("U2", "M0", None),
        ("M8", "U2", "W3"),
        ("I0", "U2", None),
    ]
    second_round_pairs = [
        (source_label, target_label)
        for source_label, target_label in itertools.permutations(
            pool_labels, 2
        )
        if (source_label in {"U1", "U2"} or target_label in {"U1", "U2"})
        and 0 < get(source_label).ext1(get(target_label)).dimension <= 5
        and not any(
            profile(
                syzygy_chain(get(target_label), 2), get(source_label)
            )
        )
    ]
    assert set(second_round_pairs) == {
        (source, target) for source, target, _ in second_round_specs
    }
    second_round = [classify_middle(*spec) for spec in second_round_specs]

    pool_chains = [syzygy_chain(module, 2) for module in pool]
    adjacency = {index: set() for index in range(len(pool))}
    for left, right in itertools.combinations(range(len(pool)), 2):
        if any(profile(pool_chains[left], pool[right])):
            continue
        if any(profile(pool_chains[right], pool[left])):
            continue
        adjacency[left].add(right)
        adjacency[right].add(left)
    clique = maximum_clique(range(len(pool)), adjacency)

    described_pool = []
    for label, module, chain in zip(pool_labels, pool, pool_chains):
        endomorphisms = module.endomorphism_algebra()
        radical_dimension = len(endomorphisms.radical_basis_matrices)
        described_pool.append(
            {
                "label": label,
                "dimension_vector": module.dimension_vector,
                "self_ext_1_2": profile(chain, module),
                "endomorphism_dimension": endomorphisms.dimension,
                "endomorphism_radical_dimension": radical_dimension,
                "endomorphism_residue_dimension": (
                    endomorphisms.dimension - radical_dimension
                ),
            }
        )
    return {
        "seed_module_bound": 5,
        "global_dimension": 2,
        "first_round": first_round,
        "second_round": second_round,
        "pool": described_pool,
        "compatible_edges": [
            [pool_labels[left], pool_labels[right]]
            for left, right in itertools.combinations(range(len(pool)), 2)
            if right in adjacency[left]
        ],
        "maximum_clique": len(clique),
        "clique": [pool_labels[index] for index in clique],
        "counterexample": len(clique) > 2,
    }


def closure_search(quotient, module_bound):
    """Search modules without assuming finite global dimension."""
    algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
    started = time.perf_counter()
    modules = algebra.all_indec_modules_of_length_at_most(module_bound)
    enumeration_seconds = time.perf_counter() - started
    labels = [f"M{index}" for index in range(len(modules))]
    for prefix, family in (
        ("P", quotient.indecomposable_projectives()),
        ("I", quotient.indecomposable_injectives()),
    ):
        for index, module in enumerate(family):
            append(modules, labels, f"{prefix}{index}", module)

    closures = {}
    rejected = 0
    unresolved = []
    for index, module in enumerate(modules):
        closure = self_orthogonal_closure(module, 128, 2048)
        if closure.status == "certified":
            closures[index] = closure
        elif closure.status == "rejected":
            rejected += 1
        else:
            unresolved.append(
                {
                    "label": labels[index],
                    "dimension_vector": module.dimension_vector,
                    "known_syzygy_types": len(closure.types),
                    "obstruction_dimension": closure.obstruction_dimension,
                }
            )

    vertices = list(closures)
    adjacency = {index: set() for index in vertices}
    for left, right in itertools.combinations(vertices, 2):
        if mutually_orthogonal(
            modules[left],
            closures[left],
            modules[right],
            closures[right],
        ):
            adjacency[left].add(right)
            adjacency[right].add(left)
    clique = maximum_clique(vertices, adjacency)
    return {
        "module_bound": module_bound,
        "indecomposables_with_projective_injective_completion": len(modules),
        "enumeration_seconds": round(enumeration_seconds, 3),
        "certified_self_orthogonal": [
            {
                "label": labels[index],
                "dimension_vector": modules[index].dimension_vector,
                "syzygy_types": len(closures[index].types),
            }
            for index in vertices
        ],
        "rejected": rejected,
        "unresolved": unresolved,
        "compatible_edges": [
            [labels[left], labels[right]]
            for left, right in itertools.combinations(vertices, 2)
            if right in adjacency[left]
        ],
        "maximum_clique": len(clique),
        "clique": [
            {
                "label": labels[index],
                "dimension_vector": modules[index].dimension_vector,
            }
            for index in clique
        ],
        "counterexample": len(clique) > 2,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--module-bound", type=int, default=5)
    parser.add_argument("--loewy-cutoff", type=int, choices=(4, 5), default=4)
    parser.add_argument("--projective-dimension-bound", type=int, default=4)
    parser.add_argument("--skip-finite-module-search", action="store_true")
    parser.add_argument("--classification-only", action="store_true")
    parser.add_argument("--all-relation-dimensions", action="store_true")
    parser.add_argument("--universal-extension-depth-two", action="store_true")
    parser.add_argument(
        "--relation-dimensions",
        nargs=2,
        type=int,
        metavar=("LEFT", "RIGHT"),
    )
    parser.add_argument(
        "--nonfinite-closure-module-bound", type=int, default=0
    )
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    if args.all_relation_dimensions and args.relation_dimensions:
        parser.error(
            "--all-relation-dimensions and --relation-dimensions are exclusive"
        )
    if args.relation_dimensions and any(
        dimension not in range(5) for dimension in args.relation_dimensions
    ):
        parser.error("relation dimensions must lie between zero and four")

    if args.all_relation_dimensions:
        left_spaces = right_spaces = all_subspaces()
        scope = "all-relation-subspace-dimensions"
    elif args.relation_dimensions:
        all_spaces = all_subspaces()
        left_dimension, right_dimension = args.relation_dimensions
        left_spaces = [
            space
            for space in all_spaces
            if subspace_dimension(space) == left_dimension
        ]
        right_spaces = [
            space
            for space in all_spaces
            if subspace_dimension(space) == right_dimension
        ]
        scope = "fixed-relation-subspace-dimensions"
    else:
        left_spaces = right_spaces = all_planes()
        scope = "paired-rank-two-relation-planes"

    rows = []
    for orbit, (left, right, orbit_size) in enumerate(
        orbit_representatives(left_spaces, right_spaces)
    ):
        quotient = build(left, right, args.loewy_cutoff)
        algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
        cartan = algebra.cartan_matrix()
        assert cartan is not None and len(cartan) == 2
        cartan_determinant = (
            cartan[0][0] * cartan[1][1]
            - cartan[0][1] * cartan[1][0]
        )
        left_basis = subspace_basis(left)
        right_basis = subspace_basis(right)
        projective_dimensions = None
        finite_global_dimension = False
        if abs(cartan_determinant) == 1:
            projective_dimensions = [
                simple.projective_dimension(args.projective_dimension_bound)
                for simple in quotient.simple_modules()
            ]
            finite_global_dimension = (
                True
                if all(
                    isinstance(value, int)
                    for value in projective_dimensions
                )
                else None
            )
        row = {
            "orbit": orbit,
            "left_relation_dimension": subspace_dimension(left),
            "right_relation_dimension": subspace_dimension(right),
            "left_basis_masks_ac_ad_bc_bd": left_basis,
            "right_basis_masks_ca_cb_da_db": right_basis,
            "orbit_size": orbit_size,
            "algebra_dimension": int(quotient.dimension()),
            "cartan_matrix": cartan,
            "cartan_determinant": cartan_determinant,
            "finite_global_dimension": finite_global_dimension,
        }
        if projective_dimensions is not None:
            row["projective_dimension_bound"] = (
                args.projective_dimension_bound
            )
            row["simple_projective_dimensions_with_bound"] = (
                projective_dimensions
            )
            if args.projective_dimension_bound == 4:
                row["simple_projective_dimensions_bound_4"] = (
                    projective_dimensions
                )
        if finite_global_dimension is True:
            if args.classification_only or args.skip_finite_module_search:
                row["simple_projective_dimensions"] = projective_dimensions
            else:
                row["search"] = search(
                    quotient,
                    args.module_bound,
                    args.projective_dimension_bound,
                )
        elif (
            finite_global_dimension is not True
            and args.nonfinite_closure_module_bound
            and not args.classification_only
        ):
            row["closure_search"] = closure_search(
                quotient, args.nonfinite_closure_module_bound
            )
        if args.universal_extension_depth_two:
            if (
                args.loewy_cutoff != 4
                or subspace_dimension(left) != 0
                or subspace_dimension(right) != 4
            ):
                parser.error(
                    "--universal-extension-depth-two requires relation "
                    "dimensions 0 4 and Loewy cutoff 4"
                )
            row["universal_extension_search"] = (
                universal_extension_search(quotient)
            )
        rows.append(row)
        print(
            json.dumps(
                {
                    "orbit": orbit,
                    "cartan_determinant": cartan_determinant,
                    "searched": "search" in row,
                    "maximum_clique": (
                        row["search"]["maximum_clique"]
                        if "search" in row
                        else row.get("closure_search", {}).get("maximum_clique")
                    ),
                    "unresolved": len(
                        row.get("closure_search", {}).get("unresolved", [])
                    ),
                },
                sort_keys=True,
            ),
            flush=True,
        )

    determinant_distribution = Counter(
        row["cartan_determinant"] for row in rows
    )
    finite_rows = [
        row for row in rows if row["finite_global_dimension"] is True
    ]
    unresolved_finite_rows = [
        row for row in rows if row["finite_global_dimension"] is None
    ]
    default_plane_scope = (
        args.loewy_cutoff == 4
        and not args.all_relation_dimensions
        and not args.relation_dimensions
    )
    if default_plane_scope:
        assert len(finite_rows) == 16
        assert not unresolved_finite_rows
    if (
        default_plane_scope
        and not args.skip_finite_module_search
        and not args.classification_only
    ):
        assert all(
            row["search"]["maximum_clique"] == 2 for row in finite_rows
        )
    closure_rows = [row for row in rows if "closure_search" in row]
    finite_maximum = (
        max(
            row["search"]["maximum_clique"]
            for row in finite_rows
            if "search" in row
        )
        if any("search" in row for row in finite_rows)
        else None
    )
    closure_maximum = (
        max(
            row["closure_search"]["maximum_clique"]
            for row in closure_rows
        )
        if closure_rows
        else None
    )
    result = {
        "engine": {
            "qpa_rust_python_package": version("qpa-rust"),
        },
        "field": "GF(2)",
        "module_side": "right",
        "rank": 2,
        "loewy_cutoff": args.loewy_cutoff,
        "scope": scope,
        "left_relation_dimensions": sorted(
            {subspace_dimension(space) for space in left_spaces}
        ),
        "right_relation_dimensions": sorted(
            {subspace_dimension(space) for space in right_spaces}
        ),
        "module_bound": args.module_bound,
        "projective_dimension_bound": args.projective_dimension_bound,
        "presentations": len(left_spaces) * len(right_spaces),
        "orbits": len(rows),
        "cartan_determinant_distribution": {
            str(key): value
            for key, value in sorted(determinant_distribution.items())
        },
        "finite_global_dimension_orbits": len(finite_rows),
        "unresolved_unimodular_orbits": len(unresolved_finite_rows),
        "finite_search_maximum_clique": finite_maximum,
        "nonfinite_closure_orbits": len(closure_rows),
        "nonfinite_closure_maximum_clique": closure_maximum,
        "maximum_clique": (
            max(
                value
                for value in (finite_maximum, closure_maximum)
                if value is not None
            )
            if finite_maximum is not None or closure_maximum is not None
            else None
        ),
        "counterexample": any(
            row.get("search", {}).get("maximum_clique", 0) > 2
            or row.get("closure_search", {}).get("maximum_clique", 0) > 2
            or row.get("universal_extension_search", {}).get(
                "maximum_clique", 0
            )
            > 2
            for row in rows
        ),
        "rows": rows,
    }
    print(json.dumps(result, sort_keys=True), flush=True)
    if args.output:
        args.output.write_text(
            json.dumps(result, indent=2, sort_keys=True) + "\n"
        )


if __name__ == "__main__":
    main()
