"""Transfer-matrix laws for pretorsion/torsion counts of Nakayama-type
truncations kA_n/rad^l (linear) and kQ~_n/rad^l (cyclic).

Built on the CAPPED sum formula (capped T1, this thread's proof note of
2026-07-12; conditional on pretorsion-partner row 1):

    #PT(kA_n/rad^l) = sum_beta prod_{d=1}^n (1 + c_d),
    c_d = #{a in E_d : a <= s_d},   E_d = {a in [d-l+1, d] : beta_a >= d},
    s_d = min{a >= d-l+1 : beta_a = d-1}   (infty if none),

    #tors(kA_n/rad^l) = #{beta : every column has z_d = infty allowed}
                      = sum_beta prod_d [E_d cap (s_d, d] = empty].

Alive-row scan (generalizing the Gandhi scan of pretorsion-partner note
2026-07-11-1920): state after step d = set of AGES (in 1..l) of alive rows
(row a alive at d iff a <= d <= beta_a; ages distinct; at most l alive).
Transition d -> d+1: age-l rows die of old age (forced, NON-stoppers);
younger rows may die prematurely (stoppers); the newborn is alive or born
dead (a stopper at the youngest position).  Per-step factor:

    PT:    1 + c,  c = #{alive rows strictly older than the oldest
                        premature death}  (= #alive if no stopper);
    tors:  1 if every alive row is strictly older than the oldest premature
           stopper (z_d = infty allowed), else 0.

Hence #PT(lin) = 1_{emptyset}^T M_l^n * 1 and the CONJECTURED cyclic law
#PT(cyc(n,l)) = tr(M_l^n) (same for torsion with M_l^tors).

This script certifies, for l = 2..5:
  T1 the DP reproduces every stored brute-force value (engine censuses);
  T2 sequences to N_LONG terms; minimal linear recurrences (exact rational
     solve, overdetermined); char polys of M_l, M_l^tors: the nonzero
     factor's degree and the Cayley-Hamilton bound for validity;
  T3 the trace values tr(M^n) against all stored cyclic censuses.

Run from repo root:

    uv run python experiments/enumeration/nakayama_transfer_dp.py

Writes data/enumeration/nakayama_transfer_dp_v1.json and
results/enumeration/nakayama_transfer_dp_v1.md.
"""

import json
from itertools import combinations
from pathlib import Path

from sympy import Matrix, factor, symbols

REPO = Path(__file__).resolve().parents[2]
X = symbols("x")
N_LONG = 40

CONVENTIONS = (
    "GF(2)-free combinatorics; capped sum formula per capped T1 (conditional "
    "on pretorsion-partner row 1); states = age-sets; linear = boundary form, "
    "cyclic = trace (conjecture C2)."
)

# stored brute-force census values (engine runs of 2026-07-12, this thread)
BRUTE_LIN_PT = {(2, 2): 17, (3, 2): 91, (4, 2): 489, (5, 2): 2627, (6, 2): 14113,
                (7, 2): 75819, (4, 3): 1273, (5, 3): 10435, (6, 3): 85777,
                (7, 3): 704907, (5, 4): 24051, (6, 4): 275377, (6, 5): 593537}
BRUTE_LIN_TORS = {(3, 2): 12, (4, 2): 29, (5, 2): 70, (6, 2): 169, (7, 2): 408,
                  (4, 3): 37, (5, 3): 98, (6, 3): 261, (7, 3): 694,
                  (5, 4): 118, (6, 4): 331, (6, 5): 387}
BRUTE_CYC_PT = {(2, 2): 29, (3, 2): 155, (4, 2): 833, (5, 2): 4475, (6, 2): 24041,
                (3, 3): 559, (4, 3): 4561, (5, 3): 37467, (6, 3): 307961,
                (4, 4): 17753, (5, 4): 202779}
BRUTE_CYC_TORS = {(2, 2): 6, (3, 2): 14, (4, 2): 34, (5, 2): 82, (6, 2): 198,
                  (3, 3): 20, (4, 3): 50, (5, 3): 132, (6, 3): 354,
                  (4, 4): 70, (5, 4): 182}
# hereditary boundary values (l >= n: truncation vacuous, known counts)
HEREDITARY_PT = {1: 3, 2: 17, 3: 155, 4: 2073, 5: 38227}


def build_transfer(l, torsion=False):
    states = []
    for r in range(l + 1):
        for c in combinations(range(1, l + 1), r):
            states.append(frozenset(c))
    idx = {s: i for i, s in enumerate(states)}
    N = len(states)
    M = [[0] * N for _ in range(N)]
    for s in states:
        pool = [g for g in sorted(s) if g < l]
        m = len(pool)
        for die_mask in range(1 << m):
            dead = [pool[i] for i in range(m) if (die_mask >> i) & 1]
            kept = [pool[i] for i in range(m) if not (die_mask >> i) & 1]
            for nb in (True, False):
                E = sorted([g + 1 for g in kept] + ([1] if nb else []),
                           reverse=True)
                if dead:
                    sa = max(dead) + 1
                    c = sum(1 for g in E if g > sa)
                    z_ok = all(g > sa for g in E)
                elif not nb:
                    c = len(E)
                    z_ok = True
                else:
                    c = len(E)
                    z_ok = True
                fac = (1 if z_ok else 0) if torsion else (1 + c)
                if fac:
                    M[idx[frozenset(E)]][idx[s]] += fac
    return states, Matrix(M), idx[frozenset()]


def seq_from(M, init, nterms):
    v = Matrix([1 if i == init else 0 for i in range(M.shape[0])])
    out = []
    for _ in range(nterms):
        v = M * v
        out.append(int(sum(v)))
    return out


def minimal_recurrence(vals, maxorder=17):
    for order in range(1, maxorder + 1):
        if len(vals) < 2 * order:
            break
        rows = [vals[i:i + order] for i in range(len(vals) - order)]
        rhs = [vals[i + order] for i in range(len(vals) - order)]
        A, b = Matrix(rows), Matrix(rhs)
        try:
            sol = (A.T * A).solve(A.T * b)
        except Exception:
            continue
        if all((A * sol - b)[i] == 0 for i in range(len(rhs))):
            return order, [int(sol[order - 1 - i]) for i in range(order)]
    return None, None


def main():
    print(CONVENTIONS)
    report = []
    allok = True
    for l in (2, 3, 4, 5):
        _, M, init = build_transfer(l)
        _, Mt, _ = build_transfer(l, torsion=True)
        seq = seq_from(M, init, N_LONG)
        tseq = seq_from(Mt, init, N_LONG)
        # T1: brute checks (also hereditary boundary n <= l)
        fails = []
        for (n, ll), v in BRUTE_LIN_PT.items():
            if ll == l and seq[n - 1] != v:
                fails.append(("lin PT", n, seq[n - 1], v))
        for (n, ll), v in BRUTE_LIN_TORS.items():
            if ll == l and tseq[n - 1] != v:
                fails.append(("lin tors", n, tseq[n - 1], v))
        for n, v in HEREDITARY_PT.items():
            if n <= l and seq[n - 1] != v:
                fails.append(("hered PT", n, seq[n - 1], v))
        trs = [int((M ** n).trace()) for n in range(1, 7)]
        trt = [int((Mt ** n).trace()) for n in range(1, 7)]
        for (n, ll), v in BRUTE_CYC_PT.items():
            if ll == l and trs[n - 1] != v:
                fails.append(("cyc PT", n, trs[n - 1], v))
        for (n, ll), v in BRUTE_CYC_TORS.items():
            if ll == l and trt[n - 1] != v:
                fails.append(("cyc tors", n, trt[n - 1], v))
        o, co = minimal_recurrence(seq)
        to, tco = minimal_recurrence(tseq)
        cp = factor(M.charpoly(X).as_expr())
        cpt = factor(Mt.charpoly(X).as_expr())
        ok = not fails
        allok &= ok
        rec = {
            "l": l, "states": M.shape[0],
            "pt_seq": seq[:12], "tors_seq": tseq[:12],
            "pt_minrec_order": o, "pt_minrec": co,
            "tors_minrec_order": to, "tors_minrec": tco,
            "pt_charpoly": str(cp), "tors_charpoly": str(cpt),
            "trace_pt": trs, "trace_tors": trt,
            "brute_check_fails": fails,
        }
        report.append(rec)
        print(f"l={l}: PT rec order {o}: {co}")
        print(f"      tors rec order {to}: {tco}")
        print(f"      PT charpoly {cp}")
        print(f"      brute checks {'ALL PASS' if ok else fails}")
    out = {
        "name": "nakayama_transfer_dp_v1",
        "date": "2026-07-12",
        "command": "uv run python experiments/enumeration/nakayama_transfer_dp.py",
        "conventions": CONVENTIONS,
        "records": report,
        "all_pass": allok,
    }
    (REPO / "data/enumeration").mkdir(parents=True, exist_ok=True)
    (REPO / "results/enumeration").mkdir(parents=True, exist_ok=True)
    (REPO / "data/enumeration/nakayama_transfer_dp_v1.json").write_text(
        json.dumps(out, indent=1))
    lines = [
        "# Nakayama transfer DP v1", "",
        f"- Command: `{out['command']}`",
        f"- Conventions: {CONVENTIONS}",
        "- Checks: DP vs every stored brute census (linear PT/tors, cyclic",
        "  PT/tors traces, hereditary boundary).", "",
        "| l | states | PT minimal recurrence | tors minimal recurrence | all brute checks |",
        "|---|---|---|---|---|",
    ]
    for r in report:
        lines.append(
            f"| {r['l']} | {r['states']} | order {r['pt_minrec_order']}: {r['pt_minrec']} "
            f"| order {r['tors_minrec_order']}: {r['tors_minrec']} "
            f"| {'pass' if not r['brute_check_fails'] else r['brute_check_fails']} |")
    lines += [
        "",
        "PT char polys (nonzero factors carry the recurrence; validity for "
        "n > deg by Cayley-Hamilton):",
        "",
    ]
    for r in report:
        lines.append(f"- l={r['l']}: `{r['pt_charpoly']}`; torsion `{r['tors_charpoly']}`")
    lines += [
        "",
        "First 12 terms:",
        "",
    ]
    for r in report:
        lines.append(f"- l={r['l']} PT: {r['pt_seq']}")
        lines.append(f"- l={r['l']} tors: {r['tors_seq']}")
        lines.append(f"- l={r['l']} cyclic PT traces n=1..6: {r['trace_pt']}")
        lines.append(f"- l={r['l']} cyclic tors traces n=1..6: {r['trace_tors']}")
    (REPO / "results/enumeration/nakayama_transfer_dp_v1.md").write_text(
        "\n".join(lines) + "\n")
    print(f"all_pass = {allok}")


if __name__ == "__main__":
    main()
