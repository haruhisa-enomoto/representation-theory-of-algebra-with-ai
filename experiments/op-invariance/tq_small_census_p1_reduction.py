"""Exhaustive small-n census, tube strata, and the |P|=1 reduction.

Background (see note 2026-07-28 on the psi-orbit calculus): translation
incidence says exactly that the arrow set of a valid TQ is a union of
orbits of psi(u,v) = (tau v, u) on ordered vertex pairs (orbits through
loops are forbidden).  This lets us enumerate ALL valid TQs on a given
tau-structure, and classifies arrows on (one chain + cycles) into four
family types: chain-internal, door families (chain-cycle), cycle-internal
difference families, cycle-cycle offset families.

Parts:

A. Exhaustive census: every valid TQ on every tau-structure with n <= 6
   and at most 13 psi-orbits, both profiles compared.  (Structures with
   more orbits are skipped and counted; they are arrow-sparse-in-tau,
   chains-heavy structures.)

B. Tube strata: cycle Z_m + door chain of length 1, door set S, internal
   difference families Dint (closed under d -> 1-d).  Within the family
   Gamma(S,Dint)^rev iso Gamma(-S-1,Dint), so TQ-OP here is the door-word
   reflection identity B_k(S) = B_k(-S).  Checked for all S up to
   rotation: m <= 11 with Dint empty, m <= 9 with all nonempty Dint.
   (With Dint empty deletability is the one-step rule T subset S+1, so
   that stratum is trivial; the content is Dint nonempty.)

C. Reverse-isomorphism statistics: search for an anti-automorphism
   (Gamma iso Gamma^rev) for random TQs stratified by |P|.  At |P| = 1
   almost all random TQs are reverse-isomorphic, but NOT all: the
   asymmetric tube (m = 6, S = {0,1,3}) has no anti-automorphism yet
   satisfies TQ-OP.  At |P| >= 2 reverse-isomorphism fails generically.

D. |P|=1 reduction checks: for random |P|=1 TQs,
   (i)  cut-invariance: LP(Gamma - bot) == LP(Gamma - top) (proved:
        the two cuts are isomorphic via chain shift + simultaneous
        cycle rotation);
   (ii) boundary identity: per-size counts of Q-deletable sets avoiding
        bot equal S-deletable sets avoiding top (locality);
   (iii) both-endpoint balance B_k = B'_k (the remaining open piece:
        with (i),(ii) and induction it is equivalent to |P|=1 TQ-OP).

E. Pointwise no-gos: D-deletability is NOT reversal-invariant set by
   set (any |P|, and |P|=1 with both endpoints in D).

F. Tube sharpenings: (i) two-door tubes WITH internal arrows (mesh
   killing + generically no anti-automorphism) still satisfy the
   reflection identity (m <= 6 exhaustive up to simultaneous rotation);
   (ii) mesh killing is real in tubes: deletability differs from plain
   reachability from m = 4 on (minimal specimen: S = {0},
   Dint = {2,3}, T = {0,1,2}: the only certifying path c -> z1 -> z0
   -> z2 is the mesh composite at z2, so Hom(c, z2) = 0);
   (iii) SPLIT: per-size counts of plain-reach-deletable sets and of
   killed sets are SEPARATELY invariant under door reflection S -> -S.

Run from repo root:
    uv run python experiments/op-invariance/tq_small_census_p1_reduction.py
"""
from __future__ import annotations

import json
import random
import sys
import time
from collections import defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "experiments" / "op-invariance"))

from ladder_profile_translation_quivers import ladder_good, reverse_tq
from tq_orbit_surgery_transpose_mesh import rand_tq, tau_chains


# ---------- shared helpers ----------

def tau_structures(n):
    def parts(rem, minlen):
        if rem == 0:
            yield []
        for l in range(minlen, rem + 1):
            for rest in parts(rem - l, l):
                yield [l] + rest
    for csum in range(n + 1):
        for chains in parts(csum, 1):
            for cycles in parts(n - csum, 1):
                yield chains, cycles


def build_tau(chains, cycles):
    tau = {}
    v = 0
    for L in chains:
        ch = list(range(v, v + L))
        for i in range(1, L):
            tau[ch[i]] = ch[i - 1]
        v += L
    for m in cycles:
        cy = list(range(v, v + m))
        for i in range(m):
            tau[cy[i]] = cy[(i - 1) % m]
        v += m
    return tau, v


def psi_orbits(n, tau):
    inv_tau = {w: v for v, w in tau.items()}
    seen = set()
    orbits = []
    for u0 in range(n):
        for v0 in range(n):
            if (u0, v0) in seen:
                continue
            orb = set()
            stack = [(u0, v0)]
            while stack:
                (u, v) = stack.pop()
                if (u, v) in orb:
                    continue
                orb.add((u, v))
                if v in tau:
                    stack.append((tau[v], u))
                if u in inv_tau:
                    stack.append((v, inv_tau[u]))
            seen |= orb
            if all(a != b for (a, b) in orb):
                orbits.append(sorted(orb))
    return orbits


def profile(n, arrows, tau):
    in_nbrs = defaultdict(list)
    for (s, t) in arrows:
        in_nbrs[t].append(s)
    pm = sum(1 << v for v in range(n) if v not in tau)
    LP = [0] * (n + 1)
    for Dm in range(1 << n):
        good, term = ladder_good(n, in_nbrs, tau, pm, Dm, 6 * n + 12)
        if term and good:
            LP[bin(Dm).count('1')] += 1
    return LP


def deletable_mask(n, in_nbrs, tau, pm, Dm, cap):
    good, term = ladder_good(n, in_nbrs, tau, pm, Dm, cap)
    return term and good


# ---------- part A: exhaustive small-n census ----------

def part_a(nmax=6, orbit_cap=13):
    grand = fails = 0
    skipped = []
    per_n = {}
    for n in range(2, nmax + 1):
        n_structs = n_quivers = 0
        for chains, cycles in tau_structures(n):
            tau, _ = build_tau(chains, cycles)
            orbits = psi_orbits(n, tau)
            if len(orbits) > orbit_cap:
                skipped.append((n, tuple(chains), tuple(cycles), len(orbits)))
                continue
            n_structs += 1
            rev_tau = {w: v for v, w in tau.items()}
            for pick in range(1 << len(orbits)):
                arrows = [a for i, o in enumerate(orbits) if pick >> i & 1
                          for a in o]
                lp = profile(n, arrows, tau)
                lpr = profile(n, [(b, a) for (a, b) in arrows], rev_tau)
                n_quivers += 1
                grand += 1
                if lp != lpr:
                    fails += 1
        per_n[n] = {"structures": n_structs, "quivers": n_quivers}
    return {"per_n": per_n, "total_quivers": grand, "op_failures": fails,
            "skipped_structures": len(skipped),
            "skipped_detail": [list(s) for s in skipped]}


# ---------- part B: tube strata ----------

def tube_profile(m, S, Dset):
    n = m + 1
    arrows = [(a % m, m) for a in S] + [(m, (a + 1) % m) for a in S]
    for d in Dset:
        arrows += [(i, (i + d) % m) for i in range(m)]
    tau = {i: (i - 1) % m for i in range(m)}
    in_nbrs = defaultdict(list)
    for (s, t) in set(arrows):
        in_nbrs[t].append(s)
    LP = [0] * (n + 1)
    LP[0] = 1
    for mask in range(1 << m):
        good, term = ladder_good(n, in_nbrs, tau, 1 << m, mask | (1 << m),
                                 6 * n + 12)
        if term and good:
            LP[bin(mask | (1 << m)).count('1')] += 1
    return LP


def necklaces(m):
    seen = set()
    out = []
    for mask in range(1, 1 << m):
        if mask in seen:
            continue
        x = mask
        orb = set()
        for _ in range(m):
            x = ((x << 1) | (x >> (m - 1))) & ((1 << m) - 1)
            orb.add(x)
        seen |= orb
        out.append(mask)
    return out


def part_b():
    total = fails = 0
    # plain tubes (trivial stratum, kept for the record)
    plain = 0
    for m in range(3, 12):
        for mask in necklaces(m):
            S = [i for i in range(m) if mask >> i & 1]
            Sr = [(-a - 1) % m for a in S]
            if tube_profile(m, S, ()) != tube_profile(m, Sr, ()):
                fails += 1
            plain += 1
            total += 1
    # internal-arrow tubes
    internal = 0
    for m in range(4, 10):
        classes = []
        used = set()
        for d in range(2, m):
            if d in used:
                continue
            cl = {d, (1 - d) % m} - {0, 1}
            used |= cl
            classes.append(sorted(cl))
        for pick in range(1, 1 << len(classes)):
            Dset = [d for i, cl in enumerate(classes) if pick >> i & 1
                    for d in cl]
            for mask in necklaces(m):
                S = [i for i in range(m) if mask >> i & 1]
                Sr = [(-a - 1) % m for a in S]
                if tube_profile(m, S, Dset) != tube_profile(m, Sr, Dset):
                    fails += 1
                internal += 1
                total += 1
    return {"plain_cases": plain, "internal_cases": internal,
            "total": total, "failures": fails}


# ---------- part C: reverse-isomorphism statistics ----------

def anti_auto_exists(tq):
    import itertools
    n = tq["n"]
    tau = tq["tau"]
    E = set(map(tuple, tq["arrows"]))
    chains = tau_chains(n, tau)
    onchain = set(v for ch in chains for v in ch)
    cyc = []
    seen = set()
    for v in range(n):
        if v in onchain or v in seen:
            continue
        z = [v]
        w = tau[v]
        while w != v:
            z.append(w)
            w = tau[w]
        z = [z[0]] + z[1:][::-1]
        seen.update(z)
        cyc.append(z)
    ch_by_len = {}
    for i, ch in enumerate(chains):
        ch_by_len.setdefault(len(ch), []).append(i)
    by_len = {}
    for i, z in enumerate(cyc):
        by_len.setdefault(len(z), []).append(i)

    def gen_chain_maps():
        groups = list(ch_by_len.values())
        for perms in itertools.product(
                *[itertools.permutations(g) for g in groups]):
            m = {}
            for g, pm in zip(groups, perms):
                for i, j in zip(g, pm):
                    A, B = chains[i], chains[j]
                    for t, v in enumerate(A):
                        m[v] = B[len(B) - 1 - t]
            yield m

    def gen_cycle_maps():
        groups = list(by_len.values())
        opts = []
        for g in groups:
            m0 = len(cyc[g[0]]) if g else 1
            opts.append([(pm, offs) for pm in itertools.permutations(g)
                         for offs in itertools.product(range(m0),
                                                       repeat=len(g))])
        for choice in itertools.product(*opts):
            m = {}
            for g, (pm, offs) in zip(groups, choice):
                for i, j, c in zip(g, pm, offs):
                    Z, Zp = cyc[i], cyc[j]
                    ml = len(Z)
                    for t, v in enumerate(Z):
                        m[v] = Zp[(c - t) % ml]
            yield m

    for cm in gen_chain_maps():
        for zm in gen_cycle_maps():
            rho = {**cm, **zm}
            if all((rho[v], rho[u]) in E for (u, v) in E):
                return True
    return False


def part_c(seed=31337, per_stratum=150):
    rng = random.Random(seed)
    by_p = {}
    fails_by_p = {}
    trials = 0
    while trials < 4000 and (min(by_p.values()) if len(by_p) == 3
                             else 0) < per_stratum:
        trials += 1
        n = rng.choice([4, 5, 6, 7])
        tq = rand_tq(n, rng)
        p = sum(1 for v in range(n) if v not in tq["tau"])
        if p == 0 or p > 3 or by_p.get(p, 0) >= per_stratum:
            continue
        by_p[p] = by_p.get(p, 0) + 1
        if not anti_auto_exists(tq):
            fails_by_p[p] = fails_by_p.get(p, 0) + 1
    # the handcrafted asymmetric tube: no anti-automorphism, TQ-OP holds
    S = [0, 1, 3]
    arrows = [(a, 6) for a in S] + [(6, (a + 1) % 6) for a in S]
    tau = {i: (i - 1) % 6 for i in range(6)}
    tube = {"n": 7, "arrows": arrows, "tau": tau}
    lp = profile(7, arrows, tau)
    lpr = profile(7, [(b, a) for (a, b) in arrows],
                  {w: v for v, w in tau.items()})
    return {"sampled": by_p, "no_anti_auto": fails_by_p,
            "asym_tube_has_anti_auto": anti_auto_exists(tube),
            "asym_tube_profiles_equal": lp == lpr}


# ---------- part D: |P|=1 reduction checks ----------

def part_d(seed=606060, count=300):
    rng = random.Random(seed)
    tqs = 0
    cut_bad = bnd_bad = B_bad = 0
    while tqs < count:
        n = rng.choice([4, 5, 6, 7, 8])
        tq = rand_tq(n, rng)
        P = [v for v in range(n) if v not in tq["tau"]]
        if len(P) != 1:
            continue
        tqs += 1
        tqr = reverse_tq(tq)
        orb = tau_chains(n, tq["tau"])[0]
        top, bot = orb[0], orb[-1]
        inn = defaultdict(list)
        innr = defaultdict(list)
        for (s, t) in tq["arrows"]:
            inn[t].append(s)
        for (s, t) in tqr["arrows"]:
            innr[t].append(s)
        pm = 1 << top
        im = 1 << bot
        qa = [0] * (n + 1)
        sa = [0] * (n + 1)
        Bq = [0] * (n + 1)
        Bs = [0] * (n + 1)
        for Dm in range(1, 1 << n):
            d1 = deletable_mask(n, inn, tq["tau"], pm, Dm, 6 * n + 12)
            d2 = deletable_mask(n, innr, tqr["tau"], im, Dm, 6 * n + 12)
            k = bin(Dm).count('1')
            hastop = Dm >> top & 1
            hasbot = Dm >> bot & 1
            if d1:
                if not hasbot:
                    qa[k] += 1
                else:
                    Bq[k] += 1
            if d2:
                if not hastop:
                    sa[k] += 1
                else:
                    Bs[k] += 1
        if qa != sa:
            bnd_bad += 1
        if Bq != Bs:
            B_bad += 1
        if len(orb) >= 2:
            # cut-invariance (proved; machine check of the isomorphism)
            keepb = [v for v in range(n) if v != bot]
            keept = [v for v in range(n) if v != top]

            def cut_profile(keep, tau0, arrows0):
                idx = {v: i for i, v in enumerate(keep)}
                arr = [(idx[s], idx[t]) for (s, t) in arrows0
                       if s in idx and t in idx]
                ta = {idx[v]: idx[w] for v, w in tau0.items()
                      if v in idx and w in idx}
                return profile(len(keep), arr, ta)

            if cut_profile(keepb, tq["tau"], tq["arrows"]) != \
                    cut_profile(keept, tq["tau"], tq["arrows"]):
                cut_bad += 1
    return {"tqs": tqs, "cut_invariance_failures": cut_bad,
            "boundary_identity_failures": bnd_bad,
            "both_endpoint_balance_failures": B_bad}


# ---------- part E: pointwise no-gos ----------

def part_e(seed=424242, count=200):
    rng = random.Random(seed)
    tqs = sets_checked = fails = both_checked = both_fails = 0
    while tqs < count:
        n = rng.choice([4, 5, 6, 7])
        tq = rand_tq(n, rng)
        tqs += 1
        tqr = reverse_tq(tq)
        inn = defaultdict(list)
        innr = defaultdict(list)
        for (s, t) in tq["arrows"]:
            inn[t].append(s)
        for (s, t) in tqr["arrows"]:
            innr[t].append(s)
        pm = sum(1 << v for v in range(n) if v not in tq["tau"])
        im = sum(1 << v for v in range(n) if v not in tqr["tau"])
        chains = tau_chains(n, tq["tau"])
        p1 = len([v for v in range(n) if v not in tq["tau"]]) == 1
        for Dm in range(1, 1 << n):
            d1 = deletable_mask(n, inn, tq["tau"], pm, Dm, 6 * n + 12)
            d2 = deletable_mask(n, innr, tqr["tau"], im, Dm, 6 * n + 12)
            sets_checked += 1
            if d1 != d2:
                fails += 1
            if p1 and chains:
                orb = chains[0]
                if (Dm >> orb[0] & 1) and (Dm >> orb[-1] & 1):
                    both_checked += 1
                    if d1 != d2:
                        both_fails += 1
    return {"tqs": tqs, "sets": sets_checked, "pointwise_fails": fails,
            "p1_both_endpoint_sets": both_checked,
            "p1_both_endpoint_pointwise_fails": both_fails}


# ---------- part F: tube sharpenings ----------

def diff_classes(m):
    classes = []
    used = set()
    for d in range(2, m):
        if d in used:
            continue
        cl = {d, (1 - d) % m} - {0, 1}
        used |= cl
        classes.append(sorted(cl))
    return classes


def two_door_profile(m, S1, S2, Dset):
    n = m + 2
    arrows = set()
    for (S, cdoor) in ((S1, m), (S2, m + 1)):
        arrows |= {(a % m, cdoor) for a in S} | \
                  {(cdoor, (a + 1) % m) for a in S}
    for d in Dset:
        arrows |= {(i, (i + d) % m) for i in range(m)}
    tau = {i: (i - 1) % m for i in range(m)}
    inn = defaultdict(list)
    for (s, t) in arrows:
        inn[t].append(s)
    pm = (1 << m) | (1 << (m + 1))
    LP = [0] * (n + 1)
    LP[0] = 1
    for doors in (1, 2, 3):
        dm = ((doors & 1) << m) | ((doors >> 1) << (m + 1))
        for mask in range(1 << m):
            good, term = ladder_good(n, inn, tau, pm, mask | dm, 6 * n + 12)
            if term and good:
                LP[bin(mask | dm).count('1')] += 1
    return LP


def part_f():
    # (i) two-door internal-arrow census, m <= 6 exhaustive
    twodoor = twodoor_fails = 0
    for m in range(4, 7):
        classes = diff_classes(m)
        seen = set()
        reps = []
        for m1 in range(1, 1 << m):
            for m2 in range(1, 1 << m):
                if (m1, m2) in seen:
                    continue
                x, y = m1, m2
                for _ in range(m):
                    x = ((x << 1) | (x >> (m - 1))) & ((1 << m) - 1)
                    y = ((y << 1) | (y >> (m - 1))) & ((1 << m) - 1)
                    seen.add((x, y))
                reps.append((m1, m2))
        for pick in range(1, 1 << len(classes)):
            Dset = [d for i, cl in enumerate(classes) if pick >> i & 1
                    for d in cl]
            for (m1, m2) in reps:
                S1 = [i for i in range(m) if m1 >> i & 1]
                S2 = [i for i in range(m) if m2 >> i & 1]
                lp = two_door_profile(m, S1, S2, Dset)
                lpr = two_door_profile(m, [(-a - 1) % m for a in S1],
                                       [(-a - 1) % m for a in S2], Dset)
                twodoor += 1
                if lp != lpr:
                    twodoor_fails += 1
    # (ii)+(iii) split test: ladder vs plain reach, m <= 8
    split = split_lad_fails = split_plain_fails = 0
    kill_configs = 0
    for m in range(4, 9):
        classes = diff_classes(m)
        for pick in range(1, 1 << len(classes)):
            Dset = [d for i, cl in enumerate(classes) if pick >> i & 1
                    for d in cl]
            seen_s = set()
            for smask in range(1, 1 << m):
                if smask in seen_s:
                    continue
                x = smask
                for _ in range(m):
                    x = ((x << 1) | (x >> (m - 1))) & ((1 << m) - 1)
                    seen_s.add(x)
                S = [i for i in range(m) if smask >> i & 1]
                Sr = [(-a) % m for a in S]

                def cnts(SS):
                    n = m + 1
                    arrows = set([(a % m, m) for a in SS] +
                                 [(m, (a + 1) % m) for a in SS])
                    for d in Dset:
                        arrows |= {(i, (i + d) % m) for i in range(m)}
                    tau = {i: (i - 1) % m for i in range(m)}
                    inn = defaultdict(list)
                    outn = defaultdict(list)
                    for (s, t) in arrows:
                        inn[t].append(s)
                        outn[s].append(t)
                    lad = [0] * (m + 2)
                    plain = [0] * (m + 2)
                    diff = 0
                    for mask in range(1 << m):
                        T = set(i for i in range(m) if mask >> i & 1)
                        k = len(T) + 1
                        good, term = ladder_good(n, inn, tau, 1 << m,
                                                 mask | (1 << m), 6 * n + 12)
                        dl = term and good
                        seen2 = {m}
                        stack = [m]
                        while stack:
                            u = stack.pop()
                            for w in outn[u]:
                                if w in T and w not in seen2:
                                    seen2.add(w)
                                    stack.append(w)
                        pl = T <= seen2
                        if dl:
                            lad[k] += 1
                        if pl:
                            plain[k] += 1
                        if dl != pl:
                            diff += 1
                    return lad, plain, diff

                l1, p1, d1 = cnts(S)
                l2, p2, d2 = cnts(Sr)
                split += 1
                if d1 or d2:
                    kill_configs += 1
                if l1 != l2:
                    split_lad_fails += 1
                if p1 != p2:
                    split_plain_fails += 1
    return {"twodoor_internal_cases": twodoor,
            "twodoor_failures": twodoor_fails,
            "split_cases": split,
            "configs_with_killing": kill_configs,
            "ladder_reflection_failures": split_lad_fails,
            "plain_reach_reflection_failures": split_plain_fails}


def main():
    t0 = time.time()
    results = {}
    for name, fn in [("A_exhaustive_census", part_a),
                     ("B_tube_strata", part_b),
                     ("C_reverse_isomorphism", part_c),
                     ("D_p1_reduction", part_d),
                     ("E_pointwise_nogo", part_e),
                     ("F_tube_sharpenings", part_f)]:
        t = time.time()
        results[name] = fn()
        results[name]["seconds"] = round(time.time() - t, 1)
        print(name, {k: v for k, v in results[name].items()
                     if k != "skipped_detail"})
    results["total_seconds"] = round(time.time() - t0, 1)

    data_path = REPO_ROOT / "data" / "op-invariance" / \
        "tq_small_census_p1_reduction.json"
    data_path.write_text(json.dumps(results, indent=2))

    a, b, c, d, e, f_ = (results["A_exhaustive_census"],
                         results["B_tube_strata"],
                         results["C_reverse_isomorphism"],
                         results["D_p1_reduction"],
                         results["E_pointwise_nogo"],
                         results["F_tube_sharpenings"])
    md = [
        "# Small-n census, tube strata, |P|=1 reduction",
        "",
        "Generated by "
        "`experiments/op-invariance/tq_small_census_p1_reduction.py`.",
        "",
        f"- Part A: exhaustive census of ALL valid TQs with n <= 6 on "
        f"tau-structures with <= 13 psi-orbits: {a['total_quivers']} "
        f"quivers, {a['op_failures']} TQ-OP failures; "
        f"{a['skipped_structures']} orbit-rich structures skipped.",
        f"- Part B: tube strata: {b['plain_cases']} plain + "
        f"{b['internal_cases']} internal-arrow cases, "
        f"{b['failures']} failures of the door-word reflection identity.",
        f"- Part C: anti-automorphism search (seed 31337): sampled "
        f"{c['sampled']}, no anti-automorphism {c['no_anti_auto']}; "
        f"asymmetric tube m=6 S={{0,1,3}}: anti-auto "
        f"{c['asym_tube_has_anti_auto']}, profiles equal "
        f"{c['asym_tube_profiles_equal']}.",
        f"- Part D: {d['tqs']} random |P|=1 TQs (seed 606060): "
        f"cut-invariance failures {d['cut_invariance_failures']}, "
        f"boundary-identity failures {d['boundary_identity_failures']}, "
        f"both-endpoint balance failures "
        f"{d['both_endpoint_balance_failures']}.",
        f"- Part E: pointwise reversal-invariance of deletability fails on "
        f"{e['pointwise_fails']}/{e['sets']} sets ({e['tqs']} TQs, seed "
        f"424242); at |P|=1 with both chain endpoints in D it still fails "
        f"on {e['p1_both_endpoint_pointwise_fails']}/"
        f"{e['p1_both_endpoint_sets']}.",
        f"- Part F: two-door tubes with internal arrows: "
        f"{f_['twodoor_internal_cases']} cases (m <= 6 exhaustive up to "
        f"simultaneous rotation), {f_['twodoor_failures']} failures.  "
        f"Split test ({f_['split_cases']} (m,S,Dint) classes, m <= 8, "
        f"{f_['configs_with_killing']} with real mesh killing): ladder "
        f"reflection failures {f_['ladder_reflection_failures']}, "
        f"plain-reach reflection failures "
        f"{f_['plain_reach_reflection_failures']} — the tube identity "
        f"splits into a reachability identity plus a killed balance.",
        "",
    ]
    res_path = REPO_ROOT / "results" / "op-invariance" / \
        "tq_small_census_p1_reduction.md"
    res_path.write_text("\n".join(md))
    print("wrote", data_path)
    print("wrote", res_path)


if __name__ == "__main__":
    main()
