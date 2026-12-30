#!/usr/bin/env python3
"""Exact quotient-Hom transition census for all nonstandard D6 partial generators."""

from __future__ import annotations

import argparse
import importlib.util
import json
import sys
import time
from collections import Counter, deque
from dataclasses import dataclass
from pathlib import Path

from sympy import Matrix


ROOT = Path(__file__).resolve().parents[3]
VERIFIER = (
    ROOT
    / "experiments/cartan-determinant-counterexample/"
    "rfs-d6-nonstandard-relative-minor-screen/verify.py"
)
PRIOR_DATA = (
    ROOT
    / "data/cartan-determinant-counterexample/"
    "nonstandard-rfs-d6-relative-minor-screen-gf2.json"
)
SPEC = importlib.util.spec_from_file_location("d6_existing_verifier", VERIFIER)
assert SPEC is not None and SPEC.loader is not None
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


SIZE = MODULE.RANK * MODULE.PERIOD
MESH_TO_STABLE = {
    0: 6, 1: 2, 2: 5, 3: 11, 4: 4, 5: 14,
    6: 8, 7: 12, 8: 7, 9: 15, 10: 3, 11: 13,
    12: 1, 13: 9, 14: 17, 15: 16, 16: 10, 17: 0,
}


def transformed_mask(mask: int, shift: int, swap: bool) -> int:
    answer = 0
    for value in range(SIZE):
        if not (mask >> value) & 1:
            continue
        p, i = divmod(value, MODULE.RANK)
        if swap and i in MODULE.FORK:
            i = sum(MODULE.FORK) - i
        answer |= 1 << MODULE.mesh_index(i, p + shift)
    return answer


def orbit(mask: int) -> tuple[int, ...]:
    return tuple(
        sorted(
            {
                transformed_mask(mask, shift, swap)
                for shift in range(MODULE.PERIOD)
                for swap in (False, True)
            }
        )
    )


def indices(mask: int) -> tuple[int, ...]:
    return tuple(index for index in range(SIZE) if mask >> index & 1)


def determinant_census():
    mesh = MODULE.mesh_matrix()
    representatives = []
    determinant_counts = Counter()
    minus_one_sizes = Counter()
    orbit_count = 0
    for mask in range(1, 1 << SIZE):
        images = orbit(mask)
        if mask != images[0]:
            continue
        orbit_count += 1
        subset = indices(mask)
        determinant = MODULE.principal_minor(mesh, subset)
        multiplicity = len(images)
        determinant_counts[determinant] += multiplicity
        if determinant == -1:
            representatives.append((subset, multiplicity))
            minus_one_sizes[len(subset)] += multiplicity
    return representatives, determinant_counts, minus_one_sizes, orbit_count


def scalar_to_bit(value) -> int:
    representative = getattr(value, "representative", value)
    return int(representative) & 1


def vector_bits(values) -> int:
    return sum(scalar_to_bit(value) << index for index, value in enumerate(values))


def reduced_basis(vectors) -> tuple[int, ...]:
    pivots: dict[int, int] = {}
    for original in vectors:
        value = int(original)
        while value:
            pivot = value.bit_length() - 1
            if pivot in pivots:
                value ^= pivots[pivot]
            else:
                pivots[pivot] = value
                break
    return tuple(pivots[pivot] for pivot in sorted(pivots, reverse=True))


@dataclass(frozen=True)
class PairFactorData:
    dimension: int
    projective_basis: tuple[int, ...]
    middle_bases: tuple[tuple[int, ...], ...]


def pair_factor_data(stable, source_index: int, target_index: int) -> PairFactorData:
    source = stable[source_index]
    target = stable[target_index]
    hom = source.hom_basis_with_coefficients_to(target)
    if hom is None:
        return PairFactorData(0, (), tuple(() for _ in stable))
    projective_vectors = []
    for morphism in source.hom_factoring_through_projectives_to(target):
        coordinates = hom.coefficients(morphism)
        assert coordinates is not None
        projective_vectors.append(vector_bits(coordinates))
    middle_bases = []
    for middle in stable:
        vectors = []
        for first in source.hom_basis_to(middle) or []:
            for second in middle.hom_basis_to(target) or []:
                coordinates = hom.coefficients(first.compose(second))
                assert coordinates is not None
                vectors.append(vector_bits(coordinates))
        middle_bases.append(reduced_basis(vectors))
    return PairFactorData(
        int(hom.dimension),
        reduced_basis(projective_vectors),
        tuple(middle_bases),
    )


def quotient_dimension(data: PairFactorData, selected_mask: int) -> int:
    vectors = list(data.projective_basis)
    for middle_index, basis in enumerate(data.middle_bases):
        if selected_mask >> middle_index & 1:
            vectors.extend(basis)
    return data.dimension - len(reduced_basis(vectors))


def matrix_rows(matrix: Matrix) -> tuple[tuple[int, ...], ...]:
    return tuple(
        tuple(int(matrix[row, column]) for column in range(matrix.cols))
        for row in range(matrix.rows)
    )


def shortest_directed_cycle_length(matrix: Matrix) -> int | None:
    adjacency = [
        [source for source in range(matrix.rows) if matrix[source, target] > 0]
        for target in range(matrix.cols)
    ]
    best = None
    for start in range(len(adjacency)):
        distance = [None] * len(adjacency)
        distance[start] = 0
        queue = deque([start])
        while queue:
            vertex = queue.popleft()
            if best is not None and distance[vertex] + 1 >= best:
                continue
            for successor in adjacency[vertex]:
                if successor == start:
                    best = distance[vertex] + 1
                    break
                if distance[successor] is None:
                    distance[successor] = distance[vertex] + 1
                    queue.append(successor)
    return best


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Verify every determinant-minus-one partial generator in the "
            "nonstandard representation-finite selfinjective D6 host."
        )
    )
    parser.add_argument(
        "--output",
        type=Path,
        help="write a compact machine-readable summary to this JSON path",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    started = time.perf_counter()
    representatives, determinant_counts, minus_one_sizes, orbit_count = (
        determinant_census()
    )
    assert orbit_count == 49183
    assert sum(determinant_counts.values()) == 2**SIZE - 1
    assert dict(sorted(determinant_counts.items())) == {
        -8: 3,
        -4: 84,
        -3: 3,
        -2: 549,
        -1: 5256,
        0: 45763,
        1: 174978,
        2: 29220,
        3: 1578,
        4: 4088,
        5: 141,
        6: 60,
        7: 3,
        8: 395,
        16: 21,
        32: 1,
    }
    assert dict(sorted(minus_one_sizes.items())) == {
        6: 18,
        7: 156,
        8: 564,
        9: 1107,
        10: 1398,
        11: 1146,
        12: 588,
        13: 171,
        14: 69,
        15: 33,
        16: 6,
    }
    print("negative_orbits", len(representatives), flush=True)
    quotient, algebra = MODULE.build_host()
    host_dimension = int(quotient.dimension())
    host_cartan = [
        [int(value) for value in row]
        for row in algebra.cartan_matrix()
    ]
    assert host_dimension == 10
    assert host_cartan == [[4, 2], [2, 2]]
    catalog = algebra.all_indec_modules_of_length_at_most(7)
    stable = [module for module in catalog if not module.is_projective]
    stable_catalog_indices = [
        index for index, module in enumerate(catalog) if not module.is_projective
    ]
    assert len(catalog) == 20 and len(stable) == SIZE
    assert sorted(MESH_TO_STABLE.values()) == list(range(SIZE))
    all_hom = Matrix(MODULE.hom_matrix(catalog))
    assert int(all_hom.det(method="domain-ge")) == 1
    mesh_catalog_indices = [
        stable_catalog_indices[MESH_TO_STABLE[index]] for index in range(SIZE)
    ]
    mesh = MODULE.mesh_matrix()
    assert all_hom.inv().extract(
        mesh_catalog_indices,
        mesh_catalog_indices,
    ) == mesh

    pair_data = []
    for source in range(SIZE):
        row = []
        for target in range(SIZE):
            row.append(pair_factor_data(stable, source, target))
        pair_data.append(tuple(row))
        print("precomputed_source", source, "elapsed", time.perf_counter() - started, flush=True)
    pair_data = tuple(pair_data)

    all_stable_mask = (1 << SIZE) - 1
    counts = Counter()
    quotient_determinants_orbits = Counter()
    quotient_determinants_labeled = Counter()
    cycle_lengths_orbits = Counter()
    cycle_lengths_labeled = Counter()
    acyclic = []
    for orbit_index, (representative, orbit_size) in enumerate(representatives):
        representative_mask = sum(1 << index for index in representative)
        orbit_masks = orbit(representative_mask)
        assert len(orbit_masks) == orbit_size
        orbit_quotient_determinants = set()
        orbit_cycle_lengths = set()
        for omitted_mesh_mask in orbit_masks:
            omitted_mesh = indices(omitted_mesh_mask)
            omitted_stable = tuple(MESH_TO_STABLE[index] for index in omitted_mesh)
            omitted_stable_mask = sum(1 << index for index in omitted_stable)
            selected_mask = all_stable_mask ^ omitted_stable_mask
            quotient_hom = Matrix(
                [
                    [
                        quotient_dimension(
                            pair_data[source][target], selected_mask
                        )
                        for target in omitted_stable
                    ]
                    for source in omitted_stable
                ]
            )
            mesh_block = mesh.extract(omitted_mesh, omitted_mesh)
            transition = (
                mesh_block * quotient_hom - Matrix.eye(len(omitted_mesh))
            )
            assert all(
                value >= 0 and value.denominator == 1 for value in transition
            )
            quotient_determinant = int(
                quotient_hom.det(method="domain-ge")
            )
            assert int(
                (Matrix.eye(len(omitted_mesh)) + transition).det(
                    method="domain-ge"
                )
            ) == -quotient_determinant
            cycle_length = shortest_directed_cycle_length(transition)
            if cycle_length is None:
                acyclic.append(
                    {
                        "omitted_mesh": omitted_mesh,
                        "quotient_hom": matrix_rows(quotient_hom),
                        "quotient_determinant": quotient_determinant,
                        "transition": matrix_rows(transition),
                    }
                )
                counts["acyclic_labeled_sets"] += 1
            else:
                cycle_lengths_labeled[cycle_length] += 1
                counts["cyclic_labeled_sets"] += 1
            quotient_determinants_labeled[quotient_determinant] += 1
            orbit_quotient_determinants.add(quotient_determinant)
            orbit_cycle_lengths.add(cycle_length)
        assert len(orbit_quotient_determinants) == 1
        assert len(orbit_cycle_lengths) == 1
        quotient_determinants_orbits[next(iter(orbit_quotient_determinants))] += 1
        cycle_length = next(iter(orbit_cycle_lengths))
        if cycle_length is None:
            counts["acyclic_orbits"] += 1
        else:
            cycle_lengths_orbits[cycle_length] += 1
            counts["cyclic_orbits"] += 1
        counts["orbits"] += 1
        counts["labeled_sets"] += orbit_size
        if (orbit_index + 1) % 100 == 0:
            print(
                "checked", orbit_index + 1,
                "acyclic_labeled_sets", counts["acyclic_labeled_sets"],
                "elapsed", time.perf_counter() - started,
                flush=True,
            )

    prior = json.loads(PRIOR_DATA.read_text())
    crosschecks = 0
    for row in prior["negative_omitted_six_factorizations"]:
        omitted = tuple(row["omitted_mesh_indices"])
        quotient_rows = tuple(tuple(values) for values in row["quotient_hom_matrix"])
        transition_rows = tuple(tuple(values) for values in row["relative_transition_matrix"])
        # The prior representatives need not be canonical under the all-subset
        # loop.  Recompute them directly using the same precomputed pair data.
        omitted_stable = tuple(MESH_TO_STABLE[index] for index in omitted)
        omitted_mask = sum(1 << index for index in omitted_stable)
        selected_mask = all_stable_mask ^ omitted_mask
        quotient_hom = Matrix(
            [
                [
                    quotient_dimension(pair_data[source][target], selected_mask)
                    for target in omitted_stable
                ]
                for source in omitted_stable
            ]
        )
        transition = mesh.extract(omitted, omitted) * quotient_hom - Matrix.eye(len(omitted))
        assert matrix_rows(quotient_hom) == quotient_rows
        assert matrix_rows(transition) == transition_rows
        crosschecks += 1

    print("counts", dict(counts))
    assert counts == {
        "orbits": 1048,
        "labeled_sets": 5256,
        "cyclic_orbits": 1048,
        "cyclic_labeled_sets": 5256,
    }
    assert dict(sorted(quotient_determinants_orbits.items())) == {1: 1047, 2: 1}
    assert dict(sorted(quotient_determinants_labeled.items())) == {1: 5253, 2: 3}
    assert dict(sorted(cycle_lengths_orbits.items())) == {1: 37, 2: 1011}
    assert dict(sorted(cycle_lengths_labeled.items())) == {1: 189, 2: 5067}
    assert crosschecks == 5 and not acyclic
    print("determinant_counts", dict(sorted(determinant_counts.items())))
    print("minus_one_sizes", dict(sorted(minus_one_sizes.items())))
    print(
        "quotient_determinants_orbits",
        dict(sorted(quotient_determinants_orbits.items())),
    )
    print(
        "quotient_determinants_labeled",
        dict(sorted(quotient_determinants_labeled.items())),
    )
    print("cycle_lengths_orbits", dict(sorted(cycle_lengths_orbits.items())))
    print("cycle_lengths_labeled", dict(sorted(cycle_lengths_labeled.items())))
    print("prior_omitted_six_crosschecks", crosschecks)
    print("acyclic", acyclic)
    elapsed_seconds = time.perf_counter() - started
    print("elapsed_seconds", elapsed_seconds)

    summary = {
        "schema": "nonstandard-rfs-d6-all-partial-generators-v1",
        "qpa_port_commit": MODULE.qpa.PORT_GIT_COMMIT,
        "field": "GF(2)",
        "module_side": "right modules",
        "path_convention": "products are composed left to right",
        "host": {
            "presentation": "Asashiba nonstandard RFS type (D6,1/3,1)",
            "vertices": ["v1", "v2"],
            "arrows": ["a1:v2->v1", "a2:v1->v2", "b:v1->v1"],
            "relations": [
                "a2*a1-b^2",
                "a1*a2*a1",
                "a2*a1*a2",
                "a1*a2-a1*b*a2",
            ],
            "dimension": host_dimension,
            "cartan_matrix": host_cartan,
            "stable_ar_quiver": "Z D6 / <tau^3>",
            "indecomposable_modules": len(catalog),
            "indecomposable_projectives": len(catalog) - len(stable),
            "stable_indecomposable_modules": len(stable),
        },
        "scope": {
            "objects": (
                "all basic partial generators N containing both indecomposable "
                "projectives and any subset of the 18 stable indecomposables"
            ),
            "nonempty_omitted_stable_sets": 2**SIZE - 1,
            "full_generator_checked_separately": True,
            "full_generator_cartan_determinant": 1,
            "symmetry_group": "C3 x C2 (translation x fork exchange)",
            "all_nonempty_omitted_orbits": orbit_count,
        },
        "exact_checks": {
            "full_hom_matrix_determinant": int(all_hom.det(method="domain-ge")),
            "stable_inverse_block_equals_mesh_matrix": True,
            "mesh_matrix_determinant": int(mesh.det(method="domain-ge")),
            "factorization": "I+F=R[J,J]D",
            "transition_matrices_entrywise_nonnegative": True,
            "all_determinant_minus_one_labeled_sets_checked_directly": True,
            "prior_omitted_six_orbit_crosschecks": crosschecks,
        },
        "determinant_distribution_nonempty_omitted_sets": {
            str(key): value for key, value in sorted(determinant_counts.items())
        },
        "determinant_minus_one": {
            "labeled_sets": counts["labeled_sets"],
            "orbit_representatives": counts["orbits"],
            "omitted_size_distribution_labeled_sets": {
                str(key): value for key, value in sorted(minus_one_sizes.items())
            },
            "quotient_hom_determinant_distribution_orbits": {
                str(key): value
                for key, value in sorted(quotient_determinants_orbits.items())
            },
            "quotient_hom_determinant_distribution_labeled_sets": {
                str(key): value
                for key, value in sorted(quotient_determinants_labeled.items())
            },
            "shortest_directed_cycle_length_distribution_orbits": {
                str(key): value
                for key, value in sorted(cycle_lengths_orbits.items())
            },
            "shortest_directed_cycle_length_distribution_labeled_sets": {
                str(key): value
                for key, value in sorted(cycle_lengths_labeled.items())
            },
            "cyclic_transition_orbits": counts["cyclic_orbits"],
            "acyclic_transition_orbits": counts["acyclic_orbits"],
            "cyclic_transition_labeled_sets": counts["cyclic_labeled_sets"],
            "acyclic_transition_labeled_sets": counts["acyclic_labeled_sets"],
        },
        "conclusion": (
            "Every determinant-minus-one basic partial generator containing "
            "both projectives has a nonnilpotent relative transition matrix, "
            "so its endomorphism algebra has infinite global dimension."
        ),
        "elapsed_seconds": elapsed_seconds,
    }
    if args.output is not None:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(
            json.dumps(summary, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        print("summary_json", args.output)


if __name__ == "__main__":
    main()
