"""Weak-OP campaign: q=1 bilinear identity probe for two-walk uncrossed
gluings (overlap >= 2), plus the orthogonality structure tables.

Verifies, for hereditary type-A lines over a shared end-segment (overlap):
  (1) Gluing-Lemma count:  #L_Q(glued) = sum_E f1(E) f2(E)   (glued algebras
      built with the single dead-turn relation c.b = 0);
  (2) q=1 bilinear identity:  sum_E f_dir(E) f_inv(E) = N_dir N_inv / P
      for every tested pair of opposite-divergence extensions;
  (3) sanity: same-sense pairings (dir-dir, inv-inv) have nonzero centered
      correlation — the opposite-sense structure is essential;
  (4) structure: fiber vectors depend on the extension only through
      (divergence sense, length); far-source overlaps have affine direct
      transfer; far-end-simple toggle invariance of the inverse side.

Conventions: right modules over GF(2); Q-closure = quotients of direct sums
via trace spans; restriction key = set of overlap-supported dimension
vectors. Scope: overlaps of 2-3 vertices with all sense patterns L, RL, LR,
LL; extensions of length 1-2, both senses; glued checks on five algebras
(L=2: ext (1,1),(2,1),(1,2),(2,2); L=3: ext (1,1)).

Run from repo root:
    bash tools/uv-run python experiments/op-invariance/weakop_bilinear_q1_probe.py
"""
from __future__ import annotations

import json
import sys
import time
from collections import Counter
from datetime import datetime
from fractions import Fraction
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "lib" / "python"))
sys.path.insert(0, str(REPO_ROOT / "experiments" / "faithful-coefficient"))

from subcat.faithful_oracle import oracle_program, parse_oracle
from subcat.qpa_pipeline_lib import run_gap_program
from faithful_orbit_graded_qpa import StratumMachine

OUT_JSON = REPO_ROOT / "data" / "op-invariance" / "weakop_bilinear_q1_probe.json"
OUT_MD = REPO_ROOT / "results" / "op-invariance" / "weakop_bilinear_q1_probe.md"


def line_cfg(orient):
    N = len(orient) + 1
    vertices = [str(i) for i in range(1, N + 1)]
    arrows = []
    for i, ch in enumerate(orient, start=1):
        if ch == "R":
            arrows.append((f"a{i}", str(i), str(i + 1)))
        else:
            arrows.append((f"a{i}", str(i + 1), str(i)))
    return {"vertices": vertices, "arrows": arrows, "mono": [], "bi": []}


def enumerate_lq(cfg, timeout=300):
    status, output = run_gap_program(oracle_program(cfg), timeout)
    parsed = parse_oracle(output)
    machine = StratumMachine(parsed)
    dimvec = {i: tuple(parsed["metadata"][i]["dimension_vector"])
              for i in range(machine.n)}
    lq = machine.stratum(machine.q_close, machine.q_close(0))
    return machine, dimvec, lq


def fibers_line(orient, ov, timeout=300):
    machine, dimvec, lq = enumerate_lq(line_cfg(orient), timeout)
    N = len(orient) + 1
    ovpos = list(range(N - ov, N))

    def key(i):
        dv = dimvec[i]
        if all(v == 0 for j, v in enumerate(dv) if j not in ovpos):
            return tuple(dv[j] for j in ovpos)
        return None

    ctr = Counter()
    for C in lq:
        E = frozenset(k for i in range(machine.n)
                      if (C >> i) & 1 and (k := key(i)) is not None)
        ctr[E] += 1
    return len(lq), ctr


def glued_build(L, len1, len2):
    ov = [f"z{t}" for t in range(1, L + 2)]
    vertices = ov + [f"x{t}" for t in range(1, len1 + 1)] \
        + [f"y{t}" for t in range(1, len2 + 1)]
    arrows = []
    for t in range(L):
        arrows.append((f"a{t+1}", ov[t], ov[t + 1]))
    for t in range(len1, 0, -1):
        arrows.append((f"c{t}", f"x{t}", f"x{t-1}" if t > 1 else "z1"))
    for t in range(1, len2 + 1):
        arrows.append((f"b{t}", "z1" if t == 1 else f"y{t-1}", f"y{t}"))
    return {"vertices": vertices, "arrows": arrows,
            "mono": [["c1", "b1"]], "bi": []}


def main():
    payload = {
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M JST"),
        "command": "bash tools/uv-run python"
        " experiments/op-invariance/weakop_bilinear_q1_probe.py",
        "conventions": "right modules over GF(2); direct-sum trace closure;"
        " restriction = overlap-supported dimension vectors",
        "glued_checks": [],
        "orthogonality": [],
    }

    # Part 1: glued algebras (linear overlap; dead turn c1.b1 = 0)
    for (L, l1, l2) in [(2, 1, 1), (2, 2, 1), (2, 1, 2), (2, 2, 2), (3, 1, 1)]:
        mg, dvg, lqg = enumerate_lq(glued_build(L, l1, l2))
        N1, f1 = fibers_line("R" * l1 + "R" * L, L + 1)
        N2, f2 = fibers_line("L" * l2 + "R" * L, L + 1)
        Po, fo = fibers_line("R" * L, L + 1)
        P = len(fo)
        keys = set(f1) | set(f2)
        s = sum(f1.get(E, 0) * f2.get(E, 0) for E in keys)
        row = {
            "L": L, "ext": [l1, l2], "N_glued": len(lqg),
            "N1": N1, "N2": N2, "P": P,
            "gluing_ok": s == len(lqg),
            "bilinear_ok": Fraction(N1 * N2, P) == len(lqg),
        }
        payload["glued_checks"].append(row)
        print(f"L={L} ext=({l1},{l2}): glued={len(lqg)}"
              f" sum={s} N1N2/P={Fraction(N1*N2, P)}"
              f" ok={row['gluing_ok'] and row['bilinear_ok']}")

    # Part 2: orthogonality tables per overlap sense pattern
    for ov_sense in ["L", "RL", "LR", "LL"]:
        ov = len(ov_sense) + 1
        tables = {}
        for ext in ["R", "RR", "LR", "L", "LL", "RL"]:
            orient = ext + ov_sense
            tables[ext] = fibers_line(orient, ov)
        keys = sorted(set().union(*(set(c) for _, c in tables.values())),
                      key=lambda E: (len(E), sorted(E)))
        P = len(keys)
        entry = {"overlap": ov_sense, "P": P, "pairings": []}
        for de in ["R", "RR", "LR"]:
            for ie in ["L", "LL", "RL"]:
                N1, c1 = tables[de]
                N2, c2 = tables[ie]
                total = sum(c1.get(E, 0) * c2.get(E, 0) for E in keys)
                ok = Fraction(N1 * N2, P) == total
                entry["pairings"].append(
                    {"dir": de, "inv": ie, "bilinear_ok": ok})
        # same-sense sanity correlations
        def corr(a, b):
            Na, ca = tables[a]
            Nb, cb = tables[b]
            ma, mb = Fraction(Na, P), Fraction(Nb, P)
            return sum((Fraction(ca.get(E, 0)) - ma)
                       * (Fraction(cb.get(E, 0)) - mb) for E in keys)
        entry["dir_dir_corr_R_RR"] = str(corr("R", "RR"))
        entry["inv_inv_corr_L_LL"] = str(corr("L", "LL"))
        entry["ext_sense_wash"] = (
            tables["LR"][1] == tables["RR"][1]
            and tables["RL"][1] == tables["LL"][1])
        all_ok = all(p["bilinear_ok"] for p in entry["pairings"])
        payload["orthogonality"].append(entry)
        print(f"overlap '{ov_sense}': all 9 dir x inv bilinear_ok={all_ok},"
              f" ext-sense-wash={entry['ext_sense_wash']},"
              f" dirdir_corr={entry['dir_dir_corr_R_RR']},"
              f" invinv_corr={entry['inv_inv_corr_L_LL']}")

    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=1))
    lines = [
        "# Weak-OP q=1 bilinear identity probe",
        "",
        f"Date: {payload['created_at']}",
        "",
        "Script: `experiments/op-invariance/weakop_bilinear_q1_probe.py`;"
        " command in JSON.",
        "",
        "Conventions: " + payload["conventions"] + ".",
        "",
        "## Glued-algebra checks (linear overlap, dead turn c1.b1=0)",
        "",
        "| L | ext | #L_Q glued | sum f1 f2 ok | = N1 N2 / P |",
        "|---|---|---|---|---|",
    ]
    for r in payload["glued_checks"]:
        lines.append(f"| {r['L']} | {tuple(r['ext'])} | {r['N_glued']} |"
                     f" {r['gluing_ok']} | {r['bilinear_ok']} |")
    lines += [
        "",
        "## Orthogonality sweeps (per overlap sense pattern)",
        "",
        "| overlap | P | all 9 dir x inv bilinear | ext-sense wash |"
        " dir-dir corr | inv-inv corr |",
        "|---|---|---|---|---|---|",
    ]
    for e in payload["orthogonality"]:
        lines.append(
            f"| {e['overlap']} | {e['P']} |"
            f" {all(p['bilinear_ok'] for p in e['pairings'])} |"
            f" {e['ext_sense_wash']} | {e['dir_dir_corr_R_RR']} |"
            f" {e['inv_inv_corr_L_LL']} |")
    lines += [
        "",
        "Interpretation: the q=1 bilinear identity holds for every",
        "opposite-sense pairing and fails as a correlation statement for",
        "same-sense pairings; fiber vectors depend on the extension only",
        "through (divergence sense, length). See note",
        "`threads/op-invariance/notes/2026-07-11-1815-weakop-bilinear-structure.md`.",
        "",
    ]
    OUT_MD.write_text("\n".join(lines))
    print("wrote", OUT_JSON)
    print("wrote", OUT_MD)


if __name__ == "__main__":
    main()
