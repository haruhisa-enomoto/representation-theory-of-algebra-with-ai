#!/usr/bin/env python3
"""Run bounded QPA on corrected radical-filtered rank-three profile boxes."""

from __future__ import annotations

import argparse
import collections
import itertools
import json
import platform
import sys
import time
from datetime import datetime
from importlib.metadata import version
from pathlib import Path

import qpa


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.bounded_global_dimension_qpa import (  # noqa: E402
    bounded_right_global_dimension,
)
from lib.cartan_search import (  # noqa: E402
    arrows_from_multiplicities,
    factorial_normal_languages,
    gf2_anf_evaluate,
    gf2_path_algebra_context,
    gf2_quotient_from_reduced_basis,
    gf2_radical_filtered_overlap_equations,
    matrix_transpose,
    minimal_forbidden_tips,
    normal_words,
    radical_filtered_tail_coordinates,
)


def expected_radical_series(layers, source):
    size = len(layers[0])
    series = [
        [int(target == source) for target in range(size)],
        *[
            [layer[target][source] for target in range(size)]
            for layer in layers
        ],
    ]
    while series and not any(series[-1]):
        series.pop()
    return series


def process_profile(row):
    profile_index = row["surviving_profile_index"]
    arrows = arrows_from_multiplicities(row["arrows"])
    layers = tuple(
        tuple(tuple(matrix_row) for matrix_row in layer)
        for layer in row["radical_layers"]
    )
    maximum_normal_length = len(layers)
    languages = factorial_normal_languages(arrows, layers)
    if len(languages) != row["factorial_normal_languages"]:
        raise RuntimeError("factorial-language count changed")
    context = gf2_path_algebra_context(
        vertex_count=len(row["cartan"]),
        arrows=arrows,
    )
    expected_cartan = [
        list(matrix_row)
        for matrix_row in matrix_transpose(row["cartan"])
    ]
    expected_series = [
        expected_radical_series(layers, source)
        for source in range(len(row["cartan"]))
    ]
    totals = collections.Counter()
    witness_counts = collections.Counter()
    within_bound = []
    language_rows = []
    started = time.perf_counter()

    for language_index, language in enumerate(languages):
        normal = normal_words(len(arrows), language)
        tips = minimal_forbidden_tips(arrows, normal)
        coordinates = radical_filtered_tail_coordinates(
            arrows,
            normal,
            tips,
        )
        equations = gf2_radical_filtered_overlap_equations(
            tips,
            coordinates,
            maximum_normal_length=maximum_normal_length,
        )
        language_counts = collections.Counter()
        language_witnesses = collections.Counter()
        for values in itertools.product(
            (0, 1),
            repeat=len(coordinates),
        ):
            language_counts["raw_gf2_assignments"] += 1
            if any(
                gf2_anf_evaluate(equation, values)
                for equation in equations
            ):
                language_counts["overlap_rejected"] += 1
                continue
            language_counts["overlap_valid"] += 1
            quotient = gf2_quotient_from_reduced_basis(
                context,
                tips=tips,
                coordinates=coordinates,
                values=values,
                truncate_at_length=maximum_normal_length + 1,
            )
            if not quotient.is_admissible:
                raise RuntimeError("overlap-valid quotient is not admissible")
            if int(quotient.dimension()) != 19:
                raise RuntimeError("overlap-valid quotient has wrong dimension")
            actual_cartan = qpa.QuiverAlgebra.from_quotient_algebra(
                quotient
            ).cartan_matrix()
            if actual_cartan != expected_cartan:
                raise RuntimeError("overlap-valid quotient has wrong Cartan matrix")
            actual_series = [
                projective.radical_series()
                for projective in quotient.indecomposable_projectives()
            ]
            if actual_series != expected_series:
                raise RuntimeError(
                    "overlap-valid quotient has wrong radical layers"
                )

            decision = bounded_right_global_dimension(quotient, bound=3)
            language_counts[decision.status] += 1
            if decision.status == "exceeds_bound":
                if decision.witness is None:
                    raise RuntimeError("missing fourth-syzygy witness")
                key = ",".join(
                    map(str, decision.witness.omega_dimension_vector)
                )
                language_witnesses[key] += 1
                witness_counts[key] += 1
            else:
                within_bound.append(
                    {
                        "language_index": language_index,
                        "coefficient_bits": "".join(map(str, values)),
                        "decision": decision.to_dict(),
                    }
                )

        totals.update(language_counts)
        language_rows.append(
            {
                "language_index": language_index,
                "tail_coordinate_count": len(coordinates),
                "overlap_equation_count": len(equations),
                **dict(language_counts),
                "omega_four_dimension_vectors": dict(
                    sorted(language_witnesses.items())
                ),
            }
        )
        print(
            f"profile={profile_index} language={language_index + 1}/"
            f"{len(languages)} valid={language_counts['overlap_valid']} "
            f"within={language_counts['finite_within_bound']}",
            flush=True,
        )

    expected = (
        row["raw_gf2_assignments"],
        row["overlap_valid"],
        row["overlap_rejected"],
    )
    actual = (
        totals["raw_gf2_assignments"],
        totals["overlap_valid"],
        totals["overlap_rejected"],
    )
    if actual != expected:
        raise RuntimeError(
            f"profile {profile_index} overlap totals changed: {actual}"
        )
    if totals["exceeds_bound"] + totals["finite_within_bound"] != totals[
        "overlap_valid"
    ]:
        raise RuntimeError("not every overlap-valid quotient was decided")
    return {
        "surviving_profile_index": profile_index,
        "cartan": row["cartan"],
        "arrows": row["arrows"],
        "radical_layers": row["radical_layers"],
        "factorial_normal_languages": len(languages),
        "counts": dict(totals),
        "omega_four_dimension_vectors": dict(sorted(witness_counts.items())),
        "within_global_dimension_bound": within_bound,
        "elapsed_seconds": time.perf_counter() - started,
        "language_rows": language_rows,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--filtered-frontier",
        type=Path,
        default=ROOT
        / "data/cartan-determinant-counterexample/"
        "rank-three-dimension19-arrow7-"
        "radical-filtered-frontier-gf2.json",
    )
    parser.add_argument(
        "--profile-indices",
        type=int,
        nargs="+",
        required=True,
    )
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if len(set(args.profile_indices)) != len(args.profile_indices):
        parser.error("profile indices must be distinct")

    frontier = json.loads(args.filtered_frontier.read_text())
    by_index = {
        row["surviving_profile_index"]: row
        for row in frontier["profiles"]
    }
    missing = set(args.profile_indices) - set(by_index)
    if missing:
        parser.error(f"unknown profile indices: {sorted(missing)}")
    if any(
        by_index[index]["all_tail_coordinates_path_length_homogeneous"]
        for index in args.profile_indices
    ):
        parser.error(
            "path-length-homogeneous profiles need no bounded QPA run"
        )

    rows = [
        process_profile(by_index[index])
        for index in args.profile_indices
    ]
    output = {
        "schema": "cartan-rank-three-radical-filtered-qpa-v1",
        "run": {
            "timestamp": datetime.now().astimezone().isoformat(timespec="seconds"),
            "python": platform.python_version(),
            "qpa_python_package": version("qpa-rust"),
            "program": str(Path(__file__).relative_to(ROOT)),
            "command": (
                "uv run python "
                "experiments/cartan-determinant-counterexample/"
                "rank-three-dimension19-arrow7-"
                "gldim3-gf2-radical-filtered.py "
                "--filtered-frontier data/cartan-determinant-counterexample/"
                "rank-three-dimension19-arrow7-"
                "radical-filtered-frontier-gf2.json "
                "--profile-indices "
                + " ".join(map(str, args.profile_indices))
                + " --output "
                + str(args.output)
            ),
        },
        "scope": {
            "field": "GF(2)",
            "dimension": 19,
            "simple_modules": 3,
            "global_dimension_bound": 3,
            "profile_indices": args.profile_indices,
        },
        "conventions": {
            "module_side": "right",
            "path_products": "left-to-right",
            "cartan": "rows are terminal simples; columns are projective sources",
            "arrows": "R[source][target] is the arrow multiplicity",
            "standard_basis_order": (
                "shortest path length leads; fixed lex within one length"
            ),
            "truncation": (
                "all paths of length L+1 vanish when H_L is the final layer"
            ),
        },
        "profiles": rows,
        "totals": {
            key: sum(row["counts"].get(key, 0) for row in rows)
            for key in (
                "raw_gf2_assignments",
                "overlap_rejected",
                "overlap_valid",
                "exceeds_bound",
                "finite_within_bound",
            )
        },
        "conclusion": {
            "all_overlap_valid_quotients_checked": True,
            "within_global_dimension_bound": sum(
                row["counts"].get("finite_within_bound", 0)
                for row in rows
            ),
        },
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["totals"], indent=2))


if __name__ == "__main__":
    main()
