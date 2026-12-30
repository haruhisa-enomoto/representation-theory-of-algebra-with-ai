#!/usr/bin/env python3
"""Audit every fixed tree occurrence in Sections 4 and 6.

Products and labels are read left-to-right.  This program checks only the
finite source layer:

* the complete maximal-branch list from Lemma 3.4;
* the number of residual rows displayed in the manuscript after its human
  reductions (a transcription cross-check, not a derived count);
* the displayed integral Tits vector for every hereditary source;
* the orbit-dimension arithmetic for the three bound sources.

It does not prove the semantic reductions attached to the retained rows.
Those use endpoint control, fullness, relative irreducibility, interlacing,
or conclusions obtained earlier in the human proof.
"""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass


Edge = tuple[str, str, str]


@dataclass(frozen=True)
class TreeCase:
    section: str
    name: str
    edges: tuple[Edge, ...]
    label_signatures: int
    displayed_rows: int
    dimension: tuple[tuple[str, int], ...] | None


@dataclass(frozen=True)
class BoundSource:
    case_name: str
    dimension: tuple[tuple[str, int], ...]
    zero_paths: tuple[tuple[int, ...], ...]
    expected_source_dimension: int
    expected_arrow_dimension: int
    expected_relation_bound: int
    expected_group_dimension: int


def case(
    section: str,
    name: str,
    edges: tuple[Edge, ...],
    label_signatures: int,
    displayed_rows: int,
    dimension: dict[str, int] | None,
) -> TreeCase:
    return TreeCase(
        section,
        name,
        edges,
        label_signatures,
        displayed_rows,
        None if dimension is None else tuple(sorted(dimension.items())),
    )


def ones(vertices: set[str], **changes: int) -> dict[str, int]:
    result = {vertex: 1 for vertex in vertices}
    result.update(changes)
    return result


def vertices(edges: tuple[Edge, ...]) -> set[str]:
    return {vertex for source, target, _ in edges for vertex in (source, target)}


def c(
    section: str,
    name: str,
    edges: tuple[Edge, ...],
    label_signatures: int,
    displayed_rows: int,
    **changes: int,
) -> TreeCase:
    return case(
        section, name, edges, label_signatures, displayed_rows,
        ones(vertices(edges), **changes),
    )


CASES = (
    # Section 4.  The two cases with path relations use the orbit checks below.
    c(
        "4.2", "opposite controls, nonzero product",
        (("l", "c", "mu"), ("c", "r", "nu"),
         ("u", "c", "t"), ("c", "d", "t")),
        4, 3, c=2,
    ),
    case(
        "4.2", "opposite controls, zero product",
        (("u", "up", "nu"), ("u", "c", "t"),
         ("l", "c", "mu"), ("c", "r", "nu"),
         ("c", "d", "t"), ("ld", "d", "mu")),
        8, 6, None,
    ),
    c(
        "4.3", "reverse seam",
        (("c1", "d0", "delta"), ("d0", "a", "beta"),
         ("d0", "c0", "h"), ("b", "c0", "alpha"),
         ("c0", "d1", "delta")),
        4, 4, d0=2, c0=2,
    ),
    case(
        "4.3", "final critical seam",
        (("d1", "a1", "beta"), ("d1", "d0", "rho"),
         ("b0", "c0", "alpha"), ("c0", "d0", "delta"),
         ("c0", "c1", "sigma"), ("d0", "a0", "beta"),
         ("b1", "c1", "alpha")),
        8, 6, None,
    ),
    c(
        "4.4", "two singular pairs with a common first arrow",
        (("u", "y1", "beta"), ("u", "d", "t"),
         ("u", "z1", "gamma"), ("d", "y2", "beta"),
         ("d", "z2", "gamma")),
        8, 6, u=2, d=2,
    ),

    # Lemma 6.1.
    c(
        "6.1", "square of the target parameter",
        (("z", "y0", "alpha"), ("y1", "y0", "rho"),
         ("t", "y0", "beta"), ("y0", "y2", "rho")),
        6, 0, y0=2,
    ),
    c(
        "6.1", "four incoming terminal rays",
        (("a0", "w", "alpha"), ("b0", "w", "beta"),
         ("ar", "w", "alpha_rho"), ("br", "w", "beta_rho")),
        12, 4, w=2,
    ),
    c(
        "6.1", "state I, arms (3,3,1)",
        (("v1", "v0", "delta"), ("v1", "v2", "gamma"),
         ("v3", "v2", "tau"), ("v3", "v4", "alpha"),
         ("v5", "v4", "rho"), ("v6", "v5", "beta"),
         ("u", "v3", "gamma")),
        8, 1, u=2, v1=2, v2=3, v3=4, v4=3, v5=2,
    ),
    c(
        "6.1", "state I, arms (2,5,1)",
        (("v1", "v0", "delta"), ("v2", "v1", "xi"),
         ("v2", "v3", "gamma"), ("v2", "u", "delta"),
         ("v4", "v3", "tau"), ("v4", "v5", "alpha"),
         ("v6", "v5", "rho"), ("v7", "v6", "beta")),
        12, 4, u=3, v0=2, v1=4, v2=6, v3=5, v4=4, v5=3, v6=2,
    ),
    c(
        "6.1", "state I, terminal three-arm star",
        (("x0", "z0", "gamma"), ("z0", "z1", "tau"),
         ("z0", "t0", "eta"), ("z0", "y0", "alpha")),
        6, 2, z0=2,
    ),
    c(
        "6.1", "state II, arms (3,3,1)",
        (("v1", "v0", "gamma"), ("v1", "v2", "delta"),
         ("v3", "v2", "phi"), ("v3", "v4", "alpha"),
         ("v5", "v4", "rho"), ("v6", "v5", "beta"),
         ("u", "v3", "gamma")),
        8, 2, u=2, v1=2, v2=3, v3=4, v4=3, v5=2,
    ),
    c(
        "6.1", "state II, arms (2,5,1)",
        (("v1", "v0", "gamma"), ("v2", "v1", "xi"),
         ("v2", "v3", "delta"), ("v2", "u", "gamma"),
         ("v4", "v3", "phi"), ("v4", "v5", "alpha"),
         ("v6", "v5", "rho"), ("v7", "v6", "beta")),
        12, 5, u=3, v0=2, v1=4, v2=6, v3=5, v4=4, v5=3, v6=2,
    ),

    # Proposition 6.2.
    c(
        "6.2", "fold of order one",
        (("ym", "x", "q"), ("x", "yp", "p"),
         ("zm", "x", "z"), ("x", "zp", "u")),
        4, 0, x=2,
    ),
    c(
        "6.2", "bridge exponent",
        (("u0", "u1", "s"), ("u1", "u2", "s"),
         ("u2", "u3", "s"), ("u1", "v1", "beta"),
         ("u2", "v2", "beta")),
        4, 4, u1=2, u2=2,
    ),
    c(
        "6.2", "fold order",
        (("u0", "u1", "s"), ("u1", "u2", "s"),
         ("u2", "u3", "s"), ("u1", "v1", "beta"),
         ("v2", "u2", "delta")),
        4, 4, u1=2, u2=2,
    ),
    c(
        "6.2", "mixed fold star",
        (("ri", "w", "r"), ("di", "w", "delta"),
         ("w", "ro", "r"), ("w", "bo", "beta")),
        4, 4, w=2,
    ),
    c(
        "6.2", "bridge with an internal object",
        (("x0", "x1", "tau"), ("x1", "x2", "tau"),
         ("y0", "x2", "g"), ("y0", "y1", "sigma"),
         ("y1", "y2", "sigma"), ("zb", "x1", "beta"),
         ("y1", "za", "alpha")),
        10, 4, x1=2, x2=2, y0=2, y1=2,
    ),
    c(
        "6.2", "fold parameter is a loop",
        (("z0", "x0", "q"), ("x0", "z1", "p"),
         ("z1", "x1", "q"), ("x1", "z2", "p"),
         ("x0", "y0", "a"), ("y1", "z1", "b")),
        4, 4, x0=2, z1=2, x1=2,
    ),
    c(
        "6.2", "remaining contour, terminal star",
        (("xm", "x0", "rho"), ("t", "x0", "G"),
         ("y", "x0", "beta"), ("x0", "xp", "rho")),
        6, 4, x0=2,
    ),
    c(
        "6.2", "remaining contour, source-return tree",
        (("xl", "t0", "c"), ("t0", "yl", "a"),
         ("t0", "x0", "G"), ("yr", "x0", "beta"),
         ("x0", "tr", "c")),
        4, 4, t0=2, x0=2,
    ),

    # Proposition 6.3.
    c(
        "6.3", "two folds with one base",
        (("y1p", "xm", "b1"), ("y2p", "xm", "b2"),
         ("xp", "xm", "rho"), ("xp", "y1m", "a1"),
         ("xp", "y2m", "a2")),
        12, 12, xm=2, xp=2,
    ),
    c(
        "6.3", "bridge endpoint parameter",
        (("y0", "z0", "lambda"), ("z0", "y1", "alpha"),
         ("y1", "z1", "lambda"), ("z1", "y2", "alpha"),
         ("y1", "x1", "g"), ("x0", "x1", "t2")),
        4, 4, y1=3, z0=2, z1=2, x1=2,
    ),
    c(
        "6.3", "two bridges with a common target",
        (("xin", "x0", "t"), ("y1", "x0", "g1"),
         ("y2", "x0", "g2"), ("x0", "xout", "t")),
        6, 6, x0=2,
    ),

    # Proposition 6.4 before the bound eight-object source.
    c(
        "6.4", "first bitransit tree",
        (("t", "yc", "a"), ("yc", "xo", "b"),
         ("yb", "xc", "b"), ("xc", "yc", "lambda"),
         ("zb", "xc", "d")),
        5, 2, yc=2, xc=2,
    ),
    c(
        "6.4", "terminal diagram with two copies",
        (("yt", "xt", "b"), ("zt", "xt", "d"),
         ("yb", "xb", "b"), ("zb", "xb", "d"),
         ("xb", "xt", "rho")),
        8, 8, xb=2, xt=2,
    ),
    c(
        "6.4", "target parameter through the source",
        (("yb", "x0", "b"), ("zd", "x0", "d"),
         ("x0", "t0", "h"), ("t0", "ya", "a"),
         ("t0", "zg", "g")),
        4, 4, x0=2, t0=2,
    ),
)


BOUND_SOURCES = (
    BoundSource(
        "opposite controls, zero product",
        tuple(sorted({
            "u": 2, "c": 3, "d": 2,
            "up": 1, "l": 1, "r": 1, "ld": 1,
        }.items())),
        ((2, 3),),
        16,
        22,
        1,
        21,
    ),
    BoundSource(
        "final critical seam",
        tuple(sorted({
            "c0": 3, "d0": 3, "c1": 2, "d1": 2,
            "a0": 1, "a1": 1, "b0": 1, "b1": 1,
        }.items())),
        ((2, 3, 5),),
        19,
        31,
        1,
        30,
    ),
)


BOUND_DIMENSION_CHECKS = {
    "4.2 opposite controls, zero product": {
        "arrow_dimension": 22,
        "relation_bound": 1,
        "group_dimension": 21,
    },
    "4.3 final critical seam": {
        "arrow_dimension": 31,
        "relation_bound": 1,
        "group_dimension": 30,
    },
    "6.4 final eight-object source": {
        "arrow_dimension": 40,
        "relation_bound": 4,
        "group_dimension": 36,
    },
}


def bound_source_check(source: BoundSource) -> dict[str, int]:
    item = next(case for case in CASES if case.name == source.case_name)
    dimension = dict(source.dimension)
    assert vertices(item.edges) == set(dimension)
    outgoing: dict[str, list[int]] = defaultdict(list)
    for index, (start, _, _) in enumerate(item.edges):
        outgoing[start].append(index)

    paths: set[tuple[str, str, tuple[int, ...]]] = {
        (vertex, vertex, ()) for vertex in vertices(item.edges)
    }
    frontier = list(paths)
    while frontier:
        start, end, path = frontier.pop()
        for edge_index in outgoing[end]:
            edge = item.edges[edge_index]
            extended = (*path, edge_index)
            if any(
                extended[position : position + len(zero)] == zero
                for zero in source.zero_paths
                for position in range(len(extended) - len(zero) + 1)
            ):
                continue
            row = (start, edge[1], extended)
            if row not in paths:
                paths.add(row)
                frontier.append(row)

    assert len(paths) == source.expected_source_dimension
    assert all(
        sum(1 for start, end, _ in paths if (start, end) == pair) <= 1
        for pair in {(start, end) for start, end, _ in paths}
    )
    for zero in source.zero_paths:
        assert all(
            item.edges[first][1] == item.edges[second][0]
            for first, second in zip(zero, zero[1:])
        )

    arrow_dimension = sum(
        dimension[start] * dimension[end] for start, end, _ in item.edges
    )
    group_dimension = sum(value * value for value in dimension.values())
    relation_bound = sum(
        dimension[item.edges[zero[0]][0]] * dimension[item.edges[zero[-1]][1]]
        for zero in source.zero_paths
    )
    assert arrow_dimension == source.expected_arrow_dimension
    assert relation_bound == source.expected_relation_bound
    assert group_dimension == source.expected_group_dimension
    assert arrow_dimension - relation_bound > group_dimension - 1
    return {
        "source_Hom_dimension": len(paths),
        "arrow_dimension": arrow_dimension,
        "relation_bound": relation_bound,
        "group_dimension": group_dimension,
        "variety_lower_bound": arrow_dimension - relation_bound,
        "orbit_upper_bound": group_dimension - 1,
    }


def tits_value(item: TreeCase) -> int | None:
    if item.dimension is None:
        return None
    dimension = dict(item.dimension)
    assert vertices(item.edges) == set(dimension)
    return sum(value * value for value in dimension.values()) - sum(
        dimension[source] * dimension[target]
        for source, target, _ in item.edges
    )


def occurrence_conditions(
    edges: tuple[Edge, ...],
    zero_paths: tuple[tuple[int, ...], ...] = (),
) -> set[tuple[str, tuple[int, ...], int]]:
    """Enumerate maximal nonzero branches before label grouping."""

    outgoing: dict[str, list[int]] = defaultdict(list)
    incoming: dict[str, list[int]] = defaultdict(list)
    for index, (source, target, _) in enumerate(edges):
        outgoing[source].append(index)
        incoming[target].append(index)

    def killed(path: tuple[int, ...]) -> bool:
        return any(
            path[position : position + len(zero)] == zero
            for zero in zero_paths
            for position in range(len(path) - len(zero) + 1)
        )

    def forward(path: tuple[int, ...]) -> list[tuple[int, ...]]:
        target = edges[path[-1]][1]
        extensions = [
            (*path, following)
            for following in outgoing.get(target, ())
            if not killed((*path, following))
        ]
        if not extensions:
            return [path]
        return [tail for extension in extensions for tail in forward(extension)]

    def backward(path: tuple[int, ...]) -> list[tuple[int, ...]]:
        source = edges[path[0]][0]
        extensions = [
            (preceding, *path)
            for preceding in incoming.get(source, ())
            if not killed((preceding, *path))
        ]
        if not extensions:
            return [path]
        return [head for extension in extensions for head in backward(extension)]

    result: set[tuple[str, tuple[int, ...], int]] = set()
    for arms in outgoing.values():
        for through in arms:
            for start in arms:
                if start != through:
                    for path in forward((start,)):
                        result.add(("left", path, through))
    for arms in incoming.values():
        for through in arms:
            for end in arms:
                if end != through:
                    for path in backward((end,)):
                        result.add(("right", path, through))
    assert all(not killed(path) for _, path, _ in result)
    return result


def zero_paths_for(item: TreeCase) -> tuple[tuple[int, ...], ...]:
    return next(
        (source.zero_paths for source in BOUND_SOURCES if source.case_name == item.name),
        (),
    )


def label_signature(
    item: tuple[str, tuple[int, ...], int], edges: tuple[Edge, ...]
) -> tuple[str, tuple[str, ...], str]:
    side, path, through = item
    return side, tuple(edges[index][2] for index in path), edges[through][2]


def main() -> None:
    section_totals: dict[str, tuple[int, int, int, int]] = {}
    occurrence_total = 0
    for item in CASES:
        occurrence = occurrence_conditions(item.edges, zero_paths_for(item))
        signatures = {label_signature(row, item.edges) for row in occurrence}
        assert len(signatures) == item.label_signatures, (item.name, signatures)
        occurrence_total += len(occurrence)
        value = tits_value(item)
        if value is not None:
            assert value == 0, (item.name, value)
        count, directed, signature_count, displayed_rows = section_totals.get(
            item.section, (0, 0, 0, 0)
        )
        section_totals[item.section] = (
            count + 1,
            directed + len(occurrence),
            signature_count + len(signatures),
            displayed_rows + item.displayed_rows,
        )
        print(
            {
                "section": item.section,
                "case": item.name,
                "occurrence_directed_tests": len(occurrence),
                "distinct_label_signatures": len(signatures),
                "manuscript_residual_rows": item.displayed_rows,
                "tits_value": value,
            }
        )

    assert len(CASES) == 26
    assert occurrence_total == 182
    assert sum(item.label_signatures for item in CASES) == 175
    assert sum(item.displayed_rows for item in CASES) == 107
    print("section_totals", section_totals)
    print(
        "fixed_tree_total",
        {
            "occurrences": len(CASES),
            "occurrence_directed_tests": occurrence_total,
            "distinct_label_signatures": sum(
                item.label_signatures for item in CASES
            ),
            "manuscript_residual_rows": sum(
                item.displayed_rows for item in CASES
            ),
        },
    )

    for name, row in BOUND_DIMENSION_CHECKS.items():
        assert row["arrow_dimension"] - row["relation_bound"] >= row["group_dimension"]
        print(
            name,
            {
                **row,
                "variety_lower_bound": row["arrow_dimension"] - row["relation_bound"],
                "orbit_upper_bound": row["group_dimension"] - 1,
            },
        )

    for source in BOUND_SOURCES:
        print(source.case_name, bound_source_check(source))


if __name__ == "__main__":
    main()
