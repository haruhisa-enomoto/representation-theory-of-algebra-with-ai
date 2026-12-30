#!/usr/bin/env python3
"""Verify the finite table used to exclude the three-simple dimension-11 frontier."""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path


PURE_SELF_SYZYGIES = {
    1: (("opposite", 2, 2),),
    2: (("algebra", 2, 2), ("opposite", 2, 2)),
    3: (("algebra", 2, 2), ("opposite", 1, 2)),
    4: (("algebra", 2, 2),),
    5: (("algebra", 2, 2), ("opposite", 2, 2)),
    6: (("opposite", 2, 2),),
    7: (("algebra", 2, 2), ("opposite", 2, 2)),
    11: (("algebra", 2, 2), ("opposite", 0, 2)),
    12: (("algebra", 2, 2), ("opposite", 0, 2)),
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def second_syzygy_vectors(cartan, arrows):
    algebra = [
        [
            int(k == i)
            - cartan[k][i]
            + sum(arrows[i][j] * cartan[k][j] for j in range(3))
            for k in range(3)
        ]
        for i in range(3)
    ]
    opposite = [
        [
            int(k == i)
            - cartan[i][k]
            + sum(arrows[j][i] * cartan[j][k] for j in range(3))
            for k in range(3)
        ]
        for i in range(3)
    ]
    return algebra, opposite


def radical_square_corners(cartan, arrows):
    return [
        [cartan[target][source] - int(target == source) - arrows[source][target]
         for source in range(3)]
        for target in range(3)
    ]


def walks(arrows, length):
    partial = [(vertex,) for vertex in range(3)]
    for _ in range(length):
        partial = [
            (*walk, target)
            for walk in partial
            for target in range(3)
            if arrows[walk[-1]][target]
        ]
    return tuple(partial)


def first_forbidden_subpath(walk, radical_square):
    for start in range(len(walk)):
        for end in range(start + 2, len(walk)):
            if radical_square[walk[end]][walk[start]] == 0:
                return {
                    "start_position": start,
                    "end_position": end,
                    "source": walk[start],
                    "target": walk[end],
                    "length": end - start,
                }
    return None


def support_compatible_walks(arrows, radical_square, length):
    return tuple(
        walk
        for walk in walks(arrows, length)
        if first_forbidden_subpath(walk, radical_square) is None
    )


def check_layering(arrows, layers, modulus):
    for source in range(3):
        for target in range(3):
            if arrows[source][target]:
                assert layers[target] == (layers[source] + 1) % modulus


def parallel_path_gap_is(arrows, modulus, layers):
    check_layering(arrows, layers, modulus)
    endpoints_two = {(walk[0], walk[-1]) for walk in walks(arrows, 2)}
    endpoints_later = {
        (walk[0], walk[-1]) for walk in walks(arrows, modulus + 2)
    }
    assert endpoints_two & endpoints_later
    return modulus


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--frontier", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    frontier = json.loads(args.frontier.read_text())
    rows = next(
        stratum["rows"]
        for stratum in frontier["strata"]
        if stratum["dimension"] == 11
    )
    assert len(rows) == 13

    output_rows = []
    for pair_index, row in enumerate(rows):
        cartan = row["cartan"]
        arrows = row["arrow_multiplicities"]
        algebra, opposite = second_syzygy_vectors(cartan, arrows)
        assert algebra == row["left_second_syzygy_dimensions"]
        assert opposite == row["right_second_syzygy_dimensions"]
        pure = []
        for side, vectors in (("algebra", algebra), ("opposite", opposite)):
            for simple, vector in enumerate(vectors):
                if vector[simple] > 0 and sum(vector) == vector[simple]:
                    pure.append((side, simple, vector[simple]))

        radical_square = radical_square_corners(cartan, arrows)
        assert min(map(min, radical_square)) >= 0
        item = {
            "pair_index": pair_index,
            "cartan": cartan,
            "arrow_multiplicities_rows_are_sources": arrows,
            "radical_square_corner_dimensions_rows_are_targets": radical_square,
            "pure_self_second_syzygies": [
                {"side": side, "simple": simple, "multiplicity": multiplicity}
                for side, simple, multiplicity in pure
            ],
        }

        if pair_index in PURE_SELF_SYZYGIES:
            assert tuple(pure) == PURE_SELF_SYZYGIES[pair_index]
            item["obstruction"] = "pure_self_second_syzygy"
        elif pair_index in (0, 9):
            if pair_index == 0:
                modulus, layers, required_power = 2, (0, 0, 1), 4
            else:
                modulus, layers, required_power = 3, (0, 2, 1), 5
            assert parallel_path_gap_is(arrows, modulus, layers) == modulus
            all_walks = walks(arrows, required_power)
            compatible = support_compatible_walks(
                arrows, radical_square, required_power
            )
            assert all_walks and not compatible
            failures = [
                {
                    "walk": list(walk),
                    "first_forbidden_subpath": first_forbidden_subpath(
                        walk, radical_square
                    ),
                }
                for walk in all_walks
            ]
            assert all(row["first_forbidden_subpath"] for row in failures)
            item.update(
                {
                    "obstruction": "required_radical_power_has_no_supported_path",
                    "parallel_path_gap": modulus,
                    "required_nonzero_radical_power": required_power,
                    "walk_failures": failures,
                }
            )
        elif pair_index in (8, 10):
            compatible_cubics = support_compatible_walks(arrows, radical_square, 3)
            compatible_quartics = support_compatible_walks(arrows, radical_square, 4)
            expected_cubic = ((0, 1, 2, 1),) if pair_index == 8 else ((1, 0, 2, 1),)
            assert compatible_cubics == expected_cubic
            assert not compatible_quartics
            source, target = expected_cubic[0][0], expected_cubic[0][-1]
            assert radical_square[target][source] == 1
            parallel_quadratics = tuple(
                walk
                for walk in walks(arrows, 2)
                if (walk[0], walk[-1]) == (source, target)
            )
            if pair_index == 8:
                assert parallel_quadratics == ((0, 2, 1),)
                obstruction = "positive_grading_after_arrow_lift_transvection"
            else:
                assert not parallel_quadratics
                obstruction = "positive_radical_grading_without_transvection"
            item.update(
                {
                    "obstruction": obstruction,
                    "unique_supported_cubic_vertex_walk": list(expected_cubic[0]),
                    "supported_quartic_vertex_walks": [],
                    "quadratic_vertex_walks_in_cubic_corner": [
                        list(walk) for walk in parallel_quadratics
                    ],
                }
            )
        else:
            raise AssertionError(pair_index)
        output_rows.append(item)

    assert {row["obstruction"] for row in output_rows} == {
        "pure_self_second_syzygy",
        "required_radical_power_has_no_supported_path",
        "positive_grading_after_arrow_lift_transvection",
        "positive_radical_grading_without_transvection",
    }
    result = {
        "schema": "cartan-three-simple-dimension11-structural-exclusion-v1",
        "status": "proved/agent",
        "verification": "exact finite-table verification of all 13 pair orbits",
        "scope": {
            "dimension": 11,
            "split_basic_simples": 3,
            "cartan_determinant": -1,
            "pair_orbits": 13,
            "field": "arbitrary",
        },
        "obstruction_counts": {
            "pure_self_second_syzygy": 9,
            "required_radical_power_has_no_supported_path": 2,
            "positive_grading": 2,
        },
        "rows": output_rows,
        "reproduction": {
            "command": (
                f"uv run python {Path(__file__).resolve().relative_to(Path.cwd())} "
                f"--frontier {args.frontier} --output {args.output}"
            ),
            "python": sys.version,
            "script_sha256": sha256(Path(__file__).resolve()),
            "frontier_sha256": sha256(args.frontier),
        },
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result["obstruction_counts"], sort_keys=True))


if __name__ == "__main__":
    main()
