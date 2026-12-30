#!/usr/bin/env python3
"""Exact census for Auslander-regular connected linear Nakayama algebras.

The input is a rank bound.  Connected Kupisch series are encoded by the
monotone co-Kupisch parent map g.  Auslander regularity is tested using the
inverse Auslander--Reiten map criterion of Klász--Kleinau--Marczinzik.

This is a combinatorial enumeration; it does not perform quotient-algebra or
module computations and therefore does not call QPA.
"""

from __future__ import annotations

import argparse
import json
from collections import Counter
from datetime import datetime
from math import comb
from pathlib import Path
from typing import Iterator


def parent_sequences(rank: int) -> Iterator[tuple[int, ...]]:
    """Yield the parent maps for connected rank-``rank`` linear Nakayama algebras."""
    if rank == 1:
        yield (0,)
        return

    values = [0] * rank

    def extend(vertex: int, lower: int) -> Iterator[tuple[int, ...]]:
        if vertex > rank:
            yield tuple(values)
            return
        for parent in range(lower, vertex - 1):
            values[vertex - 1] = parent
            yield from extend(vertex + 1, parent)

    yield from extend(2, 0)


def boundary(parent: tuple[int, ...], index: int) -> int:
    """Return f(index)-1 from the parent map g, with one-based vertices."""
    return max(vertex for vertex, value in enumerate(parent, 1) if value < index)


def kupisch_series(parent: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(
        boundary(parent, index) - index + 1
        for index in range(1, len(parent) + 1)
    )


def inverse_ar_map(parent: tuple[int, ...]) -> tuple[int, ...]:
    """Compute the last injective labels in all projective coresolutions."""
    extended_parent = (0, *parent)
    image: list[int] = []
    for index in range(1, len(parent) + 1):
        right = boundary(parent, index)
        left = index - 1
        while True:
            if extended_parent[right] == left:
                image.append(right)
                break
            if extended_parent[right] == extended_parent[left]:
                image.append(left)
                break
            right = extended_parent[right]
            left = extended_parent[left]
    return tuple(image)


def is_auslander_regular(parent: tuple[int, ...]) -> bool:
    image = inverse_ar_map(parent)
    return len(set(image)) == len(image)


def child_counts(parent: tuple[int, ...]) -> tuple[int, ...]:
    counts = Counter(parent)
    return tuple(counts[index] for index in range(len(parent) + 1))


def two_gorenstein_leaf_condition(parent: tuple[int, ...]) -> bool:
    """Tree form of the 2-Gorenstein criterion for a connected component."""
    children = child_counts(parent)
    for vertex in range(1, len(parent)):
        if children[vertex] != 0:
            continue
        parent_vertex = parent[vertex - 1]
        last_sibling = max(
            child
            for child, value in enumerate(parent, 1)
            if value == parent_vertex
        )
        if vertex == last_sibling:
            continue
        if all(
            children[index] == 0
            for index in range(parent_vertex + 1, vertex + 1)
        ):
            continue
        return False
    return True


def prune(parent: tuple[int, ...]) -> tuple[int, ...]:
    """Delete all leaves and retain the induced breadth-first parent map."""
    children = child_counts(parent)
    internal = [
        vertex
        for vertex in range(1, len(parent) + 1)
        if children[vertex] > 0
    ]
    relabel = {old: new for new, old in enumerate(internal, 1)}
    return tuple(
        0 if parent[old - 1] == 0 else relabel[parent[old - 1]]
        for old in internal
    )


def split_components(parent: tuple[int, ...]) -> tuple[tuple[int, ...], ...]:
    """Split the parent map at simple-projective boundaries."""
    cuts = [0]
    cuts.extend(
        index
        for index in range(1, len(parent))
        if parent[index] == index
    )
    cuts.append(len(parent))
    return tuple(
        tuple(value - left for value in parent[left:right])
        for left, right in zip(cuts, cuts[1:])
    )


def is_recursively_admissible(parent: tuple[int, ...]) -> bool:
    """Independent recursive 2-Gorenstein/syzygy-filtration test."""
    if not parent:
        return True
    for component in split_components(parent):
        if not two_gorenstein_leaf_condition(component):
            return False
        if not is_recursively_admissible(prune(component)):
            return False
    return True


def projective_dimensions(c: tuple[int, ...]) -> tuple[int, ...]:
    rank = len(c)

    def f(vertex: int) -> int:
        return vertex + c[vertex - 1] if vertex <= rank else rank + 1

    dimensions: list[int] = []
    for index in range(1, rank):
        left, right = index, index + 1
        for step in range(rank + 1):
            next_left, next_right = f(left), f(right)
            if next_left == right:
                dimensions.append(2 * step)
                break
            if next_left == next_right:
                dimensions.append(2 * step + 1)
                break
            left, right = next_left, next_right
        else:  # pragma: no cover - impossible for a linear Nakayama algebra
            raise AssertionError((c, index))
    dimensions.append(0)
    return tuple(dimensions)


def coxeter_leading_positions(c: tuple[int, ...]) -> tuple[int, ...]:
    """Compute first nonzero columns of -W^T W^{-1} using exact integers."""
    rank = len(c)
    cartan = [
        [int(column <= row < column + c[column]) for column in range(rank)]
        for row in range(rank)
    ]
    inverse = [[0] * rank for _ in range(rank)]
    for row in range(rank):
        inverse[row][row] = 1
        for column in range(row):
            inverse[row][column] = -sum(
                cartan[row][middle] * inverse[middle][column]
                for middle in range(column, row)
            )

    positions = []
    for row in range(rank):
        coxeter_row = [
            -sum(cartan[middle][row] * inverse[middle][column] for middle in range(rank))
            for column in range(rank)
        ]
        positions.append(next(column + 1 for column, value in enumerate(coxeter_row) if value))
    return tuple(positions)


def expected_triangle(max_row: int) -> list[list[int]]:
    """A092422 recurrence, retained here as a conjectural comparison target."""
    rows = [[1]]
    for row_index in range(1, max_row + 1):
        row = [1]
        for column in range(1, row_index + 1):
            source_row = rows[row_index - column]
            row.append(
                sum(
                    comb(column + j, column - j) * source_row[j]
                    for j in range(min(column, row_index - column) + 1)
                )
            )
        rows.append(row)
    return rows


def generating_function_triangle(max_rank: int) -> dict[tuple[int, int], int]:
    """Return coefficients of the proved bivariate generating function.

    If ``D(x,y)`` counts connected recursively admissible parent trees by
    non-root leaves and nonleaves, put ``B(x,y)=y*D(x,y)/x``.  The leaf-
    expansion proof gives

        B(x,y) = y / (1-x+y-B(x*y, y*(1+x))).

    Equivalently,

        B = y + x*B + B*(B(x*y, y*(1+x))-y).

    The latter form gives a positive coefficient recurrence, which this
    routine evaluates by total degree.  The coefficient at
    ``(leaf_count-1, nonleaf_count+1)`` is the number of trees with those
    statistics.
    """
    coefficients: dict[tuple[int, int], int] = {}
    for total_degree in range(1, max_rank + 1):
        previous = tuple(coefficients.items())
        for x_degree in range(total_degree):
            y_degree = total_degree - x_degree
            product_coefficient = 0
            for (source_x, source_y), source_value in previous:
                if (source_x, source_y) == (0, 1):
                    continue
                for binomial_index in range(source_y + 1):
                    other = (
                        x_degree - source_x - binomial_index,
                        y_degree - source_x - source_y,
                    )
                    product_coefficient += (
                        source_value
                        * comb(source_y, binomial_index)
                        * coefficients.get(other, 0)
                    )

            value = (
                int((x_degree, y_degree) == (0, 1))
                + coefficients.get((x_degree - 1, y_degree), 0)
                + coefficients.get((x_degree - 1, y_degree - 1), 0)
                + product_coefficient
            )
            if value < 0:  # pragma: no cover - guards the proved recurrence
                raise AssertionError((x_degree, y_degree, value))
            coefficients[x_degree, y_degree] = value
    return coefficients


def generating_function_counts(max_rank: int) -> list[int]:
    coefficients = generating_function_triangle(max_rank)
    return [
        sum(
            value
            for (x_degree, y_degree), value in coefficients.items()
            if x_degree + y_degree == rank
        )
        for rank in range(1, max_rank + 1)
    ]


def census(max_rank: int, coxeter_audit_max_rank: int) -> dict[str, object]:
    triangle = expected_triangle(max(max_rank - 2, 0))
    functional_equation_coefficients = generating_function_triangle(max_rank)
    records = []
    all_matches = True
    all_functional_equation_triangles_match = True

    for rank in range(1, max_rank + 1):
        total_connected = 0
        regular_count = 0
        by_global_dimension: Counter[int] = Counter()
        by_nonroot_nonleaf_count: Counter[int] = Counter()
        distinct_inverse_ar_maps: set[tuple[int, ...]] = set()
        recursive_test_mismatches = 0
        coxeter_test_mismatches: int | None = (
            0 if rank <= coxeter_audit_max_rank else None
        )

        for parent in parent_sequences(rank):
            total_connected += 1
            regular = is_auslander_regular(parent)
            if regular != is_recursively_admissible(parent):
                recursive_test_mismatches += 1
            if rank <= coxeter_audit_max_rank:
                c = kupisch_series(parent)
                coxeter_regular = len(set(coxeter_leading_positions(c))) == rank
                if regular != coxeter_regular:
                    assert coxeter_test_mismatches is not None
                    coxeter_test_mismatches += 1
            if not regular:
                continue
            regular_count += 1
            c = kupisch_series(parent)
            by_global_dimension[max(projective_dimensions(c))] += 1
            children = child_counts(parent)
            by_nonroot_nonleaf_count[
                sum(children[index] > 0 for index in range(1, rank + 1))
            ] += 1
            distinct_inverse_ar_maps.add(inverse_ar_map(parent))

        if rank == 1:
            expected_by_dimension = {0: 1}
        else:
            row = triangle[rank - 2]
            expected_by_dimension = {
                dimension: row[rank - 1 - dimension]
                for dimension in range(1, rank)
            }
        expected_count = sum(expected_by_dimension.values())
        matches = (
            regular_count == expected_count
            and dict(sorted(by_global_dimension.items())) == expected_by_dimension
        )
        all_matches &= matches
        functional_equation_by_nonroot_nonleaf_count = {
            nonleaf_count: functional_equation_coefficients[
                rank - nonleaf_count - 1, nonleaf_count + 1
            ]
            for nonleaf_count in range(rank)
            if functional_equation_coefficients[
                rank - nonleaf_count - 1, nonleaf_count + 1
            ]
        }
        functional_equation_count = sum(
            functional_equation_by_nonroot_nonleaf_count.values()
        )
        functional_equation_triangle_matches = (
            dict(sorted(by_nonroot_nonleaf_count.items()))
            == functional_equation_by_nonroot_nonleaf_count
        )
        all_functional_equation_triangles_match &= (
            functional_equation_triangle_matches
        )

        records.append(
            {
                "rank": rank,
                "connected_kupisch_series": total_connected,
                "auslander_regular": regular_count,
                "by_global_dimension": dict(sorted(by_global_dimension.items())),
                "by_nonroot_nonleaf_count": dict(
                    sorted(by_nonroot_nonleaf_count.items())
                ),
                "distinct_inverse_ar_maps": len(distinct_inverse_ar_maps),
                "recursive_test_mismatches": recursive_test_mismatches,
                "coxeter_test_mismatches": coxeter_test_mismatches,
                "functional_equation_count": functional_equation_count,
                "functional_equation_by_nonroot_nonleaf_count": (
                    functional_equation_by_nonroot_nonleaf_count
                ),
                "functional_equation_triangle_matches": (
                    functional_equation_triangle_matches
                ),
                "expected_a092422_row_reversal": expected_by_dimension,
                "matches_a092422": matches,
            }
        )

    return {
        "generated_at": datetime.now().astimezone().isoformat(),
        "scope": {"minimum_rank": 1, "maximum_rank": max_rank},
        "coxeter_audit_max_rank": min(max_rank, coxeter_audit_max_rank),
        "conventions": {
            "module_side": "right modules, matching the cited interval convention",
            "connected_linear_kupisch": "c_n=1, c_i>=2 for i<n, c_i<=c_(i+1)+1",
            "regularity_test": "inverse Auslander-Reiten map is bijective",
        },
        "records": records,
        "all_functional_equation_triangles_match": (
            all_functional_equation_triangles_match
        ),
        "all_ranks_match_a092422": all_matches,
        "warning": (
            "The OEIS recurrence is a comparison target, not a proved unrestricted "
            "enumeration theorem."
        ),
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-rank", type=int, default=12)
    parser.add_argument("--coxeter-audit-max-rank", type=int, default=0)
    parser.add_argument("--output", type=Path)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if args.max_rank < 1:
        raise SystemExit("--max-rank must be positive")
    if args.coxeter_audit_max_rank < 0:
        raise SystemExit("--coxeter-audit-max-rank must be nonnegative")
    result = census(args.max_rank, args.coxeter_audit_max_rank)
    rendered = json.dumps(result, indent=2, sort_keys=True)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)


if __name__ == "__main__":
    main()
