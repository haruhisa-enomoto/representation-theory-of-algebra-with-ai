#!/usr/bin/env python3
"""Top-socle and grading screens on every PBW-flat D20 P1 tail."""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path


ROOT = next(
    candidate
    for candidate in Path(__file__).resolve().parents
    if (candidate / "pyproject.toml").is_file()
)
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    bipartite_words,
    equation_rref,
    gf2_canonical_basis,
    gf2_full_left_factor_space,
    gf2_full_right_factor_space,
    gf2_intersection_basis,
    gf2_span,
    gf2_tensor_subspace,
    positive_integral_weight,
    saorin_guard_sequence,
)


ARROWS = (2, 2)
NAMES = (("a", "b"), ("c", "d"))
HERE = Path(__file__).resolve().parent


def parameter_values(source, assignment):
    return {
        name: (assignment >> index) & 1
        for index, name in enumerate(source["parameter_names"])
    }


def path_bits(start: int, word: str) -> int:
    encoded = tuple(
        NAMES[(start + index) % 2].index(letter)
        for index, letter in enumerate(word)
    )
    return 1 << bipartite_words(ARROWS, start, len(word)).index(encoded)


def relation_records(orbit: int, values):
    records = [
        {
            "start": 0,
            "leading": ("ad",),
            "tails": (
                ("ad4", "acac"),
                ("ad6", "acacac"),
            ),
        },
        {
            "start": 0,
            "leading": ("bc",),
            "tails": (
                ("bc4", "acac"),
                ("bc6", "acacac"),
            ),
        },
        {
            "start": 0,
            "leading": ("bd",),
            "tails": (
                ("bd4", "acac"),
                ("bd6", "acacac"),
            ),
        },
    ]
    common_first = (
        ("r14", "caca"),
        ("r16", "cacaca"),
        ("r18", "cacacaca"),
    )
    common_second = (
        ("r24", "caca"),
        ("r26", "cacaca"),
        ("r28", "cacacaca"),
    )
    if orbit == 1:
        records.extend(
            (
                {"start": 1, "leading": ("da",), "tails": common_first},
                {"start": 1, "leading": ("db",), "tails": common_second},
                {
                    "start": 0,
                    "leading": ("acb",),
                    "tails": (
                        ("r35", "acaca"),
                        ("r37", "acacaca"),
                    ),
                },
            )
        )
    elif orbit == 2:
        records.extend(
            (
                {"start": 1, "leading": ("cb",), "tails": common_first},
                {"start": 1, "leading": ("db",), "tails": common_second},
                {
                    "start": 1,
                    "leading": ("dac",),
                    "tails": (
                        ("r35", "cacac"),
                        ("r37", "cacacac"),
                    ),
                },
            )
        )
    elif orbit == 3:
        records.extend(
            (
                {
                    "start": 1,
                    "leading": ("da", "cb"),
                    "tails": common_first,
                },
                {"start": 1, "leading": ("db",), "tails": common_second},
            )
        )
    elif orbit == 4:
        records.extend(
            (
                {"start": 1, "leading": ("da",), "tails": common_first},
                {"start": 1, "leading": ("cb",), "tails": common_second},
            )
        )
    else:
        raise ValueError("unknown homogeneous orbit")
    records.append(
        {"start": 0, "leading": ("acacacac",), "tails": ()}
    )
    return tuple(records)


def actual_quadratic_kernels(records, values):
    by_start = []
    for start in (0, 1):
        quadratic = [
            row
            for row in records
            if row["start"] == start
            and len(row["leading"][0]) == 2
        ]
        leaders = [
            sum(
                (path_bits(start, word) for word in row["leading"]),
                0,
            )
            for row in quadratic
        ]
        # Target coordinates are degree 4, 6, and 8 quotient lines.
        targets = []
        for row in quadratic:
            target = 0
            for name, word in row["tails"]:
                if values[name]:
                    coordinate = (len(word) - 4) // 2
                    target ^= 1 << coordinate
            targets.append(target)
        actual = []
        for coefficients in range(1 << len(leaders)):
            leading = 0
            target = 0
            for index in range(len(leaders)):
                if coefficients >> index & 1:
                    leading ^= leaders[index]
                    target ^= targets[index]
            if target == 0:
                actual.append(leading)
        by_start.append(gf2_canonical_basis(actual))
    return tuple(by_start)


def top_dimensions(records, values):
    r0, r1 = actual_quadratic_kernels(records, values)
    left0 = gf2_full_left_factor_space(gf2_span(r0), 2, 2)
    right0 = gf2_full_right_factor_space(gf2_span(r0), 2, 2)
    left1 = gf2_full_left_factor_space(gf2_span(r1), 2, 2)
    right1 = gf2_full_right_factor_space(gf2_span(r1), 2, 2)
    tests = (
        gf2_intersection_basis(
            r0, gf2_tensor_subspace((1, 2), left1, 2)
        ),
        gf2_intersection_basis(
            r1, gf2_tensor_subspace((1, 2), left0, 2)
        ),
        gf2_intersection_basis(
            r0, gf2_tensor_subspace(right1, (1, 2), 2)
        ),
        gf2_intersection_basis(
            r1, gf2_tensor_subspace(right0, (1, 2), 2)
        ),
    )
    return tuple(len(value) for value in tests)


def count_vector(word: str):
    return tuple(word.count(name) for name in ("a", "b", "c", "d"))


def grading(records, values):
    support_pattern = []
    for row in records:
        support = [count_vector(word) for word in row["leading"]]
        support.extend(
            count_vector(word)
            for name, word in row["tails"]
            if values[name]
        )
        if len(support) > 1:
            support_pattern.append(tuple(sorted(support)))
    support_pattern = tuple(sorted(support_pattern))
    rref = equation_rref(support_pattern, 4)
    weight = positive_integral_weight(rref, 4)
    guard = None if weight is not None else saorin_guard_sequence(
        support_pattern, 4
    )
    return support_pattern, weight, guard


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pbw", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    source = json.loads(args.pbw.read_text())
    output_rows = []
    totals = Counter()
    for source_row in source["rows"]:
        orbit = int(source_row["orbit"])
        rows = []
        counts = Counter()
        masks = Counter()
        for assignment in source_row["pbw_flat_assignments"]:
            values = parameter_values(source_row, assignment)
            records = relation_records(orbit, values)
            dimensions = top_dimensions(records, values)
            mask = sum(
                (dimension != 0) << index
                for index, dimension in enumerate(dimensions)
            )
            support, weight, guard = grading(records, values)
            if mask:
                category = "top_socle"
            elif weight is not None:
                category = "positive_weight"
            elif guard is not None:
                category = "saorin_guard"
            else:
                category = "residual"
            counts[category] += 1
            totals[category] += 1
            masks[mask] += 1
            rows.append(
                {
                    "assignment": assignment,
                    "parameter_values": values,
                    "top_test_dimensions": list(dimensions),
                    "top_side_mask": mask,
                    "positive_weight": (
                        list(weight) if weight is not None else None
                    ),
                    "guard_length": (
                        len(guard) if guard is not None else None
                    ),
                    "category": category,
                    "support_pattern": [
                        [list(vector) for vector in relation]
                        for relation in support
                    ],
                }
            )
        output_rows.append(
            {
                "orbit": orbit,
                "parameter_names": source_row["parameter_names"],
                "pbw_flat_assignment_count": len(rows),
                "exclusive_category_counts": dict(sorted(counts.items())),
                "top_side_mask_counts": dict(sorted(masks.items())),
                "rows": rows,
            }
        )
    output = {
        "schema": "rank2-d20-p1-gf2-structural-v1",
        "status": "verified-computationally",
        "scope": (
            "all PBW-flat assignments in the four D20 direct-(2,2)-P1 "
            "homogeneous GF(2) arrow-space orbits"
        ),
        "counts": {
            "pbw_flat_assignments": sum(
                row["pbw_flat_assignment_count"]
                for row in output_rows
            ),
            "exclusive_categories": dict(sorted(totals.items())),
        },
        "rows": output_rows,
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(
        json.dumps(
            {
                "counts": output["counts"],
                "orbits": [
                    {
                        "orbit": row["orbit"],
                        "pbw_flat_assignment_count": row[
                            "pbw_flat_assignment_count"
                        ],
                        "exclusive_category_counts": row[
                            "exclusive_category_counts"
                        ],
                    }
                    for row in output_rows
                ],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
