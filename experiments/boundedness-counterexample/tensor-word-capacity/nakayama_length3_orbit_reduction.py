#!/usr/bin/env python3
"""Prepare the exact orbit-reduced length-three Nakayama clique decisions.

The input is an unrestricted DIMACS tensor-word graph.  The script verifies
the supplied letter involution and all coordinate permutations as graph
automorphisms, proves that the all-projective words form a clique of size one
below the requested target, and exports one peeled forced-neighborhood graph
for every orbit of nonprojective words.  An exact maximum-clique solver can
then decide the much smaller exported instances independently.
"""

from __future__ import annotations

import argparse
import json
from collections import deque
from pathlib import Path


def read_dimacs(path: Path) -> list[set[int]]:
    vertex_count = None
    expected_edges = None
    edges: list[tuple[int, int]] = []
    with path.open(encoding="utf-8") as stream:
        for line in stream:
            fields = line.split()
            if not fields or fields[0] == "c":
                continue
            if fields[0] == "p":
                if len(fields) != 4 or fields[1] != "edge":
                    raise ValueError(f"invalid DIMACS problem line: {line.rstrip()}")
                vertex_count = int(fields[2])
                expected_edges = int(fields[3])
            elif fields[0] == "e":
                if len(fields) != 3:
                    raise ValueError(f"invalid DIMACS edge line: {line.rstrip()}")
                edges.append((int(fields[1]) - 1, int(fields[2]) - 1))
            else:
                raise ValueError(f"unrecognized DIMACS line: {line.rstrip()}")
    if vertex_count is None or expected_edges is None:
        raise ValueError("missing DIMACS problem line")
    if len(edges) != expected_edges:
        raise ValueError(
            f"edge-count mismatch: parsed {len(edges)}, expected {expected_edges}"
        )
    adjacency = [set() for _ in range(vertex_count)]
    for left, right in edges:
        if left == right or not (0 <= left < vertex_count and 0 <= right < vertex_count):
            raise ValueError(f"invalid edge: {left + 1} {right + 1}")
        adjacency[left].add(right)
        adjacency[right].add(left)
    return adjacency


def decode(vertex: int, alphabet: int, length: int) -> tuple[int, ...]:
    result = [0] * length
    for position in range(length - 1, -1, -1):
        result[position] = vertex % alphabet
        vertex //= alphabet
    return tuple(result)


def encode(word: tuple[int, ...], alphabet: int) -> int:
    result = 0
    for letter in word:
        result = result * alphabet + letter
    return result


def graph_generators(
    words: list[tuple[int, ...]], alphabet: int, sigma: tuple[int, ...]
) -> list[list[int]]:
    length = len(words[0])
    generators = []
    for coordinate in range(length):
        generators.append(
            [
                encode(
                    tuple(
                        sigma[letter] if position == coordinate else letter
                        for position, letter in enumerate(word)
                    ),
                    alphabet,
                )
                for word in words
            ]
        )
    for coordinate in range(length - 1):
        permutation = list(range(length))
        permutation[coordinate], permutation[coordinate + 1] = (
            permutation[coordinate + 1],
            permutation[coordinate],
        )
        generators.append(
            [
                encode(tuple(word[position] for position in permutation), alphabet)
                for word in words
            ]
        )
    return generators


def verify_automorphisms(
    adjacency: list[set[int]], generators: list[list[int]]
) -> None:
    for generator in generators:
        if sorted(generator) != list(range(len(adjacency))):
            raise ValueError("proposed generator is not a permutation")
        for vertex, neighbors in enumerate(adjacency):
            if {generator[neighbor] for neighbor in neighbors} != adjacency[
                generator[vertex]
            ]:
                raise ValueError("proposed generator is not a graph automorphism")


def vertex_orbits(vertex_count: int, generators: list[list[int]]) -> list[list[int]]:
    unseen = set(range(vertex_count))
    orbits = []
    while unseen:
        seed = min(unseen)
        orbit = {seed}
        queue = deque([seed])
        while queue:
            vertex = queue.popleft()
            for generator in generators:
                image = generator[vertex]
                if image not in orbit:
                    orbit.add(image)
                    queue.append(image)
        unseen.difference_update(orbit)
        orbits.append(sorted(orbit))
    return orbits


def induced_graph(
    adjacency: list[set[int]], vertices: set[int]
) -> tuple[list[int], list[set[int]]]:
    ordered = sorted(vertices)
    old_to_new = {old: new for new, old in enumerate(ordered)}
    induced = [set() for _ in ordered]
    for old_left in ordered:
        left = old_to_new[old_left]
        induced[left] = {
            old_to_new[old_right]
            for old_right in adjacency[old_left]
            if old_right in vertices
        }
    return ordered, induced


def peel_universal(adjacency: list[set[int]]) -> tuple[list[int], set[int]]:
    remaining = set(range(len(adjacency)))
    universal = []
    while True:
        layer = [
            vertex
            for vertex in remaining
            if len(adjacency[vertex] & remaining) == len(remaining) - 1
        ]
        if not layer:
            return universal, remaining
        universal.extend(sorted(layer))
        remaining.difference_update(layer)


def edge_count(adjacency: list[set[int]]) -> int:
    return sum(map(len, adjacency)) // 2


def write_dimacs(path: Path, adjacency: list[set[int]], vertices: set[int]) -> None:
    ordered, induced = induced_graph(adjacency, vertices)
    del ordered
    with path.open("w", encoding="utf-8") as stream:
        stream.write(f"p edge {len(induced)} {edge_count(induced)}\n")
        for left, neighbors in enumerate(induced):
            for right in sorted(neighbors):
                if left < right:
                    stream.write(f"e {left + 1} {right + 1}\n")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("graph", type=Path)
    parser.add_argument("output_directory", type=Path)
    parser.add_argument("--alphabet", type=int, required=True)
    parser.add_argument("--length", type=int, default=3)
    parser.add_argument("--sigma", required=True)
    parser.add_argument("--projectives", required=True)
    parser.add_argument("--target", type=int, required=True)
    parser.add_argument("--manifest", type=Path)
    args = parser.parse_args()

    if args.alphabet <= 0 or args.length <= 0 or args.target <= 1:
        parser.error("alphabet and length must be positive and target must exceed one")
    sigma = tuple(int(entry) for entry in args.sigma.split(","))
    projective_letters = {int(entry) for entry in args.projectives.split(",")}
    if sorted(sigma) != list(range(args.alphabet)):
        parser.error("--sigma must be a permutation of the alphabet")
    if not projective_letters <= set(range(args.alphabet)):
        parser.error("--projectives contains an invalid letter")

    adjacency = read_dimacs(args.graph)
    if len(adjacency) != args.alphabet**args.length:
        raise ValueError("graph size does not match alphabet and word length")
    words = [
        decode(vertex, args.alphabet, args.length)
        for vertex in range(len(adjacency))
    ]
    generators = graph_generators(words, args.alphabet, sigma)
    verify_automorphisms(adjacency, generators)
    orbits = vertex_orbits(len(adjacency), generators)

    projective_words = {
        vertex
        for vertex, word in enumerate(words)
        if all(letter in projective_letters for letter in word)
    }
    if len(projective_words) != args.target - 1:
        raise ValueError(
            f"projective word count {len(projective_words)} is not target-1"
        )
    if any(
        right not in adjacency[left]
        for left in projective_words
        for right in projective_words
        if left < right
    ):
        raise ValueError("the projective words do not form a clique")

    nonprojective_orbits = [
        orbit for orbit in orbits if orbit[0] not in projective_words
    ]
    args.output_directory.mkdir(parents=True, exist_ok=True)
    rows = []
    for orbit in nonprojective_orbits:
        representative = orbit[0]
        fixed_original, fixed = induced_graph(adjacency, adjacency[representative])
        universal, remaining = peel_universal(fixed)
        output = args.output_directory / f"fixed-{representative + 1}-peeled.clq"
        write_dimacs(output, fixed, remaining)
        rows.append(
            {
                "representative": representative + 1,
                "word": list(words[representative]),
                "orbit_size": len(orbit),
                "fixed_vertices": len(fixed),
                "fixed_edges": edge_count(fixed),
                "universal_vertices": len(universal),
                "universal_original_vertices": [
                    fixed_original[vertex] + 1 for vertex in universal
                ],
                "peeled_vertices": len(remaining),
                "peeled_edges": edge_count(
                    induced_graph(fixed, remaining)[1]
                ),
                "peeled_target": args.target - 1 - len(universal),
                "output": str(output),
            }
        )

    manifest = {
        "input": str(args.graph),
        "vertices": len(adjacency),
        "edges": edge_count(adjacency),
        "alphabet": args.alphabet,
        "length": args.length,
        "target": args.target,
        "sigma": list(sigma),
        "projective_letters": sorted(projective_letters),
        "projective_word_clique": len(projective_words),
        "verified_generators": len(generators),
        "orbits": len(orbits),
        "nonprojective_orbits": len(nonprojective_orbits),
        "forced_instances": rows,
    }
    encoded = json.dumps(manifest, indent=2, sort_keys=True)
    if args.manifest:
        args.manifest.write_text(encoded + "\n", encoding="utf-8")
    print(encoded)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
