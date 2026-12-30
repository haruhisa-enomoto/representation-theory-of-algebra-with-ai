#!/usr/bin/env python3
"""Exact arrow-lift skew-product action on the full degree-seven flat locus."""

from __future__ import annotations

from collections import Counter, deque
import importlib.util
import json
from pathlib import Path
import time


HERE = Path(__file__).resolve().parent
ROOT = Path(__file__).resolve().parents[4]
INVERSE_SOURCE = HERE / "exact_inverse.py"
OUTPUT_DIR = (
    ROOT / "data/cartan-determinant-counterexample/p9666-first-orbit-recurrence"
)


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _flatten(rows: tuple[int, ...], stride: int) -> int:
    return sum(row << (index * stride) for index, row in enumerate(rows))


def main() -> None:
    started = time.perf_counter()
    module = _load("p9666_degree7_orbit_inverse", INVERSE_SOURCE)
    inverse = module.Degree7TailInverse()
    stride = len(inverse.free_coordinates)

    reference_templates = inverse._fiber_graph_templates(  # noqa: SLF001
        inverse.active_states[0]
    )
    parameter_count = len(inverse.inactive_basis)
    reference_effects = tuple(
        tuple(dict(effects).get(parameter, 0) for _base, effects in reference_templates)
        for parameter in range(parameter_count)
    )
    for active_state in inverse.active_states[1:]:
        templates = inverse._fiber_graph_templates(active_state)  # noqa: SLF001
        effects = tuple(
            tuple(
                dict(row_effects).get(parameter, 0) for _base, row_effects in templates
            )
            for parameter in range(parameter_count)
        )
        if effects != reference_effects:
            raise RuntimeError("inactive graph directions depend on the active state")

    def invert_key(key: int) -> tuple[int, int]:
        residue = module._reduce_mod_binary_basis(  # noqa: SLF001
            key,
            inverse.inactive_key_space,
        )
        active_state = inverse.residue_to_active.get(residue)
        if active_state is None:
            raise RuntimeError("arrow image left the flat active residues")
        delta = key ^ inverse.base_keys[active_state]
        coordinates = module._coordinates_in_reduced_basis(  # noqa: SLF001
            delta,
            inverse.inactive_key_space,
        )
        if coordinates is None:
            raise RuntimeError("arrow image left the inactive key space")
        inactive_state = module._binary_linear_combination(  # noqa: SLF001
            inverse.parameter_preimages[active_state],
            coordinates,
        )
        return active_state, inactive_state

    generator_rows = []
    all_fiber_matrices = Counter()
    for name, arrow_images in module._generators(inverse):  # noqa: SLF001
        action = inverse.quotient_action(arrow_images)
        transformed_effects = tuple(
            tuple(module.apply_columns(action, row) for row in rows)
            for rows in reference_effects
        )
        effect_projection_is_zero = not any(
            row & inverse.pivot_mask for rows in transformed_effects for row in rows
        )
        if not effect_projection_is_zero:
            raise RuntimeError(f"{name} has nonlinear inactive graph normalization")

        images = []
        matrices = Counter()
        for active_state in inverse.active_states:
            source_templates = inverse._fiber_graph_templates(  # noqa: SLF001
                active_state
            )
            transformed_bases = tuple(
                module.apply_columns(action, base)
                for base, _effects in source_templates
            )
            projected, combinations = module._canonical_basis_with_coefficients(  # noqa: SLF001
                tuple(row & inverse.pivot_mask for row in transformed_bases)
            )
            if projected != tuple(1 << pivot for pivot in inverse.pivots):
                raise RuntimeError(f"{name} leaves the universal pivot chart")
            normalized_bases = tuple(
                module._binary_linear_combination(  # noqa: SLF001
                    transformed_bases,
                    coefficients,
                )
                for coefficients in combinations
            )
            target_active, translation = invert_key(_flatten(normalized_bases, stride))

            columns = []
            for parameter in range(parameter_count):
                normalized_effects = tuple(
                    module._binary_linear_combination(  # noqa: SLF001
                        transformed_effects[parameter],
                        coefficients,
                    )
                    for coefficients in combinations
                )
                effect_key = _flatten(normalized_effects, stride)
                effect_coordinates = module._coordinates_in_reduced_basis(  # noqa: SLF001
                    effect_key,
                    inverse.inactive_key_space,
                )
                if effect_coordinates is None:
                    raise RuntimeError(
                        f"{name} sends an inactive direction outside its fiber"
                    )
                target_parameter = module._binary_linear_combination(  # noqa: SLF001
                    inverse.parameter_preimages[target_active],
                    effect_coordinates,
                )
                columns.append(target_parameter)
            matrix = tuple(columns)
            matrices[matrix] += 1
            all_fiber_matrices[matrix] += 1
            images.append(
                {
                    "source_active": active_state,
                    "target_active": target_active,
                    "inactive_translation": translation,
                }
            )
        generator_rows.append(
            {
                "name": name,
                "fiber_linear_part_count": len(matrices),
                "fiber_linear_parts": [
                    {
                        "columns": list(matrix),
                        "active_state_count": count,
                    }
                    for matrix, count in matrices.items()
                ],
                "images": images,
            }
        )
        print(name, len(matrices), flush=True)

    identity = tuple(1 << index for index in range(parameter_count))
    all_identity = set(all_fiber_matrices) == {identity}
    if not all_identity:
        raise RuntimeError("the inactive action is not a translation action")

    states = tuple(inverse.active_states)
    state_index = {state: index for index, state in enumerate(states)}
    adjacency: list[list[tuple[int, int]]] = [[] for _state in states]
    for generator in generator_rows:
        targets = []
        for image in generator["images"]:
            source = state_index[image["source_active"]]
            target = state_index[image["target_active"]]
            translation = image["inactive_translation"]
            adjacency[source].append((target, translation))
            adjacency[target].append((source, translation))
            targets.append(target)
        if len(set(targets)) != len(states):
            raise RuntimeError("an active generator map is not a permutation")

    components = []
    visited = [False] * len(states)
    for seed in range(len(states)):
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
        voltage_basis = module._reduced_binary_span(voltages)  # noqa: SLF001
        residues = sorted(
            {
                module._reduce_mod_binary_basis(  # noqa: SLF001
                    value,
                    voltage_basis,
                )
                for value in range(1 << parameter_count)
            }
        )
        components.append(
            {
                "active_state_count": len(members),
                "voltage_rank": len(voltage_basis),
                "voltage_basis": list(voltage_basis),
                "full_orbit_count": len(residues),
                "full_orbit_size": (len(members) * (1 << len(voltage_basis))),
                "root_active_state": states[seed],
                "root_inactive_representatives": residues,
            }
        )

    output = {
        "schema": "p9666-degree7-full-arrow-lift-orbits-v1",
        "flat_locus": {
            "active_state_count": len(states),
            "inactive_dimension": parameter_count,
            "tail_count": len(states) * (1 << parameter_count),
        },
        "arrow_lifts": {
            "generator_count": len(generator_rows),
            "fiber_action_is_translation_for_every_generator_and_active_state": (
                all_identity
            ),
            "distinct_fiber_linear_part_count": len(all_fiber_matrices),
        },
        "base_components": components,
        "full_orbit_count": sum(
            component["full_orbit_count"] for component in components
        ),
        "full_orbit_size_distribution": dict(
            sorted(
                Counter(
                    component["full_orbit_size"]
                    for component in components
                    for _ in range(component["full_orbit_count"])
                ).items()
            )
        ),
        "generator_rows": generator_rows,
        "seconds": time.perf_counter() - started,
    }
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    path = OUTPUT_DIR / "full_arrow_orbits.json"
    path.write_text(json.dumps(output, indent=2) + "\n")
    print(
        json.dumps(
            {key: value for key, value in output.items() if key != "generator_rows"},
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
