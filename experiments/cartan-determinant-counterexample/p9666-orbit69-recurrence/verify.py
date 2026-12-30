#!/usr/bin/env python3
"""Reproduce the exact P9666 orbit-69 recurrence certificate."""

from __future__ import annotations

import argparse
import importlib.metadata
import json
from pathlib import Path
import platform
import subprocess
import sys
import time

from fixture import (
    ARROWS,
    LAYERS,
    MINIMAL_RELATION_COUNTS,
    MINIMAL_RELATION_LAYERS,
    SIGNATURE,
    slots,
)


ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
OUTPUT_DIR = (
    ROOT / "data/cartan-determinant-counterexample/p9666-orbit69-recurrence"
)
OUTPUT = OUTPUT_DIR / "certificate.json"
TAILS = [0, 1 << 37, 135184, 135184 ^ (1 << 37)]


def _run(path: Path, *arguments: str) -> None:
    subprocess.run(
        [sys.executable, str(path), *arguments],
        cwd=ROOT,
        check=True,
    )


def _read(name: str) -> dict[str, object]:
    return json.loads((OUTPUT_DIR / name).read_text())


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument(
        "--reuse",
        action="store_true",
        help="audit existing phase outputs without recomputing them",
    )
    args = parser.parse_args()
    if args.workers < 1:
        raise ValueError("--workers must be positive")

    started = time.perf_counter()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    if not args.reuse:
        _run(ROOT / "tools/research_preflight.py", "--profile", "qpa", "--json")
        _run(HERE / "stabilizer.py")
        _run(HERE / "degree7_flat_chart.py")
        _run(HERE / "degree89_flatness.py")
        _run(HERE / "gauge_over_transversal.py")
        _run(
            HERE / "coordinate_bank_qpa.py",
            "--workers",
            str(args.workers),
        )

    observed_counts = tuple(
        (len(left), len(right))
        for left, right in MINIMAL_RELATION_LAYERS
    )
    stabilizer = _read("stabilizer.json")
    degree7 = _read("degree7_flat_chart.json")
    degree89 = _read("degree89_flatness.json")
    gauge = _read("gauge_over_transversal.json")
    qpa = _read("coordinate_bank_qpa.json")
    expected_graph = {
        "parameter_coordinates": [0, 1, 2, 3, 4, 5, 9, 16],
        "omitted_coordinate_anf_supports": {
            "6": [],
            "7": [],
            "8": [17, 68],
            "10": [],
            "11": [],
            "12": [],
            "13": [],
            "14": [33, 66],
            "15": [40, 130],
        },
        "maximal_anf_degree": 2,
    }
    if (
        observed_counts != MINIMAL_RELATION_COUNTS
        or len(slots()) != 40
        or stabilizer["schema"]
        != "p9666-orbit69-homogeneous-stabilizer-v1"
        or stabilizer["stabilizer_order"] != 2
        or stabilizer["raw_weight"] != 60480
        or stabilizer["stabilizer_generators"]
        != [[[1, 2], [3, 2, 4, 8]]]
        or stabilizer[
            "all_stabilizer_elements_preserve_coordinate_module"
        ]
        is not True
        or degree7["schema"] != "p9666-orbit69-degree7-flat-chart-v1"
        or degree7["active_parameter_dimension"] != 17
        or degree7["inactive_parameter_dimension"] != 9
        or degree7["rank_distribution"]
        != {"10": 256, "11": 6656, "12": 38656, "13": 85504}
        or degree7["flat_active_graph_chart"] != expected_graph
        or degree7["degree7_flat_tail_prefix_count"] != 1 << 17
        or degree89["schema"] != "p9666-orbit69-degree89-flatness-v1"
        or degree89["parameterization"]["parameter_count"] != 21
        or any(
            core["rank_distribution"] != {"18": 256}
            or core["flat_full_parameter_count"] != 1 << 21
            for core in degree89["cores"]
        )
        or gauge["schema"] != "p9666-orbit69-gauge-over-transversal-v1"
        or gauge["lower_action"]["generator_count"] != 27
        or gauge["lower_action"]["component_count"] != 2
        or gauge["lower_action"]["component_size_distribution"]
        != {"65536": 2}
        or gauge["lower_action"]["representative_states"] != [0, 24]
        or gauge["lower_action"]["representative_tails"] != [0, 135184]
        or gauge["top_action"]["translations"]
        != [0, 0, 0, 4, 8, 4, 0, 1]
        or gauge["top_action"]["translation_rank"] != 3
        or gauge["top_action"]["translation_basis"] != [8, 4, 1]
        or any(
            row["ideal_class_count"] != 16
            or row["all_ideal_classes_singletons"] is not True
            or row["component_count"] != 2
            or row["component_size_distribution"] != {"8": 2}
            for row in gauge["top_action"]["audited_lower_fibers"]
        )
        or gauge["coverage"]["representative_tails"] != TAILS
        or gauge["coverage"]["cell_weights"] != [1 << 19] * 4
        or gauge["coverage"]["covered_flat_tail_count"] != 1 << 21
        or gauge["coverage"]["minimal_full_action_component_count_claimed"]
        is not False
        or qpa["schema"] != "p9666-orbit69-coordinate-bank-qpa-v1"
        or qpa["module_preservation"]["filtered_action_generator_count"]
        != 35
        or qpa["module_preservation"][
            "all_three_coordinate_modules_preserved"
        ]
        is not True
        or [row["tail"] for row in qpa["representatives"]] != TAILS
        or qpa["omega2_closed_tail_count"] != 4
        or qpa["omega3_closed_tail_count"] != 0
        or qpa["uncovered_tail_count"] != 0
        or qpa["whole_flat_family_closed"] is not True
    ):
        raise RuntimeError("an orbit-69 scratch certificate changed")

    expected_by_line = {
        "x0": {
            "cover1_source_dimension": [17, 19],
            "omega2_dimension": [10, 11],
            "hom_dimensions": [2, 2],
            "ranks": {
                "rank_forward": 8,
                "rank_backward": 9,
                "rank_block": 18,
                "pairing_rank": 1,
            },
        },
        "x1": {
            "cover1_source_dimension": [17, 19],
            "omega2_dimension": [10, 11],
            "hom_dimensions": [2, 2],
            "ranks": {
                "rank_forward": 8,
                "rank_backward": 9,
                "rank_block": 18,
                "pairing_rank": 1,
            },
        },
        "x0+x1": {
            "cover1_source_dimension": [9, 10],
            "omega2_dimension": [2, 2],
            "hom_dimensions": [1, 1],
            "ranks": {
                "rank_forward": 1,
                "rank_backward": 1,
                "rank_block": 3,
                "pairing_rank": 1,
            },
        },
    }
    for representative in qpa["representatives"]:
        if (
            representative["quotient_dimension"] != 36
            or representative["first_closure_depth"] != 2
            or set(representative["omega2_recurrent_coordinate_lines"])
            != set(expected_by_line)
            or representative["omega3_tested"] is not False
            or representative["omega3_coordinate_rows"] != []
        ):
            raise RuntimeError(
                f"tail {representative['tail']} changed closure status"
            )
        for row in representative["omega2_coordinate_rows"]:
            expected = expected_by_line[row["coordinate_line"]]
            test = row["omega2_test"]
            if (
                row["module_dimension"] != [1, 1]
                or row["cover0_source_dimension"] != [8, 9]
                or row["omega1_dimension"] != [7, 8]
                or row["cover1_source_dimension"]
                != expected["cover1_source_dimension"]
                or row["omega2_dimension"] != expected["omega2_dimension"]
                or test["endomorphism_dimension"] != 1
                or test["hom_dimensions"] != expected["hom_dimensions"]
                or test["composition_pairing_rank"] != 1
                or test["direct_summand"] is not True
                or test["coordinate_rank_formula"] != expected["ranks"]
            ):
                raise RuntimeError(
                    f"tail {representative['tail']} line "
                    f"{row['coordinate_line']} changed QPA data"
                )

    output = {
        "schema": "p9666-orbit69-recurrence-certificate-v1",
        "status": "verified-computationally",
        "execution_mode": "reuse" if args.reuse else "full",
        "scope": {
            "field": "GF(2)",
            "profile": "D36-S042-(2,4)-P9666",
            "homogeneous_orbit": (
                "the exact runner-registry signature "
                "P9666_ORBIT69_HOMOGENEOUS_SIGNATURE (census orbit 69)"
            ),
            "homogeneous_signature": [
                [list(left), list(right)] for left, right in SIGNATURE
            ],
            "cartan": [[8, 9], [9, 10]],
            "arrows": list(ARROWS),
            "layers": [list(layer) for layer in LAYERS],
            "raw_tail_assignments": 1 << 40,
            "module_side": "right",
            "path_multiplication": "left-to-right",
        },
        "coordinate_modules": {
            "dimension_vector": [1, 1],
            "lines": {
                "x0": [1, 0],
                "x1": [0, 1],
                "x0+x1": [1, 1],
            },
            "y_arrow_scalars": [0, 0, 0, 0],
            "endomorphism_ring": "GF(2)",
        },
        "checks": {
            "minimal_relation_counts": [
                list(row) for row in observed_counts
            ],
            "tail_slot_count": len(slots()),
            "raw_tail_count": 1 << 40,
            "rejected_nonflat_tail_count": (1 << 40) - (1 << 21),
            "homogeneous_stabilizer_order": 2,
            "degree7_flat_prefix_count": 1 << 17,
            "flat_tail_count": 1 << 21,
            "lower_action_generator_count": 27,
            "lower_action_component_count": 2,
            "lower_action_component_size": 1 << 16,
            "top_translation_rank": 3,
            "top_residual_class_count": 2,
            "over_transversal_representative_count": 4,
            "over_transversal_tails": TAILS,
            "over_transversal_cell_weight": 1 << 19,
            "filtered_action_generator_count": 35,
            "all_three_coordinate_modules_preserved": True,
            "all_three_modules_recur_at_Omega2_on_every_representative": True,
            "Omega3_representative_count": 0,
            "phase_seconds": {
                "degree7_flat_chart": degree7["seconds"],
                "degree89_flatness": degree89["seconds"],
                "gauge_over_transversal": gauge["seconds"],
                "coordinate_bank_qpa": qpa["seconds"],
            },
        },
        "coverage_caution": (
            "The four QPA points form an exact over-transversal. They are "
            "not asserted to be four distinct full filtered-action orbits."
        ),
        "conclusion": (
            "Every raw orbit-69 tail is nonflat or defines a dimension-36 "
            "algebra on which each of M_x0, M_x1, and M_x0+x1 is a direct "
            "summand of its second syzygy; the flat family is recurrence-"
            "closed."
        ),
        "seconds": time.perf_counter() - started,
        "software": {
            "python": platform.python_version(),
            "library_boundary": "lib.cartan_rank_two and qpa Python APIs",
            "qpa": qpa["software"],
            "qpa_package": (
                f"qpa-rust {importlib.metadata.version('qpa-rust')}"
            ),
        },
        "command": (
            "PYTHONPATH=. uv run python "
            "experiments/cartan-determinant-counterexample/"
            "p9666-orbit69-recurrence/verify.py "
            f"--workers {args.workers}"
            + (" --reuse" if args.reuse else "")
        ),
    }
    OUTPUT.write_text(json.dumps(output, indent=2, sort_keys=True) + "\n")
    print(json.dumps(output, sort_keys=True))


if __name__ == "__main__":
    main()
