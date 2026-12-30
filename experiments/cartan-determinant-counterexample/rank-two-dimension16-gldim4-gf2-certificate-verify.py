#!/usr/bin/env python3
"""Verify the grouped dimension-16 GF(2), gldim>4 certificate.

The default mode checks only the compact certificate.  The optional
``--legacy-cross-check`` mode re-extracts it from the five stored legacy JSON
artifacts and compares every field.  Neither mode imports or calls QPA.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Iterable


EXPECTED_ZERO_CATEGORIES = [
    "m0_functional",
    "m1_invertible_reopened",
    "m1_invertible_simultaneous_grading",
    "m1_rank1_common_radical",
    "m2_regular_both_raw_rank_two_reopened",
    "m2_regular_kappa_recurrence",
    "m2_singular_common_radical",
]
EXPECTED_ZERO_LABELED_COUNTS = [6, 336, 96, 450, 1044, 6380, 1152]
EXPECTED_ZERO_COMPONENT_COUNTS = [3, 38, 10, 44, 185, 1098, 200]
EXPECTED_ZERO_STATUSES = [
    "bounded_unresolved_growth",
    "infinite_global_dimension_certified",
]
EXPECTED_BOTH_CATEGORIES = [
    "m1_rank1",
    "m1_rank2",
    "m2_regular",
    "m2_singular",
]
EXPECTED_BOTH_FILTERS = [
    "none",
    "coupled_gauge_zero_tail_reachable",
    "equivalent_exact_top_test_hit",
    "graph_free_singular_nonzero_tail_recurrence",
    "graph_free_singular_zero_tail_common_radical_recurrence",
]
EXPECTED_BOTH_OUTCOMES = [
    "bounded_unresolved",
    "infinite_gldim_positive_grading_certificate",
    "infinite_gldim_recurrence_certified",
    "infinite_gldim_saorin_guard_certificate",
]
EXPECTED_WITNESS_KINDS = [
    "zero_tail",
    "top_test_hit",
    "graph_free_singular",
]
EXPECTED_ORIENTATIONS = ["common_left", "common_right"]
EXPECTED_VALIDATION = {
    "dimension": 16,
    "cartan_matrix": [[3, 4], [4, 5]],
    "loewy_length": 5,
    "is_admissible": True,
}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def flatten_ids(groups: Iterable[dict[str, Any]]) -> list[int]:
    return [
        int(representative_id)
        for group in groups
        for representative_id in group["representative_ids"]
    ]


def require_exact_partition(
    groups: dict[str, set[int]],
    universe: set[int],
    *,
    label: str,
) -> None:
    seen: set[int] = set()
    for name, members in groups.items():
        overlap = seen & members
        if overlap:
            raise RuntimeError(
                f"{label}: {name} overlaps a prior class at {min(overlap)}"
            )
        seen |= members
    require(
        seen == universe,
        f"{label}: partition misses {len(universe - seen)} and adds "
        f"{len(seen - universe)} representatives",
    )


def gf2_rank(vectors: Iterable[int]) -> int:
    pivots: dict[int, int] = {}
    for value in vectors:
        value = int(value)
        while value:
            pivot = value.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = value
                break
            value ^= pivots[pivot]
    return len(pivots)


def gf2_span(vectors: Iterable[int]) -> set[int]:
    answer = {0}
    for vector in vectors:
        answer |= {value ^ int(vector) for value in tuple(answer)}
    return answer


def verify_q_basis(q_basis: tuple[int, int, int], *, label: str) -> None:
    require(
        all(0 < value < 512 for value in q_basis),
        f"{label}: Q basis leaves the nine-bit ambient space",
    )
    require(gf2_rank(q_basis) == 3, f"{label}: Q basis is dependent")
    require(1 in gf2_span(q_basis), f"{label}: Q does not contain z=1")


def verify_resolution_groups(
    groups: list[dict[str, Any]],
    expected_ids: set[int],
    *,
    label: str,
) -> set[int]:
    ids = flatten_ids(groups)
    require(
        len(ids) == len(set(ids)),
        f"{label}: a representative occurs in two resolution groups",
    )
    require(set(ids) == expected_ids, f"{label}: resolution IDs changed")
    for group_index, group in enumerate(groups):
        rows = group["rows"]
        require(rows, f"{label}: resolution group {group_index} is empty")
        require(
            all(
                len(row) == 6
                and row[0] in (0, 1)
                and row[1] in (4, 5)
                and row[2] >= 0
                and row[3] >= 0
                and isinstance(row[4], bool)
                and isinstance(row[5], bool)
                for row in rows
            ),
            f"{label}: malformed resolution row",
        )
        omega4_simples = {
            row[0]
            for row in rows
            if row[1] == 4 and row[4] is False and row[5] is False
        }
        omega5_simples = {
            row[0] for row in rows if row[1] == 5 and row[4] is False
        }
        require(
            bool(omega4_simples & omega5_simples),
            f"{label}: group {group_index} lacks one simple with both a "
            "direct nonprojective Omega4 and a nonzero Omega5",
        )
    return set(ids)


def verify_metadata(certificate: dict[str, Any]) -> None:
    require(certificate["schema_version"] == 1, "unsupported schema version")
    metadata = certificate["metadata"]
    require(metadata["field"] == "GF(2)", "certificate field is not GF(2)")
    require(metadata["dimension"] == 16, "certificate dimension is not 16")
    require(
        metadata["cartan_matrix"] == [[3, 4], [4, 5]],
        "certificate Cartan matrix changed",
    )
    require(
        metadata["module_side"] == "right modules",
        "certificate module side changed",
    )
    require(
        metadata["engine"] == "qpa-rust Python binding 0.1.0",
        "certificate QPA version changed",
    )
    require(
        metadata["conclusion"] == "global_dimension_greater_than_4",
        "certificate conclusion changed",
    )
    require(
        len(metadata["legacy_sources"]) == 5,
        "certificate must identify five legacy sources",
    )
    require(
        all(source["stored_bytes"] > 0 for source in metadata["legacy_sources"]),
        "a legacy source has no recorded size",
    )


def verify_zero_tail(certificate: dict[str, Any]) -> dict[str, int]:
    data = certificate["aker_7_6_zero_large_tail"]
    require(
        data["category_codes"] == EXPECTED_ZERO_CATEGORIES,
        "zero-tail category codes changed",
    )
    require(
        data["legacy_qpa_status_codes"] == EXPECTED_ZERO_STATUSES,
        "zero-tail QPA status codes changed",
    )
    require(
        data["labeled_category_counts"] == EXPECTED_ZERO_LABELED_COUNTS,
        "zero-tail labeled category counts changed",
    )
    require(
        data["component_category_counts"] == EXPECTED_ZERO_COMPONENT_COUNTS,
        "zero-tail component category counts changed",
    )
    require(
        sum(data["labeled_category_counts"]) == 9464,
        "zero-tail labeled partition does not total 9,464",
    )
    require(
        sum(data["component_category_counts"]) == 1578,
        "zero-tail component partition does not total 1,578",
    )
    counts = data["counts"]
    require(
        counts
        == {
            "all_tight_labeled_points": 9464,
            "all_simultaneous_components": 1578,
            "theory_closed_components": 1355,
            "qpa_residual_labeled_points": 1380,
            "qpa_residual_components": 223,
            "qpa_bounded_legacy_status": 205,
            "qpa_recurrence_legacy_status": 18,
        },
        "zero-tail headline counts changed",
    )
    require(
        counts["theory_closed_components"]
        + counts["qpa_residual_components"]
        == counts["all_simultaneous_components"],
        "zero-tail theory/QPA partition is not exhaustive",
    )
    require(
        data["common_qpa_validation"] == EXPECTED_VALIDATION,
        "zero-tail QPA validation changed",
    )

    representatives = data["representatives"]
    require(len(representatives) == 223, "zero-tail representative count changed")
    require(
        [row[0] for row in representatives] == list(range(223)),
        "zero-tail component indices are not consecutive",
    )
    require(
        all(len(row) == 7 for row in representatives),
        "zero-tail representative schema changed",
    )
    for row in representatives:
        component_index, q0, q1, q2, orbit_size, category, status = row
        verify_q_basis(
            (q0, q1, q2),
            label=f"zero-tail component {component_index}",
        )
        require(orbit_size > 0, "zero-tail component has zero orbit size")
        require(
            0 <= category < len(EXPECTED_ZERO_CATEGORIES),
            "zero-tail category code out of range",
        )
        require(
            0 <= status < len(EXPECTED_ZERO_STATUSES),
            "zero-tail status code out of range",
        )
    require(
        len({tuple(row[1:4]) for row in representatives}) == 223,
        "zero-tail Q representatives are not distinct",
    )
    require(
        sum(row[4] for row in representatives) == 1380,
        "zero-tail residual orbit sizes do not total 1,380",
    )
    category_counts = Counter(row[5] for row in representatives)
    require(
        category_counts == Counter({1: 38, 4: 185}),
        "zero-tail residual category partition changed",
    )
    status_counts = Counter(row[6] for row in representatives)
    require(
        status_counts == Counter({0: 205, 1: 18}),
        "zero-tail legacy QPA status partition changed",
    )

    all_ids = set(range(223))
    witness_ids = verify_resolution_groups(
        data["resolution_witness_groups"],
        all_ids,
        label="zero-tail",
    )
    require(
        sorted(
            len(group["representative_ids"])
            for group in data["resolution_witness_groups"]
        )
        == [18, 38, 167],
        "zero-tail resolution signature counts changed",
    )

    recurrence_groups = data["legacy_recurrence_summary_groups"]
    recurrence_ids = set(flatten_ids(recurrence_groups))
    require(
        len(recurrence_groups) == 1 and len(recurrence_ids) == 18,
        "zero-tail recurrence summary partition changed",
    )
    require(
        recurrence_ids == {row[0] for row in representatives if row[6] == 1},
        "zero-tail recurrence summaries do not match legacy statuses",
    )
    summary = recurrence_groups[0]["summary"]
    require(
        summary == [1, 1, 3, 2, [4, 4], [19, 22], True],
        "zero-tail recurrence summary changed",
    )
    require(witness_ids == all_ids, "zero-tail witness coverage is incomplete")
    return {
        "components": len(representatives),
        "theory_closed": counts["theory_closed_components"],
        "direct_omega_witnesses": len(witness_ids),
    }


def verify_structural_witnesses(
    data: dict[str, Any],
    representatives: list[list[int]],
) -> dict[str, set[int]]:
    require(
        data["structural_witness_kind_codes"] == EXPECTED_WITNESS_KINDS,
        "both-tail structural witness codes changed",
    )
    witnesses = data["structural_witnesses"]
    require(
        all(len(row) == 18 for row in witnesses),
        "both-tail structural witness schema changed",
    )
    by_kind: dict[int, set[int]] = defaultdict(set)
    seen_pairs: set[tuple[int, int]] = set()
    for row in witnesses:
        (
            orbit_index,
            kind,
            group_index,
            x0,
            x1,
            x2,
            y0,
            y1,
            y2,
            q0,
            q1,
            q2,
            tail,
            category,
            top_safe,
            q_index,
            tail_index,
            state,
        ) = row
        require(0 <= orbit_index < 7561, "witness orbit index out of range")
        require(
            0 <= kind < len(EXPECTED_WITNESS_KINDS),
            "witness kind code out of range",
        )
        require(
            (orbit_index, kind) not in seen_pairs,
            "duplicate witness kind for one orbit",
        )
        seen_pairs.add((orbit_index, kind))
        by_kind[kind].add(orbit_index)
        require(0 <= group_index < 96, "witness group index out of range")
        require(
            gf2_rank((x0, x1, x2)) == gf2_rank((y0, y1, y2)) == 3,
            "witness change matrix is singular",
        )
        verify_q_basis((q0, q1, q2), label=f"witness orbit {orbit_index}")
        require(0 <= tail < 512, "witness target tail is not nine-bit")
        require(
            0 <= category < len(EXPECTED_BOTH_CATEGORIES),
            "witness target category code out of range",
        )
        require(isinstance(top_safe, bool), "witness top_safe is not Boolean")
        require(0 <= tail_index < 64, "witness tail index out of range")
        require(state == q_index * 64 + tail_index, "witness state encoding changed")
        if kind == 0:
            require(tail == 0 and tail_index == 0, "zero-tail witness is nonzero")
        elif kind == 1:
            require(top_safe is False, "top-test witness is top-safe")
        else:
            require(
                category == EXPECTED_BOTH_CATEGORIES.index("m2_singular"),
                "graph-free witness is not in the singular-pencil category",
            )

    require(
        {kind: len(ids) for kind, ids in by_kind.items()}
        == {0: 1669, 1: 124, 2: 48},
        "structural witness counts changed",
    )
    filter_by_id = {row[0]: row[8] for row in representatives}
    filter_ids = {
        code: {orbit_id for orbit_id, value in filter_by_id.items() if value == code}
        for code in range(len(EXPECTED_BOTH_FILTERS))
    }
    graph_ids = by_kind[2]
    require(
        graph_ids == filter_ids[3] | filter_ids[4],
        "graph-free witnesses do not match graph structural filters",
    )
    require(
        filter_ids[2] == by_kind[1] - graph_ids,
        "selected top-test filters do not follow graph-first priority",
    )
    require(
        filter_ids[1] == by_kind[0] - by_kind[1] - graph_ids,
        "selected zero-tail filters do not follow graph/top priority",
    )
    require(
        filter_ids[0].isdisjoint(by_kind[0] | by_kind[1] | by_kind[2]),
        "an unfiltered orbit carries a structural witness",
    )

    require(
        data["graph_free_orientation_codes"] == EXPECTED_ORIENTATIONS,
        "graph-free orientation codes changed",
    )
    orientations = data["graph_free_orientation_records"]
    require(
        {row[0] for row in orientations} == graph_ids,
        "orientation records do not cover graph-free witnesses",
    )
    require(
        Counter(row[1] for row in orientations) == Counter({0: 24, 1: 24}),
        "graph-free orientation split changed",
    )
    return {
        "zero": by_kind[0],
        "top": by_kind[1],
        "graph": by_kind[2],
    }


def verify_both_tail(certificate: dict[str, Any]) -> dict[str, int]:
    data = certificate["aker_7_5_nonzero_large_tail"]
    require(
        data["category_codes"] == EXPECTED_BOTH_CATEGORIES,
        "both-tail category codes changed",
    )
    require(
        data["structural_filter_codes"] == EXPECTED_BOTH_FILTERS,
        "both-tail structural filter codes changed",
    )
    require(
        data["legacy_qpa_outcome_codes"] == EXPECTED_BOTH_OUTCOMES,
        "both-tail QPA outcome codes changed",
    )
    require(
        data["common_qpa_validation"] == EXPECTED_VALIDATION,
        "both-tail QPA validation changed",
    )

    representatives = data["representatives"]
    require(len(representatives) == 7561, "both-tail orbit count changed")
    require(
        [row[0] for row in representatives] == list(range(7561)),
        "both-tail orbit indices are not consecutive",
    )
    require(
        all(len(row) == 10 for row in representatives),
        "both-tail representative schema changed",
    )
    for row in representatives:
        (
            orbit_index,
            q0,
            q1,
            q2,
            tail,
            category,
            full_size,
            scoped_size,
            structural_filter,
            outcome,
        ) = row
        q_basis = (q0, q1, q2)
        verify_q_basis(q_basis, label=f"both-tail orbit {orbit_index}")
        require(0 < tail < 512, "both-tail representative has zero/invalid tail")
        require(
            tail not in gf2_span(q_basis),
            "both-tail representative tail lies in Q",
        )
        require(
            0 <= category < len(EXPECTED_BOTH_CATEGORIES),
            "both-tail category code out of range",
        )
        require(
            full_size > 0 and 96 % full_size == 0,
            "both-tail full orbit size does not divide 96",
        )
        require(
            0 < scoped_size <= full_size,
            "both-tail scoped orbit size is invalid",
        )
        require(
            0 <= structural_filter < len(EXPECTED_BOTH_FILTERS),
            "both-tail structural filter code out of range",
        )
        require(
            (outcome == -1) == (structural_filter != 0),
            "both-tail outcome/filter linkage changed",
        )
        require(
            outcome == -1 or 0 <= outcome < len(EXPECTED_BOTH_OUTCOMES),
            "both-tail QPA outcome code out of range",
        )

    require(
        len({tuple(row[1:5]) for row in representatives}) == 7561,
        "both-tail representatives are not distinct",
    )
    require(
        sum(row[6] for row in representatives) == 642560,
        "both-tail full orbit weights do not total 642,560",
    )
    require(
        sum(row[7] for row in representatives) == 628338,
        "both-tail scoped orbit weights do not total 628,338",
    )
    require(
        Counter(row[5] for row in representatives)
        == Counter({0: 794, 1: 372, 2: 5067, 3: 1328}),
        "both-tail category orbit counts changed",
    )
    require(
        Counter(row[8] for row in representatives)
        == Counter({0: 5826, 1: 1575, 2: 112, 3: 46, 4: 2}),
        "both-tail structural filter counts changed",
    )
    require(
        Counter(row[9] for row in representatives)
        == Counter({-1: 1735, 0: 4585, 1: 856, 2: 372, 3: 13}),
        "both-tail QPA outcome counts changed",
    )

    all_ids = set(range(7561))
    qpa_ids = {row[0] for row in representatives if row[8] == 0}
    structural_ids = all_ids - qpa_ids
    require(
        len(qpa_ids) == 5826 and len(structural_ids) == 1735,
        "both-tail QPA/structural partition changed",
    )

    verify_structural_witnesses(data, representatives)
    zero_route_ids = {row[0] for row in representatives if row[8] == 1}
    selected_zero_witnesses = {
        row[0]: row
        for row in data["structural_witnesses"]
        if row[1] == 0 and row[0] in zero_route_ids
    }
    require(
        set(selected_zero_witnesses) == zero_route_ids,
        "selected zero-tail routes do not have unique zero-tail witnesses",
    )
    zero_residual_spaces = {
        frozenset(gf2_span(row[1:4]))
        for row in certificate["aker_7_6_zero_large_tail"][
            "representatives"
        ]
    }
    residual_target_spaces = [
        frozenset(gf2_span(row[9:12]))
        for row in selected_zero_witnesses.values()
        if frozenset(gf2_span(row[9:12])) in zero_residual_spaces
    ]
    require(
        len(residual_target_spaces) == 223
        and set(residual_target_spaces) == zero_residual_spaces
        and len(set(residual_target_spaces)) == len(residual_target_spaces),
        "zero-tail structural routes do not link bijectively to all 223 "
        "residual zero-tail QPA components",
    )
    zero_theory_routes = len(zero_route_ids) - len(residual_target_spaces)
    require(
        zero_theory_routes == 1352,
        "zero-tail routes to theory-closed components changed",
    )

    outcome_ids = {
        code: {row[0] for row in representatives if row[9] == code}
        for code in range(len(EXPECTED_BOTH_OUTCOMES))
    }
    omega_ids = set(flatten_ids(data["resolution_witness_groups"]))
    require(
        len(omega_ids) == 4955,
        "both-tail direct Omega witness count is not 4,955",
    )
    verify_resolution_groups(
        data["resolution_witness_groups"],
        omega_ids,
        label="both-tail",
    )
    require(
        sorted(
            len(group["representative_ids"])
            for group in data["resolution_witness_groups"]
        )
        == [804, 4151],
        "both-tail resolution signature counts changed",
    )
    require(
        len(omega_ids & outcome_ids[0]) == 4585
        and len(omega_ids & outcome_ids[2]) == 370,
        "both-tail Omega witness outcomes changed",
    )

    weight_records = data["positive_weight_records"]
    weight_ids = {int(row[0]) for row in weight_records}
    require(
        len(weight_records) == len(weight_ids) == 856,
        "both-tail positive weight record count changed",
    )
    require(
        all(len(row) == 7 and all(value > 0 for value in row[1:]) for row in weight_records),
        "both-tail positive weight payload changed",
    )
    require(
        weight_ids == outcome_ids[1],
        "positive weights do not match positive-grading outcomes",
    )

    guard_records = data["saorin_guard_records"]
    guard_ids = {int(row[0]) for row in guard_records}
    require(
        len(guard_records) == len(guard_ids) == 13,
        "both-tail guard record count changed",
    )
    require(guard_ids == outcome_ids[3], "guards do not match guard outcomes")
    for orbit_id, sequence in guard_records:
        require(sequence, f"orbit {orbit_id} has an empty Saorin guard")
        for step in sequence:
            weight = step["nonnegative_integral_weight"]
            require(
                len(weight) == 6 and all(value >= 0 for value in weight),
                f"orbit {orbit_id} has a malformed guard weight",
            )
            require(
                step["removed_positive_weight_generators"],
                f"orbit {orbit_id} has a guard step removing nothing",
            )

    chain_groups = data["legacy_chain_recurrence_groups"]
    chain_ids = set(flatten_ids(chain_groups))
    require(
        len(chain_groups) == 1 and len(chain_ids) == 370,
        "both-tail chain recurrence partition changed",
    )
    require(
        chain_ids == omega_ids & outcome_ids[2],
        "chain recurrences do not match recurrence outcomes with traces",
    )
    require(
        chain_groups[0]["recurrences"]
        == [[1, 1, 3, [4, 4], [19, 22], True]],
        "both-tail chain recurrence signature changed",
    )

    cycle_records = data["cycle_records"]
    cycle_ids = {int(row[0]) for row in cycle_records}
    require(
        len(cycle_records) == len(cycle_ids) == 2,
        "both-tail direct-cycle record count changed",
    )
    require(
        cycle_ids == outcome_ids[2] - chain_ids,
        "direct cycles do not complete recurrence outcomes",
    )
    for orbit_id, side, cycle in cycle_records:
        require(side in ("direct", "opposite"), "unknown cycle module side")
        require(
            cycle["status"] == "cycle_certified"
            and cycle["access_and_cycle_edges_reverified_as_direct_summands"]
            is True
            and cycle["cycle_edges_reverified_as_direct_summands"] is True,
            f"orbit {orbit_id} cycle is not fully reverified",
        )

    require_exact_partition(
        {
            "direct_omega": omega_ids,
            "positive_weight": weight_ids,
            "saorin_guard": guard_ids,
            "direct_cycle": cycle_ids,
        },
        qpa_ids,
        label="both-tail QPA proof modalities",
    )

    audit = data["independent_audit"]
    require(
        audit["reproduced_counts"] == data["counts"],
        "independent audit counts do not match the certificate",
    )
    analytic = audit["analytic_and_scope_checks"]
    require(
        analytic["gaussian_binomial_three_planes_containing_z"] == 10795
        and analytic["retained_tight_m1_m2_Q"] == 10040
        and analytic["nonzero_cosets_per_Q"] == 63
        and analytic["raw_nonzero_tail_states"] == 632520
        and analytic["top_safe_nonzero_tail_states"] == 628338,
        "independent analytic/scope counts changed",
    )
    affine = audit["affine_action_checks"]
    require(
        affine["normalized_group_order"] == 96
        and affine["ordered_cocycle_pairs_checked"] == 9216
        and affine["state_composition_checks"] == 36864,
        "independent affine-action checks changed",
    )
    require(
        sum(affine["correction_distribution"].values()) == 96
        and set(affine["correction_distribution"].values()) == {6},
        "affine correction distribution changed",
    )
    emitted = audit["emitted_record_audit"]
    require(
        emitted["verified_emitted_orbits"] == 7561
        and emitted["verified_witness_counts"]
        == {"zero": 1669, "top": 124, "graph": 48}
        and emitted["graph_free_orientation_counts"]
        == {"common_left": 24, "common_right": 24},
        "independent emitted-record audit changed",
    )
    require(
        audit["mixed_graph_free_zero_and_nonzero_tail_orbits"] == 2,
        "mixed graph-free orbit count changed",
    )

    category_filter_counts = Counter(
        f"{EXPECTED_BOTH_CATEGORIES[row[5]]}::"
        f"{EXPECTED_BOTH_FILTERS[row[8]]}"
        for row in representatives
    )
    require(
        dict(sorted(category_filter_counts.items()))
        == dict(sorted(audit["structural_filter_by_category"].items())),
        "independent structural-filter-by-category table changed",
    )

    counts = data["counts"]
    require(
        counts["all_nonzero_tail_lines_before_top_tests"] == 632520
        and counts["top_safe_nonzero_tail_presentations"] == 628338
        and counts["coupled_full_presentation_orbits"] == 7561
        and counts["tight_m1_m2_Q_spaces"] == 10040,
        "both-tail headline counts changed",
    )
    return {
        "orbits": len(representatives),
        "structural": len(structural_ids),
        "zero_tail_theory_routes": zero_theory_routes,
        "zero_tail_qpa_routes": len(residual_target_spaces),
        "top_test_hits": 112,
        "graph_free_recurrences": 48,
        "qpa": len(qpa_ids),
        "direct_omega_witnesses": len(omega_ids),
        "positive_weights": len(weight_ids),
        "guards": len(guard_ids),
        "cycles": len(cycle_ids),
    }


def legacy_cross_check(
    certificate: dict[str, Any],
    *,
    root: Path,
) -> None:
    builder_path = Path(__file__).with_name(
        "rank-two-dimension16-gldim4-gf2-certificate-build.py"
    )
    spec = importlib.util.spec_from_file_location(
        "dimension16_gldim4_certificate_builder",
        builder_path,
    )
    require(
        spec is not None and spec.loader is not None,
        "could not load certificate builder",
    )
    sys.dont_write_bytecode = True
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    rebuilt = module.build_certificate(
        root,
        generated_at=certificate["metadata"]["generated_at"],
    )
    require(
        rebuilt == certificate,
        "certificate differs from a fresh exact legacy extraction",
    )


def main() -> None:
    default_root = Path(__file__).resolve().parents[2]
    default_certificate = default_root / (
        "data/cartan-determinant-counterexample/"
        "rank-two-dimension16-gldim4-gf2-certificate.json"
    )
    parser = argparse.ArgumentParser()
    parser.add_argument("--certificate", type=Path, default=default_certificate)
    parser.add_argument("--root", type=Path, default=default_root)
    parser.add_argument("--legacy-cross-check", action="store_true")
    args = parser.parse_args()

    started = time.perf_counter()
    certificate = json.loads(args.certificate.read_text(encoding="utf-8"))
    verify_metadata(certificate)
    zero = verify_zero_tail(certificate)
    both = verify_both_tail(certificate)
    quick_seconds = time.perf_counter() - started

    legacy_seconds = None
    if args.legacy_cross_check:
        legacy_started = time.perf_counter()
        legacy_cross_check(certificate, root=args.root)
        legacy_seconds = time.perf_counter() - legacy_started

    print(
        "verified Aker=(7,6): "
        f"{zero['theory_closed']} theory-closed + "
        f"{zero['components']} direct Omega witnesses"
    )
    print(
        "verified Aker=(7,5): "
        f"{both['structural']} structural/routed + "
        f"{both['qpa']} QPA-result orbits"
    )
    print(
        "verified structural split: "
        f"{both['zero_tail_theory_routes']} zero-tail theory + "
        f"{both['zero_tail_qpa_routes']} zero-tail QPA links + "
        f"{both['top_test_hits']} top tests + "
        f"{both['graph_free_recurrences']} graph recurrences"
    )
    print(
        "verified QPA proof modalities: "
        f"{both['direct_omega_witnesses']} direct Omega, "
        f"{both['positive_weights']} weights, "
        f"{both['guards']} guards, {both['cycles']} cycles"
    )
    print(f"certificate verification seconds: {quick_seconds:.3f}")
    if legacy_seconds is not None:
        print(f"legacy extraction cross-check seconds: {legacy_seconds:.3f}")
    print("verified exact GF(2) dimension-16 conclusion: gldim > 4")


if __name__ == "__main__":
    main()
