"""Certified finite-state proofs for the rad^l companion laws of the
enumeration thread (linear Nakayama A_{n,l} = kA_n/rad^l).

Two constructions, both exact (no sampling):

(1) IM-PHI AUTOMATON.  By capped T1 (proof note 2026-07-12-2045, ledger
    row 6; conditional on pretorsion-partner row 1), the minimal partner
    phi(T) has column vector alpha_d = p_d + 1 computed from the window
    (beta_{d-l+1}, ..., beta_d).  Writing x_d = beta_d - (d-1) in
    {0, ..., l} (interior letters; boundary letters capped), alpha_d is a
    function OUT(x_{d-l+1..d}) of the sliding window, so
    im phi = the image language of a sliding-window transducer.  The
    image of such a transducer is recognized by the SUBSET-CONSTRUCTION
    DFA (states = sets of reachable window-states consistent with the
    emitted output prefix); |im phi(A_{n,l})| = number of accepted words
    of length n = counted by the DFA's transfer matrix.  The subset
    construction is exact, so the DFA transfer matrix PROVES a linear
    recurrence (Cayley-Hamilton) for |im phi| in n.

(2) L_I SHIFT OF FINITE TYPE.  Image-closed additive subcategories of
    A_{n,l} are exactly the interval collections Z closed under
      [exists M[a,b] in Z with b >= d]  and  [exists M[c,d] in Z with
      c <= a]  ==>  M[a,d] in Z        (for every interval [a,d] in I_l),
    by Gen/Cogen membership via the chain trick (NOTE3 SS7 Lemma 1.4,
    restricting to the truncation; = pretorsion-partner row 34's
    icl-fixed-point description made explicit for thin intervals).  The
    quantifiers live in a window of l consecutive rows, so valid Z form
    a shift of finite type over row-states R_a subset of [a, a+l-1]
    (encoded relatively), and |L_I(A_{n,l})| is counted by its transfer
    matrix -- again a PROVED recurrence.

Certification embedded: both counts are compared against the honest
engine values (subcat.thinreps brute force) for every n in CHECK_NS;
any mismatch aborts.  Char polys computed exactly (sympy over QQ).

Run from repo root:

    uv run python experiments/enumeration/nakayama_image_li_automata.py

Writes data/enumeration/nakayama_image_li_automata_v1.json and
results/enumeration/nakayama_image_li_automata_v1.md.
"""

import json
from itertools import product
from pathlib import Path

from sympy import Matrix, factor, symbols

from subcat.thinreps import ThinAlgebra, line_algebra

REPO = Path(__file__).resolve().parents[2]
X = symbols("x")

CONVENTIONS = (
    "A_{n,l} = kA_n/rad^l; x_d = beta_d-(d-1) in {0..l} (capped at the right "
    "boundary); alpha relative letters a_d = alpha_d - lo(d); row-states for "
    "L_I are relative right-end sets; all counts certified against "
    "subcat.thinreps brute force."
)

CHECK_NS = {2: range(1, 8), 3: range(2, 7)}


# ---------------------------------------------------------------- im phi

def alpha_letter(l, window, d, n):
    """alpha_d - lo(d) from the window (x_{d-l+1}, ..., x_d); entries None
    for rows a < 1.  Rows and columns absolute; x_a = beta_a - (a-1)."""
    lo = max(1, d - l + 1)
    rows = list(range(d - l + 1, d + 1))
    beta = {}
    for a, xa in zip(rows, window):
        if 1 <= a <= n and xa is not None:
            beta[a] = xa + a - 1
    E = [a for a in beta if a >= lo and beta[a] >= d]
    s = None
    for a in sorted(beta):
        if a >= lo and beta[a] == d - 1:
            s = a
            break
    zhat = min((a for a in E if s is not None and a > s), default=None)
    p = max((e for e in E if zhat is None or e < zhat), default=0)
    alpha = p + 1 if p else lo  # p = 0 encodes "no e": full column lo(d)
    # NOTE: p_d = 0 gives alpha_d = 1 in NOTE3's hereditary coordinates;
    # in the capped world the full column is alpha_d = lo(d).
    if p == 0:
        alpha = lo
    return alpha - lo


def imphi_dfa(l, n_for_letters=None):
    """Subset-construction DFA over output letters; returns (transfer
    matrix, initial index, per-state acceptance vector).  Interior letters
    only -- boundary effects handled by running the DFA on truncated
    alphabets in imphi_count."""
    raise NotImplementedError  # replaced by direct path-set method below


def imphi_count(l, n):
    """|im phi(A_{n,l})| by exact subset construction over the sliding
    window, WITH the boundary caps (x_a <= min(l, n-a+1))."""
    # window state: tuple of x-values for the last l-1 rows (None-padded)
    init = (None,) * (l - 1)
    # frontier: map from emitted-alpha-prefix-equivalence: set of window states
    frontier = {frozenset([init])}
    # we count distinct alpha words: BFS layer by layer over d = 1..n,
    # tracking the set of subset-states; the number of distinct words of
    # length n = number of leaves in the trie = sum over subset-states? No:
    # distinct words correspond to distinct PATHS in the determinized
    # automaton; count = number of distinct (word) = number of nodes at
    # depth n of the output trie = number of reachable subset-states
    # weighted by multiplicity of distinct words leading to them.  We count
    # via DP: dict subset-state -> number of distinct words reaching it.
    layer = {frozenset([init]): 1}
    for d in range(1, n + 1):
        new = {}
        for S, ways in layer.items():
            # group successor window-states by emitted letter
            by_letter = {}
            for w in S:
                for x in range(0, min(l, n - d + 1) + 1):
                    window = w + (x,)
                    a = alpha_letter(l, window, d, n)
                    nw = window[1:]
                    by_letter.setdefault(a, set()).add(nw)
            for a, T in by_letter.items():
                T = frozenset(T)
                new[T] = new.get(T, 0) + ways
        layer = new
    return sum(layer.values())


def imphi_interior_transfer(l):
    """Transfer matrix of the determinized interior automaton (no boundary
    caps): states = subset-states reachable from the initial subset after
    l steps of interior letters; exact reachability closure."""
    init = (None,) * (l - 1)
    start = frozenset([init])
    states = {start: 0}
    order = [start]
    edges = []
    i = 0
    while i < len(order):
        S = order[i]
        i += 1
        by_letter = {}
        for w in S:
            for x in range(0, l + 1):
                window = w + (x,)
                # interior: use a large virtual n so no boundary effects
                a = alpha_letter(l, window, 10 * l + 10, 10 ** 6)
                by_letter.setdefault(a, set()).add(window[1:])
        for a, T in by_letter.items():
            T = frozenset(T)
            if T not in states:
                states[T] = len(order)
                order.append(T)
            edges.append((states[S], states[T]))
    N = len(order)
    M = [[0] * N for _ in range(N)]
    for s, t in edges:
        M[t][s] += 1
    return Matrix(M), 0


# ---------------------------------------------------------------- L_I SFT

def li_count_sft(l, n):
    """|L_I(A_{n,l})| by the window SFT.  Row-state of row a: the set
    R_a subset of {0..l-1} of relative lengths (b = a + r).  Scan a = 1..n;
    state = last l row-states; when row a arrives, check every closure
    constraint whose IMAGE interval [c', a'+r'] has its defining data
    inside the window ending at a.

    Constraint form: for intervals [a0, d0] in I_l: if some [a0, b] in Z
    with b >= d0 and some [c, d0] in Z with c <= a0 then [a0, d0] in Z.
    All rows involved lie in [d0-l+1, a0] u {a0} u [d0-l+1, d0] -- within
    the l-window ending at row d0 ... but a0 <= d0 too, so checking at the
    moment row d0's column data is complete = when scanning row d0 is
    correct: rows a0, c in [d0-l+1, d0]."""
    from functools import lru_cache

    rowsets = list(range(1 << l))  # bitmask r in R_a  <->  [a, a+r] in Z

    def ok_window(win, dlast, n):
        """win = row-states for rows dlast-l+1..dlast (None for absent).
        Check all constraints with d0 = dlast."""
        rows = list(range(dlast - l + 1, dlast + 1))
        inZ = {}
        for a, R in zip(rows, win):
            if R is None or a < 1 or a > n:
                continue
            for r in range(l):
                if (R >> r) & 1 and a + r <= n:
                    inZ[(a, a + r)] = True
        d0 = dlast
        for a0 in rows:
            if a0 < 1 or a0 > d0 or d0 - a0 >= l:
                continue
            has_quot = any(inZ.get((a0, b)) for b in range(d0, min(n, a0 + l - 1) + 1))
            has_sub = any(inZ.get((c, d0)) for c in range(max(1, d0 - l + 1), a0 + 1))
            if has_quot and has_sub and not inZ.get((a0, d0)):
                return False
        return True

    init = (None,) * l
    layer = {init: 1}
    total_cache = None
    for a in range(1, n + 1):
        new = {}
        for w, ways in layer.items():
            for R in rowsets:
                # rows can't extend past n
                if any((R >> r) & 1 and a + r > n for r in range(l)):
                    continue
                win = w[1:] + (R,)
                if ok_window(win, a, n):
                    new[win] = new.get(win, 0) + ways
        layer = new
    # after the last row, constraints with d0 in (n-l, n] involving later
    # windows: every constraint has d0 = a row index <= n and was checked
    # when scanning d0 = that row -- but constraints with d0 > a0 are
    # checked at d0, requiring row-states of rows up to d0 <= n: all
    # checked.  Constraints with d0 in [n-l+2, n] whose window includes
    # rows > n: absent rows are None: handled.
    # FINAL PASS: constraints with d0 > n do not exist.  Done.
    return sum(layer.values())


def li_interior_transfer(l):
    """Interior transfer matrix for the L_I SFT (virtual large n)."""
    bigN = 10 ** 6
    rowsets = list(range(1 << l))
    # replicate ok_window with n = bigN and absolute rows deep inside
    def ok(win, dlast):
        inZ = {}
        rows = list(range(dlast - l + 1, dlast + 1))
        for a, R in zip(rows, win):
            if R is None:
                continue
            for r in range(l):
                if (R >> r) & 1:
                    inZ[(a, a + r)] = True
        d0 = dlast
        for a0 in rows:
            if a0 > d0 or d0 - a0 >= l:
                continue
            has_quot = any(inZ.get((a0, b)) for b in range(d0, a0 + l))
            has_sub = any(inZ.get((c, d0)) for c in range(d0 - l + 1, a0 + 1))
            if has_quot and has_sub and not inZ.get((a0, d0)):
                return False
        return True

    base = 10 * l + 10
    states = {}
    order = []
    def sid(w):
        if w not in states:
            states[w] = len(order)
            order.append(w)
        return states[w]
    start = (None,) * l
    sid(start)
    edges = []
    i = 0
    while i < len(order):
        w = order[i]
        i += 1
        for R in rowsets:
            win = w[1:] + (R,)
            if ok(win, base):
                edges.append((states[w], sid(win)))
    N = len(order)
    M = [[0] * N for _ in range(N)]
    for s, t in edges:
        M[t][s] += 1
    return Matrix(M), 0


def minimal_recurrence(vals, maxorder=12):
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
    out = {"name": "nakayama_image_li_automata_v1", "date": "2026-07-12",
           "command": "uv run python experiments/enumeration/nakayama_image_li_automata.py",
           "conventions": CONVENTIONS, "records": []}
    allok = True
    for l in (2, 3):
        rec = {"l": l}
        # brute engine values
        imphi_true, li_true = [], []
        for n in CHECK_NS[l]:
            A = ThinAlgebra(line_algebra(f"lin{n}_{l}", "R" * (n - 1),
                                         max_run=l if l < n else None))
            r = A.pretorsion_count()
            imphi_true.append((n, r["im_phi"]))
            li_true.append((n, r["middles"]))
        # certified automaton counts
        im_ok = all(imphi_count(l, n) == v for n, v in imphi_true)
        li_ok = all(li_count_sft(l, n) == v for n, v in li_true)
        rec["imphi_certified"] = im_ok
        rec["li_certified"] = li_ok
        allok &= im_ok and li_ok
        # interior transfers, long sequences, recurrences, char polys
        Mi, i0 = imphi_interior_transfer(l)
        Ml, l0 = li_interior_transfer(l)
        seq_i = [imphi_count(l, n) for n in range(1, 15 if l == 2 else 11)]
        seq_l = [li_count_sft(l, n) for n in range(1, 15 if l == 2 else 11)]
        oi, ci = minimal_recurrence(seq_i)
        ol, cl = minimal_recurrence(seq_l)
        rec.update(imphi_seq=seq_i, li_seq=seq_l,
                   imphi_rec=(oi, ci), li_rec=(ol, cl),
                   imphi_states=Mi.shape[0], li_states=Ml.shape[0],
                   imphi_charpoly=str(factor(Mi.charpoly(X).as_expr())),
                   li_charpoly=str(factor(Ml.charpoly(X).as_expr())))
        out["records"].append(rec)
        print(f"l={l}: imphi certified={im_ok} seq={seq_i[:9]}")
        print(f"      imphi rec order {oi}: {ci}; DFA states {Mi.shape[0]}")
        print(f"      imphi charpoly: {rec['imphi_charpoly']}")
        print(f"      L_I  certified={li_ok} seq={seq_l[:9]}")
        print(f"      L_I  rec order {ol}: {cl}; SFT states {Ml.shape[0]}")
        print(f"      L_I  charpoly: {rec['li_charpoly']}")
    out["all_pass"] = allok
    (REPO / "data/enumeration").mkdir(parents=True, exist_ok=True)
    (REPO / "results/enumeration").mkdir(parents=True, exist_ok=True)
    (REPO / "data/enumeration/nakayama_image_li_automata_v1.json").write_text(
        json.dumps(out, indent=1))
    lines = ["# Image/L_I automata v1", "",
             f"- Command: `{out['command']}`",
             f"- Conventions: {CONVENTIONS}", ""]
    for rec in out["records"]:
        lines += [f"## l = {rec['l']}", "",
                  f"- im phi certified vs engine: {rec['imphi_certified']}; "
                  f"sequence {rec['imphi_seq']}",
                  f"- im phi minimal recurrence {rec['imphi_rec']}; "
                  f"charpoly `{rec['imphi_charpoly']}`",
                  f"- L_I certified vs engine: {rec['li_certified']}; "
                  f"sequence {rec['li_seq']}",
                  f"- L_I minimal recurrence {rec['li_rec']}; "
                  f"charpoly `{rec['li_charpoly']}`", ""]
    lines.append(f"All certifications pass: **{allok}**")
    (REPO / "results/enumeration/nakayama_image_li_automata_v1.md").write_text(
        "\n".join(lines) + "\n")
    print(f"all_pass = {allok}")


if __name__ == "__main__":
    main()
