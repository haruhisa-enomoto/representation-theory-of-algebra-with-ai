#!/usr/bin/env python3
"""Classify weight and recursive-guard certificates through the c=21 boxes."""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
import string
import sys
import time
from collections import Counter, defaultdict
from functools import lru_cache, reduce
from importlib.metadata import version
from pathlib import Path

import qpa
from sympy import Matrix, ilcm


EXPECTED_CELL_COUNTS = {14: 11, 15: 4, 16: 2, 18: 2, 19: 1, 21: 1}
EXPECTED_TOTALS = {
    14: {
        "ambient_parameter_points": 180224,
        "admissible_points": 169984,
        "admissible_det_minus_one_points": 14584,
        "fixed_tip_admissible_det_minus_one_points": 520,
        "changed_tip_admissible_det_minus_one_points": 14064,
        "ordinary_path_length_homogeneous_det_minus_one_points": 12876,
        "ordinary_path_length_inhomogeneous_det_minus_one_points": 1708,
        "positive_weight_homogeneous_det_minus_one_points": 13630,
        "no_positive_weight_det_minus_one_points": 954,
        "additional_weighted_beyond_path_length_det_minus_one_points": 754,
        "positive_weight_det_minus_one_points": 13630,
        "saorin_guard_only_det_minus_one_points": 343,
        "neither_det_minus_one_points": 611,
    },
    15: {
        "ambient_parameter_points": 131072,
        "admissible_points": 125472,
        "admissible_det_minus_one_points": 26264,
        "fixed_tip_admissible_det_minus_one_points": 168,
        "changed_tip_admissible_det_minus_one_points": 26096,
        "ordinary_path_length_homogeneous_det_minus_one_points": 25028,
        "ordinary_path_length_inhomogeneous_det_minus_one_points": 1236,
        "positive_weight_homogeneous_det_minus_one_points": 25878,
        "no_positive_weight_det_minus_one_points": 386,
        "additional_weighted_beyond_path_length_det_minus_one_points": 850,
        "positive_weight_det_minus_one_points": 25878,
        "saorin_guard_only_det_minus_one_points": 102,
        "neither_det_minus_one_points": 284,
    },
    16: {
        "ambient_parameter_points": 131072,
        "admissible_points": 124928,
        "admissible_det_minus_one_points": 5836,
        "fixed_tip_admissible_det_minus_one_points": 44,
        "changed_tip_admissible_det_minus_one_points": 5792,
        "ordinary_path_length_homogeneous_det_minus_one_points": 5609,
        "ordinary_path_length_inhomogeneous_det_minus_one_points": 227,
        "positive_weight_homogeneous_det_minus_one_points": 5630,
        "no_positive_weight_det_minus_one_points": 206,
        "additional_weighted_beyond_path_length_det_minus_one_points": 21,
        "positive_weight_det_minus_one_points": 5630,
        "saorin_guard_only_det_minus_one_points": 98,
        "neither_det_minus_one_points": 108,
    },
    18: {
        "ambient_parameter_points": 524288,
        "admissible_points": 506944,
        "admissible_det_minus_one_points": 165032,
        "fixed_tip_admissible_det_minus_one_points": 376,
        "changed_tip_admissible_det_minus_one_points": 164656,
        "ordinary_path_length_homogeneous_det_minus_one_points": 157536,
        "ordinary_path_length_inhomogeneous_det_minus_one_points": 7496,
        "positive_weight_homogeneous_det_minus_one_points": 161001,
        "no_positive_weight_det_minus_one_points": 4031,
        "additional_weighted_beyond_path_length_det_minus_one_points": 3465,
        "positive_weight_det_minus_one_points": 161001,
        "saorin_guard_only_det_minus_one_points": 1274,
        "neither_det_minus_one_points": 2757,
    },
    19: {
        "ambient_parameter_points": 524288,
        "admissible_points": 507904,
        "admissible_det_minus_one_points": 40640,
        "fixed_tip_admissible_det_minus_one_points": 40,
        "changed_tip_admissible_det_minus_one_points": 40600,
        "ordinary_path_length_homogeneous_det_minus_one_points": 40434,
        "ordinary_path_length_inhomogeneous_det_minus_one_points": 206,
        "positive_weight_homogeneous_det_minus_one_points": 40453,
        "no_positive_weight_det_minus_one_points": 187,
        "additional_weighted_beyond_path_length_det_minus_one_points": 19,
        "positive_weight_det_minus_one_points": 40453,
        "saorin_guard_only_det_minus_one_points": 89,
        "neither_det_minus_one_points": 98,
    },
    21: {
        "ambient_parameter_points": 2097152,
        "admissible_points": 2064384,
        "admissible_det_minus_one_points": 163372,
        "fixed_tip_admissible_det_minus_one_points": 132,
        "changed_tip_admissible_det_minus_one_points": 163240,
        "ordinary_path_length_homogeneous_det_minus_one_points": 162072,
        "ordinary_path_length_inhomogeneous_det_minus_one_points": 1300,
        "positive_weight_homogeneous_det_minus_one_points": 162266,
        "no_positive_weight_det_minus_one_points": 1106,
        "additional_weighted_beyond_path_length_det_minus_one_points": 194,
        "positive_weight_det_minus_one_points": 162266,
        "saorin_guard_only_det_minus_one_points": 457,
        "neither_det_minus_one_points": 649,
    },
}
EXPECTED_SUPPORT_PATTERN_CATEGORIES = {
    14: {"positive_weight": 237, "saorin_guard_only": 71, "neither": 236},
    15: {"positive_weight": 156, "saorin_guard_only": 14, "neither": 43},
    16: {"positive_weight": 41, "saorin_guard_only": 13, "neither": 24},
    18: {"positive_weight": 254, "saorin_guard_only": 40, "neither": 251},
    19: {"positive_weight": 28, "saorin_guard_only": 10, "neither": 20},
    21: {"positive_weight": 46, "saorin_guard_only": 16, "neither": 92},
}
EXPECTED_SUPPORT_PATTERN_COUNTS = {
    14: 544,
    15: 213,
    16: 78,
    18: 545,
    19: 58,
    21: 154,
}
EXPECTED_MAXIMUM_WEIGHT_COMPONENT = {
    14: 7,
    15: 7,
    16: 7,
    18: 7,
    19: 7,
    21: 7,
}


def determinant(matrix):
    return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]


def path_element(generators, path):
    arrows = path.split("*")
    answer = generators[arrows[0]]
    for arrow in arrows[1:]:
        answer = answer * generators[arrow]
    return answer


def build_quotient(seed, values):
    forward_count = seed["forward_arrow_count"]
    backward_count = seed["backward_arrow_count"]
    names = tuple(string.ascii_lowercase[: forward_count + backward_count])
    arrows = [("v0", "v1", names[index]) for index in range(forward_count)] + [
        ("v1", "v0", names[forward_count + index])
        for index in range(backward_count)
    ]
    parent = qpa.PathAlgebra(
        qpa.Field.prime(2), qpa.Quiver(["v0", "v1"], arrows)
    )
    generators = {name: parent.generator(name) for name in names}
    active_tails = {tip: [] for tip in seed["minimal_tips"]}
    for coefficient, coordinate in zip(
        values, seed["tail_coordinates"], strict=True
    ):
        if coefficient:
            active_tails[coordinate["tip"]].append(coordinate["tail"])
    relations = []
    for tip in seed["minimal_tips"]:
        relation = path_element(generators, tip)
        for tail in active_tails[tip]:
            relation = relation + path_element(generators, tail)
        relations.append(relation)
    return names, parent, parent.quotient(relations)


def reduced_data(parent, quotient):
    reduced = quotient.groebner_basis.completely_reduced_basis()
    relations = reduced.as_list
    return {
        "relations": relations,
        "tips": {
            str(parent.tip_monomial_and_coefficient_of_vector([relation])[1])
            for relation in relations
        },
        "nontips": {str(value) for value in reduced.nontips()},
    }


def arrow_count_vector(path, names):
    word = str(path).split("*")
    assert word and all(arrow in names for arrow in word), (str(path), names)
    return tuple(word.count(name) for name in names)


def relation_support_pattern(relations, names):
    supports = []
    for relation in relations:
        vectors = tuple(
            sorted(arrow_count_vector(path, names) for path, _coefficient in relation.terms)
        )
        if len(vectors) >= 2:
            supports.append(vectors)
    return tuple(sorted(supports))


def equation_rref(support_pattern, arrow_count):
    rows = []
    for support in support_pattern:
        base = support[0]
        for vector in support[1:]:
            difference = tuple(
                vector[index] - base[index] for index in range(arrow_count)
            )
            if any(difference):
                rows.append(difference)
    if not rows:
        return ()
    reduced, _pivots = Matrix(rows).rref()
    return tuple(
        tuple(value for value in reduced.row(index))
        for index in range(reduced.rows)
        if any(reduced.row(index))
    )


@lru_cache(maxsize=None)
def positive_integral_weight(rref, arrow_count):
    coefficient_rows = [list(row) for row in rref]
    right_hand_side = [0] * len(coefficient_rows)
    coefficient_rows.append([1] * arrow_count)
    right_hand_side.append(1)
    coefficient_matrix = Matrix(coefficient_rows)
    augmented = coefficient_matrix.row_join(Matrix(right_hand_side))
    rank = coefficient_matrix.rank()
    if augmented.rank() != rank:
        return None

    independent_rows = coefficient_matrix.T.rref()[1]
    equations = Matrix([coefficient_rows[index] for index in independent_rows])
    constants = Matrix([right_hand_side[index] for index in independent_rows])
    assert equations.rank() == rank
    vertices = set()
    for zero_coordinates in itertools.combinations(
        range(arrow_count), arrow_count - rank
    ):
        rows = [list(equations.row(index)) for index in range(equations.rows)]
        values = list(constants)
        for coordinate in zero_coordinates:
            row = [0] * arrow_count
            row[coordinate] = 1
            rows.append(row)
            values.append(0)
        square = Matrix(rows)
        if square.rank() != arrow_count:
            continue
        solution = tuple(square.inv() * Matrix(values))
        if all(value >= 0 for value in solution):
            vertices.add(solution)
    if not vertices or any(
        all(vertex[index] == 0 for vertex in vertices)
        for index in range(arrow_count)
    ):
        return None

    rationals = [
        sum(vertex[index] for vertex in vertices) for index in range(arrow_count)
    ]
    common_denominator = 1
    for value in rationals:
        common_denominator = ilcm(common_denominator, int(value.q))
    integers = [int(value * common_denominator) for value in rationals]
    divisor = reduce(math.gcd, integers)
    integers = tuple(value // divisor for value in integers)
    assert all(value > 0 for value in integers)
    assert all(
        sum(coefficient * value for coefficient, value in zip(row, integers)) == 0
        for row in rref
    )
    return integers


def projected_rref(rref, columns):
    if not rref:
        return ()
    rows = [tuple(row[index] for index in columns) for row in rref]
    if not any(any(row) for row in rows):
        return ()
    reduced, _pivots = Matrix(rows).rref()
    return tuple(
        tuple(value for value in reduced.row(index))
        for index in range(reduced.rows)
        if any(reduced.row(index))
    )


def saorin_guard_sequence(support_pattern, arrow_count):
    all_generators = tuple(range(arrow_count))
    relation_pairs = tuple(
        pair
        for relation_support in support_pattern
        for pair in itertools.combinations(relation_support, 2)
    )

    @lru_cache(maxsize=None)
    def search(active):
        if not active:
            return ()
        active_set = set(active)
        internal_pairs = tuple(
            pair
            for pair in relation_pairs
            if all(
                all(count == 0 for index, count in enumerate(vector) if index not in active_set)
                for vector in pair
            )
        )
        internal_rref = equation_rref(internal_pairs, arrow_count)
        for size in range(len(active), 0, -1):
            for removed in itertools.combinations(active, size):
                restricted = projected_rref(internal_rref, removed)
                local_weight = positive_integral_weight(restricted, len(removed))
                if local_weight is None:
                    continue
                remaining = tuple(index for index in active if index not in removed)
                tail = search(remaining)
                if tail is None:
                    continue
                weight = [0] * arrow_count
                for index, value in zip(removed, local_weight, strict=True):
                    weight[index] = value
                assert all(
                    sum(coefficient * value for coefficient, value in zip(row, weight))
                    == 0
                    for row in internal_rref
                )
                return (
                    {
                        "active_generators": list(active),
                        "internal_relation_pair_count": len(internal_pairs),
                        "removed_positive_weight_generators": list(removed),
                        "nonnegative_integral_weight": weight,
                    },
                    *tail,
                )
        return None

    return search(all_generators)


def json_rational(value):
    return int(value) if value.q == 1 else f"{value.p}/{value.q}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--coordinate-count", default=14, type=int)
    parser.add_argument("--limit-cells", type=int)
    args = parser.parse_args()

    input_bytes = args.input.read_bytes()
    source = json.loads(input_bytes)
    assert source["schema"] == "cartan-two-point-monomial-seed-frontier-gf2-v1"
    assert source["field"] == "GF(2)"
    assert source["module_side"] == "right"
    seeds = [
        (seed_index, seed)
        for seed_index, seed in enumerate(source["seed_orbits"])
        if seed["coordinate_count"] == args.coordinate_count
    ]
    assert len(seeds) == EXPECTED_CELL_COUNTS[args.coordinate_count]
    full_scope = args.limit_cells is None or args.limit_cells >= len(seeds)
    if args.limit_cells is not None:
        assert args.limit_cells > 0
        seeds = seeds[: args.limit_cells]

    totals = Counter()
    cell_rows = []
    support_cache = {}
    support_counts = defaultdict(Counter)
    started = time.monotonic()

    for cell_index, (seed_index, seed) in enumerate(seeds):
        cell = Counter()
        for values in itertools.product((0, 1), repeat=args.coordinate_count):
            totals["ambient_parameter_points"] += 1
            cell["ambient_parameter_points"] += 1
            names, parent, quotient = build_quotient(seed, values)
            reduced = reduced_data(parent, quotient)
            fixed_tip = reduced["tips"] == set(seed["minimal_tips"]) and reduced[
                "nontips"
            ] == {"v0", "v1", *names, *seed["normal_signature"]}
            admissible = quotient.is_admissible
            if admissible:
                totals["admissible_points"] += 1
                cell["admissible_points"] += 1
            if not admissible:
                continue
            cartan = qpa.QuiverAlgebra.from_quotient_algebra(quotient).cartan_matrix()
            if determinant(cartan) != -1:
                continue

            totals["admissible_det_minus_one_points"] += 1
            cell["admissible_det_minus_one_points"] += 1
            fixed_field = (
                "fixed_tip_admissible_det_minus_one_points"
                if fixed_tip
                else "changed_tip_admissible_det_minus_one_points"
            )
            totals[fixed_field] += 1
            cell[fixed_field] += 1

            support = relation_support_pattern(reduced["relations"], names)
            if support not in support_cache:
                rref = equation_rref(support, len(names))
                weight = positive_integral_weight(rref, len(names))
                guard_sequence = saorin_guard_sequence(support, len(names))
                support_cache[support] = (rref, weight, guard_sequence)
            rref, weight, guard_sequence = support_cache[support]
            ordinary_homogeneous = all(
                sum(vector) == sum(relation_support[0])
                for relation_support in support
                for vector in relation_support[1:]
            )
            ordinary_field = (
                "ordinary_path_length_homogeneous_det_minus_one_points"
                if ordinary_homogeneous
                else "ordinary_path_length_inhomogeneous_det_minus_one_points"
            )
            totals[ordinary_field] += 1
            cell[ordinary_field] += 1
            weighted_field = (
                "positive_weight_homogeneous_det_minus_one_points"
                if weight is not None
                else "no_positive_weight_det_minus_one_points"
            )
            totals[weighted_field] += 1
            cell[weighted_field] += 1
            if weight is not None and not ordinary_homogeneous:
                totals[
                    "additional_weighted_beyond_path_length_det_minus_one_points"
                ] += 1
                cell[
                    "additional_weighted_beyond_path_length_det_minus_one_points"
                ] += 1
            if weight is not None:
                certificate_category = "positive_weight"
            elif guard_sequence is not None:
                certificate_category = "saorin_guard_only"
            else:
                certificate_category = "neither"
            category_field = f"{certificate_category}_det_minus_one_points"
            totals[category_field] += 1
            cell[category_field] += 1
            pattern_counter = support_counts[support]
            pattern_counter["point_count"] += 1
            pattern_counter["fixed_tip_point_count"] += fixed_tip
            pattern_counter["changed_tip_point_count"] += not fixed_tip
            pattern_counter["ordinary_homogeneous_point_count"] += ordinary_homogeneous

        cell_rows.append(
            {
                "cell_index": cell_index + 1,
                "source_seed_orbit_index": seed_index,
                **dict(cell),
            }
        )
        print(json.dumps(cell_rows[-1], sort_keys=True), flush=True)

    if full_scope:
        for field, expected in EXPECTED_TOTALS[args.coordinate_count].items():
            assert totals[field] == expected, (field, totals[field], expected)
    assert totals["positive_weight_homogeneous_det_minus_one_points"] + totals[
        "no_positive_weight_det_minus_one_points"
    ] == totals["admissible_det_minus_one_points"]
    assert totals["ordinary_path_length_homogeneous_det_minus_one_points"] <= totals[
        "positive_weight_homogeneous_det_minus_one_points"
    ]
    assert (
        totals["positive_weight_det_minus_one_points"]
        + totals["saorin_guard_only_det_minus_one_points"]
        + totals["neither_det_minus_one_points"]
        == totals["admissible_det_minus_one_points"]
    )

    pattern_rows = []
    for pattern_index, support in enumerate(sorted(support_counts)):
        rref, weight, guard_sequence = support_cache[support]
        counter = support_counts[support]
        pattern_rows.append(
            {
                "pattern_index": pattern_index,
                "relation_arrow_count_supports": [
                    [list(vector) for vector in relation_support]
                    for relation_support in support
                ],
                "equation_rref": [
                    [json_rational(value) for value in row] for row in rref
                ],
                "positive_integral_weight": list(weight) if weight is not None else None,
                "saorin_guard_sequence": list(guard_sequence)
                if guard_sequence is not None
                else None,
                **dict(counter),
            }
        )
    pattern_categories = Counter()
    stored_weight_components = []
    for pattern in pattern_rows:
        weight = pattern["positive_integral_weight"]
        guard = pattern["saorin_guard_sequence"]
        if weight is not None:
            category = "positive_weight"
            stored_weight_components.extend(weight)
        elif guard is not None:
            category = "saorin_guard_only"
            assert len(guard) == 2
            for step in guard:
                stored_weight_components.extend(step["nonnegative_integral_weight"])
        else:
            category = "neither"
        pattern_categories[category] += 1
    if full_scope:
        assert len(pattern_rows) == EXPECTED_SUPPORT_PATTERN_COUNTS[
            args.coordinate_count
        ]
        assert dict(pattern_categories) == EXPECTED_SUPPORT_PATTERN_CATEGORIES[
            args.coordinate_count
        ]
        assert max(stored_weight_components) == EXPECTED_MAXIMUM_WEIGHT_COMPONENT[
            args.coordinate_count
        ]

    script_path = Path(__file__).resolve()
    command = (
        f"uv run python -u {script_path.relative_to(Path.cwd())} "
        f"--input {args.input} --output {args.output} "
        f"--coordinate-count {args.coordinate_count}"
    )
    if args.limit_cells is not None:
        command += f" --limit-cells {args.limit_cells}"
    result = {
        "schema": (
            "cartan-two-point-original-c"
            f"{args.coordinate_count}-positive-weights-gf2-v1"
        ),
        "status": "verified-computationally",
        "engine": "qpa-rust Python binding",
        "engine_version": version("qpa-rust"),
        "field": "GF(2)",
        "path_product_convention": "left to right",
        "path_order": source["path_order"],
        "criterion": (
            "A completely reduced relation is homogeneous when all of its "
            "nonzero path terms have equal dot product with a strictly positive "
            "integral arrow-weight vector. Feasibility is decided by exact "
            "rational polyhedral calculations. Recursive guards retain every "
            "pairwise Saorin monoid relation whose two words use only the "
            "currently active arrows."
        ),
        "scope": {
            "coordinate_count": args.coordinate_count,
            "selected_cells": len(seeds),
            "full_scope": full_scope,
        },
        "totals": dict(totals),
        "cells": cell_rows,
        "support_pattern_count": len(pattern_rows),
        "support_pattern_categories": dict(pattern_categories),
        "maximum_stored_weight_component": max(stored_weight_components, default=0),
        "support_patterns": pattern_rows,
        "elapsed_seconds": time.monotonic() - started,
        "reproduction": {
            "preflight_command": "uv run python tools/research_preflight.py --profile qpa",
            "command": command,
            "python": sys.version,
            "qpa_rust_python_package": version("qpa-rust"),
            "script_sha256": hashlib.sha256(script_path.read_bytes()).hexdigest(),
            "source_sha256": hashlib.sha256(input_bytes).hexdigest(),
        },
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(
        json.dumps(
            {
                "elapsed_seconds": result["elapsed_seconds"],
                "support_pattern_count": result["support_pattern_count"],
                **result["totals"],
            },
            sort_keys=True,
        ),
        flush=True,
    )


if __name__ == "__main__":
    main()
