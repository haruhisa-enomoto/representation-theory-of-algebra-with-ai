"""Check the path-algebra waist-support classification with QPA.

For the five declared quivers, compare every nonempty vertex support,
with all induced arrow maps 1 over F_3, against the complete QPA submodule
lattice. Also check the graph lemma on every topologically ordered simple
DAG on at most six vertices that has at most one directed path per pair.
The graph enumeration is a finite lemma check, not an algebra census.
"""

from __future__ import annotations

import argparse
from datetime import datetime
from importlib.metadata import version
from itertools import combinations
import json
from pathlib import Path

import qpa


def reachability(vertices, edges):
    reach = {v: {v} for v in vertices}
    for _ in vertices:
        for source, target in edges:
            reach[source].update(reach[target])
    return reach


def centers(vertices, edges):
    reach = reachability(vertices, edges)
    return [c for c in vertices if all(v in reach[c] or c in reach[v] for v in vertices)]


def graph_lemma():
    rows = []
    for n in range(1, 7):
        possible = list(combinations(range(n), 2))
        eligible = cuts = finite_cuts = 0
        for mask in range(1 << len(possible)):
            edges = [edge for i, edge in enumerate(possible) if mask & (1 << i)]
            outgoing = {v: [] for v in range(n)}
            for a, b in edges:
                outgoing[a].append(b)
            paths = [[0] * n for _ in range(n)]
            for a in reversed(range(n)):
                paths[a][a] = 1
                for b in outgoing[a]:
                    for c in range(n):
                        paths[a][c] += paths[b][c]
            if any(value > 1 for row in paths for value in row):
                continue
            eligible += 1
            rectangle = any(len(set(outgoing[a]) & set(outgoing[b])) >= 2
                            for a, b in combinations(range(n), 2))
            for waist_mask in range(1, (1 << n) - 1):
                below = [v for v in range(n) if not waist_mask & (1 << v)]
                above = [v for v in range(n) if waist_mask & (1 << v)]
                if not all(paths[a][b] for a in below for b in above):
                    continue
                cuts += 1
                left_roots = [a for a in below if not any(b in below for b in outgoing[a])]
                right_roots = [b for b in above if not any((a, b) in edges for a in above)]
                assert len(edges) - n + 1 == (len(left_roots) - 1) * (len(right_roots) - 1)
                if not rectangle:
                    assert len(edges) == n - 1
                    assert centers(list(range(n)), edges)
                    finite_cuts += 1
        rows.append({"vertices": n, "all_ordered_DAGs": 1 << len(possible),
                     "unique_path_DAGs": eligible, "waist_cuts": cuts,
                     "rectangle_free_waist_cuts": finite_cuts})
    return rows


def qpa_case(name, n, edges):
    quiver = qpa.Quiver([str(v) for v in range(n)],
                        [(str(a), str(b), f"a{i}") for i, (a, b) in enumerate(edges)])
    algebra = qpa.PathAlgebra(qpa.Field.prime(3), quiver).quotient([])
    rows = []
    for mask in range(1, 1 << n):
        support = [v for v in range(n) if mask & (1 << v)]
        internal = [(a, b) for a, b in edges if a in support and b in support]
        center_vertices = centers(support, internal)
        predicted = len(support) >= 2 and len(internal) == len(support) - 1 and bool(center_vertices)
        module = algebra.module_from_integer_matrices(
            [int(v in support) for v in range(n)],
            [(f"a{i}", [[1]]) for i, (a, b) in enumerate(edges) if (a, b) in internal])
        inclusions = module.all_submodules().flattened
        waists = []
        for candidate in inclusions:
            if candidate.source.dimension in (0, module.dimension):
                continue
            if all(candidate.lift_inclusion(other) is not None or
                   other.lift_inclusion(candidate) is not None for other in inclusions):
                waists.append(candidate.source.dimension_vector)
        assert bool(waists) == predicted, (name, support, predicted, waists)
        rows.append({"support": support, "centers": center_vertices,
                     "proper_waists": waists, "submodule_count": len(inclusions)})
    return {"name": name, "vertices": n, "arrows": edges,
            "positive_supports": sum(bool(row["proper_waists"]) for row in rows), "checks": rows}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    cases = [
        ("linearly oriented A4", 4, [(0, 1), (1, 2), (2, 3)]),
        ("zigzag A4", 4, [(0, 1), (2, 1), (2, 3)]),
        ("mixed four-leaf star", 5, [(0, 2), (1, 2), (2, 3), (2, 4)]),
        ("two-source five-cycle", 5, [(0, 1), (2, 1), (2, 3), (4, 3), (0, 4)]),
        ("alternating six-cycle", 6, [(0, 1), (2, 1), (2, 3), (4, 3), (4, 5), (0, 5)]),
    ]
    graph_rows = graph_lemma()
    examples = [qpa_case(*case) for case in cases]
    data = {"date": datetime.now().astimezone().isoformat(timespec="seconds"),
            "qpa_version": version("qpa-rust"), "field": "F_3",
            "module_side": "QPA right modules; left modules over the opposite algebra",
            "paths": "traversal order; row-vector arrow actions",
            "graph_lemma": graph_rows, "examples": examples,
            "qpa_modules": sum(len(row["checks"]) for row in examples)}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(data, indent=2) + "\n")
    print(json.dumps({key: value for key, value in data.items() if key != "examples"}, indent=2))
    for example in examples:
        print(json.dumps({key: value for key, value in example.items() if key != "checks"}))


if __name__ == "__main__":
    main()
