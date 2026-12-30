#!/usr/bin/env python3
"""Close the equal-outer top-socle residual by exact positive weights."""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path


ROOT = next(
    candidate
    for candidate in Path(__file__).resolve().parents
    if (candidate / "pyproject.toml").is_file()
)
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    bipartite_words,
    gf2_apply_linear_map,
    gf2_bipartite_tail_slots,
    gf2_filtered_tail_targets,
    gf2_minimal_bipartite_relation_layers,
    gf2_span,
    positive_integral_weight,
)


ARROWS = (2, 4)
ARROW_COUNT = sum(ARROWS)


def deserialize_signature(row):
    return tuple(
        (tuple(layer[0]), tuple(layer[1]))
        for layer in row["signature"]
    )


def arrow_count_vector(start: int, word: tuple[int, ...]) -> tuple[int, ...]:
    counts = [0] * ARROW_COUNT
    vertex = start
    for arrow in word:
        coordinate = arrow if vertex == 0 else ARROWS[0] + arrow
        counts[coordinate] += 1
        vertex = 1 - vertex
    return tuple(counts)


def path_weight_vectors(
    start: int,
    degree: int,
    bits: int,
) -> tuple[tuple[int, ...], ...]:
    return tuple(
        arrow_count_vector(start, word)
        for index, word in enumerate(bipartite_words(ARROWS, start, degree))
        if bits >> index & 1
    )


def weight_equations(minimal, slots, tail_bits: int):
    """Equate all path weights in every chosen minimal filtered relation."""

    targets = gf2_filtered_tail_targets(slots, tail_bits)
    equations = []
    for degree in range(2, len(minimal) + 1):
        for start in (0, 1):
            for relation_index, leading in enumerate(
                minimal[degree - 1][start]
            ):
                vectors = list(path_weight_vectors(start, degree, leading))
                tail = targets.get((degree, start, relation_index), 0)
                if tail:
                    vectors.extend(
                        path_weight_vectors(start, degree + 2, tail)
                    )
                if not vectors:
                    raise RuntimeError("minimal relation has empty support")
                base = vectors[0]
                equations.extend(
                    tuple(
                        vector[index] - base[index]
                        for index in range(ARROW_COUNT)
                    )
                    for vector in vectors[1:]
                )
    return tuple(equations)


def exact_positive_weight(minimal, slots, tail_bits: int):
    equations = weight_equations(minimal, slots, tail_bits)
    weight = positive_integral_weight(equations, ARROW_COUNT)
    if weight is not None:
        if any(value <= 0 for value in weight):
            raise RuntimeError("weight witness is not strictly positive")
        if any(
            sum(left * right for left, right in zip(row, weight, strict=True))
            for row in equations
        ):
            raise RuntimeError("weight witness fails an equality")
    return weight


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--homogeneous", required=True, type=Path)
    parser.add_argument("--flatness", required=True, type=Path)
    parser.add_argument("--top-socle", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    started = time.perf_counter()
    homogeneous = json.loads(args.homogeneous.read_text(encoding="utf-8"))
    flatness = json.loads(args.flatness.read_text(encoding="utf-8"))
    top_socle = json.loads(args.top_socle.read_text(encoding="utf-8"))
    flags = {
        int(row["flag_index"]): row
        for row in homogeneous["homogeneous_flags"]
    }
    flats = {
        int(row["flag_index"]): row for row in flatness["rows"]
    }

    witnesses = []
    total_residual = 0
    total_positive = 0
    total_path_length = 0
    total_nonpath_positive = 0
    raw_lifts_checked = 0
    for top_row in top_socle["rows"]:
        residual = tuple(top_row["residual_quotient_coordinates"])
        if not residual:
            continue
        flag_index = int(top_row["flag_index"])
        flat = flats[flag_index]
        signature = deserialize_signature(flags[flag_index])
        minimal = gf2_minimal_bipartite_relation_layers(signature, ARROWS)
        slots = gf2_bipartite_tail_slots(
            signature,
            minimal,
            ARROWS,
            relation_degrees=(2, 3),
        )
        quotient = tuple(flat["admissible_mod_gauge_basis"])
        gauge = tuple(sorted(gf2_span(tuple(flat["gauge_basis"]))))
        for coordinates in residual:
            total_residual += 1
            canonical_tail = gf2_apply_linear_map(quotient, coordinates)
            lift_rows = []
            for gauge_vector in gauge:
                tail_bits = canonical_tail ^ gauge_vector
                weight = exact_positive_weight(minimal, slots, tail_bits)
                raw_lifts_checked += 1
                if weight is not None:
                    lift_rows.append(
                        {
                            "tail_bits": tail_bits,
                            "positive_integral_weight": list(weight),
                        }
                    )
            has_path_length = any(
                canonical_tail ^ gauge_vector == 0 for gauge_vector in gauge
            )
            if not lift_rows:
                raise RuntimeError(
                    f"flag {flag_index}, coordinates {coordinates} remain"
                )
            total_positive += 1
            total_path_length += has_path_length
            total_nonpath_positive += not has_path_length
            witnesses.append(
                {
                    "flag_index": flag_index,
                    "quotient_coordinates": coordinates,
                    "canonical_tail_bits": canonical_tail,
                    "arrow_gauge_class_size": len(gauge),
                    "path_length_lift_exists": has_path_length,
                    "positive_weight_lift_count": len(lift_rows),
                    "positive_weight_witness": lift_rows[0],
                }
            )

    if total_residual != 21 or total_positive != 21:
        raise RuntimeError("the expected 21-class residual closure changed")
    result = {
        "schema": "rank2-d31-profile-c-equal-residual-weights-v1",
        "status": "verified-computationally",
        "outcome": "exact_complete_positive_weight_closure",
        "scope": (
            "all 21 arrow-gauge classes left by the exact quadratic "
            "top-socle screen in the D31 profile-C equal-outer GF(2) box"
        ),
        "criterion": (
            "strictly positive integral weights on the six arrows make every "
            "chosen minimal filtered relation homogeneous"
        ),
        "top_socle_residual_gauge_classes": total_residual,
        "positive_weight_closed_gauge_classes": total_positive,
        "path_length_gauge_classes": total_path_length,
        "nonpath_positive_weight_gauge_classes": total_nonpath_positive,
        "raw_arrow_lifts_checked": raw_lifts_checked,
        "remaining_gauge_classes": total_residual - total_positive,
        "witnesses": witnesses,
        "runtime_seconds": time.perf_counter() - started,
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(
        json.dumps(
            {
                key: result[key]
                for key in (
                    "status",
                    "top_socle_residual_gauge_classes",
                    "positive_weight_closed_gauge_classes",
                    "path_length_gauge_classes",
                    "nonpath_positive_weight_gauge_classes",
                    "raw_arrow_lifts_checked",
                    "remaining_gauge_classes",
                    "runtime_seconds",
                )
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
