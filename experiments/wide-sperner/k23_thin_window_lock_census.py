"""K_{2,3} thin-window insertion-lock census over the wide-poset corpus.

Thread: wide-sperner full-proof campaign (owner-approved 2026-07-11).

Context.  The symmetric-linkage route (notes 2026-07-11-2348, 2026-07-12-0022 /
-0028 / -0048) proves that any five feasible equal-rank demands in wide(A)
admit vertex-disjoint saturated paths, and that the FIRST unresolved
six-path insertion lock is forced to be a K_{2,3} configuration: six
rank-two windows, each with EXACTLY two middles (thin), whose middle pairs
form the graph K_{2,3} on five rank-j elements {X,Y} x {A1,A2,A3}, with the
six window lower endpoints pairwise distinct.  (The join identities
A_i v A_j = X v Y then force all six upper endpoints pairwise distinct
automatically; see the session note accompanying this script.)

This census searches every stored wide poset for that exact incidence core:

  HIT  = five distinct rank-j elements X, Y, A1, A2, A3 such that all six
         pairs {X,Ai}, {Y,Ai} are exact middle pairs of thin rank-two
         windows and the six lower endpoints are pairwise distinct.

  NEAR = same but with at least one coincidence among the six lower
         endpoints (recorded per coincidence pattern).

Also recorded: thin-window counts, thin squares C4 = K_{2,2} with four
distinct lowers (cycle-rank-1 precursors, not locks), and maximum common
thin-neighbourhood sizes.

Corpus arms:
  1. built-in controls (Boolean B5, chain product C3^3, and a hand-built
     abstract graded poset that DOES contain a K_{2,3} - detector self-test);
  2. the applet-certified representation-finite string zoo (n = 4, 5 complete:
     654 + 183 cases; n = 3 with --include-v3), algebra data solely from the
     owner's Kotlin FD-applet;
  3. Coxeter shard orders Psi(W) (= wide posets of preprojective algebras)
     for A3, B3, H3, D4, A4, B4, F4 and (with --include-h4) H4.

Run from the repository root, with the owner applet listening:

  bash tools/uv-run python experiments/wide-sperner/k23_thin_window_lock_census.py

Outputs:
  data/wide-sperner/k23_thin_window_lock_census_v1.json
  results/wide-sperner/k23_thin_window_lock_census_v1.md
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

from subcat.paths import REPO_ROOT
from subcat.sperner import cover_reduction, ranks_and_whitney
from subcat.shard_orders import extended_kappa, kappa_order_covers, weak_order

DATE = "2026-07-13"
AGENT = "claude"
THREAD = "wide-sperner"
SCRIPT = "experiments/wide-sperner/k23_thin_window_lock_census.py"
SOURCE = Path(REPO_ROOT) / "data/wide-sperner/sb_zoo_sweep_v1.json"
JSON_OUT = Path(REPO_ROOT) / "data/wide-sperner/k23_thin_window_lock_census_v1.json"
MD_OUT = Path(REPO_ROOT) / "results/wide-sperner/k23_thin_window_lock_census_v1.md"
BASE = os.environ.get("FD_APPLET_URL", "http://127.0.0.1:8080/api")
CID = "wsp-claude-k23-v1"
LABELS = "abcdefghij"
CONVENTIONS = (
    "wide(Lambda) is ordered by inclusion of its indecomposable-member set; "
    "rank is graded inclusion rank (= |semibrick|); a thin window is a "
    "rank-two interval with exactly two middles; a K23 hit is five distinct "
    "same-rank elements X,Y,A1,A2,A3 with all six pairs {X,Ai},{Y,Ai} exact "
    "thin middle pairs and six pairwise-distinct window lower endpoints. "
    "Algebra enumeration is solely by the owner's Kotlin FD-applet; shard "
    "orders via lib/python/subcat/shard_orders.py (kappa/CLO conventions of "
    "the owner's arXiv:2201.00595)."
)


# ----------------------------------------------------------------- applet ---

def request(path: str, data: dict | list | None = None, timeout: float = 300.0):
    url = f"{BASE}{path}?client_id={CID}"
    raw = None if data is None else json.dumps(data).encode()
    req = urllib.request.Request(
        url,
        data=raw,
        headers={"Content-Type": "application/json"} if raw is not None else {},
    )
    last = None
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as response:
                return response.status, response.read().decode()
        except urllib.error.HTTPError as error:
            return error.code, error.read().decode(errors="replace")
        except (urllib.error.URLError, OSError) as error:
            last = error
            if attempt < 2:
                time.sleep(1.0)
    raise RuntimeError(f"request failed after 3 attempts: {path}: {last}")


def get_json(path: str):
    status, body = request(path)
    if status // 100 != 2:
        raise RuntimeError(f"GET {path} -> HTTP {status}: {body[:300]}")
    return json.loads(body)


def case_body(case: dict) -> dict:
    v = case["v"]
    return {
        "quiver": {
            "vertices": [str(i + 1) for i in range(v)],
            "arrows": [
                {"label": LABELS[i], "from": str(s + 1), "to": str(t + 1)}
                for i, (s, t) in enumerate(case["arrows"])
            ],
        },
        "monoRelations": case["mono_relations"],
        "biRelations": [],
    }


def applet_wides(case: dict) -> list[list[str]]:
    status, text = request("/algebra", case_body(case))
    if status // 100 != 2:
        raise RuntimeError(f"POST /algebra -> HTTP {status}: {text[:300]}")
    status, text = request("/rf-algebra")
    if status // 100 != 2:
        raise RuntimeError(f"GET /rf-algebra -> HTTP {status}: {text[:300]}")
    info = get_json("/algebra-info")
    if "Representation-finite" not in str(info.get("className", "")):
        raise RuntimeError(f"not representation-finite: {info.get('className')}")
    return [sorted(map(str, w)) for w in get_json("/subcat/wide")]


def wide_covers(wides: list[list[str]]):
    sets = [frozenset(w) for w in wides]
    if len(set(sets)) != len(sets):
        raise RuntimeError("duplicate wide member sets from applet")
    sets.sort(key=lambda w: (len(w), sorted(w)))
    relations = [
        (i, j)
        for i, lo in enumerate(sets)
        for j, up in enumerate(sets)
        if i != j and lo < up
    ]
    covers = cover_reduction(len(sets), relations)
    rank, whitney, graded = ranks_and_whitney(len(sets), relations)
    if not graded:
        raise RuntimeError("wide poset not graded")
    return sets, covers, rank, whitney


# --------------------------------------------------------------- analyzer ---

def analyze_covers(n: int, covers: list[tuple[int, int]], rank: list[int],
                   subset_cap: int = 2_000_000, hit_cap: int | None = None):
    """Thin-window K_{2,3} analysis of a graded poset given by covers.

    Requires (and asserts, where cheap) that any two same-rank elements that
    are both middles of a common rank-two interval determine that interval
    uniquely - true in any lattice; all corpus posets are lattices.
    """
    upcov_mask = [0] * n
    dncov_mask = [0] * n
    upcov = [[] for _ in range(n)]
    for a, b in covers:
        upcov_mask[a] |= 1 << b
        dncov_mask[b] |= 1 << a
        upcov[a].append(b)

    # thin windows: frozen pair {X,A} -> (p, u)
    windows: dict[frozenset[int], tuple[int, int]] = {}
    n_rank2_intervals = 0
    thin_per_rank: Counter = Counter()
    seen_intervals: set[tuple[int, int]] = set()
    for p in range(n):
        ups = upcov[p]
        for X, A in combinations(ups, 2):
            common_up = upcov_mask[X] & upcov_mask[A]
            u = common_up
            while u:
                ubit = u & -u
                uidx = ubit.bit_length() - 1
                u ^= ubit
                if (p, uidx) in seen_intervals:
                    continue
                seen_intervals.add((p, uidx))
                n_rank2_intervals += 1
                mid = upcov_mask[p] & dncov_mask[uidx]
                if bin(mid).count("1") == 2:
                    b1 = mid & -mid
                    x1 = b1.bit_length() - 1
                    x2 = (mid ^ b1).bit_length() - 1
                    key = frozenset((x1, x2))
                    prev = windows.get(key)
                    if prev is not None and prev != (p, uidx):
                        raise RuntimeError(
                            f"thin pair {sorted(key)} in two windows "
                            f"{prev} and {(p, uidx)} - not a lattice?")
                    windows[key] = (p, uidx)
                    thin_per_rank[rank[x1]] += 1

    # per-rank thin adjacency
    adj: dict[int, set[int]] = defaultdict(set)
    for key in windows:
        x1, x2 = tuple(key)
        adj[x1].add(x2)
        adj[x2].add(x1)

    # common thin-neighbourhood counts per same-rank pair
    common: dict[tuple[int, int], list[int]] = defaultdict(list)
    for a in range(n):
        if len(adj[a]) >= 2:
            for x, y in combinations(sorted(adj[a]), 2):
                common[(x, y)].append(a)

    hits = []
    near_misses = 0
    max_common = 0
    n_k22_distinct = 0
    subsets_checked = 0
    cap_hit = False
    for (x, y), mids in common.items():
        max_common = max(max_common, len(mids))
        # K_{2,2}: thin squares with 4 distinct lowers
        if len(mids) >= 2:
            for a1, a2 in combinations(mids, 2):
                lows = {windows[frozenset((x, a1))][0],
                        windows[frozenset((x, a2))][0],
                        windows[frozenset((y, a1))][0],
                        windows[frozenset((y, a2))][0]}
                if len(lows) == 4:
                    n_k22_distinct += 1
        if len(mids) < 3:
            continue
        for trip in combinations(mids, 3):
            subsets_checked += 1
            if subsets_checked > subset_cap:
                cap_hit = True
                break
            lows = [windows[frozenset((x, a))][0] for a in trip]
            lows += [windows[frozenset((y, a))][0] for a in trip]
            if len(set(lows)) == 6:
                ups = [windows[frozenset((x, a))][1] for a in trip]
                ups += [windows[frozenset((y, a))][1] for a in trip]
                n_up = len(set(ups))
                hits.append({
                    "rank": rank[x],
                    "X": x, "Y": y, "A": list(trip),
                    "lowers": lows, "uppers": ups,
                    "n_distinct_uppers": n_up,
                    "is_lock": n_up >= 2,
                })
            else:
                near_misses += 1
        if cap_hit:
            break

    lock_hits = [h for h in hits if h["is_lock"]]
    degenerate = [h for h in hits if not h["is_lock"]]
    stored = lock_hits if hit_cap is None else lock_hits[:hit_cap]
    return {
        "n_lock_hits": len(lock_hits),
        "n": n,
        "n_covers": len(covers),
        "n_rank2_intervals": n_rank2_intervals,
        "n_thin_windows": len(windows),
        "thin_per_rank": dict(sorted(thin_per_rank.items())),
        "max_common_thin_neighbourhood": max_common,
        "n_k22_distinct_lowers": n_k22_distinct,
        "k23_subsets_checked": subsets_checked,
        "k23_cap_hit": cap_hit,
        "k23_near_misses_lower_coincidence": near_misses,
        "k23_degenerate_hits": len(degenerate),
        "k23_upper_dichotomy_ok": all(
            h["n_distinct_uppers"] in (1, 6) for h in hits),
        "k23_hits": stored,
    }


# ---------------------------------------------------------------- controls --

def boolean_poset(m: int):
    n = 1 << m
    covers = []
    rank = [bin(s).count("1") for s in range(n)]
    for s in range(n):
        for i in range(m):
            if not s >> i & 1:
                covers.append((s, s | 1 << i))
    return n, covers, rank


def chain_product(lengths: list[int]):
    dims = [l + 1 for l in lengths]
    n = 1
    for d in dims:
        n *= d
    def unrank(i):
        out = []
        for d in dims:
            out.append(i % d)
            i //= d
        return out
    covers = []
    rank = []
    for i in range(n):
        t = unrank(i)
        rank.append(sum(t))
        stride = 1
        for k, d in enumerate(dims):
            if t[k] + 1 < d:
                covers.append((i, i + stride))
            stride *= d
    return n, covers, rank


def synthetic_k23():
    """Hand-built graded poset containing exactly one K_{2,3} configuration
    with six distinct lowers - detector self-test (NOT a lattice claim)."""
    # 0 bottom; 1-6 = p1,p2,p3,q1,q2,q3; 7,8 = X,Y; 9,10,11 = A1,A2,A3;
    # 12-17 = uX1,uX2,uX3,uY1,uY2,uY3; 18 top
    covers = [(0, i) for i in range(1, 7)]
    X, Y = 7, 8
    A = [9, 10, 11]
    p = [1, 2, 3]
    q = [4, 5, 6]
    uX = [12, 13, 14]
    uY = [15, 16, 17]
    for i in range(3):
        covers += [(p[i], X), (p[i], A[i]), (q[i], Y), (q[i], A[i])]
        covers += [(X, uX[i]), (A[i], uX[i]), (Y, uY[i]), (A[i], uY[i])]
        covers += [(uX[i], 18), (uY[i], 18)]
    rank = [0] + [1] * 6 + [2] * 5 + [3] * 6 + [4]
    return 19, covers, rank


# ---------------------------------------------------------------- reporting -

def render_md(state: dict) -> str:
    lines = [
        "# K_{2,3} thin-window insertion-lock census",
        "",
        f"- Date: {state['date']}  Agent: {state['agent']}  Thread: {state['thread']}",
        f"- Script: `{state['script']}`",
        f"- Command: `{state['command']}`",
        f"- Data: `data/wide-sperner/k23_thin_window_lock_census_v1.json`",
        f"- Status: {'complete' if not state['partial'] else 'PARTIAL'}",
        f"- Owner applet: `{state['applet']}` (client `{state['client_id']}`)",
        "",
        "## Conventions",
        "",
        state["conventions"],
        "",
        "## Question",
        "",
        "Does the first unresolved six-path insertion lock of the symmetric-",
        "linkage route (a K_{2,3} of six thin rank-two windows with six",
        "distinct lower endpoints; notes 2026-07-12-0028/-0048) ever occur in",
        "an actual wide poset?",
        "",
        "## Verdict",
        "",
    ]
    total_hits = sum(r["analysis"]["n_lock_hits"] for r in state["posets"])
    zoo = [r for r in state["posets"] if r["arm"] == "zoo"]
    shard = [r for r in state["posets"] if r["arm"] == "shard"]
    ctrl = [r for r in state["posets"] if r["arm"] == "control"]
    lines.append(
        f"K23 hits: **{total_hits}** across {len(zoo)} zoo algebras, "
        f"{len(shard)} shard orders, {len(ctrl)} controls."
    )
    lines.append("")
    lines.append("| arm | posets | thin windows | K22 sq (distinct lowers) | K23 near-miss | K23 degenerate (uppers collapse) | K23 LOCK HITS | cap hit |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|---:|")
    for arm, rows in (("control", ctrl), ("zoo", zoo), ("shard", shard)):
        lines.append(
            f"| {arm} | {len(rows)} | "
            f"{sum(r['analysis']['n_thin_windows'] for r in rows)} | "
            f"{sum(r['analysis']['n_k22_distinct_lowers'] for r in rows)} | "
            f"{sum(r['analysis']['k23_near_misses_lower_coincidence'] for r in rows)} | "
            f"{sum(r['analysis']['k23_degenerate_hits'] for r in rows)} | "
            f"{sum(r['analysis']['n_lock_hits'] for r in rows)} | "
            f"{sum(bool(r['analysis']['k23_cap_hit']) for r in rows)} |"
        )
    lines.extend(["", "## Per-poset detail (shard orders and controls)", ""])
    lines.append("| poset | elements | thin windows | max common thin-nbhd | K22 | near-miss | degenerate | LOCK HITS |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|---:|")
    for r in ctrl + shard:
        a = r["analysis"]
        lines.append(
            f"| {r['label']} | {a['n']} | {a['n_thin_windows']} | "
            f"{a['max_common_thin_neighbourhood']} | {a['n_k22_distinct_lowers']} | "
            f"{a['k23_near_misses_lower_coincidence']} | {a['k23_degenerate_hits']} | "
            f"{a['n_lock_hits']} |"
        )
    hit_rows = [r for r in state["posets"] if r["analysis"]["n_lock_hits"]]
    if hit_rows:
        lines.extend(["", "## HIT DETAIL", ""])
        for r in hit_rows[:3]:
            lines.append(f"### {r['label']}")
            lines.append("```json")
            lines.append(json.dumps(r["analysis"]["k23_hits"][:3], indent=1))
            lines.append("```")
    zoo_nm = [r for r in zoo if r["analysis"]["k23_near_misses_lower_coincidence"]]
    lines.extend([
        "",
        "## Notes",
        "",
        f"- Zoo cases with >=1 near-miss (K_{{2,3}} incidence failing only "
        f"lower-distinctness): {len(zoo_nm)}/{len(zoo)}.",
        "- The synthetic control poset is a detector self-test: it must "
        "report exactly one hit.",
        "- Scope: bounded census over the stored corpus; no exhaustiveness "
        "claim; a zero here does NOT prove exclusion.",
        "",
        "## Timing",
        "",
    ])
    for k in sorted(state["timing"]):
        lines.append(f"- {k}: {state['timing'][k]}")
    lines.append("")
    return "\n".join(lines)


def atomic_write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(text)
    tmp.replace(path)


# -------------------------------------------------------------------- main --

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--include-v3", action="store_true")
    parser.add_argument("--include-h4", action="store_true")
    parser.add_argument("--skip-zoo", action="store_true")
    parser.add_argument("--limit", type=int, default=None)
    args = parser.parse_args()
    start = time.monotonic()

    state = {
        "date": DATE,
        "agent": AGENT,
        "thread": THREAD,
        "script": SCRIPT,
        "command": "bash tools/uv-run python " + " ".join([SCRIPT] + sys.argv[1:]),
        "conventions": CONVENTIONS,
        "applet": BASE,
        "client_id": CID,
        "source_corpus": str(SOURCE.relative_to(REPO_ROOT)),
        "posets": [],
        "errors": [],
        "partial": True,
        "timing": {},
    }

    def flush():
        state["timing"]["elapsed_s"] = round(time.monotonic() - start, 2)
        atomic_write(JSON_OUT, json.dumps(state, indent=1))
        atomic_write(MD_OUT, render_md(state))

    def record(arm: str, label: str, n, covers, rank, extra=None):
        analysis = analyze_covers(n, covers, rank, hit_cap=8)
        row = {"arm": arm, "label": label, "analysis": analysis}
        if extra:
            row.update(extra)
        state["posets"].append(row)
        return analysis

    # -- controls ------------------------------------------------------------
    # Distributive theorem (session note): in a distributive lattice every
    # K23 incidence core with distinct lowers is degenerate (uppers collapse
    # to X v Y of rank j+1), hence never a lock.
    a = record("control", "Boolean B5", *boolean_poset(5))
    assert not a["n_lock_hits"], "distributive lock-exclusion violated on B5?!"
    a = record("control", "chain product C3xC3xC3", *chain_product([2, 2, 2]))
    assert not a["n_lock_hits"], "distributive lock-exclusion violated on C3^3?!"
    a = record("control", "synthetic K23 (self-test)", *synthetic_k23())
    assert a["n_lock_hits"] == 1, f"self-test failed: {a['n_lock_hits']} hits"
    flush()

    # -- zoo -----------------------------------------------------------------
    if not args.skip_zoo:
        source = json.loads(SOURCE.read_text())
        if source.get("partial"):
            raise RuntimeError("source corpus is partial")
        wanted = (3, 4, 5) if args.include_v3 else (4, 5)
        cases = [c for c in source["cases"]
                 if c.get("status") == "checked" and c.get("v") in wanted]
        cases.sort(key=lambda c: (-c["v"], -c["n_wides"], c["idx"]))
        if args.limit is not None:
            cases = cases[: args.limit]
        for pos, case in enumerate(cases, 1):
            try:
                wides = applet_wides(case)
                if len(wides) != case["n_wides"]:
                    raise RuntimeError(
                        f"wide count mismatch: {len(wides)} != {case['n_wides']}")
                sets, covers, rank, whitney = wide_covers(wides)
                analysis = analyze_covers(len(sets), covers, rank, hit_cap=5)
                row = {
                    "arm": "zoo", "label": f"zoo idx {case['idx']}",
                    "idx": case["idx"], "v": case["v"], "key": case["key"],
                    "analysis": analysis,
                }
                if analysis["n_lock_hits"]:
                    row["algebra_body"] = case_body(case)
                    if len(sets) <= 40:
                        row["wide_sets"] = [sorted(s) for s in sets]
                state["posets"].append(row)
            except Exception as error:
                state["errors"].append(
                    {"idx": case["idx"], "message": f"{type(error).__name__}: {error}"})
                flush()
                raise
            if pos % 50 == 0 or pos == len(cases):
                nhits = sum(r["analysis"]["n_lock_hits"] for r in state["posets"])
                flush()
                print(f"[zoo {pos}/{len(cases)}] hits={nhits} "
                      f"elapsed={time.monotonic() - start:.0f}s", flush=True)

    # -- shard orders ----------------------------------------------------------
    groups = ["A3", "B3", "H3", "D4", "A4", "B4", "F4"]
    if args.include_h4:
        groups.append("H4")
    for g in groups:
        t0 = time.monotonic()
        W = weak_order(g)
        exk = extended_kappa(W)
        covers, _ = kappa_order_covers(W, exk)
        rank = [len(W["dnc"][i]) for i in range(W["m"])]
        # CLO rank of x = weak-order rank? NO: CLO rank is the CLO grading.
        # Recompute honestly from the cover DAG.
        rank2, whitney, graded = ranks_and_whitney(W["m"], covers)
        if not graded:
            raise RuntimeError(f"shard order {g} not graded?!")
        record("shard", f"Psi({g})", W["m"], covers, rank2,
               extra={"whitney": whitney, "build_s": round(time.monotonic() - t0, 1)})
        flush()
        print(f"[shard {g}] m={W['m']} done {time.monotonic() - t0:.0f}s", flush=True)

    state["partial"] = args.limit is not None or args.skip_zoo
    state["timing"]["total_wall_s"] = round(time.monotonic() - start, 2)
    flush()
    total_hits = sum(r["analysis"]["n_lock_hits"] for r in state["posets"])
    print(f"TOTAL K23 HITS: {total_hits}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
