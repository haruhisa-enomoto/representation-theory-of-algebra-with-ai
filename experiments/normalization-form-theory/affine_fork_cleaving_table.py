"""Enumerate the source/sink cleaving checks for the two affine D5 forks.

The calculation is purely combinatorial.  For each branching source, it
lists every maximal path beginning with one arm that must not factor through
the other arm.  It then performs the dual calculation at branching sinks.
Labels record the ambient ray assigned to each source arrow.
"""

from __future__ import annotations

import json
from dataclasses import dataclass


@dataclass(frozen=True)
class Edge:
    name: str
    source: str
    target: str
    label: str


def maximal_forward_paths(first: Edge, outgoing: dict[str, list[Edge]]) -> list[tuple[Edge, ...]]:
    tails = outgoing.get(first.target, [])
    if not tails:
        return [(first,)]
    return [(first, *tail) for edge in tails for tail in maximal_forward_paths(edge, outgoing)]


def maximal_backward_paths(last: Edge, incoming: dict[str, list[Edge]]) -> list[tuple[Edge, ...]]:
    heads = incoming.get(last.source, [])
    if not heads:
        return [(last,)]
    return [(*head, last) for edge in heads for head in maximal_backward_paths(edge, incoming)]


def cleaving_conditions(edges: list[Edge]) -> list[dict[str, object]]:
    outgoing: dict[str, list[Edge]] = {}
    incoming: dict[str, list[Edge]] = {}
    for edge in edges:
        outgoing.setdefault(edge.source, []).append(edge)
        incoming.setdefault(edge.target, []).append(edge)

    conditions: set[tuple[str, tuple[str, ...], str]] = set()
    for arms in outgoing.values():
        if len(arms) < 2:
            continue
        for through in arms:
            for start in arms:
                if start == through:
                    continue
                for path in maximal_forward_paths(start, outgoing):
                    conditions.add(("left", tuple(edge.label for edge in path), through.label))

    for arms in incoming.values():
        if len(arms) < 2:
            continue
        for through in arms:
            for end in arms:
                if end == through:
                    continue
                for path in maximal_backward_paths(end, incoming):
                    conditions.add(("right", tuple(edge.label for edge in path), through.label))

    return [
        {"side": side, "path": list(path), "must_not_factor_through": through}
        for side, path, through in sorted(conditions)
    ]


def main() -> None:
    loop_exit = [
        Edge("spine01", "c0", "c1", "rho"),
        Edge("spine12", "c1", "c2", "rho"),
        Edge("spine23", "c2", "c3", "rho"),
        Edge("exit1", "c1", "b1", "beta"),
        Edge("exit2", "c2", "b2", "beta"),
    ]
    pure_power = [
        Edge("spine01", "c0", "c1", "rho"),
        Edge("spine12", "c1", "c2", "rho"),
        Edge("spine23", "c2", "c3", "rho"),
        Edge("initial", "c1", "b", "beta"),
        Edge("terminal", "d", "c2", "delta"),
    ]
    seam = [
        Edge("rhoIn", "r0", "c", "rho"),
        Edge("deltaIn", "d", "c", "delta"),
        Edge("rhoOut", "c", "r1", "rho"),
        Edge("betaOut", "c", "b", "beta"),
    ]

    result = {
        "loop_exit": cleaving_conditions(loop_exit),
        "pure_power": cleaving_conditions(pure_power),
        "seam": cleaving_conditions(seam),
    }
    assert result["loop_exit"] == [
        {"side": "left", "path": ["beta"], "must_not_factor_through": "rho"},
        {"side": "left", "path": ["rho"], "must_not_factor_through": "beta"},
        {"side": "left", "path": ["rho", "beta"], "must_not_factor_through": "beta"},
        {"side": "left", "path": ["rho", "rho"], "must_not_factor_through": "beta"},
    ]
    assert result["pure_power"] == [
        {"side": "left", "path": ["beta"], "must_not_factor_through": "rho"},
        {"side": "left", "path": ["rho", "rho"], "must_not_factor_through": "beta"},
        {"side": "right", "path": ["delta"], "must_not_factor_through": "rho"},
        {"side": "right", "path": ["rho", "rho"], "must_not_factor_through": "delta"},
    ]
    assert result["seam"] == [
        {"side": "left", "path": ["beta"], "must_not_factor_through": "rho"},
        {"side": "left", "path": ["rho"], "must_not_factor_through": "beta"},
        {"side": "right", "path": ["delta"], "must_not_factor_through": "rho"},
        {"side": "right", "path": ["rho"], "must_not_factor_through": "delta"},
    ]
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
