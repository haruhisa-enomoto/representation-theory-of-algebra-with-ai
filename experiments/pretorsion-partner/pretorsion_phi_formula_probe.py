#!/usr/bin/env python3
"""Intrinsic phi formula for linear A_n, and the Bell count of its image.

For T in L_Q(k A_n linear), row-prefix vector beta (M[a,b] in T iff
b <= beta_a), define

  s_d = min{ a : beta_a = d-1 }                       (infty if none)
  Z0(T) = add{ M[a,d] in T : some a' < a has beta_{a'} = d-1 }
  p_d  = max{ a <= d : beta_a >= d and a <= s_d }      (0 if none)
  alpha_d = p_d + 1,
  PHI(T) = add{ M[c,d] : c >= alpha_d }.

Claims tested against the stored censuses (linear A_2..A_5, every T):

  1. Z0(T) = T cap phi(T) = Z_min(T)   (phi = stored minimal partner);
  2. PHI(T) = phi(T) as masks (the alpha-vector formula IS the minimal
     partner);
  3. |{alpha(beta)}| = Bell number B_{n+1} for n = 1..8 (pure formula,
     no module input; extends the row 21 verification beyond n = 5).

Provenance: rule discovered and verified 2026-07-11 (session
claude-dc279405); proofs delegated/audited separately - see the thread
notes of the same date.
"""

from __future__ import annotations

import argparse
import json
import math
from datetime import datetime
from itertools import product
from pathlib import Path
from typing import Any

from subcat.qpa_pipeline_lib import REPO_ROOT

BELL = {2: 2, 3: 5, 4: 15, 5: 52, 6: 203, 7: 877, 8: 4140, 9: 21147, 10: 115975}


def alpha_of_beta(beta: dict[int, int], n: int) -> tuple[int, ...]:
    out = []
    for d in range(1, n + 1):
        s = min((a for a in range(1, n + 1) if beta[a] == d - 1), default=None)
        cand = [
            a
            for a in range(1, d + 1)
            if beta[a] >= d and (s is None or a <= s)
        ]
        out.append(1 + (max(cand) if cand else 0))
    return tuple(out)


def check_case(cb: dict[str, Any]) -> dict[str, Any] | None:
    name = cb["case"]
    n = len(cb["modules"][0]["dimension_vector"])
    if name not in {f"A{n}_linear_hereditary", "A2_hereditary"}:
        return None
    interval = {}
    for m in cb["modules"]:
        sup = [v + 1 for v, d in enumerate(m["dimension_vector"]) if d]
        interval[m["index"] - 1] = (min(sup), max(sup))
    nmod = cb["module_count"]
    phi = {int(k): v for k, v in cb["partner_relation"]["phi_masks"].items()}
    z_ok = z_bad = f_ok = f_bad = 0
    witness = None
    for t, ph in phi.items():
        beta = {a: a - 1 for a in range(1, n + 1)}
        for i, (a, b) in interval.items():
            if t >> i & 1:
                beta[a] = max(beta[a], b)
        # claim 1: Z0 = T cap phi
        pred_z = 0
        for i, (a, d) in interval.items():
            if t >> i & 1 and any(beta[ap] == d - 1 for ap in range(1, a)):
                pred_z |= 1 << i
        if pred_z == t & ph:
            z_ok += 1
        else:
            z_bad += 1
        # claim 2: PHI(T) = phi
        al = alpha_of_beta(beta, n)
        pred_f = 0
        for i, (c, d) in interval.items():
            if c >= al[d - 1]:
                pred_f |= 1 << i
        if pred_f == ph:
            f_ok += 1
        else:
            f_bad += 1
            if witness is None:
                witness = {"T_mask": t, "predicted": pred_f, "actual": ph}
    return {
        "case": name,
        "T_count": len(phi),
        "Z0_rule": {"ok": z_ok, "bad": z_bad},
        "phi_formula": {"ok": f_ok, "bad": f_bad, "witness": witness},
    }


def bell_counts(max_n: int) -> list[dict[str, Any]]:
    rows = []
    for n in range(1, max_n + 1):
        seen = set()
        for vec in product(*[range(a - 1, n + 1) for a in range(1, n + 1)]):
            beta = {a: vec[a - 1] for a in range(1, n + 1)}
            seen.add(alpha_of_beta(beta, n))
        rows.append(
            {
                "n": n,
                "image_size": len(seen),
                "bell": BELL.get(n + 1),
                "match": len(seen) == BELL.get(n + 1),
            }
        )
    return rows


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
    parser.add_argument("--max-n", type=int, default=8)
    parser.add_argument(
        "--output",
        type=Path,
        default=REPO_ROOT / "data" / "pretorsion-partner" / "pretorsion_phi_formula_probe.json",
    )
    parser.add_argument(
        "--markdown",
        type=Path,
        default=REPO_ROOT / "results" / "pretorsion-partner" / "pretorsion_phi_formula_probe.md",
    )
    args = parser.parse_args()
    case_rows = []
    inputs = []
    for path in args.inputs:
        path = path if path.is_absolute() else REPO_ROOT / path
        blob = json.load(open(path))
        inputs.append(str(path.resolve().relative_to(REPO_ROOT)))
        for cb in blob["cases"]:
            row = check_case(cb)
            if row:
                case_rows.append(row)
    bell_rows = bell_counts(args.max_n)
    payload = {
        "schema": "pretorsion_phi_formula_probe_v1",
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "inputs": inputs,
        "cases": case_rows,
        "bell_counts": bell_rows,
    }
    lines = [
        "# Intrinsic phi formula (linear A_n) and Bell image counts",
        "",
        f"Generated: {payload['generated_at']}",
        "",
        "| case | #T | Z0 = T cap phi | PHI(T) = phi(T) |",
        "|---|---:|---|---|",
    ]
    for r in case_rows:
        lines.append(
            f"| {r['case']} | {r['T_count']} "
            f"| {r['Z0_rule']['ok']}/{r['T_count']} "
            f"| {r['phi_formula']['ok']}/{r['T_count']} |"
        )
    lines += ["", "| n | #distinct alpha(beta) | Bell B_{n+1} | match |", "|---:|---:|---:|---|"]
    for r in bell_rows:
        lines.append(f"| {r['n']} | {r['image_size']} | {r['bell']} | {'yes' if r['match'] else 'NO'} |")
    lines += ["", "Witnesses: `data/pretorsion-partner/pretorsion_phi_formula_probe.json`."]
    markdown = "\n".join(lines) + "\n"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    args.markdown.parent.mkdir(parents=True, exist_ok=True)
    args.markdown.write_text(markdown, encoding="utf-8")
    print(markdown, end="")


if __name__ == "__main__":
    main()
