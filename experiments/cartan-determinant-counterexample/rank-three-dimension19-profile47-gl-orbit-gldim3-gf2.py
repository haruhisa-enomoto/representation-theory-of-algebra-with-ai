#!/usr/bin/env python3
"""Close rank-three dimension-19 radical profile 47 over GF(2)."""

from __future__ import annotations

import argparse
import collections
import itertools
import json
import platform
import sys
import time
from datetime import datetime
from functools import lru_cache
from importlib.metadata import version
from pathlib import Path

import qpa


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.bounded_global_dimension_qpa import (  # noqa: E402
    bounded_right_global_dimension,
)
from lib.cartan_search import (  # noqa: E402
    GF2BasisSignature,
    GF2BasisSignatureCodec,
    arrows_from_multiplicities,
    composable_words,
    factorial_normal_languages,
    gf2_anf_evaluate,
    gf2_basis_signature_orbits,
    gf2_dual_chunk_tables,
    gf2_generated_matrix_group,
    gf2_induced_path_action_columns,
    gf2_path_algebra_context,
    gf2_quotient_from_reduced_basis,
    gf2_radical_filtered_overlap_equations,
    matrix_transpose,
    minimal_forbidden_tips,
    normal_words,
    radical_filtered_tail_coordinates,
)


Word = tuple[int, ...]
ArrowMap = tuple[int, ...]
FRONTIER = (
    ROOT
    / "data/cartan-determinant-counterexample/"
    "rank-three-dimension19-arrow7-radical-filtered-frontier-gf2.json"
)
PROFILE_INDEX = 47
AMBIENT_DEGREES = (2, 3, 4)


def redex(word: Word, tips: tuple[Word, ...]) -> tuple[int, Word] | None:
    candidates = [
        (position, tip)
        for tip in tips
        for position in range(len(word) - len(tip) + 1)
        if word[position : position + len(tip)] == tip
    ]
    return min(
        candidates,
        default=None,
        key=lambda item: (item[0], len(item[1]), item[1]),
    )


def profile_source(frontier: dict[str, object]) -> dict[str, object]:
    profiles = frontier["profiles"]
    assert isinstance(profiles, list)
    return next(
        row
        for row in profiles
        if row["surviving_profile_index"] == PROFILE_INDEX
    )


def build_signature_universe(source: dict[str, object]):
    started = time.perf_counter()
    arrows = arrows_from_multiplicities(source["arrows"])
    layers = tuple(
        tuple(tuple(row) for row in layer)
        for layer in source["radical_layers"]
    )
    maximum_length = len(layers)
    languages = factorial_normal_languages(arrows, layers)
    if len(languages) != 270:
        raise RuntimeError("profile-47 factorial language count changed")
    ambient_paths = tuple(
        word
        for degree in AMBIENT_DEGREES
        for word in composable_words(arrows, degree)
    )
    if len(ambient_paths) != 137:
        raise RuntimeError("profile-47 truncated path dimension changed")
    ambient_index = {
        word: index for index, word in enumerate(ambient_paths)
    }
    codec = GF2BasisSignatureCodec(
        ambient_dimension=len(ambient_paths)
    )

    signatures: dict[GF2BasisSignature, int] = {}
    metadata: list[dict[str, object]] = []
    raw_homogeneous_assignments = 0
    raw_filtered_assignments = 0
    overlap_valid_assignments = 0
    valid_homogeneous_cores = 0
    duplicate_signatures = 0

    for language_index, language in enumerate(languages):
        normal = normal_words(len(arrows), language)
        normal_higher = tuple(
            word for word in normal if len(word) >= 2
        )
        if len(normal_higher) != 9:
            raise RuntimeError("profile-47 higher normal dimension changed")
        normal_index = {
            word: index for index, word in enumerate(normal_higher)
        }
        quartic_normals = tuple(
            word for word in normal_higher if len(word) == 4
        )
        if len(quartic_normals) != 1:
            raise RuntimeError("profile-47 quartic normal count changed")
        quartic_normal = quartic_normals[0]
        quartic_coordinate = normal_index[quartic_normal]
        tips = minimal_forbidden_tips(arrows, normal)
        coordinates = radical_filtered_tail_coordinates(
            arrows,
            normal,
            tips,
        )
        equations = gf2_radical_filtered_overlap_equations(
            tips,
            coordinates,
            maximum_normal_length=maximum_length,
        )
        homogeneous_indices = tuple(
            index
            for index, (tip, tail) in enumerate(coordinates)
            if len(tip) == len(tail)
        )
        cross_indices = tuple(
            index
            for index, (tip, tail) in enumerate(coordinates)
            if len(tip) != len(tail)
        )
        if len(cross_indices) != 2:
            raise RuntimeError("profile-47 cross-tail count changed")
        if any(
            coordinates[index][1] != quartic_normal
            for index in cross_indices
        ):
            raise RuntimeError("cross tail is not the quartic normal path")
        cross_tips = tuple(
            coordinates[index][0] for index in cross_indices
        )
        raw_homogeneous_assignments += 1 << len(homogeneous_indices)
        raw_filtered_assignments += 1 << len(coordinates)

        for homogeneous_values in itertools.product(
            (0, 1),
            repeat=len(homogeneous_indices),
        ):
            base_values = [0] * len(coordinates)
            for index, value in zip(
                homogeneous_indices,
                homogeneous_values,
                strict=True,
            ):
                base_values[index] = value
            valid_masks = []
            for cross_mask in range(4):
                values = list(base_values)
                for cross_position, coordinate_index in enumerate(
                    cross_indices
                ):
                    values[coordinate_index] = (
                        cross_mask >> cross_position
                    ) & 1
                if not any(
                    gf2_anf_evaluate(equation, values)
                    for equation in equations
                ):
                    valid_masks.append(cross_mask)
            overlap_valid_assignments += len(valid_masks)
            if not valid_masks:
                continue
            if valid_masks != [0, 1, 2, 3]:
                raise RuntimeError(
                    "profile-47 overlap equations depend on cross tails"
                )
            valid_homogeneous_cores += 1

            tails_by_tip: dict[Word, list[Word]] = {
                tip: [] for tip in tips
            }
            for value, (tip, tail) in zip(
                base_values,
                coordinates,
                strict=True,
            ):
                if value:
                    tails_by_tip[tip].append(tail)
            rules = {
                tip: tuple(tails) for tip, tails in tails_by_tip.items()
            }

            @lru_cache(maxsize=None)
            def normal_form(word: Word) -> int:
                if len(word) > maximum_length:
                    return 0
                if word in normal_index:
                    return 1 << normal_index[word]
                occurrence = redex(word, tips)
                if occurrence is None:
                    raise RuntimeError(
                        f"nonnormal path has no redex: {word}"
                    )
                position, tip = occurrence
                prefix = word[:position]
                suffix = word[position + len(tip) :]
                answer = 0
                for tail in rules[tip]:
                    answer ^= normal_form(prefix + tail + suffix)
                return answer

            dual_rows = [0] * len(normal_higher)
            for path_position, word in enumerate(ambient_paths):
                value = normal_form(word)
                for coordinate in range(len(normal_higher)):
                    if value >> coordinate & 1:
                        dual_rows[coordinate] |= 1 << path_position

            for cross_mask in (1, 2, 3):
                rows = list(dual_rows)
                values = list(base_values)
                for cross_position, coordinate_index in enumerate(
                    cross_indices
                ):
                    cross_value = (cross_mask >> cross_position) & 1
                    values[coordinate_index] = cross_value
                    if cross_value:
                        rows[quartic_coordinate] ^= (
                            1 << ambient_index[cross_tips[cross_position]]
                        )
                signature = codec.encode(rows, canonicalize=True)
                if len(codec.decode(signature)) != 9:
                    raise RuntimeError("annihilator dimension changed")
                if signature in signatures:
                    duplicate_signatures += 1
                    continue
                signatures[signature] = len(signatures)
                metadata.append(
                    {
                        "language_index": language_index,
                        "coefficient_bits": "".join(map(str, values)),
                    }
                )

    expected_counts = (
        raw_homogeneous_assignments,
        raw_filtered_assignments,
        overlap_valid_assignments,
        valid_homogeneous_cores,
        len(signatures),
        duplicate_signatures,
    )
    if expected_counts != (
        177_723,
        710_892,
        382_788,
        95_697,
        287_091,
        0,
    ):
        raise RuntimeError(
            f"profile-47 signature universe changed: {expected_counts}"
        )
    return {
        "arrows": arrows,
        "layers": layers,
        "languages": languages,
        "ambient_paths": ambient_paths,
        "codec": codec,
        "signatures": signatures,
        "metadata": metadata,
        "summary": {
            "factorial_languages": len(languages),
            "raw_homogeneous_assignments": raw_homogeneous_assignments,
            "raw_filtered_assignments": raw_filtered_assignments,
            "overlap_valid_assignments": overlap_valid_assignments,
            "valid_homogeneous_cores": valid_homogeneous_cores,
            "inhomogeneous_valid_assignments": 3
            * valid_homogeneous_cores,
            "ambient_path_dimension_degrees_2_through_4": len(
                ambient_paths
            ),
            "quotient_higher_radical_dimension": 9,
            "distinct_ideal_signatures": len(signatures),
            "duplicate_ideal_signatures": duplicate_signatures,
            "seconds": time.perf_counter() - started,
        },
    }


def arrow_maps() -> dict[str, tuple[ArrowMap, ArrowMap]]:
    identity = [1 << index for index in range(7)]

    a_cycle = list(identity)
    a_cycle[0], a_cycle[1], a_cycle[2] = 1 << 1, 1 << 2, 1 << 0
    a_cycle_inverse = list(identity)
    a_cycle_inverse[0], a_cycle_inverse[1], a_cycle_inverse[2] = (
        1 << 2,
        1 << 0,
        1 << 1,
    )

    a_swap = list(identity)
    a_swap[0], a_swap[1] = 1 << 1, 1 << 0

    a_transvection = list(identity)
    a_transvection[0] = (1 << 0) | (1 << 1)

    d_swap = list(identity)
    d_swap[5], d_swap[6] = 1 << 6, 1 << 5

    d_transvection = list(identity)
    d_transvection[5] = (1 << 5) | (1 << 6)

    return {
        "a_cycle": (tuple(a_cycle), tuple(a_cycle_inverse)),
        "a_swap": (tuple(a_swap), tuple(a_swap)),
        "a_transvection": (
            tuple(a_transvection),
            tuple(a_transvection),
        ),
        "d_swap": (tuple(d_swap), tuple(d_swap)),
        "d_transvection": (
            tuple(d_transvection),
            tuple(d_transvection),
        ),
    }


def build_orbits(universe: dict[str, object]) -> dict[str, object]:
    started = time.perf_counter()
    maps = arrow_maps()
    permutation_names = ("a_cycle", "a_swap", "d_swap")
    full_names = (
        "a_cycle",
        "a_transvection",
        "d_swap",
        "d_transvection",
    )
    permutation_group = gf2_generated_matrix_group(
        tuple(maps[name][0] for name in permutation_names)
    )
    full_group = gf2_generated_matrix_group(
        tuple(maps[name][0] for name in full_names)
    )
    if (len(permutation_group), len(full_group)) != (12, 1_008):
        raise RuntimeError("profile-47 arrow-change group order changed")

    ambient_paths = universe["ambient_paths"]
    codec = universe["codec"]
    signatures = universe["signatures"]
    metadata = universe["metadata"]
    assert isinstance(ambient_paths, tuple)
    assert isinstance(codec, GF2BasisSignatureCodec)
    assert isinstance(signatures, dict)
    assert isinstance(metadata, list)
    actions = tuple(
        gf2_dual_chunk_tables(
            gf2_induced_path_action_columns(
                inverse_arrow_columns=maps[name][1],
                ambient_paths=ambient_paths,
            )
        )
        for name in full_names
    )
    orbits = gf2_basis_signature_orbits(
        signatures,
        generator_tables=actions,
        codec=codec,
    )
    distribution = collections.Counter(
        orbit.orbit_size for orbit in orbits
    )
    if distribution != {
        63: 15,
        126: 47,
        252: 98,
        504: 155,
        1_008: 176,
    }:
        raise RuntimeError("profile-47 GL orbit distribution changed")
    representatives = [
        {
            "orbit_index": orbit_index,
            **metadata[orbit.representative_id],
            "orbit_size": orbit.orbit_size,
        }
        for orbit_index, orbit in enumerate(orbits, start=1)
    ]
    if (
        len(representatives) != 491
        or sum(row["orbit_size"] for row in representatives) != 287_091
    ):
        raise RuntimeError("profile-47 GL orbit coverage changed")
    return {
        "group": {
            "parallel_arrow_permutation_group_order": len(
                permutation_group
            ),
            "parallel_arrow_general_linear_group_order": len(full_group),
            "general_linear_factors": "GL(3,2) x GL(2,2)",
            "action": (
                "inverse-dual action on the annihilator of the ideal in "
                "path degrees two through four"
            ),
        },
        "orbit_count": len(representatives),
        "orbit_size_distribution": {
            str(size): count
            for size, count in sorted(distribution.items())
        },
        "weighted_point_count": sum(
            row["orbit_size"] for row in representatives
        ),
        "representatives": representatives,
        "seconds": time.perf_counter() - started,
    }


def expected_radical_series(layers, source: int) -> list[list[int]]:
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


def run_qpa(
    source: dict[str, object],
    universe: dict[str, object],
    orbit_data: dict[str, object],
) -> dict[str, object]:
    started = time.perf_counter()
    arrows = universe["arrows"]
    layers = universe["layers"]
    languages = universe["languages"]
    assert isinstance(arrows, tuple)
    assert isinstance(layers, tuple)
    assert isinstance(languages, tuple)
    maximum_normal_length = len(layers)
    context = gf2_path_algebra_context(
        vertex_count=len(source["cartan"]),
        arrows=arrows,
    )
    expected_cartan = [
        list(row) for row in matrix_transpose(source["cartan"])
    ]
    expected_series = [
        expected_radical_series(layers, source_vertex)
        for source_vertex in range(len(source["cartan"]))
    ]
    representatives = orbit_data["representatives"]
    assert isinstance(representatives, list)

    rows = []
    statuses: collections.Counter[str] = collections.Counter()
    weighted_statuses: collections.Counter[str] = collections.Counter()
    witness_simple_indices: collections.Counter[int] = collections.Counter()
    witness_dimension_vectors: collections.Counter[
        tuple[int, ...]
    ] = collections.Counter()
    for representative in representatives:
        language_index = representative["language_index"]
        language = languages[language_index]
        normal = normal_words(len(arrows), language)
        tips = minimal_forbidden_tips(arrows, normal)
        coordinates = radical_filtered_tail_coordinates(
            arrows,
            normal,
            tips,
        )
        values = tuple(map(int, representative["coefficient_bits"]))
        if len(values) != len(coordinates):
            raise RuntimeError("representative coefficient length changed")

        case_started = time.perf_counter()
        quotient = gf2_quotient_from_reduced_basis(
            context,
            tips=tips,
            coordinates=coordinates,
            values=values,
            truncate_at_length=maximum_normal_length + 1,
        )
        if not quotient.is_admissible:
            raise RuntimeError("profile-47 quotient is not admissible")
        if int(quotient.dimension()) != 19:
            raise RuntimeError("profile-47 quotient has wrong dimension")
        actual_cartan = qpa.QuiverAlgebra.from_quotient_algebra(
            quotient
        ).cartan_matrix()
        if actual_cartan != expected_cartan:
            raise RuntimeError("profile-47 quotient has wrong Cartan matrix")
        actual_series = [
            projective.radical_series()
            for projective in quotient.indecomposable_projectives()
        ]
        if actual_series != expected_series:
            raise RuntimeError(
                "profile-47 quotient has wrong radical series"
            )
        decision = bounded_right_global_dimension(quotient, bound=3)
        if decision.status != "exceeds_bound" or decision.witness is None:
            raise RuntimeError(
                "a profile-47 orbit representative has right gldim at most 3"
            )
        elapsed = time.perf_counter() - case_started
        orbit_size = representative["orbit_size"]
        statuses[decision.status] += 1
        weighted_statuses[decision.status] += orbit_size
        witness_simple_indices[decision.witness.simple_index] += 1
        witness_dimension_vectors[
            decision.witness.omega_dimension_vector
        ] += 1
        rows.append(
            {
                **representative,
                "tail_coordinate_count": len(coordinates),
                "quotient_dimension": 19,
                "cartan_and_radical_series_match": True,
                "decision": decision.to_dict(),
                "elapsed_seconds": elapsed,
            }
        )

    if dict(statuses) != {"exceeds_bound": 491}:
        raise RuntimeError("profile-47 QPA status count changed")
    if dict(weighted_statuses) != {"exceeds_bound": 287_091}:
        raise RuntimeError("profile-47 weighted QPA coverage changed")
    return {
        "engine": {
            "boundary": "Python qpa bindings",
            "package": "qpa-rust",
            "version": version("qpa-rust"),
            "coefficient_field": "GF(2)",
            "module_side": "right",
            "presentation_convention": (
                "fixed labeled arrows; radical-filtered reduced bases; "
                "all paths of length five truncated"
            ),
        },
        "representatives_checked": len(rows),
        "status_counts": dict(statuses),
        "weighted_status_counts": dict(weighted_statuses),
        "witness_simple_index_counts": {
            str(index): count
            for index, count in sorted(witness_simple_indices.items())
        },
        "witness_omega4_dimension_vector_counts": {
            ",".join(map(str, vector)): count
            for vector, count in sorted(witness_dimension_vectors.items())
        },
        "all_quotient_checks_passed": True,
        "seconds": time.perf_counter() - started,
        "rows": rows,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    started = time.perf_counter()
    frontier = json.loads(FRONTIER.read_text(encoding="utf-8"))
    source = profile_source(frontier)
    if (
        source["cartan"]
        != [[1, 1, 2], [2, 1, 2], [3, 2, 5]]
        or source["arrows"]
        != [[0, 0, 3], [0, 0, 1], [1, 2, 0]]
    ):
        raise RuntimeError("profile-47 arithmetic data changed")

    universe = build_signature_universe(source)
    orbit_data = build_orbits(universe)
    qpa_result = run_qpa(source, universe, orbit_data)
    result = {
        "schema": (
            "rank-three-dimension19-profile47-gl-orbit-gldim3-gf2-v1"
        ),
        "run": {
            "timestamp": datetime.now().astimezone().isoformat(
                timespec="seconds"
            ),
            "python": platform.python_version(),
            "program": str(Path(__file__).relative_to(ROOT)),
            "command": (
                "uv run python "
                "experiments/cartan-determinant-counterexample/"
                "rank-three-dimension19-profile47-gl-orbit-gldim3-gf2.py "
                "--output data/cartan-determinant-counterexample/"
                "rank-three-dimension19-profile47-gl-orbit-gldim3-gf2.json"
            ),
            "wall_seconds": time.perf_counter() - started,
        },
        "scope": {
            "field": "GF(2)",
            "simple_modules": 3,
            "algebra_dimension": 19,
            "profile_index": PROFILE_INDEX,
            "cartan": source["cartan"],
            "arrows": source["arrows"],
            "radical_layers": source["radical_layers"],
            "points": (
                "all inhomogeneous overlap-valid radical-filtered "
                "presentations in profile 47"
            ),
            "global_dimension_bound": 3,
        },
        "signature_universe": universe["summary"],
        "linear_arrow_orbits": orbit_data,
        "qpa": qpa_result,
        "conclusion": (
            "Every inhomogeneous GF(2) quotient in rank-three dimension-19 "
            "radical profile 47 has global dimension greater than three."
        ),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(
        json.dumps(
            {
                "signature_universe": result["signature_universe"],
                "linear_arrow_orbits": {
                    key: orbit_data[key]
                    for key in (
                        "orbit_count",
                        "orbit_size_distribution",
                        "weighted_point_count",
                        "seconds",
                    )
                },
                "qpa": {
                    key: qpa_result[key]
                    for key in (
                        "representatives_checked",
                        "status_counts",
                        "weighted_status_counts",
                        "seconds",
                    )
                },
                "conclusion": result["conclusion"],
                "wall_seconds": result["run"]["wall_seconds"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
