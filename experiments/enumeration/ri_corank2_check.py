"""Verification of the corank-2 characterization for R_I (Theorem T-I2).

For each stored census algebra, enumerate all corank-2 image-closed
supports ind ∖ {X, Y}, split off the C(|P u I|, 2) base pairs, and for
every SPECIAL pair check the trace-lemma predictions
(notes 2026-07-13-0340/0405/0430):

  - exactly one member Z lies in P u I (Type C empty);
  - if the outside member X fails Gen: there is an irreducible map
    Z -> X (Z in the AR middle E_X), Z is itself Gen-blocked, and
    Z is projective or the pair is a mutual 2-cycle;
  - dually on the Cogen side.

Irreducibility in the thin world: Hom spaces are <= 1-dimensional, so
f: Z -> X is irreducible iff Hom(Z,X) != 0 and no W distinct from Z, X
has nonzero composable homs Z -> W -> X (support intersection test).
For the (non-thin) cyclic Nakayama cases only the Type-C emptiness and
failure-side bookkeeping are checked (no thin irreducibility test).

Run from repo root:

    uv run python experiments/enumeration/ri_corank2_check.py

Writes data/enumeration/ri_corank2_check_v1.json and
results/enumeration/ri_corank2_check_v1.md.
"""

import json
from itertools import combinations
from pathlib import Path

from subcat.repcensus import cyclic_nakayama_general, d4
from subcat.thinreps import ThinAlgebra, line_algebra

REPO = Path(__file__).resolve().parents[2]

CONVENTIONS = (
    "GF(2); special pair = corank-2 image-closed support not inside "
    "P u I; irr via 1-dim hom support test (thin cases)."
)

THIN = [("A3_lin", "RR", None), ("A3_fork", "RL", None),
        ("A4_lin", "RRR", None), ("A4_flip", "RRL", None),
        ("A4_alt", "RLR", None), ("A5_lin", "RRRR", None),
        ("A5_LLLR", "LLLR", None), ("A5_LLRL", "LLRL", None),
        ("A5_LLRR", "LLRR", None), ("A5_LRRL", "LRRL", None),
        ("A5_alt", "RLRL", None),
        ("lin32", "RR", 2), ("lin42", "RRR", 2), ("lin43", "RRR", 3),
        ("lin52", "RRRR", 2), ("lin53", "RRRR", 3), ("lin54", "RRRR", 4)]
CYCLIC = [(2, 2), (2, 3), (2, 4), (3, 3), (3, 4)]


def thin_case(name, word, mr):
    A = ThinAlgebra(line_algebra(name, word, max_run=mr))
    n = A.n
    hom = [[bool(A.trS[y][x]) for x in range(n)] for y in range(n)]

    def irr(z, x):
        if z == x or not hom[z][x]:
            return False
        return not any(hom[z][w] and hom[w][x] and (A.nzS[z][w] & A.nzS[w][x])
                       for w in range(n) if w not in (z, x))

    proj, inj = set(), set()
    for x in range(n):
        rest = [y for y in range(n) if y != x]
        tm, nz = 0, 0
        for y in rest:
            tm |= A.trS[y][x]
            nz |= A.nzS[x][y]
        if tm != A.supp[x]:
            proj.add(x)
        if A.supp[x] & ~nz:
            inj.add(x)
    PI = proj | inj

    def fails(w, removed):
        rest = [z for z in range(n) if z not in removed]
        tm, nz = 0, 0
        for z in rest:
            tm |= A.trS[z][w]
            nz |= A.nzS[w][z]
        return tm != A.supp[w], bool(A.supp[w] & ~nz)

    nsp, ok = 0, True
    for x, y in combinations(range(n), 2):
        gx, cx = fails(x, (x, y))
        gy, cy = fails(y, (x, y))
        if not ((gx or cx) and (gy or cy)):
            continue
        if x in PI and y in PI:
            continue
        nsp += 1
        if (x in PI) == (y in PI):
            ok = False  # Type C (or double-outside) found
            continue
        Z, X = (x, y) if x in PI else (y, x)
        gX, cX = fails(X, (x, y))
        if gX:
            gZ, _ = fails(Z, (x, y))
            ok &= irr(Z, X) and gZ and (Z in proj or irr(X, Z))
        if cX:
            _, cZ = fails(Z, (x, y))
            ok &= irr(X, Z) and cZ and (Z in inj or irr(Z, X))
    return {"case": name, "PI": len(PI), "special": nsp, "checks_pass": ok}


def cyclic_case(n, k):
    A = cyclic_nakayama_general(f"c{n}_{k}", n, k)
    N = A.n
    proj, inj = set(), set()
    for x in range(N):
        rest = [y for y in range(N) if y != x]
        if not A.in_gen(x, rest):
            proj.add(x)
        if not A.in_cogen(x, rest):
            inj.add(x)
    PI = proj | inj
    nsp, ok = 0, True
    for x, y in combinations(range(N), 2):
        rest = [z for z in range(N) if z not in (x, y)]
        fx = (not A.in_gen(x, rest)) or (not A.in_cogen(x, rest))
        fy = (not A.in_gen(y, rest)) or (not A.in_cogen(y, rest))
        if not (fx and fy):
            continue
        if x in PI and y in PI:
            continue
        nsp += 1
        if (x in PI) == (y in PI):
            ok = False
    return {"case": f"Lambda({n},{k})", "PI": len(PI), "special": nsp,
            "checks_pass": ok}


def main():
    print(CONVENTIONS)
    recs, allok = [], True
    for name, word, mr in THIN:
        r = thin_case(name, word, mr)
        allok &= r["checks_pass"]
        recs.append(r)
        print(f"{r['case']}: |PuI|={r['PI']} special={r['special']} "
              f"pass={r['checks_pass']}")
    for n, k in CYCLIC:
        r = cyclic_case(n, k)
        allok &= r["checks_pass"]
        recs.append(r)
        print(f"{r['case']}: |PuI|={r['PI']} special={r['special']} "
              f"pass={r['checks_pass']}")
    out = {"name": "ri_corank2_check_v1", "date": "2026-07-13",
           "command": "uv run python experiments/enumeration/ri_corank2_check.py",
           "conventions": CONVENTIONS, "records": recs, "all_pass": allok}
    (REPO / "data/enumeration").mkdir(parents=True, exist_ok=True)
    (REPO / "results/enumeration").mkdir(parents=True, exist_ok=True)
    (REPO / "data/enumeration/ri_corank2_check_v1.json").write_text(
        json.dumps(out, indent=1))
    lines = ["# R_I corank-2 characterization check v1", "",
             f"- Command: `{out['command']}`",
             f"- Conventions: {CONVENTIONS}", "",
             "| case | |P u I| | #special | checks |", "|---|---|---|---|"]
    for r in recs:
        lines.append(f"| {r['case']} | {r['PI']} | {r['special']} "
                     f"| {r['checks_pass']} |")
    lines += ["", f"All pass: **{allok}**"]
    (REPO / "results/enumeration/ri_corank2_check_v1.md").write_text(
        "\n".join(lines) + "\n")
    print(f"all_pass = {allok}")


if __name__ == "__main__":
    main()
