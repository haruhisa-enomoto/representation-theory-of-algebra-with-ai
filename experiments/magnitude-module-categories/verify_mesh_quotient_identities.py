#!/usr/bin/env python3
"""Verify the (0,3)-mesh direct-sum quotient identities (P4) and (P5).

For an almost split sequence 0 -> T -> M_1+M_2+M_3 -> X -> 0 of type
(0,3) (all upper arms a_i : T -> M_i epic, all lower arms
b_i : M_i -> X monic), with C_i = coker(b_i), B_i = im(b_i),
K_i = ker(a_i), the residue-B note (2026-09-01) proves:

  (P4)  X/(B_i n B_j) ~ C_i + C_j          for every pair i != j,
  (P5)  T/(K_i + K_j) ~ C_l                for {i,j,l} = {1,2,3},

plus the platform facts B_i + B_j = X, K_i n K_j = 0, and the
intersection identity K_l ~ B_i n B_j.  This script checks all of
them on every type-(0,3) mesh of small hereditary Dynkin algebras
(D4 both orientations, D5, E6) over GF(2).

Exit 0 and a final ALL OK line mean every identity held on every
(0,3) mesh found (the count is printed; it must be nonzero).
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lib"))

import qpa  # noqa: E402
from ar_knitting_qpa import knit_indecomposables  # noqa: E402


def value(obj):
    return obj() if callable(obj) else obj


def hereditary(vertices, arrows):
    field = qpa.Field.prime(2)
    quiver = qpa.Quiver(vertices, arrows)
    return qpa.PathAlgebra(field, quiver)


ALGEBRAS = {
    "D4_sink": hereditary(
        ["0", "1", "2", "3"],
        [("1", "0", "a1"), ("2", "0", "a2"), ("3", "0", "a3")],
    ),
    "D4_source": hereditary(
        ["0", "1", "2", "3"],
        [("0", "1", "a1"), ("0", "2", "a2"), ("0", "3", "a3")],
    ),
    "D5": hereditary(
        ["0", "1", "2", "3", "4"],
        [
            ("1", "0", "a1"),
            ("2", "0", "a2"),
            ("3", "0", "a3"),
            ("4", "3", "a4"),
        ],
    ),
    "E6": hereditary(
        ["1", "2", "3", "4", "5", "6"],
        [
            ("1", "2", "a1"),
            ("2", "3", "a2"),
            ("6", "3", "a6"),
            ("4", "3", "a4"),
            ("5", "4", "a5"),
        ],
    ),
}


def check_mesh(name, X, mono, epi, failures, counts):
    middle = value(epi.source)
    inclusions = middle.decompose_with_inclusions()
    if len(inclusions) != 3:
        return
    T = value(mono.source)
    lowers = [inc.compose(epi) for inc in inclusions]
    # a_i = mono composed with the projection killing the complementary
    # summands; its kernel inside T is all (P5) needs.
    uppers = []
    for i in range(3):
        others = [inclusions[j] for j in range(3) if j != i]
        complement = ModHom_sum_images(others)
        proj = complement.cokernel_projection()
        uppers.append(mono.compose(proj))
    kinds = tuple(
        (bool(value(b.is_injective)), bool(value(a.is_surjective)))
        for b, a in zip(lowers, uppers)
    )
    if not all(bm and ae for bm, ae in kinds):
        counts["non03"] += 1
        return
    counts["meshes03"] += 1
    cokers = [value(b.cokernel_projection().range) for b in lowers]
    images = [b.image_inclusion() for b in lowers]
    kernels = [a.kernel_inclusion() for a in uppers]

    def fail(what):
        failures.append((name, tuple(int(x) for x in X.dimension_vector), what))

    for i in range(3):
        j, l = [(1, 2), (0, 2), (0, 1)][i]
        # platform: B_j + B_l = X, K_j n K_l = 0, K_i ~ B_j n B_l
        summ = qpa.ModuleHomomorphism.sum_list([images[j], images[l]])
        if int(value(value(summ.source).dimension)) != int(value(X.dimension)):
            fail(f"sum B{j}+B{l} != X")
        inter_incl = qpa.ModuleHomomorphism.intersection_list(
            [images[j], images[l]]
        )
        inter = value(inter_incl.source)
        Ki = value(kernels[i].source)
        if not inter.isomorphic_to(Ki):
            fail(f"B{j} n B{l} !~ K{i}")
        kk = qpa.ModuleHomomorphism.intersection_list([kernels[j], kernels[l]])
        if int(value(value(kk.source).dimension)) != 0:
            fail(f"K{j} n K{l} != 0")
        # (P4): X/(B_j n B_l) ~ C_j + C_l
        quot = value(inter_incl.cokernel_projection().range)
        expected = qpa.MatrixModule.direct_sum([cokers[j], cokers[l]])
        if not quot.isomorphic_to(expected):
            fail(f"(P4) X/(B{j} n B{l}) !~ C{j}+C{l}")
        # (P5): T/(K_j + K_l) ~ C_i
        ksum = qpa.ModuleHomomorphism.sum_list([kernels[j], kernels[l]])
        tquot = value(ksum.cokernel_projection().range)
        if not tquot.isomorphic_to(cokers[i]):
            fail(f"(P5) T/(K{j}+K{l}) !~ C{i}")
        counts["checks"] += 5


def ModHom_sum_images(homs):
    return qpa.ModuleHomomorphism.sum_list(homs)


def main():
    failures = []
    counts = {"meshes03": 0, "non03": 0, "checks": 0}
    for name, algebra in ALGEBRAS.items():
        knitted = knit_indecomposables(algebra)
        assert knitted.exhausted
        for X in knitted.modules:
            if bool(X.is_projective):
                continue
            ass = X.almost_split_sequence()
            if ass is None:
                continue
            mono, epi = ass
            check_mesh(name, X, mono, epi, failures, counts)
        print(f"{name}: done ({len(knitted.modules)} indecomposables)")
    print(
        f"(0,3) meshes: {counts['meshes03']}, other 3-middle meshes: "
        f"{counts['non03']}, identity checks: {counts['checks']}"
    )
    if failures:
        for row in failures:
            print("FAIL", row)
        sys.exit(1)
    assert counts["meshes03"] > 0, "no (0,3) mesh reached"
    print("ALL OK")


if __name__ == "__main__":
    main()
