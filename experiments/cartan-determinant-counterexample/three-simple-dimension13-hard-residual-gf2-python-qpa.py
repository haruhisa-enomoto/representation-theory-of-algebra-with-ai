#!/usr/bin/env python3
"""QPA corroboration of the GF(2) coefficient frontier for rows 24/27/48."""

from __future__ import annotations

import argparse
import json
from collections import Counter
from importlib.metadata import version
from pathlib import Path

import qpa


def parse_word(name):
    return tuple(int(part[1:]) for part in name.split("*"))


def path_element(generators, word):
    answer = generators[word[0]]
    for arrow in word[1:]:
        answer = answer * generators[arrow]
    return answer


def determinant(matrix):
    a, b, c = matrix[0]
    d, e, f = matrix[1]
    g, h, i = matrix[2]
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def transpose(matrix):
    return [list(row) for row in zip(*matrix)]


def build_quotient(row, cell, mask):
    specifications = [
        (f"v{arrow['source']}", f"v{arrow['target']}", arrow["name"])
        for arrow in row["arrows"]
    ]
    parent = qpa.PathAlgebra(
        qpa.Field.prime(2),
        qpa.Quiver(["v0", "v1", "v2"], specifications),
    )
    generators = tuple(parent.generator(arrow["name"]) for arrow in row["arrows"])
    tails = {tip: [] for tip in cell["tips"]}
    for index, coordinate in enumerate(cell["coordinates"]):
        if mask & (1 << index):
            tails[coordinate["tip"]].append(coordinate["tail"])
    relations = []
    for tip_name in cell["tips"]:
        relation = path_element(generators, parse_word(tip_name))
        for tail_name in tails[tip_name]:
            relation = relation + path_element(generators, parse_word(tail_name))
        relations.append(relation)
    return parent, parent.quotient(relations)


def reduced_data(parent, quotient):
    reduced = quotient.groebner_basis.completely_reduced_basis()
    relations = reduced.as_list
    return {
        "tips": {
            str(parent.tip_monomial_and_coefficient_of_vector([relation])[1])
            for relation in relations
        },
        "nontips": {str(path) for path in reduced.nontips()},
        "relation_supports": [
            [str(path) for path, _coefficient in relation.terms]
            for relation in relations
        ],
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--census", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    source = json.loads(args.census.read_text())
    results = []
    grand = Counter()
    for row in source:
        if row["pair_index"] == 43:
            continue
        row_counts = Counter(cells=len(row["cells"]))
        residuals = []
        for cell in row["cells"]:
            expected_fixed = set(cell["fixed_tip_gf2_masks"])
            expected_nonweighted = set(cell["not_positive_weight_gf2_masks"])
            expected_tips = set(cell["tips"])
            expected_nontips = {
                "v0",
                "v1",
                "v2",
                *(arrow["name"] for arrow in row["arrows"]),
                *(
                    path
                    for layer in cell["normal_paths_by_length"].values()
                    for path in layer
                ),
            }
            for mask in range(1 << cell["coordinate_count"]):
                row_counts["ambient_points"] += 1
                parent, quotient = build_quotient(row, cell, mask)
                reduced = reduced_data(parent, quotient)
                fixed = (
                    reduced["tips"] == expected_tips
                    and reduced["nontips"] == expected_nontips
                )
                assert fixed == (mask in expected_fixed), (
                    row["pair_index"],
                    cell["cell_index"],
                    mask,
                    fixed,
                )
                if not fixed:
                    row_counts["changed_tip_points"] += 1
                    continue
                row_counts["fixed_tip_points"] += 1
                admissible = bool(quotient.is_admissible)
                if admissible:
                    row_counts["admissible_fixed_tip_points"] += 1
                    assert int(quotient.dimension()) == 13
                    actual_cartan = qpa.QuiverAlgebra.from_quotient_algebra(
                        quotient
                    ).cartan_matrix()
                    assert actual_cartan == transpose(row["cartan"])
                    assert determinant(actual_cartan) == -1
                else:
                    row_counts["nonadmissible_fixed_tip_points"] += 1
                if mask in expected_nonweighted:
                    row_counts["not_positive_weight_fixed_tip_points"] += 1
                    assert not admissible
                    residuals.append(
                        {
                            "cell_index": cell["cell_index"],
                            "mask": mask,
                            "admissible": admissible,
                            "relation_supports": reduced["relation_supports"],
                        }
                    )
                else:
                    row_counts["positive_weight_fixed_tip_points"] += 1
        assert row_counts["ambient_points"] == row["ambient_gf2_points"]
        assert (
            row_counts["fixed_tip_points"]
            == row_counts["positive_weight_fixed_tip_points"]
            + row_counts["not_positive_weight_fixed_tip_points"]
        )
        grand.update(row_counts)
        results.append(
            {
                "pair_index": row["pair_index"],
                "counts": dict(row_counts),
                "nonweighted_fixed_tip_points": residuals,
            }
        )

    output = {
        "schema": "dim13-hard-rows-gf2-qpa-check-v1",
        "engine": f"qpa-rust Python package {version('qpa-rust')}",
        "field": "GF(2)",
        "presentation": "left-to-right path multiplication; arrow rows are sources",
        "module_convention": "QPA right-module Cartan matrix, transposed against repository C",
        "totals": dict(grand),
        "rows": results,
    }
    args.output.write_text(json.dumps(output, indent=2, sort_keys=True) + "\n")
    print(json.dumps(output["totals"], sort_keys=True))


if __name__ == "__main__":
    main()
