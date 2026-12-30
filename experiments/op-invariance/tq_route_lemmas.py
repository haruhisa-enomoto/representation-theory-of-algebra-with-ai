"""Route lemmas: decoupling and chain reflection are exact.

Two formal lemmas that consolidate the TQ-OP route (claims 36-37 frame):

LEMMA 1 (decoupling).  If the picked b-orbits contain no inter-block
orbit, every CW arrow stays inside one tau-block (psi preserves the
block pair of an arrow), so each source's all-fail pair (e_z, W_z)
depends only on D cap CW_block and the block's own orbits, and the
per-(U, s) door count is the s-convolution of the per-block counts
with U split by block.  Reversal acts block-wise, so the per-(U, s)
identity for an uncoupled b-choice follows from the single-block
identities.

LEMMA 2a (chain reflection).  On the single-chain model M(L, B)
(vertices c_0..c_{L-1}, tau c_j = c_{j-1}, foot c_0, gap staircases
Sigma_d for d in B, regions r_T), the flip

    sigma(c_j) = c_{L-1-j},   sigma(r_T) = r_{L-T}

is an isomorphism of translation quivers M^rev -> M: each staircase
Sigma_d is individually invariant under flip-of-reversal, and the
region wiring maps with pattern T |-> L-T.  Hence

    count_rev(U, s) = count_M(flip U, s).

Claim 36 needs count_M(U, s) = count_rev(U, s) at the SAME door
(regions of Gamma and Gamma^rev are the same vertex sets), so the
single-chain identity is EQUIVALENT to flip-invariance of the chain's
own door counts:

    count_M(U, s) = count_M(flip U, s)          (residue "2b")

which is aggregate-only (the W-profile multiset is not flip-invariant,
witness (4,)|B={1}) and is verified exhaustively for L <= 10.

This file verifies, exactly: (1) sigma fixes every staircase orbit and
maps the full region-wired model correctly; (2) the count identities
count_rev(U,s) = count_M(flip U, s) and count_M(U,s) =
count_M(flip U, s) on all chain cells L <= 7; (3) the decoupling
convolution on uncoupled two-block shapes.

Run from repo root (~1 min):
    uv run python experiments/op-invariance/tq_route_lemmas.py
Outputs: data/op-invariance/tq_route_lemmas.json
         results/op-invariance/tq_route_lemmas.md
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "experiments" / "op-invariance"))

from tq_core_reduction_theorem import build_model
from tq_core_allfail_engine import allfail_run, rev_model

T0 = time.time()


def log(msg):
    print(f"{msg}  [{int(time.time() - T0)}s]", flush=True)


def chain_arrows(model, bmask):
    arrows = []
    for i in range(len(model["borbs"])):
        if bmask >> i & 1:
            arrows += model["borbs"][i]
    return arrows


def door_counts(m, arrows):
    """counts[s][U] = #{D_cw : |D|=s, all sources exit or hit U}."""
    ncw, nz = m["ncw"], len(m["Z"])
    zidx = {z: i for i, z in enumerate(m["Z"])}
    proj_cw = sum(1 << v for v in range(ncw) if v not in m["tau"])
    nU = 1 << nz
    hit_cache = {}
    counts = np.zeros((ncw + 1, nU), dtype=np.int64)
    for Dcw in range(1 << ncw):
        s = bin(Dcw).count("1")
        vec = np.ones(nU, dtype=bool)
        for z in m["Z"]:
            if not (Dcw >> z & 1):
                continue
            e, W = allfail_run(ncw, m["tau"], arrows, proj_cw, Dcw, z, zidx)
            if e is True:
                continue
            if W not in hit_cache:
                hit_cache[W] = np.array(
                    [bool(W & U) for U in range(nU)], dtype=bool)
            vec &= hit_cache[W]
        counts[s] += vec
    return counts


def flip_perm(nz):
    """Door-mask permutation induced by position flip i -> nz-1-i."""
    perm = np.zeros(1 << nz, dtype=np.int64)
    for U in range(1 << nz):
        fU = 0
        for i in range(nz):
            if U >> i & 1:
                fU |= 1 << (nz - 1 - i)
        perm[U] = fU
    return perm


def part1_sigma_iso(res):
    """sigma = flip o rev fixes each staircase orbit (L <= 14) and maps
    the full region-wired model correctly (L <= 5)."""
    orb_checks = bad = 0
    for L in range(3, 15):
        model = build_model((L,), ())
        assert len(model["borbs"]) == L - 2
        for orb in model["borbs"]:
            rev_flipped = sorted((L - 1 - t, L - 1 - s) for (s, t) in orb)
            orb_checks += 1
            if rev_flipped != sorted(orb):
                bad += 1
    full_checks = full_bad = 0
    for L in range(3, 6):
        model = build_model((L,), ())
        nz = L - 1
        # vertex map: c_j -> c_{L-1-j}; r_T -> r_{flip T} with T given
        # in Z-position coordinates (position i <-> vertex c_{i+1}).
        vmap = {j: L - 1 - j for j in range(L)}
        for T, rv in model["regions"].items():
            fT = tuple(sorted(nz - 1 - i for i in T))
            vmap[rv] = model["regions"][fT]
        for bmask in range(1 << (L - 2)):
            arrows = set(model["base"]) | set(chain_arrows(model, bmask))
            image = {(vmap[t], vmap[s]) for (s, t) in arrows}
            full_checks += 1
            if image != arrows:
                full_bad += 1
    res["part1"] = dict(orbit_checks=orb_checks, orbit_bad=bad,
                        full_model_checks=full_checks,
                        full_model_bad=full_bad)
    log(f"part1 sigma-iso: {orb_checks} orbits, {bad} bad; "
        f"full model {full_checks} cells, {full_bad} bad")


def part2_chain_counts(res):
    """count_rev(U,s) = count_M(flip U, s)  (Lemma 2a corollary) and
    count_M(U,s) = count_M(flip U, s)  (residue 2b) on all cells
    L <= 7."""
    cells = bad2a = bad2b = 0
    for L in range(3, 8):
        model = build_model((L,), ())
        rm = rev_model(model)
        perm = flip_perm(L - 1)
        for bmask in range(1 << (L - 2)):
            arrows = chain_arrows(model, bmask)
            arrows_r = [(t, s) for (s, t) in arrows]
            cm = door_counts(model, arrows)
            cr = door_counts(rm, arrows_r)
            cells += 1
            if not (cr == cm[:, perm]).all():
                bad2a += 1
            if not (cm == cm[:, perm]).all():
                bad2b += 1
        log(f"part2 chain L={L}: {1 << (L - 2)} b-combos done")
    res["part2"] = dict(cells=cells, bad_2a=bad2a, bad_2b=bad2b)
    log(f"part2 counts: {cells} cells, 2a bad {bad2a}, 2b bad {bad2b}")


def block_ranges(chains, cycles):
    out, v = [], 0
    for L in chains:
        out.append(("c", (L,), (), range(v, v + L)))
        v += L
    for m in cycles:
        out.append(("y", (), (m,), range(v, v + m)))
        v += m
    return out


def part3_decoupling(res):
    """Uncoupled b-choices: big-model door counts equal the block
    convolution."""
    shapes = [((2, 3), ()), ((2, 2), ()), ((3,), (2,)), ((2,), (3,)),
              ((3, 3), ()), ((2,), (2,))]
    cells = bad = 0
    for chains, cycles in shapes:
        model = build_model(chains, cycles)
        blocks = block_ranges(chains, cycles)
        # classify orbits: intra-block (which block) or inter-block
        owner = []
        for orb in model["borbs"]:
            homes = {next(bi for bi, (_, _, _, rng) in enumerate(blocks)
                          if v in rng)
                     for (s, t) in orb for v in (s, t)}
            owner.append(min(homes) if len(homes) == 1 else None)
        intra = [i for i, o in enumerate(owner) if o is not None]
        # per-block submodels and orbit index maps
        subs = []
        for bi, (_, ch, cy, rng) in enumerate(blocks):
            sm = build_model(ch, cy)
            key = {tuple(sorted(orb)): k for k, orb in
                   enumerate(sm["borbs"])}
            mine = [i for i in intra if owner[i] == bi]
            off = rng.start
            omap = {}
            for i in mine:
                shifted = tuple(sorted((s - off, t - off)
                                       for (s, t) in model["borbs"][i]))
                omap[i] = key[shifted]
            zpos = [k for k, z in enumerate(model["Z"]) if z in rng]
            subs.append((sm, omap, zpos))
        for pick in range(1 << len(intra)):
            bmask = sum(1 << intra[k] for k in range(len(intra))
                        if pick >> k & 1)
            big = door_counts(model, chain_arrows(model, bmask))
            # convolution over blocks
            conv = None
            for (sm, omap, zpos) in subs:
                sb = sum(1 << omap[i] for i in omap if bmask >> i & 1)
                cb = door_counts(sm, chain_arrows(sm, sb))
                if conv is None:
                    parts, ppos = cb, list(zpos)
                else:
                    ns = parts.shape[0] + cb.shape[0] - 1
                    npos = ppos + list(zpos)
                    nzn = len(npos)
                    out = np.zeros((ns, 1 << nzn), dtype=np.int64)
                    nz1, nz2 = len(ppos), len(zpos)
                    for U in range(1 << nzn):
                        u1 = sum(1 << i for i in range(nz1)
                                 if U >> i & 1)
                        u2 = sum(1 << i for i in range(nz2)
                                 if U >> (nz1 + i) & 1)
                        col = np.convolve(parts[:, u1], cb[:, u2])
                        out[:, U] = col
                    parts, ppos = out, npos
                conv = 1
            # reorder doors: position i in parts corresponds to global
            # Z-position ppos[i]
            nzg = len(model["Z"])
            assert sorted(ppos) == list(range(nzg))
            remap = np.zeros(1 << nzg, dtype=np.int64)
            for U in range(1 << nzg):
                gU = 0
                for i, g in enumerate(ppos):
                    if U >> i & 1:
                        gU |= 1 << g
                remap[gU] = U
            cells += 1
            if not (big == parts[:big.shape[0], remap]).all():
                bad += 1
        log(f"part3 {chains}|{cycles}: {1 << len(intra)} uncoupled "
            f"b-choices done")
    res["part3"] = dict(cells=cells, bad=bad)
    log(f"part3 decoupling: {cells} cells, {bad} bad")


def main():
    res = {}
    part1_sigma_iso(res)
    part2_chain_counts(res)
    part3_decoupling(res)
    ok = (res["part1"]["orbit_bad"] == 0
          and res["part1"]["full_model_bad"] == 0
          and res["part2"]["bad_2a"] == 0 and res["part2"]["bad_2b"] == 0
          and res["part3"]["bad"] == 0)
    res["verdict"] = ("DECOUPLING AND CHAIN REFLECTION EXACT"
                      if ok else "MISMATCH")
    res["runtime_s"] = int(time.time() - T0)
    (REPO_ROOT / "data" / "op-invariance" /
     "tq_route_lemmas.json").write_text(json.dumps(res, indent=1))
    lines = [
        "# Route lemmas: decoupling and chain reflection",
        "",
        f"Sigma-iso orbit checks (L <= 14): "
        f"{res['part1']['orbit_checks']} orbits, "
        f"{res['part1']['orbit_bad']} bad; full region-wired model "
        f"(L <= 5, all b): {res['part1']['full_model_checks']} cells, "
        f"{res['part1']['full_model_bad']} bad.",
        "",
        f"Chain count identities (L <= 7, all b): "
        f"{res['part2']['cells']} cells; "
        f"count_rev = flip(count_M) bad {res['part2']['bad_2a']}; "
        f"flip-invariance of count_M bad {res['part2']['bad_2b']}.",
        "",
        f"Decoupling convolution (6 two-block shapes, all uncoupled "
        f"b-choices): {res['part3']['cells']} cells, "
        f"{res['part3']['bad']} bad.",
        "",
        f"Verdict: {res['verdict']}",
        "",
    ]
    (REPO_ROOT / "results" / "op-invariance" /
     "tq_route_lemmas.md").write_text("\n".join(lines))
    log(f"verdict: {res['verdict']}")


if __name__ == "__main__":
    main()
