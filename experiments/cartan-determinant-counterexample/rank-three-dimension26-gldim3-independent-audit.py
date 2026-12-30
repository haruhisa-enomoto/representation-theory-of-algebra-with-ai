#!/usr/bin/env python3
"""Targeted independent audit of the dimension-26 rank-three relay."""

from __future__ import annotations

import argparse
import collections
import itertools
import json
import math
import sys
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_search import (  # noqa: E402
    gldim_three_pair_relay_profile_screen,
    gldim_three_profile_screen,
    gldim_three_terminal_relay_profile_screen,
    necessary_radical_layer_profiles,
)


RANK = 3
VERTICES = tuple(range(RANK))
PERMUTATIONS = tuple(itertools.permutations(VERTICES))
Matrix = tuple[tuple[int, ...], ...]
Layers = tuple[Matrix, ...]
Pair = tuple[Matrix, Matrix]
Profile = tuple[Matrix, Matrix, Layers]


def freeze(value):
    if isinstance(value, list):
        return tuple(freeze(entry) for entry in value)
    return value


def transpose(matrix: Matrix) -> Matrix:
    return tuple(
        tuple(matrix[column][row] for column in VERTICES)
        for row in VERTICES
    )


def determinant(matrix: Matrix) -> int:
    (a, b, c), (d, e, f), (g, h, i) = matrix
    return (
        a * (e * i - f * h)
        - b * (d * i - f * g)
        + c * (d * h - e * g)
    )


def inverse_transpose_det_minus_one(matrix: Matrix) -> Matrix:
    if determinant(matrix) != -1:
        raise ValueError("audit inverse expects determinant -1")
    answer = []
    for row in VERTICES:
        entries = []
        remaining_rows = tuple(index for index in VERTICES if index != row)
        for column in VERTICES:
            remaining_columns = tuple(
                index for index in VERTICES if index != column
            )
            minor = (
                matrix[remaining_rows[0]][remaining_columns[0]]
                * matrix[remaining_rows[1]][remaining_columns[1]]
                - matrix[remaining_rows[0]][remaining_columns[1]]
                * matrix[remaining_rows[1]][remaining_columns[0]]
            )
            cofactor = (-1) ** (row + column) * minor
            entries.append(-cofactor)
        answer.append(tuple(entries))
    return tuple(answer)


def permute(matrix: Matrix, permutation: tuple[int, ...]) -> Matrix:
    return tuple(
        tuple(
            matrix[permutation[row]][permutation[column]]
            for column in VERTICES
        )
        for row in VERTICES
    )


def orbit_images(
    cartan: Matrix,
    arrows: Matrix,
    layers: Layers = (),
):
    for permutation in PERMUTATIONS:
        new_cartan = permute(cartan, permutation)
        new_arrows = permute(arrows, permutation)
        new_layers = tuple(
            permute(layer, permutation) for layer in layers
        )
        yield new_cartan, new_arrows, new_layers
        yield (
            transpose(new_cartan),
            transpose(new_arrows),
            tuple(transpose(layer) for layer in new_layers),
        )


def canonical(
    cartan: Matrix,
    arrows: Matrix,
    layers: Layers = (),
) -> Profile:
    return min(orbit_images(cartan, arrows, layers))


def orbit_size(
    cartan: Matrix,
    arrows: Matrix,
    layers: Layers = (),
) -> int:
    return len(set(orbit_images(cartan, arrows, layers)))


def strongly_connected(arrows: Matrix) -> bool:
    for adjacency in (arrows, transpose(arrows)):
        reached = {0}
        while True:
            expanded = set(reached)
            for source in reached:
                for target in VERTICES:
                    if adjacency[source][target]:
                        expanded.add(target)
            if expanded == reached:
                break
            reached = expanded
        if len(reached) != RANK:
            return False
    return True


def omega_two(cartan: Matrix, arrows: Matrix) -> Matrix:
    return tuple(
        tuple(
            int(simple == factor)
            - cartan[factor][simple]
            + sum(
                arrows[simple][cover] * cartan[factor][cover]
                for cover in VERTICES
            )
            for factor in VERTICES
        )
        for simple in VERTICES
    )


def higher_radical(cartan: Matrix, arrows: Matrix) -> Matrix:
    return tuple(
        tuple(
            cartan[target][source]
            - int(target == source)
            - arrows[source][target]
            for source in VERTICES
        )
        for target in VERTICES
    )


def has_cube_capacity(cartan: Matrix, arrows: Matrix) -> bool:
    higher = higher_radical(cartan, arrows)
    for walk in itertools.product(VERTICES, repeat=4):
        if not all(
            arrows[walk[index]][walk[index + 1]]
            for index in range(3)
        ):
            continue
        if all(
            higher[walk[end]][walk[start]] > 0
            for start in range(4)
            for end in range(start + 2, 4)
        ):
            return True
    return False


def multiply_layer_bounds(left: Matrix, right: Matrix) -> Matrix:
    return tuple(
        tuple(
            sum(
                left[middle][source] * right[target][middle]
                for middle in VERTICES
            )
            for source in VERTICES
        )
        for target in VERTICES
    )


def subtract(left: Matrix, right: Matrix) -> Matrix:
    return tuple(
        tuple(
            left[row][column] - right[row][column]
            for column in VERTICES
        )
        for row in VERTICES
    )


def bounded_nonzero_matrices(bounds: Matrix):
    positions = tuple(itertools.product(VERTICES, VERTICES))
    ranges = tuple(
        range(bounds[target][source] + 1)
        for target, source in positions
    )
    for entries in itertools.product(*ranges):
        if not any(entries):
            continue
        mutable = [[0] * RANK for _ in VERTICES]
        for (target, source), entry in zip(
            positions,
            entries,
            strict=True,
        ):
            mutable[target][source] = entry
        yield tuple(tuple(row) for row in mutable)


def independent_profiles(cartan: Matrix, arrows: Matrix):
    degree_one = transpose(arrows)
    residual = higher_radical(cartan, arrows)

    def extend(chosen: Layers, remaining: Matrix):
        if not any(value for row in remaining for value in row):
            if len(chosen) >= 3:
                yield chosen
            return
        degree = len(chosen) + 1
        split_bounds = tuple(
            multiply_layer_bounds(
                chosen[left_degree - 1],
                chosen[degree - left_degree - 1],
            )
            for left_degree in range(1, degree)
        )
        bounds = tuple(
            tuple(
                min(
                    remaining[target][source],
                    *(
                        bound[target][source]
                        for bound in split_bounds
                    ),
                )
                for source in VERTICES
            )
            for target in VERTICES
        )
        for layer in bounded_nonzero_matrices(bounds):
            yield from extend(
                (*chosen, layer),
                subtract(remaining, layer),
            )

    yield from extend((degree_one,), residual)


def relation_upper_bounds(arrows: Matrix, layers: Layers) -> Matrix:
    answer = [[0] * RANK for _ in VERTICES]
    zero = tuple((0,) * RANK for _ in VERTICES)
    for degree in range(2, len(layers) + 2):
        previous = layers[degree - 2]
        current = layers[degree - 1] if degree <= len(layers) else zero
        for simple in VERTICES:
            for projective in VERTICES:
                remove_first = sum(
                    arrows[simple][middle]
                    * previous[projective][middle]
                    for middle in VERTICES
                )
                remove_last = sum(
                    previous[middle][simple]
                    * arrows[middle][projective]
                    for middle in VERTICES
                )
                answer[simple][projective] += (
                    min(remove_first, remove_last)
                    - current[projective][simple]
                )
    return tuple(tuple(row) for row in answer)


def projective_loewy_lengths(layers: Layers) -> tuple[int, ...]:
    return tuple(
        1
        + max(
            degree
            for degree, layer in enumerate(layers, start=1)
            if any(layer[target][source] for target in VERTICES)
        )
        for source in VERTICES
    )


def independent_side_screen(
    cartan: Matrix,
    arrows: Matrix,
    layers: Layers,
):
    euler = inverse_transpose_det_minus_one(cartan)
    second = omega_two(cartan, arrows)
    relation = relation_upper_bounds(arrows, layers)
    upper = tuple(
        tuple(
            min(second[simple][vertex], relation[simple][vertex])
            for vertex in VERTICES
        )
        for simple in VERTICES
    )
    shifts = tuple(
        tuple(
            int(simple == vertex)
            - arrows[simple][vertex]
            - euler[simple][vertex]
            for vertex in VERTICES
        )
        for simple in VERTICES
    )
    lower = tuple(
        tuple(
            max(0, -shifts[simple][vertex])
            for vertex in VERTICES
        )
        for simple in VERTICES
    )
    lengths = projective_loewy_lengths(layers)
    maximum = max(lengths)
    maximum_vertices = tuple(
        vertex
        for vertex, length in enumerate(lengths)
        if length == maximum
    )
    status = "not_excluded"
    if any(
        lower[simple][vertex] > upper[simple][vertex]
        for simple in VERTICES
        for vertex in VERTICES
    ):
        status = "betti_capacity"
    elif any(
        shifts[simple][vertex] > 0
        or -shifts[simple][vertex] > upper[simple][vertex]
        for vertex in maximum_vertices
        for simple in VERTICES
    ):
        status = "maximal_loewy"
    elif not any(
        upper[simple][vertex] + shifts[simple][vertex] > 0
        for simple in VERTICES
        for vertex in VERTICES
        if vertex not in maximum_vertices
    ):
        status = "no_third_betti"
    return status, lower, upper, shifts


def independent_profile_screen(
    cartan: Matrix,
    arrows: Matrix,
    layers: Layers,
):
    left = independent_side_screen(cartan, arrows, layers)[0]
    if left != "not_excluded":
        return f"left_{left}"
    right = independent_side_screen(
        transpose(cartan),
        transpose(arrows),
        tuple(transpose(layer) for layer in layers),
    )[0]
    return "not_excluded" if right == "not_excluded" else f"right_{right}"


def radical_tails(cartan: Matrix, layers: Layers) -> tuple[Matrix, ...]:
    zero = tuple((0,) * RANK for _ in VERTICES)
    return (
        cartan,
        *(
            tuple(
                tuple(
                    sum(
                        layer[target][source]
                        for layer in layers[power - 1 :]
                    )
                    for source in VERTICES
                )
                for target in VERTICES
            )
            for power in range(1, len(layers) + 1)
        ),
        zero,
    )


def relay_injection_passes(
    domain_betti: tuple[int, ...],
    target_betti: tuple[int, ...],
    tails: tuple[Matrix, ...],
) -> bool:
    for power in range(len(tails) - 1):
        for target in VERTICES:
            slack = sum(
                target_betti[vertex]
                * tails[power + 1][target][vertex]
                - domain_betti[vertex]
                * tails[power][target][vertex]
                for vertex in VERTICES
            )
            if slack < 0:
                return False
    return True


def exhaustive_simple_relay(
    *,
    arrows: Matrix,
    simple: int,
    lower: tuple[int, ...],
    upper: tuple[int, ...],
    shifts: tuple[int, ...],
    tails: tuple[Matrix, ...],
) -> tuple[bool, int, int]:
    box_size = math.prod(
        high - low + 1
        for low, high in zip(lower, upper, strict=True)
    )
    tested = 0
    for betti_two in itertools.product(
        *(
            range(low, high + 1)
            for low, high in zip(lower, upper, strict=True)
        )
    ):
        tested += 1
        betti_three = tuple(
            value + shift
            for value, shift in zip(betti_two, shifts, strict=True)
        )
        if any(value < 0 for value in betti_three):
            continue
        if any(betti_three):
            passes = relay_injection_passes(
                betti_three,
                betti_two,
                tails,
            )
        else:
            passes = relay_injection_passes(
                betti_two,
                arrows[simple],
                tails,
            )
        if passes:
            return True, box_size, tested
    return False, box_size, tested


def exhaustive_pair_relay_side(cartan: Matrix, arrows: Matrix):
    euler = inverse_transpose_det_minus_one(cartan)
    upper_rows = omega_two(cartan, arrows)
    lower_rows = []
    shift_rows = []
    for simple in VERTICES:
        shifts = tuple(
            int(simple == vertex)
            - arrows[simple][vertex]
            - euler[simple][vertex]
            for vertex in VERTICES
        )
        shift_rows.append(shifts)
        lower_rows.append(tuple(max(0, -shift) for shift in shifts))
    radical_one = tuple(
        tuple(
            cartan[target][source] - int(target == source)
            for source in VERTICES
        )
        for target in VERTICES
    )
    tails = (cartan, radical_one, higher_radical(cartan, arrows))
    rows = []
    for simple in VERTICES:
        feasible, box_size, tested = exhaustive_simple_relay(
            arrows=arrows,
            simple=simple,
            lower=lower_rows[simple],
            upper=upper_rows[simple],
            shifts=shift_rows[simple],
            tails=tails,
        )
        rows.append(
            {
                "simple": simple,
                "feasible": feasible,
                "box_size": box_size,
                "tested": tested,
            }
        )
    return all(row["feasible"] for row in rows), rows


def exhaustive_profile_relay_side(
    cartan: Matrix,
    arrows: Matrix,
    layers: Layers,
):
    status, lower_rows, upper_rows, shift_rows = independent_side_screen(
        cartan,
        arrows,
        layers,
    )
    if status != "not_excluded":
        return False, []
    tails = radical_tails(cartan, layers)
    rows = []
    for simple in VERTICES:
        feasible, box_size, tested = exhaustive_simple_relay(
            arrows=arrows,
            simple=simple,
            lower=lower_rows[simple],
            upper=upper_rows[simple],
            shifts=shift_rows[simple],
            tails=tails,
        )
        rows.append(
            {
                "simple": simple,
                "feasible": feasible,
                "box_size": box_size,
                "tested": tested,
            }
        )
    return all(row["feasible"] for row in rows), rows


def validate_pair(pair: Pair) -> None:
    cartan, arrows = pair
    if sum(map(sum, cartan)) != 26:
        raise AssertionError("surviving Cartan has wrong dimension")
    if determinant(cartan) != -1:
        raise AssertionError("surviving Cartan has wrong determinant")
    if any(cartan[index][index] < 1 for index in VERTICES):
        raise AssertionError("surviving Cartan has invalid diagonal")
    if any(arrows[index][index] for index in VERTICES):
        raise AssertionError("surviving arrow matrix has a loop")
    if any(
        arrows[source][target] > cartan[target][source]
        for source in VERTICES
        for target in VERTICES
    ):
        raise AssertionError("arrow capacity exceeds Cartan entry")
    if not strongly_connected(arrows):
        raise AssertionError("surviving arrow matrix is not strongly connected")
    if any(
        value < 0
        for matrix in (
            omega_two(cartan, arrows),
            omega_two(transpose(cartan), transpose(arrows)),
        )
        for row in matrix
        for value in row
    ):
        raise AssertionError("surviving pair has a negative second syzygy")
    if not has_cube_capacity(cartan, arrows):
        raise AssertionError("surviving pair has no radical-cube capacity")
    if canonical(cartan, arrows)[:2] != pair:
        raise AssertionError("surviving pair is not canonical")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pilot", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    started = time.perf_counter()
    pilot = json.loads(args.pilot.read_text())
    pairs = tuple(
        freeze(pair) for pair in pilot["pair_relay_survivors"]
    )
    if len(pairs) != 46 or len(set(pairs)) != 46:
        raise AssertionError("pilot pair survivor list is not 46 unique pairs")
    if tuple(sorted(pairs)) != pairs:
        raise AssertionError("pilot pair survivor list is not sorted")

    expected_pair_census = pilot["pair_census"]
    if math.comb(31, 8) != expected_pair_census["cartan_compositions"]:
        raise AssertionError("Cartan weak-composition count is wrong")
    pair_orbit_distribution = {
        int(size): count
        for size, count in expected_pair_census[
            "pair_orbit_size_distribution"
        ].items()
    }
    if (
        sum(
            size * count
            for size, count in pair_orbit_distribution.items()
        )
        != expected_pair_census["j3_capacity_labeled_pairs"]
    ):
        raise AssertionError("pair-orbit checksum fails")
    if sum(pilot["pair_relay_status_counts"].values()) != expected_pair_census[
        "pair_orbits"
    ]:
        raise AssertionError("pair-relay partition is incomplete")

    pair_exhaustive_boxes = 0
    pair_exhaustive_tested = 0
    survivor_pair_orbits = collections.Counter()
    for pair in pairs:
        validate_pair(pair)
        survivor_pair_orbits[orbit_size(*pair)] += 1
        maintained = gldim_three_pair_relay_profile_screen(*pair)
        if maintained.status != "not_excluded" or not maintained.not_excluded:
            raise AssertionError("recorded pair no longer survives maintained relay")
        for side_pair in (
            pair,
            (transpose(pair[0]), transpose(pair[1])),
        ):
            feasible, rows = exhaustive_pair_relay_side(*side_pair)
            if not feasible:
                raise AssertionError(
                    "recorded pair fails independent exhaustive pair relay"
                )
            pair_exhaustive_boxes += sum(row["box_size"] for row in rows)
            pair_exhaustive_tested += sum(row["tested"] for row in rows)

    independent_statuses = collections.Counter()
    all_profile_orbits: set[Profile] = set()
    independent_survivors: set[Profile] = set()
    fixed_occurrences = 0
    labeled_checksum = 0
    per_pair_profile_counts = {}
    for pair_index, (cartan, arrows) in enumerate(pairs, start=1):
        independent = tuple(independent_profiles(cartan, arrows))
        maintained = necessary_radical_layer_profiles(cartan, arrows)
        if set(independent) != set(maintained):
            raise AssertionError(
                f"profile enumerators disagree at pair {pair_index}"
            )
        per_pair_profile_counts[str(pair_index)] = len(independent)
        fixed_occurrences += len(independent)
        labeled_checksum += len(independent) * orbit_size(cartan, arrows)
        for layers in independent:
            key = canonical(cartan, arrows, layers)
            all_profile_orbits.add(key)
            independent_status = independent_profile_screen(
                cartan,
                arrows,
                layers,
            )
            maintained_status = gldim_three_profile_screen(
                cartan,
                arrows,
                layers,
            ).status
            if independent_status != maintained_status:
                raise AssertionError(
                    "independent and maintained profile screens disagree"
                )
            independent_statuses[independent_status] += 1
            if independent_status == "not_excluded":
                independent_survivors.add(key)

    profile_census = pilot["profile_census"]
    if fixed_occurrences != profile_census["fixed_pair_profile_occurrences"]:
        raise AssertionError("fixed-pair profile occurrence count differs")
    if (
        dict(sorted(independent_statuses.items()))
        != profile_census["fixed_pair_status_counts"]
    ):
        raise AssertionError("profile-screen status partition differs")
    if labeled_checksum != profile_census["labeled_profile_checksum"]:
        raise AssertionError("labeled-profile checksum differs")
    if len(all_profile_orbits) != profile_census["profile_orbits"]:
        raise AssertionError("profile-orbit count differs")
    profile_orbit_distribution = collections.Counter(
        orbit_size(*profile) for profile in all_profile_orbits
    )
    if (
        {
            str(size): count
            for size, count in sorted(profile_orbit_distribution.items())
        }
        != profile_census["profile_orbit_size_distribution"]
    ):
        raise AssertionError("profile-orbit distribution differs")
    if (
        sum(
            size * count
            for size, count in profile_orbit_distribution.items()
        )
        != labeled_checksum
    ):
        raise AssertionError("independent profile-orbit checksum fails")
    if len(independent_survivors) != profile_census[
        "survivor_profile_orbits"
    ]:
        raise AssertionError("survivor-profile orbit count differs")
    if (
        len(
            {
                (cartan, arrows)
                for cartan, arrows, _layers in independent_survivors
            }
        )
        != profile_census["survivor_pair_orbits"]
    ):
        raise AssertionError("survivor-pair orbit count differs")

    terminal_statuses = collections.Counter()
    independent_terminal_survivors = []
    terminal_box_total = 0
    terminal_tested_total = 0
    exhaustive_failure_sides = collections.Counter()
    for profile in sorted(independent_survivors):
        maintained = gldim_three_terminal_relay_profile_screen(*profile)
        terminal_statuses[maintained.status] += 1

        cartan, arrows, layers = profile
        left_feasible, left_rows = exhaustive_profile_relay_side(
            cartan,
            arrows,
            layers,
        )
        terminal_box_total += sum(row["box_size"] for row in left_rows)
        terminal_tested_total += sum(row["tested"] for row in left_rows)
        if not left_feasible:
            exhaustive_failure_sides["left"] += 1
            continue
        opposite_profile = (
            transpose(cartan),
            transpose(arrows),
            tuple(transpose(layer) for layer in layers),
        )
        right_feasible, right_rows = exhaustive_profile_relay_side(
            *opposite_profile
        )
        terminal_box_total += sum(row["box_size"] for row in right_rows)
        terminal_tested_total += sum(row["tested"] for row in right_rows)
        if not right_feasible:
            exhaustive_failure_sides["right"] += 1
            continue
        independent_terminal_survivors.append(profile)

    if (
        dict(sorted(terminal_statuses.items()))
        != pilot["profile_relay_status_counts"]
    ):
        raise AssertionError("terminal-relay partition differs")
    if pilot["terminal_relay_survivors"]:
        raise AssertionError("pilot unexpectedly records terminal survivors")
    if independent_terminal_survivors:
        raise AssertionError(
            "independent exhaustive relay found terminal survivors"
        )

    output = {
        "schema": "rank-three-dimension26-gldim3-independent-audit-v1",
        "status": "verified-computationally",
        "source": str(args.pilot),
        "pair_checks": {
            "survivors": len(pairs),
            "all_basic_invariants_pass": True,
            "all_canonical_and_unique": True,
            "survivor_orbit_size_distribution": {
                str(size): count
                for size, count in sorted(survivor_pair_orbits.items())
            },
            "maintained_relay_survivors": len(pairs),
            "independent_exhaustive_relay_survivors": len(pairs),
            "independent_box_total": pair_exhaustive_boxes,
            "independent_candidates_tested_until_witness": (
                pair_exhaustive_tested
            ),
        },
        "profile_checks": {
            "pair_representatives": len(pairs),
            "independent_and_maintained_per_pair_profiles_agree": True,
            "fixed_pair_profile_occurrences": fixed_occurrences,
            "fixed_pair_status_counts": dict(
                sorted(independent_statuses.items())
            ),
            "labeled_profile_checksum": labeled_checksum,
            "profile_orbits": len(all_profile_orbits),
            "profile_orbit_size_distribution": {
                str(size): count
                for size, count in sorted(profile_orbit_distribution.items())
            },
            "survivor_profile_orbits": len(independent_survivors),
            "survivor_pair_orbits": len(
                {
                    (cartan, arrows)
                    for cartan, arrows, _layers in independent_survivors
                }
            ),
        },
        "terminal_relay_checks": {
            "maintained_status_counts": dict(
                sorted(terminal_statuses.items())
            ),
            "independent_exhaustive_failure_sides": dict(
                sorted(exhaustive_failure_sides.items())
            ),
            "independent_full_box_total": terminal_box_total,
            "independent_candidates_tested": terminal_tested_total,
            "independent_terminal_survivors": 0,
        },
        "internal_checksums": {
            "cartan_compositions_via_binomial": math.comb(31, 8),
            "pair_orbit_checksum": sum(
                size * count
                for size, count in pair_orbit_distribution.items()
            ),
            "pair_relay_partition": sum(
                pilot["pair_relay_status_counts"].values()
            ),
            "profile_orbit_checksum": sum(
                size * count
                for size, count in profile_orbit_distribution.items()
            ),
            "profile_screen_partition": sum(independent_statuses.values()),
            "terminal_relay_partition": sum(terminal_statuses.values()),
        },
        "seconds": time.perf_counter() - started,
        "discrepancies": [],
        "safe_to_canonicalize": True,
        "command": (
            "uv run python experiments/cartan-determinant-counterexample/"
            "rank-three-dimension26-gldim3-independent-audit.py "
            f"--pilot {args.pilot} --output {args.output}"
        ),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
