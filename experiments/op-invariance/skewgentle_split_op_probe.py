"""OP falsification probe on split skew-gentle (clannish) algebras.

Class: basic split algebras kQhat/Ihat of skewed-gentle triples (Q, Sp, I)
via the Labardini-Fragoso--Schroll--Valdivieso recipe (arXiv:2006.05836,
section 2.1; left-to-right composition, matching QPA):

  - each special vertex v splits into v+, v-;
  - each ordinary arrow a lifts to one copy per split endpoint;
  - each gentle relation ab (a then b) lifts to
      sum_j lambda_j (i,a,j)(j,b,k),  lambda_j = -1 iff j is a minus vertex:
    a MONOMIAL relation for each endpoint choice when the middle vertex is
    ordinary, and a BINOMIAL relation (i,a,m+)(m+,b,k) - (i,a,m-)(m-,b,k)
    when the middle vertex m is special.

Probe design (independent OP campaign, claude, 2026-07-13): the configs mix
binomial and monomial lifted relations with BROKEN mirror symmetry, so the
split algebras are non-monomial, non-special-biserial, non-incidence, with
non-Dynkin quivers and Loewy length >= 3 — outside every covered class and
census scope of the op-invariance ledger (rows 3-6, 19, DQ/DQ-F).
Rep-finiteness is certified per-field by AR-knitting termination inside the
engine (CAP miss); no clannish-theory input is load-bearing.

For each config and each field GF(2), GF(3): compute profile_Q(A),
profile_S(A) (direct joint-kernel closure), profile_Q(A^op) and
triple-compare (engine: lib/python/subcat/nonsb_op_test.profiles, GF(2);
a field-parameterized variant of the same GAP program for GF(3)).

Any mismatch is a certified OP counterexample (campaign-completing);
matches are recorded as new-class evidence.

Run from repo root:
    uv run python experiments/op-invariance/skewgentle_split_op_probe.py
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "lib" / "python"))

from subcat.nonsb_op_test import profiles, op_cfg  # noqa: E402


# ---------------------------------------------------------------- splitting


def split_skewgentle(vertices, arrows, special, relations):
    """LSV split of a skewed-gentle triple.

    vertices: list of names; arrows: list of (label, src, tgt);
    special: set of vertex names; relations: list of (a_label, b_label)
    meaning the path 'a then b' is zero in the gentle pair.
    Returns cfg dict for nonsb_op_test.profiles.
    """
    def copies(v):
        return [f"{v}+", f"{v}-"] if v in special else [v]

    new_vertices = [c for v in vertices for c in copies(v)]
    new_arrows = []
    lift = {}  # a_label -> list of (label, src_copy, tgt_copy)
    for (l, s, t) in arrows:
        lifts = []
        for sc in copies(s):
            for tc in copies(t):
                lab = f"{l}{'p' if sc.endswith('+') else 'm' if sc.endswith('-') else ''}" \
                      f"{'P' if tc.endswith('+') else 'M' if tc.endswith('-') else ''}"
                lifts.append((lab, sc, tc))
        new_arrows.extend(lifts)
        lift[l] = lifts

    mono, bi = [], []
    arr_by = {l: (s, t) for (l, s, t) in arrows}
    for (a, b) in relations:
        sa, m = arr_by[a]
        m2, tb = arr_by[b]
        assert m == m2, f"relation {a}{b} not composable"
        # group by (source copy of a, target copy of b)
        for sca in copies(sa):
            for tcb in copies(tb):
                terms = []
                for mc in copies(m):
                    la = next(l0 for (l0, s0, t0) in lift[a] if s0 == sca and t0 == mc)
                    lb = next(l0 for (l0, s0, t0) in lift[b] if s0 == mc and t0 == tcb)
                    sign = -1 if mc.endswith("-") else 1
                    terms.append((sign, [la, lb]))
                if len(terms) == 1:
                    mono.append(terms[0][1])
                else:
                    # (+1) w1 + (-1) w2 = 0  ->  bi relation (w1, w2)
                    (s1, w1), (s2, w2) = terms
                    assert s1 == 1 and s2 == -1
                    bi.append((w1, w2))
    return {"vertices": new_vertices, "arrows": new_arrows, "mono": mono, "bi": bi}


# ------------------------------------------------------------------ configs


def line(names, senses):
    """names: vertex names v1..vn; senses[i] True = v_i -> v_{i+1}."""
    arrows = []
    for i, s in enumerate(senses):
        lab = f"x{i+1}"
        if s:
            arrows.append((lab, names[i], names[i + 1]))
        else:
            arrows.append((lab, names[i + 1], names[i]))
    return arrows


CONFIGS = {}

# Design constraints derived from the gentle-pair axioms (self-audit):
#  - an interior special vertex (ordinary in a, out b) FORCES ab in I;
#  - two specials must have every connecting word blocked by a relation
#    (else a (p,p)-string doubles to a symmetric band: rep-infinite);
#  - at least one length-2 path must survive (else rad^2 = 0: covered class);
#  - data chosen mirror-ASYMMETRIC so A and A^op are not trivially isomorphic;
#  - mixing binomial lifts (special middles) with monomial lifts (ordinary
#    middles) makes the split algebra non-monomial, non-SB, non-incidence.

v4 = ["1", "2", "3", "4"]
v5 = ["1", "2", "3", "4", "5"]
v6 = ["1", "2", "3", "4", "5", "6"]
v7 = ["1", "2", "3", "4", "5", "6", "7"]

# (D) two interior specials on a 6-line, one blocker, free tail:
#     Sp={2,4}, I={x1x2 (forced), x3x4 (forced), x2x3 (blocker)}; x4x5 alive.
CONFIGS["sg_line6_sp24_block_tail"] = split_skewgentle(
    v6, line(v6, [True] * 5), {"2", "4"},
    [("x1", "x2"), ("x3", "x4"), ("x2", "x3")],
)

# (E) same datum with a branch at the ordinary vertex 3 (arrow y: 3->7)
arrows_e = line(v6, [True] * 5) + [("y", "3", "7")]
CONFIGS["sg_line6_branch7"] = split_skewgentle(
    v6 + ["7"], arrows_e, {"2", "4"},
    [("x1", "x2"), ("x3", "x4"), ("x2", "x3")],
)

# (F') end special + interior special on a 5-line:
#     Sp={1,3}, I={x1x2 (blocker for the (p,p) word x1x2), x2x3 (forced)};
#     x3x4 alive: Loewy 3; four monomial + one binomial lifted relations.
CONFIGS["sg_line5_sp13"] = split_skewgentle(
    v5, line(v5, [True] * 4), {"1", "3"},
    [("x1", "x2"), ("x2", "x3")],
)

# (G) mixed orientation control (single special; the split algebra is
#     isomorphic to a poset incidence algebra — covered territory, kept as
#     a cheap cross-check of the splitting code, not as novel evidence)
arrows_g = [("x1", "1", "2"), ("x2", "2", "3"), ("x3", "4", "3"), ("x4", "4", "5")]
CONFIGS["sg_zigzag5_sp2"] = split_skewgentle(
    v5, arrows_g, {"2"}, [("x1", "x2")],
)

# (H) 7-line, specials {2,5}, single blocker x2x3; x3x4 and x5x6 alive
CONFIGS["sg_line7_sp25"] = split_skewgentle(
    v7, line(v7, [True] * 6), {"2", "5"},
    [("x1", "x2"), ("x4", "x5"), ("x2", "x3")],
)


# ---------------- round 2: ladder-family configs (run with --round2) ------
# Commutative ladders CL_n (2 x n grid, all squares commutative): incidence
# algebras of the 2 x n grid poset; rep-finite for n <= 4 (Escolar-Hiraoka).
# The 2 x 4 grid has 8 poset elements — outside the |P| <= 6 incidence
# habitat of 2026-07-12-0848. Non-transitive variants replace a square's
# commutativity by zero relations: no longer incidence algebras.

def ladder(n, comm_squares, zero_squares, half_zero_squares=()):
    verts = [f"a{i}" for i in range(1, n + 1)] + [f"b{i}" for i in range(1, n + 1)]
    arrows = []
    for i in range(1, n):
        arrows.append((f"t{i}", f"a{i}", f"a{i+1}"))
        arrows.append((f"u{i}", f"b{i}", f"b{i+1}"))
    for i in range(1, n + 1):
        arrows.append((f"v{i}", f"a{i}", f"b{i}"))
    mono, bi = [], []
    for i in comm_squares:  # square i: a_i -> a_{i+1} -> b_{i+1}  =  a_i -> b_i -> b_{i+1}
        bi.append(([f"t{i}", f"v{i+1}"], [f"v{i}", f"u{i}"]))
    for i in zero_squares:  # both compositions zero
        mono.append([f"t{i}", f"v{i+1}"])
        mono.append([f"v{i}", f"u{i}"])
    for i in half_zero_squares:  # one composition zero, the other free
        mono.append([f"t{i}", f"v{i+1}"])
    return {"vertices": verts, "arrows": arrows, "mono": mono, "bi": bi}


CONFIGS2 = {
    "ladder_CL4_comm": ladder(4, comm_squares=[1, 2, 3], zero_squares=[]),
    "ladder_CL3_comm_zero": ladder(3, comm_squares=[1], zero_squares=[2]),
    "ladder_CL3_comm_halfzero": ladder(3, comm_squares=[1], zero_squares=[],
                                       half_zero_squares=[2]),
    "ladder_CL3_zero_comm_asym": ladder(3, comm_squares=[2], zero_squares=[],
                                        half_zero_squares=[1]),
}


# FIELD SCOPE WARNING: the engine (lib/python/subcat/nonsb_op_test + the
# rust profiler) does GF(2) bit-packed linear algebra downstream of GAP.
# It is ONLY valid over GF(2). A first version of this probe patched the
# GAP field to GF(3) and got garbage (it even violated the D-duality
# identity R_S(A) = R_Q(A^op) — the tell). Odd-characteristic checks for
# these sign-bearing algebras live in gfp_exact_op_probe.py instead.


def main():
    import argparse

    ap = argparse.ArgumentParser()
    ap.add_argument("--round2", action="store_true",
                    help="run the ladder-family configs instead")
    args = ap.parse_args()
    configs = CONFIGS2 if args.round2 else CONFIGS
    tag = "round2_ladders" if args.round2 else "round1_skewgentle"

    out = {"date": time.strftime("%Y-%m-%d %H:%M"), "field": "GF(2)",
           "results": {}}
    verdicts = []
    for name, cfg in configs.items():
        entry = {"cfg": {k: cfg[k] for k in ("vertices", "arrows", "mono", "bi")}}
        t0 = time.time()
        pq, ps, err = profiles(cfg)
        if err:
            entry["error"] = err
            print(f"[{name}] ERROR: {err}", flush=True)
            out["results"][name] = entry
            continue
        pq_op, _, err2 = profiles(op_cfg(cfg))
        entry.update({
            "profile_Q": pq,
            "profile_S": ps,
            "profile_Q_op": pq_op,
            "err_op": err2,
            "n": (len(pq) - 1) if pq else None,
            "seconds": round(time.time() - t0, 1),
        })
        match = pq == ps == pq_op
        entry["OP_match"] = match
        verdicts.append((name, match))
        print(f"[{name}] n={entry['n']} match={match} Q={pq}", flush=True)
        if not match:
            print(f"  !!! MISMATCH: S={ps} Qop={pq_op}", flush=True)
        out["results"][name] = entry

    bad = [v for v in verdicts if not v[1]]
    out["verdict"] = (
        "OP MISMATCH over GF(2) — verify before claiming a counterexample"
        if bad else "all configs OP-match over GF(2)"
    )
    data = REPO_ROOT / "data" / "op-invariance" / f"skewgentle_split_op_probe_{tag}.json"
    data.write_text(json.dumps(out, indent=2) + "\n")
    print("VERDICT:", out["verdict"])
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
