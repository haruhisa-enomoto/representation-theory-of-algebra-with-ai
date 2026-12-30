#!/usr/bin/env python3
"""Reproduce the exact P9666 first-orbit recurrence certificate."""

from __future__ import annotations

import argparse
import importlib.metadata
import importlib.util
import json
from pathlib import Path
import platform
import subprocess
import sys
import time


ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
OUTPUT_DIR = (
    ROOT / "data/cartan-determinant-counterexample/p9666-first-orbit-recurrence"
)
OUTPUT = OUTPUT_DIR / "certificate.json"
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two.filtered_tail_rank import (  # noqa: E402
    _reduced_binary_span,
    gf2_same_parity_tail_slots,
)
from lib.cartan_rank_two.flags import (  # noqa: E402
    bipartite_words,
    gf2_minimal_bipartite_relation_layers,
    gf2_primal_representatives_dual_to,
)

from fixture import ARROWS, SIGNATURE  # noqa: E402


CORRECTION = (
    ROOT / "experiments/cartan-determinant-counterexample/"
    "verify-p9666-filtered-minimality-correction.py"
)


def _load_correction():
    spec = importlib.util.spec_from_file_location("p9666_correction", CORRECTION)
    if spec is None or spec.loader is None:
        raise RuntimeError("could not load the literal P9666 fixture")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _run(path: Path, *arguments: str) -> None:
    subprocess.run(
        [sys.executable, str(path), *arguments],
        cwd=ROOT,
        check=True,
    )


def _read(name: str) -> dict[str, object]:
    return json.loads((OUTPUT_DIR / name).read_text(encoding="utf-8"))


def _path_scalar(start: int, word: tuple[int, ...]) -> int:
    arrow_scalars = ((0, 1), (0, 0, 0, 0))
    scalar = 1
    vertex = start
    for arrow in word:
        scalar &= arrow_scalars[vertex][arrow]
        vertex = 1 - vertex
    return scalar


def _check_source_outputs() -> dict[str, object]:
    correction = _load_correction()
    derived_minimal = gf2_minimal_bipartite_relation_layers(SIGNATURE, ARROWS)
    derived_slots = gf2_same_parity_tail_slots(
        SIGNATURE,
        derived_minimal,
        ARROWS,
    )
    if (
        derived_minimal != correction.MINIMAL_RELATION_LAYERS
        or derived_slots != correction._slots()
    ):
        raise RuntimeError(
            "the literal relations or tail slots no longer match the named orbit"
        )

    stagewise = _read("stagewise_linear_flat.json")
    degree7 = _read("degree7_active_enum.json")
    graph = _read("degree7_graph.json")
    degree8 = _read("degree8_symbolic_core.json")
    degree9 = _read("degree9_symbolic_core.json")
    degree5_action = _read("full_arrow_orbits.json")
    degree7_action = _read("degree8_d7_lift_fiber.json")
    qpa = _read("d5_d7_transversal.json")

    if (
        stagewise["completed_through_degree"] != 7
        or stagewise["final_flat_parameter_dimension"] != 26
        or degree7["active_parameter_dimension"] != 16
        or degree7["inactive_parameter_dimension"] != 14
        or degree7["rank_distribution"]
        != {"10": 256, "11": 2304, "12": 16128, "13": 46848}
        or degree7["degree7_flat_tail_prefix_count"] != 1 << 22
    ):
        raise RuntimeError("the degree-seven flat chart changed")

    expected_inputs = [0, 1, 2, 3, 4, 5, 11, 14]
    expected_anfs = {
        "6": [],
        "7": [],
        "8": [],
        "9": [],
        "10": [[1, 4], [3, 6]],
        "12": [],
        "13": [[0, 5], [2, 7]],
        "15": [],
    }
    actual_anfs = {
        coordinate: row["monomial_supports"]
        for coordinate, row in graph["coordinate_anfs"].items()
    }
    if (
        graph["input_coordinates"] != expected_inputs
        or actual_anfs != expected_anfs
        or graph["all_256_states_reconstructed"] is not True
    ):
        raise RuntimeError("the nonlinear active-core graph changed")

    if (
        degree8["active_parameters"] != [1, 9, *range(14, 22)]
        or degree8["flat_active_assignments"] != [state << 2 for state in range(256)]
        or degree8["degree8_flat_tail_count"] != 1 << 24
        or degree9["fixed_zero_parameters"] != [1, 9]
        or degree9["flat_active_assignments"] != list(range(256))
        or degree9["degree9_flat_tail_count"] != 1 << 24
    ):
        raise RuntimeError("the degree-eight or degree-nine flat locus changed")

    d5_rows = [
        row for row in degree5_action["generator_rows"] if row["name"].startswith("d5-")
    ]
    identity14 = [1 << index for index in range(14)]
    d5_translations = []
    for row in d5_rows:
        translations = {image["inactive_translation"] for image in row["images"]}
        if (
            len(row["fiber_linear_parts"]) != 1
            or row["fiber_linear_parts"][0]["columns"] != identity14
            or row["fiber_linear_parts"][0]["active_state_count"] != 256
            or any(
                image["target_active"] != image["source_active"]
                for image in row["images"]
            )
            or len(translations) != 1
        ):
            raise RuntimeError("a degree-five lower action is not uniform")
        d5_translations.append(next(iter(translations)))
    d5_basis = _reduced_binary_span(d5_translations)
    forbidden_mask = (1 << 1) | (1 << 9)
    lower_complement = (4, 8, 128, 4096)
    allowed_lower = tuple(1 << index for index in range(14) if index not in (1, 9))
    if (
        len(d5_rows) != 12
        or len(d5_basis) != 8
        or any(value & forbidden_mask for value in d5_basis)
        or _reduced_binary_span((*d5_basis, *lower_complement))
        != _reduced_binary_span(allowed_lower)
    ):
        raise RuntimeError("the degree-five gauge quotient changed")

    d7_basis = _reduced_binary_span(
        row["translation"] for row in degree7_action["generators"]
    )
    top_complement = (2, 4)
    if (
        degree7_action["generator_count"] != 8
        or len(d7_basis) != 2
        or _reduced_binary_span((*d7_basis, *top_complement))
        != _reduced_binary_span((1, 2, 4, 8))
    ):
        raise RuntimeError("the degree-seven top gauge quotient changed")

    expected_distribution = {
        "36,3,3,2,2": 8192,
        "36,3,2,1,1": 8192,
    }
    if (
        qpa["replay_count"] != 16_384
        or qpa["distribution"] != expected_distribution
        or qpa["recurrence_failure_count"] != 0
        or qpa["failures"]
    ):
        raise RuntimeError("the complete QPA recurrence replay changed")

    checked_lift_words = 0
    for degree in (5, 7):
        for start in (0, 1):
            representatives = gf2_primal_representatives_dual_to(
                SIGNATURE[degree - 1][start],
                len(bipartite_words(ARROWS, start, degree)),
            )
            words = bipartite_words(ARROWS, start, degree)
            for lift_bits in representatives:
                for index, word in enumerate(words):
                    if lift_bits >> index & 1:
                        checked_lift_words += 1
                        if _path_scalar(start, word):
                            raise RuntimeError(
                                "an arrow-lift correction acts nontrivially on M"
                            )

    return {
        "degree7_flat_prefix_tail_count": 1 << 22,
        "flat_tail_count": 1 << 24,
        "rejected_nonflat_tail_count": (1 << 52) - (1 << 24),
        "degree5_lower_translation_rank": len(d5_basis),
        "degree5_lower_complement_dimension": len(lower_complement),
        "degree7_top_translation_rank": len(d7_basis),
        "degree7_top_complement_dimension": len(top_complement),
        "transversal_representative_count": qpa["replay_count"],
        "qpa_pairing_distribution": qpa["distribution"],
        "zero_pairing_count": qpa["recurrence_failure_count"],
        "checked_nonzero_degree5_and_degree7_lift_words": checked_lift_words,
        "derived_minimal_relation_layers_match_fixture": True,
        "derived_tail_slots_match_fixture": True,
        "qpa_software": qpa["software"],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument(
        "--reuse",
        action="store_true",
        help="validate existing phase outputs without recomputing them",
    )
    args = parser.parse_args()
    if args.workers < 1:
        raise ValueError("--workers must be positive")

    started = time.perf_counter()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    if not args.reuse:
        _run(ROOT / "tools/research_preflight.py", "--profile", "qpa", "--json")
        _run(HERE / "stagewise_linear_flat.py")
        _run(HERE / "degree7_active_enum.py")
        _run(HERE / "degree7_graph.py")
        _run(HERE / "degree8_symbolic_core.py", "--degree", "8")
        _run(HERE / "degree8_symbolic_core.py", "--degree", "9")
        _run(HERE / "chart-inversion/full_arrow_orbits.py")
        _run(HERE / "degree8_d7_lift_fiber.py")
        _run(
            HERE / "replay_transversal.py",
            "--include-d7-top-complement",
            "--workers",
            str(args.workers),
        )

    checks = _check_source_outputs()
    output = {
        "schema": "p9666-first-orbit-recurrence-certificate-v1",
        "status": "verified-computationally",
        "scope": {
            "field": "GF(2)",
            "profile": "D36-S042-(2,4)-P9666",
            "homogeneous_orbit": (
                "the exact signature P9666_FIRST_HOMOGENEOUS_SIGNATURE"
            ),
            "homogeneous_signature": [
                [list(left), list(right)] for left, right in SIGNATURE
            ],
            "path_multiplication": "left-to-right",
            "module_side": "right",
            "raw_tail_assignments": 1 << 52,
        },
        "module": {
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
        "conclusion": (
            "every raw tail is nonflat or defines a dimension-36 algebra "
            "with M as a direct summand of Omega^2(M), hence infinite "
            "global dimension"
        ),
        "seconds": time.perf_counter() - started,
        "software": {
            "python": platform.python_version(),
            "library_boundary": "lib.cartan_rank_two and qpa Python APIs",
            "qpa": checks["qpa_software"],
            "qpa_package": f"qpa-rust {importlib.metadata.version('qpa-rust')}",
        },
        "command": (
            "uv run python experiments/cartan-determinant-counterexample/"
            "p9666-first-orbit-recurrence/verify.py "
            f"--workers {args.workers}"
        ),
    }
    OUTPUT.write_text(
        json.dumps(output, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(output, sort_keys=True))


if __name__ == "__main__":
    main()
