"""All-fail trajectory calculus: door collapse, core-4 identity, and
the profile-multiset probe.

CALCULUS.  On a core model (claim 36 frame), a ladder run exits the
moment any emission survives, so the trajectory that matters is the
ALL-FAIL one: assume every region test fails and evolve the core wave
deterministically.  Two facts make this sound: (i) a region hit exits
the run, and (ii) a region point with pattern T meeting the active
support would have been hit one step BEFORE the tau-hat guard could
read it, so along the all-fail trajectory every guard reduces to its
D-restricted core part — the trajectory is q-independent.  Each source
z in D therefore yields a pair (e_z, W_z): e_z = deterministic exit
(emission onto a deleted w-foot in CW survives cancellation), W_z =
union of active supports (the wave shadow).  Then

    del(D_cw cup Q) = AND_z [ e_z  or  W_z cap U(Q) != empty ],
    U(Q) = union of the region patterns present in D.

DOOR COLLAPSE.  Deletability sees Q only through U(Q), so the
per-(q-pattern, s) identity of claim 36 is equivalent to the
per-(door U, s) identity: for every U subseteq Z and every s,
#{D_cw : |D_cw| = s, no source is U-dead} is orientation-invariant
(z is U-dead if not e_z and W_z cap U = empty).  One region vertex per
check.  Single-cycle cores with one door are exactly the one-door
tubes of claim 33: with the collapse, its m <= 12 exhaustive census
plus the trivial empty-b case closes ALL single-cycle cores m <= 12
(multi-door included), i.e. every valid TQ whose non-projective part
is one tau-cycle of length <= 12.

This file: (1) verifies the engine against the full-model ladder
tables for every core shape of size <= 3 (709,484 cells); (2) checks
the per-(Q, s) identity for all 20 core shapes of size 4 over every
b-combo; (3) validates engine predictions on real padded core-4
quivers vs the scalar ladder oracle; (4) probes profile-multiset
invariance (the multiset of minimal W-antichains per size).

Run from repo root (~15 min):
    uv run python experiments/op-invariance/tq_core_allfail_engine.py
Outputs: data/op-invariance/tq_core_allfail_engine.json
         results/op-invariance/tq_core_allfail_engine.md
"""
from __future__ import annotations

import json
import random
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "experiments" / "op-invariance"))

from tq_census_skipped_closure import build_tau, psi_orbits
from ladder_profile_translation_quivers import ladder_good
from tq_core_reduction_theorem import (core_shapes, build_model,
                                       model_tables)

CAP = 600


def allfail_run(ncw, tau, arrows_cw, proj_cw, Dcw, z0, zidx):
    """Exact scalar all-fail run.  Returns (e, Wmask); e is True on
    deterministic exit, False on death, None on cap (counts as no
    exit).  Wmask = core indices ever active."""
    inn = defaultdict(list)
    for (s, t) in arrows_cw:
        if (Dcw >> s & 1) and (Dcw >> t & 1):
            inn[t].append(s)
    guard = {v: (tau.get(v) is not None and (Dcw >> tau[v] & 1)
                 and len(inn[v]) > 0)
             for v in range(ncw) if Dcw >> v & 1}
    prev2 = {z0: 1}
    touched = 1 << zidx[z0]
    prev1 = defaultdict(int)
    for u, c in prev2.items():
        for j in inn[u]:
            prev1[j] += c
    for p in list(prev1):
        if proj_cw >> p & 1:
            if prev1[p] > 0:
                return True, touched
            del prev1[p]
    for v in prev1:
        touched |= 1 << zidx[v]
    for _ in range(CAP):
        if not prev1:
            return False, touched
        cur = defaultdict(int)
        for u, c in prev1.items():
            for j in inn[u]:
                cur[j] += c
        for v, c in prev2.items():
            if c and guard.get(v) and tau.get(v) is not None:
                tv = tau[v]
                if Dcw >> tv & 1:
                    cur[tv] -= c
        for p in list(cur):
            if cur[p] <= 0:
                del cur[p]
        for p in list(cur):
            if proj_cw >> p & 1:
                return True, touched
        for v in cur:
            touched |= 1 << zidx[v]
        prev2, prev1 = dict(prev1), dict(cur)
    return None, touched


def rev_model(model):
    tau = model["tau"]
    rt = {w: v for v, w in tau.items()}
    Z2 = [tau[z] for z in model["Z"]]
    return dict(tau=rt, ncw=model["ncw"], Z=Z2, regions=model["regions"],
                borbs=[[(t, s) for (s, t) in orb] for orb in model["borbs"]])


def engine_del(m, arrows, proj_cw, zidx, Dcw, Umask):
    for z in m["Z"]:
        if not (Dcw >> z & 1):
            continue
        e, W = allfail_run(m["ncw"], m["tau"], arrows, proj_cw, Dcw, z, zidx)
        if e is True:
            continue
        if not (W & Umask):
            return False
    return True


def side_counts(m, bmask, region_T, Qhits):
    ncw = m["ncw"]
    zidx = {z: i for i, z in enumerate(m["Z"])}
    arrows = [a for i in range(len(m["borbs"])) if bmask >> i & 1
              for a in m["borbs"][i]]
    proj_cw = sum(1 << v for v in range(ncw) if v not in m["tau"])
    nreg = len(region_T)
    counts = np.zeros((ncw + 1, 1 << nreg), dtype=np.int32)
    for Dcw in range(1 << ncw):
        s = bin(Dcw).count("1")
        hitmasks = []
        dead = False
        for z in m["Z"]:
            if not (Dcw >> z & 1):
                continue
            e, W = allfail_run(ncw, m["tau"], arrows, proj_cw, Dcw, z, zidx)
            if e is True:
                continue
            hm = 0
            for ri, T in enumerate(region_T):
                if any(W >> i & 1 for i in T):
                    hm |= 1 << ri
            if hm == 0:
                dead = True
                break
            hitmasks.append(hm)
        if dead:
            continue
        if not hitmasks:
            counts[s] += 1
        else:
            v = np.ones(1 << nreg, dtype=bool)
            for hm in set(hitmasks):
                v &= Qhits[hm]
            counts[s] += v
    return counts


def wprofile(m, arrows, proj_cw, zidx, Dcw):
    Ws = []
    for z in m["Z"]:
        if not (Dcw >> z & 1):
            continue
        e, W = allfail_run(m["ncw"], m["tau"], arrows, proj_cw, Dcw, z, zidx)
        if e is True:
            continue
        Ws.append(W)
    return frozenset(w for w in Ws
                     if not any(w2 != w and (w2 & w) == w2 for w2 in Ws))


def part1_engine_regression():
    bad = tot = 0
    for c in (1, 2, 3):
        for chains, cycles in core_shapes(c):
            model = build_model(chains, cycles)
            tables = model_tables(model)
            n, ncw = model["verts"], model["ncw"]
            zidx = {z: i for i, z in enumerate(model["Z"])}
            proj_cw = sum(1 << v for v in range(ncw)
                          if v not in model["tau"])
            rt_items = list(model["regions"].items())
            for bmask, (tabG, _) in tables.items():
                arrows = [a for i in range(len(model["borbs"]))
                          if bmask >> i & 1 for a in model["borbs"][i]]
                for Dm in range(1 << n):
                    Dcw = Dm & ((1 << ncw) - 1)
                    Umask = 0
                    for T, rv in rt_items:
                        if Dm >> rv & 1:
                            for i in T:
                                Umask |= 1 << i
                    tot += 1
                    if engine_del(model, arrows, proj_cw, zidx, Dcw,
                                  Umask) != tabG[Dm]:
                        bad += 1
    return tot, bad


def part2_core4_identity():
    rows = []
    ok_all = True
    for chains, cycles in core_shapes(4):
        model = build_model(chains, cycles)
        region_T = sorted(model["regions"].keys())
        nreg = len(region_T)
        Qarr = np.arange(1 << nreg, dtype=np.int64)

        class HitCache(dict):
            def __missing__(self, hm):
                v = (Qarr & hm) != 0
                self[hm] = v
                return v

        Qhits = HitCache()
        rm = rev_model(model)
        nb = len(model["borbs"])
        nbad = 0
        for bmask in range(1 << nb):
            cG = side_counts(model, bmask, region_T, Qhits)
            cR = side_counts(rm, bmask, region_T, Qhits)
            if not np.array_equal(cG, cR):
                nbad += 1
        ok_all &= (nbad == 0)
        rows.append(dict(chains=list(chains), cycles=list(cycles),
                         bcombos=1 << nb,
                         identity="OK" if nbad == 0 else f"{nbad} BAD"))
        print(f"core 4 {chains}|{cycles}: {1 << nb} b-combos "
              f"{'OK' if nbad == 0 else 'BAD'}", flush=True)
    return rows, ok_all


REAL_JOBS = [((2, 2, 2, 2), (), (1, 2, 2, 2, 2), (), 20),
             ((2, 2, 2, 2), (), (2, 2, 2, 2), (), 20),
             ((2, 2), (1, 1), (1, 1, 2, 2), (1, 1), 20),
             ((), (4,), (1, 1, 1, 1), (4,), 20),
             ((3,), (1, 1), (1, 1, 1, 3), (1, 1), 20),
             ((2, 2, 3), (), (1, 1, 2, 2, 3), (), 15)]


def part3_real_validation():
    tot = bad = 0
    for cshape_ch, cshape_cy, chains, cycles, npick in REAL_JOBS:
        model = build_model(cshape_ch, cshape_cy)
        rm = rev_model(model)
        tau, n, blocks = build_tau(chains, cycles)
        orbits = psi_orbits(n, tau)
        k = len(orbits)
        Zr = []
        for kind, L, vs in blocks:
            if kind == "c" and L >= 2:
                Zr += vs[1:]
            elif kind == "y":
                Zr += vs
        CW = set(Zr) | {tau[z] for z in Zr}
        rev_tau = {w: v for v, w in tau.items()}
        pm = sum(1 << v for v in range(n) if v not in tau)
        pm_r = sum(1 << v for v in range(n) if v not in rev_tau)
        zmap = dict(zip(model["Z"], Zr))
        wmap = {model["tau"][mz]: tau[zmap[mz]] for mz in model["Z"]}
        cwmap = {**zmap, **wmap}
        inv_cw = {rv: mv for mv, rv in cwmap.items()}
        reps = [next(iter(set(map(tuple, orb)))) for orb in model["borbs"]]
        ncw = model["ncw"]
        pc = sum(1 << v for v in range(ncw) if v not in model["tau"])
        pc_r = sum(1 << v for v in range(ncw) if v not in rm["tau"])
        zx = {z: i for i, z in enumerate(model["Z"])}
        zx_r = {z: i for i, z in enumerate(rm["Z"])}
        rng = random.Random(hash((chains, cycles)) & 0xffffffff)
        picks = sorted({rng.randrange(1 << k) for _ in range(npick)})
        for pick in picks:
            arrows = [a for i in range(k) if pick >> i & 1
                      for a in orbits[i]]
            aset = set(arrows)
            bmask = 0
            for bi, (mu, mv) in enumerate(reps):
                if (cwmap[mu], cwmap[mv]) in aset:
                    bmask |= 1 << bi
            arr = [a for bi in range(len(reps)) if bmask >> bi & 1
                   for a in model["borbs"][bi]]
            arr_r = [(t, s) for (s, t) in arr]
            patmap = defaultdict(set)
            for i, z in enumerate(Zr):
                for (s, t) in arrows:
                    if t == z and s not in CW:
                        patmap[s].add(i)
            inn = defaultdict(list)
            inn_r = defaultdict(list)
            for (s, t) in arrows:
                inn[t].append(s)
                inn_r[s].append(t)
            for Dm in range(1 << n):
                Dcw = 0
                for rv, mv in inv_cw.items():
                    if Dm >> rv & 1:
                        Dcw |= 1 << mv
                Umask = 0
                for p, T in patmap.items():
                    if Dm >> p & 1:
                        for i in T:
                            Umask |= 1 << i
                pG = engine_del(model, arr, pc, zx, Dcw, Umask)
                pR = engine_del(rm, arr_r, pc_r, zx_r, Dcw, Umask)
                gG, tG = ladder_good(n, inn, tau, pm, Dm, 6 * n + 12)
                gR, tR = ladder_good(n, inn_r, rev_tau, pm_r, Dm,
                                     6 * n + 12)
                tot += 2
                bad += (pG != (gG and tG)) + (pR != (gR and tR))
        print(f"real {chains}|{cycles}: bad so far {bad}", flush=True)
    return tot, bad


def part4_profile_multiset():
    rows = []
    for c in (1, 2, 3, 4):
        for chains, cycles in core_shapes(c):
            model = build_model(chains, cycles)
            rm = rev_model(model)
            ncw = model["ncw"]
            fails = []
            for bmask in range(1 << len(model["borbs"])):
                sides = []
                for m in (model, rm):
                    zidx = {z: i for i, z in enumerate(m["Z"])}
                    pc = sum(1 << v for v in range(ncw)
                             if v not in m["tau"])
                    arrows = [a for i in range(len(m["borbs"]))
                              if bmask >> i & 1 for a in m["borbs"][i]]
                    cnt = Counter()
                    for Dcw in range(1 << ncw):
                        cnt[(bin(Dcw).count("1"),
                             wprofile(m, arrows, pc, zidx, Dcw))] += 1
                    sides.append(cnt)
                if sides[0] != sides[1]:
                    fails.append(bmask)
            rows.append(dict(core=c, chains=list(chains),
                             cycles=list(cycles),
                             multiset="OK" if not fails
                             else f"DIFFERS at {fails[:4]}"))
    return rows


def main():
    t0 = time.time()
    tot1, bad1 = part1_engine_regression()
    print(f"engine regression: {tot1} cells, {bad1} bad", flush=True)
    rows4, ok4 = part2_core4_identity()
    tot3, bad3 = part3_real_validation()
    rows_pm = part4_profile_multiset()
    pm_ok = all(r["multiset"] == "OK" for r in rows_pm)
    verdict = ("CORE-4 IDENTITY HOLDS; ENGINE EXACT"
               if bad1 == 0 and ok4 and bad3 == 0 else "FAILURE")
    report = dict(engine_regression=dict(cells=tot1, bad=bad1),
                  core4=rows4, real_validation=dict(checks=tot3, bad=bad3),
                  profile_multiset=rows_pm, profile_multiset_ok=pm_ok,
                  verdict=verdict, seconds=round(time.time() - t0))
    (REPO_ROOT / "data/op-invariance/tq_core_allfail_engine.json"
     ).write_text(json.dumps(report, indent=1))
    lines = ["# All-fail engine: door collapse, core-4 identity", "",
             f"Engine regression vs full-model tables (core <= 3): "
             f"{tot1} cells, {bad1} bad.", "",
             "Core-4 per-(Q,s) identity over all b-combos:", ""]
    for r in rows4:
        lines.append(f"- chains={r['chains']} cycles={r['cycles']}: "
                     f"{r['bcombos']} b-combos, {r['identity']}")
    lines += ["", f"Real-quiver validation (padded core-4): {tot3} checks, "
              f"{bad3} bad.", "",
              "Profile-multiset probe (minimal W-antichain multiset per "
              "size):", ""]
    for r in rows_pm:
        lines.append(f"- core {r['core']} chains={r['chains']} "
                     f"cycles={r['cycles']}: {r['multiset']}")
    lines += ["", f"Profile-multiset invariant everywhere: {pm_ok}", "",
              f"Verdict: {verdict}"]
    (REPO_ROOT / "results/op-invariance/tq_core_allfail_engine.md"
     ).write_text("\n".join(lines) + "\n")
    print(f"verdict: {verdict}  [{time.time()-t0:.0f}s]")


if __name__ == "__main__":
    main()
