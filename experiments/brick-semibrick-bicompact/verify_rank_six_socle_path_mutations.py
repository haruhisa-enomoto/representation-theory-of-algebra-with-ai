"""Exhaust two-term simple-minded mutations for the two nonsplit rank-six path algebras."""

from __future__ import annotations

import argparse
import json
import sys
from importlib.metadata import version
from pathlib import Path

import qpa

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lib.rigid_simple_mutations_qpa import MutationGraph, explore_rigid_simple_mutations


VERTICES = ["s", "a", "b", "c", "d", "t"]
COMMON_ARROWS = ["sa", "sb", "ab", "ac", "bc", "bt", "cd", "ct"]
COMMON_ZEROS = ["sab", "abc", "bct"]
EXPECTED = {
    False: (116, 3664, 7956),
    True: (67, 1876, 4092),
}


def presentation(comparable):
    arrows = sorted(COMMON_ARROWS + ([] if comparable else ["ad"]))
    zeros = COMMON_ZEROS + ([] if comparable else ["sac", "acd"])
    equalities = [["abt", "act"], ["sac", "sbc"] if comparable else ["sad", "sbcd"]]
    return arrows, zeros, equalities


def make_algebra(field, arrows, zeros, equalities):
    quiver = qpa.Quiver(VERTICES, [(a[0], a[1], a) for a in arrows])
    paths = qpa.PathAlgebra(field, quiver)

    def path(vertices):
        result = paths.generator(vertices[:2])
        for i in range(1, len(vertices) - 1):
            result *= paths.generator(vertices[i:i + 2])
        return result

    relations = [path(word) for word in zeros]
    relations.extend(path(left) - path(right) for left, right in equalities)
    algebra = paths.quotient(relations)
    if algebra.dimension() != "20":
        raise ValueError(f"Expected dimension 20, got {algebra.dimension()}")
    return algebra


def module_record(module):
    return {
        "dimension_vector": list(module.dimension_vector),
        "arrow_matrices": [
            [[int(entry.representative) for entry in row] for row in matrix]
            for matrix in module.arrow_matrices
        ],
    }


def exhaust(comparable):
    arrows, zeros, equalities = presentation(comparable)
    algebra = make_algebra(qpa.Field.prime(2), arrows, zeros, equalities)
    graph = explore_rigid_simple_mutations(algebra)
    if not isinstance(graph, MutationGraph):
        raise ValueError("Unexpected orthogonal extension witness")
    counts = len(graph.modules), len(graph.states), len(graph.updates)
    if counts != EXPECTED[comparable]:
        raise ValueError(f"Unexpected counts: {counts}")
    return {
        "extra_comparison_a_less_than_c": comparable,
        "vertices": VERTICES,
        "arrows": arrows,
        "zero_paths": zeros,
        "equal_paths": equalities,
        "dimension": 20,
        "module_count": counts[0],
        "heart_count": counts[1],
        "local_update_count": counts[2],
        "undirected_edge_count": len(graph.states) * len(VERTICES) // 2,
        "update_space_dimensions": dict(sorted(graph.space_counts.items())),
        "standard_heart": 0,
        "shifted_standard_heart": graph.shifted_standard_index,
        "modules": {i: module_record(m) for i, m in graph.modules.items()},
        "signed_states": graph.states,
        "neighbors_in_signed_label_order": graph.neighbors,
        "local_updates": [
            [pivot, other, answer] for (pivot, other), answer in sorted(graph.updates.items())
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output", type=Path,
        default=Path("data/brick-semibrick-bicompact/rank-six-socle-path-mutations.json"),
    )
    args = parser.parse_args()
    examples = [exhaust(comparable) for comparable in (False, True)]
    result = {
        "field": "GF(2)",
        "qpa_rust_version": version("qpa-rust"),
        "action_convention": "QPA row vectors, with matrices from arrow source to target",
        "label_convention": "positive for a module, negative for its shift by [1]",
        "examples": examples,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, separators=(",", ":")) + "\n")
    for example in examples:
        print(
            f"a<c in X = {example['extra_comparison_a_less_than_c']}, "
            f"{example['heart_count']} hearts, {example['module_count']} brick labels, "
            f"{example['undirected_edge_count']} edges"
        )


if __name__ == "__main__":
    main()
