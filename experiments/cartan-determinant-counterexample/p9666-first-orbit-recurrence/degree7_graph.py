#!/usr/bin/env python3
"""Put the 256 flat degree-seven active states in an exact ANF graph chart."""

from __future__ import annotations

import itertools
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
OUTPUT_DIR = (
    ROOT / "data/cartan-determinant-counterexample/p9666-first-orbit-recurrence"
)
INPUT = OUTPUT_DIR / "degree7_active_enum.json"


def _project(value: int, coordinates: tuple[int, ...]) -> int:
    return sum(
        ((value >> coordinate) & 1) << index
        for index, coordinate in enumerate(coordinates)
    )


def _mobius(values: list[int], dimension: int) -> list[int]:
    coefficients = list(values)
    for coordinate in range(dimension):
        bit = 1 << coordinate
        for mask in range(1 << dimension):
            if mask & bit:
                coefficients[mask] ^= coefficients[mask ^ bit]
    return coefficients


def main() -> None:
    data = json.loads(INPUT.read_text())
    states = tuple(data["flat_active_states"])
    if len(states) != 256:
        raise RuntimeError("the degree-seven flat active census changed")
    input_coordinates = next(
        (
            coordinates
            for coordinates in itertools.combinations(range(16), 8)
            if len({_project(state, coordinates) for state in states}) == 256
        ),
        None,
    )
    if input_coordinates is None:
        raise RuntimeError("no eight-coordinate graph chart exists")
    output_coordinates = tuple(
        coordinate for coordinate in range(16) if coordinate not in input_coordinates
    )
    state_by_input = {_project(state, input_coordinates): state for state in states}
    coordinate_anfs = {}
    maximum_degree = 0
    for output_coordinate in output_coordinates:
        truth = [
            (state_by_input[value] >> output_coordinate) & 1 for value in range(256)
        ]
        anf = _mobius(truth, 8)
        monomials = [mask for mask, coefficient in enumerate(anf) if coefficient]
        degree = max((mask.bit_count() for mask in monomials), default=0)
        maximum_degree = max(maximum_degree, degree)
        coordinate_anfs[str(output_coordinate)] = {
            "monomial_masks": monomials,
            "monomial_supports": [
                [index for index in range(8) if mask >> index & 1] for mask in monomials
            ],
            "degree": degree,
        }
    reconstructed = set()
    for value in range(256):
        state = sum(
            ((value >> index) & 1) << coordinate
            for index, coordinate in enumerate(input_coordinates)
        )
        for output_coordinate in output_coordinates:
            anf = coordinate_anfs[str(output_coordinate)]
            bit = 0
            for mask in anf["monomial_masks"]:
                bit ^= (value & mask) == mask
            state |= int(bit) << output_coordinate
        reconstructed.add(state)
    if reconstructed != set(states):
        raise RuntimeError("the ANF graph failed exact reconstruction")
    output = {
        "schema": "p9666-degree7-flat-active-anf-graph-v1",
        "input_coordinates": list(input_coordinates),
        "output_coordinates": list(output_coordinates),
        "maximum_anf_degree": maximum_degree,
        "coordinate_anfs": coordinate_anfs,
        "all_256_states_reconstructed": True,
    }
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    path = OUTPUT_DIR / "degree7_graph.json"
    path.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
