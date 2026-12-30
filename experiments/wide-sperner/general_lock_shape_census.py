"""General minimal-lock shape census: do C_4-free locks occur in wide(A)?

Thread: wide-sperner full-proof campaign.

Background (notes 2026-07-13-0940, 2026-07-13-1050).  A minimal locked Hall
family of the insertion sweep with all windows THIN is, as a graph on its
middles ("middle graph"), connected with r edges on r-1 vertices, minimum
degree >= 2, and Berge-triangle-free — i.e. a bicyclic graph of theta,
figure-eight, or dumbbell shape with all cycles of length >= 4.  The forced
z-element escape (Lemma Z / Theorem E' and its square generalization) exists
exactly when the middle graph contains a 4-cycle: for a square of thin
windows E={x,a}, F={x,y}, G={y,b}, H={a,b} with distinct lowers and
distinct uppers, z = l_E v l_G = u_F ^ u_H re-routes the four paths
internally, freeing a middle.  Hence:

  SQUARE LAW (conjecture): every minimal thin lock in wide(A) contains a
  C_4 in its middle graph.

The dangerous shapes are the C_4-free bicyclic graphs (girth >= 5):
theta(a,b,c) with pairwise path-length sums >= 5 (smallest: theta(2,3,3),
8 windows on 7 middles; theta(1,4,4), 9 on 8), figure-eights and dumbbells
of two >= 5-cycles.  This census searches every corpus wide poset for such
subgraphs of the thin-window graph satisfying the sweep-side conditions:

  - all r window lowers pairwise distinct;
  - at least r-1 pairwise distinct uppers (old paths are disjoint).

Found configurations would be lock candidates beyond the reach of the
forced-z escape; zero findings support the square law.

Also recorded per poset: number of >= 5-cycles with distinct lowers (the
raw material), squares (C_4 with distinct lowers), and K_{2,3} cross-check.

Run from the repository root, with the owner applet listening:

  bash tools/uv-run python experiments/wide-sperner/general_lock_shape_census.py

Outputs:
  data/wide-sperner/general_lock_shape_census_v1.json
  results/wide-sperner/general_lock_shape_census_v1.md
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

from subcat.paths import REPO_ROOT
from subcat.shard_orders import extended_kappa, kappa_order_covers, weak_order
from subcat.sperner import ranks_and_whitney

sys.path.insert(0, str(Path(REPO_ROOT) / "experiments/wide-sperner"))
from k23_thin_window_lock_census import (  # noqa: E402
    analyze_covers,
    applet_wides,
    atomic_write,
    wide_covers,
)

SOURCE = Path(REPO_ROOT) / "data/wide-sperner/sb_zoo_sweep_v1.json"
JSON_OUT = Path(REPO_ROOT) / "data/wide-sperner/general_lock_shape_census_v1.json"
MD_OUT = Path(REPO_ROOT) / "results/wide-sperner/general_lock_shape_census_v1.md"
DATE = "2026-07-13"

MAX_CYCLE = 6          # cycles of length 5..MAX_CYCLE for fig-8/dumbbell parts
MAX_THETA_PATH = 5     # theta paths up to this length
MAX_CONNECTOR = 2      # dumbbell connector length
MAX_PATHS_PER_PAIR = 40  # cap on s-t path lists (cap hits recorded)


def thin_graph(n, covers, rank):
    """Rank-level thin-window graphs: vertex adjacency with (lower, upper)
    per edge, via the census analyzer's window enumeration."""
    upcov_mask = [0] * n
    dncov_mask = [0] * n
    upcov = [[] for _ in range(n)]
    for a, b in covers:
        upcov_mask[a] |= 1 << b
        dncov_mask[b] |= 1 << a
        upcov[a].append(b)
    windows = {}
    seen = set()
    for p in range(n):
        for X, A in combinations(upcov[p], 2):
            m = upcov_mask[X] & upcov_mask[A]
            while m:
                bit = m & -m
                u = bit.bit_length() - 1
                m ^= bit
                if (p, u) in seen:
                    continue
                seen.add((p, u))
                mid = upcov_mask[p] & dncov_mask[u]
                if bin(mid).count("1") == 2:
                    b1 = mid & -mid
                    x1 = b1.bit_length() - 1
                    x2 = (mid ^ b1).bit_length() - 1
                    windows[frozenset((x1, x2))] = (p, u)
    adj = defaultdict(dict)   # v -> {w: (lower, upper)}
    for key, (p, u) in windows.items():
        x1, x2 = tuple(key)
        adj[x1][x2] = (p, u)
        adj[x2][x1] = (p, u)
    return adj


def edge_data(adj, path):
    """(lowers, uppers) along consecutive pairs of a vertex path/cycle."""
    lows, ups = [], []
    for a, b in zip(path, path[1:]):
        p, u = adj[a][b]
        lows.append(p)
        ups.append(u)
    return lows, ups


def valid_lock(lows, ups):
    r = len(lows)
    return len(set(lows)) == r and len(set(ups)) >= r - 1


def find_cycles(adj, min_len, max_len, deadline=None):
    """All simple cycles with length in [min_len, max_len], deduped.
    Deadline-aware: returns what it found so far (caller records timebox)."""
    cycles = set()
    vertices = sorted(adj)
    pops = 0
    for root in vertices:
        stack = [(root, [root])]
        while stack:
            pops += 1
            if deadline is not None and pops % 20000 == 0 \
                    and time.monotonic() > deadline:
                cycles.add("TIMEBOXED")
                return cycles
            v, path = stack.pop()
            for w in adj[v]:
                if w == root and len(path) >= min_len:
                    canon = frozenset(
                        frozenset(e) for e in zip(path, path[1:] + [root]))
                    cycles.add((tuple(path), canon)) if False else None
                    cycles.add(canon)
                if w > root and w not in path and len(path) < max_len:
                    stack.append((w, path + [w]))
    # rebuild vertex orders for reporting: store as edge-sets only
    return cycles


def cycle_vertices(canon):
    vs = set()
    for e in canon:
        vs |= set(e)
    return vs


def cycle_order(canon):
    """Recover a vertex cyclic order from an edge set of a simple cycle."""
    nbr = defaultdict(list)
    for e in canon:
        a, b = tuple(e)
        nbr[a].append(b)
        nbr[b].append(a)
    start = next(iter(nbr))
    order = [start]
    prev = None
    while True:
        nxt = [w for w in nbr[order[-1]] if w != prev]
        if not nxt:
            break
        prev = order[-1]
        if nxt[0] == start:
            break
        order.append(nxt[0])
    return order


def analyze_level(adj, deadline=None):
    """Search one rank-level thin graph for C_4-free lock shapes."""
    out = Counter()
    witnesses = []

    # --- squares and >=5 cycles with distinct lowers (raw material stats)
    cycles = find_cycles(adj, 4, MAX_CYCLE, deadline)
    if "TIMEBOXED" in cycles:
        cycles.discard("TIMEBOXED")
        out["cycle_dfs_timeboxed"] += 1
    good_cycles = []      # canon edge-sets of >=5-cycles w/ distinct lowers
    for canon in cycles:
        order = cycle_order(canon)
        if len(order) != len(canon):
            continue
        lows, ups = edge_data(adj, order + [order[0]])
        if len(set(lows)) == len(lows):
            if len(canon) == 4:
                out["squares_distinct_lowers"] += 1
            else:
                out[f"cycle{len(canon)}_distinct_lowers"] += 1
                good_cycles.append(canon)

    # --- theta subgraphs with pairwise length sums >= 5 (C_4-free)
    verts = sorted(adj)
    for s in verts:
        if deadline is not None and time.monotonic() > deadline:
            out["theta_timeboxed"] += 1
            break
        # one DFS from s: all simple paths of length <= MAX_THETA_PATH,
        # bucketed by endpoint t > s (internal vertices recorded)
        buckets: dict[int, list[tuple]] = defaultdict(list)
        stack = [(s, (s,))]
        while stack:
            v, path = stack.pop()
            for w in adj[v]:
                if w == s or w in path:
                    continue
                if w > s and len(buckets[w]) <= MAX_PATHS_PER_PAIR:
                    buckets[w].append(path[1:])   # internal vertices only
                if len(path) < MAX_THETA_PATH:
                    stack.append((w, path + (w,)))
        for t, paths in buckets.items():
            if len(paths) < 3:
                continue
            if len(paths) > MAX_PATHS_PER_PAIR:
                out["cap_hits_theta_pairs"] += 1
                paths = paths[:MAX_PATHS_PER_PAIR]
            for trip in combinations(paths, 3):
                lens = sorted(len(p) + 1 for p in trip)
                if lens[0] + lens[1] < 5:
                    continue  # contains a triangle or C_4
                i1, i2, i3 = (set(p) for p in trip)
                if i1 & i2 or i1 & i3 or i2 & i3:
                    continue
                edges_lows, edges_ups = [], []
                ok = True
                for p in trip:
                    seq = [s] + list(p) + [t]
                    lo, up = edge_data(adj, seq)
                    edges_lows += lo
                    edges_ups += up
                r = len(edges_lows)
                if valid_lock(edges_lows, edges_ups):
                    out[f"theta({lens[0]},{lens[1]},{lens[2]})"] += 1
                    if len(witnesses) < 20:
                        witnesses.append({
                            "shape": f"theta{tuple(lens)}", "s": s, "t": t,
                            "paths": [list(p) for p in trip],
                        })

    # --- figure-eights and dumbbells of two >=5-cycles
    if len(good_cycles) > 300:
        out["cap_hits_cycle_list"] += 1
        good_cycles = good_cycles[:300]
    pair_budget_checked = 0
    for c1, c2 in combinations(good_cycles, 2):
        pair_budget_checked += 1
        if deadline is not None and pair_budget_checked % 2000 == 0 \
                and time.monotonic() > deadline:
            out["fig8_dumbbell_timeboxed"] += 1
            break
        v1, v2 = cycle_vertices(c1), cycle_vertices(c2)
        shared = v1 & v2
        if len(shared) == 1:
            lows, ups = [], []
            for canon in (c1, c2):
                order = cycle_order(canon)
                lo, up = edge_data(adj, order + [order[0]])
                lows += lo
                ups += up
            if valid_lock(lows, ups):
                out["figure_eight_ge5"] += 1
                if len(witnesses) < 20:
                    witnesses.append({"shape": "fig8",
                                      "cycles": [sorted(v1), sorted(v2)]})
        elif not shared and MAX_CONNECTOR >= 1:
            # dumbbell: shortest connector path of length <= MAX_CONNECTOR
            # (BFS from v1 limited depth)
            frontier = {v: [v] for v in v1}
            found = None
            for _ in range(MAX_CONNECTOR):
                nxt = {}
                for v, path in frontier.items():
                    for w in adj[v]:
                        if w in v2:
                            found = path + [w]
                            break
                        if w not in v1 and w not in nxt:
                            nxt[w] = path + [w]
                    if found:
                        break
                if found:
                    break
                frontier = nxt
            if found and len(set(found[1:-1]) & (v1 | v2)) == 0:
                lows, ups = [], []
                for canon in (c1, c2):
                    order = cycle_order(canon)
                    lo, up = edge_data(adj, order + [order[0]])
                    lows += lo
                    ups += up
                lo, up = edge_data(adj, found)
                lows += lo
                ups += up
                if valid_lock(lows, ups):
                    out["dumbbell_ge5"] += 1
                    if len(witnesses) < 20:
                        witnesses.append({"shape": "dumbbell",
                                          "cycles": [sorted(v1), sorted(v2)],
                                          "connector": found})
    return out, witnesses


def analyze_poset(n, covers, rank, budget_s=90.0):
    adj_all = thin_graph(n, covers, rank)
    by_rank = defaultdict(dict)
    for v, nb in adj_all.items():
        by_rank[rank[v]][v] = nb
    totals = Counter()
    wits = []
    deadline = time.monotonic() + budget_s
    for j, adj in by_rank.items():
        c, w = analyze_level(adj, deadline)
        totals += c
        for x in w:
            x["rank"] = j
        wits += w
    return totals, wits


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--include-h4", action="store_true")
    parser.add_argument("--skip-zoo", action="store_true")
    parser.add_argument("--limit", type=int, default=None)
    parser.add_argument("--suffix", type=str, default="",
                        help="output filename suffix (e.g. _shards)")
    args = parser.parse_args()
    global JSON_OUT, MD_OUT
    if args.suffix:
        JSON_OUT = JSON_OUT.with_name(
            JSON_OUT.stem + args.suffix + JSON_OUT.suffix)
        MD_OUT = MD_OUT.with_name(MD_OUT.stem + args.suffix + MD_OUT.suffix)
    start = time.monotonic()

    state = {"date": DATE, "agent": "claude", "thread": "wide-sperner",
             "script": "experiments/wide-sperner/general_lock_shape_census.py",
             "command": "bash tools/uv-run python " +
                        " ".join(["experiments/wide-sperner/general_lock_shape_census.py"] + sys.argv[1:]),
             "conventions": "as in k23_thin_window_lock_census_v1 (owner "
                            "applet only; thin window = rank-two interval "
                            "with exactly two middles); lock validity = all "
                            "window lowers pairwise distinct and >= r-1 "
                            "distinct uppers; C_4-free shapes searched: "
                            f"theta paths <= {MAX_THETA_PATH}, cycles 5..{MAX_CYCLE}, "
                            f"dumbbell connector <= {MAX_CONNECTOR}.",
             "posets": [], "errors": [], "partial": True, "timing": {}}

    def flush():
        state["timing"]["elapsed_s"] = round(time.monotonic() - start, 2)
        atomic_write(JSON_OUT, json.dumps(state, indent=1))

    dangerous_total = Counter()

    def record(arm, label, n, covers, rank, extra=None):
        totals, wits = analyze_poset(n, covers, rank)
        dangerous = {k: v for k, v in totals.items()
                     if k.startswith(("theta", "figure", "dumbbell"))}
        row = {"arm": arm, "label": label, "counts": dict(totals),
               "dangerous": dangerous, "witnesses": wits}
        if extra:
            row.update(extra)
        state["posets"].append(row)
        dangerous_total.update(dangerous)
        return row

    # zoo
    if not args.skip_zoo:
        source = json.loads(SOURCE.read_text())
        cases = [c for c in source["cases"]
                 if c.get("status") == "checked" and c.get("v") in (4, 5)]
        cases.sort(key=lambda c: (c["v"], c["n_wides"], c["idx"]))  # smallest first
        if args.limit is not None:
            cases = cases[: args.limit]
        for pos, case in enumerate(cases, 1):
            try:
                wides = applet_wides(case)
                sets, covers, rank, whitney = wide_covers(wides)
                record("zoo", f"zoo idx {case['idx']}", len(sets), covers, rank,
                       extra={"idx": case["idx"], "v": case["v"],
                              "key": case["key"]})
            except Exception as error:
                state["errors"].append({"idx": case["idx"],
                                        "message": f"{type(error).__name__}: {error}"})
                flush()
                raise
            if pos % 25 == 0 or pos == len(cases):
                flush()
                print(f"[zoo {pos}/{len(cases)}] dangerous={dict(dangerous_total)} "
                      f"elapsed={time.monotonic() - start:.0f}s", flush=True)

    groups = ["A3", "B3", "H3", "D4", "A4", "B4", "F4"] + (
        ["H4"] if args.include_h4 else [])
    for g in groups:
        W = weak_order(g)
        exk = extended_kappa(W)
        covers, _ = kappa_order_covers(W, exk)
        rank, whitney, graded = ranks_and_whitney(W["m"], covers)
        record("shard", f"Psi({g})", W["m"], covers, rank)
        flush()
        print(f"[shard {g}] done, dangerous={dict(dangerous_total)}", flush=True)

    state["partial"] = args.limit is not None or args.skip_zoo
    state["dangerous_total"] = dict(dangerous_total)
    state["timing"]["total_wall_s"] = round(time.monotonic() - start, 2)
    flush()

    md = [
        "# General minimal-lock shape census (square law test)",
        "",
        f"- Date: {DATE}  Agent: claude  Thread: wide-sperner",
        "- Script: `experiments/wide-sperner/general_lock_shape_census.py`",
        f"- Command: `{state['command']}`",
        "- Data: `data/wide-sperner/general_lock_shape_census_v1.json`",
        f"- Status: {'complete' if not state['partial'] else 'PARTIAL'}",
        "",
        "## Conventions",
        "",
        state["conventions"],
        "",
        "## Question",
        "",
        "Do C_4-free minimal lock shapes (theta with pairwise path-sums >= 5,",
        "figure-eights/dumbbells of >= 5-cycles) — the shapes with NO forced",
        "z-escape — occur among thin windows with the sweep-side endpoint",
        "conditions, anywhere in the corpus?",
        "",
        "## Verdict",
        "",
        f"DANGEROUS (C_4-free) LOCK SHAPES FOUND: **{dict(dangerous_total) or 'NONE'}**",
        "",
        "## Raw-material statistics (aggregated)",
        "",
    ]
    agg = Counter()
    for r in state["posets"]:
        agg.update(r["counts"])
    for k in sorted(agg):
        md.append(f"- {k}: {agg[k]}")
    md += ["", "## Scope",
           "",
           "Bounded census over the complete n=4,5 string corpus and shard",
           "orders; shapes bounded by the stated caps; supports (does not",
           "prove) the square law.", ""]
    atomic_write(MD_OUT, "\n".join(md))
    print(f"DANGEROUS TOTAL: {dict(dangerous_total)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
