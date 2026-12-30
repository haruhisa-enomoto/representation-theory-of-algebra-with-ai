#!/usr/bin/env python3
"""Certify the degree-3/5 arrow-lift action on the orbit-2 d7 chart."""

from __future__ import annotations

import argparse
from collections import Counter, deque
from pathlib import Path
import sys
import time


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two.filtered_tail_action import (  # noqa: E402
    _elementary_lift_arrow_images,
)
from lib.cartan_rank_two.filtered_tail_charts import (  # noqa: E402
    GF2FlatTailChartInverse,
)
from lib.cartan_rank_two.filtered_tail_rank import (  # noqa: E402
    _reduce_mod_binary_basis,
    _reduced_binary_span,
)
from lib.cartan_rank_two.flags import (  # noqa: E402
    bipartite_words,
    gf2_primal_representatives_dual_to,
)

from _shared import (  # noqa: E402
    add_output_dir_argument,
    read_json,
    write_json,
)
from fixture import (  # noqa: E402
    ARROWS,
    MINIMAL_RELATION_LAYERS,
    SIGNATURE,
    source_block,
    slots,
)


def generators():
    """Derive all degree-3 and degree-5 elementary arrow lifts."""

    rows = []
    for degree in (3, 5):
        for start in (0, 1):
            representatives = gf2_primal_representatives_dual_to(
                SIGNATURE[degree - 1][start],
                len(bipartite_words(ARROWS, start, degree)),
            )
            for arrow_index in range(ARROWS[start]):
                for quotient_index, lift_bits in enumerate(representatives):
                    rows.append(
                        (
                            degree,
                            (
                                f"d{degree}-s{start}-a{arrow_index}"
                                f"-q{quotient_index}"
                            ),
                            _elementary_lift_arrow_images(
                                ARROWS,
                                start=start,
                                arrow_index=arrow_index,
                                degree=degree,
                                lift_bits=lift_bits,
                            ),
                        )
                    )
    return tuple(rows)


def action_components(action_rows, inactive_dimension: int):
    """Return graph components and their exact fiber voltage spaces."""

    graph_size = len(action_rows[0]["active_map"])
    adjacency: list[list[tuple[int, int]]] = [
        [] for _state in range(graph_size)
    ]
    for row in action_rows:
        active_map = row["active_map"]
        offsets = row["fiber_offsets"]
        if len(active_map) != graph_size or len(offsets) != graph_size:
            raise RuntimeError("an affine-action row has the wrong size")
        for source, target in enumerate(active_map):
            translation = offsets[source]
            if (
                active_map[target] != source
                or offsets[target] != translation
            ):
                raise RuntimeError("an elementary lift is not an involution")
            adjacency[source].append((target, translation))
            adjacency[target].append((source, translation))

    visited = [False] * graph_size
    components = []
    for seed in range(graph_size):
        if visited[seed]:
            continue
        visited[seed] = True
        potential = {seed: 0}
        queue = deque((seed,))
        members = []
        voltages = []
        while queue:
            source = queue.popleft()
            members.append(source)
            for target, translation in adjacency[source]:
                proposed = potential[source] ^ translation
                if not visited[target]:
                    visited[target] = True
                    potential[target] = proposed
                    queue.append(target)
                else:
                    voltages.append(potential[target] ^ proposed)
        voltage_basis = _reduced_binary_span(voltages)
        residue_count = len(
            {
                _reduce_mod_binary_basis(value, voltage_basis)
                for value in range(1 << inactive_dimension)
            }
        )
        components.append(
            {
                "root_graph_state": seed,
                "graph_state_count": len(members),
                "voltage_rank": len(voltage_basis),
                "voltage_basis": list(voltage_basis),
                "full_component_count": residue_count,
                "full_component_size": (
                    len(members) << len(voltage_basis)
                ),
            }
        )
    return components


def linear_complement(
    subspace: tuple[int, ...],
    allowed_coordinates: tuple[int, ...],
) -> tuple[int, ...]:
    """Choose a coordinate complement inside an allowed coordinate space."""

    basis = _reduced_binary_span(subspace)
    complement = []
    for coordinate in allowed_coordinates:
        candidate = 1 << coordinate
        enlarged = _reduced_binary_span((*basis, candidate))
        if len(enlarged) > len(basis):
            complement.append(candidate)
            basis = enlarged
    return tuple(complement)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    add_output_dir_argument(parser)
    args = parser.parse_args()
    started = time.perf_counter()
    degree7 = read_json(args.output_dir, "degree7_active_enum.json")
    graph = read_json(args.output_dir, "degree7_graph.json")
    degree8 = read_json(args.output_dir, "degree8_symbolic_core.json")
    inverse = GF2FlatTailChartInverse(
        arrows=ARROWS,
        minimal=MINIMAL_RELATION_LAYERS,
        slots=slots(),
        max_degree=7,
        expected_quotient_dimension=35,
        active_tail_basis=degree7["active_tail_basis"],
        inactive_tail_basis=degree7["inactive_tail_basis"],
        flat_active_states=degree7["flat_active_states"],
        graph_input_coordinates=graph["input_coordinates"],
    )
    inactive_dimension = len(inverse.inactive_basis)
    identity_columns = tuple(
        1 << index for index in range(inactive_dimension)
    )
    action_rows = []
    for degree, name, arrow_images in generators():
        action = inverse.affine_action(arrow_images)
        if action.fiber_linear_columns != identity_columns:
            raise RuntimeError(f"{name} has a nontranslation fiber action")
        action_rows.append(
            {
                "name": name,
                "degree": degree,
                "active_map": list(action.active_map),
                "fiber_offsets": list(action.fiber_offsets),
                "fiber_linear_columns": list(
                    action.fiber_linear_columns
                ),
            }
        )
        print(name, flush=True)
    components = action_components(action_rows, inactive_dimension)

    degree5_translations = []
    degree5_rows = []
    graph_identity = list(range(1 << len(inverse.graph_inputs)))
    for row in action_rows:
        if row["degree"] != 5:
            continue
        if row["active_map"] != graph_identity:
            raise RuntimeError("a degree-five lift moves an active state")
        translations = set(row["fiber_offsets"])
        if len(translations) != 1:
            raise RuntimeError("a degree-five translation varies with state")
        translation = translations.pop()
        degree5_translations.append(translation)
        degree5_rows.append(
            {"name": row["name"], "translation": translation}
        )
    degree5_basis = _reduced_binary_span(degree5_translations)
    constrained = tuple(
        parameter
        for parameter in degree8["flat_parameterization"][
            "graph_output_original_parameters"
        ]
        if parameter < inactive_dimension
    )
    allowed = tuple(
        parameter
        for parameter in range(inactive_dimension)
        if parameter not in constrained
    )
    if any(
        translation >> parameter & 1
        for translation in degree5_basis
        for parameter in constrained
    ):
        raise RuntimeError("the degree-five action moves a constrained bit")
    complement = linear_complement(degree5_basis, allowed)

    output = {
        "schema": "p9666-orbit2-lower-arrow-action-v1",
        "source": source_block(),
        "flat_degree7_chart": {
            "active_graph_dimension": len(inverse.graph_inputs),
            "active_state_count": len(inverse.active_states),
            "inactive_dimension": inactive_dimension,
            "tail_count": (
                len(inverse.active_states) << inactive_dimension
            ),
        },
        "arrow_lifts": {
            "generator_count": len(action_rows),
            "all_fiber_linear_parts_are_identity": True,
            "actions": action_rows,
        },
        "full_degree7_action": {
            "base_components": components,
            "full_component_count": sum(
                row["full_component_count"] for row in components
            ),
            "full_component_size_distribution": {
                str(size): count
                for size, count in sorted(
                    Counter(
                        row["full_component_size"]
                        for row in components
                        for _ in range(row["full_component_count"])
                    ).items()
                )
            },
        },
        "degree5_action_on_degree8_flat_fiber": {
            "generator_count": len(degree5_rows),
            "generators": degree5_rows,
            "translation_rank": len(degree5_basis),
            "translation_basis": list(degree5_basis),
            "constrained_inactive_coordinates": list(constrained),
            "allowed_inactive_coordinates": list(allowed),
            "allowed_fiber_dimension": len(allowed),
            "complement_dimension": len(complement),
            "complement_basis": list(complement),
        },
        "seconds": time.perf_counter() - started,
    }
    path = write_json(args.output_dir, "lower_action.json", output)
    print(path)


if __name__ == "__main__":
    main()
