"""Scan full-rank cliques in the coil pair-compressions for exotic residues."""

from __future__ import annotations

import argparse
import importlib.util
import itertools
import json
import sys
from pathlib import Path

import qpa


ROOT = Path(__file__).resolve().parents[3]
EXPERIMENT = (
    ROOT
    / "experiments/boundedness-counterexample/happel-unger-coil"
    / "block_compression_clique.py"
)
sys.path.insert(0, str(ROOT))


def load():
    specification = importlib.util.spec_from_file_location("coil_clique", EXPERIMENT)
    if specification is None or specification.loader is None:
        raise RuntimeError("could not load block_compression_clique.py")
    module = importlib.util.module_from_spec(specification)
    sys.modules["coil_clique"] = module
    specification.loader.exec_module(module)
    return module


clique_probe = load()


def residue_degree(module: qpa.MatrixModule) -> tuple[int, int, int]:
    endomorphisms = module.endomorphism_algebra()
    dimension = endomorphisms.dimension
    radical_dimension = len(endomorphisms.radical_basis_matrices)
    return dimension, radical_dimension, dimension - radical_dimension


def maximum_clique_with_required(adjacency, required: int):
    best = [required]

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

    expand([required], sorted(adjacency[required]))
    return tuple(sorted(best))


def run_case(original, sources, left: int, right: int):
    partition = clique_probe.compression.pair_partition(left, right)
    target = clique_probe.compression.build_target(2, partition)
    embedding = clique_probe.compression.inclusion(original, target, partition)
    types = []
    provenance = []
    for label, source in sources:
        for summand in source.restrict_scalars(embedding).decompose():
            existing = clique_probe.isomorphism_type_index(types, summand)
            if existing is None:
                types.append(summand)
                provenance.append([label])
            else:
                provenance[existing].append(label)

    closures = {}
    residues = {}
    for index, module in enumerate(types):
        closure = clique_probe.self_orthogonal_closure(module, 1024, 32768)
        if closure.status == "certified":
            closures[index] = closure
            residues[index] = residue_degree(module)

    certified = list(closures)
    adjacency = [set() for _ in certified]
    for left_position, right_position in itertools.combinations(
        range(len(certified)), 2
    ):
        left_index = certified[left_position]
        right_index = certified[right_position]
        if clique_probe.mutually_orthogonal(
            types[left_index],
            closures[left_index],
            types[right_index],
            closures[right_index],
        ):
            adjacency[left_position].add(right_position)
            adjacency[right_position].add(left_position)

    exotic_positions = [
        position
        for position, index in enumerate(certified)
        if residues[index][2] > 1
    ]
    exotic = []
    for position in exotic_positions:
        index = certified[position]
        through = maximum_clique_with_required(adjacency, position)
        exotic.append(
            {
                "type_index": index,
                "dimension_vector": list(types[index].dimension_vector),
                "source_labels": provenance[index],
                "endomorphism_dimension": residues[index][0],
                "radical_dimension": residues[index][1],
                "residue_degree": residues[index][2],
                "maximum_clique_through_type": len(through),
                "clique_residue_degrees": [
                    residues[certified[item]][2] for item in through
                ],
            }
        )
    return {
        "merged_vertices": [left + 1, right + 1],
        "certified_types": len(certified),
        "exotic_types": exotic,
        "full_rank_exotic_types": sum(
            int(item["maximum_clique_through_type"] >= 6) for item in exotic
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    original, sources = clique_probe.source_types(2, 4)
    rows = []
    for left, right in itertools.combinations(range(7), 2):
        row = run_case(original, sources, left, right)
        rows.append(row)
        print(json.dumps(row, sort_keys=True), flush=True)
        if row["full_rank_exotic_types"]:
            print("TENSOR-SPLITTING-CANDIDATE", flush=True)
    totals = {
        "targets": len(rows),
        "certified_type_occurrences": sum(row["certified_types"] for row in rows),
        "exotic_type_occurrences": sum(len(row["exotic_types"]) for row in rows),
        "full_rank_exotic_type_occurrences": sum(
            row["full_rank_exotic_types"] for row in rows
        ),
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
