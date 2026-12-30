#!/usr/bin/env python3
"""Sanity-check the three P1 normal families with Python QPA."""

from __future__ import annotations

import argparse
import itertools
import json
from importlib.metadata import version
from pathlib import Path

import qpa


def scaled(field, coefficient: int, element):
    return element.scale_left(field.element(coefficient, 1))


def build_quotient(field, homogeneous_type: int, nu: int, tau: int):
    parent = qpa.PathAlgebra(
        field,
        qpa.Quiver(
            ["v0", "v1"],
            [
                ("v0", "v1", "a"),
                ("v0", "v1", "b"),
                ("v1", "v0", "c"),
                ("v1", "v0", "d"),
            ],
        ),
    )
    a, b, c, d = (parent.generator(name) for name in "abcd")
    ac = a * c
    ca = c * a
    ac4 = ac * ac * ac * ac
    ca4 = ca * ca * ca * ca
    if homogeneous_type == 1:
        relations = [
            a * d,
            b * c,
            b * d,
            d * a,
            d * b - scaled(field, nu, ca4),
            a * c * b - scaled(field, tau, ac * ac * ac * a),
            ac4,
        ]
    elif homogeneous_type == 2:
        relations = [
            a * d,
            b * c,
            b * d,
            c * b,
            d * b - scaled(field, nu, ca4),
            d * a * c - scaled(field, tau, ca * ca * ca * c),
            ac4,
        ]
    elif homogeneous_type == 4:
        relations = [a * d, b * c, b * d, d * a, c * b, ac4]
    else:
        raise ValueError("homogeneous_type must be 1, 2, or 4")
    return parent.quotient(relations)


def run_case(
    *,
    field,
    field_label: str,
    homogeneous_type: int,
    nu: int,
    tau: int,
) -> dict[str, object]:
    quotient = build_quotient(field, homogeneous_type, nu, tau)
    raw_cartan = qpa.QuiverAlgebra.from_quotient_algebra(
        quotient
    ).cartan_matrix()
    structure = {
        "dimension": int(quotient.dimension()),
        "loewy_length": int(quotient.loewy_length),
        "admissible": bool(quotient.is_admissible),
        "repository_cartan": [
            list(row) for row in zip(*raw_cartan, strict=True)
        ],
    }
    expected = {
        "dimension": 20,
        "loewy_length": 9,
        "admissible": True,
        "repository_cartan": [[4, 5], [5, 6]],
    }
    if structure != expected:
        raise RuntimeError(f"normal-family structure changed: {structure}")

    simple_rows = []
    for simple_index, simple in enumerate(quotient.simple_modules()):
        omega1 = simple.first_syzygy()
        omega2 = omega1.first_syzygy()
        simple_rows.append(
            {
                "simple_index": simple_index,
                "omega1_dimension_vector": list(omega1.dimension_vector),
                "omega2_dimension_vector": list(omega2.dimension_vector),
                "same_simple_splits_from_omega2": bool(
                    simple.is_direct_summand_of(omega2)
                ),
            }
        )
    if not simple_rows[1]["same_simple_splits_from_omega2"]:
        raise RuntimeError("the uniform same-simple P1 split changed")
    return {
        "field": field_label,
        "homogeneous_type": homogeneous_type,
        "normal_parameters": [nu, tau],
        "structure": structure,
        "simples": simple_rows,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    field_specs = (
        ("QQ", qpa.Field.rational(), (-1, 0, 1)),
        ("GF(2)", qpa.Field.prime(2), (0, 1)),
        ("GF(3)", qpa.Field.prime(3), (0, 1, 2)),
    )
    rows = []
    for field_label, field, values in field_specs:
        rows.extend(
            run_case(
                field=field,
                field_label=field_label,
                homogeneous_type=homogeneous_type,
                nu=nu,
                tau=tau,
            )
            for homogeneous_type in (1, 2)
            for nu, tau in itertools.product(values, repeat=2)
        )
        rows.append(
            run_case(
                field=field,
                field_label=field_label,
                homogeneous_type=4,
                nu=0,
                tau=0,
            )
        )

    output = {
        "schema": "rank-two-dimension20-p1-arbitrary-field-qpa-samples-v1",
        "status": "verified-computationally",
        "scope": (
            "47 normal-family samples over QQ, GF(2), and GF(3); "
            "the all-field conclusion is supplied by the integral proof"
        ),
        "software": {
            "engine": "qpa Python bindings",
            "package": "qpa-rust",
            "version": version("qpa-rust"),
        },
        "conventions": {
            "module_side": "right",
            "path_multiplication": "left-to-right",
            "cartan": "repository rows are terminal simples",
        },
        "rows": rows,
        "command": (
            "uv run python experiments/cartan-determinant-counterexample/"
            "rank-two-dimension20-p1-arbitrary-field/qpa_samples.py "
            "--output data/cartan-determinant-counterexample/"
            "rank-two-dimension20-p1-arbitrary-field-qpa-samples.json"
        ),
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(f"verified {len(rows)} P1 normal-family samples")


if __name__ == "__main__":
    main()
