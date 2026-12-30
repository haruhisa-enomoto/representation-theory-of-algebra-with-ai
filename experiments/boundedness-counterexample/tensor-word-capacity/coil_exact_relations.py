"""Build exact positive/strong relations in one compressed-coil module pool."""

from __future__ import annotations

import argparse
import importlib.util
import json
import sys
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
PROGRAM = (
    ROOT
    / "experiments/boundedness-counterexample/tensor-amplification"
    / "coil_directed_sequences.py"
)
sys.path.insert(0, str(ROOT))

from lib.boundedness_qpa import orthogonal_using_closure  # noqa: E402


def load():
    specification = importlib.util.spec_from_file_location(
        "coil_exact_relations_source", PROGRAM
    )
    if specification is None or specification.loader is None:
        raise RuntimeError(PROGRAM)
    module = importlib.util.module_from_spec(specification)
    sys.modules["coil_exact_relations_source"] = module
    specification.loader.exec_module(module)
    return module


source = load()


def residue_degree(module) -> int:
    endomorphisms = module.endomorphism_algebra()
    return endomorphisms.dimension - len(endomorphisms.radical_basis_matrices)


def analyze(left: int, right: int):
    started = time.monotonic()
    original, sources = source.probe.source_types(2, 4)
    partition = source.probe.compression.pair_partition(left, right)
    target = source.probe.compression.build_target(2, partition)
    embedding = source.probe.compression.inclusion(original, target, partition)
    types = []
    provenance = []
    for label, module in sources:
        for summand in module.restrict_scalars(embedding).decompose():
            existing = source.probe.isomorphism_type_index(types, summand)
            if existing is None:
                types.append(summand)
                provenance.append([label])
            else:
                provenance[existing].append(label)

    certified = []
    closures = {}
    unresolved = 0
    for index, module in enumerate(types):
        closure = source.probe.self_orthogonal_closure(module, 1024, 32768)
        if closure.status == "certified":
            certified.append(index)
            closures[index] = closure
        elif closure.status == "unresolved":
            unresolved += 1

    residues = [residue_degree(types[index]) for index in certified]
    if any(degree != 1 for degree in residues):
        raise RuntimeError(f"non-elementary residues: {residues}")
    positive = set()
    strong = set()
    for source_position, source_index in enumerate(certified):
        for target_position, target_index in enumerate(certified):
            source_module = types[source_index]
            target_module = types[target_index]
            if orthogonal_using_closure(
                source_module, closures[source_index], target_module
            ):
                positive.add((source_position, target_position))
                if not source_module.hom_basis_to(target_module):
                    strong.add((source_position, target_position))

    rank = max(partition) + 1
    return {
        "field": "GF(2)",
        "source_module_dimension_bound": 4,
        "merged_vertices": [left + 1, right + 1],
        "target_rank": rank,
        "target_dimension": int(target.dimension()),
        "threshold": rank**2 + 1,
        "restricted_types": len(types),
        "certified_elementary_types": len(certified),
        "unresolved": unresolved,
        "positive_edges_including_diagonal": len(positive),
        "strong_edges": len(strong),
        "modules": [
            {
                "position": position,
                "type_index": index,
                "dimension_vector": list(types[index].dimension_vector),
                "source_labels": provenance[index],
                "residue_degree": residues[position],
            }
            for position, index in enumerate(certified)
        ],
        "positive_edges": [list(edge) for edge in sorted(positive)],
        "strong_edges_list": [list(edge) for edge in sorted(strong)],
        "seconds": round(time.monotonic() - started, 6),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pair", default="4,5")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    left, right = (int(value) - 1 for value in args.pair.split(","))
    if not (0 <= left < right < 7):
        parser.error("--pair must be two distinct vertices from 1,...,7")
    result = analyze(left, right)
    args.output.write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    print(json.dumps({
        key: result[key]
        for key in (
            "field",
            "merged_vertices",
            "target_rank",
            "target_dimension",
            "restricted_types",
            "certified_elementary_types",
            "unresolved",
            "positive_edges_including_diagonal",
            "strong_edges",
            "seconds",
        )
    }, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
