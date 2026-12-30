"""Verification chain for Theorem T-I3 (closed formula for |L_I(Lambda(2,k))|).

Three layers, each checked against the previous:
  (1) honest engine counts (subcat.repcensus, certified arc modules) for
      k <= 8 — the ground truth 13, 28, 53, 88, 137, 200, 281;
  (2) the arc/two-column model (C <-> (J_0, J_1) with icl membership =
      same-top-longer AND same-socle-parity-longer), k <= 9;
  (3) the 4-tuple reduction (column-parity maxima with gap conditions),
      k <= 25, and the exact quasi-cubic
        k^3/3 + 3k^2/2 + 5k/3 + 1   (k even),   ... + 1/2   (k odd).

Statement and proof: threads/enumeration/notes/
2026-07-13-0320-claude-ri-corank1-and-lambda2k-theorems.md.

Run from repo root:

    uv run python experiments/enumeration/lambda2k_li_formula.py

Writes data/enumeration/lambda2k_li_formula_v1.json and
results/enumeration/lambda2k_li_formula_v1.md.
"""

import json
from fractions import Fraction
from itertools import product
from pathlib import Path

from subcat.repcensus import cyclic_nakayama_general

REPO = Path(__file__).resolve().parents[2]

CONVENTIONS = (
    "Lambda(2,k) = cyclic Nakayama, 2 vertices, Loewy length k; arcs "
    "M(a,j), socle a+j-1 mod 2; GF(2) engine ground truth."
)


def model_count(k):
    cnt = 0
    for J1m, J2m in product(range(1 << k), repeat=2):
        J = [{j for j in range(1, k + 1) if (Jm >> (j - 1)) & 1}
             for Jm in (J1m, J2m)]
        ok = True
        for a in (0, 1):
            if not ok:
                break
            for j in range(1, k + 1):
                if j in J[a]:
                    continue
                gen = any(j2 >= j for j2 in J[a])
                cog = any(j2 >= j and (a2 + j2) % 2 == (a + j) % 2
                          for a2 in (0, 1) for j2 in J[a2])
                if gen and cog:
                    ok = False
                    break
        if ok:
            cnt += 1
    return cnt


def tuple_count(k):
    evens = [0] + list(range(2, k + 1, 2))
    odds = [0] + list(range(1, k + 1, 2))

    def nxt(m, parity):
        return (2 if parity == 0 else 1) if m == 0 else m + 2

    cnt = 0
    for u in evens:
        for v in odds:
            for x in odds:
                for y in evens:
                    m0, m1 = max(u, v), max(x, y)
                    M0, M1 = max(u, x), max(v, y)
                    if min(m0, M0) >= nxt(u, 0):
                        continue
                    if min(m0, M1) >= nxt(v, 1):
                        continue
                    if min(m1, M0) >= nxt(x, 1):
                        continue
                    if min(m1, M1) >= nxt(y, 0):
                        continue
                    cnt += 1
    return cnt


def formula(k):
    base = Fraction(2 * k ** 3 + 9 * k ** 2 + 10 * k, 6)
    return int(base + (1 if k % 2 == 0 else Fraction(1, 2)))


def main():
    print(CONVENTIONS)
    engine = {}
    for k in range(2, 9):
        A = cyclic_nakayama_general(f"c2_{k}", 2, k)
        _, _, LI = A.scan()
        engine[k] = len(LI)
        print(f"engine k={k}: {len(LI)}")
    layers_ok = True
    rows = []
    for k in range(2, 26):
        t = tuple_count(k)
        f = formula(k)
        m = model_count(k) if k <= 9 else None
        e = engine.get(k)
        ok = (t == f) and (m is None or m == t) and (e is None or e == t)
        layers_ok &= ok
        rows.append({"k": k, "engine": e, "model": m, "tuples": t,
                     "formula": f, "ok": ok})
        print(f"k={k}: engine={e} model={m} tuples={t} formula={f} ok={ok}")
    out = {"name": "lambda2k_li_formula_v1", "date": "2026-07-13",
           "command": "uv run python experiments/enumeration/lambda2k_li_formula.py",
           "conventions": CONVENTIONS, "rows": rows, "all_pass": layers_ok}
    (REPO / "data/enumeration").mkdir(parents=True, exist_ok=True)
    (REPO / "results/enumeration").mkdir(parents=True, exist_ok=True)
    (REPO / "data/enumeration/lambda2k_li_formula_v1.json").write_text(
        json.dumps(out, indent=1))
    lines = ["# Lambda(2,k) |L_I| formula verification v1", "",
             f"- Command: `{out['command']}`",
             f"- Conventions: {CONVENTIONS}",
             "- Layers: engine (k<=8) = model (k<=9) = 4-tuples (k<=25) "
             "= quasi-cubic formula.", "",
             "| k | engine | model | tuples | formula |", "|---|---|---|---|---|"]
    for r in rows:
        lines.append(f"| {r['k']} | {r['engine']} | {r['model']} "
                     f"| {r['tuples']} | {r['formula']} |")
    lines += ["", f"All layers agree: **{layers_ok}**"]
    (REPO / "results/enumeration/lambda2k_li_formula_v1.md").write_text(
        "\n".join(lines) + "\n")
    print(f"all_pass = {layers_ok}")


if __name__ == "__main__":
    main()
