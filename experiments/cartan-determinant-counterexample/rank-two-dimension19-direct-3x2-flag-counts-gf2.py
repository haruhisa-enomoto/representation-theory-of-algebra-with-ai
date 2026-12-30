#!/usr/bin/env python3
"""Exact homogeneous GF(2) flag counts for dimension-19 direct-(3,2).

The state is a quotient-dual radical-layer flag.  At every nonterminal layer,
the program classifies the next pair of quotient-dual subspaces under the
stabilizer of the preceding flag.  The resulting stabilizer chain gives both
exact raw flag counts and exact arrow-change orbit counts without
materializing the raw flag universe.  A terminal layer can instead be counted
by Gaussian-binomial incidence, which is sufficient for the nine-profile
reconnaissance.
"""

from __future__ import annotations

import argparse
import itertools
import json
import sys
import time
from collections import Counter, deque
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Sequence


ROOT = Path(__file__).resolve().parents[2]
AUDIT = (
    ROOT
    / "data"
    / "cartan-determinant-counterexample"
    / "rank-two-dimension19-profile-audit.json"
)
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two import (  # noqa: E402
    GF2Basis,
    gf2_apply_linear_map,
    gf2_canonical_basis,
    gf2_extend_bipartite_left,
    gf2_extend_bipartite_right,
    gf2_image_basis,
    gf2_invertible_column_matrices,
    gf2_standard_basis,
    gf2_tensor_endomorphism_columns,
    gf2_universal_bipartite_next,
)


ARROWS = (3, 2)
GROUP_ORDER = 1008
MAX_NONZERO_DEGREE = 5
DualLayer = tuple[GF2Basis, GF2Basis]
Signature = tuple[DualLayer, ...]


def gaussian_binomial(ambient_dimension: int, target_dimension: int) -> int:
    """Return the binary Gaussian binomial coefficient."""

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
    """Enumerate subspaces once by unique reduced-row-echelon matrices."""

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
    answer = tuple(sorted(spaces))
    if len(answer) != gaussian_binomial(ambient_dimension, target_dimension):
        raise RuntimeError("RREF subspace enumeration failed its Gaussian count")
    return answer


@lru_cache(maxsize=None)
def subspaces_inside(
    ambient_basis: GF2Basis,
    target_dimension: int,
) -> tuple[GF2Basis, ...]:
    """Enumerate fixed-dimensional subspaces of a represented ambient space."""

    ambient = gf2_canonical_basis(ambient_basis)
    return tuple(
        gf2_image_basis(ambient, abstract)
        for abstract in abstract_subspaces(len(ambient), target_dimension)
    )


def tensor_columns(*factors: Sequence[int]) -> tuple[int, ...]:
    """Tensor a nonempty list of column-encoded linear maps."""

    if not factors:
        raise ValueError("at least one tensor factor is required")
    answer = tuple(factors[0])
    for factor in factors[1:]:
        answer = gf2_tensor_endomorphism_columns(answer, factor)
    return answer


def compose_matrices(
    left: Sequence[int],
    right: Sequence[int],
) -> tuple[int, ...]:
    """Compose column-encoded maps as ``left after right``."""

    return tuple(gf2_apply_linear_map(left, column) for column in right)


@dataclass(frozen=True)
class GroupElement:
    """One element of GL(3,2) x GL(2,2) and its tensor actions."""

    x_columns: tuple[int, ...]
    y_columns: tuple[int, ...]
    actions: tuple[tuple[tuple[int, ...], tuple[int, ...]], ...]


def tensor_action(
    x_columns: Sequence[int],
    y_columns: Sequence[int],
    start: int,
    degree: int,
) -> tuple[int, ...]:
    """Return the action on paths of fixed start and degree."""

    factors = []
    vertex = start
    for _ in range(degree):
        factors.append(x_columns if vertex == 0 else y_columns)
        vertex = 1 - vertex
    return tensor_columns(*factors)


def group_elements() -> tuple[GroupElement, ...]:
    """Enumerate the complete product group and all needed tensor actions."""

    answer = []
    for x_columns in gf2_invertible_column_matrices(ARROWS[0]):
        for y_columns in gf2_invertible_column_matrices(ARROWS[1]):
            actions = tuple(
                (
                    tensor_action(x_columns, y_columns, 0, degree),
                    tensor_action(x_columns, y_columns, 1, degree),
                )
                for degree in range(1, MAX_NONZERO_DEGREE + 1)
            )
            answer.append(
                GroupElement(
                    x_columns=tuple(x_columns),
                    y_columns=tuple(y_columns),
                    actions=actions,
                )
            )
    if len(answer) != GROUP_ORDER:
        raise RuntimeError("incorrect GL(3,2) x GL(2,2) order")
    return tuple(answer)


def generator_keys() -> tuple[tuple[tuple[int, ...], tuple[int, ...]], ...]:
    """Return five elementary generators of the product group."""

    identity_x = (1, 2, 4)
    identity_y = (1, 2)
    return (
        ((2, 1, 4), identity_y),
        ((1, 4, 2), identity_y),
        ((3, 2, 4), identity_y),
        (identity_x, (2, 1)),
        (identity_x, (3, 2)),
    )


def validate_generators() -> int:
    """Return the exact closure order of the selected generators."""

    identity = ((1, 2, 4), (1, 2))
    generators = generator_keys()
    closure = {identity}
    queue = deque((identity,))
    while queue:
        current_x, current_y = queue.popleft()
        for generator_x, generator_y in generators:
            product = (
                compose_matrices(generator_x, current_x),
                compose_matrices(generator_y, current_y),
            )
            if product not in closure:
                closure.add(product)
                queue.append(product)
    if len(closure) != GROUP_ORDER:
        raise RuntimeError("selected generators do not generate the product group")
    return len(closure)


@lru_cache(maxsize=None)
def transformed_space(
    columns: tuple[int, ...],
    basis: GF2Basis,
) -> GF2Basis:
    return gf2_image_basis(columns, basis)


def transform_layer(
    layer: DualLayer,
    degree: int,
    element: GroupElement,
) -> DualLayer:
    """Transform a quotient-dual layer by one product-group element."""

    return (
        transformed_space(element.actions[degree - 1][0], layer[0]),
        transformed_space(element.actions[degree - 1][1], layer[1]),
    )


def transform_signature(
    signature: Signature,
    element: GroupElement,
) -> Signature:
    """Transform every layer of a quotient-dual flag."""

    return tuple(
        transform_layer(layer, degree, element)
        for degree, layer in enumerate(signature, start=1)
    )


@dataclass(frozen=True)
class FlagOrbit:
    """Representative and stabilizer of one full-group flag orbit."""

    signature: Signature
    stabilizer: tuple[int, ...]

    @property
    def orbit_size(self) -> int:
        if GROUP_ORDER % len(self.stabilizer):
            raise RuntimeError("flag stabilizer order does not divide group order")
        return GROUP_ORDER // len(self.stabilizer)


def classify_single_subspaces(
    choices: Sequence[GF2Basis],
    *,
    start: int,
    degree: int,
    subgroup: Sequence[int],
    group: Sequence[GroupElement],
) -> tuple[tuple[GF2Basis, tuple[int, ...]], ...]:
    """Classify subspaces under a supplied exact subgroup."""

    universe = frozenset(choices)
    remaining = set(choices)
    records = []
    while remaining:
        seed = min(remaining)
        orbit = {
            transformed_space(
                group[index].actions[degree - 1][start],
                seed,
            )
            for index in subgroup
        }
        if not orbit <= universe:
            raise RuntimeError("subspace universe is not subgroup-stable")
        stabilizer = tuple(
            index
            for index in subgroup
            if transformed_space(
                group[index].actions[degree - 1][start],
                seed,
            )
            == seed
        )
        if len(orbit) * len(stabilizer) != len(subgroup):
            raise RuntimeError("subspace orbit-stabilizer check failed")
        records.append((seed, stabilizer))
        remaining.difference_update(orbit)
    return tuple(records)


def quadratic_flag_orbits(
    target: tuple[int, int],
    group: Sequence[GroupElement],
) -> tuple[FlagOrbit, ...]:
    """Classify pairs of quadratic quotient-dual spaces by a stabilizer chain."""

    full = gf2_canonical_basis(gf2_standard_basis(ARROWS[0] * ARROWS[1]))
    all_group = tuple(range(len(group)))
    choices0 = subspaces_inside(full, target[0])
    choices1 = subspaces_inside(full, target[1])
    first_orbits = classify_single_subspaces(
        choices0,
        start=0,
        degree=2,
        subgroup=all_group,
        group=group,
    )
    h1 = (
        gf2_canonical_basis(gf2_standard_basis(ARROWS[0])),
        gf2_canonical_basis(gf2_standard_basis(ARROWS[1])),
    )
    records = []
    for h0, stabilizer0 in first_orbits:
        second_orbits = classify_single_subspaces(
            choices1,
            start=1,
            degree=2,
            subgroup=stabilizer0,
            group=group,
        )
        for h1_space, stabilizer in second_orbits:
            records.append(
                FlagOrbit(
                    signature=(h1, (h0, h1_space)),
                    stabilizer=stabilizer,
                )
            )
    expected_raw = gaussian_binomial(6, target[0]) * gaussian_binomial(
        6, target[1]
    )
    if sum(record.orbit_size for record in records) != expected_raw:
        raise RuntimeError("quadratic pair orbits do not exhaust the raw pairs")
    return tuple(records)


def path_space_dimension(start: int, degree: int) -> int:
    """Return the ambient path-space dimension."""

    answer = 1
    vertex = start
    for _ in range(degree):
        answer *= ARROWS[vertex]
        vertex = 1 - vertex
    return answer


def right_extension_vectors(
    basis: GF2Basis,
    start: int,
    degree: int,
) -> tuple[int, ...]:
    """Extend on the right using the lexicographic tensor-bit layout."""

    arrow_count = ARROWS[(start + degree) % 2]
    vectors = []
    for value in basis:
        for arrow in range(arrow_count):
            source = value
            image = 0
            while source:
                bit = source & -source
                position = bit.bit_length() - 1
                image |= 1 << (arrow_count * position + arrow)
                source ^= bit
            vectors.append(image)
    return tuple(vectors)


def left_extension_vectors(
    basis: GF2Basis,
    start: int,
    degree: int,
) -> tuple[int, ...]:
    """Extend on the left using the lexicographic tensor-bit layout."""

    old_dimension = path_space_dimension(1 - start, degree)
    return tuple(
        value << (arrow * old_dimension)
        for arrow in range(ARROWS[start])
        for value in basis
    )


def validate_extension_shortcuts() -> None:
    """Match the bit-layout shortcuts against the maintained flag library."""

    for degree in range(1, MAX_NONZERO_DEGREE):
        for start in (0, 1):
            same = gf2_canonical_basis(
                gf2_standard_basis(path_space_dimension(start, degree))
            )
            opposite = gf2_canonical_basis(
                gf2_standard_basis(path_space_dimension(1 - start, degree))
            )
            if gf2_canonical_basis(
                right_extension_vectors(same, start, degree)
            ) != gf2_extend_bipartite_right(same, ARROWS, start, degree):
                raise RuntimeError("right-extension shortcut mismatch")
            if gf2_canonical_basis(
                left_extension_vectors(opposite, start, degree)
            ) != gf2_extend_bipartite_left(opposite, ARROWS, start, degree):
                raise RuntimeError("left-extension shortcut mismatch")


def universal_next_component_dimension(
    layer: DualLayer,
    start: int,
    degree: int,
) -> int:
    """Return one universal-next dimension without constructing its span."""

    same = layer[start]
    opposite = layer[1 - start]
    right = right_extension_vectors(same, start, degree)
    left = left_extension_vectors(opposite, start, degree)
    return len(right) + len(left) - len(gf2_canonical_basis((*right, *left)))


def terminal_choice_data(
    layer: DualLayer,
    degree: int,
    target: tuple[int, int],
) -> tuple[int, str]:
    """Return the terminal choice count and required-dimension signature."""

    dimensions: list[int | None] = []
    answer = 1
    for start in (0, 1):
        if target[start] == 0:
            dimensions.append(None)
            continue
        dimension = universal_next_component_dimension(layer, start, degree)
        dimensions.append(dimension)
        answer *= gaussian_binomial(dimension, target[start])
    key = ",".join("*" if value is None else str(value) for value in dimensions)
    return answer, key


def classify_layer_choices(
    flags: Sequence[FlagOrbit],
    target: tuple[int, int],
    degree: int,
    group: Sequence[GroupElement],
) -> tuple[tuple[FlagOrbit, ...], dict[str, object]]:
    """Extend every flag orbit and quotient the choices by its stabilizer."""

    started = time.monotonic()
    output = []
    representative_choice_count = 0
    raw_extension_count = 0
    transformation_count = 0
    universal_dimensions = Counter()
    orbit_universal_dimensions = Counter()
    for parent_index, parent in enumerate(flags, start=1):
        universal = gf2_universal_bipartite_next(
            parent.signature[-1],
            ARROWS,
            degree - 1,
        )
        dimension_key = f"{len(universal[0])},{len(universal[1])}"
        orbit_universal_dimensions[dimension_key] += 1
        universal_dimensions[dimension_key] += parent.orbit_size
        choices0 = subspaces_inside(universal[0], target[0])
        choices1 = subspaces_inside(universal[1], target[1])
        local_choice_count = len(choices0) * len(choices1)
        representative_choice_count += local_choice_count
        raw_extension_count += parent.orbit_size * local_choice_count
        if not local_choice_count:
            continue
        universe = {(h0, h1) for h0 in choices0 for h1 in choices1}
        remaining = set(universe)
        local_orbit_size_sum = 0
        while remaining:
            seed = min(remaining)
            images = {
                transform_layer(seed, degree, group[index])
                for index in parent.stabilizer
            }
            transformation_count += len(parent.stabilizer)
            if not images <= universe:
                raise RuntimeError("layer-choice universe is not stable")
            stabilizer = tuple(
                index
                for index in parent.stabilizer
                if transform_layer(seed, degree, group[index]) == seed
            )
            if len(images) * len(stabilizer) != len(parent.stabilizer):
                raise RuntimeError("layer orbit-stabilizer check failed")
            local_orbit_size_sum += len(images)
            output.append(
                FlagOrbit(
                    signature=(*parent.signature, seed),
                    stabilizer=stabilizer,
                )
            )
            remaining.difference_update(images)
        if local_orbit_size_sum != local_choice_count:
            raise RuntimeError(
                f"local layer choices failed to close at parent {parent_index}"
            )
    if sum(flag.orbit_size for flag in output) != raw_extension_count:
        raise RuntimeError("extended flag orbits do not exhaust the raw extensions")
    return tuple(output), {
        "raw_flag_count": raw_extension_count,
        "flag_orbit_count": len(output),
        "representative_parent_count": len(flags),
        "representative_choice_pair_count": representative_choice_count,
        "group_transformations": transformation_count,
        "universal_dimension_counts_weighted_by_raw_parent_flags": dict(
            sorted(universal_dimensions.items())
        ),
        "universal_dimension_counts_by_parent_orbit": dict(
            sorted(orbit_universal_dimensions.items())
        ),
        "elapsed_seconds": time.monotonic() - started,
    }


def terminal_layer_count(
    flags: Sequence[FlagOrbit],
    target: tuple[int, int],
    degree: int,
) -> dict[str, object]:
    """Count a final layer exactly without classifying its full orbits."""

    started = time.monotonic()
    raw_count = 0
    representative_choices = 0
    upper_bound_transformations = 0
    universal_dimensions = Counter()
    orbit_universal_dimensions = Counter()
    for parent in flags:
        local_count, dimension_key = terminal_choice_data(
            parent.signature[-1],
            degree - 1,
            target,
        )
        universal_dimensions[dimension_key] += parent.orbit_size
        orbit_universal_dimensions[dimension_key] += 1
        raw_count += parent.orbit_size * local_count
        representative_choices += local_count
        upper_bound_transformations += local_count * len(parent.stabilizer)
    return {
        "raw_flag_count": raw_count,
        "flag_orbit_count": None,
        "count_method": "exact terminal Gaussian-incidence count",
        "representative_parent_count": len(flags),
        "representative_choice_pair_count": representative_choices,
        "projected_full_stabilizer_transformations_upper_bound": (
            upper_bound_transformations
        ),
        "universal_dimension_counts_weighted_by_raw_parent_flags": dict(
            sorted(universal_dimensions.items())
        ),
        "universal_dimension_counts_by_parent_orbit": dict(
            sorted(orbit_universal_dimensions.items())
        ),
        "elapsed_seconds": time.monotonic() - started,
    }


def streaming_penultimate_and_terminal_counts(
    flags: Sequence[FlagOrbit],
    penultimate_target: tuple[int, int],
    terminal_target: tuple[int, int],
    penultimate_degree: int,
) -> tuple[dict[str, object], dict[str, object]]:
    """Count the last two layers without retaining penultimate flag orbits.

    For one representative parent flag, every possible penultimate layer has
    one transported copy over each flag in the parent orbit.  Its number of
    terminal extensions is invariant under transport.  Thus multiplying each
    representative choice by the parent orbit size and summing is exact; no
    penultimate stabilizer classification is needed.
    """

    started = time.monotonic()
    penultimate_raw_count = 0
    terminal_raw_count = 0
    representative_penultimate_choices = 0
    projected_penultimate_transformations = 0
    middle_universal_dimensions = Counter()
    middle_orbit_universal_dimensions = Counter()
    terminal_universal_dimensions = Counter()
    terminal_representative_universal_dimensions = Counter()
    for parent in flags:
        universal = gf2_universal_bipartite_next(
            parent.signature[-1],
            ARROWS,
            penultimate_degree - 1,
        )
        middle_key = f"{len(universal[0])},{len(universal[1])}"
        middle_universal_dimensions[middle_key] += parent.orbit_size
        middle_orbit_universal_dimensions[middle_key] += 1
        choices0 = subspaces_inside(universal[0], penultimate_target[0])
        choices1 = subspaces_inside(universal[1], penultimate_target[1])
        local_count = len(choices0) * len(choices1)
        representative_penultimate_choices += local_count
        projected_penultimate_transformations += (
            local_count * len(parent.stabilizer)
        )
        penultimate_raw_count += parent.orbit_size * local_count
        for h0 in choices0:
            for h1 in choices1:
                child = (h0, h1)
                terminal_count, terminal_key = terminal_choice_data(
                    child,
                    penultimate_degree,
                    terminal_target,
                )
                terminal_universal_dimensions[terminal_key] += parent.orbit_size
                terminal_representative_universal_dimensions[terminal_key] += 1
                terminal_raw_count += parent.orbit_size * terminal_count
    elapsed = time.monotonic() - started
    penultimate = {
        "raw_flag_count": penultimate_raw_count,
        "flag_orbit_count": None,
        "count_method": (
            "exact orbit-weighted streaming subspace enumeration; "
            "penultimate representatives not retained"
        ),
        "representative_parent_count": len(flags),
        "representative_choice_pair_count": representative_penultimate_choices,
        "projected_full_stabilizer_transformations_upper_bound": (
            projected_penultimate_transformations
        ),
        "universal_dimension_counts_weighted_by_raw_parent_flags": dict(
            sorted(middle_universal_dimensions.items())
        ),
        "universal_dimension_counts_by_parent_orbit": dict(
            sorted(middle_orbit_universal_dimensions.items())
        ),
        "elapsed_seconds": elapsed,
    }
    terminal = {
        "raw_flag_count": terminal_raw_count,
        "flag_orbit_count": None,
        "count_method": (
            "exact Gaussian-incidence sum over streamed penultimate choices"
        ),
        "representative_penultimate_choice_count": (
            representative_penultimate_choices
        ),
        "universal_dimension_counts_weighted_by_raw_penultimate_flags": dict(
            sorted(terminal_universal_dimensions.items())
        ),
        "universal_dimension_counts_by_representative_penultimate_choice": dict(
            sorted(terminal_representative_universal_dimensions.items())
        ),
        "elapsed_seconds_including_penultimate_stream": elapsed,
    }
    return penultimate, terminal


def generator_bfs_verification(
    flags: Sequence[FlagOrbit],
    group: Sequence[GroupElement],
) -> dict[str, object]:
    """Traverse the classified terminal orbits with validated generators."""

    lookup = {
        (element.x_columns, element.y_columns): index
        for index, element in enumerate(group)
    }
    generator_indices = tuple(lookup[key] for key in generator_keys())
    started = time.monotonic()
    seen: set[Signature] = set()
    orbit_sizes = Counter()
    transformation_count = 0
    for flag in flags:
        seed = flag.signature
        orbit = {seed}
        queue = deque((seed,))
        while queue:
            current = queue.popleft()
            for index in generator_indices:
                transformed = transform_signature(current, group[index])
                transformation_count += 1
                if transformed not in orbit:
                    orbit.add(transformed)
                    queue.append(transformed)
        if len(orbit) != flag.orbit_size:
            raise RuntimeError("generator-BFS orbit disagrees with its stabilizer")
        if seen & orbit:
            raise RuntimeError("classified terminal representatives share an orbit")
        seen.update(orbit)
        orbit_sizes[len(orbit)] += 1
    elapsed = time.monotonic() - started
    if transformation_count != len(generator_indices) * len(seen):
        raise RuntimeError("unexpected generator transformation count")
    return {
        "method": "generator BFS from each stabilizer-chain representative",
        "generator_count": len(generator_indices),
        "full_flag_count": len(seen),
        "orbit_count": len(flags),
        "orbit_size_distribution": {
            str(size): count for size, count in sorted(orbit_sizes.items())
        },
        "transformation_count": transformation_count,
        "elapsed_seconds": elapsed,
        "transformations_per_second": (
            transformation_count / elapsed if elapsed else None
        ),
    }


def serialize_signature(signature: Signature) -> list[dict[str, list[int]]]:
    return [
        {"h0_basis": list(layer[0]), "h1_basis": list(layer[1])}
        for layer in signature
    ]


def profile_targets(record: dict) -> tuple[tuple[int, int], ...]:
    full = tuple(tuple(layer) for layer in record["layers"])
    last_nonzero = max(
        degree
        for degree, dimensions in enumerate(full, start=1)
        if any(dimensions)
    )
    return full[:last_nonzero]


def enumerate_profile(
    record: dict,
    group: Sequence[GroupElement],
    quadratic_cache: dict[tuple[int, int], tuple[FlagOrbit, ...]],
    *,
    classify_terminal: bool = False,
    include_representatives: bool = False,
) -> dict[str, object]:
    """Count one profile, optionally classifying its terminal flag layer."""

    started = time.monotonic()
    targets = profile_targets(record)
    quadratic_target = targets[1]
    quadratic_started = time.monotonic()
    if quadratic_target not in quadratic_cache:
        quadratic_cache[quadratic_target] = quadratic_flag_orbits(
            quadratic_target,
            group,
        )
    flags = quadratic_cache[quadratic_target]
    quadratic_elapsed = time.monotonic() - quadratic_started
    stages: dict[str, dict[str, object]] = {
        "1": {
            "raw_flag_count": 1,
            "flag_orbit_count": 1,
            "elapsed_seconds": 0.0,
        },
        "2": {
            "raw_flag_count": sum(flag.orbit_size for flag in flags),
            "flag_orbit_count": len(flags),
            "count_method": "exact GL(3,2) x GL(2,2) stabilizer-chain orbits",
            "elapsed_seconds": quadratic_elapsed,
        },
    }
    for degree in range(3, len(targets) + 1):
        target = targets[degree - 1]
        is_terminal = degree == len(targets)
        if not classify_terminal and degree == len(targets) - 1:
            penultimate, terminal = streaming_penultimate_and_terminal_counts(
                flags,
                target,
                targets[degree],
                degree,
            )
            stages[str(degree)] = penultimate
            stages[str(degree + 1)] = terminal
            flags = ()
            break
        if is_terminal and not classify_terminal:
            stage = terminal_layer_count(flags, target, degree)
            stages[str(degree)] = stage
            flags = ()
            break
        flags, stage = classify_layer_choices(
            flags,
            target,
            degree,
            group,
        )
        stage["count_method"] = (
            "exact stabilizer-chain orbit classification"
        )
        stages[str(degree)] = stage
        if not flags:
            break

    terminal = stages[str(len(targets))]
    answer: dict[str, object] = {
        "profile_index": record["profile_index"],
        "audit_category": record["first_structural_category"],
        "layers": record["layers"],
        "last_nonzero_degree": len(targets),
        "stages": stages,
        "realized_over_gf2": terminal["raw_flag_count"] > 0,
        "raw_homogeneous_flag_count": terminal["raw_flag_count"],
        "terminal_flag_orbit_count": terminal["flag_orbit_count"],
        "elapsed_seconds": time.monotonic() - started,
    }
    if classify_terminal and include_representatives:
        orbit_sizes = Counter(flag.orbit_size for flag in flags)
        answer.update(
            {
                "terminal_orbit_size_distribution": {
                    str(size): count for size, count in sorted(orbit_sizes.items())
                },
                "terminal_orbit_representatives": [
                    {
                        "signature": serialize_signature(flag.signature),
                        "stabilizer_order": len(flag.stabilizer),
                        "orbit_size": flag.orbit_size,
                    }
                    for flag in flags
                ],
                "generator_bfs_verification": generator_bfs_verification(
                    flags,
                    group,
                ),
            }
        )
    return answer


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--profiles", help="comma-separated profile indices")
    parser.add_argument(
        "--orbit-pilot",
        type=int,
        help="classify the terminal layer and retain its orbit representatives",
    )
    args = parser.parse_args()

    audit = json.loads(AUDIT.read_text(encoding="utf-8"))
    records = tuple(audit["profiles"]["3,2"])
    if len(records) != 9:
        raise RuntimeError("the audit does not contain nine direct-(3,2) profiles")
    selected = (
        {int(value) for value in args.profiles.split(",")}
        if args.profiles
        else {record["profile_index"] for record in records}
    )
    if args.orbit_pilot is not None:
        selected = {args.orbit_pilot}
    chosen = tuple(
        record for record in records if record["profile_index"] in selected
    )
    if {record["profile_index"] for record in chosen} != selected:
        raise ValueError("profile selection contains an unknown index")

    started = time.monotonic()
    group_started = time.monotonic()
    closure_order = validate_generators()
    validate_extension_shortcuts()
    group = group_elements()
    group_elapsed = time.monotonic() - group_started
    quadratic_cache: dict[tuple[int, int], tuple[FlagOrbit, ...]] = {}
    rows = []
    for record in chosen:
        print(
            f"direct-(3,2) profile {record['profile_index']}...",
            file=sys.stderr,
            flush=True,
        )
        rows.append(
            enumerate_profile(
                record,
                group,
                quadratic_cache,
                classify_terminal=args.orbit_pilot is not None,
                include_representatives=args.orbit_pilot is not None,
            )
        )
    print(
        json.dumps(
            {
                "field": "GF(2)",
                "direct_arrows": list(ARROWS),
                "source_profile_audit": str(AUDIT.relative_to(ROOT)),
                "canonical_profile_count": len(records),
                "selected_profile_indices": [
                    record["profile_index"] for record in chosen
                ],
                "group": {
                    "name": "GL(3,2) x GL(2,2)",
                    "order": len(group),
                    "generator_count": len(generator_keys()),
                    "generator_closure_order": closure_order,
                    "generator_matrices_by_columns": [
                        {"gl3": list(x_columns), "gl2": list(y_columns)}
                        for x_columns, y_columns in generator_keys()
                    ],
                    "construction_elapsed_seconds": group_elapsed,
                },
                "profiles": rows,
                "elapsed_seconds": time.monotonic() - started,
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
