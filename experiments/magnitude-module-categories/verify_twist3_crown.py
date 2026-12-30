#!/usr/bin/env python3
"""Probe the twist-3 stratum: type (D_4, s, 3) self-injective algebras.

The residue-B note (2026-09-01) flags this stratum as the one place
where an order-3 symmetry could imitate a triple sibling at a (0,3)
mesh.  The standard type-(D_4, s, 3) algebra is realized here as the
twisted repetitive quotient of the D_4 subspace algebra ("3-crown"):
vertices c_i, o_{j,i} (i in Z/s slices, j in Z/3), arrows
a_{j,i} : o_{j,i} -> c_i and b_{j,i} : c_i -> o_{j,i+1} (the seam
slice twists j by -1), relations: a*b composites vanish unless they
follow the uniserial route, and the three b*a socle paths at each
c_i agree.  Predicted from the classification: dim = 14s, 4s
simples, self-injective with Nakayama permutation of order 3s(?),
20s stable + 4s projective = 24s indecomposables, not special
biserial.

For s = 1, 2 the script measures:
  * the type facts above (dimension, counts, self-injectivity),
  * chi from the full Hom matrix,
  * the sibling census at every 3-middle mesh of the algebra level
    (arm kinds, charge multiset pattern), watching for a (0,3) mesh
    with two or three isomorphic lower cokernels,
  * the same census at the DK-terminal state (Claim 30/31 scope),
  * the (P4)/(P5) direct-sum quotient identities at every (0,3)
    mesh of both levels.

Exit 0 means all structural checks passed; the sibling profiles are
reported as data (no expected value is enforced for them).
"""

from __future__ import annotations

import sys
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lib"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import qpa  # noqa: E402
from ar_knitting_qpa import knit_indecomposables  # noqa: E402
from verify_nonstandard_magnitude import invert, value  # noqa: E402


def build_crown(s: int):
    field = qpa.Field.prime(2)
    vertices = [f"c{i}" for i in range(s)] + [
        f"o{j}_{i}" for i in range(s) for j in range(3)
    ]
    arrows = []
    for i in range(s):
        for j in range(3):
            arrows.append((f"o{j}_{i}", f"c{i}", f"a{j}_{i}"))
            if i < s - 1:
                arrows.append((f"c{i}", f"o{j}_{i + 1}", f"b{j}_{i}"))
            else:
                arrows.append((f"c{i}", f"o{(j - 1) % 3}_0", f"b{j}_{i}"))
    parent = qpa.PathAlgebra(field, qpa.Quiver(vertices, arrows))
    a = {(j, i): parent.generator(f"a{j}_{i}") for i in range(s)
         for j in range(3)}
    b = {(j, i): parent.generator(f"b{j}_{i}") for i in range(s)
         for j in range(3)}

    def next_a(j, i):
        # the slice arrow following b_{j,i} on the uniserial route
        if i < s - 1:
            return a[(j, i + 1)]
        return a[((j - 1) % 3, 0)]

    relations = []
    for i in range(s):
        for j in range(3):
            for k in range(3):
                if k != j:
                    relations.append(a[(j, i)] * b[(k, i)])
        socle = [b[(j, i)] * next_a(j, i) for j in range(3)]
        relations.append(socle[0] - socle[1])
        relations.append(socle[1] - socle[2])
    return parent.quotient(relations)


def mesh_arms(left, right):
    middle = value(right.source)
    inclusions = middle.decompose_with_inclusions()
    lowers = [inc.compose(right) for inc in inclusions]
    uppers = []
    for i in range(len(inclusions)):
        others = [inclusions[j] for j in range(len(inclusions)) if j != i]
        if others:
            complement = qpa.ModuleHomomorphism.sum_list(others)
            proj = complement.cokernel_projection()
            uppers.append(left.compose(proj))
        else:
            uppers.append(left)
    return lowers, uppers


def charge_pattern(mods, identify, lowers, uppers):
    kinds = tuple(
        (bool(value(b.is_injective)), bool(value(a.is_surjective)))
        for b, a in zip(lowers, uppers)
    )
    p_cnt = sum(1 for b, _a in kinds if not b) + 0
    mesh_type = (
        sum(1 for _b, a in zip(lowers, uppers)
            if value(_b.is_injective) and False),
    )
    # (p, q) in Claim 30's convention: p = # mono uppers, q = # mono lowers
    p = sum(1 for a in uppers if value(a.is_injective))
    q = sum(1 for b in lowers if value(b.is_injective))
    lower_charges = tuple(
        sorted(
            identify(value(b.cokernel_projection().range))
            for b in lowers
            if value(b.is_injective)
        )
    )
    upper_charges = tuple(
        sorted(
            identify(value(a.kernel_inclusion().source))
            for a in uppers
            if value(a.is_surjective)
        )
    )
    return (p, q), lower_charges, upper_charges


def check_p4_p5(lowers, uppers, failures, tag):
    cokers = [value(b.cokernel_projection().range) for b in lowers]
    images = [b.image_inclusion() for b in lowers]
    kernels = [a.kernel_inclusion() for a in uppers]
    for i in range(3):
        j, l = [(1, 2), (0, 2), (0, 1)][i]
        inter = qpa.ModuleHomomorphism.intersection_list([images[j], images[l]])
        quot = value(inter.cokernel_projection().range)
        if not quot.isomorphic_to(
            qpa.MatrixModule.direct_sum([cokers[j], cokers[l]])
        ):
            failures.append((tag, "(P4)", i))
        ksum = qpa.ModuleHomomorphism.sum_list([kernels[j], kernels[l]])
        tquot = value(ksum.cokernel_projection().range)
        if not tquot.isomorphic_to(cokers[i]):
            failures.append((tag, "(P5)", i))


def run(s: int, failures: list) -> None:
    algebra = build_crown(s)
    qa = qpa.QuiverAlgebra.from_quotient_algebra(algebra)
    dim = int(value(algebra.dimension))
    selfinj = bool(value(qa.is_selfinjective_algebra))
    sb = bool(value(algebra.is_special_biserial))
    result = knit_indecomposables(algebra, cap=200 * s)
    assert result.exhausted, "knitting did not exhaust"
    mods = list(result.modules)
    z = [[len(mi.hom_basis_to(mj) or []) for mj in mods] for mi in mods]
    chi = sum(sum(row, Fraction(0)) for row in invert(z))
    print(
        f"s={s}: dim={dim} (want {14 * s}) selfinj={selfinj} SB={sb} "
        f"indec={len(mods)} (want {24 * s}) chi={chi} n={4 * s}"
    )
    if dim != 14 * s or not selfinj or sb or len(mods) != 24 * s:
        failures.append((s, "type facts"))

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
        return [identify(x) for x in module.decompose()]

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
    radmap = {
        i: tuple(sorted(summand_ids(value(mods[i].radical)))) for i in proj
    }

    def sibling_census(level: str, mesh_set) -> None:
        profile = Counter()
        for end in mesh_set:
            start, middles = meshes[end]
            if len(middles) != 3:
                continue
            left, right = mesh_maps[end]
            lowers, uppers = mesh_arms(left, right)
            (p, q), low_ch, up_ch = charge_pattern(
                mods, identify, lowers, uppers
            )
            low_pat = tuple(sorted(Counter(low_ch).values(), reverse=True))
            up_pat = tuple(sorted(Counter(up_ch).values(), reverse=True))
            profile[((p, q), low_pat, up_pat)] += 1
            if (p, q) == (0, 3):
                check_p4_p5(lowers, uppers, failures, (s, level, end))
            if (low_pat and low_pat[0] >= 2) or (up_pat and up_pat[0] >= 2):
                print(
                    f"  SIBLING {level} s={s} mesh_end={end} type={(p, q)} "
                    f"lower_charges={low_ch} upper_charges={up_ch}"
                )
                if (low_pat and low_pat[0] >= 3) or (
                    up_pat and up_pat[0] >= 3
                ):
                    print("  *** TRIPLE SIBLING ***")
        for key, cnt in sorted(profile.items()):
            print(f"  {level} 3-mesh {key}: {cnt}")

    sibling_census("algebra", list(meshes))

    alive = set(range(len(mods)))
    steps = 0
    while True:
        candidates = [
            u for u in alive
            if u in proj and u in inj and mods[u].dimension > 1
        ]
        if not candidates:
            break
        u = candidates[0]
        owner = [end for end, (_st, mid) in meshes.items() if u in mid]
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

    e_counts = Counter(len(mid) for _st, mid in meshes.values())
    ell = sum(len(radmap[q]) for q in proj if q in alive)
    surplus = e_counts.get(1, 0) - ell - e_counts.get(3, 0)
    print(
        f"  terminal: rejections={steps} modules={len(alive)} "
        f"E={dict(sorted(e_counts.items()))} ell={ell} surplus={surplus} "
        f"chi-n={chi - 4 * s}"
    )
    if surplus != chi - 4 * s:
        failures.append((s, "terminal surplus mismatch"))
    sibling_census("terminal", list(meshes))


def main() -> int:
    failures: list = []
    for s in (1, 2, 3, 4):
        run(s, failures)
    if failures:
        for row in failures:
            print("FAIL", row)
        print("MISMATCHES PRESENT")
        return 1
    print("ALL OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
