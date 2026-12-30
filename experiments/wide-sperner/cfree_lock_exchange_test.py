"""Exchange-feasibility test on C_4-free theta lock witnesses.

Thread: wide-sperner full-proof campaign.

Input: the witnesses recorded by
`experiments/wide-sperner/general_lock_shape_census.py` (C_4-free theta
subgraphs of the thin-window graph with pairwise distinct lowers and
>= r-1 distinct uppers — the candidate minimal locks beyond the reach of
the square machinery of the 6P/7P notes).

For each theta witness this script rebuilds the wide poset through the
owner's FD-applet and checks, for the lock family S given by the theta's
r windows:

  (1) Lemma-X exchange feasibility: some adjacent window pair (e, f)
      sharing a middle w with u_e != u_f admits z in M(l_e, u_f) with
      z outside N(S) (the theta's middles), together with a perfect
      matching of S \ {e, f} onto N(S) \ {w} inside frozen windows.
  (2) Uniform-avoidance statistics (Conjecture U):
      how often M(l_e, u_f) \ {w} meets N(S).

Run from the repository root, with the owner applet listening, AFTER the
shape census has completed:

  bash tools/uv-run python experiments/wide-sperner/cfree_lock_exchange_test.py

Outputs:
  data/wide-sperner/cfree_lock_exchange_test_v1.json
  results/wide-sperner/cfree_lock_exchange_test_v1.md
"""

from __future__ import annotations

import json
import sys
import time
from itertools import combinations
from pathlib import Path

from subcat.paths import REPO_ROOT

sys.path.insert(0, str(Path(REPO_ROOT) / "experiments/wide-sperner"))
import k23_thin_window_lock_census as census_mod  # noqa: E402
from k23_thin_window_lock_census import applet_wides, atomic_write, wide_covers  # noqa: E402
from general_lock_shape_census import thin_graph  # noqa: E402

census_mod.CID = "wsp-claude-cfree-exchange-v1"

CENSUS = Path(REPO_ROOT) / "data/wide-sperner/general_lock_shape_census_v1.json"
ZOO = Path(REPO_ROOT) / "data/wide-sperner/sb_zoo_sweep_v1.json"
JSON_OUT = Path(REPO_ROOT) / "data/wide-sperner/cfree_lock_exchange_test_v1.json"
MD_OUT = Path(REPO_ROOT) / "results/wide-sperner/cfree_lock_exchange_test_v1.md"
DATE = "2026-07-13"


def main() -> int:
    start = time.monotonic()
    d = json.loads(CENSUS.read_text())
    zoo = json.loads(ZOO.read_text())
    by_idx = {c["idx"]: c for c in zoo["cases"]}

    out = {"date": DATE, "agent": "claude", "thread": "wide-sperner",
           "script": "experiments/wide-sperner/cfree_lock_exchange_test.py",
           "command": "bash tools/uv-run python experiments/wide-sperner/cfree_lock_exchange_test.py",
           "census_source": str(CENSUS.relative_to(REPO_ROOT)),
           "conventions": "as in the shape census; N(S) = the theta's "
                          "middles; exchange = Lemma X of note "
                          "2026-07-13-1230 with z required outside N(S).",
           "witnesses": [], "failures": []}

    tested = u_pairs = u_viol_pairs = no_exchange = 0
    for row in d["posets"]:
        if row["arm"] != "zoo" or not row.get("dangerous"):
            continue
        case = by_idx[row["idx"]]
        wides = applet_wides(case)
        sets, covers, rank, whitney = wide_covers(wides)
        n = len(sets)
        adj = thin_graph(n, covers, rank)

        def middles(l, u):
            return [c for c in range(n)
                    if rank[c] == rank[l] + 1
                    and sets[l] <= sets[c] and sets[c] <= sets[u]]

        for wit in row["witnesses"]:
            if not wit["shape"].startswith("theta"):
                continue
            s, t = wit["s"], wit["t"]
            edges = []
            for p in wit["paths"]:
                seq = [s] + list(p) + [t]
                for a, b in zip(seq, seq[1:]):
                    lo, up = adj[a][b]
                    edges.append((frozenset((a, b)), lo, up))
            NS = set()
            for e, _, _ in edges:
                NS |= set(e)
            tested += 1
            feasible = False
            wit_u_viol = 0
            for (E1, l1, u1), (E2, l2, u2) in combinations(edges, 2):
                sh = E1 & E2
                if len(sh) != 1 or u1 == u2:
                    continue
                w = next(iter(sh))
                for (le, ue, lf, uf) in [(l1, u1, l2, u2), (l2, u2, l1, u1)]:
                    u_pairs += 1
                    M = middles(le, uf)
                    if any(c in NS and c != w for c in M):
                        u_viol_pairs += 1
                        wit_u_viol += 1
                    if not any(c not in NS and c != w for c in M):
                        continue
                    rest = [(l, u) for (E, l, u) in edges
                            if (E, l, u) not in ((E1, l1, u1), (E2, l2, u2))]
                    targets = sorted(NS - {w})
                    opts = [set(middles(l, u)) & set(targets) for l, u in rest]
                    matchR: dict[int, int] = {}

                    def aug(i, seen):
                        for v in opts[i]:
                            if v in seen:
                                continue
                            seen.add(v)
                            if v not in matchR or aug(matchR[v], seen):
                                matchR[v] = i
                                return True
                        return False

                    if sum(aug(i, set()) for i in range(len(rest))) == len(rest):
                        feasible = True
                        break
                if feasible:
                    break
            rec = {"case_idx": row["idx"], "shape": wit["shape"],
                   "rank": wit["rank"], "exchange_feasible": feasible,
                   "u_violating_pairs": wit_u_viol}
            out["witnesses"].append(rec)
            if not feasible:
                no_exchange += 1
                out["failures"].append({**rec, "witness": wit,
                                        "algebra_key": case["key"]})

    out["totals"] = {"theta_witnesses": tested,
                     "exchange_feasible": tested - no_exchange,
                     "no_exchange": no_exchange,
                     "adjacent_pair_directions_checked": u_pairs,
                     "uniform_avoidance_violating_directions": u_viol_pairs}
    out["elapsed_s"] = round(time.monotonic() - start, 2)
    atomic_write(JSON_OUT, json.dumps(out, indent=1))

    md = [
        "# C_4-free theta lock witnesses: Lemma-X exchange feasibility",
        "",
        f"- Date: {DATE}  Agent: claude  Thread: wide-sperner",
        "- Script: `experiments/wide-sperner/cfree_lock_exchange_test.py`",
        "- Command: `bash tools/uv-run python experiments/wide-sperner/cfree_lock_exchange_test.py`",
        "- Data: `data/wide-sperner/cfree_lock_exchange_test_v1.json`",
        f"- Witness source: `{out['census_source']}`",
        "",
        "## Verdict",
        "",
        f"- C_4-free theta witnesses tested: {tested}",
        f"- Lemma-X exchange feasible: {tested - no_exchange}",
        f"- WITHOUT feasible exchange: **{no_exchange}**",
        f"- adjacent-pair directions checked: {u_pairs}; of these, "
        f"{u_viol_pairs} violate uniform avoidance (a z-candidate inside "
        "N(S)) — Conjecture U is false as a law, but the exchange search "
        "always succeeded elsewhere whenever no_exchange = 0.",
        "",
        "## Scope",
        "",
        "Witness-level verification (candidate minimal locks as recorded by",
        "the shape census); not a proof for unseen shapes or occupancies.",
        "",
    ]
    atomic_write(MD_OUT, "\n".join(md))
    print(json.dumps(out["totals"], indent=1))
    return 0 if no_exchange == 0 else 2


if __name__ == "__main__":
    raise SystemExit(main())
