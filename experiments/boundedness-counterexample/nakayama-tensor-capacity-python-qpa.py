"""Generate exact tensor-square relation tables for cyclic Nakayama pools."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import qpa


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.boundedness_qpa import (  # noqa: E402
    orthogonal_using_closure,
    self_orthogonal_closure,
)


def labels(rank: int):
    return [f"a{index}" for index in range(rank)]


def relation_path(parent, rank: int, start: int, length: int):
    result = parent.generator(f"a{start}")
    for offset in range(1, length):
        result = result * parent.generator(f"a{(start + offset) % rank}")
    return result


def build_original(kupisch: tuple[int, ...]):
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
    quotient = parent.quotient(
        [
            relation_path(parent, rank, start, length)
            for start, length in enumerate(kupisch)
        ]
    )
    if quotient.dimension() != str(sum(kupisch)):
        raise RuntimeError((kupisch, quotient.dimension()))
    return quotient


def residue_degree(module):
    endomorphisms = module.endomorphism_algebra()
    return endomorphisms.dimension - len(endomorphisms.radical_basis_matrices)


def analyze(kupisch: tuple[int, ...]):
    quotient = build_original(kupisch)
    modules = qpa.QuiverAlgebra.from_quotient_algebra(
        quotient
    ).all_indec_modules_of_length_at_most(max(kupisch))
    if len(modules) != sum(kupisch):
        raise RuntimeError((kupisch, len(modules)))

    closures = {}
    unresolved = []
    for index, module in enumerate(modules):
        closure = self_orthogonal_closure(module, 128, 512)
        if closure.status == "certified":
            closures[index] = closure
        elif closure.status == "unresolved":
            unresolved.append(index)
    residues = {index: residue_degree(modules[index]) for index in closures}
    elementary = [index for index in closures if residues[index] == 1]

    positive = set()
    strong = set()
    for source_position, source_index in enumerate(elementary):
        for target_position, target_index in enumerate(elementary):
            source = modules[source_index]
            target = modules[target_index]
            if orthogonal_using_closure(source, closures[source_index], target):
                positive.add((source_position, target_position))
                if not source.hom_basis_to(target):
                    strong.add((source_position, target_position))

    return {
        "field": "GF(2)",
        "module_side": "right",
        "kupisch": list(kupisch),
        "rank": len(kupisch),
        "algebra_dimension": int(quotient.dimension()),
        "indecomposables": len(modules),
        "certified_self_orthogonal": len(closures),
        "certified_elementary_types": len(elementary),
        "unresolved": unresolved,
        "exotic_residue_degrees": sorted(
            residues[index] for index in closures if residues[index] != 1
        ),
        "modules": [
            {
                "position": position,
                "module_index": index,
                "dimension_vector": list(modules[index].dimension_vector),
                "projective": modules[index].is_projective,
                "injective": modules[index].is_injective,
                "residue_degree": residues[index],
            }
            for position, index in enumerate(elementary)
        ],
        "positive_edges_including_diagonal": len(positive),
        "positive_edges": [list(edge) for edge in sorted(positive)],
        "strong_edges": len(strong),
        "strong_edges_list": [list(edge) for edge in sorted(strong)],
        "tensor_square_vertices": len(elementary) ** 2,
        "threshold": len(kupisch) ** 2 + 1,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--kupisch", required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    kupisch = tuple(int(entry) for entry in args.kupisch.split(","))
    result = analyze(kupisch)
    args.output.write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    print(
        json.dumps(
            {
                key: result[key]
                for key in (
                    "kupisch",
                    "rank",
                    "algebra_dimension",
                    "indecomposables",
                    "certified_self_orthogonal",
                    "certified_elementary_types",
                    "positive_edges_including_diagonal",
                    "strong_edges",
                    "tensor_square_vertices",
                    "threshold",
                )
            },
            sort_keys=True,
        ),
        flush=True,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
