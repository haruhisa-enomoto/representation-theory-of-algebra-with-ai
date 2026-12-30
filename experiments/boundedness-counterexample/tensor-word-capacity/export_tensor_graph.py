"""Export an exact tensor-word compatibility graph in DIMACS edge format."""

from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path


def direction_vanishes(left, right, positive, strong):
    return any(pair in strong for pair in zip(left, right)) or all(
        pair in positive for pair in zip(left, right)
    )


def build_graph(data, separation, length=2):
    alphabet_size = data["certified_elementary_types"]
    positive = {tuple(edge) for edge in data["positive_edges"]}
    strong = {tuple(edge) for edge in data["strong_edges_list"]}
    words = list(itertools.product(range(alphabet_size), repeat=length))
    module_dimensions = [None] * alphabet_size
    for module in data["modules"]:
        module_dimensions[module["position"]] = tuple(module["dimension_vector"])
    def tensor_dimension(word):
        result = (1,)
        for letter in word:
            result = tuple(
                old_entry * new_entry
                for old_entry in result
                for new_entry in module_dimensions[letter]
            )
        return result

    word_dimensions = [tensor_dimension(word) for word in words]
    edges = []
    for left_index, left in enumerate(words):
        for right_index in range(left_index + 1, len(words)):
            right = words[right_index]
            strongly_separated = any(
                pair in strong for pair in zip(left, right)
            ) or any(pair in strong for pair in zip(right, left))
            if (
                direction_vanishes(left, right, positive, strong)
                and direction_vanishes(right, left, positive, strong)
                and (
                    separation == "none"
                    or strongly_separated
                    or (
                        separation == "dimension"
                        and word_dimensions[left_index] != word_dimensions[right_index]
                    )
                )
            ):
                edges.append((left_index + 1, right_index + 1))
    return words, edges


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("relation_file", type=Path)
    parser.add_argument("output", type=Path)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--unrestricted", action="store_true")
    group.add_argument("--dimension-separated", action="store_true")
    parser.add_argument("--length", type=int, default=2)
    args = parser.parse_args()
    data = json.loads(args.relation_file.read_text(encoding="utf-8"))
    separation = (
        "none" if args.unrestricted else "dimension" if args.dimension_separated else "strong"
    )
    if args.length <= 0:
        parser.error("--length must be positive")
    words, edges = build_graph(data, separation=separation, length=args.length)
    with args.output.open("w", encoding="utf-8") as stream:
        stream.write(f"p edge {len(words)} {len(edges)}\n")
        for left, right in edges:
            stream.write(f"e {left} {right}\n")
    print(json.dumps({
        "vertices": len(words),
        "edges": len(edges),
        "separation": separation,
        "length": args.length,
        "output": str(args.output),
    }, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
