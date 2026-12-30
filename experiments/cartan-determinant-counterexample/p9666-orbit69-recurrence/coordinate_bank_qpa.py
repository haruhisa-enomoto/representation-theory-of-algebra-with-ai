"""Test the three binary coordinate modules on the orbit-69 over-transversal."""

from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor
import importlib.metadata
import json
from pathlib import Path
import platform
import time
from typing import Any

from lib.cartan_rank_two.filtered_tail_action import (
    gf2_filtered_arrow_action_generators,
)
from lib.cartan_rank_two.filtered_tail_rank import _reduced_binary_span
from lib.cartan_rank_two.flag_orbits import GF2BipartiteFlagOrbit
from lib.cartan_rank_two.gf2 import gf2_canonical_basis
from lib.cartan_rank_two.qpa import (
    gf2_multi_filtered_bipartite_qpa_quotient,
)

from fixture import (
    ARROWS,
    MINIMAL_RELATION_LAYERS,
    RAW_WEIGHT,
    SIGNATURE,
    STABILIZER_GENERATORS,
    STABILIZER_ORDER,
    slots,
)


ROOT = Path(__file__).resolve().parents[3]
OUTPUT_DIR = (
    ROOT / "data/cartan-determinant-counterexample/p9666-orbit69-recurrence"
)
GAUGE = OUTPUT_DIR / "gauge_over_transversal.json"
OUTPUT = OUTPUT_DIR / "coordinate_bank_qpa.json"
COORDINATE_LINES = (
    ("x0", (1, 0)),
    ("x1", (0, 1)),
    ("x0+x1", (1, 1)),
)


def _bit(value: Any) -> int:
    representative = value.representative
    if representative not in (0, 1):
        raise RuntimeError(f"unexpected GF(2) scalar {value!r}")
    return int(representative)


def _matrices(value: Any) -> list[list[list[int]]]:
    return [
        [[_bit(entry) for entry in row] for row in matrix]
        for matrix in value
    ]


def _gf2_rank(matrix: list[list[int]]) -> int:
    return len(
        gf2_canonical_basis(
            sum(int(entry) << column for column, entry in enumerate(row))
            for row in matrix
        )
    )


def _matmul(
    left: list[list[int]],
    right: list[list[int]],
) -> list[list[int]]:
    if not left:
        return []
    if len(left[0]) != len(right):
        raise ValueError("incompatible binary matrices")
    width = len(right[0]) if right else 0
    return [
        [
            sum(
                left[row][middle] * right[middle][column]
                for middle in range(len(right))
            )
            % 2
            for column in range(width)
        ]
        for row in range(len(left))
    ]


def _add(
    left: list[list[int]],
    right: list[list[int]],
) -> list[list[int]]:
    return [
        [
            left[row][column] ^ right[row][column]
            for column in range(len(left[0]))
        ]
        for row in range(len(left))
    ]


def _coordinate_pairing_ranks(
    target: Any,
    ell: tuple[int, int],
) -> dict[str, int]:
    x0, x1, *ys = _matrices(target.arrow_matrices)
    if ell == (1, 0):
        x_matrix, u_matrix = x0, x1
    elif ell == (0, 1):
        x_matrix, u_matrix = x1, x0
    elif ell == (1, 1):
        x_matrix, u_matrix = x1, _add(x0, x1)
    else:
        raise ValueError("unknown binary coordinate line")
    forward_rows = [
        u_matrix[row]
        + sum((_matmul(x_matrix, y)[row] for y in ys), [])
        for row in range(len(u_matrix))
    ]
    backward_rows = u_matrix + sum(
        (_matmul(y, x_matrix) for y in ys),
        [],
    )
    forward_width = len(forward_rows[0])
    block = (
        [
            forward_rows[row] + x_matrix[row]
            for row in range(len(forward_rows))
        ]
        + [[0] * forward_width + row for row in backward_rows]
    )
    rank_forward = _gf2_rank(forward_rows)
    rank_backward = _gf2_rank(backward_rows)
    rank_block = _gf2_rank(block)
    return {
        "rank_forward": rank_forward,
        "rank_backward": rank_backward,
        "rank_block": rank_block,
        "pairing_rank": rank_block - rank_forward - rank_backward,
    }


def _module(quotient: Any, ell: tuple[int, int]):
    return quotient.module_from_integer_matrices(
        [1, 1],
        [
            ("x0", [[ell[0]]]),
            ("x1", [[ell[1]]]),
            ("y0", [[0]]),
            ("y1", [[0]]),
            ("y2", [[0]]),
            ("y3", [[0]]),
        ],
    )


def _pairing(module: Any, target: Any) -> dict[str, object]:
    forward = module.hom_basis_to(target)
    backward = target.hom_basis_to(module)
    endomorphisms = module.hom_basis_to(module)
    if (
        forward is None
        or backward is None
        or endomorphisms is None
        or len(endomorphisms) != 1
    ):
        raise RuntimeError("QPA rejected a coordinate-module Hom calculation")
    rows = []
    matrix = []
    for inclusion in forward:
        encoded = 0
        row = []
        for index, retraction in enumerate(backward):
            value = int(not inclusion.compose(retraction).is_zero)
            encoded |= value << index
            row.append(value)
        rows.append(encoded)
        matrix.append(row)
    pairing_rank = len(_reduced_binary_span(rows))
    direct_summand = bool(module.is_direct_summand_of(target))
    if direct_summand != (pairing_rank > 0):
        raise RuntimeError(
            "composition pairing and direct-summand test disagree"
        )
    return {
        "endomorphism_dimension": len(endomorphisms),
        "hom_dimensions": [len(forward), len(backward)],
        "composition_pairing": matrix,
        "composition_pairing_rank": pairing_rank,
        "direct_summand": direct_summand,
    }


def _worker(tail: int) -> dict[str, object]:
    started = time.perf_counter()
    quotient = gf2_multi_filtered_bipartite_qpa_quotient(
        MINIMAL_RELATION_LAYERS,
        slots(),
        tail,
        ARROWS,
    )
    rows = []
    omega2_by_label = {}
    modules = {}
    for label, ell in COORDINATE_LINES:
        module = _module(quotient, ell)
        cover0 = module.projective_cover()
        omega1 = cover0.kernel()
        cover1 = omega1.projective_cover()
        omega2 = cover1.kernel()
        test = _pairing(module, omega2)
        ranks = _coordinate_pairing_ranks(omega2, ell)
        if ranks["pairing_rank"] != test["composition_pairing_rank"]:
            raise RuntimeError("QPA and coordinate Omega^2 ranks disagree")
        modules[label] = module
        omega2_by_label[label] = omega2
        rows.append(
            {
                "coordinate_line": label,
                "ell": list(ell),
                "module_dimension": [
                    int(value) for value in module.dimension_vector
                ],
                "cover0_source_dimension": [
                    int(value) for value in cover0.source.dimension_vector
                ],
                "omega1_dimension": [
                    int(value) for value in omega1.dimension_vector
                ],
                "cover1_source_dimension": [
                    int(value) for value in cover1.source.dimension_vector
                ],
                "omega2_dimension": [
                    int(value) for value in omega2.dimension_vector
                ],
                "omega2_test": {
                    **test,
                    "coordinate_rank_formula": ranks,
                },
            }
        )

    omega2_recurrent = [
        row["coordinate_line"]
        for row in rows
        if row["omega2_test"]["direct_summand"]
    ]
    omega3_rows = []
    if not omega2_recurrent:
        for row in rows:
            label = row["coordinate_line"]
            omega2 = omega2_by_label[label]
            cover2 = omega2.projective_cover()
            omega3 = cover2.kernel()
            test = _pairing(modules[label], omega3)
            omega3_rows.append(
                {
                    "coordinate_line": label,
                    "cover2_source_dimension": [
                        int(value) for value in cover2.source.dimension_vector
                    ],
                    "omega3_dimension": [
                        int(value) for value in omega3.dimension_vector
                    ],
                    "omega3_test": test,
                }
            )
    omega3_recurrent = [
        row["coordinate_line"]
        for row in omega3_rows
        if row["omega3_test"]["direct_summand"]
    ]
    return {
        "tail": tail,
        "quotient_dimension": int(quotient.dimension()),
        "omega2_coordinate_rows": rows,
        "omega2_recurrent_coordinate_lines": omega2_recurrent,
        "omega3_tested": not omega2_recurrent,
        "omega3_coordinate_rows": omega3_rows,
        "omega3_recurrent_coordinate_lines": omega3_recurrent,
        "closed": bool(omega2_recurrent or omega3_recurrent),
        "first_closure_depth": (
            2 if omega2_recurrent else (3 if omega3_recurrent else None)
        ),
        "seconds": time.perf_counter() - started,
    }


def _word_value(
    ell: tuple[int, int],
    start: int,
    word: tuple[int, ...],
) -> int:
    if len(word) != 1 or start != 0:
        return 0
    return ell[word[0]]


def _module_preservation() -> dict[str, object]:
    orbit = GF2BipartiteFlagOrbit(
        signature=SIGNATURE,
        raw_weight=RAW_WEIGHT,
        stabilizer_order=STABILIZER_ORDER,
        stabilizer_generators=STABILIZER_GENERATORS,
    )
    generators = gf2_filtered_arrow_action_generators(
        orbit,
        ARROWS,
        max_degree=9,
    )
    rows = []
    for label, ell in COORDINATE_LINES:
        checked = []
        expected = (ell, (0, 0, 0, 0))
        for generator in generators:
            values = tuple(
                tuple(
                    sum(
                        _word_value(ell, start, word)
                        for word in image
                    )
                    % 2
                    for image in generator.arrow_images[start]
                )
                for start in (0, 1)
            )
            if values != expected:
                raise RuntimeError(
                    f"{generator.name} moves coordinate module {label}"
                )
            checked.append(generator.name)
        rows.append(
            {
                "coordinate_line": label,
                "ell": list(ell),
                "generator_count": len(checked),
                "all_generators_preserve_module": True,
                "checked_generators": checked,
            }
        )
    return {
        "filtered_action_generator_count": len(generators),
        "coordinate_modules": rows,
        "all_three_coordinate_modules_preserved": True,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()
    if args.workers < 1:
        raise ValueError("--workers must be positive")
    started = time.perf_counter()
    gauge = json.loads(GAUGE.read_text())
    tails = tuple(gauge["coverage"]["representative_tails"])
    preservation = _module_preservation()
    with ProcessPoolExecutor(max_workers=args.workers) as executor:
        records = list(executor.map(_worker, tails))
    if any(row["quotient_dimension"] != 36 for row in records):
        raise RuntimeError("an over-transversal tail left the P9666 profile")
    uncovered = [row["tail"] for row in records if not row["closed"]]
    output = {
        "schema": "p9666-orbit69-coordinate-bank-qpa-v1",
        "status": "exact-bounded-probe",
        "orbit": 69,
        "field": "GF(2)",
        "module_side": "right",
        "path_multiplication": "left-to-right",
        "scope": {
            "over_transversal_representative_count": len(tails),
            "omega2_coordinate_module_count_per_tail": 3,
            "omega3_policy": (
                "all three self-recurrences only on tails uncovered at "
                "Omega^2"
            ),
        },
        "module_preservation": preservation,
        "representatives": records,
        "omega2_closed_tail_count": sum(
            row["first_closure_depth"] == 2 for row in records
        ),
        "omega3_closed_tail_count": sum(
            row["first_closure_depth"] == 3 for row in records
        ),
        "uncovered_tail_count": len(uncovered),
        "uncovered_tails": uncovered,
        "whole_flat_family_closed": not uncovered,
        "software": {
            "python": platform.python_version(),
            "qpa_boundary": "Python import qpa",
            "qpa_package": (
                f"qpa-rust {importlib.metadata.version('qpa-rust')}"
            ),
            "qpa_preflight_passed_earlier_in_session": True,
        },
        "seconds": time.perf_counter() - started,
    }
    OUTPUT.write_text(json.dumps(output, indent=2) + "\n")
    print(
        json.dumps(
            {
                "representative_count": len(records),
                "by_tail": [
                    {
                        "tail": row["tail"],
                        "omega2": row[
                            "omega2_recurrent_coordinate_lines"
                        ],
                        "omega3": row[
                            "omega3_recurrent_coordinate_lines"
                        ],
                        "closed": row["closed"],
                    }
                    for row in records
                ],
                "whole_flat_family_closed": not uncovered,
                "seconds": output["seconds"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
