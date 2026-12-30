"""E-orthogonality battery on the QPA control algebras (functor level).

For each control algebra (FL1 case library, GF(2) QPA oracle):
  - H = Hom matrix from oracle hom bases;
  - gates G0/G1/G2 per subset E (exact rational arithmetic);
  - quotient-closure ground truth: E closed iff no W outside E with
    t_E(W) = W (trace = row space of all hom images E -> W);
  - E-orthogonality at every (E, W), W outside E, for every
    G0+G1-passing E: dim Omega F_W = sum_X m_X dim F_X - dim F_W,
    m_X = dim top_X F_W = [X,W] - dim(sum_Y Hom(Y,W) o rad(X,Y)).

Criterion-exactness (gates vs closed) is recorded as well.
Scope: GF(2) hom data; subsets fully enumerated for N <= MAXFULL,
otherwise sampled (all subsets of size <= 2 plus SAMPLE random ones).
"""
from __future__ import annotations

import itertools
import json
import os
import random
import subprocess
import sys
from fractions import Fraction

ROOT = "<local-path>"
sys.path.insert(0, os.path.join(ROOT, "lib", "python"))

from subcat.faithful_oracle import FL1_CASES, oracle_program, parse_oracle
from subcat.auslander_category import (AuslanderCategory, rref, mat_mul)

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(ROOT, "data", "op-invariance", "qpa-oracle-cache")
os.makedirs(CACHE, exist_ok=True)

MAXFULL = 16
SAMPLE = 60000

CASES = [
    "A3_zigzag", "lollipop_r3", "loop_two_exits", "star_tail",
    "comm_square", "bowtie", "string_cycle_beta_delta", "Auslander_kx3",
    "crossing", "nak_A4_rad2", "sb_cycle_pendant", "D4_hereditary",
    "A4_zigzag", "res7_k2",
]


def run_oracle(name):
    path = os.path.join(CACHE, name + ".out")
    if os.path.exists(path):
        with open(path) as fh:
            return fh.read()
    prog = oracle_program(FL1_CASES[name])
    import tempfile
    with tempfile.NamedTemporaryFile("w", suffix=".g", delete=False) as fh:
        fh.write(prog)
        tmp = fh.name
    out = subprocess.run(
        ["gap", "-q", tmp], capture_output=True,
        text=True, timeout=3600, cwd=ROOT).stdout
    os.unlink(tmp)
    with open(path, "w") as fh:
        fh.write(out)
    return out


def det_bareiss_int(M):
    n = len(M)
    if n == 0:
        return 1
    sign = 1
    prev = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            piv = next((i for i in range(k + 1, n) if M[i][k] != 0), None)
            if piv is None:
                return 0
            M[k], M[piv] = M[piv], M[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
            M[i][k] = 0
        prev = M[k][k]
    return sign * M[n - 1][n - 1]


def solve_frac(A, B):
    n = len(A)
    m = len(B)
    aug = [[Fraction(A[i][j]) for j in range(n)] +
           [Fraction(B[c][i]) for c in range(m)] for i in range(n)]
    for c in range(n):
        piv = next(i for i in range(c, n) if aug[i][c] != 0)
        aug[c], aug[piv] = aug[piv], aug[c]
        pv = aug[c][c]
        aug[c] = [x / pv for x in aug[c]]
        for i in range(n):
            if i != c and aug[i][c] != 0:
                f = aug[i][c]
                aug[i] = [x - f * y for x, y in zip(aug[i], aug[c])]
    return [[aug[i][n + c] for i in range(n)] for c in range(m)]


def run_case(name, rng):
    out = run_oracle(name)
    parsed = parse_oracle(out)
    cat = AuslanderCategory(parsed)
    N = cat.n
    dims = cat.dims
    H = [[len(cat.hom_basis(x, y)) for y in range(N)] for x in range(N)]
    images = parsed["images"]  # (x,y) -> stacked rows (ints 0/1 lists)

    def trace_rank(E, w):
        rows = []
        for x in E:
            for r in images.get((x, w), []):
                v = sum((r[j] & 1) << j for j in range(dims[w]))
                if v:
                    rows.append(v)
        return len(rref(rows))

    # per-pair flattened hom bases for span tests
    flat = {}
    for x in range(N):
        for y in range(N):
            hb = cat.hom_basis(x, y)
            flat[(x, y)] = [cat.flatten(m, dims[y]) for m in hb]

    def top_mult(E, x, w):
        hb = cat.hom_basis(x, w)
        if not hb:
            return 0
        radf = []
        for y in E:
            gs = cat.hom_basis(y, w)
            if not gs:
                continue
            fs = cat.rad_end(x) if y == x else cat.hom_basis(x, y)
            for f in fs:
                for g in gs:
                    comp = mat_mul(f, g, dims[w])
                    v = cat.flatten(comp, dims[w])
                    if v:
                        radf.append(v)
        return len(hb) - len(rref(radf))

    res = {"name": name, "N": N, "counts": {"subsets": 0, "G0": 0,
           "G0G1": 0, "G0G1G2": 0, "closed": 0},
           "criterion_mismatches": [], "eorth": {"instances": 0,
           "failures": []},
           "g2fail_tested": 0, "g2fail_eorth_fail": 0,
           "sampled": N > MAXFULL}

    def subsets():
        if N <= MAXFULL:
            for size in range(1, N + 1):
                for E in itertools.combinations(range(N), size):
                    yield E
        else:
            for size in range(1, 3):
                for E in itertools.combinations(range(N), size):
                    yield E
            seen = set()
            for _ in range(SAMPLE):
                mask = rng.getrandbits(N)
                if mask == 0 or mask in seen:
                    continue
                seen.add(mask)
                yield tuple(i for i in range(N) if mask >> i & 1)

    for E in subsets():
        Eset = set(E)
        F = [i for i in range(N) if i not in Eset]
        res["counts"]["subsets"] += 1
        closed = True
        for w in F:
            if trace_rank(E, w) == dims[w]:
                closed = False
                break
        if closed:
            res["counts"]["closed"] += 1
        if not F:
            continue
        size = len(E)
        HEE = [[H[i][j] for j in E] for i in E]
        det = det_bareiss_int([row[:] for row in HEE])
        if det not in (1, -1):
            if closed:
                res["criterion_mismatches"].append(
                    {"E": list(E), "why": "closed but det", "det": det})
            continue
        res["counts"]["G0"] += 1
        U = solve_frac(HEE, [[H[i][w] for i in E] for w in F])
        if not all(all(x >= 0 for x in u) for u in U):
            if closed:
                res["criterion_mismatches"].append(
                    {"E": list(E), "why": "closed but G1 fails"})
            continue
        res["counts"]["G0G1"] += 1
        uw = {w: [int(x) for x in U[k]] for k, w in enumerate(F)}
        g2 = True
        for v in F:
            for w in F:
                if H[v][w] - sum(uw[w][k] * H[v][E[k]]
                                 for k in range(size)) < 0:
                    g2 = False
                    break
            if not g2:
                break
        if g2:
            res["counts"]["G0G1G2"] += 1
        if g2 != closed:
            res["criterion_mismatches"].append(
                {"E": list(E), "why": "gates pass but not closed"
                 if g2 else "closed but G2 fails"})
        # E-orthogonality over the G0+G1 population
        dimF = {}
        for w in F:
            res["eorth"]["instances"] += 1
            m = {x: top_mult(E, x, w) for x in E}
            dPF = sum(m[x] * sum(H[y][x] for y in E) for x in E)
            dF = sum(H[y][w] for y in E)
            omega = dPF - dF
            if omega < 0:
                raise AssertionError(f"negative omega {name} {E} {w}")
            eorth_ok = omega == 0
            if closed and not eorth_ok:
                raise AssertionError(f"closed E fails eorth {name} {E} {w}")
            if not eorth_ok:
                res["eorth"]["failures"].append(
                    {"E": list(E), "W": w, "omega": omega, "g2": g2,
                     "closed": closed})
            if not g2:
                res["g2fail_tested"] += 1
                if not eorth_ok:
                    res["g2fail_eorth_fail"] += 1
    return res


def main():
    rng = random.Random(20260716)
    only = sys.argv[1] if len(sys.argv) > 1 else None
    out = []
    for name in CASES:
        if only and name != only:
            continue
        print("==", name, flush=True)
        try:
            r = run_case(name, rng)
        except Exception as exc:  # noqa: BLE001
            print("   ERROR", exc)
            out.append({"name": name, "error": str(exc)})
            continue
        out.append(r)
        c = r["counts"]
        print(f"   N={r['N']} subsets={c['subsets']} G0={c['G0']} "
              f"G0G1={c['G0G1']} G0G1G2={c['G0G1G2']} closed={c['closed']}"
              f"{' (sampled)' if r['sampled'] else ''}")
        print(f"   mismatches={len(r['criterion_mismatches'])} "
              f"eorth: {r['eorth']['instances']} inst "
              f"{len(r['eorth']['failures'])} fail; "
              f"g2fail-stratum {r['g2fail_tested']}/"
              f"{r['g2fail_eorth_fail']} fail")
        if r["criterion_mismatches"]:
            for msm in r["criterion_mismatches"][:4]:
                print("     MISMATCH", msm)
        if r["eorth"]["failures"]:
            for f in r["eorth"]["failures"][:4]:
                print("     EORTH-FAIL", f)
        sys.stdout.flush()
    with open(os.path.join(ROOT, "data", "op-invariance", "eorth_qpa_battery.json"), "w") as fh:
        json.dump(out, fh, indent=1)
    print("done")


if __name__ == "__main__":
    main()
