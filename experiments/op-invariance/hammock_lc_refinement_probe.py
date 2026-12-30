"""Hammock-native refinement probe: is the E-wise (disjunctively forced)
closure profile op-invariant?

LC_Q(A) := closed sets of the DISJUNCTIVE per-hammock system: z is forced
into K whenever Cov_E(K ∩ H_E, z) holds for SOME single simple E with
(top z)_E != 0 (Lemma F semantics per hammock, but without the
conjunction over E that defines true Fac-forcing).  LC is finer than L_Q
(more forcing, fewer closed sets); it is hammock-native, so Lemma D makes
its S-side the dual system on the same carriers.  Question: is
R_LCQ(A) = R_LCQ(A^op) on the battery?  Survival = a candidate refined
conjecture at the hammock level; failure = a certified witness that the
CONJUNCTION over hammocks (the nerve coupling) is where OP's content
lives (obligation (X) sharpened).

Run: uv run python experiments/op-invariance/hammock_lc_refinement_probe.py
"""
from __future__ import annotations

import json
import sys
import time
from collections import deque
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "lib" / "python"))
sys.path.insert(0, str(REPO_ROOT / "experiments" / "op-invariance"))

from subcat.qpa_closure import gap_program_cfg, parse_gap, parse_radv  # noqa: E402
from subcat.qpa_pipeline_lib import run_gap_program  # noqa: E402
from subcat.nonsb_op_test import op_cfg  # noqa: E402
from hammock_lemmaF_check import CASES, rank_gf2, vertex_block  # noqa: E402


def lc_profile(cfg):
    st, out = run_gap_program(gap_program_cfg(cfg, want_rad=True), 580)
    assert st == "ok" and "CAPPED" not in out, out[-200:]
    dvs, _, _, _, _, img = parse_gap(out)
    radv = parse_radv(out)
    n = len(dvs)
    nv = len(cfg["vertices"])
    hammocks = {e: {m for m in range(n) if dvs[m][e]} for e in range(nv)}
    # top_e nonzero?
    tops = {}
    for z in range(n):
        dv = dvs[z]
        rad_rows = radv.get(z, [])
        tops[z] = [e for e in range(nv) if dv[e] and
                   rank_gf2([vertex_block(r, dv, e) for r in rad_rows]) < dv[e]]

    def cov(K, z, e):
        dv = dvs[z]
        rows = list(radv.get(z, []))
        for m in K & hammocks[e]:
            rows.extend(img.get((m, z), []))
        return rank_gf2([vertex_block(r, dv, e) for r in rows]) == dv[e]

    def close(K):
        K = set(K)
        changed = True
        while changed:
            changed = False
            for z in range(n):
                if z in K:
                    continue
                if any(cov(K, z, e) for e in tops[z]):
                    K.add(z)
                    changed = True
        return frozenset(K)

    bot = close(set())
    fam = {bot}
    dq = deque([bot])
    while dq:
        C = dq.popleft()
        for z in range(n):
            if z in C:
                continue
            D = close(set(C) | {z})
            if D not in fam:
                fam.add(D)
                dq.append(D)
    poly = [0] * (n + 1)
    for C in fam:
        poly[len(C)] += 1
    return poly


def main():
    results = {}
    for name, cfg in CASES.items():
        t0 = time.time()
        p = lc_profile(cfg)
        p_op = lc_profile(op_cfg(cfg))
        match = p == p_op
        results[name] = {"LC_Q": p, "LC_Q_op": p_op, "match": match,
                         "seconds": round(time.time() - t0, 1)}
        print(f"[{name}] LC match={match}", flush=True)
        if not match:
            print(f"  LC   ={p}\n  LCop ={p_op}", flush=True)
    out = {"date": time.strftime("%Y-%m-%d %H:%M"), "results": results,
           "verdict": ("LC refinement op-symmetric on battery" if all(
               r["match"] for r in results.values())
               else "LC refinement REFUTED — conjunction/nerve coupling is where OP lives")}
    (REPO_ROOT / "data" / "op-invariance" / "hammock_lc_refinement_probe.json").write_text(
        json.dumps(out, indent=2) + "\n")
    print("VERDICT:", out["verdict"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
