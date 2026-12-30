#!/usr/bin/env python3
"""Exact GF(2) check of the nonsplit F4/F2 triangular example.

The program models right modules as triples (X,Y,f), with X an F4-space,
Y an F2-space, and f:X->Y F2-linear.  It enumerates every F2 component map,
keeps precisely the F4-linear maps on X satisfying the morphism square, and
computes Hom spaces, common rejects, singleton Cogen closures, and all closed
sets for the four proposed indecomposables.
"""

from __future__ import annotations

import itertools
import json
from dataclasses import dataclass


def rank(rows: tuple[int, ...] | list[int]) -> int:
    basis = []
    for row in rows:
        for pivot in basis:
            row = min(row, row ^ pivot)
        if row:
            basis.append(row)
            basis.sort(reverse=True)
    return len(basis)


def all_matrices(nrows: int, ncols: int):
    for encoded in range(1 << (nrows * ncols)):
        yield tuple(
            sum(
                ((encoded >> (row * ncols + column)) & 1) << column
                for column in range(ncols)
            )
            for row in range(nrows)
        )


def compose(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    """Rows of left*right over GF(2)."""
    answer = []
    for left_row in left:
        row = 0
        bit = 0
        while left_row:
            if left_row & 1:
                row ^= right[bit]
            left_row >>= 1
            bit += 1
        answer.append(row)
    return tuple(answer)


def block_theta(k_dimension: int) -> tuple[int, ...]:
    """Multiplication by theta, theta^2=theta+1, on F4^k."""
    rows = [0] * (2 * k_dimension)
    for block in range(k_dimension):
        offset = 2 * block
        # (a,b) |-> (b,a+b)
        rows[offset] = 1 << (offset + 1)
        rows[offset + 1] = (1 << offset) | (1 << (offset + 1))
    return tuple(rows)


@dataclass(frozen=True)
class Module:
    name: str
    xk: int
    yk: int
    f: tuple[int, ...]  # yk rows over 2*xk source coordinates

    @property
    def xdim(self):
        return 2 * self.xk


S1 = Module("S1", 1, 0, ())
S2 = Module("S2", 0, 1, (0,))
# ell(a+b theta)=a
Q = Module("Q", 1, 1, (1,))
P = Module("P", 1, 2, (1, 2))
MODULES = (S1, S2, Q, P)


def morphisms(source: Module, target: Module):
    theta_source = block_theta(source.xk)
    theta_target = block_theta(target.xk)
    answer = []
    for alpha in all_matrices(target.xdim, source.xdim):
        if compose(alpha, theta_source) != compose(theta_target, alpha):
            continue
        for beta in all_matrices(target.yk, source.yk):
            if compose(target.f, alpha) == compose(beta, source.f):
                answer.append((alpha, beta))
    return answer


HOM = [[morphisms(source, target) for target in MODULES] for source in MODULES]


def cogen_member(source_index: int, seed_indices: tuple[int, ...]) -> bool:
    source = MODULES[source_index]
    alpha_rows = []
    beta_rows = []
    for target_index in seed_indices:
        for alpha, beta in HOM[source_index][target_index]:
            alpha_rows.extend(alpha)
            beta_rows.extend(beta)
    return rank(alpha_rows) == source.xdim and rank(beta_rows) == source.yk


def cogen_closure(seed_mask: int) -> int:
    seeds = tuple(index for index in range(4) if seed_mask >> index & 1)
    return sum(1 << source for source in range(4) if cogen_member(source, seeds))


def mask_names(mask: int):
    return [module.name for index, module in enumerate(MODULES) if mask >> index & 1]


def is_monic(source: Module, target: Module, morphism) -> bool:
    alpha, beta = morphism
    return rank(alpha) == source.xdim and rank(beta) == source.yk


def is_epic(source: Module, target: Module, morphism) -> bool:
    alpha, beta = morphism
    return rank(alpha) == target.xdim and rank(beta) == target.yk


def main() -> None:
    closures = [cogen_closure(mask) for mask in range(16)]
    closed = [mask for mask in range(16) if closures[mask] == mask]
    singleton = {MODULES[i].name: mask_names(closures[1 << i]) for i in range(4)}

    endomorphism = {}
    for index, module in enumerate(MODULES):
        endos = HOM[index][index]
        endomorphism[module.name] = {
            "size": len(endos),
            "nonzero_maps": len(endos) - 1,
            "nonzero_maps_all_invertible": all(
                is_monic(module, module, morphism)
                and is_epic(module, module, morphism)
                for morphism in endos
                if any(morphism[0]) or any(morphism[1])
            ),
        }

    p_to_q = [
        morphism for morphism in HOM[3][2]
        if is_epic(P, Q, morphism)
    ]
    beta_kernels = []
    for _alpha, beta in p_to_q:
        # A nonzero row on F2^2 has one-dimensional kernel, recorded by its
        # unique nonzero vector.
        row = beta[0]
        kernel_vector = next(v for v in (1, 2, 3) if (row & v).bit_count() % 2 == 0)
        beta_kernels.append(kernel_vector)

    joint_monic_pairs = 0
    for left, right in itertools.combinations(p_to_q, 2):
        alpha_rows = left[0] + right[0]
        beta_rows = left[1] + right[1]
        if rank(alpha_rows) == P.xdim and rank(beta_rows) == P.yk:
            joint_monic_pairs += 1

    report = {
        "hom_space_sizes": {
            source.name: {
                target.name: len(HOM[i][j])
                for j, target in enumerate(MODULES)
            }
            for i, source in enumerate(MODULES)
        },
        "endomorphism_division_checks": endomorphism,
        "socle_multiplicities_S1_S2": {
            module.name: [
                module.xk if rank(module.f) == 0 else 0,
                module.yk,
            ]
            for module in MODULES
        },
        "singleton_cogen_closures": singleton,
        "closed_sets": [mask_names(mask) for mask in closed],
        "closed_set_count": len(closed),
        "closure_preserves_unions": all(
            closures[left | right] == closures[left] | closures[right]
            for left in range(16)
            for right in range(16)
        ),
        "P_in_Cogen_Q": cogen_member(3, (2,)),
        "P_to_Q_epimorphism_count": len(p_to_q),
        "P_to_Q_kernel_lines": sorted(beta_kernels),
        "pairs_of_distinct_P_to_Q_epis_jointly_monic": joint_monic_pairs,
    }

    assert singleton == {
        "S1": ["S1"],
        "S2": ["S2"],
        "Q": ["S2", "Q", "P"],
        "P": ["S2", "P"],
    }
    assert [mask_names(mask) for mask in closed] == [
        [],
        ["S1"],
        ["S2"],
        ["S1", "S2"],
        ["S2", "P"],
        ["S1", "S2", "P"],
        ["S2", "Q", "P"],
        ["S1", "S2", "Q", "P"],
    ]
    assert report["closure_preserves_unions"]
    assert report["socle_multiplicities_S1_S2"] == {
        "S1": [1, 0],
        "S2": [0, 1],
        "Q": [0, 1],
        "P": [0, 2],
    }
    assert all(item["nonzero_maps_all_invertible"] for item in endomorphism.values())
    assert report["P_in_Cogen_Q"]
    assert len(p_to_q) == 3
    assert sorted(beta_kernels) == [1, 2, 3]
    assert joint_monic_pairs == 3
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
