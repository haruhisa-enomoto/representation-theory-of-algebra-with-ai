#!/usr/bin/env python3
"""Enumerate the rank-three global-dimension-three frontier through D19."""

from __future__ import annotations

import argparse
import collections
import itertools
import json
import platform
import sys
import time
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two.gradings import (  # noqa: E402
    equation_rref,
    positive_integral_weight,
)
from lib.cartan_search import (  # noqa: E402
    arrows_from_multiplicities,
    determinant,
    factorial_normal_languages,
    gldim_three_profile_screen,
    matrix_transpose,
    minimal_forbidden_tips,
    necessary_radical_layer_profiles,
    normal_words,
    radical_square_corner_budgets,
    reduced_tail_coordinates,
    second_syzygy_composition_dimensions,
)


N = 3
PERMUTATIONS = tuple(itertools.permutations(range(N)))
EXPECTED = {
    13: (43_758, 1_362, 20_370, 5_802, 1_764, 148, 31, 174, 0),
    14: (75_582, 1_518, 31_608, 8_772, 3_744, 337, 40, 449, 0),
    15: (125_970, 2_550, 79_230, 22_086, 10_680, 900, 72, 1_415, 0),
    16: (203_490, 3_150, 133_680, 35_622, 21_408, 1_790, 93, 3_411, 0),
    17: (319_770, 5_502, 352_578, 97_083, 62_253, 5_248, 209, 12_039, 0),
    18: (490_314, 5_106, 398_922, 111_126, 81_054, 6_801, 177, 20_040, 0),
    19: (
        735_471,
        9_918,
        1_132_566,
        316_224,
        236_226,
        19_797,
        420,
        70_945,
        182,
    ),
}


def compositions(total: int, length: int, prefix=()):
    if length == 1:
        yield prefix + (total,)
        return
    for value in range(total + 1):
        yield from compositions(
            total - value,
            length - 1,
            prefix + (value,),
        )


def strongly_connected(matrix) -> bool:
    for adjacency in (matrix, matrix_transpose(matrix)):
        seen = {0}
        stack = [0]
        while stack:
            source = stack.pop()
            for target, multiplicity in enumerate(adjacency[source]):
                if multiplicity and target not in seen:
                    seen.add(target)
                    stack.append(target)
        if len(seen) != N:
            return False
    return True


def transform(cartan, arrows, layers, permutation, opposite):
    transformed_cartan = tuple(
        tuple(
            cartan[permutation[row]][permutation[column]]
            for column in range(N)
        )
        for row in range(N)
    )
    transformed_arrows = tuple(
        tuple(
            arrows[permutation[row]][permutation[column]]
            for column in range(N)
        )
        for row in range(N)
    )
    transformed_layers = tuple(
        tuple(
            tuple(
                layer[permutation[row]][permutation[column]]
                for column in range(N)
            )
            for row in range(N)
        )
        for layer in layers
    )
    if opposite:
        transformed_cartan = matrix_transpose(transformed_cartan)
        transformed_arrows = matrix_transpose(transformed_arrows)
        transformed_layers = tuple(
            matrix_transpose(layer) for layer in transformed_layers
        )
    return transformed_cartan, transformed_arrows, transformed_layers


def canonical(cartan, arrows, layers=()):
    return min(
        transform(cartan, arrows, layers, permutation, opposite)
        for permutation in PERMUTATIONS
        for opposite in (False, True)
    )


def canonical_cartan(cartan):
    zero = ((0, 0, 0),) * N
    return canonical(cartan, zero)[0]


def orbit_size(cartan, arrows, layers=()) -> int:
    return len(
        {
            transform(cartan, arrows, layers, permutation, opposite)
            for permutation in PERMUTATIONS
            for opposite in (False, True)
        }
    )


def arrow_matrices(cartan):
    positions = tuple(
        (source, target)
        for source in range(N)
        for target in range(N)
        if source != target
    )
    capacities = tuple(
        cartan[target][source] for source, target in positions
    )
    for values in itertools.product(
        *(range(capacity + 1) for capacity in capacities)
    ):
        matrix = [[0] * N for _ in range(N)]
        for (source, target), value in zip(
            positions,
            values,
            strict=True,
        ):
            matrix[source][target] = value
        checked = tuple(tuple(row) for row in matrix)
        if strongly_connected(checked):
            yield checked


def walks(arrows, length: int):
    partial = [(vertex,) for vertex in range(N)]
    for _ in range(length):
        partial = [
            (*walk, target)
            for walk in partial
            for target in range(N)
            if arrows[walk[-1]][target]
        ]
    return tuple(partial)


def compatible_walks(arrows, higher, length: int):
    return tuple(
        walk
        for walk in walks(arrows, length)
        if all(
            higher[walk[end]][walk[start]] > 0
            for start in range(len(walk))
            for end in range(start + 2, len(walk))
        )
    )


def has_length_three_capacity(cartan, arrows) -> bool:
    return bool(
        compatible_walks(
            arrows,
            radical_square_corner_budgets(cartan, arrows),
            3,
        )
    )


def pair_frontier(dimension: int):
    counters = collections.Counter()
    representatives = set()
    for values in compositions(dimension - N, N * N):
        counters["cartan_compositions"] += 1
        cartan = [
            list(values[N * row : N * row + N])
            for row in range(N)
        ]
        for vertex in range(N):
            cartan[vertex][vertex] += 1
        checked_cartan = tuple(tuple(row) for row in cartan)
        if determinant(checked_cartan) != -1:
            continue
        counters["det_minus_one_labeled_cartans"] += 1
        for arrows in arrow_matrices(checked_cartan):
            counters["strongly_connected_labeled_pairs"] += 1
            left = second_syzygy_composition_dimensions(
                checked_cartan,
                arrows,
            )
            right = second_syzygy_composition_dimensions(
                matrix_transpose(checked_cartan),
                matrix_transpose(arrows),
            )
            if any(
                value < 0
                for matrix in (left, right)
                for row in matrix
                for value in row
            ):
                continue
            counters["nonnegative_syzygy_labeled_pairs"] += 1
            if not has_length_three_capacity(checked_cartan, arrows):
                continue
            counters["j3_capacity_labeled_pairs"] += 1
            representatives.add(
                canonical(checked_cartan, arrows)[:2]
            )
    return counters, tuple(sorted(representatives))


def profile_frontier(representatives):
    counters = collections.Counter()
    profile_orbits = set()
    survivor_orbits = set()
    for cartan, arrows in representatives:
        profiles = necessary_radical_layer_profiles(cartan, arrows)
        counters["pair_representatives"] += 1
        counters["fixed_pair_profiles"] += len(profiles)
        counters["labeled_profile_checksum"] += len(profiles) * orbit_size(
            cartan,
            arrows,
        )
        for layers in profiles:
            key = canonical(cartan, arrows, layers)
            profile_orbits.add(key)
            screen = gldim_three_profile_screen(
                cartan,
                arrows,
                layers,
            )
            counters[screen.status] += 1
            if screen.not_excluded:
                survivor_orbits.add(key)
    counters["profile_orbits"] = len(profile_orbits)
    counters["survivor_profile_orbits"] = len(survivor_orbits)
    orbit_sizes = collections.Counter(
        orbit_size(cartan, arrows, layers)
        for cartan, arrows, layers in profile_orbits
    )
    assert sum(
        size * count for size, count in orbit_sizes.items()
    ) == counters["labeled_profile_checksum"]
    counters["profile_orbit_size_distribution"] = dict(orbit_sizes)
    return counters, tuple(sorted(survivor_orbits))


def parallel_path_gap(arrows) -> int:
    lengths = collections.defaultdict(set)
    current = tuple(
        tuple(bool(value) for value in row) for row in arrows
    )
    seen = {}
    length = 1
    while current not in seen:
        seen[current] = length
        if length >= 2:
            for source in range(N):
                for target in range(N):
                    if current[source][target]:
                        lengths[(source, target)].add(length)
        current = tuple(
            tuple(
                any(
                    current[source][middle] and arrows[middle][target]
                    for middle in range(N)
                )
                for target in range(N)
            )
            for source in range(N)
        )
        length += 1
    period = length - seen[current]
    for _ in range(period):
        for source in range(N):
            for target in range(N):
                if current[source][target]:
                    lengths[(source, target)].add(length)
        current = tuple(
            tuple(
                any(
                    current[source][middle] and arrows[middle][target]
                    for middle in range(N)
                )
                for target in range(N)
            )
            for source in range(N)
        )
        length += 1
    return min(
        right - left
        for values in lengths.values()
        for left, right in itertools.combinations(sorted(values), 2)
    )


def edge_types(arrows):
    return tuple(
        (source, target)
        for source in range(N)
        for target in range(N)
        if arrows[source][target]
    )


def path_vector(path, edges):
    positions = {edge: index for index, edge in enumerate(edges)}
    vector = [0] * len(edges)
    for edge in zip(path, path[1:]):
        vector[positions[edge]] += 1
    return tuple(vector)


def positive_weight(cartan, arrows, dimension: int):
    higher = radical_square_corner_budgets(cartan, arrows)
    edges = edge_types(arrows)
    grouped = collections.defaultdict(list)
    for length in range(2, dimension - N + 1):
        for path in compatible_walks(arrows, higher, length):
            grouped[(path[0], path[-1])].append(
                path_vector(path, edges)
            )
    support_pattern = tuple(
        tuple(vectors) for _corner, vectors in sorted(grouped.items())
    )
    rref = equation_rref(support_pattern, len(edges))
    return positive_integral_weight(rref, len(edges))


def structural_frontier(profiles, dimension: int):
    pair_cache = {}
    profile_counts = collections.Counter()
    surviving = []
    for cartan, arrows, layers in profiles:
        key = (cartan, arrows)
        if key not in pair_cache:
            higher = radical_square_corner_budgets(cartan, arrows)
            gap = parallel_path_gap(arrows)
            claim19 = not compatible_walks(
                arrows,
                higher,
                gap + 2,
            )
            weight = None if claim19 else positive_weight(
                cartan,
                arrows,
                dimension,
            )
            pair_cache[key] = {
                "claim19": claim19,
                "positive_weight": weight,
                "parallel_path_gap": gap,
            }
        screen = pair_cache[key]
        if screen["claim19"]:
            profile_counts["claim19"] += 1
        elif screen["positive_weight"] is not None:
            profile_counts["positive_weight"] += 1
        else:
            profile_counts["survives"] += 1
            surviving.append((cartan, arrows, layers))
    pair_counts = collections.Counter(
        "claim19"
        if screen["claim19"]
        else "positive_weight"
        if screen["positive_weight"] is not None
        else "survives"
        for screen in pair_cache.values()
    )
    return profile_counts, pair_counts, tuple(surviving)


def profile_row(cartan, arrows, layers):
    screen = gldim_three_profile_screen(cartan, arrows, layers)
    assert screen.not_excluded
    return {
        "cartan": [list(row) for row in cartan],
        "arrows": [list(row) for row in arrows],
        "layers": [
            [list(row) for row in layer] for layer in layers
        ],
        "gldim_three_screen": screen.to_dict(),
    }


def language_cost_rows(profiles):
    rows = []
    for profile_index, (cartan, arrows, layers) in enumerate(profiles):
        if sum(value for row in arrows for value in row) != 7:
            continue
        labeled_arrows = arrows_from_multiplicities(arrows)
        languages = factorial_normal_languages(labeled_arrows, layers)
        coordinate_counts = []
        tip_counts = []
        for language in languages:
            normal = normal_words(len(labeled_arrows), language)
            tips = minimal_forbidden_tips(labeled_arrows, normal)
            coordinates = reduced_tail_coordinates(
                labeled_arrows,
                normal,
                tips,
            )
            tip_counts.append(len(tips))
            coordinate_counts.append(len(coordinates))
        rows.append(
            {
                "surviving_profile_index": profile_index,
                "cartan": [list(row) for row in cartan],
                "arrows": [list(row) for row in arrows],
                "layers": [
                    [list(row) for row in layer] for layer in layers
                ],
                "languages": len(languages),
                "tip_count_distribution": dict(
                    collections.Counter(tip_counts)
                ),
                "tail_coordinate_distribution": dict(
                    collections.Counter(coordinate_counts)
                ),
                "raw_gf2_assignments": sum(
                    2**count for count in coordinate_counts
                ),
            }
        )
    assert sorted(row["raw_gf2_assignments"] for row in rows) == [
        0,
        468,
        4_200,
        43_008,
        68_160,
        177_723,
        224_448,
        1_983_744,
    ]
    return rows


def dimension_frontier(dimension: int):
    started = time.perf_counter()
    pair_counts, representatives = pair_frontier(dimension)
    pair_seconds = time.perf_counter() - started
    profile_started = time.perf_counter()
    profile_counts, survivors = profile_frontier(representatives)
    profile_seconds = time.perf_counter() - profile_started
    summary = (
        pair_counts["cartan_compositions"],
        pair_counts["det_minus_one_labeled_cartans"],
        pair_counts["strongly_connected_labeled_pairs"],
        pair_counts["nonnegative_syzygy_labeled_pairs"],
        pair_counts["j3_capacity_labeled_pairs"],
        len(representatives),
        len(
            {
                canonical_cartan(cartan)
                for cartan, _arrows in representatives
            }
        ),
        profile_counts["profile_orbits"],
        profile_counts["survivor_profile_orbits"],
    )
    assert summary == EXPECTED[dimension]
    row = {
        "dimension": dimension,
        "pair_pipeline": dict(pair_counts),
        "pair_orbits": len(representatives),
        "cartan_orbits": summary[6],
        "pair_orbit_size_distribution": dict(
            collections.Counter(
                orbit_size(cartan, arrows)
                for cartan, arrows in representatives
            )
        ),
        "profile_counts": dict(profile_counts),
        "runtime_seconds": {
            "pairs": pair_seconds,
            "profiles": profile_seconds,
            "total": time.perf_counter() - started,
        },
    }
    return row, survivors


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    dimension_rows = []
    dimension_nineteen_survivors = ()
    for dimension in range(13, 20):
        row, survivors = dimension_frontier(dimension)
        dimension_rows.append(row)
        if dimension == 19:
            dimension_nineteen_survivors = survivors
        print(
            json.dumps(
                {
                    "dimension": dimension,
                    "pair_orbits": row["pair_orbits"],
                    "profile_orbits": row["profile_counts"][
                        "profile_orbits"
                    ],
                    "survivors": len(survivors),
                    "runtime_seconds": row["runtime_seconds"]["total"],
                }
            ),
            flush=True,
        )

    profile_partition, pair_partition, structural_survivors = (
        structural_frontier(dimension_nineteen_survivors, 19)
    )
    assert dict(profile_partition) == {
        "claim19": 5,
        "positive_weight": 36,
        "survives": 141,
    }
    assert dict(pair_partition) == {
        "claim19": 5,
        "positive_weight": 27,
        "survives": 44,
    }
    assert len(
        {cartan for cartan, _arrows, _layers in structural_survivors}
    ) == 3
    assert collections.Counter(
        sum(value for row in arrows for value in row)
        for _cartan, arrows, _layers in structural_survivors
    ) == {7: 8, 8: 38, 9: 54, 10: 33, 11: 8}

    cost_rows = language_cost_rows(structural_survivors)
    result = {
        "schema": "rank-three-gldim3-frontier-d14-d19-v1",
        "run": {
            "date": datetime.now().astimezone().isoformat(),
            "command": (
                "uv run python experiments/"
                "cartan-determinant-counterexample/"
                "rank-three-gldim3-frontier-d14-d19.py "
                "--output data/cartan-determinant-counterexample/"
                "rank-three-gldim3-frontier-d14-d19.json"
            ),
            "python": platform.python_version(),
            "nondeterminism": "none",
        },
        "scope": {
            "algebra": (
                "finite-dimensional split basic algebra with exactly three "
                "simple modules"
            ),
            "field": "arbitrary",
            "cartan_determinant": -1,
            "global_dimension_box": "gldim <= 3",
            "dimensions_closed": [14, 15, 16, 17, 18],
            "first_arithmetic_survivor_dimension": 19,
        },
        "conventions": {
            "cartan": (
                "rows are terminal simples and columns are projective "
                "sources"
            ),
            "arrows": "arrows[source][target]",
            "layers": (
                "layers[d-1][target][source] is the degree-d radical layer"
            ),
            "symmetry": (
                "simultaneous vertex permutations and opposite algebra"
            ),
        },
        "dimension_thirteen_regression_check": dimension_rows[0],
        "dimensions": dimension_rows[1:],
        "dimension_nineteen_structural_frontier": {
            "arithmetic_surviving_profiles": 182,
            "arithmetic_surviving_pairs": 76,
            "profile_partition": dict(profile_partition),
            "pair_partition": dict(pair_partition),
            "surviving_profiles": [
                profile_row(cartan, arrows, layers)
                for cartan, arrows, layers in structural_survivors
            ],
            "surviving_pairs": 44,
            "surviving_cartans": 3,
            "arrow_count_distribution": {
                str(key): value
                for key, value in sorted(
                    collections.Counter(
                        sum(value for row in arrows for value in row)
                        for _cartan, arrows, _layers in structural_survivors
                    ).items()
                )
            },
            "seven_arrow_language_costs": cost_rows,
        },
        "conclusion": (
            "Every split-basic exactly-three-simple determinant-minus-one "
            "algebra of dimensions 14 through 18 has global dimension "
            "greater than three; dimension 19 retains 141 necessary "
            "profiles after the recorded structural screens."
        ),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(
        json.dumps(
            {
                "structural_profile_partition": dict(profile_partition),
                "structural_pair_partition": dict(pair_partition),
                "seven_arrow_raw_boxes": [
                    row["raw_gf2_assignments"] for row in cost_rows
                ],
            },
            indent=2,
        ),
        flush=True,
    )


if __name__ == "__main__":
    main()
