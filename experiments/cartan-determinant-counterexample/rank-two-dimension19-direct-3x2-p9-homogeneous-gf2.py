#!/usr/bin/env python3
"""Exact compressed homogeneous census for direct-(3,2) P9 over GF(2)."""

from __future__ import annotations

import argparse
import heapq
import json
import sys
import time
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Sequence

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    GF2Basis,
    gf2_apply_linear_map,
    gf2_canonical_basis,
    gf2_complement_basis,
    gf2_image_basis,
    gf2_intersection_basis,
    gf2_invertible_column_matrices,
    gf2_standard_basis,
    gf2_tensor_endomorphism_columns,
    gf2_tensor_subspace,
)


U_DIM = 3
V_DIM = 2
GROUP_ORDER = 1008
EXPECTED_RAW_FLAGS = 18_032_931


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


@lru_cache(maxsize=None)
def abstract_subspaces(
    ambient_dimension: int,
    target_dimension: int,
) -> tuple[GF2Basis, ...]:
    if not 0 <= target_dimension <= ambient_dimension:
        return ()
    if target_dimension == 0:
        return ((),)
    from itertools import combinations

    spaces = []
    for pivots in combinations(range(ambient_dimension), target_dimension):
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
    answer = tuple(sorted(spaces))
    if len(answer) != gaussian_binomial(ambient_dimension, target_dimension):
        raise RuntimeError("RREF subspaces failed their Gaussian count")
    return answer


def subspaces_containing(
    core: GF2Basis,
    ambient: GF2Basis,
    target_dimension: int,
) -> tuple[GF2Basis, ...]:
    core = gf2_canonical_basis(core)
    ambient = gf2_canonical_basis(ambient)
    if not len(core) <= target_dimension <= len(ambient):
        return ()
    complement = gf2_complement_basis(ambient, core)
    return tuple(
        gf2_canonical_basis(
            (*core, *gf2_image_basis(complement, quotient_space))
        )
        for quotient_space in abstract_subspaces(
            len(complement), target_dimension - len(core)
        )
    )


def tensor_columns(*factors: Sequence[int]) -> tuple[int, ...]:
    if not factors:
        raise ValueError("at least one tensor factor is required")
    answer = tuple(factors[0])
    for factor in factors[1:]:
        answer = gf2_tensor_endomorphism_columns(answer, factor)
    return answer


@dataclass(frozen=True)
class GroupElement:
    u_columns: tuple[int, ...]
    v_columns: tuple[int, ...]
    q_columns: tuple[int, ...]
    e_columns: tuple[int, ...]
    f_columns: tuple[int, ...]
    p_columns: tuple[int, ...]


def group_elements() -> tuple[GroupElement, ...]:
    answer = []
    for u_columns in gf2_invertible_column_matrices(U_DIM):
        for v_columns in gf2_invertible_column_matrices(V_DIM):
            answer.append(
                GroupElement(
                    u_columns=tuple(u_columns),
                    v_columns=tuple(v_columns),
                    q_columns=tensor_columns(
                        v_columns, u_columns, v_columns
                    ),
                    e_columns=tensor_columns(u_columns, v_columns),
                    f_columns=tensor_columns(v_columns, u_columns),
                    p_columns=tensor_columns(
                        u_columns, v_columns, u_columns
                    ),
                )
            )
    if len(answer) != GROUP_ORDER:
        raise RuntimeError("wrong product-group order")
    return tuple(answer)


@dataclass(frozen=True)
class TensorData:
    left_contractions: GF2Basis
    right_contractions: GF2Basis
    right_support: GF2Basis

    @property
    def left_rank(self) -> int:
        return len(self.left_contractions)

    @property
    def right_rank(self) -> int:
        return len(self.right_contractions)


@lru_cache(maxsize=None)
def tensor_data(q: int) -> TensorData:
    if not 0 < q < 1 << (V_DIM * U_DIM * V_DIM):
        raise ValueError("q must be a nonzero V tensor U tensor V vector")
    left_slices = []
    for left in range(V_DIM):
        value = 0
        for middle in range(U_DIM):
            for right in range(V_DIM):
                old_position = (left * U_DIM + middle) * V_DIM + right
                if q >> old_position & 1:
                    value ^= 1 << (middle * V_DIM + right)
        left_slices.append(value)
    right_slices = []
    for right in range(V_DIM):
        value = 0
        for left in range(V_DIM):
            for middle in range(U_DIM):
                old_position = (left * U_DIM + middle) * V_DIM + right
                if q >> old_position & 1:
                    value ^= 1 << (left * U_DIM + middle)
        right_slices.append(value)
    right_support_rows = []
    for left in range(V_DIM):
        for middle in range(U_DIM):
            value = 0
            for right in range(V_DIM):
                old_position = (left * U_DIM + middle) * V_DIM + right
                if q >> old_position & 1:
                    value ^= 1 << right
            right_support_rows.append(value)
    answer = TensorData(
        left_contractions=gf2_canonical_basis(left_slices),
        right_contractions=gf2_canonical_basis(right_slices),
        right_support=gf2_canonical_basis(right_support_rows),
    )
    if len(answer.right_support) != answer.right_rank:
        raise RuntimeError("right contraction and support ranks disagree")
    return answer


def core_f(q: int, ell: int) -> GF2Basis:
    data = tensor_data(q)
    support_times_ell = gf2_tensor_subspace(
        data.right_support, (ell,), U_DIM
    )
    return gf2_canonical_basis(
        (*data.right_contractions, *support_times_ell)
    )


def valid_pair(q: int, ell: int) -> bool:
    return len(core_f(q, ell)) <= 3


@dataclass(frozen=True)
class PairOrbit:
    q: int
    ell: int
    stabilizer: tuple[int, ...]

    @property
    def orbit_size(self) -> int:
        return GROUP_ORDER // len(self.stabilizer)


def classify_q_ell_pairs(
    group: Sequence[GroupElement],
) -> tuple[tuple[PairOrbit, ...], dict[str, object]]:
    started = time.monotonic()
    universe = {
        (q, ell)
        for q in range(1, 1 << (V_DIM * U_DIM * V_DIM))
        for ell in range(1, 1 << U_DIM)
        if valid_pair(q, ell)
    }
    remaining = set(universe)
    records = []
    transformations = 0
    while remaining:
        q, ell = min(remaining)
        images = {
            (
                gf2_apply_linear_map(element.q_columns, q),
                gf2_apply_linear_map(element.u_columns, ell),
            )
            for element in group
        }
        transformations += len(group)
        if not images <= universe:
            raise RuntimeError("valid pair universe is not group-stable")
        stabilizer = tuple(
            index
            for index, element in enumerate(group)
            if (
                gf2_apply_linear_map(element.q_columns, q) == q
                and gf2_apply_linear_map(element.u_columns, ell) == ell
            )
        )
        if len(images) * len(stabilizer) != GROUP_ORDER:
            raise RuntimeError("q-ell orbit-stabilizer failure")
        records.append(PairOrbit(q=q, ell=ell, stabilizer=stabilizer))
        remaining.difference_update(images)
    if sum(record.orbit_size for record in records) != len(universe):
        raise RuntimeError("q-ell orbit list does not exhaust its universe")
    distributions = Counter()
    for record in records:
        data = tensor_data(record.q)
        distributions[
            (
                data.left_rank,
                data.right_rank,
                len(core_f(record.q, record.ell)),
                len(record.stabilizer),
            )
        ] += 1
    return tuple(records), {
        "valid_labeled_pair_count": len(universe),
        "pair_orbit_count": len(records),
        "group_transformations": transformations,
        "distribution_by_left_right_coreF_stabilizer": {
            ",".join(map(str, key)): count
            for key, count in sorted(distributions.items())
        },
        "elapsed_seconds": time.monotonic() - started,
    }


def serialize_pair_orbit(index: int, pair: PairOrbit) -> dict[str, object]:
    data = tensor_data(pair.q)
    terms = []
    for left in range(V_DIM):
        for middle in range(U_DIM):
            for right in range(V_DIM):
                position = (left * U_DIM + middle) * V_DIM + right
                if pair.q >> position & 1:
                    terms.append([left, middle, right])
    return {
        "pair_orbit_index": index,
        "q_bits": pair.q,
        "q_tensor_terms": terms,
        "ell_bits": pair.ell,
        "ell_support_indices": [
            index for index in range(U_DIM) if pair.ell >> index & 1
        ],
        "left_rank": data.left_rank,
        "right_rank": data.right_rank,
        "core_f_dimension": len(core_f(pair.q, pair.ell)),
        "stabilizer_order": len(pair.stabilizer),
        "orbit_size": pair.orbit_size,
    }


@dataclass(frozen=True)
class PairChoiceCount:
    pair_orbit_index: int
    local_flag_count: int
    e_f_pair_count: int
    viable_e_f_pair_count: int
    stabilizer_order: int
    orbit_size: int
    left_rank: int
    right_rank: int
    core_f_dimension: int
    universal_c_dimensions: tuple[tuple[int, int], ...]


def count_local_flags(
    pair_orbit_index: int,
    pair: PairOrbit,
) -> PairChoiceCount:
    data = tensor_data(pair.q)
    full_e = gf2_standard_basis(U_DIM * V_DIM)
    full_f = gf2_standard_basis(V_DIM * U_DIM)
    e_choices = subspaces_containing(
        data.left_contractions, full_e, 3
    )
    f_core = core_f(pair.q, pair.ell)
    f_choices = subspaces_containing(f_core, full_f, 3)
    core_p = gf2_tensor_subspace(
        data.left_contractions, (pair.ell,), U_DIM
    )
    u_basis = gf2_standard_basis(U_DIM)
    count = 0
    viable = 0
    c_dimensions = Counter()
    for e_space in e_choices:
        e_times_u = gf2_tensor_subspace(e_space, u_basis, U_DIM)
        for f_space in f_choices:
            u_times_f = gf2_tensor_subspace(u_basis, f_space, V_DIM * U_DIM)
            universal_c = gf2_intersection_basis(e_times_u, u_times_f)
            p_count = gaussian_binomial(
                len(universal_c) - len(core_p),
                4 - len(core_p),
            )
            if p_count:
                viable += 1
                c_dimensions[len(universal_c)] += 1
                count += p_count
    return PairChoiceCount(
        pair_orbit_index=pair_orbit_index,
        local_flag_count=count,
        e_f_pair_count=len(e_choices) * len(f_choices),
        viable_e_f_pair_count=viable,
        stabilizer_order=len(pair.stabilizer),
        orbit_size=pair.orbit_size,
        left_rank=data.left_rank,
        right_rank=data.right_rank,
        core_f_dimension=len(f_core),
        universal_c_dimensions=tuple(sorted(c_dimensions.items())),
    )


def serialize_count(record: PairChoiceCount) -> dict[str, object]:
    return {
        "pair_orbit_index": record.pair_orbit_index,
        "local_flag_count": record.local_flag_count,
        "e_f_pair_count": record.e_f_pair_count,
        "viable_e_f_pair_count": record.viable_e_f_pair_count,
        "stabilizer_order": record.stabilizer_order,
        "pair_orbit_size": record.orbit_size,
        "left_rank": record.left_rank,
        "right_rank": record.right_rank,
        "core_f_dimension": record.core_f_dimension,
        "universal_c_dimension_counts": {
            str(dimension): count
            for dimension, count in record.universal_c_dimensions
        },
    }


def enumerate_local_flags(
    pair: PairOrbit,
) -> tuple[tuple[GF2Basis, GF2Basis, GF2Basis], ...]:
    data = tensor_data(pair.q)
    e_choices = subspaces_containing(
        data.left_contractions,
        gf2_standard_basis(U_DIM * V_DIM),
        3,
    )
    f_choices = subspaces_containing(
        core_f(pair.q, pair.ell),
        gf2_standard_basis(V_DIM * U_DIM),
        3,
    )
    core_p = gf2_tensor_subspace(
        data.left_contractions, (pair.ell,), U_DIM
    )
    u_basis = gf2_standard_basis(U_DIM)
    records = []
    for e_space in e_choices:
        e_times_u = gf2_tensor_subspace(e_space, u_basis, U_DIM)
        for f_space in f_choices:
            u_times_f = gf2_tensor_subspace(u_basis, f_space, V_DIM * U_DIM)
            universal_c = gf2_intersection_basis(e_times_u, u_times_f)
            for p_space in subspaces_containing(core_p, universal_c, 4):
                records.append((e_space, f_space, p_space))
    return tuple(records)


def transform_local_flag(
    flag: tuple[GF2Basis, GF2Basis, GF2Basis],
    element: GroupElement,
) -> tuple[GF2Basis, GF2Basis, GF2Basis]:
    e_space, f_space, p_space = flag
    return (
        gf2_image_basis(element.e_columns, e_space),
        gf2_image_basis(element.f_columns, f_space),
        gf2_image_basis(element.p_columns, p_space),
    )


def classify_local_pilot(
    pair: PairOrbit,
    group: Sequence[GroupElement],
    *,
    max_orbits: int | None,
    max_seconds: float | None,
) -> dict[str, object]:
    started = time.monotonic()
    universe = set(enumerate_local_flags(pair))
    remaining = set(universe)
    queue = list(universe)
    heapq.heapify(queue)
    orbit_count = 0
    transformations = 0
    orbit_sizes = Counter()
    while remaining:
        seed = heapq.heappop(queue)
        while seed not in remaining:
            seed = heapq.heappop(queue)
        images = {
            transform_local_flag(seed, group[index])
            for index in pair.stabilizer
        }
        transformations += len(pair.stabilizer)
        if not images <= universe:
            raise RuntimeError("local flag universe is not stabilizer-stable")
        orbit_sizes[len(images)] += 1
        orbit_count += 1
        remaining.difference_update(images)
        if max_orbits is not None and orbit_count >= max_orbits:
            break
        if (
            max_seconds is not None
            and time.monotonic() - started >= max_seconds
        ):
            break
    elapsed = time.monotonic() - started
    covered = len(universe) - len(remaining)
    return {
        "status": "complete" if not remaining else "partial_pilot",
        "local_flag_count": len(universe),
        "covered_local_flag_count": covered,
        "remaining_local_flag_count": len(remaining),
        "local_flag_orbit_count": orbit_count,
        "stabilizer_order": len(pair.stabilizer),
        "group_transformations": transformations,
        "orbit_size_distribution": {
            str(size): count for size, count in sorted(orbit_sizes.items())
        },
        "elapsed_seconds": elapsed,
        "transformations_per_second": (
            transformations / elapsed if elapsed else None
        ),
    }


def serialize_flag(
    flag: tuple[GF2Basis, GF2Basis, GF2Basis],
) -> dict[str, list[int]]:
    e_space, f_space, p_space = flag
    return {
        "e_basis": list(e_space),
        "f_basis": list(f_space),
        "p_basis": list(p_space),
    }


def classify_local_orbits_exact(
    pair_orbit_index: int,
    pair: PairOrbit,
    group: Sequence[GroupElement],
) -> dict[str, object]:
    started = time.monotonic()
    universe = set(enumerate_local_flags(pair))
    remaining = set(universe)
    queue = list(universe)
    heapq.heapify(queue)
    orbit_records = []
    transformations = 0
    orbit_sizes = Counter()
    stabilizer_orders = Counter()
    while remaining:
        seed = heapq.heappop(queue)
        while seed not in remaining:
            seed = heapq.heappop(queue)
        images = set()
        stabilizer = []
        for group_index in pair.stabilizer:
            image = transform_local_flag(seed, group[group_index])
            images.add(image)
            if image == seed:
                stabilizer.append(group_index)
        transformations += len(pair.stabilizer)
        if not images <= universe:
            raise RuntimeError("local flag universe is not stabilizer-stable")
        if len(images) * len(stabilizer) != len(pair.stabilizer):
            raise RuntimeError("local flag orbit-stabilizer failure")
        if any(image not in remaining for image in images):
            raise RuntimeError("two local orbit records overlap")
        remaining.difference_update(images)
        orbit_sizes[len(images)] += 1
        stabilizer_orders[len(stabilizer)] += 1
        orbit_records.append(
            {
                "representative": serialize_flag(seed),
                "local_orbit_size": len(images),
                "full_group_orbit_size": pair.orbit_size * len(images),
                "full_flag_stabilizer_group_indices": stabilizer,
            }
        )
    elapsed = time.monotonic() - started
    covered = sum(
        int(record["local_orbit_size"]) for record in orbit_records
    )
    if covered != len(universe):
        raise RuntimeError("local orbit sizes do not cover the universe")
    return {
        "pair_orbit_index": pair_orbit_index,
        "pair_stabilizer_group_indices": list(pair.stabilizer),
        "pair_stabilizer_order": len(pair.stabilizer),
        "pair_orbit_size": pair.orbit_size,
        "local_flag_count": len(universe),
        "local_flag_orbit_count": len(orbit_records),
        "covered_local_flag_count": covered,
        "orbit_size_distribution": {
            str(size): count for size, count in sorted(orbit_sizes.items())
        },
        "full_flag_stabilizer_order_distribution": {
            str(order): count
            for order, count in sorted(stabilizer_orders.items())
        },
        "group_transformations": transformations,
        "elapsed_seconds": elapsed,
        "orbits": orbit_records,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--qell-only", action="store_true")
    parser.add_argument(
        "--count-orbits",
        type=int,
        default=0,
        help="count local homogeneous flags for this many q-ell orbits",
    )
    parser.add_argument(
        "--classify-indices",
        help="comma-separated one-based q-ell orbit indices for a local pilot",
    )
    parser.add_argument("--max-local-orbits", type=int)
    parser.add_argument("--max-local-seconds", type=float)
    parser.add_argument("--full-quotient", action="store_true")
    parser.add_argument("--quiet", action="store_true")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.count_orbits < 0:
        parser.error("--count-orbits must be nonnegative")

    started = time.monotonic()
    group = group_elements()
    pairs, pair_summary = classify_q_ell_pairs(group)
    result: dict[str, object] = {
        "field": "GF(2)",
        "profile": "direct-(3,2) P9",
        "layers": [[3, 2], [3, 3], [4, 1], [0, 1]],
        "group": {"name": "GL(3,2) x GL(2,2)", "order": GROUP_ORDER},
        "q_ell_pairs": pair_summary,
        "q_ell_pair_orbit_representatives": [
            serialize_pair_orbit(index, pair)
            for index, pair in enumerate(pairs, start=1)
        ],
    }
    if not args.qell_only and args.count_orbits:
        count_started = time.monotonic()
        selected = pairs[: args.count_orbits]
        counts = [
            count_local_flags(index, pair)
            for index, pair in enumerate(selected, start=1)
        ]
        result["local_count_pilot"] = {
            "selected_pair_orbit_indices": list(
                range(1, len(selected) + 1)
            ),
            "records": [serialize_count(record) for record in counts],
            "compressed_local_flag_count": sum(
                record.local_flag_count for record in counts
            ),
            "orbit_weighted_raw_flag_count": sum(
                record.local_flag_count * record.orbit_size
                for record in counts
            ),
            "stabilizer_transformations_upper_bound": sum(
                record.local_flag_count * record.stabilizer_order
                for record in counts
            ),
            "elapsed_seconds": time.monotonic() - count_started,
        }
    if args.classify_indices:
        indices = tuple(
            int(value) for value in args.classify_indices.split(",")
        )
        if any(index < 1 or index > len(pairs) for index in indices):
            parser.error("a classify index lies outside the q-ell orbit list")
        result["local_orbit_pilot"] = {
            "selected_pair_orbit_indices": list(indices),
            "records": [
                {
                    "pair_orbit_index": index,
                    **classify_local_pilot(
                        pairs[index - 1],
                        group,
                        max_orbits=args.max_local_orbits,
                        max_seconds=args.max_local_seconds,
                    ),
                }
                for index in indices
            ],
        }
    if args.full_quotient:
        quotient_started = time.monotonic()
        quotient_records = [
            classify_local_orbits_exact(index, pair, group)
            for index, pair in enumerate(pairs, start=1)
        ]
        total_orbits = sum(
            int(record["local_flag_orbit_count"])
            for record in quotient_records
        )
        total_local_flags = sum(
            int(record["covered_local_flag_count"])
            for record in quotient_records
        )
        total_labeled_flags = sum(
            int(record["covered_local_flag_count"])
            * int(record["pair_orbit_size"])
            for record in quotient_records
        )
        if total_labeled_flags != EXPECTED_RAW_FLAGS:
            raise RuntimeError("full quotient does not recover raw flag count")
        result["group_element_table"] = [
            {
                "group_index": index,
                "u_columns": list(element.u_columns),
                "v_columns": list(element.v_columns),
            }
            for index, element in enumerate(group)
        ]
        result["full_homogeneous_quotient"] = {
            "pair_family_records": quotient_records,
            "homogeneous_orbit_count": total_orbits,
            "compressed_local_flag_count": total_local_flags,
            "orbit_weighted_labeled_flag_count": total_labeled_flags,
            "group_transformations": sum(
                int(record["group_transformations"])
                for record in quotient_records
            ),
            "elapsed_seconds": time.monotonic() - quotient_started,
        }
    result["elapsed_seconds"] = time.monotonic() - started
    text = json.dumps(result, indent=2, sort_keys=True)
    if args.output:
        args.output.write_text(text + "\n", encoding="utf-8")
    if not args.quiet:
        print(text)
    elif args.full_quotient:
        print(
            json.dumps(
                {
                    "elapsed_seconds": result["elapsed_seconds"],
                    **result["full_homogeneous_quotient"],
                    "pair_family_records": "preserved in output",
                },
                indent=2,
                sort_keys=True,
            )
        )


if __name__ == "__main__":
    main()
