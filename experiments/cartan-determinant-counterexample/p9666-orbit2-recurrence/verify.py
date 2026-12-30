#!/usr/bin/env python3
"""Reproduce or audit the exact P9666 orbit-2 recurrence certificate."""

from __future__ import annotations

import argparse
from collections import Counter
import json
from pathlib import Path
import platform
import subprocess
import sys
import time


ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from lib.cartan_campaign.known import (  # noqa: E402
    P9666_ORBIT2_HOMOGENEOUS_SIGNATURE,
)

from _shared import (  # noqa: E402
    add_output_dir_argument,
    write_json,
)
from fixture import (  # noqa: E402
    MINIMAL_RELATION_COUNTS,
    MINIMAL_RELATION_LAYERS,
    RAW_WEIGHT,
    SIGNATURE,
    STABILIZER_GENERATORS,
    STABILIZER_ORDER,
    source_block,
    slots,
)
from replay_transversal import construct_transversal  # noqa: E402


PHASES = (
    "stabilizer.py",
    "stagewise_linear_flat.py",
    "degree7_active_enum.py",
    "degree7_graph.py",
    "degree8_symbolic_core.py",
    "degree9_symbolic_core.py",
    "symbolic_rank.py",
    "lower_action.py",
    "top_action.py",
)


def run_phase(path: Path, output_dir: Path, *arguments: str) -> None:
    subprocess.run(
        [
            sys.executable,
            str(path),
            "--output-dir",
            str(output_dir),
            *arguments,
        ],
        cwd=ROOT,
        check=True,
    )


def read_json(path: Path) -> dict[str, object]:
    return json.loads(path.read_text(encoding="utf-8"))


def check_phase_source(data: dict[str, object], name: str) -> None:
    if data.get("source") != source_block():
        raise RuntimeError(f"{name} is not bound to the canonical fixture")


def audit_qpa(path: Path) -> dict[str, object]:
    qpa = read_json(path)
    schema = qpa.get("schema")
    if schema != "p9666-orbit2-qpa-over-transversal-v1":
        raise RuntimeError(f"unsupported QPA artifact schema {schema!r}")
    check_phase_source(qpa, "qpa_replay.json")
    expected = {
        "36,1,2,2,1,1": 3072,
        "36,1,2,3,2,1": 1024,
    }
    if (
        qpa.get("transversal_count") != 4096
        or qpa.get("distribution") != expected
        or qpa.get("zero_pairing_count") != 0
        or qpa.get("direct_summand_failure_count") != 0
        or qpa.get("failures") != []
    ):
        raise RuntimeError("the maintained QPA replay changed")
    return {
        "schema": schema,
        "transversal_count": 4096,
        "hom_pairing_distribution": {
            "Hom(2,2),pairing-rank-1": 3072,
            "Hom(2,3),pairing-rank-2": 1024,
        },
        "endomorphism_dimension_checked": True,
        "qpa_software": qpa["software"],
        "source_path": str(path.resolve()),
    }


def audit_outputs(
    output_dir: Path,
    qpa_source: Path,
) -> dict[str, object]:
    if SIGNATURE != P9666_ORBIT2_HOMOGENEOUS_SIGNATURE:
        raise RuntimeError("the fixture is not the canonical orbit-2 signature")
    relation_counts = tuple(
        (len(left), len(right))
        for left, right in MINIMAL_RELATION_LAYERS
    )
    all_slots = slots()
    histogram = Counter(slot.target_degree for slot in all_slots)
    degree7_slots = [
        index
        for index, slot in enumerate(all_slots)
        if slot.target_degree == 7
    ]
    degree8_slots = [
        index
        for index, slot in enumerate(all_slots)
        if slot.target_degree == 8
    ]
    if (
        relation_counts != MINIMAL_RELATION_COUNTS
        or len(all_slots) != 52
        or histogram != {4: 18, 5: 8, 6: 18, 7: 4, 8: 4}
        or degree7_slots != [48, 49, 50, 51]
        or degree8_slots != [36, 37, 38, 39]
    ):
        raise RuntimeError("the canonical orbit-2 source fingerprint changed")

    names = {
        "stabilizer": "stabilizer.json",
        "linear": "stagewise_linear_flat.json",
        "degree7": "degree7_active_enum.json",
        "graph": "degree7_graph.json",
        "degree8": "degree8_symbolic_core.json",
        "degree9": "degree9_symbolic_core.json",
        "symbolic": "symbolic_ambient_residual_rank.json",
        "qpa_sample": "qpa_rank_sample_audit.json",
        "lower": "lower_action.json",
        "top": "top_action.json",
    }
    data = {
        key: read_json(output_dir / name) for key, name in names.items()
    }
    for key, row in data.items():
        check_phase_source(row, names[key])

    stabilizer = data["stabilizer"]
    expected_generators = [
        [list(block) for block in generator]
        for generator in STABILIZER_GENERATORS
    ]
    if (
        stabilizer["schema"]
        != "p9666-orbit2-homogeneous-stabilizer-v1"
        or stabilizer["stabilizer_order"] != STABILIZER_ORDER
        or stabilizer["raw_weight"] != RAW_WEIGHT
        or stabilizer["stabilizer_generators"] != expected_generators
        or stabilizer[
            "all_stabilizer_elements_preserve_coordinate_module"
        ]
        is not True
        or stabilizer["coordinate_module_preserving_order"] != 4
    ):
        raise RuntimeError("the homogeneous stabilizer certificate changed")

    linear = data["linear"]
    stages = linear["stages"]
    expected_linear = (
        (4, 18, 18, 0),
        (5, 26, 16, 10),
        (6, 34, 26, 8),
    )
    observed_linear = tuple(
        (
            row["degree"],
            row["input_parameter_dimension"],
            row["output_parameter_dimension"],
            row["equation_rank"],
        )
        for row in stages[:3]
    )
    if (
        linear["schema"] != "p9666-orbit2-stagewise-linear-flat-v1"
        or observed_linear != expected_linear
        or linear["degree6_parameter_dimension"] != 26
        or stages[3]["degree"] != 7
        or stages[3]["fixed_projection_rank"] != 100
        or stages[3]["expected_residual_rank"] != 110
    ):
        raise RuntimeError("the stagewise linear certificate changed")

    degree7 = data["degree7"]
    if (
        degree7["schema"] != "p9666-orbit2-degree7-active-rank-v1"
        or degree7["input_parameter_dimension"] != 30
        or degree7["stable_rank"] != 100
        or degree7["target_residual_rank"] != 10
        or degree7["residual_row_count"] != 19
        or degree7["active_parameter_dimension"] != 17
        or degree7["inactive_parameter_dimension"] != 13
        or degree7["rank_distribution"]
        != {"10": 256, "11": 5632, "12": 39168, "13": 86016}
        or degree7["flat_active_state_count"] != 256
        or degree7["degree7_flat_tail_prefix_count"] != 1 << 21
    ):
        raise RuntimeError("the degree-seven active-rank certificate changed")

    graph = data["graph"]
    nonzero_anfs = {
        coordinate: row["monomial_masks"]
        for coordinate, row in graph["coordinate_anfs"].items()
        if row["monomial_masks"]
    }
    if (
        graph["schema"]
        != "p9666-orbit2-degree7-flat-active-anf-graph-v1"
        or graph["ambient_active_parameter_dimension"] != 17
        or graph["input_coordinates"] != [0, 1, 2, 3, 4, 5, 12, 15]
        or graph["output_coordinates"]
        != [6, 7, 8, 9, 10, 11, 13, 14, 16]
        or nonzero_anfs != {"11": [18, 72], "14": [33, 132]}
        or graph["coordinate_anfs"]["16"]["monomial_masks"] != []
        or graph["all_256_states_reconstructed"] is not True
    ):
        raise RuntimeError("the full 17-coordinate ANF chart changed")

    degree8 = data["degree8"]
    core8 = degree8["core"]
    parameterization = degree8["flat_parameterization"]
    if (
        degree8["schema"]
        != "p9666-orbit2-degree8-symbolic-core-v1"
        or degree8["layout"]
        != {
            "inactive_parameter_count": 13,
            "degree7_graph_parameter_count": 8,
            "degree8_parameter_count": 4,
            "degree8_tail_slot_indices": [36, 37, 38, 39],
        }
        or core8["parameter_count"] != 25
        or core8["stable_rank"] != 121
        or core8["expected_residual_rank"] != 139
        or core8["target_residual_core_rank"] != 18
        or core8["residual_base_rank"] != 18
        or core8["residual_row_count"] != 40
        or core8["active_parameters"]
        != [0, 2, 3, 13, 14, 15, 16, 17, 18, 19, 20]
        or core8["active_monomial_count"] != 15
        or core8["maximum_monomial_degree"] != 2
        or core8["rank_distribution"] != {"18": 256, "19": 1792}
        or core8["flat_tail_count"] != 1 << 22
        or parameterization["graph_input_original_parameters"]
        != list(range(13, 21))
        or parameterization["graph_output_original_parameters"] != [0, 2, 3]
        or parameterization["graph_output_formulas"]["0"][
            "monomial_masks"
        ]
        != []
        or parameterization["graph_output_formulas"]["2"][
            "monomial_masks"
        ]
        != []
        or parameterization["graph_output_formulas"]["3"][
            "monomial_masks"
        ]
        != [3]
        or parameterization["final_original_parameter_order"]
        != [1, 4, 5, 6, 7, 8, 9, 10, 11, 12, *range(13, 21), 21, 22, 23, 24]
        or parameterization["final_parameter_count"] != 22
    ):
        raise RuntimeError("the degree-eight symbolic core changed")

    degree9 = data["degree9"]
    core9 = degree9["core"]
    if (
        degree9["schema"]
        != "p9666-orbit2-degree9-symbolic-core-v1"
        or degree9["substituted_parameter_count"] != 22
        or core9["stable_rank"] != 121
        or core9["expected_residual_rank"] != 139
        or core9["target_residual_core_rank"] != 18
        or core9["residual_base_rank"] != 18
        or core9["residual_row_count"] != 39
        or core9["active_parameters"] != list(range(10, 18))
        or core9["active_monomial_count"] != 13
        or core9["maximum_monomial_degree"] != 2
        or core9["rank_distribution"] != {"18": 256}
        or core9["flat_tail_count"] != 1 << 22
    ):
        raise RuntimeError("the degree-nine substituted core changed")

    symbolic = data["symbolic"]
    relation_audit = symbolic["relation_echelon_audit"]
    symbolic_conclusion = symbolic["conclusion"]
    expected_residual_entries = [
        {"row": 0, "entries": {"8": [2, 128]}},
        {"row": 1, "entries": {"8": [256]}},
    ]
    if (
        symbolic["schema"]
        != "p9666-orbit2-symbolic-ambient-residual-rank-v1"
        or symbolic["flat_chart_parameter_count"] != 22
        or symbolic["flat_chart_point_count"] != 1 << 22
        or symbolic["quotient_basis_dimension"] != 36
        or symbolic["quotient_layer_dimensions"]
        != {
            "0": 2,
            "1": 6,
            "2": 7,
            "3": 5,
            "4": 4,
            "5": 4,
            "6": 4,
            "7": 3,
            "8": 1,
            "9": 0,
        }
        or relation_audit["relation_multiple_count"] != 172_987
        or relation_audit["selected_basis_row_count"] != 37_412
        or relation_audit["dependent_row_count"] != 135_575
        or relation_audit[
            "nontrivial_dependent_tail_residual_count"
        ]
        != 10_400
        or relation_audit[
            "all_dependent_tail_residuals_reduce_to_zero"
        ]
        is not True
        or symbolic["omega2_construction"]["omega2_dimension_vector"]
        != [10, 11]
        or symbolic["ordinary_C_unit_pivots"] != 8
        or symbolic["ordinary_C_residual_is_zero"] is not True
        or symbolic["ordinary_D_unit_pivots"] != 8
        or symbolic["ordinary_D_residual_entries"]
        != expected_residual_entries
        or symbolic["ordinary_T_unit_pivots"] != 18
        or symbolic["ordinary_T_residual_is_zero"] is not True
        or symbolic["C_hat_unit_pivots"] != 15
        or symbolic["C_hat_residual_is_zero"] is not True
        or symbolic["D_hat_unit_pivots"] != 47
        or symbolic["D_hat_all_two_minors_zero"] is not True
        or symbolic["T_hat_unit_pivots"] != 64
        or symbolic["T_hat_residual_is_zero"] is not True
        or symbolic_conclusion["ordinary_rank_distribution"]
        != {"8,8,18": 1 << 20, "8,9,18": 3 << 20}
        or symbolic_conclusion[
            "composition_pairing_rank_distribution"
        ]
        != {"1": 3 << 20, "2": 1 << 20}
    ):
        raise RuntimeError("the symbolic coordinate-rank certificate changed")

    qpa_sample = data["qpa_sample"]
    if (
        qpa_sample["schema"]
        != "p9666-orbit2-symbolic-rank-qpa-sample-audit-v1"
        or qpa_sample["sample_count"] != 42
        or qpa_sample["all_quotient_dimensions"] != 36
        or qpa_sample["all_omega2_dimension_vectors"] != [10, 11]
        or qpa_sample["all_symbolic_ranks_match_qpa"] is not True
        or qpa_sample["rank_distribution"]
        != {"8,8,18": 24, "8,9,18": 18}
    ):
        raise RuntimeError("the symbolic-rank QPA sample audit changed")

    lower = data["lower"]
    degree5 = lower["degree5_action_on_degree8_flat_fiber"]
    components = lower["full_degree7_action"]["base_components"]
    if (
        lower["schema"] != "p9666-orbit2-lower-arrow-action-v1"
        or lower["arrow_lifts"]["generator_count"] != 26
        or lower["arrow_lifts"][
            "all_fiber_linear_parts_are_identity"
        ]
        is not True
        or len(components) != 1
        or components[0]["graph_state_count"] != 256
        or components[0]["voltage_rank"] != 8
        or components[0]["full_component_count"] != 32
        or components[0]["full_component_size"] != 1 << 16
        or lower["full_degree7_action"]["full_component_count"] != 32
        or lower["full_degree7_action"][
            "full_component_size_distribution"
        ]
        != {"65536": 32}
        or degree5["generator_count"] != 12
        or degree5["translation_rank"] != 8
        or degree5["constrained_inactive_coordinates"] != [0, 2, 3]
        or degree5["allowed_fiber_dimension"] != 10
        or degree5["complement_dimension"] != 2
    ):
        raise RuntimeError("the lower action certificate changed")

    top = data["top"]
    if (
        top["schema"] != "p9666-orbit2-degree8-d7-arrow-action-v1"
        or top["scope"]["degree8_tail_slot_indices"] != [36, 37, 38, 39]
        or top["ideal_class_count"] != 16
        or top["all_ideal_classes_are_singletons"] is not True
        or top["generator_count"] != 8
        or top["translations"] != [4, 0, 0, 0, 0, 4, 2, 0]
        or top["translation_rank"] != 2
        or top["complement_dimension"] != 2
        or top["orbit_count"] != 4
        or top["orbit_size_distribution"] != {"4": 4}
    ):
        raise RuntimeError("the top action certificate changed")

    manifest = construct_transversal(output_dir)
    manifest_path = output_dir / "transversal_manifest.json"
    if manifest_path.exists():
        stored_manifest = read_json(manifest_path)
        if stored_manifest != manifest:
            raise RuntimeError("the stored over-transversal manifest changed")
    if (
        manifest["representative_count"] != 4096
        or manifest["lower_complement_dimension"] != 2
        or manifest["top_complement_dimension"] != 2
        or manifest["coverage"]["flat_tail_count"] != 1 << 22
        or manifest["coverage"]["covered_flat_tail_count"] != 1 << 22
        or manifest["coverage"][
            "minimal_full_action_orbit_census_claimed"
        ]
        is not False
    ):
        raise RuntimeError("the exact over-transversal coverage changed")
    qpa_audit = audit_qpa(qpa_source)
    return {
        "canonical_source_symbol": (
            "P9666_ORBIT2_HOMOGENEOUS_SIGNATURE"
        ),
        "minimal_relation_counts": [
            list(row) for row in relation_counts
        ],
        "tail_slot_count": len(all_slots),
        "tail_slot_target_degree_histogram": {
            str(key): value for key, value in sorted(histogram.items())
        },
        "homogeneous_stabilizer_order": STABILIZER_ORDER,
        "homogeneous_raw_weight": RAW_WEIGHT,
        "homogeneous_stabilizer_generators": expected_generators,
        "all_homogeneous_stabilizer_elements_preserve_M_x1": True,
        "raw_tail_count": 1 << 52,
        "degree7_flat_prefix_count": 1 << 21,
        "flat_tail_count": 1 << 22,
        "degree5_translation_rank": 8,
        "degree5_complement_dimension": 2,
        "degree7_top_translation_rank": 2,
        "degree7_top_complement_dimension": 2,
        "over_transversal_representative_count": 4096,
        "over_transversal_cell_weight": 1 << 10,
        "symbolic_coordinate_rank": {
            "flat_parameter_count": 22,
            "ordinary_C_rank": 8,
            "ordinary_D_rank_upper_bound": 9,
            "ordinary_T_rank": 18,
            "ordinary_D_residual_column": ["z1+z7", "z8"],
            "pairing_rank_distribution": {
                "1": 3 << 20,
                "2": 1 << 20,
            },
            "ambient_C_hat_rank": 15,
            "ambient_D_hat_rank_upper_bound": 48,
            "ambient_T_hat_rank": 64,
        },
        "qpa_rank_sample_count": 42,
        "qpa": qpa_audit,
        "phase_seconds": {
            key: data[key].get("seconds") for key in data
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    add_output_dir_argument(parser)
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
    args.output_dir.mkdir(parents=True, exist_ok=True)
    if not args.reuse:
        subprocess.run(
            [
                sys.executable,
                str(ROOT / "tools/research_preflight.py"),
                "--profile",
                "qpa",
                "--json",
            ],
            cwd=ROOT,
            check=True,
        )
        for phase in PHASES:
            run_phase(HERE / phase, args.output_dir)
        run_phase(
            HERE / "replay_transversal.py",
            args.output_dir,
            "--workers",
            str(args.workers),
        )
        run_phase(HERE / "qpa_rank_sample_audit.py", args.output_dir)
    checks = audit_outputs(args.output_dir, args.output_dir / "qpa_replay.json")
    output = {
        "schema": "p9666-orbit2-syzygy-recurrence-v1",
        "status": "verified-computationally",
        "execution_mode": "reuse" if args.reuse else "full",
        "source": source_block(),
        "scope": {
            "profile": "D36-S042-(2,4)-P9666",
            "homogeneous_orbit": 2,
            "cartan": [[8, 9], [9, 10]],
            "raw_tail_assignments": 1 << 52,
        },
        "coordinate_module": {
            "dimension_vector": [1, 1],
            "arrow_scalars": {
                "x0": 0,
                "x1": 1,
                "y0": 0,
                "y1": 0,
                "y2": 0,
                "y3": 0,
            },
            "endomorphism_ring": "GF(2)",
        },
        "checks": checks,
        "coverage_caution": (
            "The 4,096 QPA points are an exact over-transversal for the "
            "rank-8 degree-five and rank-2 degree-seven arrow-lift "
            "subgroups. No minimal full filtered-action orbit count is "
            "claimed."
        ),
        "conclusion": (
            "Every one of the 2^52 raw tails is nonflat, or belongs to the "
            "flat 2^22-tail family on which the symbolic coordinate ranks "
            "force a positive M-to-Omega^2(M)-to-M pairing. The exhaustive "
            "QPA over-transversal independently agrees."
        ),
        "seconds": time.perf_counter() - started,
        "software": {
            "python": platform.python_version(),
            "library_boundary": "lib.cartan_rank_two and qpa Python APIs",
            "qpa": checks["qpa"]["qpa_software"],
        },
        "command": (
            "PYTHONPATH=. uv run python "
            "experiments/cartan-determinant-counterexample/"
            "p9666-orbit2-recurrence/verify.py "
            f"--workers {args.workers}"
            + (" --reuse" if args.reuse else "")
        ),
    }
    path = write_json(args.output_dir, "certificate.json", output)
    print(path)


if __name__ == "__main__":
    main()
