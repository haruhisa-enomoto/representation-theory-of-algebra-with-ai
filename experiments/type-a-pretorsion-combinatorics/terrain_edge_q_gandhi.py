#!/usr/bin/env python3
"""Verify the terrain edge-rank formula and right-covered q-Gandhi theorem.

The Froese--Renken map sends a terrain graph G on [r] to a Dumont
derangement sigma of order 2r.  Put

    X(sigma) = #{a<b : pos(a) is even and pos(b) is odd},
    I(sigma) = inversions inside the odd rows plus those inside the even rows.

The edge-rank formula is

    |E(G)| = X(sigma) - binom(r+1,2) - I(sigma).

For right-covered graphs, the reduced Han--Zeng permutation theta has a
Dyck path with heights h_i, and this specializes to

    |E(G)|-(r-1) = sum_i floor(h_i/2) - ine(theta).

The script checks the rank formula, every individual rank drop in the
Froese--Renken inverse algorithm, and the path-fiber q-Gandhi identity.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from datetime import datetime
from importlib.util import module_from_spec, spec_from_file_location
import json
from math import comb
from pathlib import Path
import platform
import time


ROOT = Path(__file__).resolve().parents[2]
SPEC = spec_from_file_location(
    "terrain_even_fibers",
    ROOT / "experiments/type-a-pretorsion-combinatorics/terrain_even_fibers.py",
)
assert SPEC and SPEC.loader
TEF = module_from_spec(SPEC)
SPEC.loader.exec_module(TEF)


Polynomial = tuple[int, ...]


def polynomial_product(left: Polynomial, right: Polynomial) -> Polynomial:
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return tuple(result)


def counter_polynomial(counter: Counter[int]) -> Polynomial:
    if not counter:
        return ()
    return tuple(counter[degree] for degree in range(max(counter) + 1))


def row_inversions(permutation: tuple[int, ...]) -> int:
    return sum(
        permutation[i] > permutation[j]
        for parity in (0, 1)
        for i in range(parity, len(permutation), 2)
        for j in range(i + 2, len(permutation), 2)
    )


def inverse_positions(permutation: tuple[int, ...]) -> tuple[int, ...]:
    result = [0] * (len(permutation) + 1)
    for position, value in enumerate(permutation, start=1):
        result[value] = position
    return tuple(result)


def parity_path(permutation: tuple[int, ...]) -> tuple[int, ...]:
    """Heights for the word U iff the inverse position is even."""

    inverse = inverse_positions(permutation)
    height = 0
    heights = []
    for value in range(1, len(permutation) + 1):
        height += 1 if inverse[value] % 2 == 0 else -1
        heights.append(height)
    return tuple(heights)


def reduced_permutation(sigma: tuple[int, ...]) -> tuple[int, ...]:
    return TEF.row_shuffle_to_genocchi(TEF.delete_forced_entries(sigma))


def permutation_rank(sigma: tuple[int, ...]) -> int:
    r = len(sigma) // 2
    inverse = inverse_positions(sigma)
    cross = sum(
        inverse[a] % 2 == 0 and inverse[b] % 2 == 1
        for a in range(1, 2 * r + 1)
        for b in range(a + 1, 2 * r + 1)
    )
    return cross - comb(r + 1, 2) - row_inversions(sigma)


def reduced_rank(sigma: tuple[int, ...]) -> int:
    theta = reduced_permutation(sigma)
    return (
        len(theta) // 2
        + sum(height // 2 for height in parity_path(theta))
        - row_inversions(theta)
    )


def swap_values(
    permutation: tuple[int, ...], first: int, second: int
) -> tuple[int, ...]:
    return tuple(
        second if value == first else first if value == second else value
        for value in permutation
    )


def edge_configuration(
    permutation: tuple[int, ...], even_value: int, odd_value: int
) -> bool:
    inverse = inverse_positions(permutation)
    first = inverse[even_value]
    second = inverse[odd_value]
    return (first < second) == (first % 2 == second % 2)


def gamma_trace(
    sigma: tuple[int, ...], edges: list[tuple[int, int]]
) -> tuple[int, tuple[int, ...], int]:
    """Run Gamma in increasing interval-containment order."""

    current = sigma
    selected_mask = 0
    accepted = 0
    edge_indices = {edge: index for index, edge in enumerate(edges)}
    order = sorted(edges, key=lambda edge: (edge[1] - edge[0], edge[0], edge[1]))
    for a, b in order:
        even_value = 2 * a + 2
        odd_value = 2 * b + 1
        if not edge_configuration(current, even_value, odd_value):
            continue
        old_rank = permutation_rank(current)
        current = swap_values(current, even_value, odd_value)
        new_rank = permutation_rank(current)
        assert old_rank - new_rank == 1
        assert reduced_rank(current) == new_rank
        selected_mask |= 1 << edge_indices[(a, b)]
        accepted += 1
    return selected_mask, current, accepted


def is_dyck(heights: tuple[int, ...]) -> bool:
    return (not heights or heights[-1] == 0) and all(height >= 0 for height in heights)


def path_area(heights: tuple[int, ...]) -> int:
    area = sum(height // 2 for height in heights)
    previous = 0
    up_area = 0
    for height in heights:
        if height == previous + 1:
            up_area += height - 1
        previous = height
    assert area == up_area
    return area


def q_integer(length: int) -> Polynomial:
    return (1,) * length


def han_path_weight(heights: tuple[int, ...]) -> Polynomial:
    """Han--Zeng Lemma 7 at x=y=1."""

    result: Polynomial = (1,)
    previous = 0
    for height in heights:
        if height == previous + 1:
            if height % 2:
                j = (height + 1) // 2
                factor = polynomial_product(q_integer(j), q_integer(j))
            else:
                j = height // 2
                factor = polynomial_product(q_integer(j), q_integer(j + 1))
            result = polynomial_product(result, factor)
        previous = height
    assert len(result) - 1 == path_area(heights)
    assert result == tuple(reversed(result))
    return result


def dyck_paths(n: int) -> list[tuple[int, ...]]:
    paths: list[tuple[int, ...]] = []

    def extend(heights: tuple[int, ...], height: int, up: int, down: int) -> None:
        if up == n and down == n:
            paths.append(heights)
            return
        if up < n:
            extend(heights + (height + 1,), height + 1, up + 1, down)
        if down < up:
            extend(heights + (height - 1,), height - 1, up, down + 1)

    extend((), 0, 0, 0)
    return paths


def q_gandhi_from_paths(n: int) -> Polynomial:
    total: Counter[int] = Counter()
    for path in dyck_paths(n):
        for degree, coefficient in enumerate(han_path_weight(path)):
            total[degree] += coefficient
    return counter_polynomial(total)


def verify_rank(r: int) -> dict:
    edges = TEF.all_edges(r)
    terrain = TEF.terrain_masks(r, edges)
    base = tuple(value for pair in range(r) for value in (2 * pair + 2, 2 * pair + 1))
    right_covered_count = 0
    gamma_swap_count = 0
    for mask in terrain:
        sigma = TEF.froese_renken_permutation(mask, edges, r)
        assert permutation_rank(sigma) == mask.bit_count()
        assert reduced_rank(sigma) == mask.bit_count()
        selected_mask, final, accepted = gamma_trace(sigma, edges)
        assert selected_mask == mask
        assert final == base
        assert accepted == mask.bit_count()
        gamma_swap_count += accepted
        right_covered_count += int(TEF.is_right_covered(mask, edges, r))
    return {
        "r": r,
        "terrain_graph_count": len(terrain),
        "right_covered_count": right_covered_count,
        "gamma_accepted_swap_count": gamma_swap_count,
        "edge_rank_formula_holds": True,
        "every_gamma_swap_lowers_rank_by_one": True,
        "gamma_recovers_every_input_graph": True,
    }


def verify_right_covered_q(r: int) -> dict:
    n = r - 1
    edges = TEF.all_edges(r)
    terrain = TEF.terrain_masks(r, edges)
    fibers: dict[tuple[int, ...], list[tuple[int, int]]] = defaultdict(list)
    edge_polynomial: Counter[int] = Counter()
    images = set()
    for mask in terrain:
        if not TEF.is_right_covered(mask, edges, r):
            continue
        sigma = TEF.froese_renken_permutation(mask, edges, r)
        theta = reduced_permutation(sigma)
        assert TEF.is_han_zeng_genocchi(theta)
        assert theta not in images
        images.add(theta)
        heights = parity_path(theta)
        assert is_dyck(heights)
        ine = row_inversions(theta)
        edge_excess = mask.bit_count() - n
        assert edge_excess + ine == path_area(heights)
        fibers[heights].append((edge_excess, ine))
        edge_polynomial[edge_excess] += 1

    expected_paths = set(dyck_paths(n))
    assert set(fibers) == expected_paths
    maximum_fiber_size = 0
    for path in expected_paths:
        rows = fibers[path]
        maximum_fiber_size = max(maximum_fiber_size, len(rows))
        edge_fiber = counter_polynomial(Counter(edge for edge, _ in rows))
        ine_fiber = counter_polynomial(Counter(ine for _, ine in rows))
        expected = han_path_weight(path)
        assert edge_fiber == expected
        assert ine_fiber == expected

    polynomial = counter_polynomial(edge_polynomial)
    expected_polynomial = q_gandhi_from_paths(n)
    assert polynomial == expected_polynomial
    return {
        "r": r,
        "n": n,
        "right_covered_count": len(images),
        "dyck_path_count": len(fibers),
        "maximum_path_fiber_size": maximum_fiber_size,
        "edge_excess_coefficients": list(polynomial),
        "han_path_coefficients": list(expected_polynomial),
        "pointwise_edge_ine_complement_holds": True,
        "every_path_fiber_matches_han_weight": True,
        "edge_polynomial_equals_B_n_1_q": True,
    }


def compute(max_r: int) -> dict:
    started = time.perf_counter()
    return {
        "schema": "terrain-edge-q-gandhi-v1",
        "generated_at": datetime.now().astimezone().isoformat(),
        "scope": {"min_r": 1, "max_r": max_r},
        "conventions": {
            "terrain_vertices": "one-based [r]; implementation masks use zero-based endpoints",
            "froese_renken_execution": "outer intervals to inner intervals",
            "gamma_execution": "increasing span, then increasing endpoints",
            "edge_excess": "|E(G)|-(r-1)",
            "han_path": "step i is up iff theta^{-1}(i) is even",
            "path_area": "sum_i floor(h_i/2)",
        },
        "software": {
            "python": platform.python_version(),
            "platform": platform.platform(),
        },
        "rank_rows": [verify_rank(r) for r in range(1, max_r + 1)],
        "q_rows": [verify_right_covered_q(r) for r in range(1, max_r + 1)],
        "elapsed_seconds": time.perf_counter() - started,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-r", type=int, default=6)
    args = parser.parse_args()
    if not 1 <= args.max_r <= 6:
        raise SystemExit("this closed verifier supports 1 <= max-r <= 6")
    print(json.dumps(compute(args.max_r), indent=2))


if __name__ == "__main__":
    main()
