"""Verify the finite data for the Cartan-support note using QPA.

This is a single presentation over Q and F_2, not a search.  Infinite
nonvanishing follows from the path-basis proof in the accompanying note.
"""

from __future__ import annotations

import argparse
from datetime import datetime
from importlib.metadata import version
import json
from pathlib import Path
import platform

import qpa


VERTICES = ["a", "b", "c"]
ARROWS = [("a", "c", "x"), ("c", "a", "y"),
          ("b", "c", "z"), ("c", "b", "w")]


def cartan_pruning(cartan: list[list[int]], transpose: bool) -> list[list[list[int]]]:
    """Iterate the two support conditions; this is matrix combinatorics."""
    size = len(cartan)
    radical = [[cartan[i][j] - int(i == j) for j in range(size)]
               for i in range(size)]
    support = {(i, j) for i in range(size) for j in range(size)
               if (cartan[j][i] if transpose else cartan[i][j]) == 0}
    history = [[list(pair) for pair in sorted(support)]]
    while True:
        following = {(i, j) for i, j in support
                     if any(radical[i][h] > 0 and (h, j) in support
                            for h in range(size))
                     and any(radical[h][j] > 0 and (i, h) in support
                             for h in range(size))}
        if following == support:
            return history
        support = following
        history.append([list(pair) for pair in sorted(support)])


def paths_of_length(length: int) -> list[list[str]]:
    paths = [(s, t, [name]) for s, t, name in ARROWS]
    for _ in range(length - 1):
        paths = [(s, target, names + [name])
                 for s, t, names in paths
                 for source, target, name in ARROWS if t == source]
    return [names for _, _, names in paths]


def inspect_module(module: qpa.MatrixModule) -> dict:
    return {
        "dimension_vector": module.dimension_vector,
        "radical_series": module.radical_series(),
        "arrow_matrix_shapes": module.arrow_matrix_shapes,
        "arrow_matrices": [[[str(value) for value in row] for row in matrix]
                           for matrix in module.arrow_matrices],
        "all_arrow_actions_zero": all(value.is_zero
                                      for matrix in module.arrow_matrices
                                      for row in matrix for value in row),
    }


def verify(field: qpa.Field, label: str) -> dict:
    quiver = qpa.Quiver(VERTICES, ARROWS)
    paths = qpa.PathAlgebra(field, quiver)
    x, y, z, w = [paths.generator(name) for name in ["x", "y", "z", "w"]]
    relations = [x * w, y * x * y * x - w * z * w * z]
    length_five = paths_of_length(5)
    for word in length_five:
        relation = paths.generator(word[0])
        for name in word[1:]:
            relation = relation * paths.generator(name)
        relations.append(relation)
    algebra = paths.quotient(relations)
    assert algebra.dimension() == "24"
    cartan = [projective.dimension_vector
              for projective in algebra.indecomposable_projectives()]
    assert cartan == [[3, 0, 2], [3, 3, 3], [3, 2, 5]]

    module = algebra.simple_modules()[0]
    syzygies = [inspect_module(module)]
    for _ in range(3):
        module = module.first_syzygy()
        syzygies.append(inspect_module(module))
    assert [item["dimension_vector"] for item in syzygies] == [
        [1, 0, 0], [2, 0, 2], [1, 2, 3], [2, 1, 0]]
    assert [item["radical_series"][0] for item in syzygies] == [
        [1, 0, 0], [0, 0, 1], [0, 1, 0], [2, 1, 0]]
    assert syzygies[3]["all_arrow_actions_zero"]
    assert syzygies[3]["radical_series"] == [[2, 1, 0]]
    cohomology = cartan_pruning(cartan, transpose=False)
    homology = cartan_pruning(cartan, transpose=True)
    assert cohomology == [[[0, 1]]]
    assert homology == [[[1, 0]]]
    return {
        "field": label,
        "dimension": int(algebra.dimension()),
        "cartan_rows": cartan,
        "simple_a_syzygies_degrees_0_to_3": syzygies,
        "tauHC_pruning_history": cohomology,
        "tauHan_pruning_history": homology,
        "length_five_relations": length_five,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    # Small checks exercise deletion, propagation, and the two orientations.
    assert cartan_pruning([[1, 0], [0, 1]], False)[-1] == []
    cycle = [[1, 1, 0], [0, 1, 1], [1, 0, 1]]
    assert cartan_pruning(cycle, False)[-1] == []
    assert cartan_pruning(cycle, True)[-1] == []
    output = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "agent": "codex",
        "backend": "QPA Rust port via Python bindings",
        "qpa_rust_version": version("qpa-rust"),
        "python_version": platform.python_version(),
        "module_side": "right",
        "path_composition": "left-to-right",
        "vertices": VERTICES,
        "arrows": ARROWS,
        "relations": ["xw", "yxyx-wzwz", "all paths of length five"],
        "scope": "one presentation over Q and F_2; Omega^0 through Omega^3 of S_a",
        "runs": [verify(qpa.Field.rational(), "Q"),
                 verify(qpa.Field.prime(2), "F_2")],
        "verdict": "verified; Omega^3(S_a) is semisimple 2 S_a + S_b",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({"output": str(args.output), "verdict": output["verdict"]}))


if __name__ == "__main__":
    main()
