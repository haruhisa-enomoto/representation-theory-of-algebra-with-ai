#!/usr/bin/env python3
"""Close the two-vertex quadratic-subspace CDC strata at J^4 and J^5."""

from __future__ import annotations

import argparse
import itertools
import json
from collections import Counter
from importlib.metadata import version
from pathlib import Path

import qpa


ARROWS = (
    ("v0", "v1", "a"),
    ("v0", "v1", "b"),
    ("v1", "v0", "c"),
    ("v1", "v0", "d"),
)


def matrix(mask):
    return (
        (mask >> 0 & 1, mask >> 1 & 1),
        (mask >> 2 & 1, mask >> 3 & 1),
    )


def matrix_mask(value):
    return sum(
        value[row][column] << (2 * row + column)
        for row in range(2)
        for column in range(2)
    )


def matrix_product(left, right):
    return tuple(
        tuple(
            sum(
                left[row][middle] * right[middle][column]
                for middle in range(2)
            )
            % 2
            for column in range(2)
        )
        for row in range(2)
    )


def transpose(value):
    return tuple(
        tuple(value[column][row] for column in range(2))
        for row in range(2)
    )


def determinant_mod_two(value):
    return (
        value[0][0] * value[1][1]
        + value[0][1] * value[1][0]
    ) % 2


GL2 = tuple(
    matrix(mask) for mask in range(16) if determinant_mod_two(matrix(mask))
)


def transform_mask(mask, left, right):
    return matrix_mask(
        matrix_product(matrix_product(left, matrix(mask)), transpose(right))
    )


def subspace_basis(space):
    basis = []
    span = {0}
    for mask in sorted(space - {0}):
        if mask in span:
            continue
        basis.append(mask)
        span |= {value ^ mask for value in tuple(span)}
    assert span == set(space)
    return basis


def subspace_dimension(space):
    size = len(space)
    assert size > 0 and size & (size - 1) == 0
    return size.bit_length() - 1


def all_subspaces():
    spaces = {frozenset((0,)), frozenset(range(16))}
    spaces |= {frozenset((0, mask)) for mask in range(1, 16)}
    spaces |= {
        frozenset((0, first, second, first ^ second))
        for first, second in itertools.combinations(range(1, 16), 2)
    }
    spaces |= {
        frozenset(
            mask
            for mask in range(16)
            if (mask & functional).bit_count() % 2 == 0
        )
        for functional in range(1, 16)
    }
    assert len(spaces) == 67
    assert Counter(subspace_dimension(space) for space in spaces) == {
        0: 1,
        1: 15,
        2: 35,
        3: 15,
        4: 1,
    }
    return sorted(
        spaces,
        key=lambda space: (subspace_dimension(space), tuple(sorted(space))),
    )


def orbit_representatives():
    spaces = all_subspaces()
    unseen = {(left, right) for left in spaces for right in spaces}
    rows = []
    while unseen:
        representative = min(
            unseen,
            key=lambda pair: (
                tuple(sorted(pair[0])),
                tuple(sorted(pair[1])),
            ),
        )
        orbit = {
            (
                frozenset(
                    transform_mask(mask, left_change, right_change)
                    for mask in representative[0]
                ),
                frozenset(
                    transform_mask(mask, right_change, left_change)
                    for mask in representative[1]
                ),
            )
            for left_change, right_change in itertools.product(GL2, repeat=2)
        }
        unseen -= orbit
        rows.append((representative[0], representative[1], len(orbit)))
    assert len(rows) == 238
    assert sum(orbit_size for _, _, orbit_size in rows) == 67**2
    return rows


def paths(parent, length):
    current = [
        (name, target, parent.generator(name)) for _, target, name in ARROWS
    ]
    for _ in range(1, length):
        current = [
            (word + name, target, element * parent.generator(name))
            for word, middle, element in current
            for source, target, name in ARROWS
            if middle == source
        ]
    return dict((word, element) for word, _, element in current)


def relation(path_list, mask):
    answer = None
    for index, path in enumerate(path_list):
        if mask >> index & 1:
            answer = path if answer is None else answer + path
    assert answer is not None
    return answer


def build(left_space, right_space, truncation):
    parent = qpa.PathAlgebra(
        qpa.Field.prime(2),
        qpa.Quiver(["v0", "v1"], list(ARROWS)),
    )
    table2 = paths(parent, 2)
    left_paths = [table2[word] for word in ("ac", "ad", "bc", "bd")]
    right_paths = [table2[word] for word in ("ca", "cb", "da", "db")]
    relations = [
        relation(left_paths, mask) for mask in subspace_basis(left_space)
    ]
    relations += [
        relation(right_paths, mask) for mask in subspace_basis(right_space)
    ]
    relations += list(paths(parent, truncation).values())
    return parent.quotient(relations)


def determinant(matrix_value):
    return (
        matrix_value[0][0] * matrix_value[1][1]
        - matrix_value[0][1] * matrix_value[1][0]
    )


def recurrence_certificates(quotient):
    rows = []
    for simple_index, simple in enumerate(quotient.simple_modules()):
        if simple.is_projective:
            continue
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
                "second_syzygy_dimension_vector": list(
                    second_syzygy.dimension_vector
                ),
                "summand_dimension_vectors": [
                    list(part.dimension_vector) for part in parts
                ],
                "simple_summand_multiplicity": multiplicity,
            }
        )
    return rows


def analyze_stratum(representatives, truncation):
    rows = []
    for orbit, (left_space, right_space, orbit_size) in enumerate(
        representatives
    ):
        quotient = build(left_space, right_space, truncation)
        algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
        cartan = algebra.cartan_matrix()
        assert cartan is not None
        cartan_determinant = determinant(cartan)
        row = {
            "orbit": orbit,
            "orbit_size": orbit_size,
            "left_relation_dimension": subspace_dimension(left_space),
            "right_relation_dimension": subspace_dimension(right_space),
            "left_basis_masks_ac_ad_bc_bd": subspace_basis(left_space),
            "right_basis_masks_ca_cb_da_db": subspace_basis(right_space),
            "algebra_dimension": int(quotient.dimension()),
            "cartan_matrix": cartan,
            "cartan_determinant": cartan_determinant,
        }
        if cartan_determinant == -1:
            recurrences = recurrence_certificates(quotient)
            row["second_syzygy_recurrences"] = recurrences
            row["certified_infinite_global_dimension"] = bool(recurrences)
            row["unresolved_global_dimension"] = not recurrences
        rows.append(row)

    distribution = Counter(row["cartan_determinant"] for row in rows)
    result = {
        "loewy_truncation": truncation,
        "raw_presentations": 67**2,
        "coupled_gl2_orbits": len(rows),
        "cartan_determinant_distribution": {
            str(key): value for key, value in sorted(distribution.items())
        },
        "determinant_minus_one_orbits": sum(
            row["cartan_determinant"] == -1 for row in rows
        ),
        "certified_infinite_global_dimension_minus_one_orbits": sum(
            row.get("certified_infinite_global_dimension") is True
            for row in rows
        ),
        "unresolved_minus_one_orbits": sum(
            row.get("unresolved_global_dimension") is True for row in rows
        ),
        "rows": rows,
    }
    expected_minus_one = {4: 20, 5: 12}[truncation]
    assert result["determinant_minus_one_orbits"] == expected_minus_one
    assert (
        result["certified_infinite_global_dimension_minus_one_orbits"]
        == expected_minus_one
    )
    assert result["unresolved_minus_one_orbits"] == 0
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    representatives = orbit_representatives()
    strata = [
        analyze_stratum(representatives, truncation)
        for truncation in (4, 5)
    ]
    result = {
        "schema": "cartan-two-vertex-quadratic-subspaces-v1",
        "engine": "qpa-rust Python binding",
        "engine_version": version("qpa-rust"),
        "field": "GF(2)",
        "module_side": "right",
        "quiver": "a,b:v0->v1 and c,d:v1->v0",
        "relation_scope": (
            "arbitrary GF(2) subspaces of the four quadratic paths at "
            "each vertex, plus every path of length L"
        ),
        "relation_basis_orders": {
            "left": ["ac", "ad", "bc", "bd"],
            "right": ["ca", "cb", "da", "db"],
        },
        "equivalence": "coupled GL(2,2) arrow-basis action",
        "strata": strata,
        "totals": {
            "raw_presentations": sum(
                stratum["raw_presentations"] for stratum in strata
            ),
            "coupled_gl2_orbits": sum(
                stratum["coupled_gl2_orbits"] for stratum in strata
            ),
            "determinant_minus_one_orbits": sum(
                stratum["determinant_minus_one_orbits"] for stratum in strata
            ),
            "certified_infinite_global_dimension_minus_one_orbits": sum(
                stratum[
                    "certified_infinite_global_dimension_minus_one_orbits"
                ]
                for stratum in strata
            ),
            "unresolved_minus_one_orbits": sum(
                stratum["unresolved_minus_one_orbits"] for stratum in strata
            ),
        },
        "reproduction_command": (
            "uv run python experiments/cartan-determinant-counterexample/"
            "two-vertex-quadratic-subspaces-python-qpa.py "
            f"--output {args.output}"
        ),
    }
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result["totals"], sort_keys=True))


if __name__ == "__main__":
    main()
