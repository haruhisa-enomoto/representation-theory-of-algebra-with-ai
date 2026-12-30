"""Scan symmetry classes of the amalgamated RS family for exotic residues."""

from __future__ import annotations

import argparse
import importlib.util
import itertools
import json
import sys
from pathlib import Path

import qpa


ROOT = Path(__file__).resolve().parents[3]
PROGRAM = (
    ROOT
    / "experiments/boundedness-counterexample/rickard-schofield"
    / "amalgamated_parameters.py"
)
sys.path.insert(0, str(ROOT))

from lib.boundedness_qpa import orthogonal_using_closure  # noqa: E402


def load():
    specification = importlib.util.spec_from_file_location("rs_parameters", PROGRAM)
    if specification is None or specification.loader is None:
        raise RuntimeError("could not load amalgamated_parameters.py")
    module = importlib.util.module_from_spec(specification)
    sys.modules["rs_parameters"] = module
    specification.loader.exec_module(module)
    return module


parameters_probe = load()


def residue_degree(module: qpa.MatrixModule) -> tuple[int, int, int]:
    endomorphisms = module.endomorphism_algebra()
    dimension = endomorphisms.dimension
    radical_dimension = len(endomorphisms.radical_basis_matrices)
    return dimension, radical_dimension, dimension - radical_dimension


def maximum_clique_with_required(adjacency, required):
    return parameters_probe.amalgam.maximum_clique_containing(adjacency, [required])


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


def analyze(arms: int, parameters, bound: int):
    quotient, algebra = parameters_probe.build(arms, parameters)
    raw_modules = algebra.all_indec_modules_of_length_at_most(bound)
    candidates = []

    def append(label, module):
        if any(parameters_probe.amalgam.isomorphic(module, old) for _, old in candidates):
            return
        candidates.append((label, module))

    for family, modules in (
        ("P", quotient.indecomposable_projectives()),
        ("I", quotient.indecomposable_injectives()),
    ):
        for index, module in enumerate(modules):
            append(f"{family}{index + 1}", module)
    for index, module in enumerate(raw_modules):
        append(f"M{index}", module)

    certified = []
    closures = {}
    residues = {}
    for index, (_, module) in enumerate(candidates):
        closure = parameters_probe.self_orthogonal_closure(module, 256, 1024)
        if closure.status == "certified":
            certified.append(index)
            closures[index] = closure
            residues[index] = residue_degree(module)
    exotic = [index for index in certified if residues[index][2] > 1]
    directed_edges = [set() for _ in certified]
    for source_position, source_index in enumerate(certified):
        for target_position, target_index in enumerate(certified):
            if source_position == target_position:
                continue
            if candidates[source_index][1].hom_basis_to(candidates[target_index][1]):
                continue
            if orthogonal_using_closure(
                candidates[source_index][1],
                closures[source_index],
                candidates[target_index][1],
            ):
                directed_edges[source_position].add(target_position)
    sequence = longest_sequence(directed_edges)
    exotic_rows = []
    if exotic:
        positions = {index: position for position, index in enumerate(certified)}
        adjacency = [set() for _ in certified]
        for left_position, left in enumerate(certified):
            for right in certified[left_position + 1 :]:
                if parameters_probe.mutually_orthogonal(
                    candidates[left][1],
                    closures[left],
                    candidates[right][1],
                    closures[right],
                ):
                    right_position = positions[right]
                    adjacency[left_position].add(right_position)
                    adjacency[right_position].add(left_position)
        for index in exotic:
            through = maximum_clique_with_required(adjacency, positions[index])
            exotic_rows.append(
                {
                    "label": candidates[index][0],
                    "dimension_vector": list(candidates[index][1].dimension_vector),
                    "endomorphism_dimension": residues[index][0],
                    "radical_dimension": residues[index][1],
                    "residue_degree": residues[index][2],
                    "maximum_clique_through_type": len(through),
                    "clique_labels": [
                        candidates[certified[position]][0] for position in through
                    ],
                    "clique_residue_degrees": [
                        residues[certified[position]][2] for position in through
                    ],
                }
            )
    return {
        "parameters": list(parameters),
        "raw_indec": len(raw_modules),
        "candidate_types": len(candidates),
        "certified_types": len(certified),
        "directed_edges": sum(map(len, directed_edges)),
        "longest_nonnegative_semiorthogonal_sequence": len(sequence),
        "sequence_labels": [candidates[certified[position]][0] for position in sequence],
        "tensor_permutation_candidate": len(sequence) > arms + 2,
        "exotic_types": exotic_rows,
        "tensor_candidates": sum(
            int(row["maximum_clique_through_type"] >= arms + 2)
            for row in exotic_rows
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--arms", type=int, choices=(2, 3, 4), action="append")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    all_results = []
    configurations = ((2, 5), (3, 5), (4, 4))
    if args.arms:
        configurations = tuple(item for item in configurations if item[0] in args.arms)
    for arms, bound in configurations:
        rows = []
        representatives = parameters_probe.orbit_representatives(arms)
        for position, parameters in enumerate(representatives):
            row = analyze(arms, parameters, bound)
            rows.append(row)
            print(
                f"arms={arms} case={position + 1}/{len(representatives)}"
                f" indec={row['raw_indec']} certified={row['certified_types']}"
                f" exotic={len(row['exotic_types'])}"
                f" sequence={row['longest_nonnegative_semiorthogonal_sequence']}"
                f" tensor={row['tensor_candidates']}",
                flush=True,
            )
            if row["tensor_candidates"]:
                print("TENSOR-SPLITTING-CANDIDATE", json.dumps(row), flush=True)
        aggregate = {
            "arms": arms,
            "rank": arms + 2,
            "bound": bound,
            "orbits": len(rows),
            "raw_indec_occurrences": sum(row["raw_indec"] for row in rows),
            "certified_type_occurrences": sum(row["certified_types"] for row in rows),
            "exotic_type_occurrences": sum(len(row["exotic_types"]) for row in rows),
            "tensor_candidates": sum(row["tensor_candidates"] for row in rows),
            "maximum_sequence": max(
                row["longest_nonnegative_semiorthogonal_sequence"] for row in rows
            ),
            "tensor_permutation_candidates": sum(
                row["tensor_permutation_candidate"] for row in rows
            ),
            "rows": rows,
        }
        all_results.append(aggregate)
        print(json.dumps({key: value for key, value in aggregate.items() if key != "rows"}, sort_keys=True), flush=True)
    if args.output:
        args.output.write_text(
            json.dumps({"field": "GF(2)", "results": all_results}, indent=2, sort_keys=True)
            + "\n",
            encoding="utf-8",
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
