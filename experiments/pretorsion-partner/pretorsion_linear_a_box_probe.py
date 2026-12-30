#!/usr/bin/env python3
"""Box characterization of realizable middles Z for linear A_n (n <= 5).

Claim tested (see the session note of 2026-07-11 17:00 and its successor):
for A = linear A_n and T in L_Q with minimal partner phi(T) and
Z_min := T cap phi(T), the realized middles {T cap F : F partner of T}
are EXACTLY

    BOX(T) = { Z : Z_min <= Z <= T, Z closed under submodules-lying-in-T }.

Necessity is proved in general (any fin.dim. algebra): Z >= Z_min because
phi(T) <= F for every partner, and submodule-closure-within-T because a
submodule of a Z-object lying in T also lies in F (F submodule-closed),
hence in Z.  This probe tests sufficiency and the resulting count formula.

In interval coordinates (module M[a,b], socle end b for the orientation
1 -> 2 -> ... -> n), submodules of M[a,b] are M[a',b] with a' >= a, so a
member of BOX(T) is determined by one suffix choice in each "socle column"
col_b cap T = {[a,b] in T} (ordered by inclusion), subject to containing
Z_min cap col_b.  Hence

    |BOX(T)| = prod_b ( |col_b cap T| - |col_b cap Z_min| + 1 )

and BOX(T) is a product of chains (so distributive and graded).  The probe
checks, for every T in every linear A_n census case:

  1. set equality  {realized Z}  =  BOX(T)  (constructed explicitly);
  2. the count formula against the partner count;
  3. the same count with LEFT-end columns (negative control - must fail);
  4. #distinct Z_min over all T, against n! (see the module-level NOTE:
     this is NOT |im phi|, which is the Bell count of ledger row 21).
"""

from __future__ import annotations

import argparse
import json
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from typing import Any

from subcat.qpa_pipeline_lib import REPO_ROOT

import math

# NOTE: #distinct Z_min is NOT |im phi| (phi(T) = {Y : t_T(Y) in Z_min}
# depends on T through the trace, so different (T, Z_min) can collide or
# separate at the F level); |im phi| = Bell numbers is ledger row 21 and is
# a statement about F-masks.  Empirically #distinct Z_min = n! (this probe).


def run_case(cb: dict[str, Any]) -> dict[str, Any] | None:
    name = cb["case"]
    n = len(cb["modules"][0]["dimension_vector"])
    if name not in {f"A{n}_linear_hereditary", "A2_hereditary"}:
        return None
    nmod = cb["module_count"]
    interval = {}
    for m in cb["modules"]:
        sup = [v + 1 for v, d in enumerate(m["dimension_vector"]) if d]
        interval[m["index"] - 1] = (min(sup), max(sup))
    phi = {int(k): v for k, v in cb["partner_relation"]["phi_masks"].items()}
    realized = defaultdict(set)
    for p in cb["pretorsion_pairs"]:
        realized[p["T_mask"]].add(p["overlap_mask"])

    set_ok = count_ok = left_ok = 0
    set_bad = count_bad = left_bad = 0
    witness = None
    zmins = set()
    for t, zs in realized.items():
        zmin = t & phi[t]
        zmins.add(zmin)
        # socle columns: key = right end b; chain ordered by a descending
        cols: dict[int, list[int]] = defaultdict(list)
        for i in range(nmod):
            if t >> i & 1:
                cols[interval[i][1]].append(i)
        for b in cols:
            cols[b].sort(key=lambda i: -interval[i][0])  # smallest module first
        # explicit BOX construction: per column, suffix depths >= zmin depth
        box_masks = {0}
        count = 1
        for b, chain in sorted(cols.items()):
            # (Z1) forces Z_min cap col to be the deepest entries of the chain
            forced = [i for i in chain if zmin >> i & 1]
            if forced != chain[: len(forced)]:
                raise RuntimeError(f"{name}: Z_min not a column suffix at T={t}")
            mb = len(forced)
            choices = []
            for d in range(mb, len(chain) + 1):
                mask = 0
                for i in chain[:d]:
                    mask |= 1 << i
                choices.append(mask)
            count *= len(choices)
            box_masks = {z | c for z in box_masks for c in choices}
        if box_masks == zs:
            set_ok += 1
        else:
            set_bad += 1
            if witness is None:
                witness = {"T_mask": t, "box_size": len(box_masks), "realized": len(zs)}
        if count == len(zs):
            count_ok += 1
        else:
            count_bad += 1
        # negative control: left-end columns
        lcols: dict[int, list[int]] = defaultdict(list)
        lz: dict[int, int] = defaultdict(int)
        for i in range(nmod):
            if t >> i & 1:
                lcols[interval[i][0]].append(i)
                if zmin >> i & 1:
                    lz[interval[i][0]] += 1
        lcount = 1
        for a, chain in lcols.items():
            lcount *= len(chain) - lz[a] + 1
        if lcount == len(zs):
            left_ok += 1
        else:
            left_bad += 1
    return {
        "case": name,
        "rank": n,
        "T_count": len(realized),
        "set_equality": {"ok": set_ok, "bad": set_bad, "witness": witness},
        "count_formula": {"ok": count_ok, "bad": count_bad},
        "left_end_control": {"ok": left_ok, "bad": left_bad},
        "distinct_Zmin": len(zmins),
        "factorial_target": math.factorial(n),
        "factorial_match": len(zmins) == math.factorial(n),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--inputs",
        nargs="+",
        type=Path,
        default=[
            REPO_ROOT / "data" / "pretorsion_residual_qpa.json",
            REPO_ROOT / "data" / "pretorsion_residual_qpa_a5_linear.json",
        ],
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=REPO_ROOT / "data" / "pretorsion-partner" / "pretorsion_linear_a_box_probe.json",
    )
    parser.add_argument(
        "--markdown",
        type=Path,
        default=REPO_ROOT / "results" / "pretorsion-partner" / "pretorsion_linear_a_box_probe.md",
    )
    args = parser.parse_args()
    rows = []
    inputs = []
    for path in args.inputs:
        path = path if path.is_absolute() else REPO_ROOT / path
        blob = json.load(open(path))
        inputs.append(str(path.resolve().relative_to(REPO_ROOT)))
        for cb in blob["cases"]:
            row = run_case(cb)
            if row:
                rows.append(row)
    payload = {
        "schema": "pretorsion_linear_a_box_probe_v1",
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "inputs": inputs,
        "cases": rows,
    }
    lines = [
        "# Box characterization of realizable middles (linear type A)",
        "",
        f"Generated: {payload['generated_at']}",
        "",
        "Realized {Z = T cap F} vs BOX(T) = {Z_min <= Z <= T, closed under",
        "submodules-lying-in-T}; see script docstring.  'left control' uses",
        "top-end columns instead of socle columns and must fail.",
        "",
        "| case | #T | set equality | count formula | left control ok (should be < #T) | distinct Z_min | n! |",
        "|---|---:|---|---|---:|---:|---|",
    ]
    for r in rows:
        lines.append(
            "| {case} | {t} | {se} | {cf} | {lc} | {zm} | {bell} |".format(
                case=r["case"],
                t=r["T_count"],
                se=f"{r['set_equality']['ok']}/{r['T_count']}",
                cf=f"{r['count_formula']['ok']}/{r['T_count']}",
                lc=r["left_end_control"]["ok"],
                zm=r["distinct_Zmin"],
                bell=f"{r['factorial_target']} ({'match' if r['factorial_match'] else 'MISMATCH'})",
            )
        )
    lines += ["", "Witnesses: `data/pretorsion-partner/pretorsion_linear_a_box_probe.json`."]
    markdown = "\n".join(lines) + "\n"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    args.markdown.parent.mkdir(parents=True, exist_ok=True)
    args.markdown.write_text(markdown, encoding="utf-8")
    print(markdown, end="")


if __name__ == "__main__":
    main()
