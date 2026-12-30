"""Validated deterministic inputs for maintained Cartan benchmarks."""

from __future__ import annotations

import json
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Sequence

from lib.cartan_rank_two.flag_orbits import (
    GF2BipartiteFlagOrbit,
    GF2BipartiteGroupElement,
    GF2BipartiteSignature,
    gf2_generated_bipartite_group_elements,
    gf2_transform_bipartite_layer,
    gf2_transform_bipartite_signature,
)
from lib.cartan_rank_two.flags import (
    bipartite_words,
    deserialize_bipartite_signature,
    gf2_universal_bipartite_next,
)
from lib.cartan_rank_two.gf2 import (
    gf2_canonical_basis,
    gf2_invertible_column_matrices,
    gf2_standard_basis,
)

from .census import RankTwoProfile


@dataclass(frozen=True)
class SerializedHomogeneousOrbitStratum:
    """One exact selection cut from a durable homogeneous-orbit cover."""

    source: Path
    source_schema: str
    profile_id: str
    field: str
    arrows: tuple[int, int]
    layers: tuple[tuple[int, int], ...]
    full_group_order: int
    full_orbit_count: int
    source_raw_flag_count: int
    stabilizer_order: int | None
    source_orbit_indices: tuple[int, ...]
    orbits: tuple[GF2BipartiteFlagOrbit, ...]

    def summary_dict(self) -> dict[str, object]:
        return {
            "kind": (
                "serialized-homogeneous-orbit-cover"
                if self.stabilizer_order is None
                else "serialized-homogeneous-orbit-stratum"
            ),
            "source": str(self.source),
            "source_schema": self.source_schema,
            "profile": self.profile_id,
            "field": self.field,
            "arrows": list(self.arrows),
            "layers": [list(layer) for layer in self.layers],
            "full_group_order": self.full_group_order,
            "full_homogeneous_orbit_count": self.full_orbit_count,
            "source_raw_flag_count": self.source_raw_flag_count,
            "selection": {
                "stabilizer_order": self.stabilizer_order,
                "homogeneous_orbit_count": len(self.orbits),
                "source_orbit_indices": list(self.source_orbit_indices),
            },
            "selected_raw_flag_weight": sum(orbit.raw_weight for orbit in self.orbits),
            "cutoff_layer": [0, 0],
        }


@dataclass(frozen=True)
class SerializedHomogeneousPrefixStratum:
    """One exact viable-prefix stratum reconstructed from a terminal cover."""

    source: Path
    source_schema: str
    profile_id: str
    field: str
    arrows: tuple[int, int]
    layers: tuple[tuple[int, int], ...]
    prefix_degree: int
    full_group_order: int
    source_prefix_orbit_count: int
    source_prefix_raw_flag_count: int
    source_terminal_orbit_count: int
    source_terminal_raw_flag_count: int
    viable_prefix_orbit_count: int
    viable_prefix_raw_flag_weight: int
    positive_extension_count_distribution: tuple[tuple[int, int], ...]
    stabilizer_order: int | None
    viable_prefix_indices: tuple[int, ...]
    terminal_descendant_indices: tuple[tuple[int, ...], ...]
    terminal_descendant_raw_flag_weights: tuple[int, ...]
    raw_extension_counts: tuple[int, ...]
    terminal_descendant_stabilizer_order_distribution: tuple[tuple[int, int], ...]
    orbits: tuple[GF2BipartiteFlagOrbit, ...]

    def summary_dict(self) -> dict[str, object]:
        descendant_counts = tuple(
            len(indices) for indices in self.terminal_descendant_indices
        )
        extension_distribution = Counter(self.raw_extension_counts)
        multi_choice_counts = sorted(
            choice for choice in extension_distribution if choice > 1
        )
        one_choice_descendant_count = sum(
            len(indices)
            for indices, extension_count in zip(
                self.terminal_descendant_indices,
                self.raw_extension_counts,
                strict=True,
            )
            if extension_count == 1
        )
        return {
            "kind": "serialized-homogeneous-viable-prefix-stratum",
            "source": str(self.source),
            "source_schema": self.source_schema,
            "profile": self.profile_id,
            "field": self.field,
            "arrows": list(self.arrows),
            "layers": [list(layer) for layer in self.layers],
            "prefix_degree": self.prefix_degree,
            "full_group_order": self.full_group_order,
            "source_cover": {
                "prefix_orbit_count": self.source_prefix_orbit_count,
                "prefix_raw_flag_count": self.source_prefix_raw_flag_count,
                "terminal_orbit_count": self.source_terminal_orbit_count,
                "terminal_raw_flag_count": self.source_terminal_raw_flag_count,
                "viable_prefix_orbit_count": self.viable_prefix_orbit_count,
                "viable_prefix_raw_flag_weight": (self.viable_prefix_raw_flag_weight),
                "positive_extension_count_distribution": {
                    str(choice): count
                    for choice, count in (self.positive_extension_count_distribution)
                },
            },
            "selection": {
                "stabilizer_order": self.stabilizer_order,
                "viable_prefix_orbit_count": len(self.orbits),
                "viable_prefix_indices": list(self.viable_prefix_indices),
                "prefix_raw_flag_weight": sum(
                    orbit.raw_weight for orbit in self.orbits
                ),
                "terminal_descendant_orbit_count": sum(descendant_counts),
                "terminal_raw_flag_count_before_pruning": sum(
                    self.terminal_descendant_raw_flag_weights
                ),
                "terminal_descendant_count_distribution": {
                    str(count): multiplicity
                    for count, multiplicity in sorted(
                        Counter(descendant_counts).items()
                    )
                },
                "raw_extension_count_distribution": {
                    str(count): multiplicity
                    for count, multiplicity in sorted(extension_distribution.items())
                },
                "terminal_descendant_stabilizer_order_distribution": {
                    str(order): count
                    for order, count in (
                        self.terminal_descendant_stabilizer_order_distribution
                    )
                },
                "single_raw_extension_prefix_count": extension_distribution[1],
                "single_raw_extension_terminal_descendant_count": (
                    one_choice_descendant_count
                ),
                "multiple_raw_extension_prefix_count": sum(
                    extension_distribution[choice] for choice in multi_choice_counts
                ),
                "multiple_raw_extension_counts": multi_choice_counts,
            },
        }


@dataclass(frozen=True)
class _CheckedTerminalOrbit:
    source_index: int
    signature: GF2BipartiteSignature
    raw_weight: int
    stabilizer_order: int


@dataclass(frozen=True)
class _ReconstructedPrefix:
    viable_prefix_index: int
    orbit: GF2BipartiteFlagOrbit
    terminal_descendant_indices: tuple[int, ...]
    terminal_raw_flag_weight: int
    raw_extension_count: int
    terminal_stabilizer_distribution: tuple[tuple[int, int], ...]


def _compact_generators(
    subgroup: Sequence[GF2BipartiteGroupElement],
    arrows: tuple[int, int],
) -> tuple[GF2BipartiteGroupElement, ...]:
    """Choose deterministic generators and certify the indexed subgroup."""

    subgroup = tuple(subgroup)
    subgroup_set = frozenset(subgroup)
    selected: list[GF2BipartiteGroupElement] = []
    generated = gf2_generated_bipartite_group_elements(selected, arrows)
    for element in subgroup:
        if element in generated:
            continue
        selected.append(element)
        generated = gf2_generated_bipartite_group_elements(selected, arrows)
        if generated == subgroup_set:
            break
        if not generated <= subgroup_set:
            raise ValueError("serialized stabilizer indices do not describe a subgroup")
    if generated != subgroup_set:
        raise ValueError(
            "serialized stabilizer indices do not regenerate their subgroup"
        )
    return tuple(selected)


def _fixes_bipartite_signature(
    signature: GF2BipartiteSignature,
    element: GF2BipartiteGroupElement,
) -> bool:
    """Test flag stabilization degree by degree with early rejection."""

    return all(
        degree == 1
        or layer == ((), ())
        or gf2_transform_bipartite_layer(
            layer,
            element,
            degree,
        )
        == layer
        for degree, layer in enumerate(signature, start=1)
    )


def _checked_positive_integer(value: object, *, label: str) -> int:
    if not isinstance(value, int) or isinstance(value, bool) or value < 1:
        raise ValueError(f"{label} must be a positive integer")
    return value


def _checked_nonnegative_integer(value: object, *, label: str) -> int:
    if not isinstance(value, int) or isinstance(value, bool) or value < 0:
        raise ValueError(f"{label} must be a nonnegative integer")
    return value


def _checked_count_distribution(
    value: object,
    *,
    label: str,
) -> dict[int, int]:
    if not isinstance(value, dict) or not value:
        raise ValueError(f"{label} is malformed")
    checked: dict[int, int] = {}
    for serialized_key, serialized_count in value.items():
        try:
            key = int(serialized_key)
        except (TypeError, ValueError) as error:
            raise ValueError(f"{label} has a malformed key") from error
        if str(key) != serialized_key or key < 0:
            raise ValueError(f"{label} has a malformed key")
        count = _checked_positive_integer(
            serialized_count,
            label=f"{label} count",
        )
        checked[key] = count
    return checked


def _checked_top_level(
    payload: object,
    *,
    profile: RankTwoProfile,
    expected_schema: str,
) -> tuple[dict[str, object], list[object], int, int]:
    if not isinstance(payload, dict):
        raise ValueError("serialized homogeneous cover must be an object")
    if payload.get("schema") != expected_schema:
        raise ValueError("serialized homogeneous-cover schema changed")
    if payload.get("status") != "verified-computationally":
        raise ValueError("serialized homogeneous cover is not verified")
    if payload.get("field") != "GF(2)":
        raise ValueError("serialized homogeneous cover is not over GF(2)")
    if payload.get("arrow_counts") != list(profile.arrows):
        raise ValueError("serialized homogeneous-cover arrows changed")
    if payload.get("target_layers") != [list(layer) for layer in profile.layers]:
        raise ValueError("serialized homogeneous-cover layers changed")
    group = payload.get("group")
    if not isinstance(group, dict):
        raise ValueError("serialized homogeneous-cover group is malformed")
    group_order = _checked_positive_integer(
        group.get("order"),
        label="homogeneous arrow-change group order",
    )
    rows = payload.get("terminal_representatives")
    if not isinstance(rows, list) or not rows:
        raise ValueError("serialized homogeneous cover has no representatives")
    full_orbit_count = _checked_positive_integer(
        payload.get("terminal_homogeneous_orbit_count"),
        label="terminal homogeneous-orbit count",
    )
    if len(rows) != full_orbit_count:
        raise ValueError("serialized homogeneous-orbit count changed")
    if [
        row.get("homogeneous_orbit") if isinstance(row, dict) else None for row in rows
    ] != list(range(1, full_orbit_count + 1)):
        raise ValueError("serialized homogeneous-orbit indices are not contiguous")
    raw_flag_count = _checked_positive_integer(
        payload.get("terminal_raw_flag_count"),
        label="terminal raw-flag count",
    )
    return payload, rows, group_order, raw_flag_count


def _checked_source_signature(
    serialized: object,
    *,
    profile: RankTwoProfile,
) -> GF2BipartiteSignature:
    signature = deserialize_bipartite_signature(serialized)
    if len(signature) != len(profile.layers):
        raise ValueError("serialized homogeneous signature has wrong depth")
    for degree, (layer, dimensions) in enumerate(
        zip(signature, profile.layers, strict=True),
        start=1,
    ):
        for start in (0, 1):
            basis = layer[start]
            if degree > 1 and gf2_canonical_basis(basis) != basis:
                raise ValueError(
                    "serialized homogeneous signature basis is not canonical"
                )
            if len(basis) != dimensions[start]:
                raise ValueError("serialized homogeneous signature dimensions changed")
            ambient_dimension = len(bipartite_words(profile.arrows, start, degree))
            if any(vector >= 1 << ambient_dimension for vector in basis):
                raise ValueError(
                    "serialized homogeneous signature leaves its path space"
                )
        if degree == 1:
            if any(
                layer[start] != gf2_standard_basis(profile.arrows[start])
                for start in (0, 1)
            ):
                raise ValueError(
                    "serialized homogeneous signature has wrong arrow layer"
                )
            continue
        universal = gf2_universal_bipartite_next(
            signature[degree - 2],
            profile.arrows,
            degree - 1,
        )
        if any(
            gf2_canonical_basis((*universal[start], *layer[start]))
            != gf2_canonical_basis(universal[start])
            for start in (0, 1)
        ):
            raise ValueError("serialized homogeneous signature violates ideal closure")
    return signature


def _checked_signature(
    serialized: object,
    *,
    profile: RankTwoProfile,
) -> GF2BipartiteSignature:
    signature = _checked_source_signature(serialized, profile=profile)
    return (*signature, ((), ()))


def _checked_full_group(
    *,
    profile: RankTwoProfile,
    group_order: int,
) -> tuple[GF2BipartiteGroupElement, ...]:
    full_group = tuple(
        (g0, g1)
        for g0 in gf2_invertible_column_matrices(profile.arrows[0])
        for g1 in gf2_invertible_column_matrices(profile.arrows[1])
    )
    if len(full_group) != group_order:
        raise ValueError("serialized homogeneous group order changed")
    return full_group


def _checked_terminal_orbit(
    row: object,
    *,
    profile: RankTwoProfile,
    full_group: Sequence[GF2BipartiteGroupElement],
    group_order: int,
    generator_cache: dict[
        tuple[int, ...],
        tuple[GF2BipartiteGroupElement, ...],
    ],
) -> _CheckedTerminalOrbit:
    if not isinstance(row, dict):
        raise ValueError("serialized homogeneous-orbit row is malformed")
    source_index = _checked_positive_integer(
        row.get("homogeneous_orbit"),
        label="homogeneous-orbit index",
    )
    signature = _checked_source_signature(
        row.get("signature"),
        profile=profile,
    )
    stabilizer_order = _checked_positive_integer(
        row.get("stabilizer_order"),
        label="homogeneous stabilizer order",
    )
    indices = row.get("stabilizer_group_indices")
    if (
        not isinstance(indices, list)
        or len(indices) != stabilizer_order
        or any(
            not isinstance(index, int)
            or isinstance(index, bool)
            or not 0 <= index < group_order
            for index in indices
        )
        or len(set(indices)) != len(indices)
    ):
        raise ValueError("serialized stabilizer indices are malformed")
    index_key = tuple(indices)
    generators = generator_cache.get(index_key)
    if generators is None:
        subgroup = tuple(full_group[index] for index in indices)
        generators = _compact_generators(subgroup, profile.arrows)
        generator_cache[index_key] = generators
    if any(
        gf2_transform_bipartite_signature(signature, generator) != signature
        for generator in generators
    ):
        raise ValueError("serialized stabilizer generator does not fix its signature")
    raw_weight = _checked_positive_integer(
        row.get("homogeneous_orbit_size"),
        label="homogeneous-orbit size",
    )
    if raw_weight * stabilizer_order != group_order:
        raise ValueError("serialized orbit-stabilizer identity failed")
    return _CheckedTerminalOrbit(
        source_index=source_index,
        signature=signature,
        raw_weight=raw_weight,
        stabilizer_order=stabilizer_order,
    )


def _checked_one_step_stage_metadata(
    payload: dict[str, object],
    *,
    profile: RankTwoProfile,
    prefix_degree: int,
    terminal_orbit_count: int,
    terminal_raw_flag_count: int,
) -> tuple[
    int,
    int,
    tuple[tuple[int, int], ...],
    tuple[tuple[int, int], ...],
]:
    if prefix_degree != len(profile.layers) - 1:
        raise ValueError("viable-prefix reconstruction requires the penultimate degree")
    stages = payload.get("stages")
    if not isinstance(stages, list):
        raise ValueError("serialized homogeneous-cover stages are malformed")
    by_degree: dict[int, dict[str, object]] = {}
    for stage in stages:
        if not isinstance(stage, dict):
            raise ValueError("serialized homogeneous-cover stage is malformed")
        degree = _checked_positive_integer(
            stage.get("degree"),
            label="homogeneous-cover stage degree",
        )
        if degree in by_degree:
            raise ValueError("serialized homogeneous-cover stage degree is duplicated")
        by_degree[degree] = stage
    expected_degrees = set(range(2, len(profile.layers) + 1))
    if set(by_degree) != expected_degrees:
        raise ValueError("serialized homogeneous-cover stages changed")
    for degree, stage in by_degree.items():
        if stage.get("target_dimensions") != list(profile.layers[degree - 1]):
            raise ValueError("serialized homogeneous-cover stage dimensions changed")

    prefix_stage = by_degree[prefix_degree]
    terminal_stage = by_degree[prefix_degree + 1]
    prefix_orbit_count = _checked_positive_integer(
        prefix_stage.get("flag_orbit_count"),
        label="prefix-stage orbit count",
    )
    prefix_raw_flag_count = _checked_positive_integer(
        prefix_stage.get("raw_flag_count"),
        label="prefix-stage raw-flag count",
    )
    if (
        terminal_stage.get("flag_orbit_count") != terminal_orbit_count
        or terminal_stage.get("raw_flag_count") != terminal_raw_flag_count
    ):
        raise ValueError("serialized terminal-stage totals changed")
    if terminal_stage.get("representative_parent_orbits") != prefix_orbit_count:
        raise ValueError("serialized terminal stage does not cover every prefix orbit")
    choice_distribution = _checked_count_distribution(
        terminal_stage.get("local_choice_count_distribution"),
        label="terminal-stage local-choice distribution",
    )
    if sum(choice_distribution.values()) != prefix_orbit_count:
        raise ValueError("serialized terminal-stage parent distribution is incomplete")
    representative_choice_count = _checked_nonnegative_integer(
        terminal_stage.get("representative_choice_count"),
        label="terminal-stage representative-choice count",
    )
    if representative_choice_count != sum(
        choice * count for choice, count in choice_distribution.items()
    ):
        raise ValueError("serialized terminal-stage representative choices changed")
    terminal_stabilizer_distribution = _checked_count_distribution(
        terminal_stage.get("stabilizer_size_distribution"),
        label="terminal-stage stabilizer-size distribution",
    )
    if sum(terminal_stabilizer_distribution.values()) != terminal_orbit_count:
        raise ValueError(
            "serialized terminal-stage stabilizer distribution is incomplete"
        )
    return (
        prefix_orbit_count,
        prefix_raw_flag_count,
        tuple(
            sorted(
                (choice, count)
                for choice, count in choice_distribution.items()
                if choice > 0
            )
        ),
        tuple(sorted(terminal_stabilizer_distribution.items())),
    )


def load_serialized_homogeneous_orbit_stratum(
    source: Path,
    *,
    profile: RankTwoProfile,
    expected_schema: str,
    stabilizer_order: int,
    expected_full_orbits: int | None = None,
    expected_selected_orbits: int | None = None,
) -> SerializedHomogeneousOrbitStratum:
    """Load and certify a stabilizer-order stratum from an exact cover."""

    stabilizer_order = _checked_positive_integer(
        stabilizer_order,
        label="selected stabilizer order",
    )
    try:
        payload = json.loads(source.read_text())
    except (OSError, json.JSONDecodeError) as error:
        raise ValueError(
            f"cannot read serialized homogeneous cover {source}"
        ) from error
    payload, rows, group_order, raw_flag_count = _checked_top_level(
        payload,
        profile=profile,
        expected_schema=expected_schema,
    )
    if expected_full_orbits is not None and len(rows) != expected_full_orbits:
        raise ValueError("serialized full homogeneous-orbit count changed")

    full_group = tuple(
        (g0, g1)
        for g0 in gf2_invertible_column_matrices(profile.arrows[0])
        for g1 in gf2_invertible_column_matrices(profile.arrows[1])
    )
    if len(full_group) != group_order:
        raise ValueError("serialized homogeneous group order changed")

    selected_orbits = []
    source_indices = []
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError("serialized homogeneous-orbit row is malformed")
        if row.get("stabilizer_order") != stabilizer_order:
            continue
        source_index = _checked_positive_integer(
            row.get("homogeneous_orbit"),
            label="homogeneous-orbit index",
        )
        signature = _checked_signature(
            row.get("signature"),
            profile=profile,
        )
        indices = row.get("stabilizer_group_indices")
        if (
            not isinstance(indices, list)
            or len(indices) != stabilizer_order
            or any(
                not isinstance(index, int)
                or isinstance(index, bool)
                or not 0 <= index < group_order
                for index in indices
            )
            or len(set(indices)) != len(indices)
        ):
            raise ValueError("serialized stabilizer indices are malformed")
        subgroup = tuple(full_group[index] for index in indices)
        generators = _compact_generators(subgroup, profile.arrows)
        if any(
            gf2_transform_bipartite_signature(signature, generator) != signature
            for generator in generators
        ):
            raise ValueError(
                "serialized stabilizer generator does not fix its signature"
            )
        raw_weight = _checked_positive_integer(
            row.get("homogeneous_orbit_size"),
            label="homogeneous-orbit size",
        )
        if raw_weight * stabilizer_order != group_order:
            raise ValueError("serialized orbit-stabilizer identity failed")
        source_indices.append(source_index)
        selected_orbits.append(
            GF2BipartiteFlagOrbit(
                signature=signature,
                raw_weight=raw_weight,
                stabilizer_order=stabilizer_order,
                stabilizer_generators=generators,
            )
        )

    if (
        expected_selected_orbits is not None
        and len(selected_orbits) != expected_selected_orbits
    ):
        raise ValueError("serialized selected homogeneous-orbit count changed")
    if not selected_orbits:
        raise ValueError("serialized homogeneous stratum is empty")
    return SerializedHomogeneousOrbitStratum(
        source=source,
        source_schema=expected_schema,
        profile_id=profile.id,
        field="GF(2)",
        arrows=profile.arrows,
        layers=profile.layers,
        full_group_order=group_order,
        full_orbit_count=len(rows),
        source_raw_flag_count=raw_flag_count,
        stabilizer_order=stabilizer_order,
        source_orbit_indices=tuple(source_indices),
        orbits=tuple(selected_orbits),
    )


def load_serialized_legacy_homogeneous_orbit_cover(
    source: Path,
    *,
    profile: RankTwoProfile,
    expected_schema: str,
    expected_full_orbits: int | None = None,
    expected_raw_flag_count: int | None = None,
) -> SerializedHomogeneousOrbitStratum:
    """Load a complete older cover and reconstruct every exact stabilizer."""

    try:
        payload = json.loads(source.read_text())
    except (OSError, json.JSONDecodeError) as error:
        raise ValueError(
            f"cannot read serialized homogeneous cover {source}"
        ) from error
    if not isinstance(payload, dict):
        raise ValueError("serialized homogeneous cover must be an object")
    if payload.get("schema") != expected_schema:
        raise ValueError("serialized homogeneous-cover schema changed")
    if payload.get("status") != "verified-computationally":
        raise ValueError("serialized homogeneous cover is not verified")
    if payload.get("field") != "GF(2)":
        raise ValueError("serialized homogeneous cover is not over GF(2)")
    if payload.get("arrow_counts") != list(profile.arrows):
        raise ValueError("serialized homogeneous-cover arrows changed")
    if payload.get("target_layers") != [
        list(layer) for layer in profile.layers
    ]:
        raise ValueError("serialized homogeneous-cover layers changed")
    if payload.get("through_degree") != len(profile.layers):
        raise ValueError("serialized homogeneous-cover depth changed")
    group = payload.get("group")
    if not isinstance(group, dict):
        raise ValueError("serialized homogeneous-cover group is malformed")
    group_order = _checked_positive_integer(
        group.get("order"),
        label="homogeneous arrow-change group order",
    )
    rows = payload.get("terminal_representatives")
    if not isinstance(rows, list) or not rows:
        raise ValueError("serialized homogeneous cover has no representatives")
    full_orbit_count = _checked_positive_integer(
        payload.get("terminal_orbit_count"),
        label="terminal homogeneous-orbit count",
    )
    if len(rows) != full_orbit_count:
        raise ValueError("serialized homogeneous-orbit count changed")
    if (
        expected_full_orbits is not None
        and full_orbit_count != expected_full_orbits
    ):
        raise ValueError("serialized full homogeneous-orbit count changed")
    raw_flag_count = _checked_positive_integer(
        payload.get("terminal_raw_flag_count"),
        label="terminal raw-flag count",
    )
    if (
        expected_raw_flag_count is not None
        and raw_flag_count != expected_raw_flag_count
    ):
        raise ValueError("serialized homogeneous raw-flag count changed")
    stages = payload.get("stages")
    if not isinstance(stages, list) or not stages:
        raise ValueError("serialized homogeneous-cover stages are malformed")
    terminal_stage = stages[-1]
    if (
        not isinstance(terminal_stage, dict)
        or terminal_stage.get("degree") != len(profile.layers)
        or terminal_stage.get("target_dimensions")
        != list(profile.layers[-1])
        or terminal_stage.get("flag_orbit_count") != full_orbit_count
        or terminal_stage.get("raw_flag_count") != raw_flag_count
    ):
        raise ValueError("serialized terminal-stage totals changed")
    stabilizer_distribution = _checked_count_distribution(
        terminal_stage.get("stabilizer_size_distribution"),
        label="terminal-stage stabilizer-size distribution",
    )
    if sum(stabilizer_distribution.values()) != full_orbit_count:
        raise ValueError(
            "serialized terminal-stage stabilizer distribution is incomplete"
        )

    full_group = _checked_full_group(
        profile=profile,
        group_order=group_order,
    )
    generator_cache: dict[
        tuple[int, ...],
        tuple[GF2BipartiteGroupElement, ...],
    ] = {}
    source_indices = []
    selected_orbits = []
    for source_index, row in enumerate(rows, start=1):
        if not isinstance(row, dict):
            raise ValueError(
                "serialized homogeneous-orbit row is malformed"
            )
        signature = _checked_signature(
            row.get("signature"),
            profile=profile,
        )
        stabilizer_order = _checked_positive_integer(
            row.get("stabilizer_order"),
            label="homogeneous stabilizer order",
        )
        stabilizer_indices = tuple(
            index
            for index, element in enumerate(full_group)
            if _fixes_bipartite_signature(
                signature,
                element,
            )
        )
        if len(stabilizer_indices) != stabilizer_order:
            raise ValueError(
                "reconstructed homogeneous stabilizer order changed"
            )
        generators = generator_cache.get(stabilizer_indices)
        if generators is None:
            subgroup = tuple(
                full_group[index] for index in stabilizer_indices
            )
            generators = _compact_generators(subgroup, profile.arrows)
            generator_cache[stabilizer_indices] = generators
        raw_weight = _checked_positive_integer(
            row.get("orbit_size"),
            label="homogeneous-orbit size",
        )
        if raw_weight * stabilizer_order != group_order:
            raise ValueError(
                "serialized orbit-stabilizer identity failed"
            )
        source_indices.append(source_index)
        selected_orbits.append(
            GF2BipartiteFlagOrbit(
                signature=signature,
                raw_weight=raw_weight,
                stabilizer_order=stabilizer_order,
                stabilizer_generators=generators,
            )
        )
    if sum(orbit.raw_weight for orbit in selected_orbits) != raw_flag_count:
        raise ValueError("serialized homogeneous raw-flag total changed")
    if Counter(
        orbit.stabilizer_order for orbit in selected_orbits
    ) != stabilizer_distribution:
        raise ValueError(
            "reconstructed homogeneous stabilizer distribution changed"
        )
    return SerializedHomogeneousOrbitStratum(
        source=source,
        source_schema=expected_schema,
        profile_id=profile.id,
        field="GF(2)",
        arrows=profile.arrows,
        layers=profile.layers,
        full_group_order=group_order,
        full_orbit_count=full_orbit_count,
        source_raw_flag_count=raw_flag_count,
        stabilizer_order=None,
        source_orbit_indices=tuple(source_indices),
        orbits=tuple(selected_orbits),
    )


def load_serialized_homogeneous_prefix_stratum(
    source: Path,
    *,
    profile: RankTwoProfile,
    expected_schema: str,
    prefix_degree: int,
    stabilizer_order: int | None,
    expected_full_orbits: int | None = None,
    expected_prefix_orbits: int | None = None,
    expected_viable_prefix_orbits: int | None = None,
    expected_selected_prefixes: int | None = None,
    expected_terminal_descendants: int | None = None,
    expected_selected_terminal_raw_flag_count: int | None = None,
) -> SerializedHomogeneousPrefixStratum:
    """Reconstruct and certify an extendable penultimate-prefix stratum."""

    prefix_degree = _checked_positive_integer(
        prefix_degree,
        label="selected prefix degree",
    )
    if stabilizer_order is not None:
        stabilizer_order = _checked_positive_integer(
            stabilizer_order,
            label="selected prefix stabilizer order",
        )
    try:
        payload = json.loads(source.read_text())
    except (OSError, json.JSONDecodeError) as error:
        raise ValueError(
            f"cannot read serialized homogeneous cover {source}"
        ) from error
    payload, rows, group_order, terminal_raw_flag_count = _checked_top_level(
        payload,
        profile=profile,
        expected_schema=expected_schema,
    )
    if expected_full_orbits is not None and len(rows) != expected_full_orbits:
        raise ValueError("serialized full homogeneous-orbit count changed")
    (
        prefix_orbit_count,
        prefix_raw_flag_count,
        positive_extension_distribution,
        terminal_stabilizer_distribution,
    ) = _checked_one_step_stage_metadata(
        payload,
        profile=profile,
        prefix_degree=prefix_degree,
        terminal_orbit_count=len(rows),
        terminal_raw_flag_count=terminal_raw_flag_count,
    )
    if (
        expected_prefix_orbits is not None
        and prefix_orbit_count != expected_prefix_orbits
    ):
        raise ValueError("serialized prefix-stage orbit count changed")

    full_group = _checked_full_group(
        profile=profile,
        group_order=group_order,
    )
    generator_cache: dict[
        tuple[int, ...],
        tuple[GF2BipartiteGroupElement, ...],
    ] = {}
    checked_rows = tuple(
        _checked_terminal_orbit(
            row,
            profile=profile,
            full_group=full_group,
            group_order=group_order,
            generator_cache=generator_cache,
        )
        for row in rows
    )
    if len({row.signature for row in checked_rows}) != len(checked_rows):
        raise ValueError("serialized terminal representatives contain duplicates")
    if sum(row.raw_weight for row in checked_rows) != terminal_raw_flag_count:
        raise ValueError("serialized terminal raw-flag total changed")
    if (
        tuple(sorted(Counter(row.stabilizer_order for row in checked_rows).items()))
        != terminal_stabilizer_distribution
    ):
        raise ValueError("serialized terminal stabilizer distribution changed")

    descendants: dict[
        GF2BipartiteSignature,
        list[_CheckedTerminalOrbit],
    ] = defaultdict(list)
    for row in checked_rows:
        prefix = row.signature[:prefix_degree]
        descendants[prefix].append(row)
    literal_prefixes = tuple(sorted(descendants))
    literal_prefix_set = frozenset(literal_prefixes)
    expected_viable_count = sum(count for _, count in positive_extension_distribution)
    if len(literal_prefixes) != expected_viable_count:
        raise ValueError("serialized viable-prefix count disagrees with stage metadata")
    if (
        expected_viable_prefix_orbits is not None
        and len(literal_prefixes) != expected_viable_prefix_orbits
    ):
        raise ValueError("serialized viable-prefix orbit count changed")

    reconstructed = []
    for viable_prefix_index, prefix in enumerate(literal_prefixes, start=1):
        orbit_images = set()
        full_stabilizer = []
        for element in full_group:
            transformed = gf2_transform_bipartite_signature(prefix, element)
            orbit_images.add(transformed)
            if transformed == prefix:
                full_stabilizer.append(element)
        if len(orbit_images) * len(full_stabilizer) != group_order:
            raise ValueError("reconstructed prefix orbit-stabilizer identity failed")
        represented_images = literal_prefix_set.intersection(orbit_images)
        if represented_images != {prefix}:
            raise ValueError("serialized viable prefixes duplicate a full group orbit")
        generators = _compact_generators(
            full_stabilizer,
            profile.arrows,
        )
        if any(
            gf2_transform_bipartite_signature(prefix, generator) != prefix
            for generator in generators
        ):
            raise ValueError("reconstructed prefix stabilizer does not fix its prefix")
        prefix_raw_weight = len(orbit_images)
        prefix_descendants = tuple(descendants[prefix])
        descendant_raw_flag_weight = sum(row.raw_weight for row in prefix_descendants)
        if descendant_raw_flag_weight % prefix_raw_weight:
            raise ValueError("terminal descendants do not form whole raw prefix fibers")
        reconstructed.append(
            _ReconstructedPrefix(
                viable_prefix_index=viable_prefix_index,
                orbit=GF2BipartiteFlagOrbit(
                    signature=prefix,
                    raw_weight=prefix_raw_weight,
                    stabilizer_order=len(full_stabilizer),
                    stabilizer_generators=generators,
                ),
                terminal_descendant_indices=tuple(
                    row.source_index for row in prefix_descendants
                ),
                terminal_raw_flag_weight=descendant_raw_flag_weight,
                raw_extension_count=(descendant_raw_flag_weight // prefix_raw_weight),
                terminal_stabilizer_distribution=tuple(
                    sorted(
                        Counter(
                            row.stabilizer_order for row in prefix_descendants
                        ).items()
                    )
                ),
            )
        )

    reconstructed_extension_distribution = tuple(
        sorted(Counter(row.raw_extension_count for row in reconstructed).items())
    )
    if reconstructed_extension_distribution != positive_extension_distribution:
        raise ValueError("reconstructed prefix extensions disagree with stage metadata")
    all_descendant_indices = tuple(
        index for row in reconstructed for index in row.terminal_descendant_indices
    )
    if sorted(all_descendant_indices) != list(range(1, len(rows) + 1)):
        raise ValueError("viable prefixes do not partition the terminal descendants")
    if (
        sum(row.terminal_raw_flag_weight for row in reconstructed)
        != terminal_raw_flag_count
    ):
        raise ValueError(
            "viable-prefix descendants do not cover all terminal raw flags"
        )

    selected = (
        tuple(reconstructed)
        if stabilizer_order is None
        else tuple(
            row
            for row in reconstructed
            if row.orbit.stabilizer_order == stabilizer_order
        )
    )
    if (
        expected_selected_prefixes is not None
        and len(selected) != expected_selected_prefixes
    ):
        raise ValueError("serialized selected viable-prefix count changed")
    if not selected:
        raise ValueError("serialized viable-prefix stratum is empty")
    selected_descendant_count = sum(
        len(row.terminal_descendant_indices) for row in selected
    )
    if (
        expected_terminal_descendants is not None
        and selected_descendant_count != expected_terminal_descendants
    ):
        raise ValueError("serialized selected terminal-descendant count changed")
    selected_terminal_raw_flag_count = sum(
        row.terminal_raw_flag_weight for row in selected
    )
    if (
        expected_selected_terminal_raw_flag_count is not None
        and selected_terminal_raw_flag_count
        != expected_selected_terminal_raw_flag_count
    ):
        raise ValueError("serialized selected terminal raw-flag count changed")
    selected_terminal_stabilizers = Counter()
    for row in selected:
        selected_terminal_stabilizers.update(dict(row.terminal_stabilizer_distribution))

    return SerializedHomogeneousPrefixStratum(
        source=source,
        source_schema=expected_schema,
        profile_id=profile.id,
        field="GF(2)",
        arrows=profile.arrows,
        layers=profile.layers,
        prefix_degree=prefix_degree,
        full_group_order=group_order,
        source_prefix_orbit_count=prefix_orbit_count,
        source_prefix_raw_flag_count=prefix_raw_flag_count,
        source_terminal_orbit_count=len(rows),
        source_terminal_raw_flag_count=terminal_raw_flag_count,
        viable_prefix_orbit_count=len(reconstructed),
        viable_prefix_raw_flag_weight=sum(
            row.orbit.raw_weight for row in reconstructed
        ),
        positive_extension_count_distribution=(positive_extension_distribution),
        stabilizer_order=stabilizer_order,
        viable_prefix_indices=tuple(row.viable_prefix_index for row in selected),
        terminal_descendant_indices=tuple(
            row.terminal_descendant_indices for row in selected
        ),
        terminal_descendant_raw_flag_weights=tuple(
            row.terminal_raw_flag_weight for row in selected
        ),
        raw_extension_counts=tuple(row.raw_extension_count for row in selected),
        terminal_descendant_stabilizer_order_distribution=tuple(
            sorted(selected_terminal_stabilizers.items())
        ),
        orbits=tuple(row.orbit for row in selected),
    )
