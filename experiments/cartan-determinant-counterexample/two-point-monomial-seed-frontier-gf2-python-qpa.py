#!/usr/bin/env python3
"""Enumerate the dimension-16 two-point negative monomial-seed frontier."""

from __future__ import annotations

import argparse
import itertools
import json
import string
from collections import Counter
from importlib.metadata import version
from pathlib import Path

import qpa


QUIVER_TYPES = ((1, 2), (1, 3), (1, 4), (2, 2))
DIMENSION_BOUND = 16


def subsets(values, maximum_size, *, nonempty=False):
    values = tuple(sorted(values))
    first_size = 1 if nonempty else 0
    for size in range(first_size, min(len(values), maximum_size) + 1):
        for combination in itertools.combinations(values, size):
            yield frozenset(combination)


def endpoints(word, forward_arrow_count):
    source = 0 if word[0] < forward_arrow_count else 1
    target = 1 - source if len(word) % 2 else source
    return source, target


def extensions(previous):
    return {
        left + (right[-1],)
        for left in previous
        for right in previous
        if left[1:] == right[:-1]
    }


def terminal_languages(forward_count, backward_count):
    forward = tuple(range(forward_count))
    backward = tuple(range(forward_count, forward_count + backward_count))
    composable_quadratics = {(left, right) for left in forward for right in backward}
    composable_quadratics |= {(left, right) for left in backward for right in forward}
    budget = DIMENSION_BOUND - (2 + forward_count + backward_count)

    def descend(layers, tips, remaining):
        candidates = extensions(layers[-1])
        for normal in subsets(candidates, remaining):
            next_tips = tips | (candidates - normal)
            if not normal:
                yield tuple(layers), frozenset(next_tips)
                continue
            yield from descend(
                layers + [normal],
                next_tips,
                remaining - len(normal),
            )

    for normal_quadratics in subsets(composable_quadratics, budget, nonempty=True):
        yield from descend(
            [normal_quadratics],
            composable_quadratics - normal_quadratics,
            budget - len(normal_quadratics),
        )


def cartan_matrix(forward_count, backward_count, layers):
    matrix = [[1, forward_count], [backward_count, 1]]
    for layer in layers:
        for word in layer:
            source, target = endpoints(word, forward_count)
            matrix[source][target] += 1
    return matrix


def determinant(matrix):
    return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]


def tail_table(forward_count, layers, tips):
    normal = set().union(*layers)
    table = {}
    for tip in tips:
        options = {
            word
            for word in normal
            if len(word) >= 2
            and endpoints(word, forward_count) == endpoints(tip, forward_count)
            and (len(word), word) < (len(tip), tip)
        }
        if options:
            table[tip] = frozenset(options)
    return table


def arrow_maps(forward_count, backward_count):
    for forward_values in itertools.permutations(range(forward_count)):
        for backward_values in itertools.permutations(range(backward_count)):
            yield {
                **{index: forward_values[index] for index in range(forward_count)},
                **{
                    forward_count + index: forward_count + backward_values[index]
                    for index in range(backward_count)
                },
            }
    if forward_count != backward_count:
        return
    for forward_values in itertools.permutations(range(forward_count)):
        for backward_values in itertools.permutations(range(backward_count)):
            yield {
                **{
                    index: forward_count + forward_values[index]
                    for index in range(forward_count)
                },
                **{
                    forward_count + index: backward_values[index]
                    for index in range(backward_count)
                },
            }


def transformed_signature(layers, arrow_map, *, opposite=False):
    words = set().union(*layers)
    return tuple(
        sorted(
            tuple(arrow_map[index] for index in (reversed(word) if opposite else word))
            for word in words
        )
    )


def canonical_signature(forward_count, backward_count, layers, *, include_opposite):
    return min(
        transformed_signature(layers, arrow_map, opposite=opposite)
        for arrow_map in arrow_maps(forward_count, backward_count)
        for opposite in ((False, True) if include_opposite else (False,))
    )


def layers_and_tips_from_signature(forward_count, backward_count, signature):
    maximum_length = max(map(len, signature))
    layers = tuple(
        frozenset(word for word in signature if len(word) == length)
        for length in range(2, maximum_length + 1)
    )
    forward = tuple(range(forward_count))
    backward = tuple(range(forward_count, forward_count + backward_count))
    candidates = {(left, right) for left in forward for right in backward}
    candidates |= {(left, right) for left in backward for right in forward}
    tips = set()
    for layer in layers:
        tips |= candidates - layer
        candidates = extensions(layer)
    tips |= candidates
    return layers, frozenset(tips)


def minimum_coordinate_representative(forward_count, backward_count, signature):
    layers, _ = layers_and_tips_from_signature(forward_count, backward_count, signature)
    candidates = []
    for arrow_map in arrow_maps(forward_count, backward_count):
        for opposite in (False, True):
            transformed = transformed_signature(layers, arrow_map, opposite=opposite)
            transformed_layers, transformed_tips = layers_and_tips_from_signature(
                forward_count, backward_count, transformed
            )
            tails = tail_table(forward_count, transformed_layers, transformed_tips)
            if not any(len(tip) >= 3 for tip in tails):
                continue
            coordinate_count = sum(map(len, tails.values()))
            candidates.append((coordinate_count, transformed))
    assert candidates
    return min(candidates)


def arrow_data(forward_count, backward_count):
    count = forward_count + backward_count
    names = string.ascii_lowercase[:count]
    arrows = tuple(
        ("v0", "v1", names[index]) for index in range(forward_count)
    ) + tuple(
        ("v1", "v0", names[forward_count + index]) for index in range(backward_count)
    )
    return names, arrows


def path_element(generators, word):
    answer = generators[word[0]]
    for arrow in word[1:]:
        answer = answer * generators[arrow]
    return answer


def path_string(names, word):
    return "*".join(names[index] for index in word)


def build_quotient(
    forward_count,
    backward_count,
    tips,
    coordinates,
    coefficient_values,
):
    names, arrows = arrow_data(forward_count, backward_count)
    parent = qpa.PathAlgebra(
        qpa.Field.prime(2),
        qpa.Quiver(["v0", "v1"], list(arrows)),
    )
    generators = tuple(parent.generator(name) for name in names)
    active_tails = {tip: [] for tip in tips}
    for coefficient, (tip, tail) in zip(coefficient_values, coordinates, strict=True):
        if coefficient:
            active_tails[tip].append(tail)
    relations = []
    for tip in sorted(tips):
        relation = path_element(generators, tip)
        for tail in active_tails[tip]:
            relation = relation + path_element(generators, tail)
        relations.append(relation)
    return names, parent, parent.quotient(relations)


def reduced_signature(parent, quotient):
    reduced = quotient.groebner_basis.completely_reduced_basis()
    relations = reduced.as_list
    tips = {
        str(parent.tip_monomial_and_coefficient_of_vector([relation])[1])
        for relation in relations
    }
    nontips = {str(value) for value in reduced.nontips()}
    return relations, tips, nontips


def recurring_simple_certificates(quotient):
    rows = []
    for simple_index, simple in enumerate(quotient.simple_modules()):
        second_syzygy = simple.nth_syzygy(2)
        if second_syzygy.is_zero or second_syzygy.is_projective:
            continue
        parts = second_syzygy.decompose()
        multiplicity = sum(part.isomorphic_to(simple) for part in parts)
        if not multiplicity:
            continue
        rows.append(
            {
                "simple_index": simple_index,
                "simple_dimension_vector": list(simple.dimension_vector),
                "second_syzygy_dimension_vector": list(second_syzygy.dimension_vector),
                "summand_dimension_vectors": [
                    list(part.dimension_vector) for part in parts
                ],
                "simple_summand_multiplicity": multiplicity,
            }
        )
    return rows


def enumerate_seed_orbits():
    expected_counts = {
        (1, 2): (678, 8, 8, 4, 3),
        (1, 3): (6166, 93, 87, 15, 10),
        (1, 4): (21349, 200, 164, 11, 8),
        (2, 2): (25467, 1780, 1748, 229, 127),
    }
    summaries = []
    representatives = []
    for forward_count, backward_count in QUIVER_TYPES:
        total = negative = eligible = 0
        isomorphism_signatures = set()
        opposite_signatures = set()
        for layers, tips in terminal_languages(forward_count, backward_count):
            total += 1
            if determinant(cartan_matrix(forward_count, backward_count, layers)) != -1:
                continue
            negative += 1
            tails = tail_table(forward_count, layers, tips)
            if not any(len(tip) >= 3 for tip in tails):
                continue
            eligible += 1
            isomorphism_signatures.add(
                canonical_signature(
                    forward_count,
                    backward_count,
                    layers,
                    include_opposite=False,
                )
            )
            opposite_signatures.add(
                canonical_signature(
                    forward_count,
                    backward_count,
                    layers,
                    include_opposite=True,
                )
            )
        counts = (
            total,
            negative,
            eligible,
            len(isomorphism_signatures),
            len(opposite_signatures),
        )
        assert counts == expected_counts[(forward_count, backward_count)]

        coordinate_distribution = Counter()
        for signature in opposite_signatures:
            coordinate_count, representative = minimum_coordinate_representative(
                forward_count, backward_count, signature
            )
            coordinate_distribution[coordinate_count] += 1
            representatives.append(
                {
                    "forward_arrow_count": forward_count,
                    "backward_arrow_count": backward_count,
                    "normal_signature": representative,
                    "coordinate_count": coordinate_count,
                }
            )
        summaries.append(
            {
                "forward_arrow_count": forward_count,
                "backward_arrow_count": backward_count,
                "labeled_languages": total,
                "determinant_minus_one_labeled_languages": negative,
                "eligible_labeled_languages": eligible,
                "isomorphism_orbits": len(isomorphism_signatures),
                "isomorphism_and_opposite_orbits": len(opposite_signatures),
                "minimum_coordinate_distribution": {
                    str(key): value
                    for key, value in sorted(coordinate_distribution.items())
                },
            }
        )
    assert len(representatives) == 148
    return summaries, sorted(
        representatives,
        key=lambda row: (
            row["forward_arrow_count"],
            row["backward_arrow_count"],
            row["normal_signature"],
        ),
    )


def seed_qpa_row(seed):
    forward_count = seed["forward_arrow_count"]
    backward_count = seed["backward_arrow_count"]
    layers, tips = layers_and_tips_from_signature(
        forward_count, backward_count, seed["normal_signature"]
    )
    tails = tail_table(forward_count, layers, tips)
    coordinates = tuple(
        (tip, tail) for tip in sorted(tails) for tail in sorted(tails[tip])
    )
    assert len(coordinates) == seed["coordinate_count"]
    names, parent, quotient = build_quotient(
        forward_count,
        backward_count,
        tips,
        coordinates,
        (0,) * len(coordinates),
    )
    reduced_relations, actual_tips, actual_nontips = reduced_signature(parent, quotient)
    expected_tips = {path_string(names, tip) for tip in tips}
    expected_nontips = {
        "v0",
        "v1",
        *names,
        *(path_string(names, word) for word in seed["normal_signature"]),
    }
    assert actual_tips == expected_tips
    assert actual_nontips == expected_nontips
    assert quotient.is_admissible
    algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
    cartan = algebra.cartan_matrix()
    assert cartan is not None and determinant(cartan) == -1
    direct_certificates = recurring_simple_certificates(quotient)
    opposite_certificates = recurring_simple_certificates(quotient.opposite())
    return {
        **seed,
        "normal_signature": [
            path_string(names, word) for word in seed["normal_signature"]
        ],
        "minimal_tips": [path_string(names, tip) for tip in sorted(tips)],
        "tail_coordinates": [
            {
                "tip": path_string(names, tip),
                "tail": path_string(names, tail),
            }
            for tip, tail in coordinates
        ],
        "dimension": int(quotient.dimension()),
        "loewy_length": quotient.loewy_length,
        "cartan_matrix": cartan,
        "cartan_determinant": determinant(cartan),
        "reduced_relations": [str(relation) for relation in reduced_relations],
        "direct_omega2_certificates": direct_certificates,
        "opposite_omega2_certificates": opposite_certificates,
        "killed_by_omega2_in_either_orientation": bool(
            direct_certificates or opposite_certificates
        ),
        "survives_omega2_in_both_orientations": not (
            direct_certificates or opposite_certificates
        ),
        "_abstract_signature": seed["normal_signature"],
        "_abstract_tips": tips,
        "_abstract_coordinates": coordinates,
    }


def coefficient_cell(seed_row):
    forward_count = seed_row["forward_arrow_count"]
    backward_count = seed_row["backward_arrow_count"]
    signature = seed_row["_abstract_signature"]
    tips = seed_row["_abstract_tips"]
    coordinates = seed_row["_abstract_coordinates"]
    names, _, _ = build_quotient(
        forward_count,
        backward_count,
        tips,
        coordinates,
        (0,) * len(coordinates),
    )
    expected_tips = {path_string(names, tip) for tip in tips}
    expected_nontips = {
        "v0",
        "v1",
        *names,
        *(path_string(names, word) for word in signature),
    }
    ambient_rows = []
    selected_rows = []
    for values in itertools.product(range(2), repeat=len(coordinates)):
        _, parent, quotient = build_quotient(
            forward_count,
            backward_count,
            tips,
            coordinates,
            values,
        )
        reduced_relations, actual_tips, actual_nontips = reduced_signature(
            parent, quotient
        )
        fixed_tip = actual_tips == expected_tips and actual_nontips == expected_nontips
        admissible = quotient.is_admissible
        dimension_value = quotient.dimension()
        assert dimension_value is not None
        ambient_row = {
            "parameter_values": list(values),
            "fixed_tip": fixed_tip,
            "admissible": admissible,
            "selected": fixed_tip and admissible,
            "dimension": int(dimension_value),
            "reduced_tips": sorted(actual_tips),
        }
        ambient_rows.append(ambient_row)
        if not ambient_row["selected"]:
            continue

        algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
        cartan = algebra.cartan_matrix()
        assert cartan is not None and determinant(cartan) == -1
        direct_certificates = recurring_simple_certificates(quotient)
        opposite_certificates = recurring_simple_certificates(quotient.opposite())
        inhomogeneous = any(
            coefficient and len(tip) != len(tail)
            for coefficient, (tip, tail) in zip(values, coordinates, strict=True)
        )
        selected_rows.append(
            {
                "parameter_values": list(values),
                "reduced_relations": [str(relation) for relation in reduced_relations],
                "dimension": int(dimension_value),
                "loewy_length": quotient.loewy_length,
                "cartan_matrix": cartan,
                "cartan_determinant": determinant(cartan),
                "genuinely_inhomogeneous": inhomogeneous,
                "direct_omega2_certificates": direct_certificates,
                "opposite_omega2_certificates": opposite_certificates,
                "killed_by_omega2_in_both_orientations": bool(
                    direct_certificates and opposite_certificates
                ),
                "recurrence_free_in_both_orientations": not (
                    direct_certificates or opposite_certificates
                ),
            }
        )
    return {
        "forward_arrow_count": forward_count,
        "backward_arrow_count": backward_count,
        "dimension": seed_row["dimension"],
        "loewy_length": seed_row["loewy_length"],
        "cartan_matrix": seed_row["cartan_matrix"],
        "coordinate_count": len(coordinates),
        "minimal_tips": seed_row["minimal_tips"],
        "normal_signature": seed_row["normal_signature"],
        "tail_coordinates": seed_row["tail_coordinates"],
        "ambient_parameter_points": len(ambient_rows),
        "fixed_tip_points": sum(row["fixed_tip"] for row in ambient_rows),
        "admissible_fixed_tip_points": len(selected_rows),
        "genuinely_inhomogeneous_points": sum(
            row["genuinely_inhomogeneous"] for row in selected_rows
        ),
        "recurrence_free_inhomogeneous_survivors": sum(
            row["genuinely_inhomogeneous"]
            and row["recurrence_free_in_both_orientations"]
            for row in selected_rows
        ),
        "ambient_rows": ambient_rows,
        "selected_rows": selected_rows,
    }


def public_seed_row(row):
    return {key: value for key, value in row.items() if not key.startswith("_")}


def grouped_counts(cells, selector):
    rows = []
    keys = sorted({selector(cell) for cell in cells})
    for key in keys:
        selected = [cell for cell in cells if selector(cell) == key]
        rows.append(
            {
                "key": key,
                "cells": len(selected),
                "ambient_parameter_points": sum(
                    cell["ambient_parameter_points"] for cell in selected
                ),
                "fixed_tip_points": sum(cell["fixed_tip_points"] for cell in selected),
                "admissible_fixed_tip_points": sum(
                    cell["admissible_fixed_tip_points"] for cell in selected
                ),
                "genuinely_inhomogeneous_points": sum(
                    cell["genuinely_inhomogeneous_points"] for cell in selected
                ),
                "recurrence_free_inhomogeneous_survivors": sum(
                    cell["recurrence_free_inhomogeneous_survivors"] for cell in selected
                ),
            }
        )
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    enumeration_summaries, seed_orbits = enumerate_seed_orbits()
    qpa_seed_rows = [seed_qpa_row(seed) for seed in seed_orbits]
    expected_seed_omega2 = {
        "1x2": (3, 3, 3, 0),
        "1x3": (10, 10, 10, 0),
        "1x4": (8, 8, 8, 0),
        "2x2": (127, 125, 122, 2),
    }
    seed_omega2_rows = []
    for quiver_type, expected in expected_seed_omega2.items():
        rows = [
            row
            for row in qpa_seed_rows
            if f"{row['forward_arrow_count']}x{row['backward_arrow_count']}"
            == quiver_type
        ]
        summary = {
            "quiver_type": quiver_type,
            "seeds": len(rows),
            "direct_recurrence": sum(
                bool(row["direct_omega2_certificates"]) for row in rows
            ),
            "opposite_recurrence": sum(
                bool(row["opposite_omega2_certificates"]) for row in rows
            ),
            "killed_in_either_orientation": sum(
                row["killed_by_omega2_in_either_orientation"] for row in rows
            ),
            "survive_both_orientations": sum(
                row["survives_omega2_in_both_orientations"] for row in rows
            ),
        }
        assert (
            summary["seeds"],
            summary["direct_recurrence"],
            summary["opposite_recurrence"],
            summary["survive_both_orientations"],
        ) == expected
        seed_omega2_rows.append(summary)

    small_cells = [
        coefficient_cell(row) for row in qpa_seed_rows if row["coordinate_count"] <= 3
    ]
    assert len(small_cells) == 12
    small_totals = {
        "cells": len(small_cells),
        "ambient_parameter_points": sum(
            cell["ambient_parameter_points"] for cell in small_cells
        ),
        "fixed_tip_points": sum(cell["fixed_tip_points"] for cell in small_cells),
        "admissible_fixed_tip_points": sum(
            cell["admissible_fixed_tip_points"] for cell in small_cells
        ),
        "genuinely_inhomogeneous_points": sum(
            cell["genuinely_inhomogeneous_points"] for cell in small_cells
        ),
        "recurrence_free_inhomogeneous_survivors": sum(
            cell["recurrence_free_inhomogeneous_survivors"] for cell in small_cells
        ),
    }
    assert small_totals == {
        "cells": 12,
        "ambient_parameter_points": 56,
        "fixed_tip_points": 40,
        "admissible_fixed_tip_points": 28,
        "genuinely_inhomogeneous_points": 1,
        "recurrence_free_inhomogeneous_survivors": 0,
    }

    omega2_survivor_seeds = [
        row for row in qpa_seed_rows if row["survives_omega2_in_both_orientations"]
    ]
    assert len(omega2_survivor_seeds) == 2
    survivor_cells = [coefficient_cell(row) for row in omega2_survivor_seeds]
    survivor_totals = {
        "cells": len(survivor_cells),
        "ambient_parameter_points": sum(
            cell["ambient_parameter_points"] for cell in survivor_cells
        ),
        "fixed_tip_points": sum(cell["fixed_tip_points"] for cell in survivor_cells),
        "admissible_fixed_tip_points": sum(
            cell["admissible_fixed_tip_points"] for cell in survivor_cells
        ),
        "genuinely_inhomogeneous_points": sum(
            cell["genuinely_inhomogeneous_points"] for cell in survivor_cells
        ),
        "recurrence_free_points": sum(
            row["recurrence_free_in_both_orientations"]
            for cell in survivor_cells
            for row in cell["selected_rows"]
        ),
    }
    assert survivor_totals == {
        "cells": 2,
        "ambient_parameter_points": 512,
        "fixed_tip_points": 20,
        "admissible_fixed_tip_points": 8,
        "genuinely_inhomogeneous_points": 0,
        "recurrence_free_points": 8,
    }

    result = {
        "schema": "cartan-two-point-monomial-seed-frontier-gf2-v1",
        "engine": "qpa-rust Python binding",
        "engine_version": version("qpa-rust"),
        "field": "GF(2)",
        "module_side": "right",
        "path_product_convention": "left to right",
        "path_order": "length, then left lexicographic",
        "dimension_bound": DIMENSION_BOUND,
        "normal_quadratic_layer": "nonempty",
        "quiver_types": [
            {"forward_arrows": p, "backward_arrows": q} for p, q in QUIVER_TYPES
        ],
        "enumeration_summaries": enumeration_summaries,
        "seed_omega2_summary": seed_omega2_rows,
        "seed_orbits": [public_seed_row(row) for row in qpa_seed_rows],
        "coordinate_at_most_three": {
            "totals": small_totals,
            "by_quiver": grouped_counts(
                small_cells,
                lambda cell: (
                    f"{cell['forward_arrow_count']}x{cell['backward_arrow_count']}"
                ),
            ),
            "by_coordinate_count": grouped_counts(
                small_cells, lambda cell: cell["coordinate_count"]
            ),
            "cells": small_cells,
        },
        "omega2_survivor_cells": {
            "totals": survivor_totals,
            "cells": survivor_cells,
        },
        "reproduction_command": (
            "uv run python experiments/cartan-determinant-counterexample/"
            "two-point-monomial-seed-frontier-gf2-python-qpa.py "
            f"--output {args.output}"
        ),
    }
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(
        json.dumps(
            {
                "seed_orbits": len(qpa_seed_rows),
                "seed_survivors_after_both_omega2_orientations": len(
                    omega2_survivor_seeds
                ),
                "coordinate_at_most_three": small_totals,
                "omega2_survivor_cells": survivor_totals,
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
