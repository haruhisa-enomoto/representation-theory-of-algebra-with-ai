"""Mesh principal-pivot reciprocity on synthetic translation quivers.

Claim 93 reduces OP (modulo the knitting lemma) to the reciprocity
`Q_num(H, q) = Q_num(H^T, q)` for Hom matrices of representation-finite
categories, where `H^{-1}` is the AR-mesh matrix.  This sweep asks WHERE
that reciprocity actually lives: for each randomly knitted finite
translation quiver (generator copied from
`ladder_profile_translation_quivers.py`), build the mesh matrix `K`
(columns `[y]+[tau y]-[middle]`, projective columns `[p]-[rad p]`), set
`H = K^{-1}` when `K` is unimodular, and compare the graded counts of the
two numerical families exhaustively over all subsets.

Strata recorded per specimen: the realizability-proxy axiom profile
(A0-A4), whether `H` is Hom-like (entrywise nonnegative with positive
diagonal), and reciprocity pass/fail.  Real AR controls are included as
anchors (must pass).  A failure on an axiom-passing, Hom-like specimen
would locate the reciprocity strictly inside realizability; universal
passing would make it a translation-quiver-level combinatorial target.

Run at repository root:

    uv run python experiments/op-invariance/mesh_pivot_reciprocity_sweep.py
"""
from __future__ import annotations

from collections import Counter, defaultdict
from datetime import datetime
from fractions import Fraction
import json
from pathlib import Path
import random
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib/python"))

OUT_JSON = ROOT / "data/op-invariance/mesh_pivot_reciprocity_sweep.json"
OUT_MD = ROOT / "results/op-invariance/mesh_pivot_reciprocity_sweep.md"
COMMAND = (
    "uv run python experiments/op-invariance/mesh_pivot_reciprocity_sweep.py"
)
CONVENTIONS = (
    "synthetic loop-free translation quivers by forward knitting "
    "(generator and axiom proxies copied from "
    "ladder_profile_translation_quivers.py); mesh matrix K has columns "
    "[y]+[tau y]-[middle] and [p]-[rad p]; H = K^{-1} when |det K| = 1; "
    "Q_num/S_num as in claim 93 with exact rational linear algebra, "
    "exhaustive over all subsets; real AR anchors via QPA over GF(2); "
    "reciprocity = equality of the two size generating functions"
)

SWEEP_SMALL = 400   # knitted specimens with cap 8
SWEEP_LARGE = 40    # knitted specimens with cap 11
SEED = 20260716


# ---- generator and axiom proxies (copied from the LP engine) -------------


def ladder_good(n, in_nbrs, tau, proj_mask, D_mask, cap=200):
    reach = {v: 1 << v for v in range(n)}
    for _ in range(cap):
        changed = False
        for v in range(n):
            acc = reach[v]
            for u in in_nbrs[v]:
                acc |= reach[u]
            if v in tau:
                acc |= reach[tau[v]]
            if acc != reach[v]:
                reach[v] = acc
                changed = True
        if not changed:
            break
    good = all((reach[v] & proj_mask) for v in range(n) if (D_mask >> v) & 1)
    return good, not changed or True


def reverse_tq(tq):
    n = tq["n"]
    arrows = [(t, s) for (s, t) in tq["arrows"]]
    tau_inv = {v: k for k, v in tq["tau"].items()}
    return {"n": n, "arrows": arrows, "tau": tau_inv}


def knit_random(rng, cap=12, p_new_proj=0.25, p_stop=0.35, max_mult=2):
    arrows = []
    tau = {}
    out_nbrs = defaultdict(list)
    active = []
    nv = 0

    def new_vertex():
        nonlocal nv
        v = nv
        nv += 1
        return v

    for _ in range(rng.randint(1, 3)):
        p = new_vertex()
        active.append(p)
    while nv < cap and active:
        if rng.random() < p_new_proj and nv < cap:
            p = new_vertex()
            k = rng.randint(0, min(2, len(active)))
            for u in rng.sample(active, k):
                m = rng.randint(1, max_mult)
                for _ in range(m):
                    arrows.append((u, p))
                    out_nbrs[u].append(p)
            active.append(p)
            continue
        x = rng.choice(active)
        if rng.random() < p_stop or not out_nbrs[x]:
            active.remove(x)
            continue
        z = new_vertex()
        tau[z] = x
        for y in out_nbrs[x]:
            arrows.append((y, z))
            out_nbrs[y].append(z)
        active.remove(x)
        active.append(z)
    return {"n": nv, "arrows": arrows, "tau": tau}


def axiom_check(tq):
    n = tq["n"]
    arrows = tq["arrows"]
    tau = tq["tau"]
    aset = set(arrows)
    ax = {}
    ax["A0"] = (len(arrows) == len(aset)) and all(s != t for (s, t) in arrows)
    in_nbrs = defaultdict(list)
    for (s, t) in arrows:
        in_nbrs[t].append(s)
    proj_mask = 0
    for v in range(n):
        if v not in tau:
            proj_mask |= 1 << v
    full = (1 << n) - 1
    good, term = ladder_good(n, in_nbrs, tau, proj_mask, full)
    ax["A1"] = bool(good and term)
    rtq = reverse_tq(tq)
    rin = defaultdict(list)
    for (s, t) in rtq["arrows"]:
        rin[t].append(s)
    rproj = 0
    for v in range(n):
        if v not in rtq["tau"]:
            rproj |= 1 << v
    good2, term2 = ladder_good(n, rin, rtq["tau"], rproj, full)
    ax["A1d"] = bool(good2 and term2)
    ax["A2"] = not any(
        (u, v) in aset and (v, w) in aset and (u, w) in aset
        for (u, v) in aset
        for w in range(n)
        if (v, w) in aset
    )
    two_cycles = [(u, v) for (u, v) in aset if (v, u) in aset and u < v]
    ax["A3"] = all(tau.get(u) == u or tau.get(v) == v for (u, v) in two_cycles)
    isproj = lambda x: x not in tau  # noqa: E731
    isinj = lambda x: x not in set(tau.values())  # noqa: E731
    ax["A4"] = all(
        not (isproj(u) and isproj(v)) and not (isinj(u) and isinj(v))
        for (u, v) in two_cycles
    )
    return ax


# ---- exact linear algebra (as in hom_matrix_pivot_criterion) -------------


def solve_exact(a, rhs):
    k = len(a)
    m = [
        [Fraction(v) for v in row] + list(rrow)
        for row, rrow in zip(a, rhs)
    ]
    det = Fraction(1)
    for col in range(k):
        piv = None
        for r in range(col, k):
            if m[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None, None
        if piv != col:
            m[col], m[piv] = m[piv], m[col]
            det = -det
        det *= m[col][col]
        inv = Fraction(1) / m[col][col]
        m[col] = [v * inv for v in m[col]]
        for r in range(k):
            if r != col and m[r][col] != 0:
                f = m[r][col]
                m[r] = [v - f * w for v, w in zip(m[r], m[col])]
    x = [row[k:] for row in m]
    return det, x


def numerical_polys(h, n):
    q_poly = Counter()
    s_poly = Counter()
    for mask in range(1 << n):
        e = [i for i in range(n) if (mask >> i) & 1]
        c = [i for i in range(n) if not (mask >> i) & 1]
        if not e:
            q_poly[0] += 1
            s_poly[0] += 1
            continue
        a = [[h[i][j] for j in e] for i in e]
        b = [[Fraction(h[i][j]) for j in c] for i in e]
        det, u = solve_exact(a, b)
        if det is None or abs(det) != 1:
            continue
        at = [[a[j][i] for j in range(len(e))] for i in range(len(e))]
        ctt = [
            [Fraction(h[r][i]) for r in c] for i in e
        ]
        _, vt = solve_exact(at, ctt)
        ca_inv = [[vt[i][r] for i in range(len(e))] for r in range(len(c))]
        schur_ok = True
        for r, zr in enumerate(c):
            for s_i, zs in enumerate(c):
                val = Fraction(h[zr][zs]) - sum(
                    ca_inv[r][i] * b[i][s_i] for i in range(len(e))
                )
                if val < 0:
                    schur_ok = False
                    break
            if not schur_ok:
                break
        if not schur_ok:
            continue
        if all(u[i][j] >= 0 for i in range(len(e)) for j in range(len(c))):
            q_poly[len(e)] += 1
        if all(
            ca_inv[r][i] >= 0
            for r in range(len(c))
            for i in range(len(e))
        ):
            s_poly[len(e)] += 1
    return dict(q_poly), dict(s_poly)


# ---- mesh matrix ----------------------------------------------------------


def mesh_matrix(tq):
    n = tq["n"]
    k = [[0] * n for _ in range(n)]
    mult = Counter(tq["arrows"])
    for y in range(n):
        k[y][y] += 1
        if y in tq["tau"]:
            k[tq["tau"][y]][y] += 1
        for (s, t), m in mult.items():
            if t == y:
                k[s][y] -= m
    return k


def invert_unimodular(k):
    n = len(k)
    rhs = [[Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
    det, inv = solve_exact(k, rhs)
    if det is None or abs(det) != 1:
        return None
    h = [[inv[i][j] for j in range(n)] for i in range(n)]
    for row in h:
        for v in row:
            if v.denominator != 1:
                raise AssertionError("unimodular inverse not integral")
    return [[int(v) for v in row] for row in h]


def real_ar_tq(cfg):
    from subcat.qpa_closure import gap_program_cfg, parse_gap
    from subcat.qpa_pipeline_lib import run_gap_program

    st, out = run_gap_program(gap_program_cfg(cfg, want_ar=True), 580)
    assert st == "ok" and "CAPPED" not in out, out[-200:]
    dvs, isproj, tau_dv, mid, radp, _ = parse_gap(out)
    n = len(dvs)
    by_dv = {dv: m for m, dv in dvs.items()}
    arrows = []
    for z, dv in mid:
        arrows.append((by_dv[dv], z))
    for p, dv in radp:
        arrows.append((by_dv[dv], p))
    tau = {m: by_dv[dv] for m, dv in tau_dv.items()}
    return {"n": n, "arrows": arrows, "tau": tau}


ANCHORS = {
    "A3_fork": {
        "vertices": ["1", "2", "3"],
        "arrows": [("a", "1", "2"), ("b", "3", "2")],
        "mono": [],
        "bi": [],
    },
    "comm_square": {
        "vertices": ["1", "2", "3", "4"],
        "arrows": [
            ("a", "1", "2"),
            ("b", "1", "3"),
            ("c", "2", "4"),
            ("d", "3", "4"),
        ],
        "mono": [],
        "bi": [(["a", "c"], ["b", "d"])],
    },
    "A3_rad2": {
        "vertices": ["1", "2", "3"],
        "arrows": [("a", "1", "2"), ("b", "2", "3")],
        "mono": [["a", "b"]],
        "bi": [],
    },
}


def analyze_tq(tq):
    n = tq["n"]
    k = mesh_matrix(tq)
    h = invert_unimodular(k)
    if h is None:
        return {"n": n, "status": "K-not-unimodular"}
    homlike = all(
        h[i][j] >= 0 for i in range(n) for j in range(n)
    ) and all(h[i][i] >= 1 for i in range(n))
    qp, sp = numerical_polys(h, n)
    ax = axiom_check(tq)
    return {
        "n": n,
        "status": "ok",
        "axioms": ax,
        "hom_like": homlike,
        "q_poly": {str(kk): v for kk, v in sorted(qp.items())},
        "s_poly": {str(kk): v for kk, v in sorted(sp.items())},
        "reciprocity": qp == sp,
    }


def main() -> None:
    rng = random.Random(SEED)
    seen = set()
    specimens = []
    while len(specimens) < SWEEP_SMALL:
        tq = knit_random(rng, cap=8, max_mult=1)
        if tq["n"] < 3:
            continue
        sig = (tq["n"], tuple(sorted(tq["arrows"])), tuple(sorted(tq["tau"].items())))
        if sig in seen:
            continue
        seen.add(sig)
        specimens.append(("small", tq))
    while len(specimens) < SWEEP_SMALL + SWEEP_LARGE:
        tq = knit_random(rng, cap=11, max_mult=1)
        if tq["n"] < 9:
            continue
        sig = (tq["n"], tuple(sorted(tq["arrows"])), tuple(sorted(tq["tau"].items())))
        if sig in seen:
            continue
        seen.add(sig)
        specimens.append(("large", tq))

    strata = Counter()
    failures = []
    non_unimodular = 0
    for tag, tq in specimens:
        r = analyze_tq(tq)
        if r["status"] != "ok":
            non_unimodular += 1
            continue
        key = (
            all(r["axioms"].values()),
            r["hom_like"],
            r["reciprocity"],
        )
        strata[key] += 1
        if not r["reciprocity"] and len(failures) < 25:
            failures.append(
                {
                    "tq": {
                        "n": tq["n"],
                        "arrows": tq["arrows"],
                        "tau": {str(a): b for a, b in tq["tau"].items()},
                    },
                    **r,
                }
            )

    anchors = {}
    for name, cfg in ANCHORS.items():
        tq = real_ar_tq(cfg)
        anchors[name] = analyze_tq(tq)

    stamp = datetime.now().astimezone().isoformat(timespec="seconds")
    payload = {
        "script": (
            "experiments/op-invariance/mesh_pivot_reciprocity_sweep.py"
        ),
        "command": COMMAND,
        "conventions": CONVENTIONS,
        "date": stamp,
        "seed": SEED,
        "counts": {
            "specimens": len(specimens),
            "non_unimodular": non_unimodular,
            "strata (all-axioms, hom-like, reciprocity)": {
                str(k): v for k, v in sorted(strata.items())
            },
        },
        "failures": failures,
        "anchors": anchors,
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=1, sort_keys=True))
    lines = [
        "# Mesh principal-pivot reciprocity sweep",
        "",
        f"Script: `{payload['script']}`",
        f"Command: `{COMMAND}`",
        f"Date: {stamp}",
        f"Conventions: {CONVENTIONS}",
        "",
        f"Specimens: {len(specimens)} knitted (+{len(anchors)} real "
        f"anchors); K-not-unimodular skipped: {non_unimodular}",
        "",
        "| all axioms | Hom-like H | reciprocity | count |",
        "|---|---|---|---:|",
    ]
    for (axall, hl, rec), v in sorted(strata.items()):
        lines.append(f"| {axall} | {hl} | {rec} | {v} |")
    lines.append("")
    for name, r in anchors.items():
        lines.append(
            f"- anchor {name}: reciprocity={r.get('reciprocity')} "
            f"hom_like={r.get('hom_like')}"
        )
    lines.append("")
    lines.append(f"Recorded failures: {len(failures)} (full data in JSON)")
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(lines) + "\n")
    print(
        f"strata={dict(strata)} non_unimodular={non_unimodular} "
        f"failures={len(failures)}"
    )
    for name, r in anchors.items():
        print(f"anchor {name}: reciprocity={r.get('reciprocity')}")
    print(f"wrote {OUT_JSON.relative_to(ROOT)} and {OUT_MD.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
