#!/usr/bin/env python3
"""Test vertex-partition rank compression of explicit Nakayama self-orthogonal modules."""

from __future__ import annotations

import argparse
import itertools
import json
import platform
import sys
from dataclasses import dataclass
from importlib.metadata import version
from pathlib import Path

import qpa


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.boundedness_qpa import (  # noqa: E402
    isomorphism_type_index,
    mutually_orthogonal,
    self_orthogonal_closure,
)


KUPISCH_FAMILIES = (
    (3, 4, 4, 4),
    (5, 6, 6),
    (3, 4, 3, 4),
    (5, 6, 5, 6, 6, 6),
)
TARGET_SEARCHES = (
    ((3, 4, 3, 4), (0, 1, 0, 2), 6),
    ((3, 4, 3, 4), (0, 1, 2, 1), 6),
    ((3, 4, 4, 4), (0, 1, 0, 2), 6),
    ((3, 4, 4, 4), (0, 1, 2, 1), 6),
    ((5, 6, 5, 6, 6, 6), (0, 1, 0, 2, 3, 4), 6),
    ((5, 6, 5, 6, 6, 6), (0, 1, 2, 0, 3, 4), 6),
    ((5, 6, 5, 6, 6, 6), (0, 1, 2, 1, 3, 4), 6),
    ((5, 6, 5, 6, 6, 6), (0, 1, 2, 3, 0, 4), 6),
    ((5, 6, 5, 6, 6, 6), (0, 1, 2, 3, 1, 4), 6),
    ((5, 6, 5, 6, 6, 6), (0, 1, 2, 3, 2, 4), 6),
    ((5, 6, 5, 6, 6, 6), (0, 1, 2, 3, 4, 1), 6),
    ((5, 6, 5, 6, 6, 6), (0, 1, 2, 3, 4, 2), 6),
    ((5, 6, 5, 6, 6, 6), (0, 1, 2, 3, 4, 3), 6),
    ((5, 6, 5, 6, 6, 6), (0, 1, 0, 2, 0, 3), 6),
    ((5, 6, 5, 6, 6, 6), (0, 1, 2, 1, 3, 1), 6),
)


@dataclass
class SourceData:
    original: qpa.QuotientAlgebra
    modules: list[qpa.MatrixModule]
    self_orthogonal_indices: list[int]


def set_partitions(size: int):
    assignment = [0] * size

    def extend(position: int, maximum: int):
        if position == size:
            yield tuple(assignment)
            return
        for block in range(maximum + 2):
            assignment[position] = block
            yield from extend(position + 1, max(maximum, block))

    yield from extend(1, 0)


def labels(rank: int) -> list[str]:
    return [f"a{index}" for index in range(rank)]


def relation_path(parent: qpa.PathAlgebra, rank: int, start: int, length: int):
    result = parent.generator(f"a{start}")
    for offset in range(1, length):
        result = result * parent.generator(f"a{(start + offset) % rank}")
    return result


def build_original(kupisch: tuple[int, ...]) -> qpa.QuotientAlgebra:
    rank = len(kupisch)
    vertices = [f"v{index}" for index in range(rank)]
    parent = qpa.PathAlgebra(
        qpa.Field.prime(2),
        qpa.Quiver(
            vertices,
            [
                (vertices[index], vertices[(index + 1) % rank], f"a{index}")
                for index in range(rank)
            ],
        ),
    )
    quotient = parent.quotient([
        relation_path(parent, rank, start, length)
        for start, length in enumerate(kupisch)
    ])
    if quotient.dimension() != str(sum(kupisch)):
        raise RuntimeError((kupisch, quotient.dimension()))
    return quotient


def make_source(kupisch: tuple[int, ...]) -> SourceData:
    original = build_original(kupisch)
    modules = qpa.QuiverAlgebra.from_quotient_algebra(
        original
    ).all_indec_modules_of_length_at_most(max(kupisch))
    if len(modules) != sum(kupisch):
        raise RuntimeError((kupisch, len(modules)))
    self_orthogonal_indices = []
    for index, module in enumerate(modules):
        closure = self_orthogonal_closure(module, 128, 512)
        if closure.status == "certified":
            self_orthogonal_indices.append(index)
        elif closure.status == "unresolved":
            raise RuntimeError(f"unresolved source module {kupisch} index {index}")
    return SourceData(original, modules, self_orthogonal_indices)


def build_subalgebra(
    kupisch: tuple[int, ...], partition: tuple[int, ...]
) -> qpa.QuotientAlgebra:
    rank = len(kupisch)
    block_count = max(partition) + 1
    vertices = [f"b{block}" for block in range(block_count)]
    parent = qpa.PathAlgebra(
        qpa.Field.prime(2),
        qpa.Quiver(
            vertices,
            [
                (
                    vertices[partition[index]],
                    vertices[partition[(index + 1) % rank]],
                    f"a{index}",
                )
                for index in range(rank)
            ],
        ),
    )
    relations = [
        parent.generator(f"a{first}") * parent.generator(f"a{second}")
        for first in range(rank)
        for second in range(rank)
        if partition[(first + 1) % rank] == partition[second]
        and second != (first + 1) % rank
    ]
    relations.extend([
        relation_path(parent, rank, start, length)
        for start, length in enumerate(kupisch)
    ])
    quotient = parent.quotient(relations)
    expected = block_count + sum(kupisch) - rank
    if quotient.dimension() != str(expected):
        raise RuntimeError((kupisch, partition, expected, quotient.dimension()))
    return quotient


def maximum_clique(vertices: list[int], edges: set[tuple[int, int]]) -> tuple[int, ...]:
    best: tuple[int, ...] = ()
    for size in range(1, len(vertices) + 1):
        found = next(
            (
                choice
                for choice in itertools.combinations(vertices, size)
                if all(tuple(sorted(pair)) in edges for pair in itertools.combinations(choice, 2))
            ),
            None,
        )
        if found is None:
            break
        best = found
    return best


def compatibility_data(
    modules: list[qpa.MatrixModule], closures: dict[int, object]
) -> tuple[set[tuple[int, int]], tuple[int, ...]]:
    edges = set()
    certified = list(closures)
    for position, left in enumerate(certified):
        for right in certified[position + 1 :]:
            if mutually_orthogonal(
                modules[left], closures[left], modules[right], closures[right]
            ):
                edges.add((left, right))
    return edges, maximum_clique(certified, edges)


def inclusion_for_partition(
    source: SourceData,
    kupisch: tuple[int, ...],
    partition: tuple[int, ...],
    subalgebra: qpa.QuotientAlgebra,
) -> qpa.AlgebraHomomorphism:
    block_images = []
    for block in range(max(partition) + 1):
        vertices = [
            source.original.generator(f"v{index}")
            for index, assigned in enumerate(partition)
            if assigned == block
        ]
        block_images.append(sum(vertices[1:], vertices[0]))
    return qpa.AlgebraHomomorphism.quotient_to_quotient(
        subalgebra,
        source.original,
        block_images + [source.original.generator(label) for label in labels(len(kupisch))],
        generators_with_one=True,
    )


def run_restriction(
    source: SourceData, kupisch: tuple[int, ...], partition: tuple[int, ...]
) -> dict[str, object]:
    subalgebra = build_subalgebra(kupisch, partition)
    inclusion = inclusion_for_partition(source, kupisch, partition, subalgebra)
    restricted_types = []
    for source_index in source.self_orthogonal_indices:
        for summand in source.modules[source_index].restrict_scalars(inclusion).decompose():
            if isomorphism_type_index(restricted_types, summand) is None:
                restricted_types.append(summand)
    closures = {}
    unresolved = 0
    for index, module in enumerate(restricted_types):
        closure = self_orthogonal_closure(module, 256, 1024)
        if closure.status == "certified":
            closures[index] = closure
        elif closure.status == "unresolved":
            unresolved += 1
    edges, clique = compatibility_data(restricted_types, closures)
    target_rank = max(partition) + 1
    return {
        "partition": list(partition),
        "target_rank": target_rank,
        "target_dimension": target_rank + sum(kupisch) - len(kupisch),
        "restricted_types": len(restricted_types),
        "restricted_self_orthogonal": len(closures),
        "unresolved": unresolved,
        "compatible_pairs": len(edges),
        "maximum_clique_size": len(clique),
        "witness": len(clique) > target_rank,
    }


def search_target(
    kupisch: tuple[int, ...], partition: tuple[int, ...], bound: int
) -> dict[str, object]:
    quotient = build_subalgebra(kupisch, partition)
    algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
    modules = algebra.all_indec_modules_of_length_at_most(bound)
    closures = {}
    unresolved = 0
    for index, module in enumerate(modules):
        closure = self_orthogonal_closure(module, 256, 1024)
        if closure.status == "certified":
            closures[index] = closure
        elif closure.status == "unresolved":
            unresolved += 1
    edges, clique = compatibility_data(modules, closures)
    target_rank = max(partition) + 1
    return {
        "kupisch": list(kupisch),
        "partition": list(partition),
        "target_rank": target_rank,
        "module_dimension_bound": bound,
        "indecomposables": len(modules),
        "self_orthogonal": len(closures),
        "unresolved": unresolved,
        "compatible_pairs": len(edges),
        "maximum_clique_size": len(clique),
        "witness": len(clique) > target_rank,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=ROOT / "data/boundedness-counterexample/nakayama-rank-compression-gf2.json",
    )
    args = parser.parse_args()
    sources = {kupisch: make_source(kupisch) for kupisch in KUPISCH_FAMILIES}
    families = []
    for kupisch in KUPISCH_FAMILIES:
        source = sources[kupisch]
        rows = [
            run_restriction(source, kupisch, partition)
            for partition in set_partitions(len(kupisch))
            if max(partition) + 1 < len(kupisch)
        ]
        families.append({
            "kupisch": list(kupisch),
            "source_rank": len(kupisch),
            "source_dimension": sum(kupisch),
            "source_indec": len(source.modules),
            "source_self_orthogonal": len(source.self_orthogonal_indices),
            "proper_partition_count": len(rows),
            "rows": rows,
        })
    target_rows = [search_target(*scope) for scope in TARGET_SEARCHES]
    certificate = {
        "schema_version": 1,
        "experiment": "nakayama-rank-compression",
        "field": "GF(2)",
        "module_side": "right",
        "qpa_rust_version": version("qpa-rust"),
        "python_version": platform.python_version(),
        "construction": "B_partition = direct_sum of block-idempotent scalars plus J(A)",
        "families": families,
        "arbitrary_target_searches": target_rows,
        "summary": {
            "source_families": len(families),
            "proper_partitions": sum(int(family["proper_partition_count"]) for family in families),
            "restriction_witnesses": sum(
                bool(row["witness"]) for family in families for row in family["rows"]
            ),
            "restriction_unresolved": sum(
                int(row["unresolved"]) for family in families for row in family["rows"]
            ),
            "arbitrary_target_scopes": len(target_rows),
            "arbitrary_target_witnesses": sum(bool(row["witness"]) for row in target_rows),
            "arbitrary_target_unresolved": sum(int(row["unresolved"]) for row in target_rows),
        },
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(certificate, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(certificate["summary"], sort_keys=True))
    print(args.output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
