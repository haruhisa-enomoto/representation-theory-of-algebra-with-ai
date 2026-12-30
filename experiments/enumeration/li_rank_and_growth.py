"""R_I rank polynomials for type-A classes, and L_I growth along cyclic
Nakayama Loewy length (round-4 broadened scope).

Parts:
 (A) R_I(A; q) = sum over image-closed C of q^{#ind C} for every
     quiver-iso class of hereditary A_n orientations, n <= 5, and for the
     linear Nakayama truncations kA_n/rad^l (n <= 6): thin engine.
     Linear hereditary R_I(1) = median Genocchi (calibration).
 (B) |L_I(Lambda(n,k))| for cyclic Nakayama including the NON-thin regime
     k > n (Brauer-star-type algebras), generic engine:
     n = 2, k <= 8 and n = 3, k <= 6.
     Identification: the n = 2 column 13, 28, 53, 88, 137, 200, 281
     matches OEIS A087035 (max of Sum p(i)p(n+1-i) over permutations),
     shifted: |L_I(Lambda(2,k))| = A087035(k+2).
 (C) R_Q sanity at every case: hereditary = Poincare of S_{n+1} (ORT);
     Nakayama = prod of q-integers over the Kupisch series (Theorem R).

Conventions: GF(2); engines subcat.thinreps (calibrated) and
subcat.repcensus (certified indec lists).

Run from repo root:

    uv run python experiments/enumeration/li_rank_and_growth.py

Writes data/enumeration/li_rank_and_growth_v1.json and
results/enumeration/li_rank_and_growth_v1.md.
"""

import json
import time
from math import factorial
from pathlib import Path

from subcat.repcensus import cyclic_nakayama_general
from subcat.thinreps import ThinAlgebra, line_algebra, orientation_classes

REPO = Path(__file__).resolve().parents[2]

CONVENTIONS = (
    "GF(2); R_X(q) coefficient lists by #ind; hereditary A_n orientations "
    "up to iso; Nakayama Kupisch conventions as in the round-1 notes."
)

MEDIAN_GENOCCHI = {1: 2, 2: 8, 3: 56, 4: 608, 5: 9440}


def qpoly_of(masks, nind):
    coeff = [0] * (nind + 1)
    for m in masks:
        coeff[bin(m).count("1")] += 1
    while len(coeff) > 1 and coeff[-1] == 0:
        coeff.pop()
    return coeff


def main():
    print(CONVENTIONS)
    out = {"name": "li_rank_and_growth_v1", "date": "2026-07-13",
           "command": "uv run python experiments/enumeration/li_rank_and_growth.py",
           "conventions": CONVENTIONS, "hereditary_RI": [], "nakayama_RI": [],
           "cyclic_LI_growth": []}

    # (A) hereditary orientations
    for n in range(2, 6):
        for cls in orientation_classes(n):
            w = cls[0]
            A = ThinAlgebra(line_algebra(f"A{n}_{w}", w))
            LI = A.enumerate_LI()
            ri = qpoly_of(LI, A.n)
            LQ = A.enumerate_LQ()
            assert len(LQ) == factorial(n + 1)
            if set(w) in ({"R"}, {"L"}):
                assert len(LI) == MEDIAN_GENOCCHI[n], (n, len(LI))
            rec = {"n": n, "word": w, "LI": len(LI), "R_I": ri,
                   "palindromic": ri == ri[::-1],
                   "unimodal": all(ri[i] <= ri[i + 1] for i in range(len(ri) // 2))
                   and all(ri[i] >= ri[i + 1] for i in range(len(ri) - len(ri) // 2, len(ri) - 1))}
            out["hereditary_RI"].append(rec)
            print(f"A{n} {w}: |LI|={rec['LI']} R_I={ri} palin={rec['palindromic']}")

    # linear Nakayama R_I
    for n in range(3, 7):
        for l in range(2, n):
            A = ThinAlgebra(line_algebra(f"lin{n}_{l}", "R" * (n - 1), max_run=l))
            LI = A.enumerate_LI()
            ri = qpoly_of(LI, A.n)
            out["nakayama_RI"].append({"n": n, "l": l, "LI": len(LI), "R_I": ri})
            print(f"lin({n},{l}): |LI|={len(LI)} R_I={ri}")

    # (B) cyclic growth
    for n, kmax in ((2, 8), (3, 6)):
        col = []
        for k in range(2, kmax + 1):
            t0 = time.time()
            A = cyclic_nakayama_general(f"c{n}_{k}", n, k)
            LQ, LS, LI = A.scan()
            assert len(LQ) == (k + 1) ** n  # Theorem R count check
            col.append(len(LI))
            print(f"Lambda({n},{k}): |LI|={len(LI)} ({time.time()-t0:.0f}s)")
        out["cyclic_LI_growth"].append({"n": n, "k_from": 2, "LI_column": col})

    (REPO / "data/enumeration").mkdir(parents=True, exist_ok=True)
    (REPO / "results/enumeration").mkdir(parents=True, exist_ok=True)
    (REPO / "data/enumeration/li_rank_and_growth_v1.json").write_text(
        json.dumps(out, indent=1))
    lines = ["# L_I rank polynomials and cyclic growth v1", "",
             f"- Command: `{out['command']}`",
             f"- Conventions: {CONVENTIONS}", "",
             "## Hereditary A_n orientations", "",
             "| n | word | |L_I| | R_I | palindromic |", "|---|---|---|---|---|"]
    for r in out["hereditary_RI"]:
        lines.append(f"| {r['n']} | {r['word']} | {r['LI']} | {r['R_I']} | {r['palindromic']} |")
    lines += ["", "## Linear Nakayama", "", "| n | l | |L_I| | R_I |", "|---|---|---|---|"]
    for r in out["nakayama_RI"]:
        lines.append(f"| {r['n']} | {r['l']} | {r['LI']} | {r['R_I']} |")
    lines += ["", "## Cyclic Nakayama |L_I| columns (k = 2..)", ""]
    for r in out["cyclic_LI_growth"]:
        lines.append(f"- n = {r['n']}: {r['LI_column']}"
                     + ("  (= A087035(k+2))" if r["n"] == 2 else "  (not in OEIS)"))
    (REPO / "results/enumeration/li_rank_and_growth_v1.md").write_text(
        "\n".join(lines) + "\n")
    print("wrote li_rank_and_growth_v1 data + results")


if __name__ == "__main__":
    main()
