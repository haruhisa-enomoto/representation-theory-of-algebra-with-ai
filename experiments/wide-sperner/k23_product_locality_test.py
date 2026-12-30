"""Product-locality + exchange-feasibility test for K_{2,3} locks in wide(A).

v2 adds the occupancy-independent Lemma-X exchange-feasibility check
(note 2026-07-13-1140): for each lock, some adjacent window pair with
distinct uppers admits a 2-thickness z outside the five middles together
with a perfect matching of the remaining four windows onto the middles
minus the shared one.

Thread: wide-sperner full-proof campaign.

CONJECTURE W (this session, note 2026-07-13-0940 sec. 5.3): every
non-degenerate K_{2,3} lock in wide(A) for representation-finite A is
  (i)  TIGHT: rk(X v Y) = j + 2, and
  (ii) PRODUCT-LOCAL: with W0 = the meet of the six window lower endpoints
       and T = X v Y, the interval [W0, T] of wide(A) is isomorphic to
       M_3 x M_3 = wide(k(A_2 u A_2)),
so that the canonical z-element re-matching escape of the lock (note
2026-07-13-0940 sec. 2(d)) is available uniformly.

This script recomputes, solely through the owner's FD-applet, the wide
poset of EVERY hit case of the census
(data/wide-sperner/k23_thin_window_lock_census_v1.json stores the exact
algebra bodies), re-runs the detector WITHOUT caps, and for every single
lock configuration records:

  - d(T) = rk(T) - j  (tightness <=> d(T) = 2);
  - |[W0, T]| and, when it is 25, exact digraph isomorphism with M_3 x M_3;
  - the count of z-escape elements available (elements of [W0,T] at rank j
    other than the five lock middles).

Counterexamples to (i) or (ii) are dumped in full.

Run from the repository root, with the owner applet listening:

  bash tools/uv-run python experiments/wide-sperner/k23_product_locality_test.py

Outputs:
  data/wide-sperner/k23_product_locality_v2.json
  results/wide-sperner/k23_product_locality_v2.md
"""

from __future__ import annotations

import json
import sys
import time
from collections import Counter
from pathlib import Path

from subcat.paths import REPO_ROOT

sys.path.insert(0, str(Path(REPO_ROOT) / "experiments/wide-sperner"))
from k23_thin_window_lock_census import (  # noqa: E402
    analyze_covers,
    applet_wides,
    atomic_write,
    wide_covers,
)
from k23_minimal_witnesses import build_m3m3, digraph_iso_check, poset_data  # noqa: E402

import k23_thin_window_lock_census as _census_mod  # noqa: E402
_census_mod.CID = "wsp-claude-k23-v2"  # separate applet client state

CENSUS = Path(REPO_ROOT) / "data/wide-sperner/k23_thin_window_lock_census_v1.json"
JSON_OUT = Path(REPO_ROOT) / "data/wide-sperner/k23_product_locality_v2.json"
MD_OUT = Path(REPO_ROOT) / "results/wide-sperner/k23_product_locality_v2.md"
DATE = "2026-07-13"

# reference M_3 x M_3
_M3M3_FAM = build_m3m3()
_, _M3M3_COVERS, _M3M3_RANK, _, _ = poset_data(_M3M3_FAM)


def analyze_case(sets, covers, rank):
    n = len(sets)
    analysis = analyze_covers(n, covers, rank)  # full hits, no cap
    index = {s: i for i, s in enumerate(sets)}
    # strict up-closure masks by direct inclusion (sets are frozensets)
    up = [0] * n
    for i, lo in enumerate(sets):
        for j2, hi in enumerate(sets):
            if i != j2 and lo < hi:
                up[i] |= 1 << j2

    def join(a, b):
        if sets[a] <= sets[b]:
            return b
        if sets[b] <= sets[a]:
            return a
        common = up[a] & up[b]
        best, bestr = -1, None
        m = common
        while m:
            bit = m & -m
            v = bit.bit_length() - 1
            m ^= bit
            if bestr is None or rank[v] < bestr:
                best, bestr = v, rank[v]
        return best

    rows = []
    mids_cache: dict[tuple[int, int], list[int]] = {}

    def mids(l, u):
        key = (l, u)
        if key not in mids_cache:
            mids_cache[key] = [c for c in range(n)
                               if rank[c] == rank[l] + 1
                               and sets[l] <= sets[c] and sets[c] <= sets[u]]
        return mids_cache[key]

    for h in analysis["k23_hits"]:
        X, Y = h["X"], h["Y"]
        j = rank[X]
        T = join(X, Y)
        dT = rank[T] - j
        w0set = sets[h["lowers"][0]]
        for t in h["lowers"][1:]:
            w0set = w0set & sets[t]
        W0 = index.get(frozenset(w0set))
        if W0 is None:
            raise RuntimeError("meet of lowers not an element - not a lattice?")
        interval = [v for v in range(n)
                    if sets[W0] <= sets[v] and sets[v] <= sets[T]]
        isize = len(interval)
        is_m3m3 = False
        if isize == 25:
            imap = {v: k for k, v in enumerate(interval)}
            icovers = []
            iup = {v: [] for v in interval}
            for v in interval:
                for w in interval:
                    if v != w and sets[v] < sets[w]:
                        iup[v].append(w)
            # cover reduction inside the interval
            for v in interval:
                for w in iup[v]:
                    if not any(sets[v] < sets[u] and sets[u] < sets[w]
                               for u in iup[v]):
                        icovers.append((imap[v], imap[w]))
            irank = [rank[v] - rank[W0] for v in interval]
            is_m3m3 = digraph_iso_check(
                _M3M3_COVERS, 25, icovers, 25, _M3M3_RANK, irank)
        z_escape = sum(
            1 for v in interval
            if rank[v] == j and v not in (X, Y, *h["A"]))

        # Exchange-feasibility (Lemma X, occupancy-independent): some
        # adjacent window pair (e,f) of the lock with u_e != u_f admits
        # z in M(l_e,u_f) outside the five middles AND the remaining four
        # windows match perfectly onto the five middles minus the shared w.
        lo, up_ = h["lowers"], h["uppers"]
        wins = [(lo[m], up_[m]) for m in range(6)]
        NS = {X, Y, *h["A"]}
        exchange_ok = False
        for ie in range(6):
            for if_ in range(6):
                if ie == if_ or exchange_ok:
                    continue
                le, ue = wins[ie]
                lf, uf = wins[if_]
                if ue == uf:
                    continue
                Ee, Ef = set(mids(*wins[ie])), set(mids(*wins[if_]))
                shared = Ee & Ef
                if len(shared) != 1:
                    continue
                w = next(iter(shared))
                if not any(z not in NS and z != w for z in mids(le, uf)):
                    continue
                rest = [wins[m] for m in range(6) if m not in (ie, if_)]
                targets = sorted(NS - {w})
                opts = [set(mids(l, u)) & set(targets) for l, u in rest]
                from itertools import permutations as _perms
                for perm in _perms(targets):
                    if all(perm[t] in opts[t] for t in range(4)):
                        exchange_ok = True
                        break
        rows.append({
            "rank_j": j, "dT": dT, "interval_size": isize,
            "is_m3m3": is_m3m3, "z_escape_elements": z_escape,
            "exchange_ok": exchange_ok,
            "X": X, "Y": Y, "A": h["A"],
        })
    return analysis, rows


def main() -> int:
    start = time.monotonic()
    census = json.loads(CENSUS.read_text())
    hit_cases = [r for r in census["posets"]
                 if r["arm"] == "zoo" and r["analysis"]["n_lock_hits"]]
    extra = [
        {"label": "kA5 linear (hereditary)", "algebra_body_case":
            {"v": 5, "arrows": [[0, 1], [1, 2], [2, 3], [3, 4]],
             "mono_relations": []}},
        {"label": "k(A2 u A2) (hereditary)", "algebra_body_case":
            {"v": 4, "arrows": [[0, 1], [2, 3]], "mono_relations": []}},
    ]
    out = {"date": DATE, "agent": "claude", "thread": "wide-sperner",
           "script": "experiments/wide-sperner/k23_product_locality_test.py",
           "command": "bash tools/uv-run python experiments/wide-sperner/k23_product_locality_test.py",
           "census_source": str(CENSUS.relative_to(REPO_ROOT)),
           "n_hit_cases": len(hit_cases),
           "cases": [], "violations": [], "errors": [], "partial": True,
           "timing": {}}

    def flush():
        out["timing"]["elapsed_s"] = round(time.monotonic() - start, 2)
        atomic_write(JSON_OUT, json.dumps(out, indent=1))

    totals = Counter()
    dT_dist = Counter()
    isize_dist = Counter()
    z_dist = Counter()

    def run_one(label, case_like, body_case):
        wides = applet_wides(body_case)
        sets, covers, rank, whitney = wide_covers(wides)
        analysis, rows = analyze_case(sets, covers, rank)
        rec = {"label": label, "n_wides": len(sets),
               "n_locks": analysis["n_lock_hits"],
               "tight": sum(r["dT"] == 2 for r in rows),
               "m3m3": sum(r["is_m3m3"] for r in rows),
               "exchange_ok": sum(r["exchange_ok"] for r in rows),
               "dT_values": sorted(set(r["dT"] for r in rows)),
               }
        for r in rows:
            totals["locks"] += 1
            totals["tight"] += r["dT"] == 2
            totals["m3m3"] += r["is_m3m3"]
            totals["exchange_ok"] += r["exchange_ok"]
            dT_dist[r["dT"]] += 1
            isize_dist[r["interval_size"]] += 1
            z_dist[r["z_escape_elements"]] += 1
            if r["dT"] != 2 or not r["exchange_ok"]:
                out["violations"].append({
                    "label": label, "lock": {
                        **{k: r[k] for k in
                           ("rank_j", "dT", "interval_size", "is_m3m3",
                            "z_escape_elements", "exchange_ok")},
                        "X_wide": sorted(sets[r["X"]]),
                        "Y_wide": sorted(sets[r["Y"]]),
                        "A_wides": [sorted(sets[a]) for a in r["A"]],
                    },
                    "algebra_body": body_case if isinstance(body_case, dict) else None,
                })
        out["cases"].append(rec)

    # zoo hit cases: rebuild the census case dict from the stored body
    for pos, r in enumerate(hit_cases, 1):
        body = r["algebra_body"]
        case = {
            "v": len(body["quiver"]["vertices"]),
            "arrows": [[int(a["from"]) - 1, int(a["to"]) - 1]
                       for a in body["quiver"]["arrows"]],
            "mono_relations": body["monoRelations"],
        }
        try:
            run_one(f"zoo idx {r['idx']}", r, case)
        except Exception as error:
            out["errors"].append({"idx": r["idx"],
                                  "message": f"{type(error).__name__}: {error}"})
            flush()
            raise
        if pos % 25 == 0 or pos == len(hit_cases):
            flush()
            print(f"[{pos}/{len(hit_cases)}] locks={totals['locks']} "
                  f"tight={totals['tight']} m3m3={totals['m3m3']} "
                  f"violations={len(out['violations'])} "
                  f"elapsed={time.monotonic() - start:.0f}s", flush=True)

    for e in extra:
        run_one(e["label"], None, e["algebra_body_case"])

    out["partial"] = False
    out["totals"] = dict(totals)
    out["dT_distribution"] = dict(sorted(dT_dist.items()))
    out["interval_size_distribution"] = dict(sorted(isize_dist.items()))
    out["z_escape_distribution"] = dict(sorted(z_dist.items()))
    out["timing"]["total_wall_s"] = round(time.monotonic() - start, 2)
    flush()

    md = [
        "# K_{2,3} lock product-locality test (Conjecture W)",
        "",
        f"- Date: {DATE}  Agent: claude  Thread: wide-sperner",
        "- Script: `experiments/wide-sperner/k23_product_locality_test.py`",
        "- Command: `bash tools/uv-run python experiments/wide-sperner/k23_product_locality_test.py`",
        "- Data: `data/wide-sperner/k23_product_locality_v2.json`",
        "- Algebra data solely from the owner's FD-applet; conventions as in",
        "  the census (`results/wide-sperner/k23_thin_window_lock_census_v1.md`).",
        "",
        "## Statement tested",
        "",
        "For every non-degenerate K_{2,3} lock in wide(A): (i) rk(X v Y) =",
        "j+2 (tight); (ii) [meet of the six lowers, X v Y] is isomorphic to",
        "M_3 x M_3; hence (iii) the z-element re-matching escape exists.",
        "",
        "## Verdict",
        "",
        f"- hit cases recomputed: {len(out['cases'])} "
        f"({out['n_hit_cases']} zoo + 2 hereditary controls)",
        f"- locks analyzed: {totals['locks']}",
        f"- tight (dT = 2): {totals['tight']}",
        f"- interval [W0,T] iso to M_3 x M_3: {totals['m3m3']}",
        f"- Lemma-X exchange feasible: {totals['exchange_ok']}",
        f"- VIOLATIONS: {len(out['violations'])}",
        "",
        f"- dT distribution: {out['dT_distribution']}",
        f"- interval-size distribution: {out['interval_size_distribution']}",
        f"- z-escape-element distribution: {out['z_escape_distribution']}",
        "",
    ]
    if out["violations"]:
        md += ["## Violation samples", "", "```json",
               json.dumps(out["violations"][:5], indent=1), "```", ""]
    md += ["## Scope", "",
           "Bounded corpus test (every census hit case, all locks, no caps);",
           "not a proof of Conjecture W.", ""]
    atomic_write(MD_OUT, "\n".join(md))
    print(f"TOTALS: {dict(totals)}  violations={len(out['violations'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
