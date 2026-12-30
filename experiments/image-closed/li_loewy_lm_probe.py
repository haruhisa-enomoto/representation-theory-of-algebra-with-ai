#!/usr/bin/env python3
"""Loewy filtration and left-modularity probe for L_I.

Per census case with |L_I| <= CAP, computes exactly:
  (P1) Loewy lengths of all indecomposables; whether the Loewy filtration
       elements Z_k = {X : LL(X) <= k} = mod(A/rad^k) are image-closed
       (Lemma LL predicts yes) and LEFT-MODULAR in L_I (Conjecture LM-R);
  (P2) whether every BI-CLOSED element (closed under single-copy quotients
       and submodules, transitively = mod(A/I)) is left-modular — REFUTED
       in general: Lambda_3 gives m = mod(Lambda_3/(rho)) non-left-modular,
       witness pentagon printed;
  (P3) whether a maximal chain of left-modular elements exists PASSING
       THROUGH the Loewy flag (refined supersolvability Conjecture SS-I').

Left-modularity of m: (x v m) ^ y = x v (m ^ y) for all closed x <= y.
Conventions as in the census (subcat.gf2rep machinery).

Usage:  bash tools/uv-run python experiments/image-closed/li_loewy_lm_probe.py
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from subcat.gf2rep import (
    GenCogenEngine,
    build_cyclic_nakayama,
    build_loop,
    build_looptrap,
    build_type_a,
    rank2,
    reduce_basis,
)

REPO_ROOT = Path(__file__).resolve().parents[2]
CENSUS = REPO_ROOT / "data/image-closed/li_small_census.json"
DATA_OUT = REPO_ROOT / "data/image-closed/li_loewy_lm_probe.json"
RESULTS_OUT = REPO_ROOT / "results/image-closed/li_loewy_lm_probe.md"

RUN_DATE = "2026-07-13"
CAP = 620

BUILDERS = {
    "A1": lambda: build_type_a("A1", 1, []),
    "A2_linear": lambda: build_type_a("A2_linear", 2, [(0, 1)]),
    "A3_linear": lambda: build_type_a("A3_linear", 3, [(0, 1), (1, 2)]),
    "A3_sink": lambda: build_type_a("A3_sink", 3, [(0, 1), (2, 1)]),
    "A3_source": lambda: build_type_a("A3_source", 3, [(1, 0), (1, 2)]),
    "loop_x2": lambda: build_loop("loop_x2", 2),
    "loop_x3": lambda: build_loop("loop_x3", 3),
    "nakayama_lin_n3_r2": lambda: build_type_a("nakayama_lin_n3_r2", 3, [(0, 1), (1, 2)], max_len=2),
    "nakayama_lin_n4_r2": lambda: build_type_a("nakayama_lin_n4_r2", 4, [(0, 1), (1, 2), (2, 3)], max_len=2),
    "nakayama_lin_n4_r3": lambda: build_type_a("nakayama_lin_n4_r3", 4, [(0, 1), (1, 2), (2, 3)], max_len=3),
    "A4_linear": lambda: build_type_a("A4_linear", 4, [(0, 1), (1, 2), (2, 3)]),
    "nakayama_cyc_n2_r2": lambda: build_cyclic_nakayama("nakayama_cyc_n2_r2", 2, 2),
    "nakayama_cyc_n3_r2": lambda: build_cyclic_nakayama("nakayama_cyc_n3_r2", 3, 2),
    "nakayama_cyc_n3_r3": lambda: build_cyclic_nakayama("nakayama_cyc_n3_r3", 3, 3),
    "looptrap_r2": lambda: build_looptrap("looptrap_r2", 2),
    "looptrap_r3": lambda: build_looptrap("looptrap_r3", 3),
}


def loewy_length(rep, quiver) -> int:
    spans = [[1 << i for i in range(d)] for d in rep.dims]
    ll = 0
    while any(spans):
        ll += 1
        new = [[] for _ in rep.dims]
        for a, (s, t) in enumerate(quiver):
            for vec in spans[s]:
                img = 0
                for i, row in enumerate(rep.mats[a]):
                    if bin(row & vec).count("1") & 1:
                        img |= 1 << i
                if img:
                    new[t].append(img)
        spans = [reduce_basis(x) for x in new]
    return ll


def single_map_relations(eng):
    """quot[j][i]: ind_j is a quotient of ind_i; sub[i][j]: ind_i embeds in ind_j."""
    n = eng.n
    quot = [[False] * n for _ in range(n)]
    sub = [[False] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            basis = eng.homs[i][j]
            dims_i, dims_j = eng.inds[i].dims, eng.inds[j].dims
            for mask in range(1, 1 << len(basis)):
                phi = [[0] * dims_j[v] for v in range(len(dims_j))]
                for b in range(len(basis)):
                    if (mask >> b) & 1:
                        for v in range(len(dims_j)):
                            for rr in range(dims_j[v]):
                                phi[v][rr] ^= basis[b][v][rr]
                if all(rank2(list(phi[v])) == dims_j[v] for v in range(len(dims_j))):
                    quot[j][i] = True
                mono = True
                for v in range(len(dims_i)):
                    cols = []
                    for c in range(dims_i[v]):
                        col = 0
                        for rr in range(dims_j[v]):
                            if (phi[v][rr] >> c) & 1:
                                col |= 1 << rr
                        cols.append(col)
                    if dims_i[v] and rank2(cols) != dims_i[v]:
                        mono = False
                        break
                if mono:
                    sub[i][j] = True
    return quot, sub


def main() -> None:
    sys.setrecursionlimit(100000)
    census = json.loads(CENSUS.read_text())
    assert census["schema"] == "image_closed_li_small_census_v4"
    rep_by = {r["case"]: r for r in census["reports"]}
    rows = []
    for name, build in BUILDERS.items():
        case, r = build(), rep_by[name]
        if r["LI_count"] > CAP:
            continue
        eng = GenCogenEngine(case)
        n = eng.n
        masks = sorted(r["closed_masks"], key=lambda m: (bin(m).count("1"), m))
        full, ms = masks[-1], set(masks)

        def join(a, b):
            u, best = a | b, full
            for c in masks:
                if u & ~c == 0 and bin(c).count("1") < bin(best).count("1"):
                    best = c
            return best

        J = {}
        for a in masks:
            for b in masks:
                J[(a, b)] = join(a, b)
        lm = set()
        for m in masks:
            good = True
            for x in masks:
                if not good:
                    break
                for y in masks:
                    if x & ~y == 0 and J[(x, m)] & y != J[(x, m & y)]:
                        good = False
                        break
            if good:
                lm.add(m)

        lls = [loewy_length(rep, case["quiver"]) for rep in case["inds"]]
        flag = []
        for k in range(1, max(lls) + 1):
            flag.append(sum(1 << i for i, l in enumerate(lls) if l <= k))
        flag_closed = all(f in ms for f in flag)
        flag_lm = flag_closed and all(f in lm for f in flag)

        quot, sub = single_map_relations(eng)
        below = [[quot[y][x] or sub[y][x] for x in range(n)] for y in range(n)]
        for k in range(n):
            for a in range(n):
                for b in range(n):
                    if below[a][k] and below[k][b]:
                        below[a][b] = True
        biclosed_non_lm = []
        for m in masks:
            bic = all(
                not ((m >> x) & 1 and below[y][x] and not (m >> y) & 1)
                for x in range(n)
                for y in range(n)
            )
            if bic and m not in lm:
                biclosed_non_lm.append(m)

        covers = {m: [x for x in range(n) if not (m >> x) & 1 and (m | (1 << x)) in ms] for m in masks}
        chain_ok = flag_lm
        if chain_ok:
            sf = sorted(set(flag) | {0, full}, key=lambda m: bin(m).count("1"))
            for a, b in zip(sf, sf[1:]):
                stack, seen, reach = [a], {a}, a == b
                while stack and not reach:
                    m = stack.pop()
                    if m == b:
                        reach = True
                        break
                    for x in covers[m]:
                        d2 = m | (1 << x)
                        if d2 & ~b == 0 and d2 in lm and d2 not in seen:
                            seen.add(d2)
                            stack.append(d2)
                if not reach:
                    chain_ok = False
                    break

        rows.append({
            "case": name, "LI_count": r["LI_count"], "loewy_lengths": lls,
            "flag_closed": flag_closed, "flag_left_modular": flag_lm,
            "biclosed_non_lm_masks": biclosed_non_lm,
            "lm_chain_through_flag": chain_ok, "lm_count": len(lm),
        })
        print(f"{name:22} flag closed={flag_closed} flag LM={flag_lm} "
              f"#biclosed-nonLM={len(biclosed_non_lm)} LM-chain-through-flag={chain_ok}")

    payload = {
        "schema": "image_closed_li_loewy_lm_probe_v1",
        "date": RUN_DATE,
        "command": "bash tools/uv-run python experiments/image-closed/li_loewy_lm_probe.py",
        "cap": CAP,
        "conventions": __doc__,
        "rows": rows,
    }
    DATA_OUT.write_text(json.dumps(payload, indent=1))
    lines = [
        "# Loewy filtration / left-modularity probe", "",
        f"Date: {RUN_DATE}.", "", "```", (__doc__ or "").strip(), "```", "",
        "| case | L_I | flag closed | flag LM | #biclosed non-LM | LM chain thru flag |",
        "|---|---|---|---|---|---|",
    ]
    for row in rows:
        lines.append(
            f"| {row['case']} | {row['LI_count']} | {row['flag_closed']} | {row['flag_left_modular']} "
            f"| {len(row['biclosed_non_lm_masks'])} | {row['lm_chain_through_flag']} |")
    lines += ["", "Lambda_3's bi-closed non-left-modular elements include "
              "m = mod(Lambda_3/(rho)) = {S_u, S_v, M_a}: witness pentagon "
              "x = {S_v, M_rho1, N_2} < y = x + {N_1} with (x v m) ^ y = y "
              "but x v (m ^ y) = x."]
    RESULTS_OUT.write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
