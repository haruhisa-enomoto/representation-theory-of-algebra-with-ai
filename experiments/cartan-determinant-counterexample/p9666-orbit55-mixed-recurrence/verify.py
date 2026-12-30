#!/usr/bin/env python3
"""Reproduce the exact P9666 orbit-55 mixed-recurrence certificate."""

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
    ROOT
    / "data/cartan-determinant-counterexample/p9666-orbit55-mixed-recurrence"
)
OUTPUT = OUTPUT_DIR / "certificate.json"
GOOD_TAILS = [
    0,
    1 << 38,
    24592,
    24592 ^ (1 << 38),
]
BAD_TAILS = [
    67371008,
    67371008 ^ (1 << 38),
    67395600,
    67395600 ^ (1 << 38),
]
EXPECTED_TAILS = GOOD_TAILS + BAD_TAILS


def _run(path: Path, *arguments: str) -> None:
    subprocess.run(
        [sys.executable, str(path), *arguments],
        cwd=ROOT,
        check=True,
    )


def _read(name: str) -> dict[str, object]:
    return json.loads((OUTPUT_DIR / name).read_text())


def _check_qpa_row(row: dict[str, object]) -> None:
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
    if any(row[key] != value for key, value in common.items()):
        raise RuntimeError(
            f"tail {row['tail']} changed common QPA resolution data"
        )
    omega2 = row["omega2_test"]
    standard = row["standard_recurrence_replay"]
    expected_depth = 2 if row["tail"] in GOOD_TAILS else 3
    expected_trace = [[7, 8], [10, 11]]
    if expected_depth == 3:
        expected_trace.append([15, 17])
    if (
        standard["status"] != "cycle_certified"
        or [
            trace["dimension_vector"]
            for trace in standard["recurrence"]["syzygy_trace"]
        ]
        != expected_trace
        or standard["recurrence"]["target_syzygy_depth"] != expected_depth
        or standard["recurrence"][
            "qpa_direct_summand_verification_runs"
        ]
        != 2
    ):
        raise RuntimeError(
            f"tail {row['tail']} changed standard recurrence replay"
        )
    if row["tail"] in GOOD_TAILS:
        if (
            row["closure_depth"] != 2
            or row["tested_syzygy_depths"] != [2]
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
            or "omega3_test" in row
        ):
            raise RuntimeError(
                f"tail {row['tail']} changed the depth-two witness"
            )
        return
    omega3 = row["omega3_test"]
    if (
        row["closure_depth"] != 3
        or row["tested_syzygy_depths"] != [2, 3]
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
        or row["cover2_source_dimension"] != [25, 28]
        or row["omega3_dimension"] != [15, 17]
        or omega3["hom_dimensions"] != [3, 4]
        or omega3["composition_pairing_rank"] != 1
        or omega3["direct_summand"] is not True
    ):
        raise RuntimeError(
            f"tail {row['tail']} changed the depth-three witness"
        )


def _check_symbolic_depth(symbolic: dict[str, object]) -> None:
    expected_relation_audit = {
        "relation_multiple_count": 157_271,
        "selected_basis_row_count": 37_412,
        "dependent_row_count": 119_859,
        "nontrivial_dependent_tail_residual_count": 9_218,
        "all_dependent_tail_residuals_reduce_to_zero": True,
    }
    expected_residuals = {
        "C": {
            "unit_pivots": 7,
            "columns": [9, 40],
            "rows": [
                {"row": 0, "entries": {"40": [128]}},
                {"row": 1, "entries": {"9": [128]}},
            ],
        },
        "D": {
            "unit_pivots": 8,
            "columns": [9],
            "rows": [
                {"row": 0, "entries": {"9": [128]}},
                {"row": 1, "entries": {"9": [128]}},
            ],
        },
        "T": {
            "unit_pivots": 17,
            "columns": [9],
            "rows": [{"row": 0, "entries": {"9": [128]}}],
        },
    }
    omega2 = symbolic["omega2"]
    bad = symbolic["bad_stratum"]
    omega3 = bad["omega3"]
    if (
        symbolic["schema"]
        != "p9666-orbit55-symbolic-depth-recurrence-v1"
        or symbolic["field"] != "GF(2)"
        or symbolic["module"] != "M_x0"
        or symbolic["flat_chart"]["parameter_count"] != 22
        or symbolic["flat_chart"]["point_count"] != 1 << 22
        or symbolic["flat_chart"]["invariant"]
        != {
            "parameter": "z7",
            "tail_direction": 67_371_008,
            "tail_slot_indices": [18, 26],
            "zero_stratum_point_count": 1 << 21,
            "one_stratum_point_count": 1 << 21,
        }
        or symbolic["quotient"]["dimension"] != 36
        or symbolic["quotient"]["relation_echelon_audit"]
        != expected_relation_audit
        or symbolic["presentation"]["F_shapes"] != [[17, 8], [19, 9]]
        or symbolic["presentation"]["minimality_audit"]
        != {
            "P0_dimension_vector": [8, 9],
            "module_dimension_vector": [1, 1],
            "P0_to_module_surjective": True,
            "omega1_dimension_vector": [7, 8],
            "presentation_source_dimension_vector": [17, 19],
            "presentation_map_rank_vector": [7, 8],
            "generator_images_annihilate_module": True,
            "source_top_coordinates": {"0": 0, "1": 0},
            "kernel_inside_source_radical": True,
            "is_minimal_projective_presentation": True,
        }
        or omega2["dimension_vector"] != [10, 11]
        or omega2["homogeneous_top"]["top_dimension_vector"] != [4, 1]
        or omega2["stratum_rank_formulas"]
        != {
            "z7=0": {
                "C": 7,
                "D": 8,
                "T": 17,
                "pairing_rank": 2,
            },
            "z7=1": {
                "C": 9,
                "D": 9,
                "T": 18,
                "pairing_rank": 0,
            },
        }
        or any(
            {
                key: omega2["rank_blocks"][name][key]
                for key in ("unit_pivots", "columns", "rows")
            }
            != expected
            for name, expected in expected_residuals.items()
        )
        or bad["condition"] != "z7=1"
        or bad["omega2_top"]["top_dimension_vector"] != [2, 1]
        or bad["omega2_top"]["top_generator_coordinates"]
        != {"0": [0, 1], "1": [0]}
        or bad["cover_dimension_vector"] != [25, 28]
        or bad["cover_map_rank_vector"] != [10, 11]
        or omega3["dimension_vector"] != [15, 17]
        or omega3["rank_formula"]
        != {"C": 12, "D": 13, "T": 26, "pairing_rank": 1}
        or {
            name: omega3["rank_blocks"][name]["unit_pivots"]
            for name in ("C", "D", "T")
        }
        != {"C": 12, "D": 13, "T": 26}
        or any(
            omega3["rank_blocks"][name]["rows"]
            or omega3["rank_blocks"][name]["columns"]
            for name in ("C", "D", "T")
        )
        or bad["filtered_prefix"]["depth3_projective_generator_shifts"]
        != [2, 2, 3]
        or bad["filtered_prefix"]["symbol_exactness_by_vertex"]
        != {
            "0": {
                "d1_symbol_rank": 7,
                "d2_symbol_rank": 8,
                "middle_dimension": 17,
                "symbol_homology_dimension": 2,
            },
            "1": {
                "d1_symbol_rank": 8,
                "d2_symbol_rank": 9,
                "middle_dimension": 19,
                "symbol_homology_dimension": 2,
            },
        }
        or bad["filtered_prefix"]["all_symbol_entries_constant"] is not True
        or bad["filtered_prefix"]["symbol_complex_exact_at_P1"] is not False
        or symbolic["fixed_symbol_obstruction"]
        != {
            "homogeneous_omega2_top_dimension_vector": [4, 1],
            "z7_one_omega2_top_dimension_vector": [2, 1],
            "top_jumps": True,
            "fixed_common_symbol_prefix_applies": False,
            "replacement": (
                "direct Boolean constant-unit depth-three certificate"
            ),
        }
    ):
        raise RuntimeError("the orbit-55 symbolic-depth certificate changed")


def _check_outputs() -> dict[str, object]:
    observed_counts = tuple(
        (len(left), len(right))
        for left, right in MINIMAL_RELATION_LAYERS
    )
    if observed_counts != MINIMAL_RELATION_COUNTS or len(slots()) != 40:
        raise RuntimeError("the exact orbit-55 fixture changed")

    degree7 = _read("degree7_flat_chart.json")
    degree89 = _read("degree89_flatness.json")
    gauge = _read("gauge_over_transversal.json")
    qpa = _read("qpa_replay.json")
    symbolic = _read("symbolic_depth.json")
    _check_symbolic_depth(symbolic)
    expected_graph = {
        "parameter_coordinates": [0, 1, 2, 3, 4, 5, 10, 15],
        "omitted_coordinate_anf_supports": {
            "6": [],
            "7": [],
            "8": [17, 68],
            "9": [],
            "11": [],
            "12": [33, 66],
            "13": [],
            "14": [40, 130],
        },
        "maximal_anf_degree": 2,
    }
    if (
        degree7["schema"] != "p9666-orbit55-degree7-flat-chart-v1"
        or degree7["rank_distribution"]
        != {"10": 256, "11": 4352, "12": 16896, "13": 44032}
        or degree7["degree7_flat_tail_prefix_count"] != 1 << 18
        or degree7["flat_active_graph_chart"] != expected_graph
        or degree89["schema"]
        != "p9666-orbit55-degree89-flatness-v1"
        or any(
            core["flat_full_parameter_count"] != 1 << 22
            for core in degree89["cores"]
        )
        or gauge["schema"]
        != "p9666-orbit55-gauge-over-transversal-v1"
        or gauge["lower_action"]["component_count"] != 4
        or gauge["lower_action"]["component_size_distribution"]
        != {"65536": 4}
        or gauge["lower_action"]["generator_count"] != 28
        or gauge["lower_action"]["representative_states"]
        != [0, 24, 32768, 32792]
        or gauge["lower_action"]["representative_tails"]
        != [0, 24592, 67371008, 67395600]
        or gauge["top_action"]["translations"]
        != [0, 0, 0, 8, 2, 8, 0, 1]
        or gauge["top_action"]["translation_rank"] != 3
        or any(
            row["ideal_class_count"] != 16
            or row["all_ideal_classes_singletons"] is not True
            or row["component_count"] != 2
            or row["component_size_distribution"] != {"8": 2}
            for row in gauge["top_action"]["audited_lower_fibers"]
        )
        or gauge["coverage"]["representative_tails"] != EXPECTED_TAILS
        or gauge["coverage"]["covered_flat_tail_count"] != 1 << 22
        or gauge["coverage"]["minimal_full_action_component_count_claimed"]
        is not False
        or gauge["module_preservation"]["all_generators_preserve_module"]
        is not True
        or gauge["module_preservation"]["filtered_action_generator_count"]
        != 36
        or qpa["schema"]
        != "p9666-orbit55-qpa-mixed-over-transversal-v1"
        or qpa["representative_count"] != 8
        or [row["tail"] for row in qpa["representatives"]]
        != EXPECTED_TAILS
        or qpa["closure_depth_distribution"] != {"2": 4, "3": 4}
        or qpa["omega2_pairing_rank_distribution"]
        != {"0": 4, "2": 4}
        or qpa["omega3_tested_representative_count"] != 4
        or qpa["omega3_pairing_rank_distribution"] != {"1": 4}
        or qpa["qpa_pairing_distribution"]
        != {
            "omega2_hom_3_3_pairing_rank_2": 4,
            "omega3_hom_3_4_pairing_rank_1": 4,
        }
        or qpa["zero_final_pairing_count"] != 0
    ):
        raise RuntimeError("an orbit-55 phase certificate changed")
    for row in qpa["representatives"]:
        _check_qpa_row(row)

    return {
        "minimal_relation_counts": [
            list(row) for row in observed_counts
        ],
        "tail_slot_count": len(slots()),
        "raw_tail_count": 1 << 40,
        "degree7_flat_prefix_count": 1 << 18,
        "flat_tail_count": 1 << 22,
        "rejected_nonflat_tail_count": (1 << 40) - (1 << 22),
        "lower_action_generator_count": 28,
        "lower_action_component_count": 4,
        "lower_action_component_size": 1 << 16,
        "top_translation_rank": 3,
        "top_residual_class_count": 2,
        "over_transversal_representative_count": 8,
        "over_transversal_representative_tails": EXPECTED_TAILS,
        "over_transversal_cell_weight": 1 << 19,
        "filtered_action_generator_count": 36,
        "all_filtered_action_generators_preserve_module": True,
        "closure_depth_distribution": {"2": 4, "3": 4},
        "omega2_pairing_rank_distribution": {"0": 4, "2": 4},
        "omega3_pairing_rank_distribution": {"1": 4},
        "symbolic_flat_chart_point_count": 1 << 22,
        "symbolic_depth_split": {
            "z7=0": 2,
            "z7=1": 3,
        },
        "symbolic_fixed_top_obstruction_detected": True,
        "qpa_pairing_distribution": {
            "omega2_hom_3_3_pairing_rank_2": 4,
            "omega3_hom_3_4_pairing_rank_1": 4,
        },
        "zero_final_pairing_count": 0,
        "qpa_software": qpa["software"],
        "phase_seconds": {
            "degree7_flat_chart": degree7["seconds"],
            "degree89_flatness": degree89["seconds"],
            "gauge_over_transversal": gauge["seconds"],
            "symbolic_depth": symbolic["seconds"],
            "qpa_replay": qpa["seconds"],
        },
    }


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
        _run(HERE / "degree7_flat_chart.py")
        _run(HERE / "degree89_flatness.py")
        _run(HERE / "gauge_over_transversal.py")
        _run(HERE / "symbolic_depth.py")
        _run(
            HERE / "replay_over_transversal.py",
            "--workers",
            str(args.workers),
        )

    checks = _check_outputs()
    output = {
        "schema": "p9666-orbit55-mixed-recurrence-certificate-v1",
        "status": "verified-computationally",
        "execution_mode": "reuse" if args.reuse else "full",
        "scope": {
            "field": "GF(2)",
            "profile": "D36-S042-(2,4)-P9666",
            "homogeneous_orbit": (
                "the exact runner-registry signature "
                "P9666_ORBIT55_HOMOGENEOUS_SIGNATURE (census orbit 55)"
            ),
            "homogeneous_signature": [
                [list(left), list(right)] for left, right in SIGNATURE
            ],
            "cartan": [[8, 9], [9, 10]],
            "arrows": list(ARROWS),
            "layers": [list(layer) for layer in LAYERS],
            "path_multiplication": "left-to-right",
            "module_side": "right",
            "raw_tail_assignments": 1 << 40,
        },
        "coordinate_module": {
            "dimension_vector": [1, 1],
            "arrow_scalars": {
                "x0": 1,
                "x1": 0,
                "y0": 0,
                "y1": 0,
                "y2": 0,
                "y3": 0,
            },
            "endomorphism_ring": "GF(2)",
        },
        "checks": checks,
        "coverage_caution": (
            "The eight QPA points form an exact over-transversal. They are "
            "not asserted to be eight distinct full filtered-action orbits."
        ),
        "conclusion": (
            "Every raw tail is nonflat or defines a dimension-36 algebra "
            "on whose full Boolean flat chart M_x0 is symbolically certified "
            "as a direct summand of Omega^2(M_x0) or Omega^3(M_x0), hence "
            "has infinite global dimension. The QPA over-transversal is an "
            "independent concrete check of both depths."
        ),
        "seconds": time.perf_counter() - started,
        "software": {
            "python": platform.python_version(),
            "library_boundary": "lib.cartan_rank_two and qpa Python APIs",
            "qpa": checks["qpa_software"],
            "qpa_package": (
                f"qpa-rust {importlib.metadata.version('qpa-rust')}"
            ),
        },
        "command": (
            "PYTHONPATH=. uv run python "
            "experiments/cartan-determinant-counterexample/"
            "p9666-orbit55-mixed-recurrence/verify.py "
            f"--workers {args.workers}"
            + (" --reuse" if args.reuse else "")
        ),
    }
    OUTPUT.write_text(
        json.dumps(output, indent=2, sort_keys=True) + "\n"
    )
    print(json.dumps(output, sort_keys=True))


if __name__ == "__main__":
    main()
