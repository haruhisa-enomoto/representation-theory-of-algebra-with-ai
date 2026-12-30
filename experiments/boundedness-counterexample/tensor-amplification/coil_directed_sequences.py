"""Find long nonnegative semiorthogonal sequences in compressed coil pools."""

from __future__ import annotations

import argparse
import importlib.util
import itertools
import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
PROGRAM = (
    ROOT
    / "experiments/boundedness-counterexample/happel-unger-coil"
    / "block_compression_clique.py"
)
sys.path.insert(0, str(ROOT))

from lib.boundedness_qpa import orthogonal_using_closure  # noqa: E402


def load():
    specification = importlib.util.spec_from_file_location("coil_clique_directed", PROGRAM)
    if specification is None or specification.loader is None:
        raise RuntimeError("could not load block_compression_clique.py")
    module = importlib.util.module_from_spec(specification)
    sys.modules["coil_clique_directed"] = module
    specification.loader.exec_module(module)
    return module


probe = load()


def longest_sequence(edges):
    best = ()
    seen = set()

    def extend(sequence, remaining):
        nonlocal best
        key = frozenset(sequence)
        if key in seen:
            return
        seen.add(key)
        if len(sequence) > len(best):
            best = tuple(sequence)
        for vertex in tuple(remaining):
            if all(vertex in edges[old] for old in sequence):
                extend(
                    [*sequence, vertex],
                    [other for other in remaining if other != vertex],
                )

    extend([], list(range(len(edges))))
    return best


def run_case(original, sources, left: int, right: int):
    partition = probe.compression.pair_partition(left, right)
    target = probe.compression.build_target(2, partition)
    embedding = probe.compression.inclusion(original, target, partition)
    types = []
    provenance = []
    for label, source in sources:
        for summand in source.restrict_scalars(embedding).decompose():
            existing = probe.isomorphism_type_index(types, summand)
            if existing is None:
                types.append(summand)
                provenance.append([label])
            else:
                provenance[existing].append(label)
    closures = {}
    certified = []
    for index, module in enumerate(types):
        closure = probe.self_orthogonal_closure(module, 1024, 32768)
        if closure.status == "certified":
            closures[index] = closure
            certified.append(index)
    edges = [set() for _ in certified]
    for source_position, source_index in enumerate(certified):
        for target_position, target_index in enumerate(certified):
            if source_position == target_position:
                continue
            if types[source_index].hom_basis_to(types[target_index]):
                continue
            if orthogonal_using_closure(
                types[source_index], closures[source_index], types[target_index]
            ):
                edges[source_position].add(target_position)
    sequence = longest_sequence(edges)
    return {
        "merged_vertices": [left + 1, right + 1],
        "certified_types": len(certified),
        "directed_edges": sum(map(len, edges)),
        "longest_nonnegative_semiorthogonal_sequence": len(sequence),
        "sequence": [
            {
                "dimension_vector": list(types[certified[position]].dimension_vector),
                "source_labels": provenance[certified[position]],
            }
            for position in sequence
        ],
        "tensor_permutation_candidate": len(sequence) > 6,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    original, sources = probe.source_types(2, 4)
    rows = []
    for left, right in itertools.combinations(range(7), 2):
        row = run_case(original, sources, left, right)
        rows.append(row)
        print(json.dumps(row, sort_keys=True), flush=True)
        if row["tensor_permutation_candidate"]:
            print("TENSOR-PERMUTATION-CANDIDATE", flush=True)
    totals = {
        "targets": len(rows),
        "maximum_sequence": max(row["longest_nonnegative_semiorthogonal_sequence"] for row in rows),
        "candidate_targets": sum(row["tensor_permutation_candidate"] for row in rows),
    }
    print(json.dumps(totals, sort_keys=True), flush=True)
    if args.output:
        args.output.write_text(
            json.dumps({"rows": rows, "totals": totals}, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
