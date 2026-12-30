#!/usr/bin/env python3
"""Exact stagewise homogeneous-orbit census for D23 P24 over GF(2)."""

from __future__ import annotations

import argparse
import collections
import json
import shlex
import sys
import time
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path


ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    gf2_bipartite_arrow_lift_gauge_basis,
    gf2_bipartite_tail_slots,
    gf2_image_basis,
    gf2_invertible_column_matrices,
    gf2_minimal_bipartite_relation_layers,
    gf2_standard_basis,
    gf2_subspaces_inside,
    gf2_tensor_endomorphism_columns,
    gf2_universal_bipartite_next,
)


ARROWS = (3, 2)
TARGETS = ((3, 2), (2, 3), (4, 2), (0, 5))
GROUP_ORDER = 1_008
EXPECTED_QUADRATIC_RAW = 908_145


def tensor_columns(*factors):
    answer = tuple(factors[0])
    for factor in factors[1:]:
        answer = gf2_tensor_endomorphism_columns(answer, factor)
    return answer


def tensor_action(g0, g1, start, degree):
    factors = []
    vertex = start
    for _ in range(degree):
        factors.append(g0 if vertex == 0 else g1)
        vertex = 1 - vertex
    return tensor_columns(*factors)


@dataclass(frozen=True)
class GroupElement:
    g0: tuple[int, ...]
    g1: tuple[int, ...]
    actions: tuple[tuple[tuple[int, ...], tuple[int, ...]], ...]


def build_group():
    group = tuple(
        GroupElement(
            tuple(g0),
            tuple(g1),
            tuple(
                (
                    tensor_action(g0, g1, 0, degree),
                    tensor_action(g0, g1, 1, degree),
                )
                for degree in range(1, len(TARGETS) + 1)
            ),
        )
        for g0 in gf2_invertible_column_matrices(ARROWS[0])
        for g1 in gf2_invertible_column_matrices(ARROWS[1])
    )
    if len(group) != GROUP_ORDER:
        raise RuntimeError("GL(3,2) x GL(2,2) order changed")
    return group


@lru_cache(maxsize=None)
def transformed_space(columns, basis):
    return gf2_image_basis(columns, basis)


def transform_layer(layer, degree, element):
    return (
        transformed_space(element.actions[degree - 1][0], layer[0]),
        transformed_space(element.actions[degree - 1][1], layer[1]),
    )


@dataclass(frozen=True)
class FlagOrbit:
    signature: tuple
    stabilizer: tuple[int, ...]

    @property
    def orbit_size(self):
        if GROUP_ORDER % len(self.stabilizer):
            raise RuntimeError("a stabilizer order does not divide 1008")
        return GROUP_ORDER // len(self.stabilizer)


def subspaces_or_empty(space, dimension):
    return (
        ()
        if dimension > len(space)
        else gf2_subspaces_inside(space, dimension)
    )


def classify_single(choices, start, degree, subgroup, group):
    universe = frozenset(choices)
    remaining = set(universe)
    rows = []
    transformations = 0
    while remaining:
        seed = min(remaining)
        images = {
            transformed_space(
                group[index].actions[degree - 1][start],
                seed,
            )
            for index in subgroup
        }
        transformations += len(subgroup)
        if not images <= universe:
            raise RuntimeError("a single-space universe is not stable")
        stabilizer = tuple(
            index
            for index in subgroup
            if transformed_space(
                group[index].actions[degree - 1][start],
                seed,
            )
            == seed
        )
        if len(images) * len(stabilizer) != len(subgroup):
            raise RuntimeError("single-space orbit-stabilizer failed")
        rows.append((seed, stabilizer))
        remaining -= images
    return tuple(rows), transformations


def quadratic_orbits(group):
    started = time.monotonic()
    full = tuple(gf2_standard_basis(ARROWS[0] * ARROWS[1]))
    choices0 = gf2_subspaces_inside(full, TARGETS[1][0])
    choices1 = gf2_subspaces_inside(full, TARGETS[1][1])
    all_group = tuple(range(GROUP_ORDER))
    first, transformations = classify_single(
        choices0,
        0,
        2,
        all_group,
        group,
    )
    arrow_layer = (
        tuple(gf2_standard_basis(ARROWS[0])),
        tuple(gf2_standard_basis(ARROWS[1])),
    )
    rows = []
    for h0, stabilizer0 in first:
        second, local = classify_single(
            choices1,
            1,
            2,
            stabilizer0,
            group,
        )
        transformations += local
        rows.extend(
            FlagOrbit(
                (arrow_layer, (h0, h1)),
                stabilizer,
            )
            for h1, stabilizer in second
        )
    raw = sum(row.orbit_size for row in rows)
    if raw != EXPECTED_QUADRATIC_RAW:
        raise RuntimeError("quadratic orbits do not recover 908145 flags")
    return tuple(rows), {
        "degree": 2,
        "target_dimensions": list(TARGETS[1]),
        "raw_flag_count": raw,
        "flag_orbit_count": len(rows),
        "group_transformations": transformations,
        "stabilizer_size_distribution": {
            str(key): value
            for key, value in sorted(
                collections.Counter(
                    len(row.stabilizer) for row in rows
                ).items()
            )
        },
        "seconds": time.monotonic() - started,
    }


def extend(flags, target, degree, group):
    started = time.monotonic()
    output = []
    raw = 0
    representative_choices = 0
    transformations = 0
    universal_dimensions = collections.Counter()
    local_choice_distribution = collections.Counter()
    total = len(flags)
    for parent_index, parent in enumerate(flags, start=1):
        universal = gf2_universal_bipartite_next(
            parent.signature[-1],
            ARROWS,
            degree - 1,
        )
        universal_dimensions[(len(universal[0]), len(universal[1]))] += 1
        choices0 = subspaces_or_empty(universal[0], target[0])
        choices1 = subspaces_or_empty(universal[1], target[1])
        choices = tuple(
            (h0, h1) for h0 in choices0 for h1 in choices1
        )
        local_choice_distribution[len(choices)] += 1
        representative_choices += len(choices)
        raw += parent.orbit_size * len(choices)
        universe = frozenset(choices)
        remaining = set(universe)
        while remaining:
            seed = min(remaining)
            images = {
                transform_layer(seed, degree, group[index])
                for index in parent.stabilizer
            }
            transformations += len(parent.stabilizer)
            if not images <= universe:
                raise RuntimeError("a child-layer universe is not stable")
            stabilizer = tuple(
                index
                for index in parent.stabilizer
                if transform_layer(seed, degree, group[index]) == seed
            )
            if len(images) * len(stabilizer) != len(parent.stabilizer):
                raise RuntimeError("child-layer orbit-stabilizer failed")
            output.append(
                FlagOrbit((*parent.signature, seed), stabilizer)
            )
            remaining -= images
        if parent_index % 100 == 0:
            print(
                f"degree {degree}: {parent_index}/{total} parents, "
                f"{len(output)} child orbits",
                file=sys.stderr,
                flush=True,
            )
    recovered = sum(row.orbit_size for row in output)
    if recovered != raw:
        raise RuntimeError("child orbits do not recover raw extensions")
    return tuple(output), {
        "degree": degree,
        "target_dimensions": list(target),
        "raw_flag_count": raw,
        "flag_orbit_count": len(output),
        "representative_parent_orbits": len(flags),
        "representative_choice_count": representative_choices,
        "group_transformations": transformations,
        "universal_dimension_distribution": {
            f"{left},{right}": value
            for (left, right), value in sorted(
                universal_dimensions.items()
            )
        },
        "local_choice_count_distribution": {
            str(key): value
            for key, value in sorted(
                local_choice_distribution.items()
            )
        },
        "stabilizer_size_distribution": {
            str(key): value
            for key, value in sorted(
                collections.Counter(
                    len(row.stabilizer) for row in output
                ).items()
            )
        },
        "seconds": time.monotonic() - started,
    }


def serialize_signature(signature):
    return [
        {
            "h0_basis": list(layer[0]),
            "h1_basis": list(layer[1]),
        }
        for layer in signature
    ]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    started = time.monotonic()
    group_started = time.monotonic()
    group = build_group()
    group_seconds = time.monotonic() - group_started
    flags, quadratic = quadratic_orbits(group)
    stages = [quadratic]
    print(
        f"degree 2: {len(flags)} orbits, {quadratic['seconds']:.2f}s",
        file=sys.stderr,
        flush=True,
    )
    for degree in range(3, len(TARGETS) + 1):
        flags, stage = extend(
            flags,
            TARGETS[degree - 1],
            degree,
            group,
        )
        stages.append(stage)
        print(
            f"degree {degree}: {len(flags)} orbits, "
            f"raw {stage['raw_flag_count']}, {stage['seconds']:.2f}s",
            file=sys.stderr,
            flush=True,
        )

    raw = sum(row.orbit_size for row in flags)
    if raw != stages[-1]["raw_flag_count"]:
        raise RuntimeError("terminal orbit weights changed")
    representatives = []
    for index, row in enumerate(flags, start=1):
        completed = (*row.signature, ((), ()))
        minimal = gf2_minimal_bipartite_relation_layers(
            completed,
            ARROWS,
        )
        slots = gf2_bipartite_tail_slots(
            completed,
            minimal,
            ARROWS,
            relation_degrees=(2, 3),
        )
        gauge = gf2_bipartite_arrow_lift_gauge_basis(
            completed,
            ARROWS,
            slots,
        )
        representatives.append(
            {
                "homogeneous_orbit": index,
                "signature": serialize_signature(row.signature),
                "stabilizer_group_indices": list(row.stabilizer),
                "stabilizer_order": len(row.stabilizer),
                "homogeneous_orbit_size": row.orbit_size,
                "minimal_relation_dimensions": [
                    [len(layer[0]), len(layer[1])]
                    for layer in minimal
                ],
                "tail_slot_dimension": len(slots),
                "gauge_basis": list(gauge),
                "cubic_arrow_gauge_dimension": len(gauge),
                "tail_gauge_quotient_dimension": (
                    len(slots) - len(gauge)
                ),
                "tail_gauge_coset_upper_count": 1
                << (len(slots) - len(gauge)),
            }
        )
        if index % 500 == 0:
            print(
                f"capacities: {index}/{len(flags)} orbits",
                file=sys.stderr,
                flush=True,
            )

    total_tail_cover = sum(
        row["tail_gauge_coset_upper_count"] for row in representatives
    )
    output = {
        "schema": "rank-two-dimension23-p24-gf2-homogeneous-v1",
        "status": "verified-computationally",
        "scope": (
            "all P24 homogeneous quotient-dual GF(2) flags modulo "
            "GL(3,2) x GL(2,2), through degree 4"
        ),
        "field": "GF(2)",
        "arrow_counts": list(ARROWS),
        "target_layers": [list(layer) for layer in TARGETS],
        "group": {
            "name": "GL(3,2) x GL(2,2)",
            "order": len(group),
            "seconds": group_seconds,
        },
        "stages": stages,
        "terminal_raw_flag_count": raw,
        "terminal_homogeneous_orbit_count": len(flags),
        "terminal_representatives": representatives,
        "capacity": {
            "total_tail_gauge_cover_upper_count": total_tail_cover,
            "tail_slot_dimension_distribution": {
                str(key): value
                for key, value in sorted(
                    collections.Counter(
                        row["tail_slot_dimension"]
                        for row in representatives
                    ).items()
                )
            },
            "gauge_rank_distribution": {
                str(key): value
                for key, value in sorted(
                    collections.Counter(
                        row["cubic_arrow_gauge_dimension"]
                        for row in representatives
                    ).items()
                )
            },
            "tail_gauge_quotient_dimension_distribution": {
                str(key): value
                for key, value in sorted(
                    collections.Counter(
                        row["tail_gauge_quotient_dimension"]
                        for row in representatives
                    ).items()
                )
            },
        },
        "seconds": time.monotonic() - started,
        "command": "uv run python " + shlex.join(sys.argv),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(
        json.dumps(
            {
                "stage_counts": [
                    {
                        "degree": row["degree"],
                        "raw": row["raw_flag_count"],
                        "orbits": row["flag_orbit_count"],
                    }
                    for row in output["stages"]
                ],
                "capacity": output["capacity"],
                "seconds": output["seconds"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
