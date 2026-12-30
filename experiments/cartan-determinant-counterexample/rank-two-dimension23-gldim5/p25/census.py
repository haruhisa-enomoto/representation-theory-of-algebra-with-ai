#!/usr/bin/env python3
"""Exact filtered/QPA census for all D23 P25 homogeneous GF(2) orbits."""

from __future__ import annotations

import argparse
import collections
import json
import platform
import shlex
import sys
import time
from pathlib import Path

import qpa


ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    bipartite_words,
    equation_rref,
    gf2_bipartite_arrow_lift_gauge_basis,
    gf2_bipartite_tail_slots,
    gf2_complement_basis,
    gf2_filtered_bipartite_qpa_quotient,
    gf2_filtered_relation_components,
    gf2_minimal_bipartite_relation_layers,
    gf2_quadratic_top_test_dimensions,
    gf2_span,
    gf2_standard_basis,
    positive_integral_weight,
    saorin_guard_sequence,
)


ARROWS = (3, 2)
ARROW_NAMES = (("a", "b", "c"), ("d", "e"))
TARGET_DIMENSION = 23
TARGET_QPA_CARTAN = ((3, 7), (4, 9))
TARGET_LOEWY_LENGTH = 5
EXPECTED_HOMOGENEOUS_ORBITS = 1_387
EXPECTED_TAIL_COVER = 25_203


def deserialize_signature(serialized):
    return tuple(
        (
            tuple(int(value) for value in layer["h0_basis"]),
            tuple(int(value) for value in layer["h1_basis"]),
        )
        for layer in serialized
    )


def count_vector(start, word):
    answer = [0] * sum(ARROWS)
    vertex = start
    offsets = (0, ARROWS[0])
    for arrow_index in word:
        answer[offsets[vertex] + arrow_index] += 1
        vertex = 1 - vertex
    return tuple(answer)


def support_pattern(minimal, slots, tail):
    supports = []
    for relation in gf2_filtered_relation_components(
        minimal,
        slots,
        tail,
    ):
        support = []
        for start, degree, bits in relation:
            words = bipartite_words(ARROWS, start, degree)
            support.extend(
                count_vector(start, word)
                for index, word in enumerate(words)
                if bits >> index & 1
            )
        if len(support) >= 2:
            supports.append(tuple(sorted(support)))
    return tuple(sorted(supports))


def rational_json(value):
    return int(value) if value.q == 1 else f"{value.p}/{value.q}"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--homogeneous", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--orbit-start", type=int, default=1)
    parser.add_argument("--orbit-stop", type=int)
    args = parser.parse_args()

    started = time.monotonic()
    source = json.loads(args.homogeneous.read_text())
    source_orbits = source["terminal_representatives"]
    if (
        source["terminal_homogeneous_orbit_count"]
        != EXPECTED_HOMOGENEOUS_ORBITS
        or len(source_orbits) != EXPECTED_HOMOGENEOUS_ORBITS
        or source["capacity"]["total_tail_gauge_cover_upper_count"]
        != EXPECTED_TAIL_COVER
    ):
        raise RuntimeError("the P25 homogeneous scope changed")
    orbit_stop = args.orbit_stop or len(source_orbits)
    if not 1 <= args.orbit_start <= orbit_stop <= len(source_orbits):
        raise ValueError("invalid inclusive homogeneous-orbit range")
    selected_orbits = list(
        enumerate(source_orbits, start=1)
    )[args.orbit_start - 1 : orbit_stop]
    expected_selected_cover = sum(
        row["tail_gauge_coset_upper_count"]
        for _index, row in selected_orbits
    )

    dimension_counts = collections.Counter()
    categories = collections.Counter()
    residuals = []
    orbit_rows = []
    for local_index, (orbit_index, source_orbit) in enumerate(
        selected_orbits,
        start=1,
    ):
        orbit_started = time.monotonic()
        signature = (
            *deserialize_signature(source_orbit["signature"]),
            ((), ()),
        )
        minimal = gf2_minimal_bipartite_relation_layers(
            signature,
            ARROWS,
        )
        slots = gf2_bipartite_tail_slots(
            signature,
            minimal,
            ARROWS,
            relation_degrees=(2, 3),
        )
        gauge = gf2_bipartite_arrow_lift_gauge_basis(
            signature,
            ARROWS,
            slots,
        )
        if (
            len(slots) != source_orbit["tail_slot_dimension"]
            or list(gauge) != source_orbit["gauge_basis"]
        ):
            raise RuntimeError("a P25 tail/gauge reconstruction changed")
        complement = gf2_complement_basis(
            gf2_standard_basis(len(slots)),
            gauge,
        )
        cover = tuple(sorted(gf2_span(complement)))
        translations = tuple(sorted(gf2_span(gauge)))
        if (
            len(cover) != source_orbit["tail_gauge_coset_upper_count"]
            or len(cover) * len(translations) != 1 << len(slots)
        ):
            raise RuntimeError("a P25 gauge cover changed")

        local_dimensions = collections.Counter()
        local_categories = collections.Counter()
        flat_rows = []
        for cover_index, canonical_tail in enumerate(cover, start=1):
            quotient = gf2_filtered_bipartite_qpa_quotient(
                minimal,
                slots,
                canonical_tail,
                ARROWS,
                names_by_start=ARROW_NAMES,
            )
            dimension_value = quotient.dimension()
            if dimension_value is None:
                raise RuntimeError("QPA did not certify finite dimension")
            dimension = int(dimension_value)
            local_dimensions[dimension] += 1
            dimension_counts[dimension] += 1
            if dimension != TARGET_DIMENSION:
                continue
            algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
            qpa_cartan = tuple(
                tuple(int(value) for value in row)
                for row in algebra.cartan_matrix()
            )
            if (
                not quotient.is_admissible
                or int(quotient.loewy_length) != TARGET_LOEWY_LENGTH
                or qpa_cartan != TARGET_QPA_CARTAN
            ):
                raise RuntimeError("a flat P25 quotient has wrong structure")

            if canonical_tail == 0:
                category = "path_length_graded"
            else:
                constituents = tuple(
                    canonical_tail ^ translation
                    for translation in translations
                )
                top_witness = None
                for tail in constituents:
                    tests = gf2_quadratic_top_test_dimensions(
                        minimal,
                        slots,
                        tail,
                        ARROWS,
                    )
                    if any(tests):
                        top_witness = {
                            "tail": tail,
                            "test_dimensions": list(tests),
                        }
                        break
                weight_witness = None
                guard_witness = None
                if top_witness is None:
                    for tail in constituents:
                        support = support_pattern(minimal, slots, tail)
                        rref = equation_rref(support, sum(ARROWS))
                        weight = positive_integral_weight(
                            rref,
                            sum(ARROWS),
                        )
                        if weight is not None:
                            weight_witness = {
                                "tail": tail,
                                "weight": list(weight),
                                "equation_rref": [
                                    [
                                        rational_json(value)
                                        for value in row
                                    ]
                                    for row in rref
                                ],
                            }
                            break
                    if weight_witness is None:
                        for tail in constituents:
                            support = support_pattern(minimal, slots, tail)
                            guard = saorin_guard_sequence(
                                support,
                                sum(ARROWS),
                            )
                            if guard is None:
                                continue
                            guard_witness = {
                                "tail": tail,
                                "sequence": [
                                    step.to_dict() for step in guard
                                ],
                            }
                            break
                category = (
                    "quadratic_top_socle"
                    if top_witness is not None
                    else "positive_weight"
                    if weight_witness is not None
                    else "saorin_guard_only"
                    if guard_witness is not None
                    else "qpa_residual"
                )
                if category == "qpa_residual":
                    residuals.append(
                        {
                            "homogeneous_orbit": orbit_index,
                            "cover_index": cover_index,
                            "canonical_tail": canonical_tail,
                        }
                    )
            if canonical_tail == 0:
                top_witness = None
                weight_witness = None
                guard_witness = None
            local_categories[category] += 1
            categories[category] += 1
            flat_rows.append(
                {
                    "cover_index": cover_index,
                    "canonical_tail": canonical_tail,
                    "category": category,
                    "top_witness": top_witness,
                    "positive_weight_witness": weight_witness,
                    "saorin_guard_witness": guard_witness,
                }
            )

        orbit_rows.append(
            {
                "homogeneous_orbit": orbit_index,
                "homogeneous_orbit_size": source_orbit[
                    "homogeneous_orbit_size"
                ],
                "homogeneous_stabilizer_size": source_orbit[
                    "stabilizer_order"
                ],
                "signature": source_orbit["signature"],
                "stabilizer_group_indices": source_orbit[
                    "stabilizer_group_indices"
                ],
                "tail_dimension": len(slots),
                "gauge_basis": list(gauge),
                "gauge_rank": len(gauge),
                "cover_basis": list(complement),
                "cover_cosets": len(cover),
                "quotient_dimension_distribution": {
                    str(key): value
                    for key, value in sorted(local_dimensions.items())
                },
                "flat_cosets": len(flat_rows),
                "category_counts": dict(
                    sorted(local_categories.items())
                ),
                "flat_rows": flat_rows,
                "seconds": time.monotonic() - orbit_started,
            }
        )
        if local_index % 20 == 0:
            print(
                f"{local_index}/{len(selected_orbits)} shard orbits: "
                f"{sum(dimension_counts.values())} cover tested, "
                f"{sum(categories.values())} flat, "
                f"{len(residuals)} residual",
                file=sys.stderr,
                flush=True,
            )

    total_cover = sum(row["cover_cosets"] for row in orbit_rows)
    if total_cover != expected_selected_cover:
        raise RuntimeError("the P25 shard cover total changed")
    if (
        args.orbit_start == 1
        and orbit_stop == len(source_orbits)
        and total_cover != EXPECTED_TAIL_COVER
    ):
        raise RuntimeError("the full P25 cover does not sum to 25203")
    output = {
        "schema": "rank-two-dimension23-p25-gf2-census-shard-v1",
        "status": "verified-computationally",
        "command": "uv run python "
        + " ".join(shlex.quote(part) for part in sys.argv),
        "scope": (
            "filtered tail-gauge classes over the recorded inclusive P25 "
            "homogeneous-orbit range"
        ),
        "orbit_range": {
            "start": args.orbit_start,
            "stop": orbit_stop,
            "full_orbit_count": len(source_orbits),
        },
        "source": str(args.homogeneous),
        "software": {
            "python": platform.python_version(),
            "qpa_python_binding": str(Path(qpa.__file__).resolve()),
            "qpa_engine": "qpa-rust 0.1.0",
        },
        "conventions": {
            "field": "GF(2)",
            "arrows_by_start": [list(row) for row in ARROW_NAMES],
            "path_multiplication": "left-to-right",
            "qpa_module_side": "right modules",
            "qpa_cartan": "rows are indecomposable projective right modules",
            "repository_cartan": (
                "columns are indecomposable projective left modules"
            ),
            "target": "exclude global dimension at most 5",
        },
        "counts": {
            "raw_homogeneous_flag_weight": sum(
                row["homogeneous_orbit_size"]
                for _index, row in selected_orbits
            ),
            "homogeneous_orbits": len(selected_orbits),
            "tail_gauge_cover_classes": total_cover,
            "quotient_dimension_distribution": {
                str(key): value
                for key, value in sorted(dimension_counts.items())
            },
            "flat_gauge_classes": sum(categories.values()),
            "exclusive_categories": dict(sorted(categories.items())),
            "qpa_residual_gauge_classes": len(residuals),
        },
        "residual_rows": residuals,
        "orbit_rows": orbit_rows,
        "seconds": time.monotonic() - started,
    }
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output["counts"], indent=2))


if __name__ == "__main__":
    main()
