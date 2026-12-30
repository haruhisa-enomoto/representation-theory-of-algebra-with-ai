#!/usr/bin/env python3
"""Reproduce the exact P9666 orbit-70 recurrence certificate."""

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
    ROOT / "data/cartan-determinant-counterexample/p9666-orbit70-recurrence"
)
OUTPUT = OUTPUT_DIR / "certificate.json"


def _run(path: Path, *arguments: str) -> None:
    subprocess.run(
        [sys.executable, str(path), *arguments],
        cwd=ROOT,
        check=True,
    )


def _read(name: str) -> dict[str, object]:
    return json.loads((OUTPUT_DIR / name).read_text())


def _check_outputs() -> dict[str, object]:
    observed_counts = tuple(
        (len(left), len(right))
        for left, right in MINIMAL_RELATION_LAYERS
    )
    if observed_counts != MINIMAL_RELATION_COUNTS or len(slots()) != 40:
        raise RuntimeError("the exact orbit fingerprint changed")

    degree7 = _read("degree7_flat_chart.json")
    degree89 = _read("degree89_flatness.json")
    gauge = _read("gauge_over_transversal.json")
    qpa = _read("qpa_replay.json")
    expected_graph = {
        "parameter_coordinates": [0, 1, 2, 3, 4, 5, 10, 16],
        "omitted_coordinate_anf_supports": {
            "6": [],
            "7": [],
            "8": [17, 72],
            "9": [],
            "11": [],
            "12": [],
            "13": [],
            "14": [33, 66],
            "15": [36, 130],
        },
        "maximal_anf_degree": 2,
    }
    expected_tails = [0, 1 << 39, 16900, 16900 ^ (1 << 39)]
    expected_qpa = {
        "quotient_dimension": 36,
        "module_dimension": [1, 1],
        "endomorphism_dimension": 1,
        "cover0_source_dimension": [8, 9],
        "omega1_dimension": [7, 8],
        "cover1_source_dimension": [17, 19],
        "omega2_dimension": [10, 11],
        "hom_dimensions": [1, 2],
        "composition_pairing_rank": 1,
        "coordinate_rank_formula": {
            "rank_forward": 9,
            "rank_backward": 9,
            "rank_block": 19,
            "pairing_rank": 1,
        },
        "recurrence": True,
    }
    if (
        degree7["schema"] != "p9666-orbit70-degree7-flat-chart-v1"
        or degree7["rank_distribution"]
        != {"10": 256, "11": 6656, "12": 38656, "13": 85504}
        or degree7["degree7_flat_tail_prefix_count"] != 1 << 17
        or degree7["flat_active_graph_chart"] != expected_graph
        or degree89["schema"]
        != "p9666-orbit70-degree89-flatness-v1"
        or any(
            core["flat_full_parameter_count"] != 1 << 21
            for core in degree89["cores"]
        )
        or gauge["schema"]
        != "p9666-orbit70-gauge-over-transversal-v1"
        or gauge["lower_action"]["component_count"] != 2
        or gauge["lower_action"]["component_size_distribution"]
        != {"65536": 2}
        or gauge["lower_action"]["generator_count"] != 27
        or gauge["lower_action"]["representative_tails"] != [0, 16900]
        or gauge["top_action"]["translations"]
        != [2, 0, 0, 0, 4, 0, 2, 1]
        or gauge["top_action"]["translation_rank"] != 3
        or any(
            row["ideal_class_count"] != 16
            or row["all_ideal_classes_singletons"] is not True
            or row["component_count"] != 2
            or row["component_size_distribution"] != {"8": 2}
            for row in gauge["top_action"]["audited_lower_fibers"]
        )
        or gauge["coverage"]["representative_tails"]
        != expected_tails
        or gauge["coverage"]["covered_flat_tail_count"] != 1 << 21
        or gauge["coverage"]["minimal_full_action_component_count_claimed"]
        is not False
        or gauge["module_preservation"]["all_generators_preserve_module"]
        is not True
        or gauge["module_preservation"]["filtered_action_generator_count"]
        != 35
        or qpa["schema"]
        != "p9666-orbit70-qpa-over-transversal-v1"
        or qpa["representative_count"] != 4
        or [row["tail"] for row in qpa["representatives"]]
        != expected_tails
        or any(
            any(
                row[key] != value
                for key, value in expected_qpa.items()
            )
            for row in qpa["representatives"]
        )
        or qpa["pairing_rank_distribution"] != {"1": 4}
        or qpa["zero_pairing_count"] != 0
    ):
        raise RuntimeError("an orbit-70 phase certificate changed")
    return {
        "minimal_relation_counts": [
            list(row) for row in observed_counts
        ],
        "tail_slot_count": len(slots()),
        "raw_tail_count": 1 << 40,
        "degree7_flat_prefix_count": 1 << 17,
        "flat_tail_count": 1 << 21,
        "rejected_nonflat_tail_count": (1 << 40) - (1 << 21),
        "lower_action_generator_count": (
            gauge["lower_action"]["generator_count"]
        ),
        "lower_action_component_count": 2,
        "lower_action_component_size": 1 << 16,
        "top_translation_rank": 3,
        "top_residual_class_count": 2,
        "over_transversal_representative_count": 4,
        "over_transversal_representative_tails": (
            gauge["coverage"]["representative_tails"]
        ),
        "over_transversal_cell_weight": 1 << 19,
        "filtered_action_generator_count": 35,
        "all_filtered_action_generators_preserve_module": True,
        "qpa_pairing_rank_distribution": qpa[
            "pairing_rank_distribution"
        ],
        "zero_pairing_count": qpa["zero_pairing_count"],
        "qpa_software": qpa["software"],
        "phase_seconds": {
            "degree7_flat_chart": degree7["seconds"],
            "degree89_flatness": degree89["seconds"],
            "gauge_over_transversal": gauge["seconds"],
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
        _run(
            HERE / "replay_over_transversal.py",
            "--workers",
            str(args.workers),
        )

    checks = _check_outputs()
    output = {
        "schema": "p9666-orbit70-recurrence-certificate-v1",
        "status": "verified-computationally",
        "execution_mode": "reuse" if args.reuse else "full",
        "scope": {
            "field": "GF(2)",
            "profile": "D36-S042-(2,4)-P9666",
            "homogeneous_orbit": (
                "the exact runner-registry signature "
                "P9666_ORBIT70_HOMOGENEOUS_SIGNATURE (census orbit 70)"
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
            "The four QPA points form an exact over-transversal. They are "
            "not asserted to be four distinct full filtered-action orbits."
        ),
        "conclusion": (
            "Every raw tail is nonflat or defines a dimension-36 algebra "
            "with M as a direct summand of Omega^2(M), hence infinite "
            "global dimension."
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
            "p9666-orbit70-recurrence/verify.py "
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
