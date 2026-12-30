"""Core reduction theorem for TQ-OP: finite model check, core sizes 1-3.

REDUCTION (Lemma A, flag-locality).  In a valid loop-free
multiplicity-free translation quiver, let Z = non-projectives (the
"core"), w_i = tau z_i, CW = Z cup tau(Z), S_i = N^-(z_i) = N^+(w_i).
During a non-reached ladder run every wave vector is supported on
D cap Z (mass on a projective member of D is an instant reach-exit),
so deletability of D depends only on: the core shape, which
psi-orbits among CW are picked (b-flags), the memberships of CW in D,
and for each nonempty T subseteq Z the flag q_T = [D contains a
projective point outside CW whose S-membership pattern is exactly T].
Emission needs only region nonemptiness (no cancellation off tau(Z));
the guard of tau-hat uses D-restricted rows only (ladder engine).

COUNTING IDENTITY.  S'_i = N^+(w_i) = S_i in Gamma^rev, and CW' = CW,
so the regions are the SAME point sets in both orientations, and
LP_k(Gamma) - LP_k(Gamma^rev) = sum over (q-pattern, s) of
W_{q,s,k}(region sizes, free size) * [flag-table sum difference].
Hence TQ-OP for ALL valid TQs with a given core shape follows from the
finite check: for every b-flag combo, every q-pattern and every
occupancy s = |D cap CW|, the deletable-pattern counts of the model
and its reverse agree.

This file runs that check for every core shape of size 1, 2, 3
(10 shapes at size 3), then validates Lemma A on real quivers:
random psi-orbit picks of the seven n=7 24..27-orbit structures
(3-core) predicted from the model tables vs the scalar ladder oracle.

Consequences: TQ-OP holds for every valid TQ whose core has size <= 3,
any n, any pick — in particular all seven n=7 monster structures
(core <= 2) and the whole 24..27-orbit n=7 band (core 3).

Run from repo root (~15 min):
    uv run python experiments/op-invariance/tq_core_reduction_theorem.py
Outputs: data/op-invariance/tq_core_reduction_theorem.json
         results/op-invariance/tq_core_reduction_theorem.md
"""
from __future__ import annotations

import json
import random
import sys
import time
from collections import defaultdict
from itertools import combinations, product
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "experiments" / "op-invariance"))

from tq_census_skipped_closure import build_tau, psi_orbits
from ladder_profile_translation_quivers import ladder_good


def deletable(n, in_nbrs, tau, pm, Dm):
    g, t = ladder_good(n, in_nbrs, tau, pm, Dm, 6 * n + 12)
    return g and t


def in_nbr_map(arrows):
    m = defaultdict(list)
    for (s, t) in arrows:
        m[t].append(s)
    return m


def psi_close(tau, inv_tau, u0, v0):
    """Full psi-orbit of arrow (u0,v0) within CW; None if it hits the
    diagonal.  psi(u,v) = (tau v, u)."""
    orb = {(u0, v0)}
    u, v = u0, v0
    while v in tau:                       # forward
        u, v = tau[v], u
        if u == v:
            return None
        if (u, v) in orb:
            break
        orb.add((u, v))
    u, v = u0, v0
    while u in inv_tau:                   # backward
        u, v = v, inv_tau[u]
        if u == v:
            return None
        if (u, v) in orb:
            break
        orb.add((u, v))
    return frozenset(orb)


def core_shapes(c):
    """All core tau-shapes of size c: chains contribute L-1, cycles m."""
    def parts(rem, minlen):
        if rem == 0:
            yield []
        for l in range(minlen, rem + 1):
            for rest in parts(rem - l, l):
                yield [l] + rest
    for asum in range(c + 1):
        for A in parts(asum, 1):
            for B in parts(c - asum, 1):
                yield tuple(l + 1 for l in A), tuple(B)


def build_model(chains, cycles):
    """Model quiver: CW verts + one region vertex per nonempty subset
    of Z.  Returns dict with everything needed for tables + lookup."""
    tau, ncw, blocks = build_tau(chains, cycles)
    Z = [v for v in range(ncw) if v in tau]
    inv_tau = {w: v for v, w in tau.items()}
    regions = {}
    verts = ncw
    for r in range(1, len(Z) + 1):
        for T in combinations(range(len(Z)), r):
            regions[T] = verts
            verts += 1
    base = []
    for T, rv in regions.items():
        for i in T:
            base += [(rv, Z[i]), (tau[Z[i]], rv)]
    borbs = []
    seen = set()
    for i in range(len(Z)):
        for j in range(len(Z)):
            if i == j:
                continue
            orb = psi_close(tau, inv_tau, Z[j], Z[i])
            if orb is not None and orb not in seen:
                seen.add(orb)
                borbs.append(sorted(orb))
    return dict(tau=tau, ncw=ncw, Z=Z, regions=regions, verts=verts,
                base=base, borbs=borbs)


def model_tables(model):
    """For every b-orbit subset: deletability tables of model and its
    reverse over all 2^verts subsets."""
    n, tau = model["verts"], model["tau"]
    rev_tau = {w: v for v, w in tau.items()}
    pm = sum(1 << v for v in range(n) if v not in tau)
    pm_r = sum(1 << v for v in range(n) if v not in rev_tau)
    out = {}
    nb = len(model["borbs"])
    for bmask in range(1 << nb):
        arrows = list(model["base"])
        for i in range(nb):
            if bmask >> i & 1:
                arrows += model["borbs"][i]
        inn = in_nbr_map(arrows)
        inn_r = in_nbr_map([(t, s) for (s, t) in arrows])
        tabG = [deletable(n, inn, tau, pm, Dm) for Dm in range(1 << n)]
        tabR = [deletable(n, inn_r, rev_tau, pm_r, Dm) for Dm in range(1 << n)]
        out[bmask] = (tabG, tabR)
    return out


def identity_check(model, tables):
    """Per (b-combo, q-pattern, occupancy s): counts must agree."""
    n = model["verts"]
    cw = list(range(model["ncw"]))
    rvs = list(model["regions"].values())
    bad = []
    for bmask, (tabG, tabR) in tables.items():
        sums = defaultdict(lambda: [0, 0])
        for Dm in range(1 << n):
            q = tuple((Dm >> rv) & 1 for rv in rvs)
            s = sum((Dm >> v) & 1 for v in cw)
            sums[(q, s)][0] += tabG[Dm]
            sums[(q, s)][1] += tabR[Dm]
        for key, (a, b) in sums.items():
            if a != b:
                bad.append((bmask, key, a, b))
    return bad


def validate_real(model, tables, chains_full, cycles_full, npick, seed):
    """Predict deletability of real picks from model tables; compare
    with the ladder oracle on both orientations."""
    tau, n, blocks = build_tau(chains_full, cycles_full)
    orbits = psi_orbits(n, tau)
    k = len(orbits)
    Zr = []
    for kind, L, vs in blocks:
        if kind == "c" and L >= 2:
            Zr += vs[1:]
        elif kind == "y":
            Zr += vs
    assert len(Zr) == len(model["Z"])
    CW = set(Zr) | {tau[z] for z in Zr}
    rev_tau = {w: v for v, w in tau.items()}
    pm = sum(1 << v for v in range(n) if v not in tau)
    pm_r = sum(1 << v for v in range(n) if v not in rev_tau)
    rng = random.Random(seed)
    picks = sorted({rng.randrange(1 << k) for _ in range(npick)})
    reps = [next(iter(b)) for b in
            (set(map(tuple, bo)) for bo in model["borbs"])]
    zmap = dict(zip(model["Z"], Zr))          # model core -> real core
    wmap = {model["tau"][mz]: tau[zmap[mz]] for mz in model["Z"]}
    cwmap = {**zmap, **wmap}                  # model CW -> real CW
    checks = bad = 0
    for pick in picks:
        arrows = [a for i in range(k) if pick >> i & 1 for a in orbits[i]]
        aset = set(arrows)
        bmask = 0
        for bi, (mu, mv) in enumerate(reps):
            if (cwmap[mu], cwmap[mv]) in aset:
                bmask |= 1 << bi
        tabG, tabR = tables[bmask]
        Sr = {z: {s for (s, t) in arrows if t == z} - CW for z in Zr}
        patmap = defaultdict(set)             # real point -> pattern T
        for i, z in enumerate(Zr):
            for p in Sr[z]:
                patmap[p].add(i)
        region_pts = defaultdict(list)
        for p, T in patmap.items():
            region_pts[tuple(sorted(T))].append(p)
        inn = in_nbr_map(arrows)
        inn_r = in_nbr_map([(t, s) for (s, t) in arrows])
        for Dm in range(1 << n):
            Dmod = 0
            for mv_, rv_ in cwmap.items():
                if Dm >> rv_ & 1:
                    Dmod |= 1 << mv_
            for T, rv in model["regions"].items():
                if any(Dm >> p & 1 for p in region_pts.get(T, ())):
                    Dmod |= 1 << rv
            checks += 2
            if deletable(n, inn, tau, pm, Dm) != tabG[Dmod]:
                bad += 1
            if deletable(n, inn_r, rev_tau, pm_r, Dm) != tabR[Dmod]:
                bad += 1
    return len(picks), checks, bad


REAL_JOBS = {                       # core shape -> full n=7/8 structures
    ((2, 3), ()): [((1, 1, 2, 3), (), 40)],
    ((2, 2), (1,)): [((1, 1, 2, 2), (1,), 40)],
    ((2, 2, 2), ()): [((1, 2, 2, 2), (), 40), ((1, 1, 2, 2, 2), (), 25)],
    ((2,), (1, 1)): [((1, 1, 1, 2), (1, 1), 40)],
    ((), (1, 2)): [((1, 1, 1, 1), (1, 2), 40)],
    ((), (3,)): [((1, 1, 1, 1), (3,), 40)],
    ((), (1, 1, 1)): [((1, 1, 1, 1), (1, 1, 1), 40)],
    ((4,), ()): [((1, 1, 1, 4), (), 40)],
    ((3,), (1,)): [((1, 1, 1, 3), (1,), 40)],
    ((2,), (2,)): [((1, 1, 1, 2), (2,), 40)],
}


def main():
    t0 = time.time()
    rows = []
    all_ok = True
    for c in (1, 2, 3):
        for chains, cycles in core_shapes(c):
            model = build_model(chains, cycles)
            tables = model_tables(model)
            bad = identity_check(model, tables)
            ok = not bad
            all_ok &= ok
            row = dict(core=c, chains=list(chains), cycles=list(cycles),
                       verts=model["verts"], borbs=len(model["borbs"]),
                       bcombos=1 << len(model["borbs"]),
                       identity="OK" if ok else f"FAIL {bad[:3]}")
            v_picks = v_checks = v_bad = 0
            for cf, yf, npick in REAL_JOBS.get((chains, cycles), []):
                np_, ch_, bd_ = validate_real(model, tables, cf, yf,
                                              npick, seed=hash((cf, yf)) & 0xffffffff)
                v_picks += np_; v_checks += ch_; v_bad += bd_
            if v_checks:
                row.update(validate_picks=v_picks, validate_checks=v_checks,
                           validate_bad=v_bad)
                all_ok &= (v_bad == 0)
            rows.append(row)
            print(f"core {c} chains={chains} cycles={cycles}: "
                  f"verts={row['verts']} bcombos={row['bcombos']} "
                  f"identity={row['identity']}"
                  + (f" validate={v_bad}/{v_checks} bad" if v_checks else ""),
                  flush=True)
    verdict = ("CORE<=3 THEOREM CHECKED" if all_ok else "FAILURE")
    report = dict(rows=rows, verdict=verdict, seconds=round(time.time() - t0))
    (REPO_ROOT / "data/op-invariance/tq_core_reduction_theorem.json"
     ).write_text(json.dumps(report, indent=1))
    lines = ["# Core reduction theorem: finite model checks, core size <= 3",
             "",
             "Per-(b-combo, q-pattern, occupancy) deletable counts agree",
             "between each core model and its reverse; Lemma A validated on",
             "real n=7/8 structures (model-table prediction vs ladder oracle).",
             ""]
    for r in rows:
        line = (f"- core {r['core']} chains={r['chains']} cycles={r['cycles']}: "
                f"verts {r['verts']}, {r['bcombos']} b-combos, "
                f"identity {r['identity']}")
        if "validate_checks" in r:
            line += (f", validation {r['validate_bad']}/{r['validate_checks']}"
                     f" bad over {r['validate_picks']} picks")
        lines.append(line)
    lines += ["", f"Verdict: {verdict}"]
    (REPO_ROOT / "results/op-invariance/tq_core_reduction_theorem.md"
     ).write_text("\n".join(lines) + "\n")
    print(f"verdict: {verdict}  [{time.time()-t0:.0f}s]")


if __name__ == "__main__":
    main()
