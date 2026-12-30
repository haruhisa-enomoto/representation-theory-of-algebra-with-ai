#!/usr/bin/env python3
"""Exact separated-graph enumerations used in Sections 6.2 and 6.4."""

from __future__ import annotations

from itertools import combinations


Vertex = str
Edge = tuple[Vertex, Vertex]


def tits_value(edges: tuple[Edge, ...], vector: dict[Vertex, int]) -> int:
    return sum(value * value for value in vector.values()) - sum(
        vector[source] * vector[target] for source, target in edges
    )


def fold_parameter_supplements() -> dict[str, int]:
    # Four relative arrows x<->y and x<->z give two disjoint three-vertex
    # paths in the separated graph.
    base = (
        ("xp", "ym"),  # x -> y
        ("yp", "xm"),  # y -> x
        ("xp", "zm"),  # x -> z
        ("zp", "xm"),  # z -> x
    )
    optional = {
        "loop_y": ("yp", "ym"),
        "loop_z": ("zp", "zm"),
        "y_to_z": ("yp", "zm"),
        "z_to_y": ("zp", "ym"),
    }
    pairs = 0
    for first, second in combinations(optional, 2):
        edges = (*base, optional[first], optional[second])
        # The two supplementary edges join the same two base components.
        # Their unique connecting paths form a cycle; value one on that
        # cycle and zero elsewhere gives Tits value zero.
        adjacency: dict[str, list[str]] = {}
        for source, target in edges:
            adjacency.setdefault(source, []).append(target)
            adjacency.setdefault(target, []).append(source)

        # Peel degree-one vertices.  What remains is exactly the cycle core.
        degree = {vertex: len(neighbors) for vertex, neighbors in adjacency.items()}
        queue = [vertex for vertex, value in degree.items() if value <= 1]
        while queue:
            vertex = queue.pop()
            if degree[vertex] == 0:
                continue
            degree[vertex] = 0
            for neighbor in adjacency[vertex]:
                if degree[neighbor] > 0:
                    degree[neighbor] -= 1
                    if degree[neighbor] == 1:
                        queue.append(neighbor)
        cycle = {vertex for vertex, value in degree.items() if value == 2}
        assert cycle
        vector = {vertex: int(vertex in cycle) for vertex in adjacency}
        assert tits_value(edges, vector) == 0
        pairs += 1
    assert pairs == 6
    return {
        "single_supplement_types": len(optional),
        "two_supplement_pairs": pairs,
        "nonpositive_certificates": pairs,
    }


def diamond_endpoint_supplements() -> dict[str, int]:
    objects = ("t", "y", "z", "x")
    plus = tuple(f"{item}p" for item in objects)
    minus = tuple(f"{item}m" for item in objects)
    base_by_type = {
        ("t", "t"): ("tp", "tm"),
        ("x", "x"): ("xp", "xm"),
        ("t", "y"): ("tp", "ym"),
        ("t", "z"): ("tp", "zm"),
        ("y", "x"): ("yp", "xm"),
        ("z", "x"): ("zp", "xm"),
    }
    base = tuple(base_by_type.values())
    all_types = tuple((source, target) for source in objects for target in objects)
    missing = tuple(item for item in all_types if item not in base_by_type)
    assert len(missing) == 10

    simple_certificates = 0
    for source, target in missing:
        extra = (f"{source}p", f"{target}m")
        edges = (*base, extra)
        if extra == ("tp", "xm"):
            # The new edge joins the two central vertices.  Value two on the
            # centers and one on the six leaves gives negative Tits value.
            vector = {vertex: 1 for vertex in (*plus, *minus)}
            vector["tp"] = vector["xm"] = 2
            assert tits_value(edges, vector) == -2
        else:
            # The new edge joins one leaf of each star.  Use value two on the
            # centers and on these two leaves, and one on the other leaves.
            vector = {vertex: 1 for vertex in (*plus, *minus)}
            vector["tp"] = vector["xm"] = 2
            vector[extra[0]] = vector[extra[1]] = 2
            assert tits_value(edges, vector) == 0
        simple_certificates += 1

    parallel_certificates = 0
    for extra in base:
        edges = (*base, extra)
        vector = {vertex: 0 for vertex in (*plus, *minus)}
        vector[extra[0]] = vector[extra[1]] = 1
        assert tits_value(edges, vector) == 0
        parallel_certificates += 1

    assert simple_certificates == 10
    assert parallel_certificates == 6
    return {
        "missing_ordered_types": len(missing),
        "parallel_arrow_types": len(base),
        "nonpositive_certificates": simple_certificates + parallel_certificates,
    }


def main() -> None:
    print("fold_parameter", fold_parameter_supplements())
    print("diamond_endpoint", diamond_endpoint_supplements())


if __name__ == "__main__":
    main()
