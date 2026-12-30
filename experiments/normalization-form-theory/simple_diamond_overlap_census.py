#!/usr/bin/env python3
"""Exact separated-graph census for overlaps of clean diamonds.

Each diamond has four labelled objects and six arrows.  Claim 55 implies
that two embeddings induce the same arrows on every shared vertex set.  This
program enumerates all partial identifications which share an arrow, retains
only Dynkin separated graphs, and then checks that no overlap component can
contain three diamonds once common endpoints are forbidden.
"""

from __future__ import annotations

from itertools import combinations, permutations
from pathlib import Path
import sys


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPOSITORY_ROOT))

from lib.normalization_form.exact_cleaving import (  # noqa: E402
    nonpositive_tits_vector,
    positive_definite,
)


ROLES = ("t", "y", "z", "x")
DIAMOND_EDGES = frozenset(
    (
        ("t", "y"),
        ("y", "t"),
        ("y", "x"),
        ("x", "y"),
        ("t", "z"),
        ("z", "x"),
    )
)
Embedding = dict[str, str]


def arrows(embedding: Embedding) -> frozenset[tuple[str, str]]:
    return frozenset(
        (embedding[source], embedding[target])
        for source, target in DIAMOND_EDGES
    )


def induced_subquivers_agree(first: Embedding, second: Embedding) -> bool:
    shared = set(first.values()) & set(second.values())
    inverse_first = {value: role for role, value in first.items()}
    inverse_second = {value: role for role, value in second.items()}
    return all(
        (
            (inverse_first[source], inverse_first[target]) in DIAMOND_EDGES
        )
        == (
            (inverse_second[source], inverse_second[target]) in DIAMOND_EDGES
        )
        for source in shared
        for target in shared
    )


def separated_tits_certificate(
    embeddings: tuple[Embedding, ...],
) -> tuple[int, ...] | None:
    objects = tuple(
        sorted(set().union(*(set(embedding.values()) for embedding in embeddings)))
    )
    nodes = tuple((obj, sign) for obj in objects for sign in ("+", "-"))
    adjacency = [[0 for _ in nodes] for _ in nodes]
    for source, target in set().union(*(arrows(item) for item in embeddings)):
        left = nodes.index((source, "+"))
        right = nodes.index((target, "-"))
        adjacency[left][right] = adjacency[right][left] = 1

    unseen = set(range(len(nodes)))
    while unseen:
        start = unseen.pop()
        component = [start]
        frontier = [start]
        while frontier:
            vertex = frontier.pop()
            for neighbor, entry in enumerate(adjacency[vertex]):
                if entry and neighbor in unseen:
                    unseen.remove(neighbor)
                    component.append(neighbor)
                    frontier.append(neighbor)
        cartan = [
            [
                2 * int(row == column)
                - adjacency[component[row]][component[column]]
                for column in range(len(component))
            ]
            for row in range(len(component))
        ]
        witness = nonpositive_tits_vector(cartan)
        if witness is not None:
            expanded = [0 for _ in nodes]
            for index, vertex in enumerate(component):
                expanded[vertex] = witness[index]
            value = sum(
                expanded[i]
                * (2 * int(i == j) - adjacency[i][j])
                * expanded[j]
                for i in range(len(nodes))
                for j in range(len(nodes))
            )
            assert value <= 0 and any(expanded)
            return tuple(expanded)
        assert positive_definite(cartan)
    return None


def separated_is_dynkin(embeddings: tuple[Embedding, ...]) -> bool:
    return separated_tits_certificate(embeddings) is None


def pair_embeddings() -> tuple[tuple[Embedding, Embedding], ...]:
    first = {role: role for role in ROLES}
    result: list[tuple[Embedding, Embedding]] = []
    for shared_count in range(2, 5):
        for second_roles in combinations(ROLES, shared_count):
            for first_objects in combinations(ROLES, shared_count):
                for values in permutations(first_objects):
                    second = dict(zip(second_roles, values, strict=True))
                    second.update(
                        {
                            role: f"2{role}"
                            for role in ROLES
                            if role not in second
                        }
                    )
                    if not induced_subquivers_agree(first, second):
                        continue
                    if not (arrows(first) & arrows(second)):
                        continue
                    result.append((first, second))
    assert len(result) == 18
    return tuple(result)


def has_common_endpoint_pair(first: Embedding, second: Embedding) -> bool:
    return {first["t"], first["x"]} == {second["t"], second["x"]}


def extensions(
    existing: tuple[Embedding, ...], index: int, *, require_dynkin: bool = True
) -> tuple[Embedding, ...]:
    existing_objects = tuple(
        sorted(set().union(*(set(embedding.values()) for embedding in existing)))
    )
    result: list[Embedding] = []
    for shared_count in range(2, 5):
        for roles in combinations(ROLES, shared_count):
            for values in permutations(existing_objects, shared_count):
                candidate = dict(zip(roles, values, strict=True))
                candidate.update(
                    {
                        role: f"{index}{role}"
                        for role in ROLES
                        if role not in candidate
                    }
                )
                if len(set(candidate.values())) != 4:
                    continue
                if not all(
                    induced_subquivers_agree(candidate, item) for item in existing
                ):
                    continue
                if any(
                    has_common_endpoint_pair(candidate, item) for item in existing
                ):
                    continue
                if not any(arrows(candidate) & arrows(item) for item in existing):
                    continue
                if require_dynkin and not separated_is_dynkin((*existing, candidate)):
                    continue
                if candidate not in result:
                    result.append(candidate)
    return tuple(result)


def overlap_census() -> dict[str, int]:
    pairs = pair_embeddings()
    dynkin_pairs = tuple(pair for pair in pairs if separated_is_dynkin(pair))
    assert len(dynkin_pairs) == 7
    rejected_pair_certificates = tuple(
        separated_tits_certificate(pair)
        for pair in pairs
        if pair not in dynkin_pairs
    )
    assert len(rejected_pair_certificates) == 11
    assert all(item is not None for item in rejected_pair_certificates)

    identical = tuple(
        pair for pair in dynkin_pairs if pair[0] == pair[1]
    )
    common_endpoints = tuple(
        pair
        for pair in dynkin_pairs
        if pair not in identical and has_common_endpoint_pair(*pair)
    )
    single_pair_overlaps = tuple(
        pair
        for pair in dynkin_pairs
        if pair not in identical and pair not in common_endpoints
    )
    assert len(identical) == 1
    assert len(common_endpoints) == 2
    assert len(single_pair_overlaps) == 4
    for first, second in single_pair_overlaps:
        shared = arrows(first) & arrows(second)
        assert len(shared) == 2
        assert all((target, source) in shared for source, target in shared)

    raw_triple_extensions = tuple(
        (pair, third)
        for pair in single_pair_overlaps
        for third in extensions(pair, 3, require_dynkin=False)
    )
    triple_extensions = tuple(
        third
        for pair, third in raw_triple_extensions
        if separated_is_dynkin((*pair, third))
    )
    assert triple_extensions == ()
    rejected_triple_certificates = tuple(
        separated_tits_certificate((*pair, third))
        for pair, third in raw_triple_extensions
    )
    assert all(item is not None for item in rejected_triple_certificates)
    certificates = (*rejected_pair_certificates, *rejected_triple_certificates)
    return {
        "raw_arrow_sharing_identifications": len(pairs),
        "dynkin_pair_identifications": len(dynkin_pairs),
        "identical_embeddings": len(identical),
        "common_endpoint_embeddings": len(common_endpoints),
        "single_bitransit_pair_embeddings": len(single_pair_overlaps),
        "three_diamond_overlap_extensions": len(triple_extensions),
        "raw_three_diamond_extensions": len(raw_triple_extensions),
        "nonpositive_tits_certificates": len(certificates),
        "certificate_max_coefficient": max(
            max(certificate) for certificate in certificates if certificate
        ),
    }


def main() -> None:
    print("diamond-overlap", overlap_census())


if __name__ == "__main__":
    main()
