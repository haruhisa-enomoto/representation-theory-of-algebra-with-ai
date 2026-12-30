#!/usr/bin/env python3
"""Enumerate the corrected radical-filtered rank-three seven-arrow boxes."""

from __future__ import annotations

import argparse
import collections
import itertools
import json
import platform
import sys
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_search import (  # noqa: E402
    arrows_from_multiplicities,
    factorial_normal_languages,
    gf2_anf_evaluate,
    gf2_radical_filtered_overlap_equations,
    minimal_forbidden_tips,
    normal_words,
    radical_filtered_tail_coordinates,
)


EXPECTED = {
    0: (12, 420, 420),
    46: (0, 0, 0),
    47: (270, 710_892, 382_788),
    52: (64, 77_760, 29_376),
    53: (12, 420, 420),
    54: (144, 19_926, 10_206),
    57: (24, 3_024, 1_728),
    58: (46, 921, 525),
}


def encoded_counter(counter):
    return {
        str(key): counter[key]
        for key in sorted(counter)
    }


def encoded_pair_counter(counter):
    return {
        f"{left}->{right}": value
        for (left, right), value in sorted(counter.items())
    }


def profile_row(source):
    profile_index = source["surviving_profile_index"]
    arrows = arrows_from_multiplicities(source["arrows"])
    layers = tuple(
        tuple(tuple(row) for row in layer)
        for layer in source["layers"]
    )
    maximum_normal_length = len(layers)
    languages = factorial_normal_languages(arrows, layers)
    tip_counts = collections.Counter()
    coordinate_counts = collections.Counter()
    length_pairs = collections.Counter()
    equation_counts = collections.Counter()
    raw_total = 0
    valid_total = 0
    homogeneous_raw_total = 0
    homogeneous_valid_total = 0
    language_rows = []

    for language_index, language in enumerate(languages):
        normal = normal_words(len(arrows), language)
        tips = minimal_forbidden_tips(arrows, normal)
        coordinates = radical_filtered_tail_coordinates(
            arrows,
            normal,
            tips,
        )
        equations = gf2_radical_filtered_overlap_equations(
            tips,
            coordinates,
            maximum_normal_length=maximum_normal_length,
        )
        row_pairs = collections.Counter(
            (len(tip), len(tail))
            for tip, tail in coordinates
        )
        cross_degree_indices = tuple(
            index
            for index, (tip, tail) in enumerate(coordinates)
            if len(tip) != len(tail)
        )
        raw = 1 << len(coordinates)
        homogeneous_raw = 1 << (
            len(coordinates) - len(cross_degree_indices)
        )
        valid = 0
        homogeneous_valid = 0
        for values in itertools.product(
            (0, 1),
            repeat=len(coordinates),
        ):
            is_valid = not any(
                gf2_anf_evaluate(equation, values)
                for equation in equations
            )
            valid += is_valid
            homogeneous_valid += is_valid and not any(
                values[index] for index in cross_degree_indices
            )

        tip_counts[len(tips)] += 1
        coordinate_counts[len(coordinates)] += 1
        length_pairs.update(row_pairs)
        equation_counts[len(equations)] += 1
        raw_total += raw
        valid_total += valid
        homogeneous_raw_total += homogeneous_raw
        homogeneous_valid_total += homogeneous_valid
        language_rows.append(
            {
                "language_index": language_index,
                "tip_count": len(tips),
                "tail_coordinate_count": len(coordinates),
                "tip_tail_length_pair_distribution": encoded_pair_counter(
                    row_pairs
                ),
                "overlap_equation_count": len(equations),
                "raw_gf2_assignments": raw,
                "path_length_homogeneous_raw_assignments": homogeneous_raw,
                "overlap_valid": valid,
                "path_length_homogeneous_overlap_valid": homogeneous_valid,
                "inhomogeneous_overlap_valid": valid - homogeneous_valid,
                "overlap_rejected": raw - valid,
            }
        )

    actual = (len(languages), raw_total, valid_total)
    if actual != EXPECTED[profile_index]:
        raise RuntimeError(
            f"profile {profile_index} totals changed: {actual}"
        )
    all_tails_homogeneous = all(
        tip_length == tail_length
        for tip_length, tail_length in length_pairs
    )
    return {
        "surviving_profile_index": profile_index,
        "cartan": source["cartan"],
        "arrows": source["arrows"],
        "radical_layers": source["layers"],
        "maximum_normal_length": maximum_normal_length,
        "factorial_normal_languages": len(languages),
        "tip_count_distribution": encoded_counter(tip_counts),
        "tail_coordinate_count_distribution": encoded_counter(
            coordinate_counts
        ),
        "tip_tail_length_pair_distribution": encoded_pair_counter(
            length_pairs
        ),
        "overlap_equation_count_distribution": encoded_counter(
            equation_counts
        ),
        "raw_gf2_assignments": raw_total,
        "path_length_homogeneous_raw_assignments": homogeneous_raw_total,
        "overlap_valid": valid_total,
        "path_length_homogeneous_overlap_valid": homogeneous_valid_total,
        "inhomogeneous_overlap_valid": (
            valid_total - homogeneous_valid_total
        ),
        "overlap_rejected": raw_total - valid_total,
        "all_tail_coordinates_path_length_homogeneous": (
            all_tails_homogeneous
        ),
        "language_rows": language_rows,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--frontier",
        type=Path,
        default=ROOT
        / "data/cartan-determinant-counterexample/"
        "rank-three-gldim3-frontier-d14-d19.json",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=ROOT
        / "data/cartan-determinant-counterexample/"
        "rank-three-dimension19-arrow7-radical-filtered-frontier-gf2.json",
    )
    args = parser.parse_args()

    frontier = json.loads(args.frontier.read_text())
    sources = frontier["dimension_nineteen_structural_frontier"][
        "seven_arrow_language_costs"
    ]
    if {row["surviving_profile_index"] for row in sources} != set(EXPECTED):
        raise RuntimeError("the eight seven-arrow frontier profiles changed")
    rows = [
        profile_row(source)
        for source in sorted(
            sources,
            key=lambda row: row["surviving_profile_index"],
        )
    ]
    homogeneous = [
        row["surviving_profile_index"]
        for row in rows
        if row["factorial_normal_languages"]
        and row["all_tail_coordinates_path_length_homogeneous"]
    ]
    if homogeneous != [58]:
        raise RuntimeError(
            f"unexpected homogeneous radical profiles: {homogeneous}"
        )

    output = {
        "schema": "cartan-rank-three-radical-filtered-frontier-v1",
        "run": {
            "timestamp": datetime.now().astimezone().isoformat(timespec="seconds"),
            "python": platform.python_version(),
            "program": str(Path(__file__).relative_to(ROOT)),
            "command": (
                "uv run python "
                "experiments/cartan-determinant-counterexample/"
                "rank-three-dimension19-arrow7-"
                "radical-filtered-frontier-gf2.py "
                "--frontier data/cartan-determinant-counterexample/"
                "rank-three-gldim3-frontier-d14-d19.json "
                "--output data/cartan-determinant-counterexample/"
                "rank-three-dimension19-arrow7-"
                "radical-filtered-frontier-gf2.json"
            ),
        },
        "scope": {
            "field_for_assignment_and_overlap_counts": "GF(2)",
            "homogeneity_test_field": "arbitrary",
            "dimension": 19,
            "simple_modules": 3,
            "total_arrows": 7,
            "cartan_determinant": -1,
        },
        "conventions": {
            "cartan": "rows are terminal simples; columns are projective sources",
            "arrows": "R[source][target] is the arrow multiplicity",
            "radical_layers": (
                "H_d[target][source] = "
                "dim e_target J^d/J^(d+1)e_source"
            ),
            "standard_basis_order": (
                "shortest path length leads; fixed lex within one length"
            ),
            "truncation": (
                "all paths of length L+1 vanish when H_L is the final layer"
            ),
        },
        "profiles": rows,
        "totals": {
            "profiles": len(rows),
            "zero_language_profiles": sum(
                not row["factorial_normal_languages"] for row in rows
            ),
            "nonempty_profiles": sum(
                bool(row["factorial_normal_languages"]) for row in rows
            ),
            "raw_gf2_assignments": sum(
                row["raw_gf2_assignments"] for row in rows
            ),
            "path_length_homogeneous_raw_assignments": sum(
                row["path_length_homogeneous_raw_assignments"]
                for row in rows
            ),
            "overlap_valid": sum(row["overlap_valid"] for row in rows),
            "path_length_homogeneous_overlap_valid": sum(
                row["path_length_homogeneous_overlap_valid"]
                for row in rows
            ),
            "inhomogeneous_overlap_valid": sum(
                row["inhomogeneous_overlap_valid"] for row in rows
            ),
            "overlap_rejected": sum(
                row["overlap_rejected"] for row in rows
            ),
            "path_length_homogeneous_profile_indices": homogeneous,
        },
        "conclusion": {
            "profile_58_closed_over_arbitrary_fields": True,
            "reason": (
                "Every radical-filtered reduced relation in every factorial "
                "language for profile 58 is path-length homogeneous. Wilson "
                "therefore rules out finite global dimension because its "
                "Cartan determinant is -1."
            ),
            "other_nonempty_profiles_closed": False,
        },
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["totals"], indent=2))


if __name__ == "__main__":
    main()
