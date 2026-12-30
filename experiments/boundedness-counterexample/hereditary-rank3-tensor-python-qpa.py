"""Exact tensor-square gate for selected rank-three hereditary GF(2) hosts.

The candidate pool consists of every indecomposable module up to a requested
total dimension together with all indecomposable projectives and injectives.
Actual module, Hom, Ext, and endomorphism computations use QPA.  The final
tensor-word graph is a finite combinatorial consequence of claim 20.
"""

from __future__ import annotations

import argparse
import itertools
import json
import sys
import time
from pathlib import Path

import qpa


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.boundedness_qpa import (  # noqa: E402
    SyzygyClosureCheck,
    orthogonal_using_closure,
    self_orthogonal_closure,
)


DEFAULT_PROFILES = "2,2,0;2,0,2;0,2,2;2,2,1;2,1,2;1,2,2;2,2,2;3,2,0"


def residue_degree(module: qpa.MatrixModule) -> int:
    endomorphisms = module.endomorphism_algebra()
    return endomorphisms.dimension - len(endomorphisms.radical_basis_matrices)


def build_algebra(multiplicities: tuple[int, int, int]):
    arrows = []
    for (source, target), count in zip(
        (("v1", "v2"), ("v1", "v3"), ("v2", "v3")), multiplicities
    ):
        arrows.extend(
            (source, target, f"a{source[1]}{target[1]}_{index}")
            for index in range(count)
        )
    parent = qpa.PathAlgebra(
        qpa.Field.prime(2), qpa.Quiver(["v1", "v2", "v3"], arrows)
    )
    return parent, qpa.QuiverAlgebra.from_path_algebra(parent)


def direction_vanishes(left, right, positive, strong):
    return any(pair in strong for pair in zip(left, right)) or all(
        pair in positive for pair in zip(left, right)
    )


def color_sort(candidates, adjacency):
    vertices = []
    colors = []
    uncolored = candidates
    color = 0
    while uncolored:
        color += 1
        available = uncolored
        while available:
            bit = available & -available
            vertex = bit.bit_length() - 1
            vertices.append(vertex)
            colors.append(color)
            uncolored ^= bit
            available ^= bit
            available &= ~adjacency[vertex]
    return vertices, colors


def clique_at_least(adjacency, target):
    def search(clique, candidates):
        vertices, colors = color_sort(candidates, adjacency)
        for position in range(len(vertices) - 1, -1, -1):
            if len(clique) + colors[position] < target:
                return []
            vertex = vertices[position]
            bit = 1 << vertex
            if not candidates & bit:
                continue
            next_clique = [*clique, vertex]
            if len(next_clique) >= target:
                return next_clique
            found = search(next_clique, candidates & adjacency[vertex])
            if found:
                return found
            candidates ^= bit
        return []

    return search([], (1 << len(adjacency)) - 1)


def tensor_graph(alphabet_size, positive, strong, require_strong_separation):
    words = list(itertools.product(range(alphabet_size), repeat=2))
    adjacency = [0 for _ in words]
    edges = 0
    for left_index, left in enumerate(words):
        for right_index in range(left_index + 1, len(words)):
            right = words[right_index]
            strongly_separated = any(
                pair in strong for pair in zip(left, right)
            ) or any(pair in strong for pair in zip(right, left))
            if (
                direction_vanishes(left, right, positive, strong)
                and direction_vanishes(right, left, positive, strong)
                and (strongly_separated or not require_strong_separation)
            ):
                adjacency[left_index] |= 1 << right_index
                adjacency[right_index] |= 1 << left_index
                edges += 1
    return words, adjacency, edges


def analyze(multiplicities: tuple[int, int, int], bound: int):
    started = time.monotonic()
    parent, algebra = build_algebra(multiplicities)
    raw_modules = algebra.all_indec_modules_of_length_at_most(bound)
    labelled_modules = [
        (f"M{index}", module) for index, module in enumerate(raw_modules)
    ]

    def append(label, module):
        for index, (_, old) in enumerate(labelled_modules):
            if (
                module.dimension_vector == old.dimension_vector
                and module.isomorphic_to(old)
            ):
                return index
        labelled_modules.append((label, module))
        return len(labelled_modules) - 1

    projective_indices = set()
    injective_indices = set()
    for family, modules in (
        ("P", parent.indecomposable_projectives()),
        ("I", parent.indecomposable_injectives()),
    ):
        for index, module in enumerate(modules):
            position = append(f"{family}{index + 1}", module)
            (projective_indices if family == "P" else injective_indices).add(
                position
            )

    modules = [module for _, module in labelled_modules]
    closures = {}
    rejected = 0
    unresolved = 0
    for index, module in enumerate(modules):
        # The path algebra is hereditary.  Projective sources and injective
        # targets give Ext vanishing formally, and all Ext degrees above one
        # vanish.  This shortcut avoids recovering those facts through large
        # but mathematically redundant resolutions.
        closure = (
            SyzygyClosureCheck("certified")
            if index in projective_indices or index in injective_indices
            else self_orthogonal_closure(module, 16)
        )
        if closure.status == "certified":
            closures[index] = closure
        elif closure.status == "rejected":
            rejected += 1
        else:
            unresolved += 1

    residues = {
        index: (
            1
            if index in projective_indices or index in injective_indices
            else residue_degree(modules[index])
        )
        for index in closures
    }
    elementary = [index for index in closures if residues[index] == 1]
    positive = set()
    strong = set()
    for source_position, source_index in enumerate(elementary):
        for target_position, target_index in enumerate(elementary):
            source = modules[source_index]
            target = modules[target_index]
            if (
                source_index in projective_indices
                or target_index in injective_indices
                or orthogonal_using_closure(
                    source, closures[source_index], target
                )
            ):
                positive.add((source_position, target_position))
                if not source.hom_basis_to(target):
                    strong.add((source_position, target_position))

    words, unrestricted_adjacency, unrestricted_edges = tensor_graph(
        len(elementary), positive, strong, False
    )
    _, strong_adjacency, strong_edges = tensor_graph(
        len(elementary), positive, strong, True
    )
    threshold = 10
    unrestricted_clique = clique_at_least(unrestricted_adjacency, threshold)
    separated_clique = clique_at_least(strong_adjacency, threshold)

    elementary_position = {index: position for position, index in enumerate(elementary)}
    projective_positions = sorted(
        elementary_position[index]
        for index in projective_indices
        if index in elementary_position
    )
    projective_word_indices = [
        left * len(elementary) + right
        for left in projective_positions
        for right in projective_positions
    ]
    projective_nine_clique = len(projective_word_indices) == 9 and all(
        unrestricted_adjacency[left] & (1 << right)
        for offset, left in enumerate(projective_word_indices)
        for right in projective_word_indices[offset + 1 :]
    )

    elementary_modules = [
        {
            "position": position,
            "module_index": index,
            "label": labelled_modules[index][0],
            "dimension_vector": list(modules[index].dimension_vector),
            "projective": index in projective_indices,
            "injective": index in injective_indices,
        }
        for position, index in enumerate(elementary)
    ]
    return {
        "field": "GF(2)",
        "module_side": "right",
        "rank": 3,
        "arrow_multiplicities_12_13_23": list(multiplicities),
        "module_dimension_bound": bound,
        "raw_indec_bounded": len(raw_modules),
        "candidate_types": len(modules),
        "certified_types": len(closures),
        "rejected_types": rejected,
        "unresolved_types": unresolved,
        "elementary_types": len(elementary),
        "exotic_residue_degrees": sorted(
            residues[index] for index in closures if residues[index] != 1
        ),
        "elementary_modules": elementary_modules,
        "positive_edges_including_diagonal": len(positive),
        "positive_edges": [list(edge) for edge in sorted(positive)],
        "strong_edges": len(strong),
        "strong_edges_list": [list(edge) for edge in sorted(strong)],
        "tensor_square_vertices": len(words),
        "unrestricted_tensor_square_edges": unrestricted_edges,
        "strongly_separated_tensor_square_edges": strong_edges,
        "threshold": threshold,
        "unrestricted_ten_clique": bool(unrestricted_clique),
        "strongly_separated_ten_clique": bool(separated_clique),
        "projective_nine_clique_verified": projective_nine_clique,
        "maximum_unrestricted_clique": (
            None if unrestricted_clique or not projective_nine_clique else 9
        ),
        "seconds": round(time.monotonic() - started, 6),
    }


def parse_profiles(encoded: str):
    profiles = [
        tuple(int(entry) for entry in item.split(","))
        for item in encoded.split(";")
        if item
    ]
    if any(
        len(profile) != 3
        or not any(profile)
        or any(entry < 0 for entry in profile)
        for profile in profiles
    ):
        raise ValueError("every profile must be a nonzero triple of nonnegative integers")
    return profiles


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profiles", default=DEFAULT_PROFILES)
    parser.add_argument("--bound", type=int, default=4)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    rows = []
    for profile in parse_profiles(args.profiles):
        row = analyze(profile, args.bound)
        rows.append(row)
        print(
            json.dumps(
                {
                    key: row[key]
                    for key in (
                        "arrow_multiplicities_12_13_23",
                        "module_dimension_bound",
                        "raw_indec_bounded",
                        "candidate_types",
                        "elementary_types",
                        "unresolved_types",
                        "maximum_unrestricted_clique",
                        "seconds",
                    )
                },
                sort_keys=True,
            ),
            flush=True,
        )
    args.output.write_text(
        json.dumps(rows, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
