"""Exact terminal Betti-box and Ext-transpose operations for rank three."""

from __future__ import annotations

import itertools
import math

from .profiles import (
    determinant,
    gldim_three_side_screen,
    matrix_transpose,
)


Matrix = tuple[tuple[int, ...], ...]
Layers = tuple[Matrix, ...]
Profile = tuple[Matrix, Matrix, Layers]


def _nonnegative_square(
    name: str,
    value,
    *,
    size: int,
) -> Matrix:
    matrix = tuple(tuple(row) for row in value)
    if len(matrix) != size or any(len(row) != size for row in matrix):
        raise ValueError(f"{name} must be a square {size}-by-{size} matrix")
    if any(
        not isinstance(entry, int) or isinstance(entry, bool)
        for row in matrix
        for entry in row
    ):
        raise TypeError(f"{name} entries must be integers")
    if any(entry < 0 for row in matrix for entry in row):
        raise ValueError(f"{name} entries must be nonnegative")
    return matrix


def freeze_nested(value):
    """Recursively convert JSON lists to tuples."""

    if isinstance(value, list):
        return tuple(freeze_nested(entry) for entry in value)
    return value


def radical_tails(
    cartan: Matrix,
    layers: Layers,
) -> tuple[Matrix, ...]:
    """Return the radical-filtration tails of all projectives."""

    size = len(cartan)
    cartan = _nonnegative_square("cartan", cartan, size=size)
    layers = tuple(
        _nonnegative_square(f"layers[{index}]", layer, size=size)
        for index, layer in enumerate(layers)
    )
    zero = tuple((0,) * size for _ in range(size))
    tails = (
        cartan,
        *(
            tuple(
                tuple(
                    sum(
                        layer[target][source]
                        for layer in layers[power - 1 :]
                    )
                    for source in range(size)
                )
                for target in range(size)
            )
            for power in range(1, len(layers) + 1)
        ),
        zero,
    )
    expected_radical = tuple(
        tuple(
            cartan[target][source] - int(target == source)
            for source in range(size)
        )
        for target in range(size)
    )
    if not layers or tails[1] != expected_radical:
        raise ValueError("radical layers do not exhaust the Cartan matrix")
    return tails


def relay_injection_passes(
    domain_betti: tuple[int, ...],
    target_betti: tuple[int, ...],
    tails: tuple[Matrix, ...],
) -> bool:
    """Test every radical-depth dimension inequality for an injection."""

    size = len(domain_betti)
    return all(
        sum(
            target_betti[vertex] * tails[power + 1][target][vertex]
            - domain_betti[vertex] * tails[power][target][vertex]
            for vertex in range(size)
        )
        >= 0
        for power in range(len(tails) - 1)
        for target in range(size)
    )


def exhaustive_gldim_three_side(
    cartan: Matrix,
    arrows: Matrix,
    layers: Layers,
) -> dict[str, object]:
    """Enumerate the complete integer Betti box on one module side."""

    base = gldim_three_side_screen(cartan, arrows, layers)
    if not base.not_excluded:
        raise AssertionError("terminal survivor fails the maintained screen")
    tails = radical_tails(cartan, layers)
    simple_rows = []
    side_feasible = True
    for simple, (lower, upper, shifts) in enumerate(
        zip(
            base.betti_two_lower_bounds,
            base.betti_two_upper_bounds,
            base.betti_three_shifts,
            strict=True,
        )
    ):
        box_size = math.prod(
            high - low + 1
            for low, high in zip(lower, upper, strict=True)
        )
        feasible_candidates = []
        for betti_two in itertools.product(
            *(
                range(low, high + 1)
                for low, high in zip(lower, upper, strict=True)
            )
        ):
            betti_three = tuple(
                value + shift
                for value, shift in zip(betti_two, shifts, strict=True)
            )
            if any(value < 0 for value in betti_three):
                continue
            if any(betti_three):
                feasible = relay_injection_passes(
                    betti_three,
                    betti_two,
                    tails,
                )
                relay = "q3_into_q2"
            else:
                feasible = relay_injection_passes(
                    betti_two,
                    arrows[simple],
                    tails,
                )
                relay = "q2_into_q1"
            if feasible:
                feasible_candidates.append(
                    {
                        "betti_two": betti_two,
                        "betti_three": betti_three,
                        "relay": relay,
                    }
                )
        simple_feasible = bool(feasible_candidates)
        side_feasible &= simple_feasible
        simple_rows.append(
            {
                "simple": simple,
                "lower": lower,
                "upper": upper,
                "shifts": shifts,
                "box_size": box_size,
                "candidates_tested": box_size,
                "feasible_candidate_count": len(feasible_candidates),
                "feasible_candidates": feasible_candidates,
                "feasible": simple_feasible,
            }
        )
    return {
        "feasible": side_feasible,
        "loewy_lengths": base.loewy_lengths,
        "radical_tails": tails,
        "simple_rows": simple_rows,
        "box_total": sum(row["box_size"] for row in simple_rows),
        "candidates_tested": sum(
            row["candidates_tested"] for row in simple_rows
        ),
        "feasible_candidate_total": sum(
            row["feasible_candidate_count"] for row in simple_rows
        ),
    }


def opposite_profile(profile: Profile) -> Profile:
    """Return the source-indexed radical profile of the opposite algebra."""

    cartan, arrows, layers = profile
    return (
        matrix_transpose(cartan),
        matrix_transpose(arrows),
        tuple(matrix_transpose(layer) for layer in layers),
    )


def validate_rank_three_profile(
    profile: Profile,
    *,
    dimension: int,
) -> None:
    """Check the exact rank, dimension, Cartan, arrow, and layer conventions."""

    if len(profile) != 3:
        raise ValueError("profile must contain Cartan, arrows, and layers")
    raw_cartan, raw_arrows, raw_layers = profile
    size = 3
    cartan = _nonnegative_square("cartan", raw_cartan, size=size)
    arrows = _nonnegative_square("arrows", raw_arrows, size=size)
    layers = tuple(
        _nonnegative_square(f"layers[{index}]", layer, size=size)
        for index, layer in enumerate(raw_layers)
    )
    if sum(map(sum, cartan)) != dimension or determinant(cartan) != -1:
        raise AssertionError("profile has wrong dimension or determinant")
    if any(cartan[vertex][vertex] < 1 for vertex in range(size)):
        raise AssertionError("profile has an invalid Cartan diagonal")
    if any(arrows[vertex][vertex] for vertex in range(size)):
        raise AssertionError("profile arrow matrix has a loop")
    if any(
        arrows[source][target] > cartan[target][source]
        for source in range(size)
        for target in range(size)
    ):
        raise AssertionError("arrow multiplicity exceeds its Cartan corner")
    if not layers or layers[0] != matrix_transpose(arrows):
        raise AssertionError("degree-one layer and arrow convention differ")
    if any(not any(entry for row in layer for entry in row) for layer in layers):
        raise ValueError("radical layers must not contain a zero gap")
    reconstructed = tuple(
        tuple(
            int(target == source)
            + sum(layer[target][source] for layer in layers)
            for source in range(size)
        )
        for target in range(size)
    )
    if reconstructed != cartan:
        raise AssertionError("radical layers do not reconstruct Cartan")


def transpose_rows(rows: tuple[tuple[int, ...], ...]) -> Matrix:
    return tuple(tuple(row) for row in zip(*rows, strict=True))


def complete_ext_transpose_assemblies(
    left: dict[str, object],
    right: dict[str, object],
) -> dict[str, object]:
    """Intersect all left/right simple candidates under Ext transpose."""

    left_options = tuple(
        tuple(
            (
                tuple(candidate["betti_two"]),
                tuple(candidate["betti_three"]),
            )
            for candidate in row["feasible_candidates"]
        )
        for row in left["simple_rows"]
    )
    right_options = tuple(
        {
            (
                tuple(candidate["betti_two"]),
                tuple(candidate["betti_three"]),
            )
            for candidate in row["feasible_candidates"]
        }
        for row in right["simple_rows"]
    )
    if not left_options or len(left_options) != len(right_options):
        raise ValueError("left and right simple rows must have the same rank")
    size = len(left_options)
    if any(
        len(betti_two) != size or len(betti_three) != size
        for options in (*left_options, *right_options)
        for betti_two, betti_three in options
    ):
        raise ValueError("Betti candidates must have one entry per simple")
    compatible = []
    tested = 0
    for left_assembly in itertools.product(*left_options):
        tested += 1
        left_two = tuple(entry[0] for entry in left_assembly)
        left_three = tuple(entry[1] for entry in left_assembly)
        required_right_two = transpose_rows(left_two)
        required_right_three = transpose_rows(left_three)
        if all(
            (required_right_two[simple], required_right_three[simple])
            in right_options[simple]
            for simple in range(len(right_options))
        ):
            compatible.append(
                {
                    "left_betti_two": left_two,
                    "left_betti_three": left_three,
                    "right_betti_two": required_right_two,
                    "right_betti_three": required_right_three,
                }
            )
    return {
        "left_assemblies_tested": tested,
        "right_assemblies_available": math.prod(
            len(options) for options in right_options
        ),
        "compatible_assembly_count": len(compatible),
        "compatible_assemblies": compatible,
        "complete": True,
        "passes": bool(compatible),
    }
