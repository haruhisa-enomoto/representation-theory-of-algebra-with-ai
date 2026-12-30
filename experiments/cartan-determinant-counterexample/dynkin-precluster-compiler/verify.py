#!/usr/bin/env python3
"""Exhaust Dynkin/RFS precluster compilers over GF(2)."""

from __future__ import annotations

import argparse
import json
import math
import platform
import subprocess
import sys
from collections import Counter
from itertools import combinations
from pathlib import Path

import qpa


PRIME = 2


def preprojective_a(size: int):
    vertices = [f"v{index}" for index in range(size)]
    arrows = []
    for index in range(size - 1):
        arrows.extend(
            [
                (vertices[index], vertices[index + 1], f"a{index}"),
                (vertices[index + 1], vertices[index], f"b{index}"),
            ]
        )
    parent = qpa.PathAlgebra(qpa.Field.prime(PRIME), qpa.Quiver(vertices, arrows))
    relations = [parent.generator("a0") * parent.generator("b0")]
    for index in range(1, size - 1):
        relations.append(
            parent.generator(f"b{index - 1}") * parent.generator(f"a{index - 1}")
            - parent.generator(f"a{index}") * parent.generator(f"b{index}")
        )
    relations.append(
        parent.generator(f"b{size - 2}") * parent.generator(f"a{size - 2}")
    )
    return qpa.QuiverAlgebra.from_quotient_algebra(parent.quotient(relations))


def trivial_dynkin(kind: str, size: int):
    if kind == "A":
        edges = [(index, index + 1) for index in range(size - 1)]
    elif kind == "D":
        assert size >= 4
        edges = [(index, index + 1) for index in range(size - 3)]
        edges.extend([(size - 3, size - 2), (size - 3, size - 1)])
    elif kind == "E":
        assert size in (6, 7)
        edges = [(index, index + 1) for index in range(size - 2)]
        edges.append((2, size - 1))
    else:
        raise ValueError(kind)

    adjacency = [[] for _ in range(size)]
    for left, right in edges:
        adjacency[left].append(right)
        adjacency[right].append(left)
    color: list[int | None] = [None] * size
    color[0] = 0
    stack = [0]
    while stack:
        vertex = stack.pop()
        for neighbor in adjacency[vertex]:
            if color[neighbor] is None:
                color[neighbor] = 1 - color[vertex]  # type: ignore[operator]
                stack.append(neighbor)
            else:
                assert color[neighbor] != color[vertex]

    vertices = [f"v{index}" for index in range(size)]
    arrows = []
    for number, (left, right) in enumerate(edges):
        source, target = (left, right) if color[left] == 0 else (right, left)
        arrows.append((vertices[source], vertices[target], f"a{number}"))
    hereditary = qpa.QuiverAlgebra.from_path_algebra(
        qpa.PathAlgebra(qpa.Field.prime(PRIME), qpa.Quiver(vertices, arrows))
    )
    trivial = hereditary.trivial_extension()
    assert trivial is not None
    return trivial


def nonstandard_d6():
    quiver = qpa.Quiver(
        ["v1", "v2"],
        [("v2", "v1", "a1"), ("v1", "v2", "a2"), ("v1", "v1", "b")],
    )
    parent = qpa.PathAlgebra(qpa.Field.prime(PRIME), quiver)
    a1 = parent.generator("a1")
    a2 = parent.generator("a2")
    b = parent.generator("b")
    relations = [
        a2 * a1 - b * b,
        a1 * a2 * a1,
        a2 * a1 * a2,
        a1 * a2 - a1 * b * a2,
    ]
    return qpa.QuiverAlgebra.from_quotient_algebra(parent.quotient(relations))


def mobius(p: int):
    """Asashiba's canonical Mobius algebra M_(p,1), type (A_(2p+1),1,2)."""

    vertices = [
        "x",
        *(f"a{index}" for index in range(1, p + 1)),
        *(f"b{index}" for index in range(1, p + 1)),
    ]
    arrows = []
    for prefix, letter in (("alpha", "a"), ("beta", "b")):
        chain = ["x", *(f"{letter}{index}" for index in range(1, p + 1)), "x"]
        arrows.extend(
            (chain[index], chain[index + 1], f"{prefix}{index}")
            for index in range(p + 1)
        )
    parent = qpa.PathAlgebra(qpa.Field.prime(PRIME), qpa.Quiver(vertices, arrows))
    alpha = [parent.generator(f"alpha{index}") for index in range(p + 1)]
    beta = [parent.generator(f"beta{index}") for index in range(p + 1)]
    alpha_cycle = alpha[0]
    beta_cycle = beta[0]
    for index in range(1, p + 1):
        alpha_cycle *= alpha[index]
        beta_cycle *= beta[index]
    relations = [
        alpha_cycle - beta_cycle,
        alpha[p] * alpha[0],
        beta[p] * beta[0],
    ]
    relations = parent.add_nth_power_to_relations(relations, p + 2)
    return qpa.QuiverAlgebra.from_quotient_algebra(parent.quotient(relations))


def twisted_d(size: int):
    """Asashiba's standard representative of type (D_n,1,2)."""

    assert size >= 4
    long_length = size - 2
    vertices = [
        "x",
        *(f"a{index}" for index in range(1, long_length)),
        "b",
        "c",
    ]
    alpha_chain = [
        "x",
        *(f"a{index}" for index in range(1, long_length)),
        "x",
    ]
    arrows = [
        *(
            (alpha_chain[index], alpha_chain[index + 1], f"alpha{index}")
            for index in range(long_length)
        ),
        ("x", "b", "beta0"),
        ("b", "x", "beta1"),
        ("x", "c", "gamma0"),
        ("c", "x", "gamma1"),
    ]
    parent = qpa.PathAlgebra(qpa.Field.prime(PRIME), qpa.Quiver(vertices, arrows))
    alpha = [parent.generator(f"alpha{index}") for index in range(long_length)]
    beta0 = parent.generator("beta0")
    beta1 = parent.generator("beta1")
    gamma0 = parent.generator("gamma0")
    gamma1 = parent.generator("gamma1")
    alpha_cycle = alpha[0]
    for arrow in alpha[1:]:
        alpha_cycle *= arrow
    relations = [
        alpha_cycle - beta0 * beta1,
        beta0 * beta1 - gamma0 * gamma1,
        alpha[-1] * beta0,
        alpha[-1] * gamma0,
        beta1 * alpha[0],
        gamma1 * alpha[0],
        beta1 * beta0,
        gamma1 * gamma0,
        beta0 * beta1 * gamma0,
        gamma0 * gamma1 * beta0,
        beta1 * gamma0 * gamma1,
        gamma1 * beta0 * beta1,
    ]
    for start in range(long_length):
        path = alpha[start]
        for offset in range(1, long_length + 1):
            path *= alpha[(start + offset) % long_length]
        relations.append(path)
    return qpa.QuiverAlgebra.from_quotient_algebra(parent.quotient(relations))


def twisted_d4_torsion_three():
    """Asashiba's standard representative of type (D4,1,3)."""

    quiver = qpa.Quiver(
        ["x", "a", "b", "c"],
        [
            ("x", "a", "alpha0"),
            ("a", "x", "alpha1"),
            ("x", "b", "beta0"),
            ("b", "x", "beta1"),
            ("x", "c", "gamma0"),
            ("c", "x", "gamma1"),
        ],
    )
    parent = qpa.PathAlgebra(qpa.Field.prime(PRIME), quiver)
    a0 = parent.generator("alpha0")
    a1 = parent.generator("alpha1")
    b0 = parent.generator("beta0")
    b1 = parent.generator("beta1")
    c0 = parent.generator("gamma0")
    c1 = parent.generator("gamma1")
    relations = [
        a0 * a1 - b0 * b1,
        b0 * b1 - c0 * c1,
        a1 * a0,
        a1 * c0,
        b1 * a0,
        b1 * b0,
        c1 * b0,
        c1 * c0,
    ]
    relations = parent.add_nth_power_to_relations(relations, 3)
    return qpa.QuiverAlgebra.from_quotient_algebra(parent.quotient(relations))


def twisted_e6():
    """Asashiba's standard representative of type (E6,1,2)."""

    vertices = ["x", "a1", "a2", "b1", "b2", "c"]
    arrows = [
        ("x", "a1", "alpha0"),
        ("a1", "a2", "alpha1"),
        ("a2", "x", "alpha2"),
        ("x", "b1", "beta0"),
        ("b1", "b2", "beta1"),
        ("b2", "x", "beta2"),
        ("x", "c", "gamma0"),
        ("c", "x", "gamma1"),
    ]
    parent = qpa.PathAlgebra(qpa.Field.prime(PRIME), qpa.Quiver(vertices, arrows))
    alpha = [parent.generator(f"alpha{index}") for index in range(3)]
    beta = [parent.generator(f"beta{index}") for index in range(3)]
    gamma = [parent.generator(f"gamma{index}") for index in range(2)]
    relations = [
        alpha[0] * alpha[1] * alpha[2] - beta[0] * beta[1] * beta[2],
        beta[0] * beta[1] * beta[2] - gamma[0] * gamma[1],
        gamma[1] * alpha[0],
        gamma[1] * beta[0],
        alpha[2] * gamma[0],
        beta[2] * gamma[0],
        alpha[2] * alpha[0],
        beta[2] * beta[0],
        gamma[0] * gamma[1] * gamma[0],
        gamma[1] * gamma[0] * gamma[1],
    ]
    relations = parent.add_nth_power_to_relations(relations, 4)
    return qpa.QuiverAlgebra.from_quotient_algebra(parent.quotient(relations))


def class_index(modules, candidate) -> int | None:
    return next(
        (
            index
            for index, module in enumerate(modules)
            if module.dimension_vector == candidate.dimension_vector
            and module.isomorphic_to(candidate)
        ),
        None,
    )


def stable_catalog(quotient, expected_count: int):
    """Traverse the connected stable AR quiver from all simples."""

    modules = [
        module for module in quotient.simple_modules() if not module.is_projective
    ]
    cursor = 0
    while cursor < len(modules):
        for morphism in modules[cursor].irreducible_morphisms_starting_in():
            target = morphism.range
            if not target.is_projective and class_index(modules, target) is None:
                modules.append(target)
        cursor += 1
        assert len(modules) <= expected_count
    assert len(modules) == expected_count
    return modules


def modular_rank(vectors: list[list[int]]) -> int:
    work = [[value % PRIME for value in vector] for vector in vectors]
    if not work:
        return 0
    row = 0
    for column in range(len(work[0])):
        pivot = next(
            (index for index in range(row, len(work)) if work[index][column]),
            None,
        )
        if pivot is None:
            continue
        work[row], work[pivot] = work[pivot], work[row]
        inverse = pow(work[row][column], -1, PRIME)
        work[row] = [(inverse * value) % PRIME for value in work[row]]
        for index in range(len(work)):
            if index == row or not work[index][column]:
                continue
            scalar = work[index][column]
            work[index] = [
                (left - scalar * right) % PRIME
                for left, right in zip(work[index], work[row])
            ]
        row += 1
        if row == len(work):
            break
    return row


def stable_hom_dimension(source, target) -> int:
    hom = source.hom_basis_with_coefficients_to(target)
    if hom is None:
        return 0
    vectors = []
    for morphism in source.hom_factoring_through_projectives_to(target):
        coordinates = hom.coefficients(morphism)
        assert coordinates is not None
        vectors.append([value.representative % PRIME for value in coordinates])
    return hom.dimension - modular_rank(vectors)


def permutation_orbits(permutation: list[int]) -> list[tuple[int, ...]]:
    unseen = set(range(len(permutation)))
    answer = []
    while unseen:
        value = min(unseen)
        orbit = []
        while value in unseen:
            unseen.remove(value)
            orbit.append(value)
            value = permutation[value]
        assert value == orbit[0]
        answer.append(tuple(orbit))
    return answer


def permutation_order(permutation: list[int]) -> int:
    return math.lcm(*(len(orbit) for orbit in permutation_orbits(permutation)))


def independent_masks(conflicts: list[int]) -> list[int]:
    answer = []

    def visit(available: int, chosen: int) -> None:
        if not available:
            answer.append(chosen)
            return
        bit = available & -available
        index = bit.bit_length() - 1
        visit(available ^ bit, chosen)
        visit(available & ~bit & ~conflicts[index], chosen | bit)

    visit((1 << len(conflicts)) - 1, 0)
    return answer


def determinant(matrix: list[list[int]]) -> int:
    size = len(matrix)
    if size == 0:
        return 1
    work = [row[:] for row in matrix]
    sign = 1
    previous = 1
    for pivot_index in range(size - 1):
        pivot_row = next(
            (row for row in range(pivot_index, size) if work[row][pivot_index]),
            None,
        )
        if pivot_row is None:
            return 0
        if pivot_row != pivot_index:
            work[pivot_index], work[pivot_row] = work[pivot_row], work[pivot_index]
            sign = -sign
        pivot = work[pivot_index][pivot_index]
        for row in range(pivot_index + 1, size):
            for column in range(pivot_index + 1, size):
                numerator = (
                    work[row][column] * pivot
                    - work[row][pivot_index] * work[pivot_index][column]
                )
                assert numerator % previous == 0
                work[row][column] = numerator // previous
        previous = pivot
    return sign * work[-1][-1]


def principal_determinant(matrix: list[list[int]], indices: tuple[int, ...]) -> int:
    return determinant([[matrix[row][column] for column in indices] for row in indices])


def screen(
    label: str,
    algebra,
    expected_stable: int,
    expected_omega: int,
    expected_nontrivial: int,
):
    quotient = algebra.quotient_algebra
    assert quotient is not None
    projectives = list(quotient.indecomposable_projectives())
    assert all(module.is_injective for module in projectives)
    stable = stable_catalog(quotient, expected_stable)

    omega = [class_index(stable, module.first_syzygy()) for module in stable]
    tau = [class_index(stable, module.d_tr()) for module in stable]
    assert None not in omega and None not in tau
    omega = [int(value) for value in omega]
    tau = [int(value) for value in tau]
    omega_order = permutation_order(omega)
    assert omega_order == expected_omega

    stable_hom = [[stable_hom_dimension(x, y) for y in stable] for x in stable]
    all_modules = [*projectives, *stable]
    all_hom = [
        [len(source.hom_basis_to(target) or []) for target in all_modules]
        for source in all_modules
    ]
    omega_powers = [list(range(len(stable)))]
    for _ in range(omega_order):
        omega_powers.append([omega[value] for value in omega_powers[-1]])

    degree_records = []
    total_nontrivial = 0
    output_determinants = Counter()
    for n in range(2, omega_order + 1):
        tau_n = [tau[omega_powers[n - 1][value]] for value in range(len(stable))]
        raw_orbits = permutation_orbits(tau_n)

        def ext_conflict(first: tuple[int, ...], second: tuple[int, ...]) -> bool:
            return any(
                stable_hom[omega_powers[degree][source]][target]
                for degree in range(1, n)
                for source in first
                for target in second
            )

        valid = [orbit for orbit in raw_orbits if not ext_conflict(orbit, orbit)]
        conflicts = [0] * len(valid)
        for left, right in combinations(range(len(valid)), 2):
            if ext_conflict(valid[left], valid[right]) or ext_conflict(
                valid[right], valid[left]
            ):
                conflicts[left] |= 1 << right
                conflicts[right] |= 1 << left
        masks = independent_masks(conflicts)
        distribution = Counter()
        for mask in masks:
            if not mask:
                continue
            selected = tuple(
                sorted(
                    value
                    for orbit_index, orbit in enumerate(valid)
                    if mask & (1 << orbit_index)
                    for value in orbit
                )
            )
            z_stable = tuple(
                value
                for value in range(len(stable))
                if not ext_conflict(selected, (value,))
                and not ext_conflict((value,), selected)
            )
            selected_all = tuple(range(len(projectives))) + tuple(
                len(projectives) + value for value in selected
            )
            z_all = tuple(range(len(projectives))) + tuple(
                len(projectives) + value for value in z_stable
            )
            c_determinant = principal_determinant(all_hom, selected_all)
            z_determinant = principal_determinant(all_hom, z_all)
            distribution[(c_determinant, len(z_all), z_determinant)] += 1
            output_determinants[z_determinant] += 1
        total_nontrivial += len(masks) - 1
        degree_records.append(
            {
                "n": n,
                "tau_n_orbits": len(raw_orbits),
                "internally_rigid_orbits": len(valid),
                "preclusters_including_empty": len(masks),
                "distribution_by_C_determinant_Z_size_Z_determinant": [
                    {"values": list(values), "count": count}
                    for values, count in sorted(distribution.items())
                ],
            }
        )

    assert total_nontrivial == expected_nontrivial
    assert output_determinants == (
        {1: expected_nontrivial} if expected_nontrivial else {}
    )
    print(
        f"{label}: {total_nontrivial} nontrivial preclusters, all outputs +1",
        flush=True,
    )
    return {
        "label": label,
        "algebra_dimension": int(quotient.dimension()),
        "cartan_matrix": algebra.cartan_matrix(),
        "projective_injectives": len(projectives),
        "stable_indecomposables": len(stable),
        "stable_syzygy_order": omega_order,
        "nontrivial_preclusters": total_nontrivial,
        "cm_auslander_determinant_distribution": sorted(output_determinants.items()),
        "degrees": degree_records,
        "exhaustion_above_syzygy_order": (
            f"for n>{omega_order}, Ext^{omega_order}(X,X) contains the stable identity"
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--host-index", type=int, help=argparse.SUPPRESS)
    args = parser.parse_args()

    specifications = [
        ("Pi(A3)", lambda: preprojective_a(3), 9, 6, 44),
        ("Pi(A4)", lambda: preprojective_a(4), 36, 6, 6624),
        ("T(kA2)", lambda: trivial_dynkin("A", 2), 4, 4, 4),
        ("T(kA3)", lambda: trivial_dynkin("A", 3), 9, 6, 18),
        ("T(kA4)", lambda: trivial_dynkin("A", 4), 16, 8, 12),
        ("T(kA5)", lambda: trivial_dynkin("A", 5), 25, 10, 15),
        ("T(kA6)", lambda: trivial_dynkin("A", 6), 36, 12, 34),
        ("T(kD4)", lambda: trivial_dynkin("D", 4), 20, 5, 45),
        ("T(kD5)", lambda: trivial_dynkin("D", 5), 35, 14, 7),
        ("T(kD6)", lambda: trivial_dynkin("D", 6), 54, 9, 21),
        ("T(kD7)", lambda: trivial_dynkin("D", 7), 77, 22, 11),
        ("T(kD8)", lambda: trivial_dynkin("D", 8), 104, 13, 13),
        ("T(kE6)", lambda: trivial_dynkin("E", 6), 66, 22, 0),
        ("T(kE7)", lambda: trivial_dynkin("E", 7), 119, 17, 0),
        ("nonstandard-(D6,1/3,1)", nonstandard_d6, 18, 3, 12),
        ("M(1,1)-type-(A3,1,2)", lambda: mobius(1), 9, 6, 44),
        ("M(2,1)-type-(A5,1,2)", lambda: mobius(2), 25, 5, 5),
        ("M(3,1)-type-(A7,1,2)", lambda: mobius(3), 49, 14, 135),
        ("M(4,1)-type-(A9,1,2)", lambda: mobius(4), 81, 9, 21),
        ("M(5,1)-type-(A11,1,2)", lambda: mobius(5), 121, 22, 299),
        ("type-(D4,1,2)", lambda: twisted_d(4), 20, 10, 7),
        ("type-(D5,1,2)", lambda: twisted_d(5), 35, 14, 9),
        ("type-(D6,1,2)", lambda: twisted_d(6), 54, 18, 71),
        ("type-(D7,1,2)", lambda: twisted_d(7), 77, 22, 13),
        ("type-(D8,1,2)", lambda: twisted_d(8), 104, 26, 15),
        ("type-(D4,1,3)", twisted_d4_torsion_three, 20, 5, 0),
        ("type-(E6,1,2)", twisted_e6, 66, 22, 22),
    ]
    if args.host_index is not None:
        label, factory, stable, omega, count = specifications[args.host_index]
        record = screen(label, factory(), stable, omega, count)
        print("__HOST_RESULT__" + json.dumps(record, sort_keys=True))
        return

    records = []
    for index in range(len(specifications)):
        completed = subprocess.run(
            [
                sys.executable,
                str(Path(__file__).resolve()),
                "--host-index",
                str(index),
            ],
            check=True,
            capture_output=True,
            text=True,
        )
        marker = "__HOST_RESULT__"
        lines = completed.stdout.splitlines()
        result_line = next(line for line in lines if line.startswith(marker))
        for line in lines:
            if not line.startswith(marker):
                print(line, flush=True)
        records.append(json.loads(result_line[len(marker) :]))
    assert sum(record["nontrivial_preclusters"] for record in records) == 7501
    result = {
        "schema": "dynkin-precluster-compiler-v2",
        "field": "GF(2)",
        "module_side": "right modules",
        "qpa_port_commit": qpa.PORT_GIT_COMMIT,
        "python": platform.python_version(),
        "total_nontrivial_preclusters": 7501,
        "records": records,
    }
    rendered = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output is None:
        print(rendered, end="")
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
        print(f"wrote {args.output}")


if __name__ == "__main__":
    main()
