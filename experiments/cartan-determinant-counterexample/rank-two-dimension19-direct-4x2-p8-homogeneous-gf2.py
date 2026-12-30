#!/usr/bin/env python3
"""Exact direct-(4,2) P8 homogeneous census over GF(2).

This experiment uses only the maintained ``lib.cartan_rank_two`` API.
It first decomposes the nonzero cubic tensors into arrow-change orbits, then
enumerates the P8 flags over each cubic representative.  Pilot mode benchmarks
exact stabilizer actions on a bounded number of orbits.  Full mode performs the
complete homogeneous quotient and records the raw higher-tail and arrow-gauge
dimensions of every representative.
"""

from __future__ import annotations

import argparse
import json
import math
import resource
import sys
import time
from collections import Counter
from functools import lru_cache
from pathlib import Path


ROOT = next(
    candidate
    for candidate in Path(__file__).resolve().parents
    if (candidate / "pyproject.toml").is_file()
    and (candidate / "lib/cartan_rank_two").is_dir()
)
AUDIT = (
    ROOT
    / "data/cartan-determinant-counterexample/"
    "rank-two-dimension19-profile-audit.json"
)
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    GF2BipartiteCubicLineContext,
    gf2_bipartite_arrow_lift_gauge_basis,
    gf2_bipartite_tail_slots,
    gf2_canonical_basis,
    gf2_complement_basis,
    gf2_is_subspace,
    gf2_minimal_bipartite_relation_layers,
    gf2_standard_basis,
    gf2_subspaces_inside,
    gf2_tensor,
    gf2_tensor_factor_supports,
    gf2_tensor_subspace,
)


ARROWS = (4, 2)
PROFILE_INDEX = 8
EXPECTED_LAYERS = [
    [4, 2],
    [3, 2],
    [3, 1],
    [0, 2],
    [0, 0],
    [0, 0],
    [0, 0],
    [0, 0],
]
EXPECTED_QUADRATIC_RELATION_DIMENSIONS = [5, 6]
EXPECTED_RAW_FLAGS = 429_975
EXPECTED_Q_ORBITS = 21
EXPECTED_NONZERO_Q = (1 << 16) - 1
EXPECTED_CAPACITY_PASSING_Q_ORBITS = 3
EXPECTED_RAW_TAIL_DIMENSION = 12

CONTEXT = GF2BipartiteCubicLineContext(ARROWS)
U_PLANES = gf2_subspaces_inside(CONTEXT.h1[0], 2)
ZERO_LAYER = ((), ())

Layer = tuple[tuple[int, ...], tuple[int, ...]]
Signature = tuple[Layer, ...]


def peak_rss_mib() -> float:
    """Return the current process peak RSS on this Linux campaign host."""

    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0


def serialize_layer(layer: Layer) -> list[list[int]]:
    return [list(layer[0]), list(layer[1])]


def serialize_signature(signature: Signature) -> list[list[list[int]]]:
    return [serialize_layer(layer) for layer in signature]


@lru_cache(maxsize=None)
def rank_one_q_factors(q: int) -> tuple[int, int]:
    """Recover the unique ``q=b tensor u tensor b`` factors over GF(2)."""

    candidates = []
    for b in range(1, 1 << ARROWS[1]):
        for u in range(1, 1 << ARROWS[0]):
            u_tensor_b = gf2_tensor(u, b, ARROWS[1])
            if gf2_tensor(b, u_tensor_b, ARROWS[0] * ARROWS[1]) == q:
                candidates.append((b, u))
    if len(candidates) != 1:
        raise RuntimeError(
            "capacity-passing P8 cubic does not have unique b-u-b factors"
        )
    return candidates[0]


def tensor_subspace_supports(
    space: tuple[int, ...],
    left_dimension: int,
    right_dimension: int,
) -> tuple[tuple[int, ...], tuple[int, ...]]:
    left = []
    right = []
    for value in space:
        value_left, value_right = gf2_tensor_factor_supports(
            value,
            left_dimension,
            right_dimension,
        )
        left.extend(value_left)
        right.extend(value_right)
    return gf2_canonical_basis(left), gf2_canonical_basis(right)


def structural_invariants(signature: Signature) -> dict:
    """Check and measure the rigid rank-one geometry of a valid P8 flag."""

    (e_space, f_space), (p_space, q_space), (w0_space, w1_space) = signature
    if len(q_space) != 1 or w0_space:
        raise RuntimeError("signature is not in the P8 cubic-line form")
    q = q_space[0]
    b, u = rank_one_q_factors(q)

    f_left, l_space = tensor_subspace_supports(
        f_space,
        ARROWS[1],
        ARROWS[0],
    )
    expected_f = gf2_tensor_subspace((b,), l_space, ARROWS[0])
    if f_left != (b,) or len(l_space) != 2 or f_space != expected_f:
        raise RuntimeError("P8 flag does not satisfy F=b tensor L")
    if not gf2_is_subspace((u,), l_space):
        raise RuntimeError("P8 flag does not satisfy u in L")

    expected_w1 = gf2_tensor_subspace((q,), l_space, ARROWS[0])
    if w1_space != expected_w1:
        raise RuntimeError("P8 flag does not satisfy W1=q tensor L")
    forced_p = gf2_canonical_basis(
        gf2_tensor(
            u,
            gf2_tensor(b, value, ARROWS[0]),
            ARROWS[1] * ARROWS[0],
        )
        for value in l_space
    )
    if not gf2_is_subspace(forced_p, p_space):
        raise RuntimeError("P8 flag does not contain u tensor b tensor L in P")

    e0 = gf2_canonical_basis(
        value
        for value in range(1, 1 << ARROWS[0])
        if gf2_is_subspace(
            (gf2_tensor(value, b, ARROWS[1]),),
            e_space,
        )
    )
    e_left, _e_right = tensor_subspace_supports(
        e_space,
        ARROWS[0],
        ARROWS[1],
    )
    if len(e0) not in (2, 3):
        raise RuntimeError("P8 E0 dimension lies outside the structural split")
    return {
        "b": b,
        "u": u,
        "l_space": list(l_space),
        "e0_dimension": len(e0),
        "e_left_support_rank": len(e_left),
    }


def fixed_q_flags(q: int) -> tuple[tuple[Signature, ...], dict]:
    """Enumerate every P8 flag whose start-one cubic line is the fixed ``q``."""

    started = time.monotonic()
    stage: Counter[str] = Counter()
    flags: set[Signature] = set()
    e_q, f_q = CONTEXT.q_supports(q)
    contraction_rank = len(e_q)

    # W1=q tensor L with dim(L)=2 forces twice the first contraction rank
    # into the three-dimensional start-zero cubic quotient.
    if 2 * contraction_rank > 3:
        return (), {
            "capacity_rejected": True,
            "contraction_rank": contraction_rank,
            "elapsed_seconds": time.monotonic() - started,
        }

    for l_space in U_PLANES:
        stage["l_plane_choices"] += 1
        w1_space, f_w1, p_w1 = CONTEXT.degree4_start1_data(q, l_space)
        e_forced = e_q
        f_forced = gf2_canonical_basis((*f_q, *f_w1))
        p_forced = p_w1
        if (
            len(e_forced) > 3
            or len(f_forced) > 2
            or len(p_forced) > 3
        ):
            stage["forced_dimension_rejections"] += 1
            continue

        e_choices = CONTEXT.quadratic_subspaces_containing(e_forced, 3)
        f_choices = CONTEXT.quadratic_subspaces_containing(f_forced, 2)
        stage["e_f_pairs"] += len(e_choices) * len(f_choices)
        for e_space in e_choices:
            for f_space in f_choices:
                universal_p = CONTEXT.universal_start0_cubic_basis(
                    e_space,
                    f_space,
                )
                if not gf2_is_subspace(p_forced, universal_p):
                    stage["cubic_p_capacity_rejections"] += 1
                    continue
                complement = gf2_complement_basis(universal_p, p_forced)
                p_choices = tuple(
                    gf2_canonical_basis((*p_forced, *extra))
                    for extra in gf2_subspaces_inside(
                        complement,
                        3 - len(p_forced),
                    )
                )
                if not p_choices:
                    stage["cubic_p_capacity_rejections"] += 1
                    continue
                stage["valid_e_f_pairs"] += 1
                stage["p_choices"] += len(p_choices)
                for p_space in p_choices:
                    signature = (
                        (e_space, f_space),
                        (p_space, (q,)),
                        ((), w1_space),
                    )
                    if signature in flags:
                        raise RuntimeError("fixed-q P8 flag was duplicated")
                    structural = structural_invariants(signature)
                    stage[
                        f"e0_dimension_{structural['e0_dimension']}_flags"
                    ] += 1
                    stage[
                        "e_left_support_rank_"
                        f"{structural['e_left_support_rank']}_flags"
                    ] += 1
                    flags.add(signature)

    stage["flags"] = len(flags)
    return tuple(sorted(flags)), {
        "capacity_rejected": False,
        "contraction_rank": contraction_rank,
        **dict(stage),
        "elapsed_seconds": time.monotonic() - started,
    }


def enumerate_q_slices() -> tuple[list[dict], list[tuple[int, int, tuple]], dict]:
    """Compute all cubic slices and reproduce the exact weighted raw count."""

    started = time.monotonic()
    q_started = time.monotonic()
    q_records = CONTEXT.q_orbits
    q_orbit_elapsed = time.monotonic() - q_started
    if len(q_records) != EXPECTED_Q_ORBITS:
        raise RuntimeError("the maintained cubic orbit count changed")
    if sum(size for _q, size in q_records) != EXPECTED_NONZERO_Q:
        raise RuntimeError("cubic orbit exhaustion changed")

    rows = []
    realized = []
    weighted_raw_count = 0
    aggregate_stage: Counter[str] = Counter()
    for q_index, (q, q_orbit_size) in enumerate(q_records, start=1):
        flags, stage = fixed_q_flags(q)
        weighted = q_orbit_size * len(flags)
        weighted_raw_count += weighted
        for key, value in stage.items():
            if (
                isinstance(value, int)
                and not isinstance(value, bool)
                and key != "contraction_rank"
            ):
                aggregate_stage[key] += value
        row = {
            "q_orbit_index": q_index,
            "q_representative": q,
            "q_orbit_size": q_orbit_size,
            "q_stabilizer_order_by_orbit_stabilizer": (
                CONTEXT.group_order // q_orbit_size
            ),
            "fixed_q_flag_count": len(flags),
            "weighted_raw_flag_count": weighted,
            "fixed_q_stage": stage,
        }
        rows.append(row)
        if flags:
            realized.append((q, q_orbit_size, flags))

    if weighted_raw_count != EXPECTED_RAW_FLAGS:
        raise RuntimeError(
            f"weighted P8 count {weighted_raw_count} != {EXPECTED_RAW_FLAGS}"
        )
    passing = sum(not row["fixed_q_stage"]["capacity_rejected"] for row in rows)
    if passing != EXPECTED_CAPACITY_PASSING_Q_ORBITS:
        raise RuntimeError("the number of capacity-passing cubic slices changed")
    return rows, realized, {
        "orbit_count": len(q_records),
        "nonzero_tensor_count": EXPECTED_NONZERO_Q,
        "orbit_enumeration_elapsed_seconds": q_orbit_elapsed,
        "realized_slice_count": len(realized),
        "capacity_passing_slice_count": passing,
        "weighted_raw_flag_count": weighted_raw_count,
        "aggregate_fixed_q_stage": dict(aggregate_stage),
        "elapsed_seconds": time.monotonic() - started,
        "peak_rss_mib": peak_rss_mib(),
    }


def explicit_stabilizer(q: int, q_orbit_size: int):
    started = time.monotonic()
    stabilizer = CONTEXT.q_stabilizer(q, (2, 3, 4))
    expected = CONTEXT.group_order // q_orbit_size
    if len(stabilizer) != expected:
        raise RuntimeError("explicit cubic stabilizer has the wrong order")
    return stabilizer, {
        "stabilizer_order": len(stabilizer),
        "expected_order": expected,
        "elapsed_seconds": time.monotonic() - started,
    }


def transformed_orbit(seed: Signature, stabilizer) -> set[Signature]:
    return {
        CONTEXT.transform_signature(seed, actions)
        for _gu, _gv, actions in stabilizer
    }


def pilot_stabilizer_slice(
    q: int,
    q_orbit_size: int,
    flags: tuple[Signature, ...],
    *,
    sample_limit: int,
) -> dict:
    """Benchmark bounded exact fixed-q orbits and estimate a full quotient."""

    started = time.monotonic()
    stabilizer, stabilizer_summary = explicit_stabilizer(q, q_orbit_size)
    universe = set(flags)
    remaining = set(universe)
    samples = []
    action_elapsed = 0.0
    transformations = 0
    covered = 0
    while remaining and len(samples) < sample_limit:
        seed = min(remaining)
        orbit_started = time.monotonic()
        orbit = transformed_orbit(seed, stabilizer)
        orbit_elapsed = time.monotonic() - orbit_started
        if not orbit <= universe:
            raise RuntimeError("cubic stabilizer moved a P8 flag outside its slice")
        if len(stabilizer) % len(orbit):
            raise RuntimeError("fixed-q orbit size does not divide the stabilizer")
        remaining.difference_update(orbit)
        covered += len(orbit)
        transformations += len(stabilizer)
        action_elapsed += orbit_elapsed
        samples.append(
            {
                "sample_index": len(samples) + 1,
                "signature": serialize_signature(seed),
                "fixed_q_orbit_size": len(orbit),
                "homogeneous_stabilizer_order": len(stabilizer) // len(orbit),
                "action_transformations": len(stabilizer),
                "elapsed_seconds": orbit_elapsed,
            }
        )

    if not samples:
        raise RuntimeError("realized cubic slice produced no pilot sample")
    mean_coverage = covered / len(samples)
    projected_additional_orbits = math.ceil(len(remaining) / mean_coverage)
    projected_total_orbits = len(samples) + projected_additional_orbits
    rate = transformations / action_elapsed if action_elapsed else float("inf")
    projected_transformations = projected_total_orbits * len(stabilizer)
    projected_action_seconds = projected_transformations / rate
    pessimistic_transformations = len(flags) * len(stabilizer)
    pessimistic_action_seconds = pessimistic_transformations / rate
    return {
        "q_representative": q,
        "q_orbit_size": q_orbit_size,
        "fixed_q_flag_count": len(flags),
        "stabilizer_construction": stabilizer_summary,
        "sample_count": len(samples),
        "sampled_flag_coverage": covered,
        "sampled_fixed_q_orbits": samples,
        "measured_action_transformations": transformations,
        "measured_action_elapsed_seconds": action_elapsed,
        "measured_transformations_per_second": rate,
        "empirical_mean_orbit_size": mean_coverage,
        "empirical_projected_homogeneous_orbit_count": projected_total_orbits,
        "empirical_projected_action_transformations": projected_transformations,
        "empirical_projected_action_seconds": projected_action_seconds,
        "pessimistic_action_transformations": pessimistic_transformations,
        "pessimistic_action_seconds": pessimistic_action_seconds,
        "elapsed_seconds": time.monotonic() - started,
        "peak_rss_mib": peak_rss_mib(),
    }


def exact_homogeneous_slice(
    q: int,
    q_orbit_size: int,
    flags: tuple[Signature, ...],
) -> tuple[list[dict], dict]:
    """Quotient one realized cubic slice by its exact cubic stabilizer."""

    started = time.monotonic()
    stabilizer, stabilizer_summary = explicit_stabilizer(q, q_orbit_size)
    universe = set(flags)
    remaining = set(universe)
    rows = []
    transformations = 0
    while remaining:
        seed = min(remaining)
        orbit = transformed_orbit(seed, stabilizer)
        transformations += len(stabilizer)
        if not orbit <= universe:
            raise RuntimeError("cubic stabilizer moved a P8 flag outside its slice")
        if len(stabilizer) % len(orbit):
            raise RuntimeError("fixed-q orbit size does not divide the stabilizer")
        full_orbit_size = q_orbit_size * len(orbit)
        if CONTEXT.group_order % full_orbit_size:
            raise RuntimeError("full P8 orbit size does not divide the group")
        rows.append(
            {
                "q_representative": q,
                "q_orbit_size": q_orbit_size,
                "signature_internal": seed,
                "fixed_q_orbit_size": len(orbit),
                "full_group_orbit_size": full_orbit_size,
                "homogeneous_stabilizer_order": (
                    len(stabilizer) // len(orbit)
                ),
            }
        )
        remaining.difference_update(orbit)

    if sum(row["fixed_q_orbit_size"] for row in rows) != len(universe):
        raise RuntimeError("fixed-q homogeneous orbit coverage failed")
    return rows, {
        "q_representative": q,
        "q_orbit_size": q_orbit_size,
        "fixed_q_flag_count": len(flags),
        "homogeneous_orbit_count": len(rows),
        "action_transformations": transformations,
        "stabilizer_construction": stabilizer_summary,
        "elapsed_seconds": time.monotonic() - started,
        "peak_rss_mib": peak_rss_mib(),
    }


def tail_data(signature: Signature) -> dict:
    """Measure the P8 quadratic-to-quartic tail box and cubic-arrow gauge."""

    full_signature = (CONTEXT.h1, *signature, ZERO_LAYER)
    minimal = gf2_minimal_bipartite_relation_layers(full_signature, ARROWS)
    slots = gf2_bipartite_tail_slots(
        full_signature,
        minimal,
        ARROWS,
        relation_degrees=(2, 3),
    )
    gauge_basis = gf2_bipartite_arrow_lift_gauge_basis(
        full_signature,
        ARROWS,
        slots,
    )
    quotient_basis = gf2_complement_basis(
        gf2_standard_basis(len(slots)),
        gauge_basis,
    )
    if len(slots) != EXPECTED_RAW_TAIL_DIMENSION:
        raise RuntimeError("P8 raw tail dimension changed")
    slot_types = Counter(
        f"d{slot.degree}:e{slot.start}->d{slot.target_degree}"
        for slot in slots
    )
    return {
        "minimal_relation_dimensions_by_degree": [
            [len(layer[0]), len(layer[1])] for layer in minimal
        ],
        "raw_tail_dimension": len(slots),
        "tail_slot_type_counts": dict(sorted(slot_types.items())),
        "arrow_gauge_basis": list(gauge_basis),
        "arrow_gauge_rank": len(gauge_basis),
        "tail_quotient_basis": list(quotient_basis),
        "tail_quotient_dimension_before_admissibility": len(quotient_basis),
    }


def load_profile() -> dict:
    audit = json.loads(AUDIT.read_text(encoding="utf-8"))
    profile = next(
        row
        for row in audit["profiles"]["4,2"]
        if row["profile_index"] == PROFILE_INDEX
    )
    if profile["layers"] != EXPECTED_LAYERS:
        raise RuntimeError("canonical direct-(4,2) P8 layers changed")
    if (
        profile["quadratic_relation_dimensions"]
        != EXPECTED_QUADRATIC_RELATION_DIMENSIONS
    ):
        raise RuntimeError("canonical direct-(4,2) P8 relation dimensions changed")
    return profile


def common_header(profile: dict, q_rows: list[dict], q_summary: dict) -> dict:
    return {
        "artifact": "dimension-19-direct-4x2-p8-homogeneous-gf2",
        "field": "GF(2)",
        "direct_arrows": list(ARROWS),
        "profile_index": PROFILE_INDEX,
        "layers": profile["layers"],
        "quadratic_relation_dimensions": profile[
            "quadratic_relation_dimensions"
        ],
        "source_profile_audit": str(AUDIT.relative_to(ROOT)),
        "group_order": CONTEXT.group_order,
        "q_tensor_orbits": {
            "orbit_count": EXPECTED_Q_ORBITS,
            "nonzero_tensor_count": EXPECTED_NONZERO_Q,
            "group_order": CONTEXT.group_order,
        },
        "q_slices": q_rows,
        "q_slice_summary": q_summary,
        "program": str(Path(__file__).relative_to(ROOT)),
    }


def run_pilot(sample_limit: int, gate_seconds: float) -> dict:
    started = time.monotonic()
    profile = load_profile()
    q_rows, realized, q_summary = enumerate_q_slices()
    slice_pilots = [
        pilot_stabilizer_slice(
            q,
            q_orbit_size,
            flags,
            sample_limit=sample_limit,
        )
        for q, q_orbit_size, flags in realized
    ]
    projected_action_seconds = sum(
        row["empirical_projected_action_seconds"] for row in slice_pilots
    )
    stabilizer_seconds = sum(
        row["stabilizer_construction"]["elapsed_seconds"]
        for row in slice_pilots
    )
    projected_full = (
        q_summary["elapsed_seconds"]
        + stabilizer_seconds
        + projected_action_seconds
    )
    pessimistic_action_seconds = sum(
        row["pessimistic_action_seconds"] for row in slice_pilots
    )
    result = common_header(profile, q_rows, q_summary)
    result.update(
        {
            "status": "bounded_homogeneous_stabilizer_pilot",
            "pilot": {
                "sample_limit_per_realized_q_slice": sample_limit,
                "realized_q_slice_count": len(realized),
                "slices": slice_pilots,
            },
            "projection": {
                "gate_seconds": gate_seconds,
                "empirical_projected_full_elapsed_seconds": projected_full,
                "empirical_projected_action_seconds": projected_action_seconds,
                "measured_stabilizer_construction_seconds": stabilizer_seconds,
                "pessimistic_projected_action_seconds": (
                    pessimistic_action_seconds
                ),
                "passes_empirical_gate": projected_full <= gate_seconds,
            },
            "elapsed_seconds": time.monotonic() - started,
            "peak_rss_mib": peak_rss_mib(),
        }
    )
    return result


def run_full(pilot_input: Path, gate_seconds: float) -> dict:
    pilot_path = (
        pilot_input if pilot_input.is_absolute() else ROOT / pilot_input
    ).resolve()
    pilot = json.loads(pilot_path.read_text(encoding="utf-8"))
    projection = pilot["projection"]["empirical_projected_full_elapsed_seconds"]
    if projection > gate_seconds:
        raise RuntimeError(
            f"pilot projection {projection:.3f}s exceeds {gate_seconds:.3f}s gate"
        )

    started = time.monotonic()
    profile = load_profile()
    q_rows, realized, q_summary = enumerate_q_slices()
    internal_rows = []
    slice_summaries = []
    quotient_started = time.monotonic()
    for q, q_orbit_size, flags in realized:
        rows, summary = exact_homogeneous_slice(q, q_orbit_size, flags)
        internal_rows.extend(rows)
        slice_summaries.append(summary)
    quotient_elapsed = time.monotonic() - quotient_started

    if (
        sum(row["full_group_orbit_size"] for row in internal_rows)
        != EXPECTED_RAW_FLAGS
    ):
        raise RuntimeError("full homogeneous P8 orbit weights do not close")

    tail_started = time.monotonic()
    serialized = []
    raw_tail_dimensions: Counter[int] = Counter()
    gauge_ranks: Counter[int] = Counter()
    quotient_dimensions: Counter[int] = Counter()
    e0_orbit_counts: Counter[int] = Counter()
    e0_weighted_counts: Counter[int] = Counter()
    e_left_orbit_counts: Counter[int] = Counter()
    e_left_weighted_counts: Counter[int] = Counter()
    for orbit_index, row in enumerate(internal_rows, start=1):
        structural = structural_invariants(row["signature_internal"])
        tail = tail_data(row["signature_internal"])
        raw_tail_dimensions[tail["raw_tail_dimension"]] += 1
        gauge_ranks[tail["arrow_gauge_rank"]] += 1
        quotient_dimensions[
            tail["tail_quotient_dimension_before_admissibility"]
        ] += 1
        e0_orbit_counts[structural["e0_dimension"]] += 1
        e0_weighted_counts[structural["e0_dimension"]] += row[
            "full_group_orbit_size"
        ]
        e_left_orbit_counts[structural["e_left_support_rank"]] += 1
        e_left_weighted_counts[structural["e_left_support_rank"]] += row[
            "full_group_orbit_size"
        ]
        serialized.append(
            {
                "homogeneous_orbit_index": orbit_index,
                "q_representative": row["q_representative"],
                "q_orbit_size": row["q_orbit_size"],
                "signature": serialize_signature(row["signature_internal"]),
                "fixed_q_orbit_size": row["fixed_q_orbit_size"],
                "full_group_orbit_size": row["full_group_orbit_size"],
                "homogeneous_stabilizer_order": row[
                    "homogeneous_stabilizer_order"
                ],
                "structural_invariants": structural,
                "tail": tail,
            }
        )
    tail_elapsed = time.monotonic() - tail_started

    result = common_header(profile, q_rows, q_summary)
    result.update(
        {
            "status": "exact_compressed_homogeneous_classification",
            "pilot_input": str(pilot_path.relative_to(ROOT)),
            "pilot_projected_full_elapsed_seconds": projection,
            "homogeneous_summary": {
                "raw_weighted_flag_count": EXPECTED_RAW_FLAGS,
                "homogeneous_orbit_count": len(serialized),
                "full_group_orbit_size_sum": sum(
                    row["full_group_orbit_size"] for row in internal_rows
                ),
                "realized_q_slice_count": len(realized),
                "fixed_q_slice_summaries": slice_summaries,
                "fixed_q_orbit_size_distribution": dict(
                    sorted(
                        Counter(
                            row["fixed_q_orbit_size"] for row in internal_rows
                        ).items()
                    )
                ),
                "full_group_orbit_size_distribution": dict(
                    sorted(
                        Counter(
                            row["full_group_orbit_size"] for row in internal_rows
                        ).items()
                    )
                ),
                "homogeneous_stabilizer_order_distribution": dict(
                    sorted(
                        Counter(
                            row["homogeneous_stabilizer_order"]
                            for row in internal_rows
                        ).items()
                    )
                ),
                "quotient_elapsed_seconds": quotient_elapsed,
            },
            "structural_summary": {
                "verified_form": (
                    "q=b tensor u tensor b; F=b tensor L; u in L; "
                    "W1=q tensor L; P contains u tensor b tensor L"
                ),
                "e0_dimension_homogeneous_orbit_distribution": dict(
                    sorted(e0_orbit_counts.items())
                ),
                "e0_dimension_raw_weighted_flag_distribution": dict(
                    sorted(e0_weighted_counts.items())
                ),
                "e_left_support_rank_homogeneous_orbit_distribution": dict(
                    sorted(e_left_orbit_counts.items())
                ),
                "e_left_support_rank_raw_weighted_flag_distribution": dict(
                    sorted(e_left_weighted_counts.items())
                ),
            },
            "tail_pilot": {
                "scope": (
                    "raw tail slots and cubic-arrow gauge before filtered "
                    "admissibility or homogeneous-stabilizer action on tails"
                ),
                "raw_tail_dimension_distribution": dict(
                    sorted(raw_tail_dimensions.items())
                ),
                "arrow_gauge_rank_distribution": dict(
                    sorted(gauge_ranks.items())
                ),
                "tail_quotient_dimension_distribution_before_admissibility": (
                    dict(sorted(quotient_dimensions.items()))
                ),
                "elapsed_seconds": tail_elapsed,
            },
            "homogeneous_orbits": serialized,
            "elapsed_seconds": time.monotonic() - started,
            "peak_rss_mib": peak_rss_mib(),
        }
    )
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=("pilot", "full"), required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--pilot-input", type=Path)
    parser.add_argument("--pilot-samples-per-slice", type=int, default=5)
    parser.add_argument("--gate-seconds", type=float, default=600.0)
    args = parser.parse_args()
    if args.pilot_samples_per_slice < 1:
        parser.error("--pilot-samples-per-slice must be positive")
    if args.mode == "full" and args.pilot_input is None:
        parser.error("--pilot-input is required in full mode")

    if args.mode == "pilot":
        result = run_pilot(
            args.pilot_samples_per_slice,
            args.gate_seconds,
        )
    else:
        result = run_full(args.pilot_input, args.gate_seconds)
    encoded = json.dumps(result, indent=2, sort_keys=True)
    args.output.write_text(encoded + "\n", encoding="utf-8")
    summary = {
        "output": str(args.output),
        "status": result["status"],
        "elapsed_seconds": result["elapsed_seconds"],
        "peak_rss_mib": result["peak_rss_mib"],
    }
    if args.mode == "pilot":
        summary["q_slice_summary"] = result["q_slice_summary"]
        summary["projection"] = result["projection"]
    else:
        summary["homogeneous_summary"] = result["homogeneous_summary"]
        summary["tail_pilot"] = result["tail_pilot"]
    print(json.dumps(summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
