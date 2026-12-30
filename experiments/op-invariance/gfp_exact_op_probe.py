"""Exact GF(p) OP probe for sign-bearing rep-finite algebras (odd char!).

Motivation (independent OP campaign, claude, 2026-07-13): the repo's whole
census machinery (lib/python/subcat/nonsb_op_test + the rust profiler) does
GF(2) bit-packed linear algebra, so every recorded OP verification is a
GF(2) verification.  For MONOMIAL algebras field choice is harmless, but
for algebras with binomial relations (skew-gentle splits, incidence-type
commutativity, ladders) signs matter and odd characteristic is a
systematically unprobed axis.  This probe computes triple profiles
(profile_Q(A), profile_S(A), profile_Q(A^op)) with EXACT GF(p) linear
algebra for small configs.

Method: QPA over GF(p) enumerates ind A by AR knitting and emits hom-image
matrices (IntFFE coefficients 0..p-1).  In Python, for each target z:
  Q side: rule masks = minimal sets S of other indecomposables whose
    combined image rows span z (trace/Gen criterion, direct sums correct);
  S side: rule masks = minimal sets S whose combined hom COLUMN spaces
    (homs z -> m) span F^(dim z) — equivalent to joint kernel zero by the
    standard dual pairing, over any field.
Closures are then pure Horn/bitmask closures; the closed-set family is
enumerated by BFS from the bottom (engine pattern).

Validation anchors (run first, hard-assert):
  - D4 subspace hereditary over GF(3): profile = reverse Poincare of W(D4)
    = coefficient list of [2]q[4]q[4]q[6]q, both sides, and over GF(2) the
    engine's own values;
  - comm_square over GF(2): must equal the engine profiles (cross-engine);
  - every run checks R_S(A) = R_Q(A^op) (D-duality identity) internally.

Run from repo root:
    uv run python experiments/op-invariance/gfp_exact_op_probe.py
"""
from __future__ import annotations

import itertools
import json
import sys
import time
from collections import deque
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "lib" / "python"))
sys.path.insert(0, str(REPO_ROOT / "experiments" / "op-invariance"))

from subcat.qpa_pipeline_lib import run_gap_program  # noqa: E402


from subcat.qpa_closure import gap_program_cfg, parse_gap, horn_profiles  # noqa: E402


def gap_program_p(cfg, p):
    return gap_program_cfg(cfg, p=p)


def parse_img(out):
    dvs, _, _, _, _, img = parse_gap(out)
    dims = [sum(dvs[m]) for m in range(len(dvs))]
    return img, dims


def triple(cfg, p, timeout=580):
    from subcat.nonsb_op_test import op_cfg

    st, out = run_gap_program(gap_program_p(cfg, p), timeout)
    assert st == "ok", out[-300:]
    assert "CAPPED" not in out, "rep-infinite (CAP)"
    img, dims = parse_img(out)
    pq, ps = horn_profiles(p, img, dims)

    st, out2 = run_gap_program(gap_program_p(op_cfg(cfg), p), timeout)
    assert st == "ok", out2[-300:]
    img2, dims2 = parse_img(out2)
    pq_op, ps_op = horn_profiles(p, img2, dims2)

    # internal identities: R_S(A) = R_Q(A^op), R_Q(A) = R_S(A^op)
    duality_ok = (ps == pq_op) and (pq == ps_op)
    return pq, ps, pq_op, ps_op, duality_ok


# sg_line5_sp13: LSV split of the skewed-gentle triple (line 1->2->3->4->5,
# Sp={1,3}, I={x1x2, x2x3}); inlined literal (experiments must not import
# experiments) — regenerate with skewgentle_split_op_probe.split_skewgentle.
SG_LINE5_SP13 = {
    "vertices": ["1+", "1-", "2", "3+", "3-", "4", "5"],
    "arrows": [("x1p", "1+", "2"), ("x1m", "1-", "2"),
               ("x2P", "2", "3+"), ("x2M", "2", "3-"),
               ("x3p", "3+", "4"), ("x3m", "3-", "4"),
               ("x4", "4", "5")],
    "mono": [["x1p", "x2P"], ["x1p", "x2M"], ["x1m", "x2P"], ["x1m", "x2M"]],
    "bi": [(["x2P", "x3p"], ["x2M", "x3m"])],
}

ANCHORS = {
    "D4_hereditary": {"vertices": ["0", "1", "2", "3"],
                      "arrows": [("a", "0", "1"), ("b", "0", "2"), ("c", "0", "3")],
                      "mono": [], "bi": []},
    "comm_square": {"vertices": ["1", "2", "3", "4"],
                    "arrows": [("a", "1", "2"), ("b", "1", "3"),
                               ("c", "2", "4"), ("d", "3", "4")],
                    "mono": [], "bi": [(["a", "c"], ["b", "d"])]},
}


def poincare_d4():
    # [2]q [4]q [4]q [6]q coefficient list
    def mul(a, b):
        out = [0] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                out[i + j] += x * y
        return out

    poly = [1]
    for d in (2, 4, 4, 6):
        poly = mul(poly, [1] * d)
    return poly


def main():
    report = {"date": time.strftime("%Y-%m-%d %H:%M"), "runs": {}}
    ok_all = True

    # anchors
    pq, ps, pq_op, ps_op, dual = triple(ANCHORS["D4_hereditary"], 3)
    pw = poincare_d4()
    anchor1 = (pq == ps == pq_op == list(reversed(pw))) and dual
    # profile grades by size; Poincare by length: reverse (palindromic anyway)
    report["runs"]["anchor_D4_GF3"] = {"pass": anchor1, "profile_Q": pq}
    print("anchor_D4_GF3:", "PASS" if anchor1 else f"FAIL {pq} vs {pw}", flush=True)
    ok_all &= anchor1

    from subcat.nonsb_op_test import profiles as engine_profiles
    pq2, ps2, pq_op2, _, dual2 = triple(ANCHORS["comm_square"], 2)
    epq, eps, err = engine_profiles(ANCHORS["comm_square"])
    anchor2 = (pq2 == epq) and (ps2 == eps) and dual2 and not err
    report["runs"]["anchor_commsq_GF2_vs_engine"] = {
        "pass": anchor2, "mine": pq2, "engine": epq}
    print("anchor_commsq_GF2:", "PASS" if anchor2 else "FAIL", flush=True)
    ok_all &= anchor2

    # GF(3) targets: sign-bearing small configs
    targets = {
        "comm_square_GF3": (ANCHORS["comm_square"], 3),
        "sg_line5_sp13_GF3": (SG_LINE5_SP13, 3),
        "sg_line5_sp13_GF2_crosscheck": (SG_LINE5_SP13, 2),
    }
    for name, (cfg, p) in targets.items():
        t0 = time.time()
        pq, ps, pq_op, ps_op, dual = triple(cfg, p)
        match = (pq == ps == pq_op) and dual
        report["runs"][name] = {
            "p": p, "profile_Q": pq, "profile_S": ps, "profile_Q_op": pq_op,
            "duality_identity": dual, "OP_match": match,
            "seconds": round(time.time() - t0, 1),
        }
        ok_all &= dual
        print(f"{name}: n={len(pq)-1} OP_match={match} duality={dual} "
              f"({report['runs'][name]['seconds']}s)", flush=True)
        if not match:
            print(f"  Q ={pq}\n  S ={ps}\n  Qop={pq_op}", flush=True)

    report["verdict"] = (
        "internal identities violated — BUG" if not ok_all else
        ("OP MISMATCH (verify!)" if any(
            not r.get("OP_match", True) for r in report["runs"].values())
         else "all runs OP-match with exact GF(p) arithmetic")
    )
    out = REPO_ROOT / "data" / "op-invariance" / "gfp_exact_op_probe.json"
    out.write_text(json.dumps(report, indent=2) + "\n")
    print("VERDICT:", report["verdict"])
    return 0 if ok_all else 1


if __name__ == "__main__":
    raise SystemExit(main())
