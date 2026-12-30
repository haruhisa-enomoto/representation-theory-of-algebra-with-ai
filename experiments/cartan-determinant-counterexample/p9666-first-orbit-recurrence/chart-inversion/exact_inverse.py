#!/usr/bin/env python3
"""Exact O(1)-lookup inverse for the P9666 degree-7 flat-tail chart."""

from __future__ import annotations

from collections import Counter
import importlib.util
import json
from pathlib import Path
import sys
import time


ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two.filtered_tail_action import (  # noqa: E402
    _canonical_basis_with_coefficients,
    _combine_affine_rows,
    _coordinates_in_reduced_basis,
    _elementary_lift_arrow_images,
    _fixed_projection_ideal_chart,
    apply_columns,
    filtered_path_action_columns,
)
from lib.cartan_rank_two.filtered_tail_rank import (  # noqa: E402
    _binary_linear_combination,
    _block_offsets,
    _reduce_mod_binary_basis,
    _reduced_binary_span,
    filtered_ideal_row_templates,
    gf2_prepare_filtered_rank,
)
from lib.cartan_rank_two.flags import (  # noqa: E402
    bipartite_words,
    gf2_primal_representatives_dual_to,
)


HERE = Path(__file__).resolve().parent
PARENT = HERE.parent
CORRECTION = (
    ROOT / "experiments/cartan-determinant-counterexample/"
    "verify-p9666-filtered-minimality-correction.py"
)
SIGNATURE_SOURCE = PARENT / "fixture.py"
OUTPUT_DIR = (
    ROOT / "data/cartan-determinant-counterexample/p9666-first-orbit-recurrence"
)
ENUM = OUTPUT_DIR / "degree7_active_enum.json"
GRAPH = OUTPUT_DIR / "degree7_graph.json"


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _substitute(templates, anchor: int, basis: tuple[int, ...]):
    answer = []
    for base, effects in templates:
        by_slot = dict(effects)
        anchored = base
        remaining = anchor
        while remaining:
            bit = remaining & -remaining
            anchored ^= by_slot.get(bit.bit_length() - 1, 0)
            remaining ^= bit
        parameter_effects = []
        for parameter, direction in enumerate(basis):
            effect = 0
            remaining = direction
            while remaining:
                bit = remaining & -remaining
                effect ^= by_slot.get(bit.bit_length() - 1, 0)
                remaining ^= bit
            if effect:
                parameter_effects.append((parameter, effect))
        answer.append((anchored, tuple(parameter_effects)))
    return tuple(answer)


def _flatten(rows: tuple[int, ...], stride: int) -> int:
    return sum(row << (index * stride) for index, row in enumerate(rows))


class Degree7TailInverse:
    """Precomputed exact inverse from compact ideal signatures to chart points."""

    def __init__(self) -> None:
        correction = _load("p9666_inverse_correction", CORRECTION)
        enum = json.loads(ENUM.read_text())
        graph = json.loads(GRAPH.read_text())
        self.correction = correction
        self.active_basis = tuple(enum["active_tail_basis"])
        self.inactive_basis = tuple(enum["inactive_tail_basis"])
        self.active_states = tuple(enum["flat_active_states"])
        self.graph_inputs = tuple(graph["input_coordinates"])

        templates = filtered_ideal_row_templates(
            correction.ARROWS,
            correction.MINIMAL_RELATION_LAYERS,
            correction._slots(),
            7,
        )
        offsets, ambient = _block_offsets(correction.ARROWS, 7)
        self.ambient = ambient
        self.prepared = gf2_prepare_filtered_rank(
            templates,
            coordinate_blocks=tuple(offsets.values()),
        )
        fixed_pivots = {row.bit_length() - 1 for row in self.prepared.fixed_basis}
        self.free_coordinates = tuple(
            coordinate
            for coordinate in range(ambient)
            if coordinate not in fixed_pivots
        )
        packed = {
            coordinate: index for index, coordinate in enumerate(self.free_coordinates)
        }

        def pack_reduced(value: int) -> int:
            reduced = _reduce_mod_binary_basis(
                value,
                self.prepared.fixed_basis,
            )
            answer = 0
            while reduced:
                bit = reduced & -reduced
                answer |= 1 << packed[bit.bit_length() - 1]
                reduced ^= bit
            return answer

        self.pack_reduced = pack_reduced
        self.compact_templates = tuple(
            (
                pack_reduced(base),
                tuple((slot, pack_reduced(effect)) for slot, effect in effects),
            )
            for base, effects in self.prepared.variable_templates
        )
        expected_rank = (
            2 + sum(correction.ARROWS) + ambient - self.prepared.fixed_rank - 35
        )
        self.expected_rank = expected_rank

        probe = (0, *(1 << index for index in range(len(self.inactive_basis))))
        candidate_pivots = []
        for active_state in self.active_states:
            anchor = self.active_tail(active_state)
            result = _fixed_projection_ideal_chart(
                _substitute(
                    self.compact_templates,
                    anchor,
                    self.inactive_basis,
                ),
                probe,
                ambient_dimension=len(self.free_coordinates),
                expected_rank=expected_rank,
            )
            if result is None:
                raise RuntimeError("an inactive fiber has no affine chart")
            pivots = result[0].pivot_coordinates
            if pivots not in candidate_pivots:
                candidate_pivots.append(pivots)

        active_signatures = {
            state: self.signature_at(self.active_tail(state))
            for state in self.active_states
        }
        self.pivots = next(
            pivots
            for pivots in candidate_pivots
            if all(
                self._projection_rank(signature, pivots) == expected_rank
                for signature in active_signatures.values()
            )
        )
        self.pivot_mask = sum(1 << pivot for pivot in self.pivots)

        self.base_keys = {}
        self.parameter_columns = {}
        self.parameter_preimages = {}
        common_space = None
        for active_state in self.active_states:
            graph_templates = self._fiber_graph_templates(active_state)
            base_key = _flatten(
                tuple(base for base, _effects in graph_templates),
                len(self.free_coordinates),
            )
            columns = [0] * len(self.inactive_basis)
            for row_index, (_base, effects) in enumerate(graph_templates):
                shift = row_index * len(self.free_coordinates)
                for parameter, effect in effects:
                    columns[parameter] ^= effect << shift
            basis, preimages = _canonical_basis_with_coefficients(columns)
            if len(basis) != len(self.inactive_basis):
                raise RuntimeError("an inactive key map is not injective")
            if common_space is None:
                common_space = basis
            elif basis != common_space:
                raise RuntimeError("inactive key spaces depend on active state")
            self.base_keys[active_state] = base_key
            self.parameter_columns[active_state] = tuple(columns)
            self.parameter_preimages[active_state] = preimages
        if common_space is None:
            raise RuntimeError("the active state set is empty")
        self.inactive_key_space = common_space
        self.residue_to_active = {
            _reduce_mod_binary_basis(base, common_space): state
            for state, base in self.base_keys.items()
        }
        if len(self.residue_to_active) != len(self.active_states):
            raise RuntimeError("active fibers collide modulo inactive keys")

    def active_tail(self, active_state: int) -> int:
        return _binary_linear_combination(self.active_basis, active_state)

    def inactive_tail(self, inactive_state: int) -> int:
        return _binary_linear_combination(
            self.inactive_basis,
            inactive_state,
        )

    def signature_at(self, tail: int) -> tuple[int, ...]:
        return _reduced_binary_span(
            self._row_at(base, effects, tail)
            for base, effects in self.compact_templates
        )

    @staticmethod
    def _row_at(base, effects, tail):
        value = base
        for slot, effect in effects:
            if tail >> slot & 1:
                value ^= effect
        return value

    @staticmethod
    def _projection_rank(signature, pivots):
        mask = sum(1 << pivot for pivot in pivots)
        return len(_reduced_binary_span(row & mask for row in signature))

    def _fiber_graph_templates(self, active_state: int):
        substituted = _substitute(
            self.compact_templates,
            self.active_tail(active_state),
            self.inactive_basis,
        )
        if any(
            effect & self.pivot_mask
            for _base, effects in substituted
            for _parameter, effect in effects
        ):
            raise RuntimeError("an inactive direction touches a chart pivot")
        projected, combinations = _canonical_basis_with_coefficients(
            tuple(base & self.pivot_mask for base, _effects in substituted)
        )
        if projected != tuple(1 << pivot for pivot in self.pivots):
            raise RuntimeError("the universal pivot projection lost rank")
        graph_templates = tuple(
            _combine_affine_rows(substituted, coefficients)
            for coefficients in combinations
        )
        for base, effects in substituted:
            coefficients = sum(
                ((base >> pivot) & 1) << index
                for index, pivot in enumerate(self.pivots)
            )
            graph_base, graph_effects = _combine_affine_rows(
                graph_templates,
                coefficients,
            )
            if graph_base != base or dict(graph_effects) != dict(effects):
                raise RuntimeError("universal graph rows do not span an inactive fiber")
        return graph_templates

    def graph_key(self, signature: tuple[int, ...]) -> int:
        if len(signature) != self.expected_rank:
            raise ValueError("compact ideal signature has the wrong rank")
        projected, combinations = _canonical_basis_with_coefficients(
            tuple(row & self.pivot_mask for row in signature)
        )
        if projected != tuple(1 << pivot for pivot in self.pivots):
            raise ValueError("compact ideal lies outside the universal chart")
        rows = tuple(
            _binary_linear_combination(signature, coefficients)
            for coefficients in combinations
        )
        return _flatten(rows, len(self.free_coordinates))

    def invert(self, signature: tuple[int, ...]):
        key = self.graph_key(signature)
        residue = _reduce_mod_binary_basis(key, self.inactive_key_space)
        active_state = self.residue_to_active.get(residue)
        if active_state is None:
            raise ValueError("compact ideal is outside the degree-7 flat family")
        delta = key ^ self.base_keys[active_state]
        coordinates = _coordinates_in_reduced_basis(
            delta,
            self.inactive_key_space,
        )
        if coordinates is None:
            raise RuntimeError("a recognized active residue left its fiber")
        inactive_state = _binary_linear_combination(
            self.parameter_preimages[active_state],
            coordinates,
        )
        if (
            _binary_linear_combination(
                self.parameter_columns[active_state],
                inactive_state,
            )
            != delta
        ):
            raise RuntimeError("inactive parameter inversion failed")
        tail = self.active_tail(active_state) ^ self.inactive_tail(inactive_state)
        if self.signature_at(tail) != signature:
            raise RuntimeError("recovered tail does not reproduce the ideal")
        graph_state = sum(
            ((active_state >> coordinate) & 1) << index
            for index, coordinate in enumerate(self.graph_inputs)
        )
        return {
            "tail": tail,
            "active_state": active_state,
            "active_graph_state": graph_state,
            "inactive_state": inactive_state,
        }

    def quotient_action(self, arrow_images):
        path_action = filtered_path_action_columns(
            self.correction.ARROWS,
            arrow_images,
            max_degree=7,
        )
        if any(
            self.pack_reduced(apply_columns(path_action, row))
            for row in self.prepared.fixed_basis
        ):
            raise ValueError("arrow action does not preserve the compact quotient")
        return tuple(
            self.pack_reduced(path_action[coordinate])
            for coordinate in self.free_coordinates
        )


def _generators(inverse: Degree7TailInverse):
    source = _load("p9666_inverse_signature", SIGNATURE_SOURCE)
    rows = []
    for degree in (3, 5):
        for start in (0, 1):
            representatives = gf2_primal_representatives_dual_to(
                source.SIGNATURE[degree - 1][start],
                len(
                    bipartite_words(
                        inverse.correction.ARROWS,
                        start,
                        degree,
                    )
                ),
            )
            for arrow_index in range(inverse.correction.ARROWS[start]):
                for quotient_index, lift_bits in enumerate(representatives):
                    rows.append(
                        (
                            f"d{degree}-s{start}-a{arrow_index}-q{quotient_index}",
                            _elementary_lift_arrow_images(
                                inverse.correction.ARROWS,
                                start=start,
                                arrow_index=arrow_index,
                                degree=degree,
                                lift_bits=lift_bits,
                            ),
                        )
                    )
    return tuple(rows)


def main() -> None:
    started = time.perf_counter()
    inverse = Degree7TailInverse()
    prepared_seconds = time.perf_counter() - started

    direct_checked = 0
    for active_state in inverse.active_states:
        inactive_tests = (
            0,
            (1 << len(inverse.inactive_basis)) - 1,
            (active_state * 0x25D) & ((1 << len(inverse.inactive_basis)) - 1),
        )
        for inactive_state in inactive_tests:
            tail = inverse.active_tail(active_state) ^ inverse.inactive_tail(
                inactive_state
            )
            recovered = inverse.invert(inverse.signature_at(tail))
            if recovered["tail"] != tail:
                raise RuntimeError("direct inverse test failed")
            direct_checked += 1

    actions = []
    outside = Counter()
    action_checked = 0
    moved_inactive = 0
    for name, arrow_images in _generators(inverse):
        quotient_action = inverse.quotient_action(arrow_images)
        actions.append((name, quotient_action))
        for active_state in inverse.active_states:
            tail = inverse.active_tail(active_state)
            source_signature = inverse.signature_at(tail)
            target_signature = _reduced_binary_span(
                apply_columns(quotient_action, row) for row in source_signature
            )
            try:
                recovered = inverse.invert(target_signature)
            except ValueError as error:
                outside[(name, str(error))] += 1
                continue
            if recovered["inactive_state"]:
                moved_inactive += 1
            action_checked += 1

    output = {
        "schema": "p9666-degree7-exact-tail-inverse-v1",
        "flat_chart": {
            "active_graph_dimension": 8,
            "active_state_count": len(inverse.active_states),
            "inactive_dimension": len(inverse.inactive_basis),
            "total_flat_tail_count": (
                len(inverse.active_states) * (1 << len(inverse.inactive_basis))
            ),
        },
        "inverse": {
            "compact_ambient_dimension": len(inverse.free_coordinates),
            "universal_pivot_count": len(inverse.pivots),
            "common_inactive_key_rank": len(inverse.inactive_key_space),
            "active_residue_dictionary_size": len(inverse.residue_to_active),
            "algorithm": (
                "one universal graph normalization, reduction modulo a common "
                "14-dimensional inactive key space, a 256-entry active "
                "residue lookup, and one 14-dimensional linear solve"
            ),
        },
        "validation": {
            "direct_tail_count": direct_checked,
            "arrow_generator_count": len(actions),
            "arrow_image_count": action_checked,
            "arrow_images_with_nonzero_inactive_state": moved_inactive,
            "outside_count": sum(outside.values()),
            "outside": [
                {"generator": name, "error": error, "count": count}
                for (name, error), count in sorted(outside.items())
            ],
        },
        "seconds": {
            "precompute": prepared_seconds,
            "total": time.perf_counter() - started,
        },
    }
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    path = OUTPUT_DIR / "exact_inverse.json"
    path.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
