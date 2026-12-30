#!/usr/bin/env python3
"""Certify one homogeneous ordinary-order chart at rank three, dimension 19."""

from __future__ import annotations

import argparse
import collections
import json
import platform
import sys
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_search import (  # noqa: E402
    arrows_from_multiplicities,
    determinant,
    factorial_normal_languages,
    minimal_forbidden_tips,
    normal_words,
    reduced_tail_coordinates,
)


PROFILE = {
    "cartan": (
        (1, 1, 2),
        (2, 1, 2),
        (3, 2, 5),
    ),
    "arrows": (
        (0, 0, 3),
        (0, 0, 1),
        (1, 2, 0),
    ),
    "layers": (
        (
            (0, 0, 1),
            (0, 0, 2),
            (3, 1, 0),
        ),
        (
            (0, 1, 0),
            (2, 0, 0),
            (0, 0, 3),
        ),
        (
            (0, 0, 1),
            (0, 0, 0),
            (0, 1, 0),
        ),
        (
            (0, 0, 0),
            (0, 0, 0),
            (0, 0, 1),
        ),
    ),
}

EXPECTED = {
    "surviving_profile_index": 47,
    "languages": 270,
    "raw_gf2_assignments": 177_723,
    "tail_length_pairs": {
        "2->2": 1_800,
        "3->3": 135,
    },
}


def nested_tuples(value):
    if isinstance(value, list):
        return tuple(nested_tuples(item) for item in value)
    return value


def profile_key(row):
    return {
        key: nested_tuples(row[key])
        for key in ("cartan", "arrows", "layers")
    }


def sorted_counter(counter):
    return {
        str(key): counter[key]
        for key in sorted(counter)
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
        "rank-three-dimension19-arrow7-profile177723-path-grading.json",
    )
    args = parser.parse_args()

    frontier = json.loads(args.frontier.read_text())
    rows = frontier["dimension_nineteen_structural_frontier"][
        "surviving_profiles"
    ]
    matches = [
        (index, row)
        for index, row in enumerate(rows)
        if profile_key(row) == PROFILE
    ]
    if len(matches) != 1:
        raise RuntimeError(f"expected one frontier match, got {len(matches)}")
    profile_index, _ = matches[0]
    if profile_index != EXPECTED["surviving_profile_index"]:
        raise RuntimeError(
            f"frontier profile index changed: {profile_index}"
        )
    if determinant(PROFILE["cartan"]) != -1:
        raise RuntimeError("profile Cartan determinant is not -1")

    arrows = arrows_from_multiplicities(PROFILE["arrows"])
    languages = factorial_normal_languages(arrows, PROFILE["layers"])
    coordinate_counts = collections.Counter()
    tip_counts = collections.Counter()
    length_pairs = collections.Counter()
    language_rows = []
    raw_assignments = 0

    for index, language in enumerate(languages):
        normal = normal_words(len(arrows), language)
        tips = minimal_forbidden_tips(arrows, normal)
        coordinates = reduced_tail_coordinates(arrows, normal, tips)
        coordinate_counts[len(coordinates)] += 1
        tip_counts[len(tips)] += 1
        raw_assignments += 1 << len(coordinates)

        row_length_pairs = collections.Counter(
            (len(tip), len(tail))
            for tip, tail in coordinates
        )
        length_pairs.update(row_length_pairs)
        language_rows.append(
            {
                "language_index": index,
                "tip_count": len(tips),
                "tail_coordinate_count": len(coordinates),
                "tip_tail_length_pairs": {
                    f"{tip_length}->{tail_length}": count
                    for (tip_length, tail_length), count in sorted(
                        row_length_pairs.items()
                    )
                },
            }
        )

    encoded_length_pairs = {
        f"{tip_length}->{tail_length}": count
        for (tip_length, tail_length), count in sorted(length_pairs.items())
    }
    all_coordinates_homogeneous = all(
        tip_length == tail_length
        for tip_length, tail_length in length_pairs
    )

    if len(languages) != EXPECTED["languages"]:
        raise RuntimeError("factorial-language count changed")
    if raw_assignments != EXPECTED["raw_gf2_assignments"]:
        raise RuntimeError("raw GF(2) assignment count changed")
    if encoded_length_pairs != EXPECTED["tail_length_pairs"]:
        raise RuntimeError("tip-tail length-pair distribution changed")
    if not all_coordinates_homogeneous:
        raise RuntimeError("an inhomogeneous reduced-tail coordinate exists")

    output = {
        "schema": "cartan-rank-three-path-grading-profile-v1",
        "run": {
            "timestamp": datetime.now().astimezone().isoformat(timespec="seconds"),
            "python": platform.python_version(),
            "program": str(Path(__file__).relative_to(ROOT)),
            "command": (
                "uv run python "
                "experiments/cartan-determinant-counterexample/"
                "rank-three-dimension19-arrow7-profile177723-path-grading.py "
                "--frontier data/cartan-determinant-counterexample/"
                "rank-three-gldim3-frontier-d14-d19.json "
                "--output data/cartan-determinant-counterexample/"
                "rank-three-dimension19-arrow7-profile177723-path-grading.json"
            ),
        },
        "scope": {
            "field": "arbitrary",
            "dimension": 19,
            "simple_modules": 3,
            "surviving_profile_index": profile_index,
            "fixed_labeled_arrow_order": True,
            "presentation_chart": (
                "ordinary length-first reduced Groebner bases whose "
                "normal-word degree profile equals the listed layers"
            ),
            "cartan_determinant": -1,
        },
        "conventions": {
            "cartan": "rows are terminal simples; columns are projective sources",
            "arrows": "R[source][target] is the arrow multiplicity",
            "layers": (
                "H_d[target][source] = "
                "dim e_target J^d/J^(d+1)e_source"
            ),
            "monomial_order": "length-left-lex on fixed arrow labels",
        },
        "profile": PROFILE,
        "enumeration": {
            "factorial_normal_languages": len(languages),
            "tip_count_distribution": sorted_counter(tip_counts),
            "tail_coordinate_count_distribution": sorted_counter(
                coordinate_counts
            ),
            "raw_gf2_assignments": raw_assignments,
            "tip_tail_length_pair_distribution": encoded_length_pairs,
            "all_tail_coordinates_path_length_homogeneous": (
                all_coordinates_homogeneous
            ),
            "language_rows": language_rows,
        },
        "conclusion": {
            "every_reduced_basis_in_this_chart_path_length_homogeneous": True,
            "every_admissible_quotient_in_this_chart_path_length_graded": True,
            "finite_global_dimension_possible": False,
            "whole_radical_layer_profile_closed": False,
            "reason": (
                "Every possible reduced tail has the same path length as "
                "its tip in this ordinary-order chart. Thus every admissible "
                "ideal in the chart is path-length homogeneous over every "
                "field. Claim 10 (Wilson) says finite global dimension would "
                "force Cartan determinant 1, contrary to determinant -1. "
                "This does not close the arithmetic radical-layer profile: "
                "a radical-filtered standard basis may have longer tails."
            ),
        },
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["enumeration"], indent=2))


if __name__ == "__main__":
    main()
