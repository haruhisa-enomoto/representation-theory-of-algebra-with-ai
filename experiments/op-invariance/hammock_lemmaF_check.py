"""Machine verification of Lemma F (per-hammock factorization) + first
per-hammock closure data.

Lemma F (note 2026-07-13-1120, proved): for K subset of ind A and
M in ind A,

  M in Fac(add K)  <=>  for every simple E with (top M)_E != 0:
     the E-part of top M is covered by traces from K ∩ H_E,

with H_E = {X : [X : E] != 0} = {X : dim_E X != 0} (split simples over
GF(2); hammock = composition-factor support).

This script checks the equivalence exhaustively (all K, all M not in K)
for small battery algebras and on sampled K for the crossing algebra,
using: ground truth = trace-span criterion over all of K (the engine
semantics); factorized side = per-vertex-E coverage
rank(trace_{K∩H_E} rows + rad M rows)|_E-block = dim_E M, computed from
QPA hom-images and radical bases (want_rad).

Also reports, per algebra, the per-hammock closure profiles (rules
Cov_E alone on ground set H_E) — the raw material for the nerve
aggregation study (note 2026-07-13-1140).

Run from repo root:
    uv run python experiments/op-invariance/hammock_lemmaF_check.py
"""
from __future__ import annotations

import itertools
import json
import random
import sys
import time
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "lib" / "python"))

from subcat.qpa_closure import (gap_program_cfg, parse_gap, parse_radv)  # noqa: E402
from subcat.qpa_pipeline_lib import run_gap_program  # noqa: E402

CASES = {
    "A3_fork": {"vertices": ["1", "2", "3"],
                "arrows": [("a", "1", "2"), ("b", "3", "2")],
                "mono": [], "bi": []},
    "A3_rad2": {"vertices": ["1", "2", "3"],
                "arrows": [("a", "1", "2"), ("b", "2", "3")],
                "mono": [["a", "b"]], "bi": []},
    "comm_square": {"vertices": ["1", "2", "3", "4"],
                    "arrows": [("a", "1", "2"), ("b", "1", "3"),
                               ("c", "2", "4"), ("d", "3", "4")],
                    "mono": [], "bi": [(["a", "c"], ["b", "d"])]},
    "lollipop": {"vertices": ["1", "2"],
                 "arrows": [("x", "1", "1"), ("a", "1", "2")],
                 "mono": [["x", "x"], ["x", "a"]], "bi": []},
    "crossing": {"vertices": ["0", "1", "2", "3", "4"],
                 "arrows": [("a", "1", "0"), ("b", "2", "0"),
                            ("c", "0", "3"), ("d", "0", "4")],
                 "mono": [["a", "d"], ["b", "c"]], "bi": []},
}


def rank_gf2(rows):
    basis = []
    for r in rows:
        x = 0
        for j, v in enumerate(r):
            if v % 2:
                x |= 1 << j
        for b in basis:
            x = min(x, x ^ b)
        if x:
            basis.append(x)
    return len(basis)


def vertex_block(row, dv, e):
    off = sum(dv[:e])
    return tuple(row[off:off + dv[e]])


def main():
    verdicts = {}
    for name, cfg in CASES.items():
        st, out = run_gap_program(gap_program_cfg(cfg, want_rad=True), 580)
        assert st == "ok" and "CAPPED" not in out, (name, out[-200:])
        dvs, _, _, _, _, img = parse_gap(out)
        radv = parse_radv(out)
        n = len(dvs)
        nv = len(cfg["vertices"])
        dims = [sum(dvs[m]) for m in range(n)]

        def gen_ground_truth(K, z):
            rows = []
            for m in K:
                rows.extend(img.get((m, z), []))
            return rank_gf2(rows) == dims[z] if dims[z] else True

        hammocks = {e: {m for m in range(n) if dvs[m][e]} for e in range(nv)}

        def cov_E(K, z, e):
            """E-part of top z covered by traces from K ∩ H_e."""
            dv = dvs[z]
            rad_rows = radv.get(z, [])
            rows = list(rad_rows)
            for m in K & hammocks[e]:
                rows.extend(img.get((m, z), []))
            blocks = [vertex_block(r, dv, e) for r in rows]
            full = [vertex_block(r, dv, e) for r in rad_rows]
            # covered iff (trace+rad) fills the e-block modulo nothing:
            # rank of e-blocks of (trace+rad) rows == dim_e z ... but the
            # e-block of top z has dim = dim_e z - dim_e rad z; coverage
            # means (trace+rad) e-projection spans the full e-block of z
            return rank_gf2(blocks) == dv[e]

        def factorized(K, z):
            dv = dvs[z]
            rad_rows = radv.get(z, [])
            for e in range(nv):
                if not dv[e]:
                    continue
                # (top z)_e nonzero iff dim_e z > dim_e rad z
                rad_dim_e = rank_gf2([vertex_block(r, dv, e) for r in rad_rows])
                if rad_dim_e == dv[e]:
                    continue  # no e-part in top
                if not cov_E(K, z, e):
                    return False
            return True

        t0 = time.time()
        mism = 0
        checks = 0
        subsets = None
        if n <= 11:
            subsets = range(1 << n)
        else:
            rng = random.Random(13)
            subsets = [rng.getrandbits(n) for _ in range(4000)]
        for Kmask in subsets:
            K = {m for m in range(n) if Kmask & (1 << m)}
            for z in range(n):
                if z in K:
                    continue
                checks += 1
                if gen_ground_truth(K, z) != factorized(K, z):
                    mism += 1
                    if mism <= 3:
                        print(f"[{name}] MISMATCH K={sorted(K)} z={z}")
        verdicts[name] = {"n": n, "checks": checks, "mismatches": mism,
                          "seconds": round(time.time() - t0, 1),
                          "hammock_sizes": {str(e): len(h) for e, h in hammocks.items()}}
        print(f"[{name}] n={n} checks={checks} mismatches={mism} "
              f"({verdicts[name]['seconds']}s) hammocks="
              f"{[len(h) for h in hammocks.values()]}", flush=True)

    ok = all(v["mismatches"] == 0 for v in verdicts.values())
    out = {"date": time.strftime("%Y-%m-%d %H:%M"), "verdicts": verdicts,
           "verdict": "Lemma F verified on all checks" if ok else "MISMATCHES"}
    (REPO_ROOT / "data" / "op-invariance" / "hammock_lemmaF_check.json").write_text(
        json.dumps(out, indent=2) + "\n")
    print("VERDICT:", out["verdict"])
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
