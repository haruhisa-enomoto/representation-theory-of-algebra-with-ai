#!/usr/bin/env python3
"""Small QPA probe for the dimension-19 P5 nongraded normal form."""

from __future__ import annotations

import argparse
import json
import platform
import time
from datetime import datetime
from importlib.metadata import version

import qpa


def path(generators, word):
    answer = generators[word[0]]
    for arrow in word[1:]:
        answer = answer * generators[arrow]
    return answer


def build(field):
    parent = qpa.PathAlgebra(
        field,
        qpa.Quiver(
            ["v0", "v1"],
            [
                ("v0", "v1", "a"),
                ("v0", "v1", "b"),
                ("v1", "v0", "y"),
                ("v1", "v0", "z"),
            ],
        ),
    )
    generators = {name: parent.generator(name) for name in ("a", "b", "y", "z")}

    def p(word):
        return path(generators, word)

    relations = [
        p("bz"),
        p("za") + p("yazb"),
        p("zby"),
        p("yaz") + p("yby"),
        p("yay"),
        p("byby"),
        p("ayby"),
    ]
    return parent.quotient(relations)


def matrix_rows(matrix):
    return [[str(entry) for entry in row] for row in matrix]


def transpose(matrix):
    return [list(row) for row in zip(*matrix, strict=True)]


def module_record(module):
    return {
        "dimension_vector": [int(value) for value in module.dimension_vector],
        "radical_series": [
            [int(value) for value in row] for row in module.radical_series()
        ],
        "socle_series": [
            [int(value) for value in row] for row in module.socle_series()
        ],
        "arrow_matrices": [matrix_rows(matrix) for matrix in module.arrow_matrices],
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--field", choices=("2", "3", "5", "Q"), default="2")
    parser.add_argument("--decompose-omega3", action="store_true")
    parser.add_argument("--common", action="store_true")
    parser.add_argument("--decompose-small", action="store_true")
    args = parser.parse_args()
    started = time.monotonic()
    field_suffix = "q" if args.field == "Q" else f"gf{args.field}"
    field = qpa.Field.rational() if args.field == "Q" else qpa.Field.prime(int(args.field))
    quotient = build(field)
    simple = quotient.simple_modules()[0]
    chain = [simple]
    for _ in range(5):
        chain.append(chain[-1].first_syzygy())
    decompositions = None
    if args.decompose_omega3:
        value = chain[3].decompose_with_inclusions()
        decompositions = {
            "type": type(value).__name__,
            "repr": repr(value),
            "dir": [name for name in dir(value) if not name.startswith("_")],
        }
    common = None
    if args.common:
        value = chain[3].maximal_common_direct_summand(chain[5])
        representatives = []
        for module in value.common_summands:
            if any(module.isomorphic_to(row["module"]) for row in representatives):
                continue
            omega = module.first_syzygy()
            omega2 = omega.first_syzygy()
            omega2_summands = None
            if args.decompose_small:
                omega2_summands = [
                    [int(entry) for entry in inclusion.source.dimension_vector]
                    for inclusion in omega2.decompose_with_inclusions()
                ]
            representatives.append(
                {
                    "module": module,
                    "record": module_record(module),
                    "omega_dimension_vector": [
                        int(entry) for entry in omega.dimension_vector
                    ],
                    "omega2_dimension_vector": [
                        int(entry) for entry in omega2.dimension_vector
                    ],
                    "recurs_at_two": module.is_direct_summand_of(omega2),
                    "omega2_summand_dimensions": omega2_summands,
                }
            )
        common = {
            "type": type(value).__name__,
            "common_summands": [
                module_record(module) for module in value.common_summands
            ],
            "source_remainder": {
                "dimension_vector": [
                    int(entry) for entry in value.source_remainder.dimension_vector
                ]
            },
            "range_remainder": {
                "dimension_vector": [
                    int(entry) for entry in value.range_remainder.dimension_vector
                ]
            },
            "isomorphism_types": [
                {
                    key: entry
                    for key, entry in row.items()
                    if key != "module"
                }
                for row in representatives
            ],
        }
    print(
        json.dumps(
            {
                "run": {
                    "date": datetime.now().astimezone().isoformat(),
                    "command": (
                        "uv run python experiments/"
                        "cartan-determinant-counterexample/"
                        "rank-two-dimension19-2x2-p5-integral-normal-form-"
                        f"python-qpa.py --field {args.field} "
                        "> data/cartan-determinant-counterexample/"
                        "rank-two-dimension19-2x2-p5-integral-normal-form-"
                        f"{field_suffix}-python-qpa.json"
                    ),
                    "python": platform.python_version(),
                    "qpa_package": f"qpa-rust {version('qpa-rust')}",
                    "engine": (
                        "qpa Python binding to the source-faithful Rust port"
                    ),
                },
                "conventions": {
                    "field": f"GF({args.field})" if args.field != "Q" else "Q",
                    "module_side": "right modules",
                    "vertices": ["v0", "v1"],
                    "arrows": ["a:0->1", "b:0->1", "y:1->0", "z:1->0"],
                    "path_product": "left-to-right traversal",
                    "cartan_conversion": (
                        "transpose QPA row-projective matrix to repository "
                        "rows-targets/columns-projective-sources convention"
                    ),
                },
                "field": args.field,
                "dimension": int(quotient.dimension()),
                "loewy_length": int(quotient.loewy_length),
                "is_admissible": bool(quotient.is_admissible),
                "repository_cartan": transpose(
                    qpa.QuiverAlgebra.from_quotient_algebra(
                        quotient
                    ).cartan_matrix()
                ),
                "syzygy_dimensions": [
                    [int(value) for value in module.dimension_vector]
                    for module in chain
                ],
                "omega3_is_summand_omega5": chain[3].is_direct_summand_of(chain[5]),
                "decompositions": decompositions,
                "common": common,
                "omega3": module_record(chain[3]),
                "elapsed_seconds": time.monotonic() - started,
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
