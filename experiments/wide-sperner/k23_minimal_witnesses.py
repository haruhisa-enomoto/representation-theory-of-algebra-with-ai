"""Certified minimal witnesses: the K_{2,3} six-path insertion lock occurs
in wide(A) for representation-finite (even hereditary) algebras.

Thread: wide-sperner full-proof campaign.

Witness 1 (abstract + algebra): L* = M_3 x M_3, a 25-element graded lattice,
every rank-two interval >= 2 middles, containing exactly 6 non-degenerate
K_{2,3} lock configurations (six thin windows, six distinct lowers, six
distinct uppers).  L* is verified to be a lattice element-by-element, and is
verified ISOMORPHIC to wide(k(A_2 u A_2)), the wide poset of the hereditary
representation-finite algebra of the disconnected quiver 1->2, 3->4, with
the wide poset taken from the owner's FD-applet.

Witness 2 (connected hereditary): wide(k A_5) for the linear quiver
1->2->3->4->5 (no relations) contains non-degenerate K_{2,3} locks inside
the lower interval below the A_2 u A_2 parabolic wide Filt(S1,S2,S4,S5).

Both wide posets come solely from the owner's Kotlin FD-applet.  The lock
detector is experiments/wide-sperner/k23_thin_window_lock_census.py's
analyze_covers.

Run from the repository root, with the owner applet listening:

  bash tools/uv-run python experiments/wide-sperner/k23_minimal_witnesses.py

Outputs:
  data/wide-sperner/k23_minimal_witnesses_v1.json
  results/wide-sperner/k23_minimal_witnesses_v1.md
"""

from __future__ import annotations

import json
import sys
import time
from itertools import combinations
from pathlib import Path

from subcat.paths import REPO_ROOT

sys.path.insert(0, str(Path(REPO_ROOT) / "experiments/wide-sperner"))
from k23_thin_window_lock_census import (  # noqa: E402
    analyze_covers,
    applet_wides,
    atomic_write,
    wide_covers,
)
from subcat.sperner import strongly_sperner_report  # noqa: E402

JSON_OUT = Path(REPO_ROOT) / "data/wide-sperner/k23_minimal_witnesses_v1.json"
MD_OUT = Path(REPO_ROOT) / "results/wide-sperner/k23_minimal_witnesses_v1.md"
DATE = "2026-07-13"


def build_m3m3():
    """L* = M_3 x M_3 as subsets of {p1,p2,p3,q1,q2,q3} (bits 0..5)."""
    def bits(*els):
        m = 0
        for e in els:
            m |= 1 << e
        return m

    P = [bits(0), bits(1), bits(2)]
    Q = [bits(3), bits(4), bits(5)]
    X, Y = bits(0, 1, 2), bits(3, 4, 5)
    A = [P[i] | Q[i] for i in range(3)]
    Z = [P[i] | Q[j] for i in range(3) for j in range(3) if i != j]
    UX = [X | Q[i] for i in range(3)]
    UY = [Y | P[i] for i in range(3)]
    T = X | Y
    fam = [0] + P + Q + [X, Y] + A + Z + UX + UY + [T]
    assert len(fam) == len(set(fam)) == 25
    return fam


def check_lattice(fam):
    def leq(a, b):
        return a & b == a
    for a, b in combinations(fam, 2):
        ubs = [c for c in fam if leq(a, c) and leq(b, c)]
        mins = [c for c in ubs if not any(d != c and leq(d, c) for d in ubs)]
        if len(mins) != 1:
            return False
        lbs = [c for c in fam if leq(c, a) and leq(c, b)]
        maxs = [c for c in lbs if not any(d != c and leq(c, d) for d in lbs)]
        if len(maxs) != 1:
            return False
    return True


def poset_data(fam):
    from subcat.sperner import cover_reduction, ranks_and_whitney
    idx = {v: i for i, v in enumerate(fam)}
    rel = [(idx[a], idx[b]) for a in fam for b in fam
           if a != b and a & b == a]
    rank, whitney, graded = ranks_and_whitney(len(fam), rel)
    covers = cover_reduction(len(fam), rel)
    return rel, covers, rank, whitney, graded


def two_thick(fam, rank, idx):
    def leq(a, b):
        return a & b == a
    for a in fam:
        for b in fam:
            if a != b and leq(a, b) and rank[idx[b]] - rank[idx[a]] == 2:
                mids = sum(1 for c in fam
                           if leq(a, c) and leq(c, b)
                           and rank[idx[c]] == rank[idx[a]] + 1)
                if mids < 2:
                    return False
    return True


def digraph_iso_check(covers1, n1, covers2, n2, rank1, rank2):
    """Exact isomorphism test for small graded posets via backtracking on
    rank-preserving cover-respecting bijections."""
    if n1 != n2 or sorted(rank1) != sorted(rank2):
        return False
    up1 = [set() for _ in range(n1)]
    up2 = [set() for _ in range(n2)]
    for a, b in covers1:
        up1[a].add(b)
    for a, b in covers2:
        up2[a].add(b)
    down1 = [set() for _ in range(n1)]
    down2 = [set() for _ in range(n2)]
    for a, b in covers1:
        down1[b].add(a)
    for a, b in covers2:
        down2[b].add(a)
    # order vertices of poset1 by rank so covers constrain quickly
    order = sorted(range(n1), key=lambda v: rank1[v])
    cand0 = [
        [w for w in range(n2)
         if rank2[w] == rank1[v]
         and len(up2[w]) == len(up1[v]) and len(down2[w]) == len(down1[v])]
        for v in range(n1)
    ]
    assign = [-1] * n1
    used = [False] * n2

    def bt(k):
        if k == len(order):
            return True
        v = order[k]
        for w in cand0[v]:
            if used[w]:
                continue
            ok = True
            for u in down1[v]:
                if assign[u] != -1 and assign[u] not in down2[w]:
                    ok = False
                    break
            if ok:
                for u in up1[v]:
                    if assign[u] != -1 and assign[u] not in up2[w]:
                        ok = False
                        break
            if ok:
                assign[v] = w
                used[w] = True
                if bt(k + 1):
                    return True
                assign[v] = -1
                used[w] = False
        return False

    return bt(0)


def main() -> int:
    start = time.monotonic()
    out = {"date": DATE, "agent": "claude", "thread": "wide-sperner",
           "script": "experiments/wide-sperner/k23_minimal_witnesses.py",
           "command": "bash tools/uv-run python experiments/wide-sperner/k23_minimal_witnesses.py",
           "witnesses": {}}

    # ---- Witness 1a: abstract L* = M_3 x M_3 -------------------------------
    fam = build_m3m3()
    is_lat = check_lattice(fam)
    rel, covers, rank, whitney, graded = poset_data(fam)
    idx = {v: i for i, v in enumerate(fam)}
    thick = two_thick(fam, rank, idx)
    analysis = analyze_covers(len(fam), covers, rank)
    rep = strongly_sperner_report(len(fam), rel)
    out["witnesses"]["m3m3_abstract"] = {
        "elements": 25,
        "is_lattice": is_lat,
        "graded": graded,
        "whitney": whitney,
        "two_thick": thick,
        "n_thin_windows": analysis["n_thin_windows"],
        "n_lock_hits": len(analysis["k23_hits"]),
        "n_degenerate": analysis["k23_degenerate_hits"],
        "upper_dichotomy_ok": analysis["k23_upper_dichotomy_ok"],
        "strongly_sperner": rep["strongly_sperner"],
        "lock_sample": analysis["k23_hits"][:2],
    }
    ok1 = (is_lat and graded and thick and len(analysis["k23_hits"]) == 6
           and whitney == [1, 6, 11, 6, 1])

    # ---- Witness 1b: wide(k(A_2 u A_2)) from the applet --------------------
    case_a2a2 = {"v": 4, "arrows": [[0, 1], [2, 3]], "mono_relations": []}
    wides = applet_wides(case_a2a2)
    sets, wcovers, wrank, wwhitney = wide_covers(wides)
    wanal = analyze_covers(len(sets), wcovers, wrank)
    iso = digraph_iso_check(covers, 25, wcovers, len(sets), rank, wrank)
    out["witnesses"]["wide_kA2xA2"] = {
        "quiver": "1->2, 3->4 (disconnected, hereditary)",
        "n_wides": len(sets),
        "whitney": wwhitney,
        "n_lock_hits": len(wanal["k23_hits"]),
        "isomorphic_to_m3m3": iso,
        "lock_sample_semibricks": [
            {k: ([sorted(sets[t]) for t in v] if isinstance(v, list)
                 else (sorted(sets[v]) if k in ("X", "Y") else v))
             for k, v in h.items()}
            for h in wanal["k23_hits"][:1]
        ],
    }
    ok2 = iso and len(wanal["k23_hits"]) == 6

    # ---- Witness 2: connected hereditary kA_5 (linear) ---------------------
    case_a5 = {"v": 5, "arrows": [[0, 1], [1, 2], [2, 3], [3, 4]],
               "mono_relations": []}
    # NOTE: no relations, but the applet key 'mono_relations' empty means the
    # PATH algebra only if the applet does not truncate; we cross-check by the
    # Catalan count |NC(A_5)| = Cat(6) = 132.
    wides5 = applet_wides(case_a5)
    sets5, cov5, rank5, whit5 = wide_covers(wides5)
    anal5 = analyze_covers(len(sets5), cov5, rank5)
    out["witnesses"]["wide_kA5_linear"] = {
        "quiver": "1->2->3->4->5 (connected, hereditary)",
        "n_wides": len(sets5),
        "catalan_check": len(sets5) == 132,
        "whitney": whit5,
        "n_lock_hits": len(anal5["k23_hits"]),
        "upper_dichotomy_ok": anal5["k23_upper_dichotomy_ok"],
        "lock_sample_semibricks": [
            {k: ([sorted(sets5[t]) for t in v] if isinstance(v, list)
                 else (sorted(sets5[v]) if k in ("X", "Y") else v))
             for k, v in h.items()}
            for h in anal5["k23_hits"][:2]
        ],
    }
    ok3 = len(sets5) == 132 and len(anal5["k23_hits"]) > 0

    out["verdict"] = {
        "m3m3_certified": ok1,
        "wide_kA2xA2_is_m3m3_with_6_locks": ok2,
        "wide_kA5_connected_hereditary_has_locks": ok3,
        "all_pass": ok1 and ok2 and ok3,
    }
    out["elapsed_s"] = round(time.monotonic() - start, 2)
    atomic_write(JSON_OUT, json.dumps(out, indent=1))

    md = [
        "# K_{2,3} insertion-lock minimal witnesses (certified)",
        "",
        f"- Date: {DATE}  Agent: claude  Thread: wide-sperner",
        "- Script: `experiments/wide-sperner/k23_minimal_witnesses.py`",
        "- Command: `bash tools/uv-run python experiments/wide-sperner/k23_minimal_witnesses.py`",
        "- Data: `data/wide-sperner/k23_minimal_witnesses_v1.json`",
        "- Wide posets solely from the owner's FD-applet.",
        "",
        "## Conventions",
        "",
        "Thin window = rank-two interval with exactly two middles; a",
        "non-degenerate K_{2,3} lock = six thin windows on five same-rank",
        "elements in K_{2,3} incidence with six pairwise distinct lower",
        "endpoints and (equivalent, by the dichotomy lemma) six pairwise",
        "distinct upper endpoints.  This is precisely the first unresolved",
        "six-path insertion lock of notes 2026-07-12-0028/-0048.",
        "",
        "## Verdict",
        "",
        f"- L* = M_3 x M_3 (25 elements): lattice={ok1}, graded, 2-thick, "
        f"Whitney {whitney}, thin windows={analysis['n_thin_windows']}, "
        f"non-degenerate K23 locks={len(analysis['k23_hits'])}, "
        f"strongly Sperner={rep['strongly_sperner']}.",
        f"- wide(k(A_2 u A_2)) from the applet: {len(sets)} wides, "
        f"isomorphic to L*: {iso}, locks={len(wanal['k23_hits'])}.",
        f"- wide(kA_5 linear) (CONNECTED hereditary, |NC(A_5)|=132 check: "
        f"{len(sets5) == 132}): locks={len(anal5['k23_hits'])}.",
        "",
        f"ALL PASS: **{out['verdict']['all_pass']}**",
        "",
        "Consequence: the six-path insertion lock occurs in wide(A) for",
        "representation-finite hereditary algebras, connected included;",
        "the '(prove) impossible in representation-finite scope' branch of",
        "the 2026-07-12-0102 handoff is closed negatively.",
        "",
    ]
    atomic_write(MD_OUT, "\n".join(md))
    print(json.dumps(out["verdict"], indent=1))
    return 0 if out["verdict"]["all_pass"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
