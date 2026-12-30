#!/usr/bin/env python3
"""Cheap exact homogeneous flag counts for dimension-19 direct-(4,1)."""

from __future__ import annotations

import argparse
import itertools
import json
import sys
import time
from collections import Counter, deque
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
AUDIT = (
    ROOT
    / "data"
    / "cartan-determinant-counterexample"
    / "rank-two-dimension19-profile-audit.json"
)
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    gf2_apply_linear_map,
    gf2_canonical_basis,
    gf2_extend_bipartite_left,
    gf2_extend_bipartite_right,
    gf2_image_basis,
    gf2_nullspace,
    gf2_tensor_endomorphism_columns,
)


ARROWS = (4, 1)


def intersection_basis(left, right):
    """Exact subspace intersection without enumerating either full span."""

    left = gf2_canonical_basis(left)
    right = gf2_canonical_basis(right)
    columns = (*left, *right)
    ambient_dimension = max((value.bit_length() for value in columns), default=0)
    equations = tuple(
        sum(((column >> position) & 1) << index for index, column in enumerate(columns))
        for position in range(ambient_dimension)
    )
    kernel = gf2_nullspace(equations, len(columns))
    left_mask = (1 << len(left)) - 1
    return gf2_canonical_basis(
        gf2_apply_linear_map(left, vector & left_mask) for vector in kernel
    )


def universal_next(layer, degree):
    h0, h1 = layer
    return (
        intersection_basis(
            gf2_extend_bipartite_right(h0, ARROWS, 0, degree),
            gf2_extend_bipartite_left(h1, ARROWS, 0, degree),
        ),
        intersection_basis(
            gf2_extend_bipartite_right(h1, ARROWS, 1, degree),
            gf2_extend_bipartite_left(h0, ARROWS, 1, degree),
        ),
    )


@lru_cache(maxsize=None)
def abstract_subspaces(
    ambient_dimension: int,
    target_dimension: int,
):
    """Enumerate subspaces once via their unique reduced-row-echelon form."""

    if not 0 <= target_dimension <= ambient_dimension:
        return ()
    spaces = []
    for pivots in itertools.combinations(range(ambient_dimension), target_dimension):
        pivot_set = frozenset(pivots)
        free_positions = tuple(
            (row, column)
            for row, pivot in enumerate(pivots)
            for column in range(pivot + 1, ambient_dimension)
            if column not in pivot_set
        )
        for mask in range(1 << len(free_positions)):
            rows = [1 << pivot for pivot in pivots]
            for index, (row, column) in enumerate(free_positions):
                if mask >> index & 1:
                    rows[row] |= 1 << column
            spaces.append(gf2_canonical_basis(rows))
    return tuple(sorted(spaces))


def subspaces_inside(ambient_basis, target_dimension):
    ambient = gf2_canonical_basis(ambient_basis)
    return tuple(
        gf2_image_basis(ambient, abstract)
        for abstract in abstract_subspaces(len(ambient), target_dimension)
    )


def gaussian_binomial(ambient_dimension: int, target_dimension: int) -> int:
    if not 0 <= target_dimension <= ambient_dimension:
        return 0
    target_dimension = min(target_dimension, ambient_dimension - target_dimension)
    numerator = 1
    denominator = 1
    for index in range(target_dimension):
        numerator *= (1 << (ambient_dimension - index)) - 1
        denominator *= (1 << (target_dimension - index)) - 1
    return numerator // denominator


def tensor_columns(*factors):
    answer = tuple(factors[0])
    for factor in factors[1:]:
        answer = gf2_tensor_endomorphism_columns(answer, factor)
    return answer


@lru_cache(maxsize=None)
def action_columns(forward_change, start, degree):
    factors = []
    vertex = start
    for _ in range(degree):
        factors.append(forward_change if vertex == 0 else (1,))
        vertex = 1 - vertex
    return tensor_columns(*factors)


def transform_signature(signature, forward_change):
    return tuple(
        (
            gf2_image_basis(
                action_columns(forward_change, 0, degree),
                h0,
            ),
            gf2_image_basis(
                action_columns(forward_change, 1, degree),
                h1,
            ),
        )
        for degree, (h0, h1) in enumerate(signature, start=1)
    )


def compose_matrices(left, right):
    return tuple(gf2_apply_linear_map(left, column) for column in right)


def gl4_generators():
    generators = (
        (2, 1, 4, 8),
        (1, 4, 2, 8),
        (1, 2, 8, 4),
        (3, 2, 4, 8),
    )
    identity = (1, 2, 4, 8)
    group = {identity}
    queue = deque((identity,))
    while queue:
        current = queue.popleft()
        for generator in generators:
            product = compose_matrices(generator, current)
            if product not in group:
                group.add(product)
                queue.append(product)
    if len(group) != 20160:
        raise RuntimeError("the selected matrices do not generate GL(4,2)")
    return generators


def h2_orbit_seeds(target):
    """Represent all degree-two layers with exact GL(4,2)-orbit weights."""

    u2 = (2, 1)
    u3 = (4, 2, 1)
    full = (8, 4, 2, 1)
    if target == (2, 3):
        # Intersection dimensions one and two respectively.
        return (
            ((u2, (8, 4, 1)), 420),
            ((u2, u3), 105),
        )
    if target == (2, 4):
        return (((u2, full), 35),)
    if target == (3, 3):
        # Intersection dimensions two and three respectively.
        return (
            ((u3, (8, 2, 1)), 210),
            ((u3, u3), 15),
        )
    raise ValueError("unexpected direct-(4,1) residual degree-two target")


def closed_form_profile(record, targets, started):
    """Count the two large length-four profiles by incidence double counting."""

    profile_index = record["profile_index"]
    if profile_index == 17:
        # U has dimension two, H3_0 is a 3-space in U tensor A (dimension
        # eight), and H4_0 is a line in its intersection with U tensor U
        # (dimension four).
        stage_counts = {
            "1": 1,
            "2": 35,
            "3": 35 * gaussian_binomial(8, 3),
            "4": 35 * ((1 << 4) - 1) * gaussian_binomial(7, 2),
        }
        formula = {
            "degree_3": "35 * Gaussian(8,3)",
            "degree_4": "35 * (2^4-1) * Gaussian(7,2)",
        }
    elif profile_index == 19:
        # Two H2 orbit types have intersection dimensions two and three.
        # Count a final line by first choosing that line, then a 3-space
        # containing it.
        stage_counts = {
            "1": 1,
            "2": 225,
            "3": gaussian_binomial(9, 3) * (210 + 15 * 7),
            "4": gaussian_binomial(8, 2)
            * (210 * ((1 << 8) - 1) + 15 * 7 * ((1 << 6) - 1)),
        }
        formula = {
            "degree_3": "Gaussian(9,3) * (210 + 15*7)",
            "degree_4": (
                "Gaussian(8,2) * (210*(2^8-1) + 15*7*(2^6-1))"
            ),
        }
    else:
        return None
    return {
        "profile_index": profile_index,
        "audit_category": record["first_structural_category"],
        "layers": record["layers"],
        "enumerated_through_degree": len(targets),
        "count_method": "exact finite-geometry incidence double counting",
        "count_formula": formula,
        "stage_raw_flag_counts": stage_counts,
        "realized_over_gf2": stage_counts[str(len(targets))] > 0,
        "raw_homogeneous_flag_count": stage_counts[str(len(targets))],
        "elapsed_seconds": time.monotonic() - started,
    }


def enumerate_profile(record):
    started = time.monotonic()
    full_targets = tuple(tuple(layer) for layer in record["layers"])
    last_nonzero_degree = max(
        degree
        for degree, dimensions in enumerate(full_targets, start=1)
        if any(dimensions)
    )
    targets = full_targets[:last_nonzero_degree]
    closed_form = closed_form_profile(record, targets, started)
    if closed_form is not None:
        return closed_form

    seeds = h2_orbit_seeds(targets[1])
    assert sum(multiplicity for _layer, multiplicity in seeds) == (
        gaussian_binomial(4, targets[1][0])
        * gaussian_binomial(4, targets[1][1])
    )
    states = dict(seeds)
    stage_counts = {"1": 1, "2": sum(states.values())}
    stage_representative_state_counts = {"1": 1, "2": len(states)}
    stage_elapsed_seconds = {"1": 0.0, "2": 0.0}
    universal_dimension_counts = {"2": {"4,4": 1}}
    representative_universal_dimension_counts = {"2": {"4,4": 1}}
    for degree in range(2, len(targets)):
        stage_started = time.monotonic()
        target = targets[degree]
        next_states = Counter()
        dimensions = Counter()
        unique_dimensions = Counter()
        for layer, multiplicity in states.items():
            universal = universal_next(layer, degree)
            dimension_key = f"{len(universal[0])},{len(universal[1])}"
            dimensions[dimension_key] += multiplicity
            unique_dimensions[dimension_key] += 1
            choices0 = subspaces_inside(universal[0], target[0])
            choices1 = subspaces_inside(universal[1], target[1])
            for h0 in choices0:
                for h1_space in choices1:
                    next_states[(h0, h1_space)] += multiplicity
        states = dict(next_states)
        stage = str(degree + 1)
        stage_counts[stage] = sum(states.values())
        stage_representative_state_counts[stage] = len(states)
        stage_elapsed_seconds[stage] = time.monotonic() - stage_started
        universal_dimension_counts[stage] = dict(sorted(dimensions.items()))
        representative_universal_dimension_counts[stage] = dict(
            sorted(unique_dimensions.items())
        )
        if not states:
            break
    return {
        "profile_index": record["profile_index"],
        "audit_category": record["first_structural_category"],
        "layers": record["layers"],
        "enumerated_through_degree": last_nonzero_degree,
        "count_method": (
            "exact dynamic programming from GL(4,2) degree-two orbit "
            "representatives with orbit multiplicities"
        ),
        "stage_raw_flag_counts": stage_counts,
        "stage_representative_state_counts": stage_representative_state_counts,
        "stage_elapsed_seconds": stage_elapsed_seconds,
        "universal_dimension_counts_by_stage": universal_dimension_counts,
        "representative_universal_dimension_counts_by_stage": (
            representative_universal_dimension_counts
        ),
        "realized_over_gf2": bool(states),
        "raw_homogeneous_flag_count": sum(states.values()),
        "final_representative_state_count": len(states),
        "elapsed_seconds": time.monotonic() - started,
    }


def enumerate_full_flags(record):
    full_targets = tuple(tuple(layer) for layer in record["layers"])
    last_nonzero_degree = max(
        degree
        for degree, dimensions in enumerate(full_targets, start=1)
        if any(dimensions)
    )
    targets = full_targets[:last_nonzero_degree]
    h1 = ((8, 4, 2, 1), (1,))
    states = [(h1,)]
    stage_counts = {"1": 1}
    stage_elapsed_seconds = {"1": 0.0}
    for degree in range(1, len(targets)):
        stage_started = time.monotonic()
        target = targets[degree]
        next_states = []
        for signature in states:
            universal = universal_next(signature[-1], degree)
            for h0 in subspaces_inside(universal[0], target[0]):
                for h1_space in subspaces_inside(universal[1], target[1]):
                    next_states.append((*signature, (h0, h1_space)))
        states = next_states
        stage = str(degree + 1)
        stage_counts[stage] = len(states)
        stage_elapsed_seconds[stage] = time.monotonic() - stage_started
        if not states:
            break
    return tuple(states), stage_counts, stage_elapsed_seconds


def orbit_pilot(record):
    started = time.monotonic()
    enumeration_started = time.monotonic()
    states, stage_counts, stage_elapsed = enumerate_full_flags(record)
    enumeration_elapsed = time.monotonic() - enumeration_started
    generator_started = time.monotonic()
    generators = gl4_generators()
    generator_verification_elapsed = time.monotonic() - generator_started

    orbit_started = time.monotonic()
    universe = frozenset(states)
    remaining = set(states)
    representatives = []
    orbit_sizes = Counter()
    transformation_count = 0
    while remaining:
        seed = min(remaining)
        orbit = {seed}
        queue = deque((seed,))
        while queue:
            current = queue.popleft()
            for generator in generators:
                transformed = transform_signature(current, generator)
                transformation_count += 1
                if transformed not in universe:
                    raise RuntimeError("the flag census is not GL(4,2)-stable")
                if transformed not in orbit:
                    orbit.add(transformed)
                    queue.append(transformed)
        representatives.append(min(orbit))
        orbit_sizes[len(orbit)] += 1
        remaining.difference_update(orbit)
    orbit_elapsed = time.monotonic() - orbit_started
    assert sum(size * count for size, count in orbit_sizes.items()) == len(states)
    assert transformation_count == len(generators) * len(states)
    return {
        "field": "GF(2)",
        "direct_arrows": list(ARROWS),
        "profile_index": record["profile_index"],
        "layers": record["layers"],
        "raw_stage_counts": stage_counts,
        "raw_flag_count": len(states),
        "gl4_order": 20160,
        "generator_count": len(generators),
        "generator_matrices_by_columns": [list(matrix) for matrix in generators],
        "arrow_change_orbit_count": len(representatives),
        "orbit_size_distribution": {
            str(size): count for size, count in sorted(orbit_sizes.items())
        },
        "transformation_count": transformation_count,
        "enumeration_elapsed_seconds": enumeration_elapsed,
        "stage_elapsed_seconds": stage_elapsed,
        "generator_verification_elapsed_seconds": generator_verification_elapsed,
        "orbit_reduction_elapsed_seconds": orbit_elapsed,
        "transformations_per_second": (
            transformation_count / orbit_elapsed if orbit_elapsed else None
        ),
        "orbit_representatives": [
            [
                {
                    "h0_basis": list(h0),
                    "h1_basis": list(h1_space),
                }
                for h0, h1_space in signature
            ]
            for signature in sorted(representatives)
        ],
        "elapsed_seconds": time.monotonic() - started,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--profiles", help="comma-separated residual profile indices")
    parser.add_argument("--orbit-pilot", type=int, help="run one full orbit pilot")
    args = parser.parse_args()
    audit = json.loads(AUDIT.read_text(encoding="utf-8"))
    all_direct = audit["profiles"]["4,1"]
    assert len(all_direct) == 19
    residual = tuple(
        row
        for row in all_direct
        if row["first_structural_category"] == "structural_residual"
    )
    assert {row["profile_index"] for row in residual} == {
        11,
        12,
        13,
        14,
        15,
        16,
        17,
        19,
    }
    selected = (
        None
        if args.profiles is None
        else {int(value) for value in args.profiles.split(",")}
    )
    records = tuple(
        row
        for row in residual
        if selected is None or row["profile_index"] in selected
    )
    if selected is not None and {row["profile_index"] for row in records} != selected:
        raise ValueError("selection includes a structurally closed or unknown profile")

    if args.orbit_pilot is not None:
        pilot_record = next(
            (
                row
                for row in residual
                if row["profile_index"] == args.orbit_pilot
            ),
            None,
        )
        if pilot_record is None:
            raise ValueError("the orbit pilot must be a residual profile")
        print(json.dumps(orbit_pilot(pilot_record), indent=2, sort_keys=True))
        return

    started = time.monotonic()
    rows = [enumerate_profile(record) for record in records]
    print(
        json.dumps(
            {
                "field": "GF(2)",
                "direct_arrows": list(ARROWS),
                "source_profile_audit": str(AUDIT.relative_to(ROOT)),
                "canonical_direct_profile_count": len(all_direct),
                "residual_profile_indices": [
                    row["profile_index"] for row in residual
                ],
                "selected_profile_indices": [
                    row["profile_index"] for row in records
                ],
                "profiles": rows,
                "elapsed_seconds": time.monotonic() - started,
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
