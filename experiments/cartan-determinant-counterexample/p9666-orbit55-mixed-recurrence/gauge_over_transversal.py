#!/usr/bin/env python3
"""Construct the exact eight-cell filtered-action cover of P9666 orbit 55."""

from __future__ import annotations

from collections import Counter
import json
from pathlib import Path
import time

from lib.cartan_rank_two.filtered_tail_action import (
    filtered_ideal_action_components,
    filtered_ideal_class_space,
    filtered_ideal_permutation,
    gf2_filtered_arrow_action_generators,
)
from lib.cartan_rank_two.filtered_tail_charts import (
    GF2FlatTailChartInverse,
)
from lib.cartan_rank_two.filtered_tail_rank import (
    _binary_linear_combination,
    _reduced_binary_span,
)
from lib.cartan_rank_two.flag_orbits import GF2BipartiteFlagOrbit

from fixture import (
    ARROWS,
    MINIMAL_RELATION_LAYERS,
    RAW_WEIGHT,
    SIGNATURE,
    STABILIZER_GENERATORS,
    STABILIZER_ORDER,
    slots,
)


ROOT = Path(__file__).resolve().parents[3]
OUTPUT_DIR = (
    ROOT
    / "data/cartan-determinant-counterexample/p9666-orbit55-mixed-recurrence"
)
DEGREE7 = OUTPUT_DIR / "degree7_flat_chart.json"
FLATNESS = OUTPUT_DIR / "degree89_flatness.json"
OUTPUT = OUTPUT_DIR / "gauge_over_transversal.json"


def _root(parents: list[int], state: int) -> int:
    while parents[state] != state:
        parents[state] = parents[parents[state]]
        state = parents[state]
    return state


def _components(action_rows, state_count: int):
    parents = list(range(state_count))
    sizes = [1] * state_count

    def union(left: int, right: int) -> None:
        left_root = _root(parents, left)
        right_root = _root(parents, right)
        if left_root == right_root:
            return
        if sizes[left_root] < sizes[right_root]:
            left_root, right_root = right_root, left_root
        parents[right_root] = left_root
        sizes[left_root] += sizes[right_root]

    for row in action_rows:
        active_map = row["active_map"]
        offsets = row["fiber_offsets"]
        columns = tuple(row["fiber_linear_columns"])
        for state in range(state_count):
            graph_state = state & 255
            inactive_state = state >> 8
            target_inactive = (
                int(offsets[graph_state])
                ^ _binary_linear_combination(columns, inactive_state)
            )
            target = int(active_map[graph_state]) | (target_inactive << 8)
            union(state, target)
    components: dict[int, list[int]] = {}
    for state in range(state_count):
        components.setdefault(_root(parents, state), []).append(state)
    return tuple(sorted(tuple(component) for component in components.values()))


def _module_arrow_values(generator) -> tuple[tuple[int, ...], ...]:
    def word_value(start: int, word: tuple[int, ...]) -> int:
        if len(word) != 1:
            return 0
        return int(start == 0 and word[0] == 0)

    return tuple(
        tuple(
            sum(word_value(start, word) for word in image) % 2
            for image in generator.arrow_images[start]
        )
        for start in (0, 1)
    )


def main() -> None:
    started = time.perf_counter()
    degree7 = json.loads(DEGREE7.read_text())
    flatness = json.loads(FLATNESS.read_text())
    if any(
        core["flat_full_parameter_count"] != 1 << 22
        for core in flatness["cores"]
    ):
        raise RuntimeError("the degree-eight/nine flat locus changed")

    orbit = GF2BipartiteFlagOrbit(
        signature=SIGNATURE,
        raw_weight=RAW_WEIGHT,
        stabilizer_order=STABILIZER_ORDER,
        stabilizer_generators=STABILIZER_GENERATORS,
    )
    all_generators = gf2_filtered_arrow_action_generators(
        orbit,
        ARROWS,
        max_degree=9,
    )
    lower_generators = tuple(
        generator
        for generator in all_generators
        if generator.degree is None or generator.degree < 7
    )
    degree7_generators = tuple(
        generator for generator in all_generators if generator.degree == 7
    )
    if (len(all_generators), len(lower_generators), len(degree7_generators)) != (
        36,
        28,
        8,
    ):
        raise RuntimeError("the filtered-action generator counts changed")
    expected_module_values = ((1, 0), (0, 0, 0, 0))
    preserved = []
    for generator in all_generators:
        if _module_arrow_values(generator) != expected_module_values:
            raise RuntimeError(f"{generator.name} moves the coordinate module")
        preserved.append(generator.name)

    inverse = GF2FlatTailChartInverse(
        arrows=ARROWS,
        minimal=MINIMAL_RELATION_LAYERS,
        slots=slots(),
        max_degree=7,
        expected_quotient_dimension=35,
        active_tail_basis=degree7["active_tail_basis"],
        inactive_tail_basis=degree7["inactive_tail_basis"],
        flat_active_states=degree7["flat_active_states"],
        graph_input_coordinates=degree7["flat_active_graph_chart"][
            "parameter_coordinates"
        ],
    )
    action_rows = []
    for generator in lower_generators:
        action = inverse.affine_action(generator.arrow_images)
        action_rows.append(
            {
                "name": generator.name,
                "kind": generator.kind,
                "degree": generator.degree,
                "active_map": list(action.active_map),
                "fiber_offsets": list(action.fiber_offsets),
                "fiber_linear_columns": list(
                    action.fiber_linear_columns
                ),
            }
        )
    lower_components = _components(action_rows, 1 << 18)
    lower_distribution = dict(
        sorted(Counter(len(component) for component in lower_components).items())
    )
    lower_representative_states = tuple(
        component[0] for component in lower_components
    )
    if (
        len(lower_components) != 4
        or lower_distribution != {1 << 16: 4}
        or lower_representative_states != (0, 24, 32768, 32792)
    ):
        raise RuntimeError("the lower filtered-action cover changed")
    lower_representative_tails = []
    for state in lower_representative_states:
        graph_state = state & 255
        inactive_state = state >> 8
        lower_representative_tails.append(
            inverse.active_tail(inverse.graph_to_active[graph_state])
            ^ inverse.inactive_tail(inactive_state)
        )
    if lower_representative_tails != [0, 24592, 67371008, 67395600]:
        raise RuntimeError("the lower representative tails changed")

    tail_slots = slots()
    top_indices = tuple(
        index
        for index, slot in enumerate(tail_slots)
        if slot.target_degree == 8
    )
    top_fiber_rows = []
    common_translations = None
    for lower_tail in lower_representative_tails:
        top_tails = tuple(
            lower_tail
            ^ sum(
                ((state >> local) & 1) << slot
                for local, slot in enumerate(top_indices)
            )
            for state in range(16)
        )
        state_of_tail = {
            tail: state for state, tail in enumerate(top_tails)
        }
        space = filtered_ideal_class_space(
            ARROWS,
            MINIMAL_RELATION_LAYERS,
            tail_slots,
            top_tails,
            max_degree=8,
            expected_quotient_dimension=36,
        )
        if space.class_count != 16 or any(
            len(group) != 1 for group in space.equality_classes
        ):
            raise RuntimeError("a top fiber does not contain 16 ideal classes")
        translations = []
        generator_rows = []
        for generator in degree7_generators:
            permutation = filtered_ideal_permutation(
                space,
                generator.arrow_images,
            )
            state_permutation = tuple(
                state_of_tail[space.equality_classes[target][0]]
                for target in permutation
            )
            translation = state_permutation[0]
            if any(
                target != source ^ translation
                for source, target in enumerate(state_permutation)
            ):
                raise RuntimeError(
                    f"{generator.name} is not a uniform top translation"
                )
            translations.append(translation)
            generator_rows.append(
                {
                    "name": generator.name,
                    "translation": translation,
                }
            )
        components = filtered_ideal_action_components(
            space,
            tuple(
                generator.arrow_images
                for generator in degree7_generators
            ),
        )
        if common_translations is None:
            common_translations = tuple(translations)
        elif common_translations != tuple(translations):
            raise RuntimeError("top translations depend on the lower orbit")
        top_fiber_rows.append(
            {
                "lower_representative_tail": lower_tail,
                "ideal_class_count": space.class_count,
                "all_ideal_classes_singletons": all(
                    len(group) == 1
                    for group in space.equality_classes
                ),
                "generator_rows": generator_rows,
                "component_count": len(components),
                "component_size_distribution": dict(
                    sorted(
                        Counter(len(component) for component in components).items()
                    )
                ),
            }
        )
    if common_translations is None:
        raise RuntimeError("the top-fiber audit did not run")
    translation_basis = _reduced_binary_span(common_translations)
    translation_pivots = {
        value.bit_length() - 1 for value in translation_basis
    }
    complement_positions = tuple(
        position for position in range(4) if position not in translation_pivots
    )
    if (
        common_translations != (0, 0, 0, 8, 2, 8, 0, 1)
        or len(translation_basis) != 3
        or complement_positions != (2,)
        or any(
            row["ideal_class_count"] != 16
            or row["all_ideal_classes_singletons"] is not True
            or
            row["component_count"] != 2
            or row["component_size_distribution"] != {8: 2}
            for row in top_fiber_rows
        )
    ):
        raise RuntimeError("the degree-seven top action changed")
    top_residual_direction = 1 << top_indices[complement_positions[0]]
    representative_tails = tuple(
        lower_tail ^ top_tail
        for lower_tail in lower_representative_tails
        for top_tail in (0, top_residual_direction)
    )
    if representative_tails != (
        0,
        1 << 38,
        24592,
        24592 ^ (1 << 38),
        67371008,
        67371008 ^ (1 << 38),
        67395600,
        67395600 ^ (1 << 38),
    ):
        raise RuntimeError("the eight-point over-transversal changed")

    output = {
        "schema": "p9666-orbit55-gauge-over-transversal-v1",
        "orbit": 55,
        "flat_tail_count": 1 << 22,
        "module_preservation": {
            "coordinate_module_arrow_values": [
                list(row) for row in expected_module_values
            ],
            "filtered_action_generator_count": len(all_generators),
            "all_generators_preserve_module": True,
            "checked_generators": preserved,
        },
        "lower_action": {
            "generator_count": len(lower_generators),
            "homogeneous_generator_count": sum(
                generator.kind == "homogeneous_stabilizer"
                for generator in lower_generators
            ),
            "degree3_lift_generator_count": sum(
                generator.degree == 3 for generator in lower_generators
            ),
            "degree5_lift_generator_count": sum(
                generator.degree == 5 for generator in lower_generators
            ),
            "actions": action_rows,
            "component_count": len(lower_components),
            "component_size_distribution": {
                str(size): count
                for size, count in lower_distribution.items()
            },
            "representative_states": list(lower_representative_states),
            "representative_tails": lower_representative_tails,
        },
        "top_action": {
            "generator_count": len(degree7_generators),
            "top_tail_slot_indices": list(top_indices),
            "translations": list(common_translations),
            "translation_rank": len(translation_basis),
            "translation_basis": list(translation_basis),
            "residual_class_count": 2,
            "audited_lower_fibers": top_fiber_rows,
            "lower_tail_independence": {
                "arrow_lift_degree": 7,
                "path_degree_increase": 6,
                "quadratic_leader_target_degree": 8,
                "lower_tail_target_degrees": [4, 6],
                "lower_tail_image_degrees": [10, 12],
                "other_minimal_relation_degrees": [7, 8],
                "other_relation_image_degrees": [13, 14],
                "loewy_cutoff_degree": 9,
                "conclusion": (
                    "Only the degree-two leaders contribute in degree "
                    "eight; every lower-tail or other-relation correction "
                    "lands above the cutoff. The top translations are "
                    "therefore lower-tail-independent. All four exact "
                    "lower components are also audited explicitly."
                ),
            },
        },
        "coverage": {
            "kind": "exact-eight-point-over-transversal",
            "representative_count": len(representative_tails),
            "representative_tails": list(representative_tails),
            "set_theoretic_cell_weight": 1 << 19,
            "covered_flat_tail_count": 1 << 22,
            "minimal_full_action_component_count_claimed": False,
        },
        "seconds": time.perf_counter() - started,
    }
    OUTPUT.write_text(json.dumps(output, indent=2) + "\n")
    print(
        json.dumps(
            {
                **output,
                "lower_action": {
                    key: value
                    for key, value in output["lower_action"].items()
                    if key != "actions"
                },
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
