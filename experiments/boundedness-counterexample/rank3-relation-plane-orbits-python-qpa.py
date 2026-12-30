#!/usr/bin/env python3
"""Classify and search the 2-by-2 quadratic relation-plane stratum.

All module, Hom, Ext, and endomorphism calculations use QPA.  The finite
``GL(2,2) x GL(2,2)`` orbit calculation and tensor-graph coloring check are
ordinary combinatorial post-processing.
"""

from __future__ import annotations

import argparse
import itertools
import json
import time
from importlib.metadata import version
from pathlib import Path

import qpa


REPRESENTATIVES = {
    "ruling-left": (1, 2),
    "ruling-right": (1, 4),
    "tangent": (1, 6),
    "split-secant": (1, 8),
    "nonsplit-secant": (6, 13),
}

# A product coloring discovered at the tangent-orbit length-seven boundary.
# The verifier below does not trust the discovery process: it checks every
# edge of the exact 441-vertex tensor-square word graph.
TANGENT_D7_COLORING = [
    0, 2, 1, 2, 1, 0, 2, 1, 0, 0, 2,
    2, 1, 2, 2, 1, 2, 0, 0, 1, 2,
]
RULING_D7_COLORING = [
    0, 2, 1, 2, 1, 0, 2, 1, 0, 0,
    2, 2, 1, 2, 2, 1, 0, 0, 1, 2,
]


def matrix(mask):
    """Decode ``ac,ad,bc,bd`` bits as a 2-by-2 matrix over GF(2)."""
    return (
        (mask >> 0 & 1, mask >> 1 & 1),
        (mask >> 2 & 1, mask >> 3 & 1),
    )


def matrix_mask(value):
    return sum(value[row][column] << (2 * row + column)
               for row in range(2) for column in range(2))


def matrix_product(left, right):
    return tuple(
        tuple(sum(left[row][middle] * right[middle][column]
                  for middle in range(2)) % 2
              for column in range(2))
        for row in range(2)
    )


def transpose(value):
    return tuple(tuple(value[column][row] for column in range(2))
                 for row in range(2))


def determinant(value):
    return (value[0][0] * value[1][1] + value[0][1] * value[1][0]) % 2


GL2 = tuple(matrix(mask) for mask in range(16) if determinant(matrix(mask)))


def plane(first, second):
    if not first or not second or first == second:
        raise ValueError((first, second))
    return frozenset((0, first, second, first ^ second))


def transform_mask(mask, left, right):
    return matrix_mask(matrix_product(matrix_product(left, matrix(mask)), transpose(right)))


def relation_plane_orbits():
    all_planes = {
        plane(first, second)
        for first, second in itertools.combinations(range(1, 16), 2)
    }
    if len(all_planes) != 35:
        raise RuntimeError(len(all_planes))
    rows = []
    covered = set()
    expected_sizes = {
        "ruling-left": 3,
        "ruling-right": 3,
        "tangent": 9,
        "split-secant": 18,
        "nonsplit-secant": 2,
    }
    for name, basis in REPRESENTATIVES.items():
        representative = plane(*basis)
        orbit = {
            frozenset(transform_mask(mask, left, right) for mask in representative)
            for left, right in itertools.product(GL2, repeat=2)
        }
        if len(orbit) != expected_sizes[name] or covered & orbit:
            raise RuntimeError((name, len(orbit), len(covered & orbit)))
        covered.update(orbit)
        rank_one_points = sum(
            determinant(matrix(mask)) == 0
            for mask in representative
            if mask
        )
        rows.append({
            "name": name,
            "basis_masks_ac_ad_bc_bd": list(basis),
            "orbit_size": len(orbit),
            "rank_one_points_on_projective_line": rank_one_points,
        })
    if covered != all_planes:
        raise RuntimeError((len(covered), len(all_planes)))
    return rows


def relation(paths, mask):
    result = None
    for index, path in enumerate(paths):
        if mask >> index & 1:
            result = path if result is None else result + path
    return result


def build(name):
    field = qpa.Field.prime(2)
    parent = qpa.PathAlgebra(
        field,
        qpa.Quiver(
            ["v0", "v1", "v2"],
            [
                ("v0", "v1", "a"),
                ("v0", "v1", "b"),
                ("v1", "v2", "c"),
                ("v1", "v2", "d"),
            ],
        ),
    )
    a, b, c, d = (parent.generator(letter) for letter in "abcd")
    paths = [a * c, a * d, b * c, b * d]
    return parent.quotient(
        [relation(paths, mask) for mask in REPRESENTATIVES[name]]
    )


def profile(source, target):
    return [
        source.ext1(target).dimension,
        source.first_syzygy().ext1(target).dimension,
    ]


def maximum_clique(modules):
    adjacency = [set() for _ in modules]
    for left, right in itertools.combinations(range(len(modules)), 2):
        if not any(profile(modules[left], modules[right])) and not any(
            profile(modules[right], modules[left])
        ):
            adjacency[left].add(right)
            adjacency[right].add(left)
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

    expand([], list(range(len(modules))))
    return best, adjacency


def direction_vanishes(left, right, positive, strong):
    return any(pair in strong for pair in zip(left, right)) or all(
        pair in positive for pair in zip(left, right)
    )


def tensor_square_coloring_certificate(result):
    colorings = {
        ("tangent", 7): TANGENT_D7_COLORING,
        ("ruling-left", 7): RULING_D7_COLORING,
    }
    coloring = colorings.get((result["orbit"], result["bound"]))
    if coloring is None or result["certified_elementary_types"] != len(coloring):
        return None
    positive = {tuple(edge) for edge in result["positive_edges"]}
    strong = {tuple(edge) for edge in result["strong_edges_list"]}
    words = list(itertools.product(range(len(coloring)), repeat=2))
    edges = 0
    for left_index, left in enumerate(words):
        for right in words[left_index + 1:]:
            if not (
                direction_vanishes(left, right, positive, strong)
                and direction_vanishes(right, left, positive, strong)
            ):
                continue
            edges += 1
            left_color = tuple(coloring[letter] for letter in left)
            right_color = tuple(coloring[letter] for letter in right)
            if left_color == right_color:
                raise RuntimeError((left, right, left_color))
    return {
        "colors": 3,
        "letter_coloring": coloring,
        "color_classes": [
            [index for index, color in enumerate(coloring) if color == target]
            for target in range(3)
        ],
        "tensor_square_vertices": len(words),
        "tensor_square_edges": edges,
        "proper_product_coloring_verified": True,
        "all_word_lengths_upper_bound": "3^t by the two-coordinate witness lemma",
        "all_word_lengths_exact_capacity": "3^t, using the projective-word lower bound",
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--bound", type=int, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument(
        "--orbit",
        choices=tuple(REPRESENTATIVES),
        required=True,
    )
    args = parser.parse_args()
    orbit_classification = relation_plane_orbits()
    for name in (args.orbit,):
        algebra = build(name)
        started = time.perf_counter()
        modules = qpa.QuiverAlgebra.from_quotient_algebra(
            algebra
        ).all_indec_modules_of_length_at_most(args.bound)
        enumeration_seconds = time.perf_counter() - started
        rigid = []
        rows = []
        for position, module in enumerate(modules):
            if any(profile(module, module)):
                continue
            end = module.endomorphism_algebra()
            rigid.append(module)
            rows.append(
                {
                    "position": position,
                    "dimension_vector": module.dimension_vector,
                    "projective": module.is_projective,
                    "injective": module.is_injective,
                    "end": [end.dimension, len(end.radical_basis_matrices)],
                }
            )
        for prefix, family in (
            ("P", algebra.indecomposable_projectives()),
            ("I", algebra.indecomposable_injectives()),
        ):
            for index, module in enumerate(family):
                if any(module.isomorphic_to(old) for old in rigid):
                    continue
                end = module.endomorphism_algebra()
                rigid.append(module)
                rows.append(
                    {
                        "position": f"{prefix}{index}",
                        "dimension_vector": module.dimension_vector,
                        "projective": module.is_projective,
                        "injective": module.is_injective,
                        "end": [end.dimension, len(end.radical_basis_matrices)],
                    }
                )
        best, adjacency = maximum_clique(rigid)
        positive = []
        strong = []
        for left, right in itertools.product(range(len(rigid)), repeat=2):
            if any(profile(rigid[left], rigid[right])):
                continue
            positive.append([left, right])
            if not rigid[left].hom_basis_to(rigid[right]):
                strong.append([left, right])
        duplicate_dimensions = []
        for dimension, members in itertools.groupby(
            sorted(enumerate(rows), key=lambda pair: tuple(pair[1]["dimension_vector"])),
            key=lambda pair: tuple(pair[1]["dimension_vector"]),
        ):
            positions = [position for position, _ in members]
            if len(positions) > 1:
                duplicate_dimensions.append({
                    "dimension_vector": list(dimension),
                    "positions": positions,
                })
        result = {
            "schema": "boundedness-rank3-relation-plane-v1",
            "engine": "qpa-rust Python binding",
            "engine_version": version("qpa-rust"),
            "field": "GF(2)",
            "module_side": "right",
            "rank": 3,
            "orbit": name,
            "relations": REPRESENTATIVES[name],
            "relation_basis_order": ["ac", "ad", "bc", "bd"],
            "orbit_classification": orbit_classification,
            "algebra_dimension": int(algebra.dimension()),
            "simple_pds": [
                simple.projective_dimension(4) for simple in algebra.simple_modules()
            ],
            "bound": args.bound,
            "indecomposables": len(modules),
            "rigid_with_projective_injective_completion": len(rigid),
            "edges": sum(len(row) for row in adjacency) // 2,
            "maximum": len(best),
            "clique": [rows[index] for index in best],
            "modules": [
                {
                    "position": index,
                    "label": str(row["position"]),
                    "dimension_vector": row["dimension_vector"],
                    "projective": row["projective"],
                    "injective": row["injective"],
                    "endomorphism_total_radical": row["end"],
                    "endomorphism_residue_degree": row["end"][0] - row["end"][1],
                }
                for index, row in enumerate(rows)
            ],
            "duplicate_self_orthogonal_dimension_vectors": duplicate_dimensions,
            "certified_elementary_types": len(rigid),
            "positive_edges": positive,
            "strong_edges_list": strong,
            "enumeration_seconds": round(enumeration_seconds, 3),
        }
        result["tensor_square_coloring_certificate"] = tensor_square_coloring_certificate(result)
        result["reproduction_command"] = (
            "uv run python experiments/boundedness-counterexample/"
            "rank3-relation-plane-orbits-python-qpa.py "
            f"--bound {args.bound} --orbit {name} --output {args.output}"
        )
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
        print(json.dumps({
            "orbit": name,
            "bound": args.bound,
            "indecomposables": len(modules),
            "self_orthogonal": len(rigid),
            "direct_maximum": len(best),
            "tensor_coloring": result["tensor_square_coloring_certificate"] is not None,
            "output": str(args.output),
        }, sort_keys=True), flush=True)
        if len(best) > 3:
            print("COUNTEREXAMPLE", json.dumps(result, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
