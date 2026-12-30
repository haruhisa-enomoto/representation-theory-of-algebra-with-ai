"""Block-idempotent rank compression of the Happel--Unger coil algebra."""

from __future__ import annotations

import argparse
import collections
import importlib.util
import itertools
import json
import sys
from pathlib import Path

import qpa


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))

from lib.boundedness_qpa import isomorphism_type_index, self_orthogonal_closure  # noqa: E402


specification = importlib.util.spec_from_file_location("coil_probe", HERE / "probe.py")
if specification is None or specification.loader is None:
    raise RuntimeError("could not load probe.py")
probe = importlib.util.module_from_spec(specification)
sys.modules["coil_probe"] = probe
specification.loader.exec_module(probe)


def pair_partition(left: int, right: int) -> tuple[int, ...]:
    blocks: list[list[int]] = []
    merged = {left, right}
    blocks.append(sorted(merged))
    blocks.extend([index] for index in range(7) if index not in merged)
    blocks.sort(key=min)
    assignment = [0] * 7
    for block, entries in enumerate(blocks):
        for entry in entries:
            assignment[entry] = block
    return tuple(assignment)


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


def build_target(prime: int, partition: tuple[int, ...]):
    field = qpa.Field.prime(prime)
    block_count = max(partition) + 1
    vertices = [f"b{index}" for index in range(block_count)]
    arrows = [
        (vertices[partition[probe.VERTICES.index(source)]],
         vertices[partition[probe.VERTICES.index(target)]], label)
        for source, target, label in probe.ARROWS
    ]
    parent = qpa.PathAlgebra(field, qpa.Quiver(vertices, arrows))
    generators = {label: parent.generator(label) for _, _, label in probe.ARROWS}
    relations = [
        generators["a"] * generators["b"] * generators["g"],
        generators["d"] * generators["e"] * generators["n"],
        generators["a"] * generators["b"] * generators["e"] * generators["n"],
    ]
    for first_source, first_target, first_label in probe.ARROWS:
        for second_source, _, second_label in probe.ARROWS:
            first_index = probe.VERTICES.index(first_target)
            second_index = probe.VERTICES.index(second_source)
            if (
                partition[first_index] == partition[second_index]
                and first_target != second_source
            ):
                relations.append(generators[first_label] * generators[second_label])
    quotient = parent.quotient(relations)
    expected = block_count + 14
    if int(quotient.dimension()) != expected:
        raise RuntimeError((partition, int(quotient.dimension()), expected))
    return quotient


def inclusion(original, target, partition):
    images = []
    for block in range(max(partition) + 1):
        vertices = [
            original.generator(probe.VERTICES[index])
            for index, assigned in enumerate(partition)
            if assigned == block
        ]
        images.append(sum(vertices[1:], vertices[0]))
    images.extend(original.generator(label) for _, _, label in probe.ARROWS)
    return qpa.AlgebraHomomorphism.quotient_to_quotient(
        target, original, images, generators_with_one=True
    )


def basic(module):
    types = []
    for summand in module.decompose():
        if isomorphism_type_index(types, summand) is None:
            types.append(summand)
    return types


def analyze(name, module, map_to_original, rank):
    restricted = module.restrict_scalars(map_to_original)
    types = basic(restricted)
    candidate = qpa.MatrixModule.direct_sum(types)
    if candidate is None:
        raise RuntimeError("empty restricted candidate")
    closure = self_orthogonal_closure(candidate, 1024, 32768)
    return {
        "source": name,
        "restricted_occurrences": len(restricted.decompose()),
        "restricted_basic_summands": len(types),
        "dimension_vectors": [list(item.dimension_vector) for item in types],
        "status": closure.status,
        "closure_types": len(closure.types),
        "witness": closure.status == "certified" and len(types) > rank,
    }


def source_modules(prime: int):
    field, original, algebra = probe.build(prime)
    z = probe.module_z(field, algebra)
    projectives = original.indecomposable_projectives()
    injectives = original.indecomposable_injectives()
    small = algebra.all_indec_modules_of_length_at_most(4)
    z_clique = [z, projectives[0], projectives[1], projectives[5], injectives[6], small[13], small[17]]
    sources = {
        "Z": z,
        "regular": qpa.MatrixModule.direct_sum(projectives),
        "injective_cogenerator": qpa.MatrixModule.direct_sum(injectives),
        "Z_full_clique": qpa.MatrixModule.direct_sum(z_clique),
    }
    if any(module is None for module in sources.values()):
        raise RuntimeError("could not form a source direct sum")
    for name, module in sources.items():
        if len(basic(module)) != (1 if name == "Z" else 7):
            raise RuntimeError(f"source {name} is not basic with the expected size")
        if self_orthogonal_closure(module, 128, 1024).status != "certified":
            raise RuntimeError(f"source {name} is not certified self-orthogonal")
    return original, sources


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--prime", type=int, default=2)
    parser.add_argument("--blocks", type=int, default=6)
    parser.add_argument("--verbose", action="store_true")
    args = parser.parse_args()
    original, sources = source_modules(args.prime)
    if args.blocks == 6:
        partitions = [pair_partition(left, right) for left, right in itertools.combinations(range(7), 2)]
    else:
        partitions = [
            partition
            for partition in set_partitions(7)
            if max(partition) + 1 == args.blocks
        ]
    status_counts = {
        name: collections.Counter() for name in sources
    }
    best_certified = {name: (0, None) for name in sources}
    for partition in partitions:
        target = build_target(args.prime, partition)
        embedding = inclusion(original, target, partition)
        rank = max(partition) + 1
        rows = [
            analyze(name, module, embedding, rank)
            for name, module in sources.items()
        ]
        for row in rows:
            name = row["source"]
            status_counts[name][row["status"]] += 1
            if (
                row["status"] == "certified"
                and row["restricted_basic_summands"] > best_certified[name][0]
            ):
                best_certified[name] = (
                    row["restricted_basic_summands"],
                    {"partition": partition, "row": row},
                )
        if args.verbose:
            print(
                json.dumps({
                    "field": f"GF({args.prime})",
                    "partition": partition,
                    "rank": rank,
                    "dimension": int(target.dimension()),
                    "rows": rows,
                }, sort_keys=True),
                flush=True,
            )
        if any(row["witness"] for row in rows):
            print(
                json.dumps({"partition": partition, "rows": rows}, sort_keys=True),
                flush=True,
            )
            print("RESTRICTION-WITNESS", flush=True)
            return
    print(
        json.dumps({
            "field": f"GF({args.prime})",
            "rank": args.blocks,
            "partitions": len(partitions),
            "status_counts": status_counts,
            "best_certified": best_certified,
            "witnesses": 0,
        }, sort_keys=True),
        flush=True,
    )


if __name__ == "__main__":
    main()
