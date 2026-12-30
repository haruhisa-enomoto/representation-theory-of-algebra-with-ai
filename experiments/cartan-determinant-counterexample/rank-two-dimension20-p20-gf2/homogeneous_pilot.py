#!/usr/bin/env python3
"""Exact homogeneous-orbit pilot for D20 direct-(3,2)-P20 over GF(2)."""

from __future__ import annotations

import argparse
import json
import sys
import time
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    gf2_image_basis,
    gf2_invertible_column_matrices,
    gf2_standard_basis,
    gf2_subspaces_inside,
    gf2_tensor_endomorphism_columns,
    gf2_universal_bipartite_next,
)


ARROWS = (3, 2)
TARGETS = ((3, 2), (2, 3), (2, 2), (1, 2), (0, 1))
GROUP_ORDER = 1008
DATA = ROOT / "data/cartan-determinant-counterexample"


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
                for degree in range(1, 6)
            ),
        )
        for g0 in gf2_invertible_column_matrices(3)
        for g1 in gf2_invertible_column_matrices(2)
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
            raise RuntimeError("stabilizer order does not divide 1008")
        return GROUP_ORDER // len(self.stabilizer)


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
            raise RuntimeError("single-space universe is not stable")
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
        remaining.difference_update(images)
    return tuple(rows), transformations


def quadratic_orbits(group):
    started = time.monotonic()
    full = tuple(gf2_standard_basis(6))
    choices0 = gf2_subspaces_inside(full, 2)
    choices1 = gf2_subspaces_inside(full, 3)
    all_group = tuple(range(GROUP_ORDER))
    first, transformations = classify_single(
        choices0,
        0,
        2,
        all_group,
        group,
    )
    h1 = (tuple(gf2_standard_basis(3)), tuple(gf2_standard_basis(2)))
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
            FlagOrbit((h1, (h0, h1_space)), stabilizer)
            for h1_space, stabilizer in second
        )
    raw = sum(row.orbit_size for row in rows)
    if raw != 908_145:
        raise RuntimeError("quadratic orbit census does not recover 908145")
    return tuple(rows), {
        "degree": 2,
        "raw_flag_count": raw,
        "flag_orbit_count": len(rows),
        "group_transformations": transformations,
        "stabilizer_size_distribution": {
            str(key): value
            for key, value in sorted(
                Counter(len(row.stabilizer) for row in rows).items()
            )
        },
        "orbit_size_distribution": {
            str(key): value
            for key, value in sorted(
                Counter(row.orbit_size for row in rows).items()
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
    universal_dimensions = Counter()
    local_choice_distribution = Counter()
    parent_total = len(flags)
    for parent_index, parent in enumerate(flags, start=1):
        universal = gf2_universal_bipartite_next(
            parent.signature[-1],
            ARROWS,
            degree - 1,
        )
        dimension_key = (len(universal[0]), len(universal[1]))
        universal_dimensions[dimension_key] += 1
        choices0 = gf2_subspaces_inside(universal[0], target[0])
        choices1 = gf2_subspaces_inside(universal[1], target[1])
        choices = tuple((h0, h1) for h0 in choices0 for h1 in choices1)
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
                raise RuntimeError("layer universe is not stabilizer-stable")
            stabilizer = tuple(
                index
                for index in parent.stabilizer
                if transform_layer(seed, degree, group[index]) == seed
            )
            if len(images) * len(stabilizer) != len(parent.stabilizer):
                raise RuntimeError("layer orbit-stabilizer failed")
            output.append(
                FlagOrbit((*parent.signature, seed), stabilizer)
            )
            remaining.difference_update(images)
        if parent_index % 5000 == 0:
            elapsed = time.monotonic() - started
            print(
                f"degree {degree}: {parent_index}/{parent_total} parents, "
                f"{len(output)} child orbits, {elapsed:.1f}s",
                file=sys.stderr,
                flush=True,
            )
    if sum(row.orbit_size for row in output) != raw:
        raise RuntimeError("child orbits do not recover the raw extensions")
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
            for (left, right), value in sorted(universal_dimensions.items())
        },
        "local_choice_count_distribution": {
            str(key): value
            for key, value in sorted(local_choice_distribution.items())
        },
        "stabilizer_size_distribution": {
            str(key): value
            for key, value in sorted(
                Counter(len(row.stabilizer) for row in output).items()
            )
        },
        "orbit_size_distribution": {
            str(key): value
            for key, value in sorted(
                Counter(row.orbit_size for row in output).items()
            )
        },
        "seconds": time.monotonic() - started,
    }


def serialize_signature(signature):
    return [
        {"h0_basis": list(layer[0]), "h1_basis": list(layer[1])}
        for layer in signature
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through-degree", type=int, default=5)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--omit-representatives", action="store_true")
    args = parser.parse_args()
    if not 2 <= args.through_degree <= 5:
        raise ValueError("through-degree must lie from 2 through 5")
    output_path = args.output or DATA / (
        "rank-two-dimension20-p20-gf2-homogeneous.json"
        if args.through_degree == 5
        else (
            "rank-two-dimension20-p20-gf2-"
            f"homogeneous-through-d{args.through_degree}.json"
        )
    )

    all_started = time.monotonic()
    group_started = time.monotonic()
    group = build_group()
    group_seconds = time.monotonic() - group_started
    flags, quadratic = quadratic_orbits(group)
    stages = [quadratic]
    print(
        f"degree 2: {len(flags)} orbits in {quadratic['seconds']:.2f}s",
        file=sys.stderr,
        flush=True,
    )
    for degree in range(3, args.through_degree + 1):
        flags, stage = extend(flags, TARGETS[degree - 1], degree, group)
        stages.append(stage)
        print(
            f"degree {degree}: {len(flags)} orbits, "
            f"raw {stage['raw_flag_count']}, {stage['seconds']:.2f}s",
            file=sys.stderr,
            flush=True,
        )
        if not flags:
            break

    output = {
        "schema": "rank2-d20-p20-gf2-homogeneous-v1",
        "status": "verified-computationally",
        "scope": (
            "exact quotient-dual homogeneous flags for D20 "
            "direct-(3,2)-P20 through the recorded degree"
        ),
        "field": "GF(2)",
        "arrow_counts": list(ARROWS),
        "target_layers": [list(layer) for layer in TARGETS],
        "group": {
            "name": "GL(3,2) x GL(2,2)",
            "order": GROUP_ORDER,
            "seconds": group_seconds,
        },
        "through_degree": len(flags[0].signature) if flags else stages[-1]["degree"],
        "stages": stages,
        "terminal_orbit_count": len(flags),
        "terminal_raw_flag_count": (
            sum(row.orbit_size for row in flags) if flags else 0
        ),
        "terminal_representatives": (
            None
            if args.omit_representatives
            else [
                {
                    "signature": serialize_signature(row.signature),
                    "stabilizer_order": len(row.stabilizer),
                    "orbit_size": row.orbit_size,
                }
                for row in flags
            ]
        ),
        "seconds": time.monotonic() - all_started,
        "command": (
            "uv run python experiments/cartan-determinant-counterexample/"
            "rank-two-dimension20-p20-gf2/homogeneous_pilot.py "
            "--through-degree "
            f"{args.through_degree} --output {output_path}"
        ),
    }
    output_path.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({key: output[key] for key in (
        "through_degree",
        "terminal_orbit_count",
        "terminal_raw_flag_count",
        "seconds",
    )}, indent=2))
    print(f"wrote {output_path}")


if __name__ == "__main__":
    main()
