#!/usr/bin/env python3
"""Exact normalized-anchor census for the repeated-pure P6 cubic over GF(2).

The generic fixed-q quotient is wasteful: it applies the full 2,688-element
stabilizer separately to full (E,F,P) flags.  Here an ordered anchor (a,ell)
is normalized first.  We then quotient the compatible quadratic pairs (E,F)
by the anchor stabilizer, and quotient P only by the stabilizer of its pair.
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
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    GF2BipartiteCubicLineContext,
    gf2_apply_linear_map,
    gf2_bipartite_arrow_lift_gauge_basis,
    gf2_bipartite_tail_slots,
    gf2_canonical_basis,
    gf2_complement_basis,
    gf2_image_basis,
    gf2_is_subspace,
    gf2_minimal_bipartite_relation_layers,
    gf2_nullspace,
    gf2_standard_basis,
    gf2_subspaces_inside,
    gf2_tensor,
    gf2_tensor_factor_supports,
)


ARROWS = (4, 2)
Q = 1
U = 1
B = 1
Q_ORBIT_SIZE = 45
Q_STABILIZER_ORDER = 2_688
CONTEXT = GF2BipartiteCubicLineContext(ARROWS)
ZERO = ((), ())

Layer = tuple[tuple[int, ...], tuple[int, ...]]
Pair = tuple[tuple[int, ...], tuple[int, ...]]
Signature = tuple[Layer, ...]

ANCHORS = {
    "uu": {
        "description": "a=u,ell=u",
        "a": 1,
        "ell": 1,
        "expected_flags": 37_947,
        "anchor_orbit_size": 1,
    },
    "uN": {
        "description": "a=u,ell!=u",
        "a": 1,
        "ell": 2,
        "expected_flags": 2_751,
        "anchor_orbit_size": 14,
    },
    "Nu": {
        "description": "a!=u,ell=u",
        "a": 2,
        "ell": 1,
        "expected_flags": 1_365,
        "anchor_orbit_size": 14,
    },
    "NNsame": {
        "description": "a=ell!=u",
        "a": 2,
        "ell": 2,
        "expected_flags": 225,
        "anchor_orbit_size": 14,
    },
    "span2": {
        "description": "dim span(u,a,ell)=2,a!=ell",
        "a": 2,
        "ell": 3,
        "expected_flags": 225,
        "anchor_orbit_size": 14,
    },
    "span3": {
        "description": "dim span(u,a,ell)=3",
        "a": 2,
        "ell": 4,
        "expected_flags": 225,
        "anchor_orbit_size": 168,
    },
}


def peak_rss_mib() -> float:
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0


def serialize_signature(signature: Signature) -> list[list[list[int]]]:
    return [[list(layer[0]), list(layer[1])] for layer in signature]


def enumerate_anchor(a: int, ell: int) -> tuple[dict[Pair, tuple[tuple[int, ...], ...]], dict]:
    """Enumerate compatible P spaces, grouped by their quadratic pair."""

    started = time.monotonic()
    e_q, f_q = CONTEXT.q_supports(Q)
    w0, e_w0, p_w0 = CONTEXT.degree4_start0_data(Q, a)
    w1, f_w1, p_w1 = CONTEXT.degree4_start1_data(Q, (ell,))
    e_forced = gf2_canonical_basis((*e_q, *e_w0))
    f_forced = gf2_canonical_basis((*f_q, *f_w1))
    p_forced = gf2_canonical_basis((*p_w0, *p_w1))
    e_choices = CONTEXT.quadratic_subspaces_containing(e_forced, 2)
    f_choices = CONTEXT.quadratic_subspaces_containing(f_forced, 3)
    pairs: dict[Pair, tuple[tuple[int, ...], ...]] = {}
    universal_dimensions: Counter[int] = Counter()
    p_choice_counts: Counter[int] = Counter()
    for e_space in e_choices:
        for f_space in f_choices:
            universal_p = CONTEXT.universal_start0_cubic_basis(e_space, f_space)
            if not gf2_is_subspace(p_forced, universal_p):
                continue
            complement = gf2_complement_basis(universal_p, p_forced)
            p_choices = tuple(
                sorted(
                    {
                        gf2_canonical_basis((*p_forced, *extra))
                        for extra in gf2_subspaces_inside(
                            complement,
                            3 - len(p_forced),
                        )
                    }
                )
            )
            if not p_choices:
                continue
            pair = (e_space, f_space)
            pairs[pair] = p_choices
            universal_dimensions[len(universal_p)] += 1
            p_choice_counts[len(p_choices)] += 1
    flag_count = sum(len(values) for values in pairs.values())
    return pairs, {
        "a": a,
        "ell": ell,
        "e_forced_dimension": len(e_forced),
        "f_forced_dimension": len(f_forced),
        "p_forced_dimension": len(p_forced),
        "e_choice_count": len(e_choices),
        "f_choice_count": len(f_choices),
        "tested_quadratic_pair_count": len(e_choices) * len(f_choices),
        "compatible_quadratic_pair_count": len(pairs),
        "compatible_pair_universal_p_dimension_distribution": dict(
            sorted(universal_dimensions.items())
        ),
        "p_choice_count_per_pair_distribution": dict(sorted(p_choice_counts.items())),
        "normalized_flag_count": flag_count,
        "enumeration_elapsed_seconds": time.monotonic() - started,
        "w0": w0,
        "w1": list(w1),
    }


@lru_cache(maxsize=1)
def fixed_q_stabilizer():
    return CONTEXT.q_stabilizer(Q, (2, 3, 4))


def anchor_stabilizer(a: int, ell: int):
    """Return the q-stabilizer elements fixing the normalized ordered anchors."""

    started = time.monotonic()
    stabilizer = tuple(
        element
        for element in fixed_q_stabilizer()
        if gf2_apply_linear_map(element[0], a) == a
        and gf2_apply_linear_map(element[0], ell) == ell
    )
    return stabilizer, time.monotonic() - started


def transform_pair(pair: Pair, element) -> Pair:
    degree2 = element[2][0]
    return (
        gf2_image_basis(degree2[0], pair[0]),
        gf2_image_basis(degree2[1], pair[1]),
    )


def transform_p(p_space: tuple[int, ...], element) -> tuple[int, ...]:
    return gf2_image_basis(element[2][1][0], p_space)


def tail_data(
    pair: Pair,
    p_space: tuple[int, ...],
    a: int,
    ell: int,
) -> dict:
    w0 = CONTEXT.degree4_start0_data(Q, a)[0]
    w1 = CONTEXT.degree4_start1_data(Q, (ell,))[0]
    signature: Signature = (
        pair,
        (p_space, (Q,)),
        ((w0,), w1),
    )
    full_signature = (CONTEXT.h1, *signature, ZERO)
    minimal = gf2_minimal_bipartite_relation_layers(full_signature, ARROWS)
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
    quotient = gf2_complement_basis(gf2_standard_basis(len(slots)), gauge)
    return {
        "signature": serialize_signature(signature),
        "minimal_relation_dimensions": [
            [len(layer[0]), len(layer[1])] for layer in minimal
        ],
        "raw_tail_dimension": len(slots),
        "gauge_rank": len(gauge),
        "tail_quotient_dimension_before_homogeneous_stabilizer": len(quotient),
    }


def _span_vectors(basis: tuple[int, ...]):
    for coordinates in range(1 << len(basis)):
        yield gf2_apply_linear_map(basis, coordinates)


def _left_support(space: tuple[int, ...]) -> tuple[int, ...]:
    support = []
    for tensor in space:
        left, _right = gf2_tensor_factor_supports(tensor, 4, 2)
        support.extend(left)
    return gf2_canonical_basis(support)


def _restricted_f_rank(
    f_space: tuple[int, ...],
    z_space: tuple[int, ...],
) -> int:
    rows = []
    for tensor in f_space:
        row = 0
        for v_index in range(2):
            u_functional = (tensor >> (4 * v_index)) & 0b1111
            for z_index, z in enumerate(z_space):
                if (u_functional & z).bit_count() & 1:
                    row |= 1 << (v_index * len(z_space) + z_index)
        rows.append(row)
    return len(gf2_canonical_basis(rows))


def theory_split_data(pair: Pair, a: int, ell: int) -> dict:
    """Return the exact projected-tau0 split certificate for one (E,F)."""

    e_space, f_space = pair
    u_tensor_b = tuple(gf2_tensor(1 << index, B, 2) for index in range(4))
    a_tensor_v = tuple(gf2_tensor(a, 1 << index, 2) for index in range(2))
    gauge_plus_e = gf2_canonical_basis((*e_space, *u_tensor_b, *a_tensor_v))
    complement = gf2_complement_basis(
        gf2_standard_basis(8),
        gauge_plus_e,
    )
    all_equal = a == U and ell == U
    dimensions: Counter[int] = Counter()
    closed = 0
    hard = 0
    for tau0 in _span_vectors(complement):
        support = _left_support(gf2_canonical_basis((*e_space, tau0)))
        z_space = gf2_nullspace(support, 4)
        t_dimension = 2 * len(z_space) - _restricted_f_rank(
            f_space,
            z_space,
        )
        dimensions[t_dimension] += 1
        is_closed = t_dimension >= (2 if all_equal else 1)
        closed += int(is_closed)
        hard += int(not is_closed)
    return {
        "criterion": (
            "dim T>=2"
            if all_equal
            else "dim T>=1 (p0,p1 independent)"
        ),
        "projected_tail0_coset_count": 1 << len(complement),
        "closed_projected_tail0_coset_count": closed,
        "potentially_hard_projected_tail0_coset_count": hard,
        "T_dimension_distribution": dict(sorted(dimensions.items())),
    }


def predicted_tail_data(
    pair: Pair,
    p_space: tuple[int, ...],
    a: int,
    ell: int,
) -> dict:
    """Use the proved repeated-pure tensor gauge formula, avoiding slow replay."""

    e_space, f_space = pair
    base = [*e_space, *(value << 8 for value in f_space)]
    generators = []
    all_equal = a == U and ell == U
    for index in range(4):
        functional = 1 << index
        left = gf2_tensor(functional, B, 2)
        right = gf2_tensor(B, functional, 4)
        if all_equal:
            generators.append(left | (right << 8))
        else:
            generators.extend((left, right << 8))
    for index in range(2):
        psi = 1 << index
        left = gf2_tensor(a, psi, 2)
        right = gf2_tensor(psi, ell, 4)
        generators.append(left | (right << 8))
    gauge_rank = len(gf2_canonical_basis((*base, *generators))) - len(
        gf2_canonical_basis(base)
    )
    w0 = CONTEXT.degree4_start0_data(Q, a)[0]
    w1 = CONTEXT.degree4_start1_data(Q, (ell,))[0]
    signature: Signature = (
        pair,
        (p_space, (Q,)),
        ((w0,), w1),
    )
    return {
        "signature": serialize_signature(signature),
        "raw_tail_dimension": 11,
        "gauge_rank": gauge_rank,
        "tail_quotient_dimension_before_homogeneous_stabilizer": 11 - gauge_rank,
        "method": "repeated-pure tensor gauge formula",
    }


def quotient_anchor(
    pairs: dict[Pair, tuple[tuple[int, ...], ...]],
    stabilizer,
    a: int,
    ell: int,
    pair_limit: int | None,
    fast_theory_tail: bool,
) -> tuple[list[dict], dict]:
    """Run the nested pair-then-P quotient, exactly or for a bounded pilot."""

    started = time.monotonic()
    universe = set(pairs)
    remaining = set(universe)
    rows: list[dict] = []
    covered_pairs = 0
    covered_flags = 0
    pair_action_seconds = 0.0
    p_action_seconds = 0.0
    pair_transformations = 0
    p_transformations = 0
    while remaining and (pair_limit is None or len(rows) < pair_limit):
        pair = min(remaining)
        orbit_started = time.monotonic()
        pair_orbit = {transform_pair(pair, element) for element in stabilizer}
        pair_action_seconds += time.monotonic() - orbit_started
        pair_transformations += len(stabilizer)
        if not pair_orbit <= universe:
            raise RuntimeError("anchor stabilizer left the quadratic-pair universe")
        pair_stabilizer = tuple(
            element
            for element in stabilizer
            if transform_pair(pair, element) == pair
        )
        remaining.difference_update(pair_orbit)
        covered_pairs += len(pair_orbit)
        split = theory_split_data(pair, a, ell)

        p_universe = set(pairs[pair])
        p_remaining = set(p_universe)
        local_rows = []
        while p_remaining:
            p_space = min(p_remaining)
            orbit_started = time.monotonic()
            p_orbit = {
                transform_p(p_space, element)
                for element in pair_stabilizer
            }
            p_action_seconds += time.monotonic() - orbit_started
            p_transformations += len(pair_stabilizer)
            if not p_orbit <= p_universe:
                raise RuntimeError("pair stabilizer left its P universe")
            p_remaining.difference_update(p_orbit)
            normalized_flag_orbit_size = len(pair_orbit) * len(p_orbit)
            covered_flags += normalized_flag_orbit_size
            local_rows.append(
                {
                    "p_orbit_size_inside_pair": len(p_orbit),
                    "normalized_flag_orbit_size": normalized_flag_orbit_size,
                    "homogeneous_stabilizer_order": (
                        len(pair_stabilizer) // len(p_orbit)
                    ),
                    "tail": (
                        predicted_tail_data(pair, p_space, a, ell)
                        if fast_theory_tail
                        else tail_data(pair, p_space, a, ell)
                    ),
                    "theory_split": split,
                }
            )
        rows.append(
            {
                "quadratic_pair": [list(pair[0]), list(pair[1])],
                "quadratic_pair_orbit_size": len(pair_orbit),
                "quadratic_pair_stabilizer_order": len(pair_stabilizer),
                "p_choice_count": len(p_universe),
                "p_orbits": local_rows,
            }
        )

    exact = not remaining
    action_rate = (
        (pair_transformations + p_transformations)
        / (pair_action_seconds + p_action_seconds)
        if pair_action_seconds + p_action_seconds
        else math.inf
    )
    sampled_pair_orbits = len(rows)
    mean_pair_coverage = (
        covered_pairs / sampled_pair_orbits if sampled_pair_orbits else 0
    )
    projected_pair_orbits = (
        sampled_pair_orbits
        if exact
        else math.ceil(len(universe) / mean_pair_coverage)
    )
    projected_action_seconds = (
        pair_action_seconds + p_action_seconds
        if exact
        else (
            projected_pair_orbits
            * (
                (pair_transformations + p_transformations)
                / sampled_pair_orbits
            )
            / action_rate
        )
    )
    flat = [p_row for row in rows for p_row in row["p_orbits"]]
    projected_homogeneous_orbits = (
        len(flat)
        if exact
        else math.ceil(
            sum(len(values) for values in pairs.values())
            / (covered_flags / len(flat))
        )
    )
    sampled_cosets = sum(
        1
        << p_row["tail"][
            "tail_quotient_dimension_before_homogeneous_stabilizer"
        ]
        for p_row in flat
    )
    return rows, {
        "exact": exact,
        "quadratic_pair_count": len(universe),
        "sampled_quadratic_pair_orbit_count": sampled_pair_orbits,
        "covered_quadratic_pair_count": covered_pairs,
        "covered_normalized_flag_count": covered_flags,
        "sampled_homogeneous_orbit_count": len(flat),
        "homogeneous_orbit_count": len(flat) if exact else None,
        "empirical_projected_homogeneous_orbit_count": projected_homogeneous_orbits,
        "sampled_tail_gauge_coset_count": sampled_cosets,
        "empirical_projected_tail_gauge_coset_count": (
            sampled_cosets
            if exact
            else round(sampled_cosets / len(flat) * projected_homogeneous_orbits)
        ),
        "pair_action_seconds": pair_action_seconds,
        "p_action_seconds": p_action_seconds,
        "pair_transformations": pair_transformations,
        "p_transformations": p_transformations,
        "action_transformations_per_second": action_rate,
        "empirical_projected_quadratic_pair_orbit_count": projected_pair_orbits,
        "empirical_projected_action_seconds": projected_action_seconds,
        "tail_dimension_distribution": {
            f"{key[0]},{key[1]},{key[2]}": count
            for key, count in sorted(
                Counter(
                (
                    p_row["tail"]["raw_tail_dimension"],
                    p_row["tail"]["gauge_rank"],
                    p_row["tail"][
                        "tail_quotient_dimension_before_homogeneous_stabilizer"
                    ],
                )
                for p_row in flat
                ).items()
            )
        },
        "elapsed_seconds": time.monotonic() - started,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--anchors",
        default="uN,Nu,NNsame,span2,span3",
        help="comma-separated subset of uu,uN,Nu,NNsame,span2,span3",
    )
    parser.add_argument(
        "--fast-theory-tail",
        action="store_true",
        help="use the proved repeated-pure gauge formula and split certificate",
    )
    parser.add_argument(
        "--pair-limit",
        type=int,
        default=None,
        help="bounded number of quadratic-pair orbits per anchor",
    )
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    selected = tuple(name for name in args.anchors.split(",") if name)
    if any(name not in ANCHORS for name in selected):
        raise ValueError("unknown anchor name")

    started = time.monotonic()
    anchor_rows = []
    for name in selected:
        specification = ANCHORS[name]
        pairs, enumeration = enumerate_anchor(
            specification["a"],
            specification["ell"],
        )
        if enumeration["normalized_flag_count"] != specification["expected_flags"]:
            raise RuntimeError(
                f"{name} flag count {enumeration['normalized_flag_count']} "
                f"!= {specification['expected_flags']}"
            )
        stabilizer, stabilizer_seconds = anchor_stabilizer(
            specification["a"],
            specification["ell"],
        )
        expected_stabilizer = (
            Q_STABILIZER_ORDER // specification["anchor_orbit_size"]
        )
        if len(stabilizer) != expected_stabilizer:
            raise RuntimeError(
                f"{name} stabilizer order {len(stabilizer)} "
                f"!= {expected_stabilizer}"
            )
        quotient_rows, quotient_summary = quotient_anchor(
            pairs,
            stabilizer,
            specification["a"],
            specification["ell"],
            args.pair_limit,
            args.fast_theory_tail,
        )
        for pair_row in quotient_rows:
            for p_row in pair_row["p_orbits"]:
                p_row["fixed_q_orbit_size"] = (
                    specification["anchor_orbit_size"]
                    * p_row["normalized_flag_orbit_size"]
                )
                p_row["full_group_orbit_size"] = (
                    Q_ORBIT_SIZE * p_row["fixed_q_orbit_size"]
                )
        quotient_summary["fixed_q_anchor_weighted_flag_count"] = (
            specification["anchor_orbit_size"]
            * specification["expected_flags"]
        )
        quotient_summary["full_raw_flag_count"] = (
            Q_ORBIT_SIZE
            * quotient_summary["fixed_q_anchor_weighted_flag_count"]
        )
        if quotient_summary["exact"]:
            quotient_summary["full_group_orbit_size_sum"] = sum(
                p_row["full_group_orbit_size"]
                for pair_row in quotient_rows
                for p_row in pair_row["p_orbits"]
            )
        if quotient_summary["exact"] and (
            quotient_summary["covered_normalized_flag_count"]
            != specification["expected_flags"]
        ):
            raise RuntimeError(f"{name} nested quotient lost normalized flags")
        anchor_rows.append(
            {
                "anchor_name": name,
                **specification,
                "enumeration": enumeration,
                "anchor_stabilizer_order": len(stabilizer),
                "stabilizer_construction_seconds": stabilizer_seconds,
                "quotient": quotient_summary,
                "quadratic_pair_orbits": quotient_rows,
            }
        )

    result = {
        "artifact": "direct-(4,2)-P6-repeated-pure-normalized-anchor-quotient",
        "field": "GF(2)",
        "q_representative": Q,
        "q_orbit_size": Q_ORBIT_SIZE,
        "q_stabilizer_order": Q_STABILIZER_ORDER,
        "anchors": anchor_rows,
        "exact_selected_summary": (
            {
                "normalized_flag_count": sum(
                    row["enumeration"]["normalized_flag_count"]
                    for row in anchor_rows
                ),
                "fixed_q_anchor_weighted_flag_count": sum(
                    row["quotient"]["fixed_q_anchor_weighted_flag_count"]
                    for row in anchor_rows
                ),
                "full_raw_flag_count": sum(
                    row["quotient"]["full_raw_flag_count"]
                    for row in anchor_rows
                ),
                "homogeneous_orbit_count": sum(
                    row["quotient"]["homogeneous_orbit_count"]
                    for row in anchor_rows
                ),
                "full_group_orbit_size_sum": sum(
                    row["quotient"]["full_group_orbit_size_sum"]
                    for row in anchor_rows
                ),
            }
            if all(row["quotient"]["exact"] for row in anchor_rows)
            else None
        ),
        "elapsed_seconds": time.monotonic() - started,
        "peak_rss_mib": peak_rss_mib(),
        "program": str(Path(__file__).relative_to(ROOT)),
    }
    output = args.output if args.output.is_absolute() else ROOT / args.output
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(
        json.dumps(
            {
                row["anchor_name"]: {
                    "flags": row["enumeration"]["normalized_flag_count"],
                    "pairs": row["enumeration"]["compatible_quadratic_pair_count"],
                    "stabilizer": row["anchor_stabilizer_order"],
                    **row["quotient"],
                }
                for row in anchor_rows
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
