"""Compatibility graphs after one block-idempotent compression of the coil."""

from __future__ import annotations

import argparse
import importlib.util
import itertools
import json
import sys
from pathlib import Path

import qpa


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))

from lib.boundedness_qpa import (  # noqa: E402
    isomorphism_type_index,
    mutually_orthogonal,
    self_orthogonal_closure,
)


def load(name: str, filename: str):
    specification = importlib.util.spec_from_file_location(name, HERE / filename)
    if specification is None or specification.loader is None:
        raise RuntimeError(f"could not load {filename}")
    module = importlib.util.module_from_spec(specification)
    sys.modules[name] = module
    specification.loader.exec_module(module)
    return module


probe = load("coil_probe", "probe.py")
compression = load("coil_block_compression", "block_compression.py")


def maximum_clique(adjacency):
    best = []

    def expand(clique, candidates):
        nonlocal best
        if len(clique) + len(candidates) <= len(best):
            return
        while candidates:
            if len(clique) + len(candidates) <= len(best):
                return
            vertex = candidates.pop()
            next_clique = [*clique, vertex]
            if len(next_clique) > len(best):
                best = next_clique
            expand(
                next_clique,
                [other for other in candidates if other in adjacency[vertex]],
            )

    expand([], list(range(len(adjacency))))
    return tuple(sorted(best))


def source_types(prime: int, bound: int):
    field, original, algebra = probe.build(prime)
    candidates = []

    def append(label, module):
        if isomorphism_type_index([item for _, item in candidates], module) is None:
            candidates.append((label, module))

    append("Z", probe.module_z(field, algebra))
    for family, modules in (
        ("P", original.indecomposable_projectives()),
        ("I", original.indecomposable_injectives()),
    ):
        for index, module in enumerate(modules):
            append(f"{family}{index + 1}", module)
    for index, module in enumerate(algebra.all_indec_modules_of_length_at_most(bound)):
        closure = self_orthogonal_closure(module, 128, 512)
        if closure.status == "certified":
            append(f"M{index}", module)
    return original, candidates


def run(prime: int, bound: int, left: int, right: int):
    original, sources = source_types(prime, bound)
    partition = compression.pair_partition(left, right)
    target = compression.build_target(prime, partition)
    embedding = compression.inclusion(original, target, partition)
    types = []
    provenance = []
    occurrences = 0
    for label, source in sources:
        for summand in source.restrict_scalars(embedding).decompose():
            occurrences += 1
            existing = isomorphism_type_index(types, summand)
            if existing is None:
                types.append(summand)
                provenance.append([label])
            else:
                provenance[existing].append(label)
    closures = {}
    status_counts = {"certified": 0, "rejected": 0, "unresolved": 0}
    for index, module in enumerate(types):
        closure = self_orthogonal_closure(module, 1024, 32768)
        status_counts[closure.status] += 1
        if closure.status == "certified":
            closures[index] = closure
    certified = list(closures)
    adjacency = [set() for _ in certified]
    for left_position, right_position in itertools.combinations(range(len(certified)), 2):
        left_index = certified[left_position]
        right_index = certified[right_position]
        if mutually_orthogonal(
            types[left_index], closures[left_index], types[right_index], closures[right_index]
        ):
            adjacency[left_position].add(right_position)
            adjacency[right_position].add(left_position)
    clique_positions = maximum_clique(adjacency)
    clique = [certified[position] for position in clique_positions]
    rank = max(partition) + 1
    result = {
        "field": f"GF({prime})",
        "source_bound": bound,
        "source_types": len(sources),
        "merged_vertices": [left + 1, right + 1],
        "target_rank": rank,
        "target_dimension": int(target.dimension()),
        "restricted_occurrences": occurrences,
        "restricted_types": len(types),
        "status_counts": status_counts,
        "compatible_pairs": sum(map(len, adjacency)) // 2,
        "maximum_clique": len(clique),
        "clique": [
            {
                "dimension_vector": list(types[index].dimension_vector),
                "source_labels": provenance[index],
            }
            for index in clique
        ],
        "witness": len(clique) > rank,
    }
    print(json.dumps(result, sort_keys=True), flush=True)
    if result["witness"]:
        total = qpa.MatrixModule.direct_sum([types[index] for index in clique])
        if total is None:
            raise RuntimeError("could not form witness")
        print(
            json.dumps({
                "witness_closure": self_orthogonal_closure(total, 4096, 131072).status,
                "witness_annihilator": len(total.annihilator()),
            }, sort_keys=True),
            flush=True,
        )
        print("BLOCK-COMPRESSION-WITNESS", flush=True)
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--prime", type=int, default=2)
    parser.add_argument("--bound", type=int, default=4)
    parser.add_argument("--pair", default="1,3")
    args = parser.parse_args()
    left, right = (int(value) - 1 for value in args.pair.split(","))
    run(args.prime, args.bound, left, right)


if __name__ == "__main__":
    main()
