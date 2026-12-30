#!/usr/bin/env python3
"""Inventory the fixed crown and separated-cycle comparisons in Section 6."""

from __future__ import annotations

from dataclasses import dataclass


Type = tuple[str, str]


@dataclass(frozen=True)
class CycleCase:
    section: str
    name: str
    cycle: tuple[str, ...]
    types: tuple[tuple[str, Type], ...]
    proof_dag: str


CASES = (
    CycleCase(
        "6.1", "state I: beta-rho crosses to alpha",
        ("beta", "psi", "tau", "alpha"),
        (("beta", ("t", "y")), ("psi", ("t", "z")),
         ("tau", ("z", "z")), ("alpha", ("z", "y"))),
        "checked",
    ),
    CycleCase(
        "6.1", "state I: beta-rho transports along beta",
        ("beta", "psi", "delta", "gamma", "tau", "alpha"),
        (("beta", ("t", "y")), ("psi", ("t", "t")),
         ("delta", ("x", "t")), ("gamma", ("x", "z")),
         ("tau", ("z", "z")), ("alpha", ("z", "y"))),
        "checked",
    ),
    CycleCase(
        "6.1", "state II cross crown",
        ("gamma", "delta", "phi", "alpha", "beta", "eta"),
        (("gamma", ("x", "z")), ("delta", ("x", "t")),
         ("phi", ("z", "t")), ("alpha", ("z", "y")),
         ("beta", ("t", "y")), ("eta", ("t", "z"))),
        "checked",
    ),
    CycleCase(
        "6.2", "supplementary loop at a fold-cycle vertex",
        ("r", "a", "epsilon", "b"),
        (("r", ("x", "x")), ("a", ("x", "y")),
         ("epsilon", ("y", "y")), ("b", ("y", "x"))),
        "checked",
    ),
    CycleCase(
        "6.3", "two fold supports sharing a nonbase vertex",
        ("rho", "a", "c", "sigma", "d", "b"),
        (("rho", ("x", "x")), ("a", ("x", "y")),
         ("c", ("xp", "y")), ("sigma", ("xp", "xp")),
         ("d", ("y", "xp")), ("b", ("y", "x"))),
        "checked",
    ),
    CycleCase(
        "6.4", "residual q through a",
        ("h", "b", "d", "m"),
        (("h", ("y", "t")), ("b", ("y", "x")),
         ("d", ("z", "x")), ("m", ("z", "t"))),
        "checked",
    ),
    CycleCase(
        "6.4", "residual qb through d",
        ("a", "q", "e", "g"),
        (("a", ("t", "y")), ("q", ("y", "y")),
         ("e", ("y", "z")), ("g", ("t", "z"))),
        "checked",
    ),
    CycleCase(
        "6.4", "residual mg through d",
        ("lambda", "a", "g", "h"),
        (("lambda", ("x", "y")), ("a", ("t", "y")),
         ("g", ("t", "z")), ("h", ("x", "z"))),
        "checked",
    ),
    CycleCase(
        "6.4", "residual gmg through a",
        ("d", "mg", "e", "b"),
        (("d", ("z", "x")), ("mg", ("z", "z")),
         ("e", ("y", "z")), ("b", ("y", "x"))),
        "checked",
    ),
    CycleCase(
        "6.4", "final two-object separated cycle",
        ("sigma", "G", "rho", "c"),
        (("sigma", ("t", "t")), ("G", ("t", "x")),
         ("rho", ("x", "x")), ("c", ("x", "t"))),
        "graph argument only",
    ),
)


def comparison_kind(first: Type, second: Type) -> str:
    if first[0] == second[0]:
        return "common source"
    if first[1] == second[1]:
        return "common target"
    raise AssertionError((first, second))


def main() -> None:
    directions = 0
    checked_directions = 0
    for item in CASES:
        types = dict(item.types)
        kinds = tuple(
            comparison_kind(types[first], types[second])
            for first, second in zip(item.cycle, (*item.cycle[1:], item.cycle[0]))
        )
        assert all(kinds[index] != kinds[(index + 1) % len(kinds)] for index in range(len(kinds)))
        case_directions = 2 * len(item.cycle)
        directions += case_directions
        if item.proof_dag == "checked":
            checked_directions += case_directions
        print(
            {
                "section": item.section,
                "case": item.name,
                "rays": len(item.cycle),
                "directed_adjacent_comparisons": case_directions,
                "terminal_proof_dag": item.proof_dag,
            }
        )
    assert len(CASES) == 10
    assert directions == 92
    assert checked_directions == 84
    print(
        "fixed_cycle_total",
        {
            "cycles": len(CASES),
            "directed_adjacent_comparisons": directions,
            "proof_dag_checked": checked_directions,
            "direct_graph_directions": directions - checked_directions,
        },
    )


if __name__ == "__main__":
    main()
