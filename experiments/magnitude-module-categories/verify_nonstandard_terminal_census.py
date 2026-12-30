#!/usr/bin/env python3
"""Simulate the DK-rejection chain of the nonstandard algebras to terminal.

Uses the verified Drozd-Kirichenko comparison (localization note section 1):
rejecting a nonsimple projective-injective U removes exactly the module U,
the arrows rad U -> U -> U/soc U, and the single almost split sequence
0 -> rad U -> U + rad U/soc U -> U/soc U -> 0; U/soc U becomes projective
with radical rad U/soc U, rad U becomes injective, and every other almost
split sequence is untouched.  For the self-injective nonstandard algebras
every projective-injective has simple essential socle, so rad U and U/soc U
are indecomposable and U is a middle of exactly one mesh.

At the terminal state (no nonsimple projective-injective) Claim 30's
cover-free surplus formula chi - n = E_1 - ell - E_3 applies.  Claim 94
computed chi - n = 2(m-1) directly from Hom matrices; this script checks
the terminal mesh census reproduces it, closing the loop between the two
computations on a CYCLIC family (all previous census verification was on
acyclic strata).

Exit 0 iff the census surplus equals 2(m-1) for m = 2, 3, 4, 5.
"""

from __future__ import annotations

import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lib"))
sys.path.insert(
    0, str(Path(__file__).resolve().parent)
)

import qpa  # noqa: E402
from ar_knitting_qpa import knit_indecomposables  # noqa: E402
from verify_nonstandard_magnitude import build, value  # noqa: E402


def census(m: int) -> tuple[int, dict]:
    algebra = build(m, deformed=True)
    mods = list(knit_indecomposables(algebra, cap=80 * m * m).modules)
    n_mod = len(mods)
    by_dimvec = defaultdict(list)
    for idx, mod in enumerate(mods):
        by_dimvec[tuple(mod.dimension_vector)].append(idx)

    def identify(module) -> int:
        for idx in by_dimvec[tuple(module.dimension_vector)]:
            if module.isomorphism_to(mods[idx]) is not None:
                return idx
        raise RuntimeError("module not identified")

    def summand_ids(module) -> list[int]:
        if value(module.is_zero):
            return []
        return [identify(s) for s in module.decompose()]

    proj = {i for i, mod in enumerate(mods) if mod.is_projective}
    inj = {i for i, mod in enumerate(mods) if mod.is_injective}
    meshes = {}
    mesh_maps = {}
    for i, mod in enumerate(mods):
        if i in proj:
            continue
        left, right = value(mod.almost_split_sequence)
        start = identify(left.source)
        middles = tuple(sorted(summand_ids(left.range)))
        meshes[i] = (start, middles)
        mesh_maps[i] = (left, right)
    radmap = {i: tuple(sorted(summand_ids(value(mods[i].radical))))
              for i in proj}

    alive = set(range(n_mod))
    steps = 0
    while True:
        candidates = [
            u for u in alive
            if u in proj and u in inj and mods[u].dimension > 1
        ]
        if not candidates:
            break
        u = candidates[0]
        owner = [
            end for end, (_start, mid) in meshes.items() if u in mid
        ]
        assert len(owner) == 1, (u, owner)
        end = owner[0]
        start, middles = meshes.pop(end)
        mesh_maps.pop(end)
        rest = list(middles)
        rest.remove(u)
        alive.remove(u)
        proj.discard(u)
        inj.discard(u)
        proj.add(end)
        inj.add(start)
        radmap[end] = tuple(sorted(rest))
        steps += 1

    allowed = {(0, 0), (0, 1), (0, 2), (0, 3),
               (1, 2), (1, 3), (2, 3), (3, 3)}
    types = Counter()
    for end, (start, middles) in meshes.items():
        if len(middles) != 3:
            continue
        left, right = mesh_maps[end]
        mid = left.range
        summands = list(mid.decompose())
        direct = qpa.MatrixModule.direct_sum(summands)
        iso = mid.isomorphism_to(direct)
        iso_back = direct.isomorphism_to(mid)
        assert iso is not None and iso_back is not None
        p_cnt = sum(
            1
            for pr in value(direct.direct_sum_projections)
            if value(
                left.compose(iso).compose(pr)
                .kernel_inclusion().source.dimension
            ) == 0
        )
        q_cnt = sum(
            1
            for inc in value(direct.direct_sum_inclusions)
            if value(
                inc.compose(iso_back).compose(right)
                .kernel_inclusion().source.dimension
            ) == 0
        )
        types[(p_cnt, q_cnt)] += 1
    disallowed = [t for t in types if t not in allowed]
    typewise = sum((q - p - 1) * c for (p, q), c in types.items())

    e_counts = Counter(len(mid) for _s, mid in meshes.values())
    ell = sum(len(radmap[q]) for q in proj if q in alive)
    surplus = e_counts.get(1, 0) - ell - e_counts.get(3, 0)
    detail = {
        "modules": len(alive),
        "rejections": steps,
        "E": dict(sorted(e_counts.items())),
        "ell": ell,
        "projectives": len(proj & alive),
        "surplus": surplus,
        "types": dict(sorted(types.items())),
        "typewise_surplus": typewise,
        "disallowed_types": disallowed,
    }
    return surplus, detail


def main() -> int:
    ok = True
    for m in (2, 3, 4, 5):
        surplus, detail = census(m)
        want = 2 * (m - 1)
        good = (
            surplus == want
            and detail["typewise_surplus"] == want
            and not detail["disallowed_types"]
        )
        mark = "ok" if good else "MISMATCH"
        if not good:
            ok = False
        print(f"m={m}: {detail} expected_surplus={want} [{mark}]")
    print("ALL OK" if ok else "MISMATCHES PRESENT")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
