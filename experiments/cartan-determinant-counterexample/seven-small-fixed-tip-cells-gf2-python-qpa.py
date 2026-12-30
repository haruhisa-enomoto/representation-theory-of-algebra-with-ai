#!/usr/bin/env python3
"""Close seven small determinant-negative fixed-tip cells over GF(2)."""

from __future__ import annotations

import argparse
import itertools
import json
from dataclasses import dataclass
from importlib.metadata import version
from pathlib import Path

import qpa


@dataclass(frozen=True)
class Cell:
    name: str
    arrows: tuple[tuple[str, str, str], ...]
    tips: tuple[str, ...]
    parameters: tuple[str, ...]
    tails: tuple[tuple[str, tuple[tuple[str, str], ...]], ...]
    expected_fixed_tip_points: int
    expected_admissible_points: int
    expected_dimension: int
    expected_cartan: tuple[tuple[int, int], tuple[int, int]]


CELLS = (
    Cell(
        name="one-by-four-aea",
        arrows=(
            ("v0", "v1", "a"),
            ("v1", "v0", "b"),
            ("v1", "v0", "c"),
            ("v1", "v0", "d"),
            ("v1", "v0", "e"),
        ),
        tips=("ab", "ac", "ba", "ca", "aea", "dad", "dae", "ead"),
        parameters=("epsilon",),
        tails=(("aea", (("epsilon", "ada"),)),),
        expected_fixed_tip_points=2,
        expected_admissible_points=2,
        expected_dimension=13,
        expected_cartan=((3, 2), (5, 3)),
    ),
    Cell(
        name="double-kronecker-bdb",
        arrows=(
            ("v0", "v1", "a"),
            ("v0", "v1", "b"),
            ("v1", "v0", "c"),
            ("v1", "v0", "d"),
        ),
        tips=("ac", "ad", "bc", "ca", "cb", "bdb"),
        parameters=("epsilon",),
        tails=(("bdb", (("epsilon", "bda"),)),),
        expected_fixed_tip_points=2,
        expected_admissible_points=2,
        expected_dimension=12,
        expected_cartan=((2, 3), (3, 4)),
    ),
    Cell(
        name="one-by-three-ada",
        arrows=(
            ("v0", "v1", "a"),
            ("v1", "v0", "b"),
            ("v1", "v0", "c"),
            ("v1", "v0", "d"),
        ),
        tips=("ab", "ba", "ada", "cac", "cad", "daca"),
        parameters=("epsilon", "lambda", "mu"),
        tails=(
            ("ada", (("epsilon", "aca"),)),
            ("daca", (("lambda", "ca"), ("mu", "da"))),
        ),
        expected_fixed_tip_points=2,
        expected_admissible_points=2,
        expected_dimension=13,
        expected_cartan=((3, 2), (5, 3)),
    ),
    Cell(
        name="one-by-two-aca",
        arrows=(
            ("v0", "v1", "a"),
            ("v1", "v0", "b"),
            ("v1", "v0", "c"),
        ),
        tips=("aca", "bab", "abac", "caba"),
        parameters=("epsilon", "lambda", "mu", "nu", "xi"),
        tails=(
            ("aca", (("epsilon", "aba"),)),
            ("abac", (("lambda", "ab"), ("mu", "ac"))),
            ("caba", (("nu", "ba"), ("xi", "ca"))),
        ),
        expected_fixed_tip_points=2,
        expected_admissible_points=2,
        expected_dimension=13,
        expected_cartan=((3, 2), (5, 3)),
    ),
    Cell(
        name="double-kronecker-dbda",
        arrows=(
            ("v0", "v1", "a"),
            ("v0", "v1", "b"),
            ("v1", "v0", "c"),
            ("v1", "v0", "d"),
        ),
        tips=("ac", "ad", "bc", "cb", "bdb", "dbda"),
        parameters=("x", "y", "z"),
        tails=(("dbda", (("x", "ca"), ("y", "da"), ("z", "db"))),),
        expected_fixed_tip_points=2,
        expected_admissible_points=2,
        expected_dimension=12,
        expected_cartan=((2, 3), (3, 4)),
    ),
    Cell(
        name="double-kronecker-two-diamonds",
        arrows=(
            ("v0", "v1", "a"),
            ("v0", "v1", "b"),
            ("v1", "v0", "c"),
            ("v1", "v0", "d"),
        ),
        tips=("ac", "ad", "bc", "cb", "bda", "bdbd", "dbdb"),
        parameters=("alpha", "beta", "gamma", "delta"),
        tails=(
            ("bdbd", (("alpha", "bd"),)),
            (
                "dbdb",
                (("beta", "ca"), ("gamma", "da"), ("delta", "db")),
            ),
        ),
        expected_fixed_tip_points=8,
        expected_admissible_points=4,
        expected_dimension=12,
        expected_cartan=((2, 3), (3, 4)),
    ),
    Cell(
        name="double-kronecker-cbda",
        arrows=(
            ("v0", "v1", "a"),
            ("v0", "v1", "b"),
            ("v1", "v0", "c"),
            ("v1", "v0", "d"),
        ),
        tips=("ac", "ad", "bc", "ca", "bdb", "dbd", "cbda"),
        parameters=("x", "y", "z"),
        tails=(("cbda", (("x", "cb"), ("y", "da"), ("z", "db"))),),
        expected_fixed_tip_points=2,
        expected_admissible_points=2,
        expected_dimension=12,
        expected_cartan=((2, 3), (3, 4)),
    ),
)


def path(generators, word):
    answer = generators[word[0]]
    for letter in word[1:]:
        answer = answer * generators[letter]
    return answer


def build(cell, parameter_values):
    parent = qpa.PathAlgebra(
        qpa.Field.prime(2),
        qpa.Quiver(["v0", "v1"], list(cell.arrows)),
    )
    generators = {name: parent.generator(name) for _, _, name in cell.arrows}
    values = dict(zip(cell.parameters, parameter_values, strict=True))
    tail_table = dict(cell.tails)
    relations = []
    for tip in cell.tips:
        relation = path(generators, tip)
        for parameter, tail in tail_table.get(tip, ()):
            if values[parameter]:
                relation = relation + path(generators, tail)
        relations.append(relation)
    return parent, parent.quotient(relations)


def reduced_signature(parent, quotient):
    reduced = quotient.groebner_basis.completely_reduced_basis()
    relations = reduced.as_list
    tips = {
        str(parent.tip_monomial_and_coefficient_of_vector([relation])[1])
        for relation in relations
    }
    nontips = {str(value) for value in reduced.nontips()}
    return relations, tips, nontips


def determinant(matrix):
    return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]


def recurring_simple_certificates(quotient):
    rows = []
    for simple_index, simple in enumerate(quotient.simple_modules()):
        second_syzygy = simple.nth_syzygy(2)
        if second_syzygy.is_zero or second_syzygy.is_projective:
            continue
        parts = second_syzygy.decompose()
        multiplicity = sum(part.isomorphic_to(simple) for part in parts)
        if not multiplicity:
            continue
        rows.append(
            {
                "simple_index": simple_index,
                "simple_dimension_vector": list(simple.dimension_vector),
                "second_syzygy_dimension_vector": list(second_syzygy.dimension_vector),
                "summand_dimension_vectors": [
                    list(part.dimension_vector) for part in parts
                ],
                "simple_summand_multiplicity": multiplicity,
            }
        )
    return rows


def analyze_cell(cell):
    seed_parent, seed = build(cell, (0,) * len(cell.parameters))
    _, seed_tips, seed_nontips = reduced_signature(seed_parent, seed)
    expected_tips = {"*".join(tip) for tip in cell.tips}
    assert seed_tips == expected_tips

    ambient_rows = []
    selected_rows = []
    for values in itertools.product(range(2), repeat=len(cell.parameters)):
        parent, quotient = build(cell, values)
        reduced_relations, tips, nontips = reduced_signature(parent, quotient)
        fixed_tip = tips == seed_tips and nontips == seed_nontips
        admissible = quotient.is_admissible
        ambient_row = {
            "parameter_values": list(values),
            "fixed_tip": fixed_tip,
            "admissible": admissible,
            "selected": fixed_tip and admissible,
            "reduced_tips": sorted(tips),
            "dimension": (
                None if quotient.dimension() is None else int(quotient.dimension())
            ),
        }
        ambient_rows.append(ambient_row)
        if not ambient_row["selected"]:
            continue

        algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
        cartan = algebra.cartan_matrix()
        assert cartan is not None
        certificates = recurring_simple_certificates(quotient)
        row = {
            "parameter_values": list(values),
            "relations": [str(value) for value in reduced_relations],
            "nontips": sorted(nontips),
            "dimension": int(quotient.dimension()),
            "loewy_length": quotient.loewy_length,
            "cartan_matrix": cartan,
            "cartan_determinant": determinant(cartan),
            "genuinely_inhomogeneous": any(values),
            "recurring_simple_certificates": certificates,
            "certified_infinite_global_dimension": bool(certificates),
        }
        assert row["dimension"] == cell.expected_dimension
        assert row["cartan_matrix"] == [
            list(matrix_row) for matrix_row in cell.expected_cartan
        ]
        assert row["cartan_determinant"] == -1
        assert row["certified_infinite_global_dimension"]
        selected_rows.append(row)

    fixed_tip_points = sum(row["fixed_tip"] for row in ambient_rows)
    assert fixed_tip_points == cell.expected_fixed_tip_points
    assert len(selected_rows) == cell.expected_admissible_points
    return {
        "name": cell.name,
        "quiver_arrows": [list(arrow) for arrow in cell.arrows],
        "monomial_tips": list(cell.tips),
        "parameters": list(cell.parameters),
        "parameterized_tails": [
            {
                "tip": tip,
                "tails": [
                    {"parameter": parameter, "path": tail} for parameter, tail in tails
                ],
            }
            for tip, tails in cell.tails
        ],
        "ambient_parameter_points": len(ambient_rows),
        "fixed_tip_points": fixed_tip_points,
        "admissible_fixed_tip_points": len(selected_rows),
        "genuinely_inhomogeneous_points": sum(
            row["genuinely_inhomogeneous"] for row in selected_rows
        ),
        "certified_infinite_global_dimension_points": sum(
            row["certified_infinite_global_dimension"] for row in selected_rows
        ),
        "unresolved_points": sum(
            not row["certified_infinite_global_dimension"] for row in selected_rows
        ),
        "seed_nontips": sorted(seed_nontips),
        "ambient_rows": ambient_rows,
        "selected_rows": selected_rows,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    cells = [analyze_cell(cell) for cell in CELLS]
    totals = {
        "cells": len(cells),
        "ambient_parameter_points": sum(
            cell["ambient_parameter_points"] for cell in cells
        ),
        "fixed_tip_points": sum(cell["fixed_tip_points"] for cell in cells),
        "admissible_fixed_tip_points": sum(
            cell["admissible_fixed_tip_points"] for cell in cells
        ),
        "genuinely_inhomogeneous_points": sum(
            cell["genuinely_inhomogeneous_points"] for cell in cells
        ),
        "certified_infinite_global_dimension_points": sum(
            cell["certified_infinite_global_dimension_points"] for cell in cells
        ),
        "unresolved_points": sum(cell["unresolved_points"] for cell in cells),
    }
    assert totals == {
        "cells": 7,
        "ambient_parameter_points": 76,
        "fixed_tip_points": 20,
        "admissible_fixed_tip_points": 16,
        "genuinely_inhomogeneous_points": 9,
        "certified_infinite_global_dimension_points": 16,
        "unresolved_points": 0,
    }
    result = {
        "schema": "cartan-seven-small-fixed-tip-cells-gf2-v1",
        "engine": "qpa-rust Python binding",
        "engine_version": version("qpa-rust"),
        "field": "GF(2)",
        "module_side": "right",
        "path_product_convention": "left to right",
        "default_qpa_path_order": "length, then left lexicographic",
        "selection": (
            "seven small determinant-negative monomial seeds with at least "
            "one strictly degree-lowering reduced tail"
        ),
        "totals": totals,
        "cells": cells,
        "reproduction_command": (
            "uv run python experiments/cartan-determinant-counterexample/"
            "seven-small-fixed-tip-cells-gf2-python-qpa.py "
            f"--output {args.output}"
        ),
    }
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(totals, sort_keys=True))


if __name__ == "__main__":
    main()
