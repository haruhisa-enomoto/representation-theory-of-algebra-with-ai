#!/usr/bin/env python3
"""Three-geometry interaction probe: L_Q, L_S, L_I on one ground set ind A.

Conventions (printed with every table; thread: image-closed, strand:
three-geometry interaction): left GF(2) quiver representations via
subcat.gf2rep; q(T)/s(T)/h(T) = ind Gen / ind Cogen / intersection closures
on subsets of ind A (bitmasks); L_Q/L_S/L_I their fixed families.  All
closures are computed first-principles from trace/reject (no masks reused).
Split projectives/injectives of a closed set C are its deletable points in
the respective geometry (ex-q(C) = sp(C), ex-s(C) = si(C): two-geometries
row 1; Theorem D for h).

Checks per case:
  K1  join-family identity: L_I = { Q cap S : Q in L_Q, S in L_S }.
  K2  tight-pair criterion: for all (Q,S) in L_Q x L_S,
      [q(Q&S)=Q and s(Q&S)=S]  <=>  [sp(Q) subset S and si(S) subset Q].
  K3  fiber-interval: for Q in L_Q, {X in L_I : q(X)=Q} =
      [ h(sp(Q)), Q ] cap L_I; dually for s.  Also: is the minimal section
      Q -> h(sp(Q)) monotone? (recorded, not asserted)
  K4  copoint transfer: Cop_h(x) subset Cop_q(x) cup Cop_s(x), and
      Cop_q(x) cap Cop_s(x) subset Cop_h(x); mu_I(x) <= mu_Q(x)+mu_S(x);
      survival criterion for K in Cop_q(x): K in Cop_h(x) <=> for every
      y outside K cup {x}: x in s(K|y) (dual for s-copoints);
      data: does mu_I(x) >= max(mu_Q,mu_S)(x) hold? (recorded)
  K5  circuit union: h-stems at r = minimal elements of
      { C cup D : C a q-stem at r, D an s-stem at r }.
  K6  dependency digraphs: Gamma_h subset Gamma_q cup Gamma_s; acyclicity
      of all three; LM-chain supersolvability of all three lattices when
      |L| <= SS_CAP, cross-checked against Gamma-acyclicity (two-geometries
      row 19 criterion, computational re-verification).
  K7  shuffle (two-geometries Q1 for the join geometry = L_I): search for
      an h-word that is NOT a shuffle of a q-feasible word and an
      s-feasible word (frontier DP; exhaustive DFS with memo for
      n <= EXH_N, capped DFS + random trials above).
  K8  invariant comparison data: width of copoint posets (cdim by
      Edelman-Saks), alpha = max #extreme points over closed sets,
      Caratheodory = max stem size; subadditivity h <= q + s recorded
      per invariant.

Usage:  bash tools/uv-run python experiments/image-closed/li_three_geometry_interaction.py
"""

from __future__ import annotations

import json
from pathlib import Path

from subcat.gf2rep import (
    GenCogenEngine,
    build_cyclic_nakayama,
    build_d4_subspace,
    build_loop,
    build_looptrap,
    build_two_socket_trap,
    build_type_a,
)

REPO_ROOT = Path(__file__).resolve().parents[2]
DATA_OUT = REPO_ROOT / "data/image-closed/li_three_geometry_interaction.json"
RESULTS_OUT = REPO_ROOT / "results/image-closed/li_three_geometry_interaction.md"

RUN_DATE = "2026-07-16"
SS_CAP = 300          # direct LM-chain supersolvability up to this lattice size
EXH_N = 7             # exhaustive shuffle DFS up to this many indecomposables
DFS_NODE_CAP = 300_000
RANDOM_TRIALS = 4_000

CASES = [
    (build_type_a("A2_linear", 2, [(0, 1)]),),
    (build_type_a("A3_linear", 3, [(0, 1), (1, 2)]),),
    (build_type_a("A3_sink", 3, [(0, 1), (2, 1)]),),
    (build_type_a("A3_source", 3, [(1, 0), (1, 2)]),),
    (build_type_a("A4_linear", 4, [(0, 1), (1, 2), (2, 3)]),),
    (build_type_a("A4_sink3", 4, [(0, 1), (1, 2), (3, 2)]),),
    (build_type_a("A4_zigzag", 4, [(0, 1), (2, 1), (2, 3)]),),
    (build_loop("loop_x3", 3),),
    (build_type_a("nakayama_lin_n3_r2", 3, [(0, 1), (1, 2)], max_len=2),),
    (build_cyclic_nakayama("nakayama_cyc_n3_r2", 3, 2),),
    (build_cyclic_nakayama("nakayama_cyc_n3_r3", 3, 3),),
    (build_looptrap("looptrap_r2", 2),),
    (build_looptrap("looptrap_r3", 3),),
    (build_looptrap("looptrap_r4", 4),),
    (build_looptrap("looptrap_r5", 5),),
    (build_d4_subspace("d4_subspace"),),
    (build_two_socket_trap("two_socket_trap"),),
]


def popcount(x: int) -> int:
    return bin(x).count("1")


def bits(mask: int) -> list[int]:
    return [i for i in range(mask.bit_length()) if (mask >> i) & 1]


def closed_family(cl: list[int], n: int) -> list[int]:
    return [T for T in range(1 << n) if cl[T] == T]


def extreme_points(cl: list[int], C: int) -> int:
    """ex(C) for closed C: the x in C with C \\ x closed."""
    ex = 0
    for x in bits(C):
        if cl[C & ~(1 << x)] == C & ~(1 << x):
            ex |= 1 << x
    return ex


def copoints(cl: list[int], fam: list[int], n: int) -> list[list[int]]:
    """cop[x] = list of maximal cl-closed sets avoiding x."""
    cop: list[list[int]] = [[] for _ in range(n)]
    full = (1 << n) - 1
    for C in fam:
        rest = full & ~C
        for x in bits(rest):
            maximal = True
            for y in bits(rest & ~(1 << x)):
                if not (cl[C | (1 << y)] >> x) & 1:
                    maximal = False
                    break
            if maximal:
                cop[x].append(C)
    return cop


def stems(cl: list[int], n: int, r: int) -> list[int]:
    """Minimal T (bitmask, r not in T) with r in cl(T): rooted-circuit stems."""
    out = []
    rbit = 1 << r
    universe = [T for T in range(1 << n) if not T & rbit and (cl[T] >> r) & 1]
    universe.sort(key=popcount)
    for T in universe:
        if any(S != T and S & ~T == 0 for S in out):
            continue
        if all(not (cl[T & ~(1 << t)] >> r) & 1 for t in bits(T)):
            out.append(T)
    return out


def minimal_sets(cands: set[int]) -> set[int]:
    kept: list[int] = []
    for u in sorted(cands, key=popcount):
        if not any(v & ~u == 0 for v in kept):
            kept.append(u)
    return set(kept)


def gamma_edges(all_stems: list[list[int]], n: int) -> set[tuple[int, int]]:
    edges = set()
    for r in range(n):
        for T in all_stems[r]:
            for t in bits(T):
                edges.add((t, r))
    return edges


def is_acyclic(edges: set[tuple[int, int]], n: int) -> bool:
    adj = [[] for _ in range(n)]
    for a, b in edges:
        adj[a].append(b)
    state = [0] * n

    def dfs(v: int) -> bool:
        state[v] = 1
        for w in adj[v]:
            if state[w] == 1 or (state[w] == 0 and not dfs(w)):
                return False
        state[v] = 2
        return True

    return all(state[v] or dfs(v) for v in range(n))


def poset_width(elems: list[int]) -> int:
    """Width of the inclusion poset on bitmask elems (Dilworth via matching)."""
    m = len(elems)
    less = [[a != b and elems[a] & ~elems[b] == 0 for b in range(m)] for a in range(m)]
    match_r = [-1] * m

    def augment(a: int, seen: list[bool]) -> bool:
        for b in range(m):
            if less[a][b] and not seen[b]:
                seen[b] = True
                if match_r[b] == -1 or augment(match_r[b], seen):
                    match_r[b] = a
                    return True
        return False

    matching = sum(augment(a, [False] * m) for a in range(m))
    return m - matching


def lm_supersolvable(masks: list[int]) -> bool:
    """LM-chain supersolvability (repo convention, cf. li_supersolvable_probe)."""
    L = sorted(masks, key=lambda t: (popcount(t), t))
    idx = {t: i for i, t in enumerate(L)}
    full = L[-1]

    def join(a: int, b: int) -> int:
        u = a | b
        best = full
        for c in L:
            if u & ~c == 0 and popcount(c) < popcount(best):
                best = c
        return best

    jn = {}
    for a in L:
        for b in L:
            jn[a, b] = join(a, b)
    lm = set()
    for mmid in L:
        ok = True
        for x in L:
            for y in L:
                if x & ~y:
                    continue
                if jn[x, mmid] & y != jn[x, mmid & y]:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            lm.add(mmid)
    covers = {t: [] for t in L}
    for t in L:
        k = popcount(t)
        for d in L:
            if t & ~d == 0 and popcount(d) == k + 1:
                covers[t].append(d)
    stack = [0] if 0 in lm else []
    seen = {0}
    while stack:
        t = stack.pop()
        if t == full:
            return True
        for d in covers[t]:
            if d in lm and d not in seen:
                seen.add(d)
                stack.append(d)
    return False


# ------------------------------------------------------------------
# K7: shuffle frontier DP
# ------------------------------------------------------------------


def shuffle_search(q: list[int], s: list[int], h: list[int], n: int,
                   exhaustive: bool) -> dict:
    """Search for an h-word (build-up convention: all prefixes h-open) that is
    not a shuffle of a q-open-increment word and an s-open-increment word.
    Openness: P is g-open iff the complement of P is g-closed."""
    full = (1 << n) - 1

    def is_open(cl: list[int], P: int) -> bool:
        c = full & ~P
        return cl[c] == c

    qopen = [is_open(q, P) for P in range(1 << n)]
    sopen = [is_open(s, P) for P in range(1 << n)]
    hopen = [is_open(h, P) for P in range(1 << n)]

    def step_frontier(frontier: frozenset[int], P: int, y: int) -> frozenset[int]:
        out = set()
        for A in frontier:
            if qopen[A | (1 << y)]:
                out.add(A | (1 << y))
            B = P & ~A
            if sopen[B | (1 << y)]:
                out.add(A)
        return frozenset(out)

    counterexample: list[int] | None = None
    nodes = 0

    if exhaustive:
        memo: set[tuple[int, frozenset[int]]] = set()

        def dfs(P: int, frontier: frozenset[int], word: list[int]) -> bool:
            nonlocal counterexample, nodes
            nodes += 1
            if not frontier:
                rest = [y for y in range(n) if not (P >> y) & 1]
                # extend arbitrarily to a full h-word (always possible)
                cur, tail = P, []
                while cur != full:
                    for y in range(n):
                        if not (cur >> y) & 1 and hopen[cur | (1 << y)]:
                            tail.append(y)
                            cur |= 1 << y
                            break
                    else:
                        return False  # should not happen in an antimatroid
                counterexample = word + tail
                return True
            if P == full:
                return False
            key = (P, frontier)
            if key in memo:
                return False
            memo.add(key)
            for y in range(n):
                if (P >> y) & 1 or not hopen[P | (1 << y)]:
                    continue
                if dfs(P | (1 << y), step_frontier(frontier, P, y), word + [y]):
                    return True
            return False

        found = dfs(0, frozenset({0}), [])
        return {"mode": "exhaustive", "nodes": nodes,
                "counterexample": counterexample, "all_shuffle": not found}

    # capped DFS + random greedy trials
    import random

    rng = random.Random(20260716)
    memo2: set[tuple[int, frozenset[int]]] = set()
    stack: list[tuple[int, frozenset[int], tuple[int, ...]]] = [(0, frozenset({0}), ())]
    while stack and nodes < DFS_NODE_CAP and counterexample is None:
        P, frontier, word = stack.pop()
        nodes += 1
        if not frontier:
            counterexample = list(word)
            break
        key = (P, frontier)
        if key in memo2:
            continue
        memo2.add(key)
        ys = [y for y in range(n) if not (P >> y) & 1 and hopen[P | (1 << y)]]
        rng.shuffle(ys)
        for y in ys:
            stack.append((P | (1 << y), step_frontier(frontier, P, y), word + (y,)))
    trials_bad = 0
    for _ in range(RANDOM_TRIALS):
        P, frontier = 0, frozenset({0})
        word: list[int] = []
        while P != full:
            ys = [y for y in range(n) if not (P >> y) & 1 and hopen[P | (1 << y)]]
            y = rng.choice(ys)
            frontier = step_frontier(frontier, P, y)
            P |= 1 << y
            word.append(y)
            if not frontier:
                trials_bad += 1
                if counterexample is None:
                    counterexample = word
                break
    return {"mode": "capped", "nodes": nodes, "random_trials": RANDOM_TRIALS,
            "random_bad": trials_bad, "counterexample": counterexample,
            "all_shuffle": None if counterexample is None else False}


# ------------------------------------------------------------------


def analyze(case: dict) -> dict:
    eng = GenCogenEngine(case)
    assert eng.relations_hold()
    n = eng.n
    full = (1 << n) - 1
    names = [rep.name for rep in eng.inds]
    q, s, h = eng.closures()
    LQ, LS, LI = closed_family(q, n), closed_family(s, n), closed_family(h, n)
    report: dict = {"case": case["name"], "n_ind": n,
                    "sizes": {"LQ": len(LQ), "LS": len(LS), "LI": len(LI)}}
    print(f"\n== {case['name']}  n={n}  |LQ|={len(LQ)} |LS|={len(LS)} |LI|={len(LI)}")

    # K1 join family
    LI_set = set(LI)
    prods = {Q & S for Q in LQ for S in LS}
    report["K1_join_family"] = prods == LI_set
    print(f"K1 join-family identity: {report['K1_join_family']}")

    # sp/si via deletability in the respective geometry
    spq = {Q: extreme_points(q, Q) for Q in LQ}
    sis = {S: extreme_points(s, S) for S in LS}

    # K2 tight pairs
    k2_ok = True
    tight_count = 0
    for Q in LQ:
        for S in LS:
            X = Q & S
            tight = q[X] == Q and s[X] == S
            crit = (spq[Q] & ~S) == 0 and (sis[S] & ~Q) == 0
            if tight != crit:
                k2_ok = False
            tight_count += tight
    report["K2_tight_criterion"] = k2_ok
    report["K2_tight_pairs"] = tight_count
    assert tight_count == len(LI)
    print(f"K2 tight-pair criterion: {k2_ok} (tight pairs = |LI| = {tight_count})")

    # K3 fiber intervals (q side and s side)
    k3_ok = True
    bottoms = {}
    for Q in LQ:
        bot = h[spq[Q]]
        bottoms[Q] = bot
        fiber = {X for X in LI if q[X] == Q}
        interval = {X for X in LI if bot & ~X == 0 and X & ~Q == 0}
        if fiber != interval:
            k3_ok = False
    for S in LS:
        bot = h[sis[S]]
        fiber = {X for X in LI if s[X] == S}
        interval = {X for X in LI if bot & ~X == 0 and X & ~S == 0}
        if fiber != interval:
            k3_ok = False
    mono = all(bottoms[Q1] & ~bottoms[Q2] == 0
               for Q1 in LQ for Q2 in LQ if Q1 & ~Q2 == 0)
    report["K3_fiber_intervals"] = k3_ok
    report["K3_min_section_monotone"] = mono
    print(f"K3 fiber-intervals: {k3_ok}; minimal section monotone: {mono}")

    # K4 copoints
    cq, cs, ch = copoints(q, LQ, n), copoints(s, LS, n), copoints(h, LI, n)
    k4_upper = True
    k4_lower = True
    k4_survival = True
    mu_rows = []
    mu_sub = True
    mu_lower_ok = True
    for x in range(n):
        Cq, Cs, Ch = set(cq[x]), set(cs[x]), set(ch[x])
        if not Ch <= (Cq | Cs):
            k4_upper = False
        if not (Cq & Cs) <= Ch:
            k4_lower = False
        for K in Cq:
            pred = all((s[K | (1 << y)] >> x) & 1
                       for y in bits(full & ~K & ~(1 << x)))
            if pred != (K in Ch):
                k4_survival = False
        for K in Cs:
            pred = all((q[K | (1 << y)] >> x) & 1
                       for y in bits(full & ~K & ~(1 << x)))
            if pred != (K in Ch):
                k4_survival = False
        muq, mus, mui = len(Cq), len(Cs), len(Ch)
        mu_rows.append({"x": names[x], "mu_Q": muq, "mu_S": mus, "mu_I": mui})
        if mui > muq + mus:
            mu_sub = False
        if mui < max(muq, mus):
            mu_lower_ok = False
    report["K4_transfer_upper"] = k4_upper
    report["K4_transfer_lower"] = k4_lower
    report["K4_survival_criterion"] = k4_survival
    report["K4_mu_subadditive"] = mu_sub
    report["K4_mu_lower_max"] = mu_lower_ok
    report["K4_mu_profile"] = mu_rows
    print(f"K4 copoint transfer: upper {k4_upper}, lower {k4_lower}, "
          f"survival criterion {k4_survival}, mu_I<=mu_Q+mu_S {mu_sub}, "
          f"mu_I>=max {mu_lower_ok}")

    # K5 circuit union + K6 digraphs
    stq = [stems(q, n, r) for r in range(n)]
    sts = [stems(s, n, r) for r in range(n)]
    sth = [stems(h, n, r) for r in range(n)]
    k5_ok = True
    for r in range(n):
        cands = {C | D for C in stq[r] for D in sts[r]}
        if minimal_sets(cands) != set(sth[r]):
            k5_ok = False
    report["K5_circuit_union"] = k5_ok
    print(f"K5 h-stems = minimal unions: {k5_ok}")

    Gq, Gs, Gh = gamma_edges(stq, n), gamma_edges(sts, n), gamma_edges(sth, n)
    k6_sub = Gh <= (Gq | Gs)
    ac = {"q": is_acyclic(Gq, n), "s": is_acyclic(Gs, n), "h": is_acyclic(Gh, n)}
    report["K6_gamma_subset"] = k6_sub
    report["K6_acyclic"] = ac
    print(f"K6 Gamma_h subset union: {k6_sub}; acyclic q/s/h: "
          f"{ac['q']}/{ac['s']}/{ac['h']}")
    ss = {}
    for tag, fam in (("q", LQ), ("s", LS), ("h", LI)):
        if len(fam) <= SS_CAP:
            ss[tag] = lm_supersolvable(fam)
            if ss[tag] != ac[tag]:
                print(f"  !! SS({tag}) = {ss[tag]} but Gamma acyclic = {ac[tag]}")
    report["K6_lm_supersolvable"] = ss
    print(f"K6 LM-chain SS (|L|<={SS_CAP}): {ss}")

    # K7 shuffle
    k7 = shuffle_search(q, s, h, n, exhaustive=n <= EXH_N)
    if k7["counterexample"] is not None:
        k7["counterexample_names"] = [names[y] for y in k7["counterexample"]]
    report["K7_shuffle"] = k7
    print(f"K7 shuffle [{k7['mode']}]: all_shuffle={k7['all_shuffle']} "
          f"nodes={k7['nodes']}"
          + (f" CE={k7.get('counterexample_names')}" if k7["counterexample"] else ""))

    # K8 invariants
    inv = {}
    for tag, cl, fam, cop, st in (("q", q, LQ, cq, stq), ("s", s, LS, cs, sts),
                                  ("h", h, LI, ch, sth)):
        cops = [K for x in range(n) for K in cop[x]]
        # copoint poset elements are (x, K); order by inclusion of K with same-
        # ground comparability: Edelman-Saks uses the set of copoints ordered
        # by inclusion (as convex sets).  Distinct (x,K) share K only if K is
        # a copoint at two points; the poset is on the convex sets themselves.
        uniq = sorted(set(cops))
        inv[tag] = {
            "n_copoints": len(uniq),
            "cdim_width": poset_width(uniq),
            "alpha": max(popcount(extreme_points(cl, C)) for C in fam),
            "caratheodory": max((popcount(T) for r in range(n) for T in st[r]),
                                default=0),
        }
    inv["subadditive"] = {
        k: inv["h"][k] <= inv["q"][k] + inv["s"][k]
        for k in ("cdim_width", "alpha", "caratheodory")
    }
    report["K8_invariants"] = inv
    print(f"K8 cdim(width) q/s/h: {inv['q']['cdim_width']}/{inv['s']['cdim_width']}"
          f"/{inv['h']['cdim_width']}; alpha: {inv['q']['alpha']}/"
          f"{inv['s']['alpha']}/{inv['h']['alpha']}; Car: "
          f"{inv['q']['caratheodory']}/{inv['s']['caratheodory']}/"
          f"{inv['h']['caratheodory']}; subadd: {inv['subadditive']}")
    return report


def main() -> None:
    print(__doc__)
    reports = [analyze(case) for (case,) in CASES]
    payload = {
        "schema": "image_closed_three_geometry_interaction_v1",
        "date": RUN_DATE,
        "command": "bash tools/uv-run python experiments/image-closed/"
                   "li_three_geometry_interaction.py",
        "conventions": __doc__,
        "ss_cap": SS_CAP, "exh_n": EXH_N, "dfs_node_cap": DFS_NODE_CAP,
        "random_trials": RANDOM_TRIALS,
        "reports": reports,
    }
    DATA_OUT.write_text(json.dumps(payload, indent=1))

    def flag(rep, key):
        v = rep.get(key)
        return {True: "yes", False: "NO", None: "?"}.get(v, str(v))

    lines = [
        "# Three-geometry interaction probe (L_Q, L_S, L_I)", "",
        f"Script: `experiments/image-closed/li_three_geometry_interaction.py`",
        f"Command: `{payload['command']}`", f"Date: {RUN_DATE}", "",
        "Conventions: see script docstring (printed in full in the JSON).", "",
        "| case | n | LQ/LS/LI | K1 | K2 | K3 | K4 up/low/surv | mu sub/max | K5 "
        "| Gq/Gs/Gh acyclic | K7 shuffle | cdim q/s/h | Car q/s/h |",
        "|---|---|---|---|---|---|---|---|---|---|---|---|---|"[:-5],
    ]
    for r in reports:
        ac = r["K6_acyclic"]
        i = r["K8_invariants"]
        k7 = r["K7_shuffle"]
        shf = ("all-shuffle" if k7["all_shuffle"] else
               "CE!" if k7["counterexample"] is not None else "no CE found")
        lines.append(
            f"| {r['case']} | {r['n_ind']} | {r['sizes']['LQ']}/{r['sizes']['LS']}"
            f"/{r['sizes']['LI']} | {flag(r,'K1_join_family')} "
            f"| {flag(r,'K2_tight_criterion')} | {flag(r,'K3_fiber_intervals')} "
            f"| {flag(r,'K4_transfer_upper')}/{flag(r,'K4_transfer_lower')}/"
            f"{flag(r,'K4_survival_criterion')} "
            f"| {flag(r,'K4_mu_subadditive')}/{flag(r,'K4_mu_lower_max')} "
            f"| {flag(r,'K5_circuit_union')} "
            f"| {ac['q']}/{ac['s']}/{ac['h']} | {shf} "
            f"| {i['q']['cdim_width']}/{i['s']['cdim_width']}/{i['h']['cdim_width']} "
            f"| {i['q']['caratheodory']}/{i['s']['caratheodory']}/"
            f"{i['h']['caratheodory']} |")
    lines += ["", "Minimal-section monotonicity and LM-chain SS flags per case "
                  "are in the JSON payload.", ""]
    RESULTS_OUT.write_text("\n".join(lines))
    print(f"\nwrote {DATA_OUT}\nwrote {RESULTS_OUT}")


if __name__ == "__main__":
    main()
