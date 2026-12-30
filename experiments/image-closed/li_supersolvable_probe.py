#!/usr/bin/env python3
"""Supersolvability probe for the image-closed lattices L_I.

Reads the census closed-set masks (schema v4) and, for each case with
|L_I| <= CAP, decides supersolvability exactly: a finite lattice is
supersolvable iff it has a maximal chain of left-modular elements
(m is left-modular iff (x v m) ^ y = x v (m ^ y) for all x <= y).
L_I is graded by cardinality, so maximal chains are cover chains adding
one indecomposable at a time; we DFS over covers through left-modular
elements only.

Context: distributive lattices are supersolvable, so the question is
whether any NON-distributive L_I is supersolvable (for L_Q the rigidity
ladder has distributive strictly inside supersolvable; two-geometries
row 31 reading).

Usage:  bash tools/uv-run python experiments/image-closed/li_supersolvable_probe.py
"""

from __future__ import annotations

import json
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
CENSUS = REPO_ROOT / "data/image-closed/li_small_census.json"
DATA_OUT = REPO_ROOT / "data/image-closed/li_supersolvable_probe.json"
RESULTS_OUT = REPO_ROOT / "results/image-closed/li_supersolvable_probe.md"

RUN_DATE = "2026-07-13"
CAP = 200


def analyze(masks: list[int]) -> dict:
    L = sorted(masks, key=lambda m: (bin(m).count("1"), m))
    idx = {m: i for i, m in enumerate(L)}
    n = len(L)
    full = L[-1]

    def join(a: int, b: int) -> int:
        u = a | b
        best = full
        for c in L:
            if u & ~c == 0 and bin(c).count("1") < bin(best).count("1"):
                best = c
        return best

    joins = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i, n):
            joins[i][j] = joins[j][i] = join(L[i], L[j])

    def leq(a: int, b: int) -> bool:
        return a & ~b == 0

    lm = set()
    for m in L:
        ok = True
        im = idx[m]
        for x in L:
            if not ok:
                break
            for y in L:
                if not leq(x, y):
                    continue
                if joins[idx[x]][im] & y != joins[idx[x]][idx[m & y]]:
                    ok = False
                    break
        if ok:
            lm.add(m)

    # DFS over cover chains through left-modular elements (graded lattice).
    covers = {m: [] for m in L}
    for m in L:
        k = bin(m).count("1")
        for d in L:
            if leq(m, d) and bin(d).count("1") == k + 1:
                covers[m].append(d)
    stack = [0] if 0 in lm else []
    seen = set(stack)
    ss = False
    while stack:
        m = stack.pop()
        if m == full:
            ss = True
            break
        for d in covers[m]:
            if d in lm and d not in seen:
                seen.add(d)
                stack.append(d)
    return {"lm_count": len(lm), "supersolvable": ss}


def main() -> None:
    census = json.loads(CENSUS.read_text())
    assert census["schema"] == "image_closed_li_small_census_v4"
    rows = []
    for r in census["reports"]:
        if r["LI_count"] > CAP:
            continue
        res = analyze(r["closed_masks"])
        rows.append({
            "case": r["case"], "LI_count": r["LI_count"],
            "distributive": r["distributive_direct"],
            "lm_count": res["lm_count"], "supersolvable": res["supersolvable"],
        })
        print(f"{r['case']:22} |L|={r['LI_count']:4} distributive={r['distributive_direct']} "
              f"LM={res['lm_count']:4} supersolvable={res['supersolvable']}")

    payload = {
        "schema": "image_closed_li_supersolvable_probe_v1",
        "date": RUN_DATE,
        "command": "bash tools/uv-run python experiments/image-closed/li_supersolvable_probe.py",
        "cap": CAP,
        "conventions": __doc__,
        "rows": rows,
    }
    DATA_OUT.write_text(json.dumps(payload, indent=1))
    lines = [
        "# L_I supersolvability probe", "",
        f"Date: {RUN_DATE}. Exact left-modular-chain test; cases with |L_I| <= {CAP}.",
        "", "```", (__doc__ or "").strip(), "```", "",
        "| case | L_I count | distributive | #left-modular | supersolvable |",
        "|---|---|---|---|---|",
    ]
    for row in rows:
        lines.append(f"| {row['case']} | {row['LI_count']} | {row['distributive']} "
                     f"| {row['lm_count']} | {row['supersolvable']} |")
    RESULTS_OUT.write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
