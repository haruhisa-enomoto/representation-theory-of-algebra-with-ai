#!/usr/bin/env python3
"""Verify the complete P79 cover and filtered-action certificate."""

from __future__ import annotations

import argparse
import collections
import json
import platform
import shlex
import sys
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    filtered_action_components,
    gf2_minimal_bipartite_relation_layers,
    gf2_same_parity_tail_slots,
)
from lib.cartan_rank_two import d25_filtered_cover as cover  # noqa: E402


P79 = cover.D25FilteredProfile(
    label="D25-S15-(3,2)-P79",
    arrows=(3, 2),
    arrow_names=(("x0", "x1", "x2"), ("y0", "y1")),
    layers=((3, 2), (2, 4), (4, 1), (1, 2), (2, 1), (1, 0)),
    radical_zero_degree=7,
    lift_degrees=(3, 5),
    raw_flags=72_513,
    homogeneous_orbits=200,
    stabilizer_order=1,
    tail_bits=0,
    raw_tails=0,
    schema="rank-two-dimension25-p79-gf2-action-shard-v3",
    candidate_schema="rank-two-dimension25-p79-gf2-candidate-v1",
    scope="all P79 homogeneous orbits and every exact flat tail",
)
SHARD_SCHEMA = "rank-two-dimension25-p79-gf2-action-shard-v3"
SUMMARY_SCHEMA = "rank-two-dimension25-p79-gf2-action-summary-v3"
EXPECTED_TAIL_BITS = {
    12: 1,
    13: 33,
    14: 21,
    15: 12,
    16: 1,
    17: 50,
    18: 61,
    19: 21,
}
EXPECTED_FLAT_COUNTS = {256: 24, 512: 27, 1_024: 145, 2_048: 4}
EXPECTED_STRUCTURE = {
    "dimension": 25,
    "is_admissible": True,
    "loewy_length": 7,
    "qpa_row_projective_cartan": [[5, 9], [4, 7]],
    "repository_cartan": [[5, 4], [9, 7]],
    "radical_layers_by_path_start": [
        list(layer) for layer in P79.layers
    ],
    "radical_layer_verification": (
        "the associated graded quotient is a degreewise quotient of the "
        "fixed 25-dimensional homogeneous leading quotient from the exact "
        "flag census; equality of total dimensions forces an isomorphism"
    ),
}


def freeze_minimal(rows):
    return tuple((tuple(layer[0]), tuple(layer[1])) for layer in rows)


def action_shard_path(directory: Path, orbit: int) -> Path:
    return directory / f"action-orbit-{orbit:03d}.json"


def freeze_images(rows):
    return tuple(
        tuple(
            tuple(tuple(map(int, word)) for word in arrow_image)
            for arrow_image in vertex_row
        )
        for vertex_row in rows
    )


def relation_polynomial(relation) -> int:
    value = 0
    for start, degree, bits in relation:
        value ^= cover.embed(
            P79.radical_zero_degree - 1,
            int(degree),
            int(start),
            int(bits),
        )
    return value


def saorin_no_proper_subrelation_checks(
    minimal,
    slots,
    tail: int,
) -> int:
    relations = cover.filtered_relation_components(minimal, slots, tail)
    ideal = cover.truncated_ideal_signature(relations)
    checks = 0
    for relation in relations:
        polynomial = relation_polynomial(relation)
        if polynomial.bit_count() < 2:
            continue
        support_basis = tuple(
            1 << coordinate
            for coordinate in range(polynomial.bit_length())
            if polynomial >> coordinate & 1
        )
        intersection_dimension = (
            len(ideal)
            + len(support_basis)
            - len(cover.reduced_binary_span((*ideal, *support_basis)))
        )
        if intersection_dimension != 1:
            raise RuntimeError(
                "Saorin witness has a proper supported subrelation"
            )
        checks += 1
    return checks


def checked_classification(
    minimal,
    slots,
    filtered_row: dict[str, object],
) -> tuple[str | None, int, int]:
    tails = tuple(map(int, filtered_row["raw_tails"]))
    calls = int(filtered_row["structural_classification_calls"])
    if not 1 <= calls <= len(tails):
        raise RuntimeError("invalid structural classification call count")
    witness = filtered_row["structural_witness"]
    if bool(filtered_row["requires_qpa"]):
        if (
            witness is not None
            or not filtered_row["structural_scan_exhaustive"]
            or calls != len(tails)
        ):
            raise RuntimeError("residual component was not exhausted")
        for tail in tails:
            category, _details = cover.classify(minimal, slots, tail)
            if category != "qpa_residual":
                raise RuntimeError("residual component has a missed witness")
        return None, calls, 0

    if (
        witness is None
        or filtered_row["structural_scan_exhaustive"]
        or int(witness["tail"]) != tails[calls - 1]
        or int(filtered_row["structural_witness_tail"])
        != int(witness["tail"])
        or filtered_row["structural_witness_category"]
        != witness["category"]
        or witness["category"] == "qpa_residual"
    ):
        raise RuntimeError("closed component has inconsistent witness data")
    for index, tail in enumerate(tails[:calls]):
        category, details = cover.classify(minimal, slots, tail)
        if index + 1 < calls:
            if category != "qpa_residual":
                raise RuntimeError(
                    "lazy scan skipped an earlier structural witness"
                )
        elif (
            category != witness["category"]
            or details != witness["details"]
        ):
            raise RuntimeError("stored structural witness details changed")
    adequacy_checks = 0
    if witness["category"] == "saorin_guard_only":
        adequacy_checks = saorin_no_proper_subrelation_checks(
            minimal,
            slots,
            int(witness["tail"]),
        )
    return str(witness["category"]), calls, adequacy_checks


def audit_shard(
    path: Path,
    orbit: int,
    source: dict[str, object],
    staged: dict[str, object],
) -> dict[str, object]:
    payload = json.loads(path.read_text())
    if (
        payload.get("schema") != SHARD_SCHEMA
        or payload.get("complete") is not True
        or payload["scope"]["label"] != P79.label
        or int(payload["scope"]["homogeneous_orbit"]) != orbit
        or int(payload["row"]["homogeneous_orbit"]) != orbit
    ):
        raise RuntimeError(f"incompatible action shard {path}")
    row = payload["row"]
    counts = row["counts"]
    tails = tuple(sorted(map(int, staged["terminal_flat_tails"])))
    if (
        len(tails) != int(counts["exact_target_raw_tails"])
        or len(tails) != int(staged["terminal_flat_tail_count"])
    ):
        raise RuntimeError("terminal-flat tail count changed")

    equality_rows = row["equality_classes"]
    if len(equality_rows) != int(counts["equal_ideal_classes"]):
        raise RuntimeError("ideal-class count changed")
    equality_classes = []
    for class_index, equality_row in enumerate(equality_rows):
        members = tuple(map(int, equality_row["raw_tails"]))
        if (
            int(equality_row["ideal_class"]) != class_index
            or not members
            or members != tuple(sorted(set(members)))
            or int(equality_row["representative_tail"]) != members[0]
        ):
            raise RuntimeError("malformed equality class")
        equality_classes.append(members)
    flattened = tuple(
        sorted(tail for members in equality_classes for tail in members)
    )
    if flattened != tails:
        raise RuntimeError("equality classes do not partition flat tails")

    cover._activate_profile(P79)
    minimal = freeze_minimal(source["minimal_relation_layers"])
    slots = tuple(
        cover.MultiTailSlot(**slot)
        for slot in source["full_multi_jump"]["tail_slots"]
    )
    generators = row["filtered_action_generators"]
    if len(generators) != int(counts["available_action_generators"]):
        raise RuntimeError("action-generator count changed")
    class_count = len(equality_classes)
    permutations = []
    direct_checks = 0
    target_signature_cache = {}
    for generator in generators:
        permutation = tuple(map(int, generator["ideal_class_action"]))
        if (
            len(permutation) != class_count
            or set(permutation) != set(range(class_count))
        ):
            raise RuntimeError("recorded generator is not bijective")
        permutations.append(permutation)
        images = freeze_images(generator["arrow_images"])
        for check in generator["direct_ideal_checks"]:
            source_index = int(check["source_ideal_class"])
            target_index = int(check["target_ideal_class"])
            if (
                int(check["source_tail"])
                != equality_classes[source_index][0]
                or target_index != permutation[source_index]
            ):
                raise RuntimeError("direct ideal-action check is malformed")
            transformed_relations = cover.transform_relations(
                cover.filtered_relation_components(
                    minimal,
                    slots,
                    int(check["source_tail"]),
                ),
                images,
            )
            transformed_signature = cover.truncated_ideal_signature(
                transformed_relations
            )
            if target_index not in target_signature_cache:
                target_signature_cache[target_index] = (
                    cover.truncated_ideal_signature(
                        cover.filtered_relation_components(
                            minimal,
                            slots,
                            equality_classes[target_index][0],
                        )
                    )
                )
            if transformed_signature != target_signature_cache[target_index]:
                raise RuntimeError(
                    "direct transformed ideal has the wrong target"
                )
            direct_checks += 1
    if direct_checks != int(counts["direct_transformed_ideal_checks"]):
        raise RuntimeError("direct ideal-action check count changed")

    components = filtered_action_components(
        class_count,
        tuple(permutations),
    )
    filtered_rows = row["filtered_isomorphism_orbits"]
    if (
        len(components) != int(counts["filtered_isomorphism_orbits"])
        or len(filtered_rows) != len(components)
    ):
        raise RuntimeError("filtered component count changed")

    reconstructed_tail_parts = []
    residual_filtered = 0
    residual_raw = 0
    closed_raw = 0
    classification_calls = 0
    saorin_adequacy_checks = 0
    witness_categories = collections.Counter()
    residual_work = []
    for filtered_index, (component, filtered_row) in enumerate(
        zip(components, filtered_rows, strict=True),
        start=1,
    ):
        recorded_component = tuple(
            map(int, filtered_row["ideal_class_indices"])
        )
        reconstructed_tails = tuple(
            sorted(
                tail
                for class_index in component
                for tail in equality_classes[class_index]
            )
        )
        if (
            int(filtered_row["filtered_orbit"]) != filtered_index
            or recorded_component != component
            or tuple(map(int, filtered_row["raw_tails"]))
            != reconstructed_tails
            or int(filtered_row["raw_tail_weight"])
            != len(reconstructed_tails)
            or int(filtered_row["representative_tail"])
            != reconstructed_tails[0]
        ):
            raise RuntimeError("filtered component reconstruction failed")
        reconstructed_tail_parts.append(reconstructed_tails)
        category, calls, adequacy_checks = checked_classification(
            minimal,
            slots,
            filtered_row,
        )
        classification_calls += calls
        saorin_adequacy_checks += adequacy_checks
        if category is None:
            residual_filtered += 1
            residual_raw += len(reconstructed_tails)
            residual_work.append(
                {
                    "filtered_orbit": filtered_index,
                    "representative_tail": reconstructed_tails[0],
                    "raw_tail_weight": len(reconstructed_tails),
                }
            )
        else:
            witness_categories[category] += 1
            closed_raw += len(reconstructed_tails)

    reconstructed_all = tuple(
        sorted(
            tail
            for component_tails in reconstructed_tail_parts
            for tail in component_tails
        )
    )
    if reconstructed_all != tails:
        raise RuntimeError("filtered components do not partition flat tails")
    expected_counts = {
        "closed_after_filtered_transport": closed_raw,
        "structurally_closed_filtered_orbits": (
            len(components) - residual_filtered
        ),
        "qpa_residual_filtered_orbits": residual_filtered,
        "qpa_residual_raw_tails": residual_raw,
        "structural_classification_calls": classification_calls,
        "structural_classification_calls_avoided_by_transport": (
            len(tails) - classification_calls
        ),
    }
    for key, expected in expected_counts.items():
        if int(counts[key]) != expected:
            raise RuntimeError(f"aggregate {key} changed")
    if dict(sorted(witness_categories.items())) != row[
        "structural_witness_category_distribution"
    ]:
        raise RuntimeError("witness-category distribution changed")
    return {
        "homogeneous_orbit": orbit,
        "raw_tails": len(tails),
        "ideal_classes": class_count,
        "action_generators": len(generators),
        "filtered_orbits": len(components),
        "closed_filtered_orbits": len(components) - residual_filtered,
        "residual_filtered_orbits": residual_filtered,
        "residual_raw_tails": residual_raw,
        "classification_calls": classification_calls,
        "classification_calls_avoided": len(tails) - classification_calls,
        "direct_ideal_checks": direct_checks,
        "saorin_no_proper_subrelation_checks": saorin_adequacy_checks,
        "residual_work": residual_work,
        "witness_categories": dict(sorted(witness_categories.items())),
    }


def validate_cover(
    capacity: dict[str, object],
    staged_payload: dict[str, object],
) -> tuple[
    dict[int, dict[str, object]],
    dict[int, dict[str, object]],
]:
    capacity_orbits = capacity["orbits"]
    capacity_counts = capacity["counts"]
    if (
        capacity.get("schema")
        != "rank-two-dimension25-p79-gf2-capacity-v1"
        or capacity.get("complete") is not True
        or capacity["scope"]["label"] != P79.label
        or capacity["profile"]["arrow_pair"] != list(P79.arrows)
        or capacity["profile"]["source_layers"]
        != [list(layer) for layer in P79.layers]
        or int(capacity_counts["arrow_change_group_order"]) != 1_008
        or int(capacity_counts["raw_homogeneous_flags"]) != 72_513
        or int(capacity_counts["homogeneous_arrow_change_orbits"]) != 200
        or len(capacity_orbits) != 200
    ):
        raise RuntimeError("capacity artifact has incompatible P79 scope")

    tail_bit_distribution = collections.Counter()
    raw_flag_total = 0
    raw_tail_total = 0
    sources = {}
    for orbit, source in enumerate(capacity_orbits, start=1):
        slot_count = int(source["full_multi_jump"]["tail_slot_count"])
        raw_weight = int(source["raw_flag_weight"])
        stabilizer_order = int(source["homogeneous_stabilizer_order"])
        if (
            int(source["homogeneous_orbit"]) != orbit
            or raw_weight * stabilizer_order != 1_008
            or int(source["full_multi_jump"]["raw_tail_assignment_count"])
            != 1 << slot_count
            or len(source["full_multi_jump"]["tail_slots"]) != slot_count
        ):
            raise RuntimeError(f"invalid capacity orbit {orbit}")
        expected_minimal_dimensions = [
            [len(layer[0]), len(layer[1])]
            for layer in source["minimal_relation_layers"]
        ]
        if source["minimal_relation_dimensions"] != expected_minimal_dimensions:
            raise RuntimeError(
                f"minimal-relation dimensions changed in orbit {orbit}"
            )
        nonzero_signature = cover.deserialize_signature(source["signature"])
        signature = (*nonzero_signature, ((), ()))
        reconstructed_minimal = gf2_minimal_bipartite_relation_layers(
            signature,
            P79.arrows,
        )
        recorded_minimal = freeze_minimal(
            source["minimal_relation_layers"]
        )
        reconstructed_slots = gf2_same_parity_tail_slots(
            signature,
            reconstructed_minimal,
            P79.arrows,
        )
        recorded_slot_rows = source["full_multi_jump"]["tail_slots"]
        slot_fields = (
            "degree",
            "start",
            "relation_index",
            "relation",
            "target_degree",
            "target_index",
            "target_representative",
        )
        recorded_slots = tuple(
            tuple(int(row[field]) for field in slot_fields)
            for row in recorded_slot_rows
        )
        rebuilt_slots = tuple(
            tuple(int(getattr(slot, field)) for field in slot_fields)
            for slot in reconstructed_slots
        )
        if (
            reconstructed_minimal != recorded_minimal
            or rebuilt_slots != recorded_slots
        ):
            raise RuntimeError(
                f"minimal relations or tail slots changed in orbit {orbit}"
            )
        sources[orbit] = source
        raw_flag_total += raw_weight
        raw_tail_total += 1 << slot_count
        tail_bit_distribution[slot_count] += 1
    if (
        raw_flag_total != 72_513
        or raw_tail_total != 34_631_680
        or dict(sorted(tail_bit_distribution.items()))
        != EXPECTED_TAIL_BITS
    ):
        raise RuntimeError("capacity totals changed")

    stage_rows = staged_payload["orbits"]
    stage_counts = staged_payload["counts"]
    if (
        staged_payload.get("schema")
        != "rank-two-dimension25-p79-gf2-stagewise-v1"
        or staged_payload.get("complete") is not True
        or staged_payload["scope"]["label"] != P79.label
        or staged_payload["scope"]["field"] != "GF(2)"
        or int(staged_payload["scope"]["complete_profile_orbit_count"])
        != 200
        or len(stage_rows) != 200
        or int(stage_counts["representative_raw_multi_jump_tails"])
        != 34_631_680
        or int(stage_counts["terminal_flat_raw_tails"]) != 176_640
    ):
        raise RuntimeError("stagewise artifact has incompatible P79 scope")

    staged = {}
    flat_distribution = collections.Counter()
    flat_total = 0
    for orbit, row in enumerate(stage_rows, start=1):
        source = sources[orbit]
        tails = tuple(map(int, row["terminal_flat_tails"]))
        slot_count = int(source["full_multi_jump"]["tail_slot_count"])
        if (
            int(row["homogeneous_orbit"]) != orbit
            or int(row["raw_flag_weight"])
            != int(source["raw_flag_weight"])
            or int(row["homogeneous_stabilizer_order"])
            != int(source["homogeneous_stabilizer_order"])
            or int(row["tail_slot_count"]) != slot_count
            or int(row["raw_tail_assignments"]) != 1 << slot_count
            or int(row["terminal_flat_tail_count"]) != len(tails)
            or len(tails) != len(set(tails))
            or any(tail < 0 or tail >= 1 << slot_count for tail in tails)
            or int(row["stages"][-1]["survivor_count"]) != len(tails)
        ):
            raise RuntimeError(f"invalid stagewise orbit {orbit}")
        previous_survivors = 1
        introduced_slots = []
        for stage in row["stages"]:
            indices = tuple(map(int, stage["new_tail_slot_indices"]))
            distribution = {
                int(dimension): int(count)
                for dimension, count in stage[
                    "truncated_dimension_distribution"
                ].items()
            }
            expected = int(stage["expected_prefix_dimension"])
            branches = previous_survivors * (1 << len(indices))
            if (
                int(stage["input_branch_count"]) != branches
                or sum(distribution.values()) != branches
                or distribution.get(expected, 0)
                != int(stage["survivor_count"])
            ):
                raise RuntimeError(
                    f"invalid stage recurrence in orbit {orbit}"
                )
            introduced_slots.extend(indices)
            previous_survivors = int(stage["survivor_count"])
        if (
            len(introduced_slots) != len(set(introduced_slots))
            or set(introduced_slots) != set(range(slot_count))
        ):
            raise RuntimeError(
                f"stagewise slots do not partition orbit {orbit}"
            )
        staged[orbit] = row
        flat_total += len(tails)
        flat_distribution[len(tails)] += 1
    if (
        flat_total != 176_640
        or dict(sorted(flat_distribution.items())) != EXPECTED_FLAT_COUNTS
    ):
        raise RuntimeError("stagewise P79 totals changed")
    return sources, staged


def verify_qpa(
    path: Path,
    action_rows: list[dict[str, object]],
    sources: dict[int, dict[str, object]],
) -> dict[str, object]:
    qpa_payload = json.loads(path.read_text())
    work = [
        (int(action_row["homogeneous_orbit"]), residual)
        for action_row in action_rows
        for residual in action_row["residual_work"]
    ]
    qpa_work = qpa_payload["work"]
    conventions = qpa_payload["conventions"]
    qpa_rows = qpa_payload["rows"]
    total_work = len(work)
    total_weight = sum(
        int(residual["raw_tail_weight"])
        for _orbit, residual in work
    )
    if (
        qpa_payload.get("schema")
        != "rank-two-dimension25-p79-gf2-gsz-v1"
        or qpa_payload.get("complete") is not True
        or qpa_payload.get("candidate_found")
        or qpa_payload["scope"]["label"] != P79.label
        or int(qpa_work["total_classes"]) != total_work
        or int(qpa_work["start_index"]) != 0
        or int(qpa_work["stop_index"]) != total_work
        or int(qpa_work["selected_classes"]) != total_work
        or int(qpa_work["checked_classes"]) != total_work
        or int(qpa_work["selected_raw_tail_weight"]) != total_weight
        or int(qpa_work["checked_raw_tail_weight"]) != total_weight
        or len(qpa_rows) != total_work
        or conventions["field"] != "GF(2)"
        or conventions["qpa_module_side"] != "right"
        or conventions["path_multiplication"] != "left-to-right"
        or int(conventions["global_dimension_bound"]) != 5
        or int(conventions["terminal_projective_degree"]) != 6
    ):
        raise RuntimeError("QPA residual certificate has incompatible scope")

    terminal_totals = [0, 0]
    for work_index, ((orbit, residual), qpa_row) in enumerate(
        zip(work, qpa_rows, strict=True)
    ):
        source = sources[orbit]
        minimal = freeze_minimal(source["minimal_relation_layers"])
        slots = tuple(
            cover.MultiTailSlot(**slot)
            for slot in source["full_multi_jump"]["tail_slots"]
        )
        tail = int(residual["representative_tail"])
        expected_relations = cover.serialize_relations(
            cover.filtered_relation_components(minimal, slots, tail)
        )
        resolutions = qpa_row["simple_resolutions"]
        lower_bound_resolutions = [
            resolution
            for resolution in resolutions
            if resolution["status"]
            == "projective_dimension_at_least_term"
        ]
        if (
            int(qpa_row["work_index"]) != work_index
            or int(qpa_row["homogeneous_orbit"]) != orbit
            or int(qpa_row["filtered_orbit"])
            != int(residual["filtered_orbit"])
            or int(qpa_row["representative_tail"]) != tail
            or int(qpa_row["raw_tail_weight"])
            != int(residual["raw_tail_weight"])
            or qpa_row["relation_components"] != expected_relations
            or qpa_row["structure"] != EXPECTED_STRUCTURE
            or qpa_row["closure"] != "global_dimension_greater_than_5"
            or not lower_bound_resolutions
        ):
            raise RuntimeError(
                f"QPA work identity changed at index {work_index}"
            )
        for resolution in resolutions:
            vectors = resolution["projective_term_multiplicity_vectors"]
            if resolution["status"] == "finite_projective_dimension":
                if (
                    int(resolution["projective_dimension"]) >= 6
                    or resolution["terminal_projective_multiplicity_vector"]
                    is not None
                ):
                    raise RuntimeError("invalid finite GSZ resolution")
                continue
            terminal = resolution[
                "terminal_projective_multiplicity_vector"
            ]
            if (
                int(resolution["projective_dimension_lower_bound"]) != 6
                or resolution["finite_at_projective"] is not None
                or len(vectors) != 7
                or terminal != vectors[-1]
                or not any(map(int, terminal))
            ):
                raise RuntimeError("invalid sixth GSZ projective term")
            terminal_totals[0] += int(terminal[0])
            terminal_totals[1] += int(terminal[1])

    expected_closures = {"global_dimension_greater_than_5": total_work}
    expected_closure_weights = {
        "global_dimension_greater_than_5": total_weight
    }
    if (
        qpa_payload["counts"]["closure_class_distribution"]
        != expected_closures
        or qpa_payload["counts"]["closure_raw_tail_weight_distribution"]
        != expected_closure_weights
        or qpa_payload.get("terminal_projective_multiplicity_totals")
        != terminal_totals
    ):
        raise RuntimeError("QPA closure distribution changed")
    return {
        "checked_filtered_orbits": total_work,
        "checked_raw_tail_weight": total_weight,
        "terminal_projective_multiplicity_totals": terminal_totals,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--capacity", required=True, type=Path)
    parser.add_argument("--staged", required=True, type=Path)
    parser.add_argument("--shard-directory", required=True, type=Path)
    parser.add_argument("--summary", required=True, type=Path)
    parser.add_argument("--qpa", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    started = time.perf_counter()

    capacity = json.loads(args.capacity.read_text())
    staged_payload = json.loads(args.staged.read_text())
    summary = json.loads(args.summary.read_text())
    if (
        summary.get("schema") != SUMMARY_SCHEMA
        or summary.get("complete") is not True
        or summary["scope"]["label"] != P79.label
    ):
        raise RuntimeError("incomplete or incompatible audit source")
    sources, staged = validate_cover(capacity, staged_payload)

    rows = []
    for orbit in range(1, 201):
        rows.append(
            audit_shard(
                action_shard_path(args.shard_directory, orbit),
                orbit,
                sources[orbit],
                staged[orbit],
            )
        )
        if orbit % 25 == 0:
            print(
                json.dumps(
                    {
                        "audited_orbits": orbit,
                        "residual_filtered_orbits": sum(
                            int(row["residual_filtered_orbits"])
                            for row in rows
                        ),
                        "seconds": time.perf_counter() - started,
                    }
                ),
                flush=True,
            )

    aggregate = {
        "homogeneous_orbits": len(rows),
        "raw_tails": sum(int(row["raw_tails"]) for row in rows),
        "ideal_classes": sum(int(row["ideal_classes"]) for row in rows),
        "action_generators": sum(
            int(row["action_generators"]) for row in rows
        ),
        "filtered_orbits": sum(
            int(row["filtered_orbits"]) for row in rows
        ),
        "closed_filtered_orbits": sum(
            int(row["closed_filtered_orbits"]) for row in rows
        ),
        "closed_raw_tails": sum(
            int(row["raw_tails"]) - int(row["residual_raw_tails"])
            for row in rows
        ),
        "residual_filtered_orbits": sum(
            int(row["residual_filtered_orbits"]) for row in rows
        ),
        "residual_raw_tails": sum(
            int(row["residual_raw_tails"]) for row in rows
        ),
        "classification_calls": sum(
            int(row["classification_calls"]) for row in rows
        ),
        "classification_calls_avoided": sum(
            int(row["classification_calls_avoided"]) for row in rows
        ),
        "direct_ideal_checks": sum(
            int(row["direct_ideal_checks"]) for row in rows
        ),
        "saorin_no_proper_subrelation_checks": sum(
            int(row["saorin_no_proper_subrelation_checks"])
            for row in rows
        ),
    }
    summary_counts = summary["counts"]
    comparisons = {
        "requested_homogeneous_orbits": aggregate["homogeneous_orbits"],
        "completed_homogeneous_orbits": aggregate["homogeneous_orbits"],
        "exact_target_raw_tails": aggregate["raw_tails"],
        "equal_ideal_classes": aggregate["ideal_classes"],
        "available_action_generators": aggregate["action_generators"],
        "filtered_isomorphism_orbits": aggregate["filtered_orbits"],
        "closed_after_filtered_transport": aggregate["closed_raw_tails"],
        "structurally_closed_filtered_orbits": aggregate[
            "closed_filtered_orbits"
        ],
        "qpa_residual_filtered_orbits": aggregate[
            "residual_filtered_orbits"
        ],
        "qpa_residual_raw_tails": aggregate["residual_raw_tails"],
        "structural_classification_calls": aggregate[
            "classification_calls"
        ],
        "structural_classification_calls_avoided_by_transport": aggregate[
            "classification_calls_avoided"
        ],
        "direct_transformed_ideal_checks": aggregate[
            "direct_ideal_checks"
        ],
    }
    for key, expected in comparisons.items():
        if int(summary_counts[key]) != expected:
            raise RuntimeError(f"summary aggregate {key} changed")
    if aggregate["raw_tails"] != int(
        staged_payload["counts"]["terminal_flat_raw_tails"]
    ):
        raise RuntimeError("full tail aggregate changed")
    if int(summary_counts["remaining_homogeneous_orbits"]) != 0:
        raise RuntimeError("action summary still has remaining orbits")

    witness_categories = collections.Counter()
    for row in rows:
        witness_categories.update(row["witness_categories"])
    qpa_counts = verify_qpa(args.qpa, rows, sources)
    output = {
        "schema": "rank-two-dimension25-p79-gf2-verification-v1",
        "status": "verified-computationally",
        "complete": True,
        "scope": {
            "label": P79.label,
            "field": "GF(2)",
            "all_200_homogeneous_orbits": True,
            "all_terminal_flat_tails": True,
        },
        "sources": {
            "capacity": str(args.capacity),
            "staged": str(args.staged),
            "shard_directory": str(args.shard_directory),
            "summary": str(args.summary),
            "qpa": str(args.qpa),
        },
        "checks": {
            "capacity_scope_and_orbit_stabilizers": True,
            "minimal_relations_and_tail_slots_reconstructed": True,
            "stagewise_prefix_count_recurrences": True,
            "exact_equality_class_tail_partitions": True,
            "generator_bijections": True,
            "direct_defining_ideal_targets_recomputed": True,
            "components_recomputed_from_generator_permutations": True,
            "component_tails_reconstructed_from_equality_classes": True,
            "lazy_witness_scan_prefixes_recomputed": True,
            "residual_components_exhaustively_reclassified": True,
            "saorin_no_proper_subrelation_adequacy": True,
            "aggregate_counts_recomputed": True,
            "qpa_residual_union_and_sixth_terms": True,
        },
        "counts": aggregate,
        "qpa_counts": qpa_counts,
        "witness_category_distribution": dict(
            sorted(witness_categories.items())
        ),
        "orbit_summaries": rows,
        "software": {"python": platform.python_version()},
        "seconds": time.perf_counter() - started,
        "command": "uv run python " + shlex.join(sys.argv),
    }
    temporary = args.output.with_name(args.output.name + ".tmp")
    temporary.write_text(json.dumps(output, indent=2) + "\n")
    temporary.replace(args.output)
    print(json.dumps(output["counts"]), flush=True)


if __name__ == "__main__":
    main()
