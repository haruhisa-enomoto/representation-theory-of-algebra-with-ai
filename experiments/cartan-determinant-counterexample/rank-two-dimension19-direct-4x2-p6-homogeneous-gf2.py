#!/usr/bin/env python3
"""Factor-reduced homogeneous census for direct-(4,2) P6 over GF(2)."""

from __future__ import annotations

import argparse
import json
import math
import resource
import sys
import time
from collections import Counter
from pathlib import Path


ROOT = next(
    candidate
    for candidate in Path(__file__).resolve().parents
    if (candidate / "pyproject.toml").is_file()
    and (candidate / "lib/cartan_rank_two").is_dir()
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
    gf2_tensor_factor_supports,
)


ARROWS = (4, 2)
PROFILE_INDEX = 6
EXPECTED_LAYERS = [
    [4, 2],
    [2, 3],
    [3, 1],
    [1, 1],
    [0, 0],
    [0, 0],
    [0, 0],
    [0, 0],
]
EXPECTED_RAW_FLAGS = 6_668_865
CONTEXT = GF2BipartiteCubicLineContext(ARROWS)
ZERO = ((), ())

Layer = tuple[tuple[int, ...], tuple[int, ...]]
Signature = tuple[Layer, ...]


def peak_rss_mib() -> float:
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0


def middle_support_rank(q: int) -> int:
    """Return the contraction rank in the middle U factor."""

    slices = []
    for u_index in range(ARROWS[0]):
        value = 0
        for left_v in range(ARROWS[1]):
            for right_v in range(ARROWS[1]):
                bit_index = (
                    left_v * ARROWS[0] * ARROWS[1]
                    + u_index * ARROWS[1]
                    + right_v
                )
                if q >> bit_index & 1:
                    value |= 1 << (left_v * ARROWS[1] + right_v)
        slices.append(value)
    return len(gf2_canonical_basis(slices))


def cubic_factor_type(q: int) -> str | None:
    """Apply the characteristic-free P6 degree-four factor restriction."""

    e_support, f_support = CONTEXT.q_supports(q)
    left_rank = len(e_support)
    right_rank = len(f_support)
    middle_rank = middle_support_rank(q)
    if (left_rank, right_rank, middle_rank) == (1, 1, 1):
        return "pure"
    if (left_rank, right_rank, middle_rank) == (1, 2, 2):
        return "left_pure_rank_two_remainder"
    if (left_rank, right_rank, middle_rank) == (2, 2, 1):
        return "middle_pure_full_outer_rank"
    return None


def repeated_pure_anchor_type(a: int, ell: int) -> str:
    """Classify an ordered pair relative to the fixed middle line ku."""

    u = 1
    if a == u and ell == u:
        return "a=u,ell=u"
    if a == u:
        return "a=u,ell!=u"
    if ell == u:
        return "a!=u,ell=u"
    if a == ell:
        return "a=ell!=u"
    if len(gf2_canonical_basis((u, a, ell))) == 2:
        return "span(u,a,ell)=2,a!=ell"
    return "span(u,a,ell)=3"


def fixed_q_flags(q: int) -> tuple[tuple[Signature, ...], dict]:
    """Enumerate all P6 flags over one already factor-admissible cubic q."""

    started = time.monotonic()
    flags: set[Signature] = set()
    stage: Counter[str] = Counter()
    e_q, f_q = CONTEXT.q_supports(q)
    nonzero_u = range(1, 1 << ARROWS[0])
    for a in nonzero_u:
        w0, e_w0, p_w0 = CONTEXT.degree4_start0_data(q, a)
        for ell in nonzero_u:
            stage["a_ell_pairs"] += 1
            w1, f_w1, p_w1 = CONTEXT.degree4_start1_data(q, (ell,))
            e_forced = gf2_canonical_basis((*e_q, *e_w0))
            f_forced = gf2_canonical_basis((*f_q, *f_w1))
            p_forced = gf2_canonical_basis((*p_w0, *p_w1))
            if (
                len(e_forced) > 2
                or len(f_forced) > 3
                or len(p_forced) > 3
            ):
                stage["forced_dimension_rejections"] += 1
                continue
            e_choices = CONTEXT.quadratic_subspaces_containing(e_forced, 2)
            f_choices = CONTEXT.quadratic_subspaces_containing(f_forced, 3)
            stage["e_f_pairs"] += len(e_choices) * len(f_choices)
            for e_space in e_choices:
                for f_space in f_choices:
                    universal_p = CONTEXT.universal_start0_cubic_basis(
                        e_space,
                        f_space,
                    )
                    if not gf2_is_subspace(p_forced, universal_p):
                        stage["p_capacity_rejections"] += 1
                        continue
                    p_complement = gf2_complement_basis(
                        universal_p,
                        p_forced,
                    )
                    p_choices = tuple(
                        gf2_canonical_basis((*p_forced, *extra))
                        for extra in gf2_subspaces_inside(
                            p_complement,
                            3 - len(p_forced),
                        )
                    )
                    stage["valid_e_f_pairs"] += 1
                    stage["p_choices"] += len(p_choices)
                    if q == 1:
                        stage[
                            "repeated_anchor:"
                            f"{repeated_pure_anchor_type(a, ell)}:flags"
                        ] += len(p_choices)
                    for p_space in p_choices:
                        signature = (
                            (e_space, f_space),
                            (p_space, (q,)),
                            ((w0,), w1),
                        )
                        if signature in flags:
                            raise RuntimeError("P6 flag enumeration duplicated a flag")
                        flags.add(signature)
    return tuple(sorted(flags)), {
        "factor_type": cubic_factor_type(q),
        **dict(stage),
        "fixed_q_flag_count": len(flags),
        "elapsed_seconds": time.monotonic() - started,
    }


def transformed_orbit(seed: Signature, stabilizer) -> set[Signature]:
    return {
        CONTEXT.transform_signature(seed, actions)
        for _gu, _gv, actions in stabilizer
    }


def serialize_signature(signature: Signature) -> list[list[list[int]]]:
    return [
        [list(layer[0]), list(layer[1])]
        for layer in signature
    ]


def tail_data(signature: Signature) -> dict:
    full_signature = (CONTEXT.h1, *signature, ZERO)
    minimal = gf2_minimal_bipartite_relation_layers(
        full_signature,
        ARROWS,
    )
    slots = gf2_bipartite_tail_slots(
        full_signature,
        minimal,
        ARROWS,
        relation_degrees=(2, 3),
    )
    gauge = gf2_bipartite_arrow_lift_gauge_basis(
        full_signature,
        ARROWS,
        slots,
    )
    quotient = gf2_complement_basis(
        gf2_standard_basis(len(slots)),
        gauge,
    )
    return {
        "minimal_relation_dimensions": [
            [len(layer[0]), len(layer[1])] for layer in minimal
        ],
        "raw_tail_dimension": len(slots),
        "slot_types": dict(
            sorted(
                Counter(
                    f"d{slot.degree}:s{slot.start}->d{slot.target_degree}"
                    for slot in slots
                ).items()
            )
        ),
        "gauge_rank": len(gauge),
        "tail_quotient_dimension_before_stabilizer": len(quotient),
    }


def exact_slice(
    q: int,
    q_orbit_size: int,
    flags: tuple[Signature, ...],
) -> tuple[list[dict], dict]:
    """Compute the complete fixed-q homogeneous quotient."""

    started = time.monotonic()
    stabilizer_started = time.monotonic()
    stabilizer = CONTEXT.q_stabilizer(q, (2, 3, 4))
    stabilizer_elapsed = time.monotonic() - stabilizer_started
    if len(stabilizer) != CONTEXT.group_order // q_orbit_size:
        raise RuntimeError("cubic stabilizer order mismatch")
    universe = set(flags)
    remaining = set(universe)
    rows = []
    action_elapsed = 0.0
    while remaining:
        seed = min(remaining)
        orbit_started = time.monotonic()
        orbit = transformed_orbit(seed, stabilizer)
        action_elapsed += time.monotonic() - orbit_started
        if not orbit <= universe:
            raise RuntimeError("cubic stabilizer left the fixed-q P6 universe")
        rows.append(
            {
                "signature": serialize_signature(seed),
                "fixed_q_orbit_size": len(orbit),
                "full_group_orbit_size": q_orbit_size * len(orbit),
                "homogeneous_stabilizer_order": len(stabilizer) // len(orbit),
                "tail": tail_data(seed),
            }
        )
        remaining.difference_update(orbit)
    if sum(row["fixed_q_orbit_size"] for row in rows) != len(flags):
        raise RuntimeError("fixed-q orbit quotient did not exhaust its universe")
    return rows, {
        "q_representative": q,
        "q_orbit_size": q_orbit_size,
        "factor_type": cubic_factor_type(q),
        "fixed_q_flag_count": len(flags),
        "homogeneous_orbit_count": len(rows),
        "stabilizer_order": len(stabilizer),
        "stabilizer_elapsed_seconds": stabilizer_elapsed,
        "action_elapsed_seconds": action_elapsed,
        "elapsed_seconds": time.monotonic() - started,
    }


def pilot_slice(
    q: int,
    q_orbit_size: int,
    flags: tuple[Signature, ...],
    sample_limit: int,
) -> dict:
    started = time.monotonic()
    stabilizer_started = time.monotonic()
    stabilizer = CONTEXT.q_stabilizer(q, (2, 3, 4))
    stabilizer_elapsed = time.monotonic() - stabilizer_started
    expected_stabilizer = CONTEXT.group_order // q_orbit_size
    if len(stabilizer) != expected_stabilizer:
        raise RuntimeError("cubic stabilizer order mismatch")

    universe = set(flags)
    remaining = set(universe)
    samples = []
    transformations = 0
    action_elapsed = 0.0
    covered = 0
    while remaining and len(samples) < sample_limit:
        seed = min(remaining)
        orbit_started = time.monotonic()
        orbit = transformed_orbit(seed, stabilizer)
        orbit_elapsed = time.monotonic() - orbit_started
        if not orbit <= universe:
            raise RuntimeError("cubic stabilizer left the fixed-q P6 universe")
        remaining.difference_update(orbit)
        transformations += len(stabilizer)
        action_elapsed += orbit_elapsed
        covered += len(orbit)
        samples.append(
            {
                "fixed_q_orbit_size": len(orbit),
                "homogeneous_stabilizer_order": len(stabilizer) // len(orbit),
                "action_elapsed_seconds": orbit_elapsed,
                "tail": tail_data(seed),
            }
        )

    mean_orbit_size = covered / len(samples)
    projected_orbits = math.ceil(len(flags) / mean_orbit_size)
    action_rate = transformations / action_elapsed
    projected_action_seconds = (
        projected_orbits * len(stabilizer) / action_rate
    )
    return {
        "q_representative": q,
        "q_orbit_size": q_orbit_size,
        "factor_type": cubic_factor_type(q),
        "fixed_q_flag_count": len(flags),
        "stabilizer_order": len(stabilizer),
        "stabilizer_elapsed_seconds": stabilizer_elapsed,
        "sample_count": len(samples),
        "sampled_flag_coverage": covered,
        "sampled_orbits": samples,
        "empirical_mean_fixed_q_orbit_size": mean_orbit_size,
        "empirical_projected_homogeneous_orbit_count": projected_orbits,
        "empirical_projected_action_seconds": projected_action_seconds,
        "elapsed_seconds": time.monotonic() - started,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--sample-limit", type=int, default=8)
    parser.add_argument("--skip-pilot", action="store_true")
    parser.add_argument("--full-nonrepeated", action="store_true")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    started = time.monotonic()

    audit_path = (
        ROOT
        / "data/cartan-determinant-counterexample/"
        "rank-two-dimension19-profile-audit.json"
    )
    audit = json.loads(audit_path.read_text(encoding="utf-8"))
    profile = next(
        row
        for row in audit["profiles"]["4,2"]
        if row["profile_index"] == PROFILE_INDEX
    )
    if profile["layers"] != EXPECTED_LAYERS:
        raise RuntimeError("canonical P6 profile changed")

    q_rows = []
    realized = []
    weighted_flags = 0
    for q_index, (q, q_orbit_size) in enumerate(CONTEXT.q_orbits, start=1):
        factor_type = cubic_factor_type(q)
        row = {
            "q_orbit_index": q_index,
            "q_representative": q,
            "q_orbit_size": q_orbit_size,
            "first_flattening_rank": len(CONTEXT.q_supports(q)[0]),
            "last_flattening_rank": len(CONTEXT.q_supports(q)[1]),
            "middle_support_rank": middle_support_rank(q),
            "factor_type": factor_type,
        }
        if factor_type is not None and not (
            args.full_nonrepeated and q == 1
        ):
            flags, summary = fixed_q_flags(q)
            row["enumeration"] = summary
            row["fixed_q_flag_count"] = len(flags)
            row["weighted_raw_flag_count"] = q_orbit_size * len(flags)
            weighted_flags += row["weighted_raw_flag_count"]
            if flags:
                realized.append((q, q_orbit_size, flags))
        else:
            row["fixed_q_flag_count"] = 0
            row["weighted_raw_flag_count"] = 0
        q_rows.append(row)

    expected_weighted = (
        EXPECTED_RAW_FLAGS - 6_285_195
        if args.full_nonrepeated
        else EXPECTED_RAW_FLAGS
    )
    if weighted_flags != expected_weighted:
        raise RuntimeError(
            f"factor-reduced P6 count {weighted_flags} != {EXPECTED_RAW_FLAGS}"
        )

    slice_pilots = (
        []
        if args.skip_pilot or args.full_nonrepeated
        else [
            pilot_slice(q, size, flags, args.sample_limit)
            for q, size, flags in realized
        ]
    )
    projected_seconds = sum(
        row["stabilizer_elapsed_seconds"]
        + row["empirical_projected_action_seconds"]
        for row in slice_pilots
    )
    tail_distributions = Counter(
        (
            sample["tail"]["raw_tail_dimension"],
            sample["tail"]["gauge_rank"],
            sample["tail"]["tail_quotient_dimension_before_stabilizer"],
        )
        for row in slice_pilots
        for sample in row["sampled_orbits"]
    )
    exact_rows = []
    exact_summaries = []
    if args.full_nonrepeated:
        for q, size, flags in realized:
            rows, summary = exact_slice(q, size, flags)
            for local_index, row in enumerate(rows, start=1):
                row.update(
                    {
                        "q_representative": q,
                        "q_orbit_size": size,
                        "factor_type": cubic_factor_type(q),
                        "fixed_q_orbit_index": local_index,
                    }
                )
            exact_rows.extend(rows)
            exact_summaries.append(summary)
    result = {
        "artifact": "direct-(4,2)-P6-next-profile-pilot",
        "field": "GF(2)",
        "profile_index": PROFILE_INDEX,
        "layers": profile["layers"],
        "quadratic_relation_dimensions": profile[
            "quadratic_relation_dimensions"
        ],
        "q_orbit_count": len(CONTEXT.q_orbits),
        "factor_admissible_q_orbit_count": sum(
            row["factor_type"] is not None for row in q_rows
        ),
        "factor_admissible_q_tensor_count": sum(
            row["q_orbit_size"] for row in q_rows if row["factor_type"] is not None
        ),
        "weighted_raw_homogeneous_flag_count": weighted_flags,
        "q_slices": q_rows,
        "pilot": {
            "sample_limit_per_slice": args.sample_limit,
            "slice_pilots": slice_pilots,
            "sample_tail_dimension_gauge_distribution": {
                f"{raw},{gauge},{quotient}": count
                for (raw, gauge, quotient), count in sorted(
                    tail_distributions.items()
                )
            },
            "empirical_projected_homogeneous_quotient_seconds_excluding_flag_enumeration": (
                projected_seconds
            ),
        "passes_10_minute_gate": (
            None if args.skip_pilot else projected_seconds < 600
            ),
        },
        "exact_nonrepeated": (
            {
                "scope": "the five P6 cubic orbits other than q=b tensor u tensor b",
                "fixed_q_flag_count": sum(len(flags) for _q, _size, flags in realized),
                "weighted_raw_homogeneous_flag_count": weighted_flags,
                "homogeneous_orbit_count": len(exact_rows),
                "full_group_orbit_size_sum": sum(
                    row["full_group_orbit_size"] for row in exact_rows
                ),
                "slice_summaries": exact_summaries,
                "orbit_representatives": exact_rows,
            }
            if args.full_nonrepeated
            else None
        ),
        "elapsed_seconds": time.monotonic() - started,
        "peak_rss_mib": peak_rss_mib(),
        "program": str(Path(__file__).relative_to(ROOT)),
    }
    output = args.output if args.output.is_absolute() else ROOT / args.output
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result["pilot"], indent=2))


if __name__ == "__main__":
    main()
