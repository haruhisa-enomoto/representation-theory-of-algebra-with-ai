#!/usr/bin/env python3
"""Replay the mixed-depth QPA witness on the orbit-55 over-transversal."""

from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor
import importlib.metadata
import json
from pathlib import Path
import platform
import time
from typing import Any

from lib.cartan_rank_two.filtered_tail_rank import _reduced_binary_span
from lib.cartan_rank_two.gf2 import gf2_canonical_basis
from lib.cartan_rank_two.module_cycles import (
    GF2ModuleRecurrenceTemplate,
    replay_gf2_module_recurrence,
)
from lib.cartan_rank_two.qpa import (
    gf2_multi_filtered_bipartite_qpa_quotient,
)

from fixture import ARROWS, MINIMAL_RELATION_LAYERS, slots


ROOT = Path(__file__).resolve().parents[3]
OUTPUT_DIR = (
    ROOT
    / "data/cartan-determinant-counterexample/p9666-orbit55-mixed-recurrence"
)
GAUGE = OUTPUT_DIR / "gauge_over_transversal.json"
OUTPUT = OUTPUT_DIR / "qpa_replay.json"
GOOD_TAILS = (
    0,
    1 << 38,
    24592,
    24592 ^ (1 << 38),
)
BAD_TAILS = (
    67371008,
    67371008 ^ (1 << 38),
    67395600,
    67395600 ^ (1 << 38),
)
EXPECTED_TAILS = GOOD_TAILS + BAD_TAILS
ORDERED_VERTICES = ("v0", "v1")
ORDERED_ARROWS = (
    ("v0", "v1", "x0"),
    ("v0", "v1", "x1"),
    ("v1", "v0", "y0"),
    ("v1", "v0", "y1"),
    ("v1", "v0", "y2"),
    ("v1", "v0", "y3"),
)
MODULE_MATRICES = (
    ((1,),),
    ((0,),),
    ((0,),),
    ((0,),),
    ((0,),),
    ((0,),),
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


def _coordinate_pairing_ranks(target: Any) -> dict[str, int]:
    """Return the fixed `M_x0` rank formula on one target module."""

    x0, x1, *ys = _matrices(target.arrow_matrices)
    forward_rows = [
        x1[row] + sum((_matmul(x0, y)[row] for y in ys), [])
        for row in range(len(x1))
    ]
    backward_rows = x1 + sum((_matmul(y, x0) for y in ys), [])
    forward_width = len(forward_rows[0])
    block = (
        [
            forward_rows[row] + x0[row]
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


def _pairing(module: Any, target: Any) -> dict[str, object]:
    forward = module.hom_basis_to(target)
    backward = target.hom_basis_to(module)
    if forward is None or backward is None:
        raise RuntimeError("QPA rejected an orbit-55 Hom calculation")
    pairing_rows = []
    pairing_matrix = []
    for inclusion in forward:
        encoded = 0
        row = []
        for index, retraction in enumerate(backward):
            value = int(not inclusion.compose(retraction).is_zero)
            encoded |= value << index
            row.append(value)
        pairing_rows.append(encoded)
        pairing_matrix.append(row)
    pairing_rank = len(_reduced_binary_span(pairing_rows))
    direct_summand = bool(module.is_direct_summand_of(target))
    if direct_summand != (pairing_rank > 0):
        raise RuntimeError(
            "composition pairing and direct-summand test disagree"
        )
    return {
        "hom_dimensions": [len(forward), len(backward)],
        "composition_pairing": pairing_matrix,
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
    module = quotient.module_from_integer_matrices(
        [1, 1],
        [
            ("x0", [[1]]),
            ("x1", [[0]]),
            ("y0", [[0]]),
            ("y1", [[0]]),
            ("y2", [[0]]),
            ("y3", [[0]]),
        ],
    )
    endomorphisms = module.hom_basis_to(module)
    if endomorphisms is None or len(endomorphisms) != 1:
        raise RuntimeError("End(M_x0) is no longer GF(2)")

    cover0 = module.projective_cover()
    omega1 = cover0.kernel()
    cover1 = omega1.projective_cover()
    omega2 = cover1.kernel()
    omega2_pairing = _pairing(module, omega2)
    omega2_ranks = _coordinate_pairing_ranks(omega2)
    if (
        omega2_pairing["composition_pairing_rank"]
        != omega2_ranks["pairing_rank"]
    ):
        raise RuntimeError("the QPA and coordinate Omega^2 ranks disagree")

    record: dict[str, object] = {
        "tail": tail,
        "quotient_dimension": int(quotient.dimension()),
        "module_dimension": [
            int(value) for value in module.dimension_vector
        ],
        "endomorphism_dimension": len(endomorphisms),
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
            **omega2_pairing,
            "coordinate_rank_formula": omega2_ranks,
        },
    }
    if tail in GOOD_TAILS:
        record.update(
            {
                "closure_depth": 2,
                "tested_syzygy_depths": [2],
                "recurrence": True,
            }
        )
    elif tail in BAD_TAILS:
        cover2 = omega2.projective_cover()
        omega3 = cover2.kernel()
        omega3_pairing = _pairing(module, omega3)
        record.update(
            {
                "cover2_source_dimension": [
                    int(value) for value in cover2.source.dimension_vector
                ],
                "omega3_dimension": [
                    int(value) for value in omega3.dimension_vector
                ],
                "omega3_test": omega3_pairing,
                "closure_depth": 3,
                "tested_syzygy_depths": [2, 3],
                "recurrence": True,
            }
        )
    else:
        raise RuntimeError(f"unexpected over-transversal tail {tail}")
    template = GF2ModuleRecurrenceTemplate(
        ordered_vertices=ORDERED_VERTICES,
        ordered_arrows=ORDERED_ARROWS,
        dimension_vector=(1, 1),
        arrow_matrices=MODULE_MATRICES,
        recurrence_depth=int(record["closure_depth"]),
    )
    standard_replay = replay_gf2_module_recurrence(
        quotient,
        template,
        fresh_replay=True,
    )
    recurrence = standard_replay.get("recurrence", {})
    if (
        standard_replay["status"] != "cycle_certified"
        or recurrence.get("target_syzygy_depth") != record["closure_depth"]
        or recurrence.get("qpa_direct_summand_test") is not True
        or recurrence.get("qpa_direct_summand_test_replayed") is not True
    ):
        raise RuntimeError("the standard module-recurrence replay failed")
    record["standard_recurrence_replay"] = standard_replay
    record["seconds"] = time.perf_counter() - started
    return record


def _validate_record(record: dict[str, object]) -> None:
    common = {
        "quotient_dimension": 36,
        "module_dimension": [1, 1],
        "endomorphism_dimension": 1,
        "cover0_source_dimension": [8, 9],
        "omega1_dimension": [7, 8],
        "cover1_source_dimension": [17, 19],
        "omega2_dimension": [10, 11],
        "recurrence": True,
    }
    if any(record[key] != value for key, value in common.items()):
        raise RuntimeError(
            f"tail {record['tail']} changed common resolution data"
        )
    omega2 = record["omega2_test"]
    tail = int(record["tail"])
    standard = record["standard_recurrence_replay"]
    expected_depth = 2 if tail in GOOD_TAILS else 3
    expected_trace = [[7, 8], [10, 11]]
    if expected_depth == 3:
        expected_trace.append([15, 17])
    if (
        standard["status"] != "cycle_certified"
        or [
            row["dimension_vector"]
            for row in standard["recurrence"]["syzygy_trace"]
        ]
        != expected_trace
        or standard["recurrence"]["target_syzygy_depth"] != expected_depth
        or standard["recurrence"][
            "qpa_direct_summand_verification_runs"
        ]
        != 2
    ):
        raise RuntimeError(
            f"tail {tail} changed the standard recurrence replay"
        )
    if tail in GOOD_TAILS:
        if (
            record["closure_depth"] != 2
            or record["tested_syzygy_depths"] != [2]
            or omega2["hom_dimensions"] != [3, 3]
            or omega2["composition_pairing_rank"] != 2
            or omega2["direct_summand"] is not True
            or omega2["coordinate_rank_formula"]
            != {
                "rank_forward": 7,
                "rank_backward": 8,
                "rank_block": 17,
                "pairing_rank": 2,
            }
            or "omega3_test" in record
        ):
            raise RuntimeError(
                f"tail {tail} failed the depth-two recurrence replay"
            )
        return

    omega3 = record["omega3_test"]
    if (
        record["closure_depth"] != 3
        or record["tested_syzygy_depths"] != [2, 3]
        or omega2["hom_dimensions"] != [1, 2]
        or omega2["composition_pairing_rank"] != 0
        or omega2["direct_summand"] is not False
        or omega2["coordinate_rank_formula"]
        != {
            "rank_forward": 9,
            "rank_backward": 9,
            "rank_block": 18,
            "pairing_rank": 0,
        }
        or record["cover2_source_dimension"] != [25, 28]
        or record["omega3_dimension"] != [15, 17]
        or omega3["hom_dimensions"] != [3, 4]
        or omega3["composition_pairing_rank"] != 1
        or omega3["direct_summand"] is not True
    ):
        raise RuntimeError(
            f"tail {tail} failed the depth-three recurrence replay"
        )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()
    if args.workers < 1:
        raise ValueError("--workers must be positive")

    started = time.perf_counter()
    gauge = json.loads(GAUGE.read_text())
    tails = tuple(gauge["coverage"]["representative_tails"])
    if tails != EXPECTED_TAILS:
        raise RuntimeError("the gauge over-transversal changed")
    with ProcessPoolExecutor(max_workers=args.workers) as executor:
        records = list(executor.map(_worker, tails))
    for record in records:
        _validate_record(record)

    output = {
        "schema": "p9666-orbit55-qpa-mixed-over-transversal-v1",
        "orbit": 55,
        "field": "GF(2)",
        "module_side": "right",
        "path_multiplication": "left-to-right",
        "representative_count": len(records),
        "representatives": records,
        "closure_depth_distribution": {"2": 4, "3": 4},
        "omega2_pairing_rank_distribution": {"0": 4, "2": 4},
        "omega3_tested_representative_count": 4,
        "omega3_pairing_rank_distribution": {"1": 4},
        "qpa_pairing_distribution": {
            "omega2_hom_3_3_pairing_rank_2": 4,
            "omega3_hom_3_4_pairing_rank_1": 4,
        },
        "zero_final_pairing_count": 0,
        "software": {
            "python": platform.python_version(),
            "qpa_boundary": "Python import qpa",
            "qpa_package": (
                f"qpa-rust {importlib.metadata.version('qpa-rust')}"
            ),
        },
        "seconds": time.perf_counter() - started,
    }
    OUTPUT.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
