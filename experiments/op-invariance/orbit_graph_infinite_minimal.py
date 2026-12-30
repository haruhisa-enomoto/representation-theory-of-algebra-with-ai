"""Minimal module count for an infinite-type orbit graph, directed case.

Question: what is the smallest number N of indecomposable modules of a
connected representation-directed algebra over an algebraically closed
field whose tau-orbit graph is NOT a disjoint union of Dynkin (ADE)
graphs, i.e. whose simply-laced Coxeter group W(Delta_A) is infinite?

Known witness: Nakayama A5 with rad^2 = 0 has N = 9 and orbit graph
affine D~4 (op-invariance G2 note, 2026-07-17).  This search closes the
strata N <= 8 completely and, as a completeness validation, re-derives
the witnesses at N = 9.

Method.  The AR quiver of a representation-directed algebra is a finite
connected translation quiver without oriented cycles, trivially valued
over an algebraically closed field.  We enumerate all candidate
translation quivers on N vertices by knitting:

  state: vertices created so far; each vertex is open (tau^- not yet
  decided) or closed; arrows recorded; lengths ell() maintained exactly.

  NEWPROJ(S): create a projective p with in-arrows from a subset S of
      open vertices (rad p = direct sum of S, multiplicity-free since
      the valuation is trivial, so ell(p) = 1 + sum ell(S));
  KNIT(u):    create y = tau^-(u) with in-arrows from targets(u)
      (mesh bijection), legal when every in-neighbour of u is closed and
      targets(u) is nonempty; ell(y) = sum ell(targets(u)) - ell(u) >= 1;
  FINISH(u):  declare u injective, legal when every in-neighbour of u is
      closed and the injective mesh equation
      ell(u) = 1 + sum ell(targets(u)) holds (u/soc u = sum of targets).

The incremental length discipline is Iyama's additive-function
realizability condition in its defect-one normalization (composition
length realizes it), so it is a valid necessary filter at every step.

Realizability oracle (owner decision 2026-08-04): Iyama,
"The relationship between homological properties and representation
theoretic realization of artin algebras" (arXiv math/0307392, Trans.
AMS 357 (2005)), Theorem 4.4, equivalence (1-3) <=> (3-3): a finite
admissible artinian translation quiver Q is A(mod Lambda) for an artin
algebra Lambda iff
  (3-1) Q = union over injectives X, n >= 0, of supp theta^+_n X
        (strictness), where theta^+_0 = 1, theta^+_1 = theta^+ and
        theta^+_n X = (theta^+ theta^+_{n-1} X - tau^+ theta^+_{n-2} X)_+
        (positive part, [I3 4.1, 7.2]); artinian means theta^+_n = 0
        for some n (Proposition 4.2(1));
  (3-2) for every injective X with theta^- X != 0 there is n >= 0 with
        eta^+_i X in N(Q - Q^p) for 0 <= i < n and eta^+_{n+1} X = 0,
        where eta^+_0 = theta^-, eta^+_1 = theta^+ theta^- - 1,
        eta^+_i = theta^+ eta^+_{i-1} - tau^+ eta^+_{i-2} (Z-linear,
        untruncated, Section 1.4);
  (3-3) additionally eta^+_n X is a single nonprojective vertex.
Trivially valued quivers are admissible with c = 1.  The Igusa--Todorov
A--D verdict (existing validated battery) is recorded per candidate as
an informational cross-check; the decision is Iyama's criterion.

Final filters on complete quivers: connected, no oriented cycle,
length-1 vertex count = orbit count (the simples), orbit graph
non-Dynkin, then the oracle.  Surviving quivers are candidate AR
quivers reported for explicit realization.  An empty stratum proves
nonexistence for that N: every filter is necessary for the AR quiver
of an actual representation-directed algebra, and over an
algebraically closed field the AR quiver is trivially valued.

Search optimizations: exact memoization of search states up to
isomorphism (signature-refined canonical form over arrows, tau, open
flags, lengths), plus three sound prunes that make the search
goal-directed instead of a census:

  Structural lemma (mesh combinatorics of the construction): KNIT never
  creates a new orbit-graph edge, so orbit-graph edges arise only when
  NEWPROJ attaches a new orbit to the orbits of its radical summands,
  which are live (open-ended) orbits.  Hence the orbit graph is always
  simple without self-edges, frozen orbits (no open vertex) have final
  adjacency, and the graph grows only by attaching new orbits to live
  ones.

  (P1) must-knit budget: out-sets only grow and lengths are positive,
       so an open vertex u with ell(u) < 1 + sum ell(current out(u))
       can never satisfy the injective equation and must be knitted,
       consuming one future vertex each; more must-knits than
       remaining slots kills the branch.
  (P2) frozen components: if the current orbit graph has >= 2
       components and one of them contains no live orbit, the final
       graph cannot be connected.
  (P3) non-Dynkin reachability: if the current orbit graph is entirely
       Dynkin, becoming non-Dynkin needs new orbits: 1 when two live
       orbits share a component (cycle) or a live orbit has degree 3
       (degree-4 vertex), else 2 (bridge then close, or two degree
       raises).  If must-knits plus that minimum exceed the remaining
       budget, the branch cannot reach the target.  Disabled by
       --no-target-prune for census-comparison runs.

Run from repo root:
    bash tools/uv-run python experiments/op-invariance/orbit_graph_infinite_minimal.py \
        --max-vertices 8 [--out-json data/op-invariance/orbit_graph_infinite_minimal.json]
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from collections import deque
from datetime import datetime
from itertools import combinations, permutations
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "experiments" / "op-invariance"))

from it_abcd_battery import it_abcd_ok  # noqa: E402

COEFF_CAP = 10 ** 6  # ladder blow-up guard


# ----------------------------------------------------------------------
# Iyama Theorem 4.4 (3-3) oracle


def iyama_ok(tq):
    """Iyama realizability of a trivially valued translation quiver.

    tq: {"n": int, "arrows": [(x, y), ...], "tau": {y: tau(y)}} with
    integer vertices 0..n-1 (same format as it_abcd_ok).
    Returns (ok, reason).
    """
    n = tq["n"]
    arrows = [tuple(a) for a in tq["arrows"]]
    tau = {int(k): int(v) for k, v in tq["tau"].items()}
    inn = [[] for _ in range(n)]   # theta^+ X = sum of in-neighbours
    out = [[] for _ in range(n)]   # theta^- X = sum of out-neighbours
    for x, y in arrows:
        inn[y].append(x)
        out[x].append(y)
    projs = set(range(n)) - set(tau.keys())
    injs = set(range(n)) - set(tau.values())
    # translation-quiver axiom: every nonprojective has an in-arrow
    for v in range(n):
        if v not in projs and not inn[v]:
            return False, f"nonprojective {v} with empty mesh"
    cap = 2 ** n + 2  # Harada--Sai style safe iteration bound

    def theta_plus(vec):
        w = [0] * n
        for v, c in enumerate(vec):
            if c:
                for u in inn[v]:
                    w[u] += c
        return w

    def tau_plus(vec):
        w = [0] * n
        for v, c in enumerate(vec):
            if c and v in tau:
                w[tau[v]] += c
        return w

    def theta_minus(vec):
        w = [0] * n
        for v, c in enumerate(vec):
            if c:
                for u in out[v]:
                    w[u] += c
        return w

    # artinian: truncated ladders theta^+_n X die for every X
    covered = set()
    for x in range(n):
        prev2 = [1 if v == x else 0 for v in range(n)]  # theta^+_0
        prev1 = theta_plus(prev2)                        # theta^+_1
        if x in injs:
            covered |= {v for v in range(n) if prev2[v]}
            covered |= {v for v in range(n) if prev1[v]}
        steps = 0
        while any(prev1):
            t = theta_plus(prev1)
            s = tau_plus(prev2)
            cur = [max(t[v] - s[v], 0) for v in range(n)]
            if any(c > COEFF_CAP for c in cur):
                return False, f"artinian fails at {x}: ladder blow-up"
            prev2, prev1 = prev1, cur
            if x in injs:
                covered |= {v for v in range(n) if cur[v]}
            steps += 1
            if steps > cap:
                return False, f"artinian fails at {x}: no termination"
    # (3-1) strictness
    if covered != set(range(n)):
        missing = sorted(set(range(n)) - covered)
        return False, f"strictness (3-1) fails: uncovered {missing}"
    # (3-2) + (3-3): Nakayama-pair right ladder from each injective
    for x in injs:
        e_x = [1 if v == x else 0 for v in range(n)]
        eta0 = theta_minus(e_x)
        if not any(eta0):
            continue  # theta^- X = 0: exempt
        etas = [eta0]
        # eta^+_1 = theta^+ theta^- - 1
        t = theta_plus(eta0)
        etas.append([t[v] - e_x[v] for v in range(n)])
        ok_x = False
        for nn in range(cap):
            while len(etas) < nn + 2:
                i = len(etas)
                t = theta_plus(etas[i - 1])
                s = tau_plus(etas[i - 2])
                nxt = [t[v] - s[v] for v in range(n)]
                if any(abs(c) > COEFF_CAP for c in nxt):
                    return False, f"(3-2) ladder blow-up at injective {x}"
                etas.append(nxt)
            # prefix: eta_i in N(Q - Q^p) for i < nn
            prefix = all(
                all(c >= 0 for c in etas[i])
                and not any(etas[i][p] for p in projs)
                for i in range(nn)
            )
            if not prefix:
                break  # larger nn keeps the same broken prefix
            if any(etas[nn + 1]):
                continue
            # eta_nn must be a single nonprojective vertex
            support = [v for v in range(n) if etas[nn][v]]
            if (len(support) == 1 and etas[nn][support[0]] == 1
                    and support[0] not in projs):
                ok_x = True
            break  # eta_{nn+1} = 0 makes larger nn degenerate
        if not ok_x:
            return False, f"(3-3) fails at injective {x}"
    return True, "ok"


# ----------------------------------------------------------------------
# orbit-graph classification


def is_dynkin_component(adj, comp):
    """Whether the connected simple graph induced on comp is ADE."""
    edges = sum(len(adj[v] & comp) for v in comp) // 2
    if edges >= len(comp):
        return False  # contains a cycle
    degs = sorted(len(adj[v] & comp) for v in comp)
    if degs and degs[-1] >= 4:
        return False  # contains D~4
    branch = [v for v in comp if len(adj[v] & comp) == 3]
    if len(branch) >= 2:
        return False  # contains D~n
    if not branch:
        return True  # path: type A
    b = branch[0]
    legs = []
    for start in adj[b] & comp:
        length, prev, cur = 1, b, start
        while True:
            nxt = (adj[cur] & comp) - {prev}
            if not nxt:
                break
            prev, cur = cur, nxt.pop()
            length += 1
        legs.append(length)
    legs.sort()
    a, c, d = legs
    if a == 1 and c == 1:
        return True  # type D
    if a == 1 and c == 2 and d in (2, 3, 4):
        return True  # E6, E7, E8
    return False


def orbit_graph_status(n_orbits, orbit_of, arrows):
    """Return (adjacency sets, has_self_edge, all_components_dynkin)."""
    adj = [set() for _ in range(n_orbits)]
    self_edge = False
    for u, v in arrows:
        a, b = orbit_of[u], orbit_of[v]
        if a == b:
            self_edge = True
        else:
            adj[a].add(b)
            adj[b].add(a)
    seen = set()
    dynkin = True
    for s in range(n_orbits):
        if s in seen:
            continue
        comp = set()
        dq = deque([s])
        while dq:
            v = dq.popleft()
            if v in comp:
                continue
            comp.add(v)
            dq.extend(adj[v] - comp)
        seen |= comp
        if not is_dynkin_component(adj, comp):
            dynkin = False
    return adj, self_edge, dynkin


# ----------------------------------------------------------------------
# knitting enumeration with state memoization


class State:
    __slots__ = ("tau", "ell", "out", "inn", "open_", "orbit")

    def __init__(self):
        self.tau = []
        self.ell = []
        self.out = []
        self.inn = []
        self.open_ = []
        self.orbit = []

    def clone(self):
        s = State.__new__(State)
        s.tau = self.tau[:]
        s.ell = self.ell[:]
        s.out = [set(x) for x in self.out]
        s.inn = [set(x) for x in self.inn]
        s.open_ = self.open_[:]
        s.orbit = self.orbit[:]
        return s

    @property
    def n(self):
        return len(self.tau)


def state_canonical_key(st, perm_budget=200000):
    """Canonical form of (arrows, tau, open flags) up to vertex relabeling.

    Signature refinement (Weisfeiler-Leman style) shrinks the permutation
    blocks; the residual block permutations are enumerated exactly.
    """
    nv = st.n
    verts = range(nv)
    depth = [0] * nv
    for v in verts:
        u, d = st.tau[v], 0
        while u is not None:
            d += 1
            u = st.tau[u]
        depth[v] = d
    sig = {
        v: (len(st.inn[v]), len(st.out[v]), depth[v], st.ell[v], st.open_[v])
        for v in verts
    }
    for _ in range(2):
        newsig = {}
        for v in verts:
            newsig[v] = (
                sig[v],
                tuple(sorted(sig[u] for u in st.inn[v])),
                tuple(sorted(sig[u] for u in st.out[v])),
                sig[st.tau[v]] if st.tau[v] is not None else None,
            )
        # compress
        codes = {s: i for i, s in enumerate(sorted(set(newsig.values())))}
        sig = {v: codes[newsig[v]] for v in verts}
    groups = {}
    for v in verts:
        groups.setdefault(sig[v], []).append(v)
    blocks = [groups[k] for k in sorted(groups)]
    order_base = [v for block in blocks for v in block]
    total = 1
    for b in blocks:
        for i in range(2, len(b) + 1):
            total *= i
    arrows = [(u, v) for u in verts for v in st.out[u]]
    tau_pairs = [(v, st.tau[v]) for v in verts if st.tau[v] is not None]
    opens = [v for v in verts if st.open_[v]]
    if total > perm_budget:
        # fall back: refined signature multiset (sound for memo only if
        # exact; instead skip memoization for this state)
        return None

    def perms():
        def rec(i, acc):
            if i == len(blocks):
                yield acc
                return
            for p in permutations(blocks[i]):
                yield from rec(i + 1, acc + list(p))
        yield from rec(0, [])

    best = None
    for image in perms():
        pos = {orig: idx for idx, orig in enumerate(image)}
        key = (
            tuple(sorted((pos[u], pos[v]) for u, v in arrows)),
            tuple(sorted((pos[a], pos[b]) for a, b in tau_pairs)),
            tuple(sorted(pos[v] for v in opens)),
        )
        if best is None or key < best:
            best = key
    return best


def enumerate_quivers(max_n, stats, target_prune=True):
    """Return completed candidate quivers with <= max_n vertices."""
    results = {}
    visited = set()

    def eligible(st, u):
        return st.open_[u] and all(not st.open_[w] for w in st.inn[u])

    def prunable(st):
        nv = st.n
        budget = max_n - nv
        # (P1) must-knit: ell(u) < 1 + sum ell(out(u)) can never finish
        must_knit = sum(
            1 for u in range(nv)
            if st.open_[u]
            and st.ell[u] < 1 + sum(st.ell[t] for t in st.out[u])
        )
        if must_knit > budget:
            return True
        # orbit graph on current orbits; live = orbit with an open vertex
        orbits = sorted(set(st.orbit))
        live = {st.orbit[u] for u in range(nv) if st.open_[u]}
        adj = {o: set() for o in orbits}
        for u in range(nv):
            for v in st.out[u]:
                a, b = st.orbit[u], st.orbit[v]
                if a != b:
                    adj[a].add(b)
                    adj[b].add(a)
        comps = []
        seen = set()
        for s in orbits:
            if s in seen:
                continue
            comp = set()
            dq = deque([s])
            while dq:
                v = dq.popleft()
                if v in comp:
                    continue
                comp.add(v)
                dq.extend(adj[v] - comp)
            seen |= comp
            comps.append(comp)
        # (P2) a component without a live orbit can never reconnect
        if len(comps) >= 2 and any(not (c & live) for c in comps):
            return True
        # (P3) reachability of a non-Dynkin orbit graph
        if target_prune and orbits:
            adj_list = [adj[o] for o in range(len(orbits))]
            dynkin = all(is_dynkin_component(adj_list, c) for c in comps)
            if dynkin:
                need1 = any(len(c & live) >= 2 for c in comps) or any(
                    len(adj[o]) >= 3 for o in live)
                min_new = 1 if need1 else 2
                if must_knit + min_new > budget:
                    return True
        return False

    def finalize(st):
        nv = st.n
        if nv < 2:
            return
        seen = {0}
        dq = deque([0])
        while dq:
            v = dq.popleft()
            for w in st.out[v] | st.inn[v]:
                if w not in seen:
                    seen.add(w)
                    dq.append(w)
        if len(seen) != nv:
            return
        indeg = [len(st.inn[v]) for v in range(nv)]
        dq = deque([v for v in range(nv) if indeg[v] == 0])
        cnt = 0
        while dq:
            v = dq.popleft()
            cnt += 1
            for w in st.out[v]:
                indeg[w] -= 1
                if indeg[w] == 0:
                    dq.append(w)
        if cnt != nv:
            return
        n_orbits = len(set(st.orbit))
        if sum(1 for v in range(nv) if st.ell[v] == 1) != n_orbits:
            return
        stats["complete"] += 1
        arrows = sorted((u, v) for u in range(nv) for v in st.out[u])
        tau_map = {v: st.tau[v] for v in range(nv) if st.tau[v] is not None}
        adj, self_edge, dynkin = orbit_graph_status(n_orbits, st.orbit, arrows)
        if dynkin and not self_edge:
            return
        key = state_canonical_key(st)
        if key is not None and key in results:
            return
        results[key or ("raw", tuple(arrows), tuple(sorted(tau_map.items())))] = {
            "n": nv,
            "arrows": arrows,
            "tau": tau_map,
            "orbit": st.orbit[:],
            "ell": st.ell[:],
            "n_orbits": n_orbits,
            "self_edge": self_edge,
            "orbit_adj": [sorted(a) for a in adj],
        }

    def dfs(st):
        stats["nodes"] += 1
        nv = st.n
        if all(not o for o in st.open_) and nv >= 2:
            finalize(st)
            return
        if nv and prunable(st):
            stats["pruned"] += 1
            return
        # at the vertex cap no new vertices or arrows can appear, so any
        # open vertex violating its injective equation can never close
        if nv == max_n:
            for u in range(nv):
                if st.open_[u] and st.ell[u] != 1 + sum(
                        st.ell[t] for t in st.out[u]):
                    return
        open_verts = [v for v in range(nv) if st.open_[v]]
        for u in open_verts:
            if not eligible(st, u):
                continue
            tgts = st.out[u]
            s_t = sum(st.ell[t] for t in tgts)
            if st.ell[u] == 1 + s_t:
                s2 = st.clone()
                s2.open_[u] = False
                push(s2)
            if tgts and nv < max_n:
                new_ell = s_t - st.ell[u]
                if new_ell >= 1:
                    s2 = st.clone()
                    y = s2.n
                    s2.tau.append(u)
                    s2.ell.append(new_ell)
                    s2.out.append(set())
                    s2.inn.append(set(tgts))
                    s2.open_.append(True)
                    s2.orbit.append(s2.orbit[u])
                    s2.open_[u] = False
                    for t in tgts:
                        s2.out[t].add(y)
                    push(s2)
        if nv < max_n:
            if nv == 0:
                s2 = st.clone()
                s2.tau.append(None)
                s2.ell.append(1)
                s2.out.append(set())
                s2.inn.append(set())
                s2.open_.append(True)
                s2.orbit.append(0)
                push(s2)
            else:
                for size in range(1, len(open_verts) + 1):
                    for S in combinations(open_verts, size):
                        s2 = st.clone()
                        p = s2.n
                        s2.tau.append(None)
                        s2.ell.append(1 + sum(s2.ell[u] for u in S))
                        s2.out.append(set())
                        s2.inn.append(set())
                        s2.open_.append(True)
                        s2.orbit.append(max(s2.orbit) + 1)
                        for u in S:
                            s2.out[u].add(p)
                        push(s2)

    def push(st):
        key = state_canonical_key(st)
        if key is not None:
            if key in visited:
                stats["memo_hits"] += 1
                return
            visited.add(key)
        dfs(st)

    push(State())
    return list(results.values())


# ----------------------------------------------------------------------


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-vertices", type=int, default=8)
    ap.add_argument("--no-target-prune", action="store_true",
                    help="disable prune P3 for census-comparison runs")
    ap.add_argument("--out-json", type=Path,
                    default=REPO_ROOT / "data/op-invariance/orbit_graph_infinite_minimal.json")
    args = ap.parse_args()

    t0 = time.time()
    stats = {"nodes": 0, "complete": 0, "memo_hits": 0, "pruned": 0}
    candidates = enumerate_quivers(args.max_vertices, stats,
                                   target_prune=not args.no_target_prune)
    t1 = time.time()

    report = []
    for cand in sorted(candidates, key=lambda c: c["n"]):
        tq = {"n": cand["n"],
              "arrows": [list(a) for a in cand["arrows"]],
              "tau": {str(k): v for k, v in cand["tau"].items()}}
        ok, reason = iyama_ok(tq)
        it_ok, it_reason = it_abcd_ok(tq)
        cand["iyama_accepted"] = bool(ok)
        cand["iyama_reason"] = reason
        cand["it_accepted"] = bool(it_ok)
        cand["it_reason"] = it_reason
        if bool(ok) != bool(it_ok):
            print(f"ORACLE DISAGREEMENT on N={cand['n']} {cand['arrows']}: "
                  f"iyama={reason} it={it_reason}")
        report.append(cand)

    accepted = [c for c in report if c["iyama_accepted"]]
    out = {
        "generated": datetime.now().astimezone().isoformat(timespec="seconds"),
        "max_vertices": args.max_vertices,
        "target_prune": not args.no_target_prune,
        "search_nodes": stats["nodes"],
        "memo_hits": stats["memo_hits"],
        "pruned": stats["pruned"],
        "complete_quivers": stats["complete"],
        "non_dynkin_candidates": len(report),
        "iyama_accepted": len(accepted),
        "oracle": "Iyama arXiv math/0307392 Theorem 4.4 (1-3)<=>(3-3); "
                  "Igusa-Todorov A-D recorded as cross-check",
        "elapsed_seconds": round(t1 - t0, 2),
        "candidates": report,
    }
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(out, indent=1))
    print(f"max N = {args.max_vertices}: {stats['nodes']} search nodes "
          f"({stats['memo_hits']} memo hits, {stats['pruned']} pruned), "
          f"{stats['complete']} complete, "
          f"{len(report)} non-Dynkin candidates, "
          f"{len(accepted)} accepted by Iyama, {t1 - t0:.1f}s")
    for c in accepted:
        print(f"  ACCEPTED N={c['n']} orbits={c['n_orbits']} "
              f"ell={c['ell']} arrows={c['arrows']} tau={c['tau']} "
              f"IT={c['it_accepted']}")


if __name__ == "__main__":
    main()
