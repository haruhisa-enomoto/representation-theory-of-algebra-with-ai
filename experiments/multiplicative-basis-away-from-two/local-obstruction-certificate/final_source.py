#!/usr/bin/env python3
"""Exact finite certificate for Proposition 6.4's eight-object source.

Products are read from left to right.  The program derives the complete list
of branch-factorization tests from the source quiver.  It does not receive the
four residual equations as input.

The human interface is deliberately small:

* the eight source objects and arrows;
* the single source relation ``A B0 = G0 D``;
* the assertion that the six displayed target labels are relative arrows;
* the four residual target factorizations are impossible.

Everything else in the local comparison table is enumerated here.
"""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from functools import lru_cache


@dataclass(frozen=True)
class Edge:
    name: str
    source: str
    target: str
    label: str


@dataclass(frozen=True)
class Condition:
    side: str
    path: tuple[str, ...]
    through: str


VERTICES = ("y1", "x1", "y0", "x0", "t0", "z0", "t1", "z1")
TARGET_OBJECT = {
    "y1": "y",
    "y0": "y",
    "x1": "x",
    "x0": "x",
    "t0": "t",
    "t1": "t",
    "z0": "z",
    "z1": "z",
}
EDGES = (
    Edge("B1", "y1", "x1", "b"),
    Edge("L", "x1", "y0", "l"),
    Edge("B0", "y0", "x0", "b"),
    Edge("A", "t0", "y0", "a"),
    Edge("G0", "t0", "z0", "g"),
    Edge("D", "z0", "x0", "d"),
    Edge("M", "z0", "t1", "m"),
    Edge("G1", "t1", "z1", "g"),
)
EDGE = {edge.name: edge for edge in EDGES}

# The only source relation.  The chosen direction is terminating.
REWRITES = ((("G0", "D"), ("A", "B0")),)


def normal_form(path: tuple[str, ...]) -> tuple[str, ...]:
    current = path
    while True:
        for left, right in REWRITES:
            for index in range(len(current) - len(left) + 1):
                if current[index : index + len(left)] == left:
                    current = (
                        current[:index] + right + current[index + len(left) :]
                    )
                    break
            else:
                continue
            break
        else:
            return current


OUTGOING: dict[str, tuple[Edge, ...]] = {
    vertex: tuple(edge for edge in EDGES if edge.source == vertex)
    for vertex in VERTICES
}
INCOMING: dict[str, tuple[Edge, ...]] = {
    vertex: tuple(edge for edge in EDGES if edge.target == vertex)
    for vertex in VERTICES
}


@lru_cache
def forward_paths(edge_name: str) -> tuple[tuple[str, ...], ...]:
    edge = EDGE[edge_name]
    tails = OUTGOING[edge.target]
    if not tails:
        return ((edge_name,),)
    return tuple(
        (edge_name, *tail)
        for next_edge in tails
        for tail in forward_paths(next_edge.name)
    )


@lru_cache
def backward_paths(edge_name: str) -> tuple[tuple[str, ...], ...]:
    edge = EDGE[edge_name]
    heads = INCOMING[edge.source]
    if not heads:
        return ((edge_name,),)
    return tuple(
        (*head, edge_name)
        for previous_edge in heads
        for head in backward_paths(previous_edge.name)
    )


def branch_conditions() -> tuple[Condition, ...]:
    result: set[Condition] = set()
    for arms in OUTGOING.values():
        if len(arms) < 2:
            continue
        for through in arms:
            for start in arms:
                if start == through:
                    continue
                for path in forward_paths(start.name):
                    result.add(Condition("left", path, through.name))
    for arms in INCOMING.values():
        if len(arms) < 2:
            continue
        for through in arms:
            for end in arms:
                if end == through:
                    continue
                for path in backward_paths(end.name):
                    result.add(Condition("right", path, through.name))
    return tuple(sorted(result, key=lambda item: (item.side, item.path, item.through)))


def all_raw_paths() -> tuple[tuple[str, str, tuple[str, ...]], ...]:
    result: set[tuple[str, str, tuple[str, ...]]] = {
        (vertex, vertex, ()) for vertex in VERTICES
    }
    frontier = list(result)
    while frontier:
        source, target, path = frontier.pop()
        for edge in OUTGOING[target]:
            item = (source, edge.target, (*path, edge.name))
            if item not in result:
                result.add(item)
                frontier.append(item)
    return tuple(sorted(result))


RAW_PATHS = all_raw_paths()
PATH_CLASSES = {
    (source, target, normal_form(path)) for source, target, path in RAW_PATHS
}


def endpoint(path: tuple[str, ...]) -> tuple[str, str]:
    assert path
    return EDGE[path[0]].source, EDGE[path[-1]].target


def internal_witness(condition: Condition) -> tuple[str, ...] | None:
    source, target = endpoint(condition.path)
    wanted = normal_form(condition.path)
    for path_source, path_target, candidate in RAW_PATHS:
        if (path_source, path_target) != (source, target) or not candidate:
            continue
        if normal_form(candidate) != wanted:
            continue
        if condition.side == "left" and candidate[0] == condition.through:
            return candidate
        if condition.side == "right" and candidate[-1] == condition.through:
            return candidate
    return None


def labels(path: tuple[str, ...]) -> tuple[str, ...]:
    return tuple(EDGE[name].label for name in path)


def factor_equation(condition: Condition) -> str:
    word = "".join(labels(condition.path))
    through = EDGE[condition.through].label
    source, target = endpoint(condition.path)
    through_edge = EDGE[condition.through]
    if condition.side == "left":
        middle = f"u_{{{TARGET_OBJECT[through_edge.target]},{TARGET_OBJECT[target]}}}"
        return f"{word}={through}{middle}"
    middle = f"u_{{{TARGET_OBJECT[source]},{TARGET_OBJECT[through_edge.source]}}}"
    return f"{word}={middle}{through}"


def classify(condition: Condition) -> tuple[str, object]:
    witness = internal_witness(condition)
    if witness is not None:
        return "source-relation", labels(witness)
    if len(condition.path) == 1:
        return "relative-arrow", factor_equation(condition)
    return "residual", factor_equation(condition)


def representation_dimension_check() -> dict[str, int]:
    dimension = {
        "t0": 2,
        "y0": 3,
        "z0": 3,
        "x0": 2,
        "y1": 1,
        "x1": 2,
        "t1": 2,
        "z1": 1,
    }
    group_dimension = sum(value * value for value in dimension.values())
    arrow_dimension = sum(
        dimension[edge.source] * dimension[edge.target] for edge in EDGES
    )
    relation_bound = dimension["t0"] * dimension["x0"]
    assert group_dimension == 36
    assert arrow_dimension == 40
    assert relation_bound == 4
    assert arrow_dimension - relation_bound == group_dimension
    return {
        "group_dimension": group_dimension,
        "arrow_dimension": arrow_dimension,
        "relation_equation_bound": relation_bound,
        "representation_variety_lower_bound": arrow_dimension - relation_bound,
        "orbit_dimension_upper_bound": group_dimension - 1,
    }


def main() -> None:
    conditions = branch_conditions()
    classes: dict[str, list[dict[str, object]]] = defaultdict(list)
    for condition in conditions:
        kind, evidence = classify(condition)
        classes[kind].append(
            {
                "side": condition.side,
                "path": labels(condition.path),
                "through": EDGE[condition.through].label,
                "evidence": evidence,
            }
        )

    assert len(RAW_PATHS) == 24
    assert len(PATH_CLASSES) == 23
    assert len(conditions) == 10
    assert {kind: len(rows) for kind, rows in classes.items()} == {
        "source-relation": 4,
        "relative-arrow": 2,
        "residual": 4,
    }
    residual_signatures = {
        (row["side"], tuple(row["path"]), row["through"])
        for row in classes["residual"]
    }
    assert residual_signatures == {
        ("right", ("b", "l"), "a"),
        ("right", ("b", "l", "b"), "d"),
        ("left", ("m", "g"), "d"),
        ("left", ("g", "m", "g"), "a"),
    }

    print(
        {
            "raw_source_paths": len(RAW_PATHS),
            "source_hom_dimension": len(PATH_CLASSES),
            "raw_branch_tests": len(conditions),
            "discharged_by_source_relation": len(classes["source-relation"]),
            "discharged_by_relative_arrows": len(classes["relative-arrow"]),
            "residual_tests": len(classes["residual"]),
        }
    )
    for kind in ("source-relation", "relative-arrow", "residual"):
        print(kind)
        for row in classes[kind]:
            print(" ", row)
    print(representation_dimension_check())


if __name__ == "__main__":
    main()
