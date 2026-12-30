"""Exact checks for the note

    threads/auslander-reiten-counterexample/notes/
    2026-12-10-191734-stages-with-several-twists-are-governed-by-a-nichols-algebra-and-homogeneous-bases-give-no-input-in-characteristic-p.md

Two parts.

OPERATOR  For an m x m matrix Q of nonzero scalars, on words in m letters:

              D(w) = sum_j (prod_{i<j} Q[w_i][w_j]) * (letter w_j moved to the front),
              S    = the quantum symmetrizer, S_r = (1 x S_(r-1)) D_r.

          Both preserve the multiset of letters (the content).  For a content mu:
              kappa_mu = corank of D,   beta_mu = rank of S
          (beta is the Hilbert function of the Nichols algebra of the diagonal
          braiding Q).  Checked: the identity

              sum_{mu' + mu'' = mu} kappa_mu' * beta_mu'' = number of words of content mu,

          the symmetry kappa(Q) = kappa(entrywise inverse of Q), and the special
          cases listed in the note.  Exact arithmetic over Q and over F_p.

STAGE     The ordinary algebras Gamma_(m,nu) for an m x m matrix nu: vertex 1
          with m two-cycles a_i: 1 -> v_i, b_i: v_i -> 1, a_i b_i = 0 (the base),
          and m classes; class i commutes with the arrows a_v and commutes with
          b_v up to nu[i][v].  Predicted (n = 2, Q = -nu):

              dim Ext^d(S_1, S_1) = kappa_d(Q) + kappa_(d-1)(Q)   for d >= 1,

          with kappa_d the sum of kappa_mu over contents of size d.
          Engine: qpa-rust through `import qpa`, exact arithmetic.

Run from the repository root:

    uv run python experiments/auslander-reiten-counterexample/verify_nichols_stage_law.py

The certificate goes to data/auslander-reiten-counterexample/ (git-ignored).
The script exits with status 1 on any mismatch.
"""

import hashlib
import itertools
import json
import pathlib
import sys
import time
from fractions import Fraction
from math import factorial

import qpa

F = Fraction


def frac_matrix(rows):
    return [[F(x) for x in row] for row in rows]


# Matrices over Q.  "super" matrices are (-1)^(g_a g_b) for a parity vector g.
RATIONAL_2 = [frac_matrix(m) for m in (
    [[1, 1], [1, 1]], [[-1, -1], [-1, -1]], [[1, 1], [1, -1]], [[1, -1], [-1, 1]],
    [[2, 2], [2, 2]], [[2, 4], [6, 2]], [["1/2", "1/4"], ["1/6", "1/2"]],
    [[2, 3], [5, 7]], [[1, 2], [3, 1]], [[1, 2], ["1/2", 1]], [[-1, 2], ["1/2", -1]],
    [[2, 1], [1, 2]], [[-1, 2], [3, -1]], [[1, 2], [1, 2]], [[1, 2], [1, -2]],
    [[3, 9], [3, 27]],
)]
RATIONAL_3 = [frac_matrix(m) for m in (
    [[1, 1, 1], [1, 1, 1], [1, 1, 1]], [[1, 1, 1], [1, 1, 1], [1, 1, -1]],
    [[1, 1, 1], [1, -1, -1], [1, -1, -1]], [[-1, -1, -1], [-1, -1, -1], [-1, -1, -1]],
    [[2, 4, 6], [6, 2, 4], [4, 6, 2]], [[1, 2, 2], [1, 2, 2], [1, 2, -2]],
    [[1, 2, 3], [1, 5, 7], [1, 11, -13]], [[2, 3, 5], [7, 11, 13], [17, 19, 23]],
    [[1, 7, 7], [1, 7, 7], [1, 7, -7]], [[1, 1, 7], [1, 1, 7], [1, 1, 49]],
)]
OPERATOR_PLAN = [
    # letters, prime (None = Q), matrices, largest word length
    (2, None, RATIONAL_2, 8),
    (3, None, RATIONAL_3, 5),
    (2, 2, None, 8),
    (2, 3, None, 8),
    (2, 5, None, 7),
    (2, 7, None, 6),
    (3, 2, None, 6),
    (3, 3, None, 5),
]
ORDER_THREE = (2, 7, [[2, 2], [2, 2]], 9)   # letters, prime, matrix, largest length
STAGE_PLAN = [
    # letters, prime, matrices of nu, top degree
    (2, None, RATIONAL_2, 6),
    (2, 2, None, 7),
    (2, 3, None, 7),
    (2, 5, None, 6),
    (2, 7, None, 6),
    (3, None, RATIONAL_3[:4] + RATIONAL_3[5:6] + RATIONAL_3[8:9], 4),
    (3, 2, None, 5),
    (3, 3, None, 4),
]


def all_matrices(m, p):
    units = range(1, p)
    return [[list(flat[i * m:(i + 1) * m]) for i in range(m)]
            for flat in itertools.product(units, repeat=m * m)]


# ---------------------------------------------------------------- operator

def rank(matrix, p):
    """Rank of a matrix over Q (p is None) or over F_p."""
    if p is None:
        rows = [[F(x) for x in row] for row in matrix]
    else:
        rows = [[int(x) % p for x in row] for row in matrix]
    r = 0
    for c in range(len(rows[0]) if rows else 0):
        piv = next((i for i in range(r, len(rows)) if rows[i][c] != 0), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv = 1 / rows[r][c] if p is None else pow(rows[r][c], p - 2, p)
        rows[r] = [x * inv if p is None else x * inv % p for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                f = rows[i][c]
                rows[i] = [a - f * b if p is None else (a - f * b) % p for a, b in zip(rows[i], rows[r])]
        r += 1
    return r


def reduce_matrix(Q, p):
    if p is None:
        return [[F(x) for x in row] for row in Q]
    return [[F(x).numerator * pow(F(x).denominator, -1, p) % p for x in row] for row in Q]


def inverse_matrix(Q, p):
    if p is None:
        return [[1 / x for x in row] for row in Q]
    return [[pow(x, -1, p) for x in row] for row in Q]


def contents(m, top):
    for r in range(1, top + 1):
        for c in itertools.combinations_with_replacement(range(m), r):
            yield tuple(c.count(a) for a in range(m))


def words_of(mu):
    letters = [a for a, n in enumerate(mu) for _ in range(n)]
    return sorted(set(itertools.permutations(letters)))


def multinomial(mu):
    out = factorial(sum(mu))
    for n in mu:
        out //= factorial(n)
    return out


def coefficient(Q, p, w, j):
    c = 1
    for i in range(j):
        c = c * Q[w[i]][w[j]]
        if p is not None:
            c %= p
    return c


def kappa_beta(m, Q, p, top):
    """kappa_mu and beta_mu for all contents of size <= top."""
    sym = {(): {(): 1}}

    def symmetrize(w):
        if w not in sym:
            out = {}
            for j in range(len(w)):
                c = coefficient(Q, p, w, j)
                for v, cv in symmetrize(w[:j] + w[j + 1:]).items():
                    key = (w[j],) + v
                    val = out.get(key, 0) + c * cv
                    out[key] = val if p is None else val % p
            sym[w] = out
        return sym[w]

    kap, bet = {}, {}
    for mu in contents(m, top):
        words = words_of(mu)
        index = {w: i for i, w in enumerate(words)}
        D = [[0] * len(words) for _ in words]
        S = [[0] * len(words) for _ in words]
        for w in words:
            for j in range(len(w)):
                D[index[(w[j],) + w[:j] + w[j + 1:]]][index[w]] += coefficient(Q, p, w, j)
            for v, c in symmetrize(w).items():
                S[index[v]][index[w]] = c
        kap[mu] = len(words) - rank(D, p)
        bet[mu] = rank(S, p)
    return kap, bet


def by_length(table, m, top):
    return [sum(v for mu, v in table.items() if sum(mu) == r) for r in range(1, top + 1)]


def order(x, p):
    """Multiplicative order of x (None if infinite); x in Q or in F_p."""
    if p is None:
        return 1 if x == 1 else 2 if x == -1 else None
    d, y = 1, x % p
    while y != 1:
        y, d = y * x % p, d + 1
    return d


def label(Q):
    return [[str(x) for x in row] for row in Q]


def check_operator(m, p, Qraw, top, failures):
    Q = reduce_matrix(Qraw, p)
    tag = f"operator m={m} p={p} Q={label(Qraw)}"
    kap, bet = kappa_beta(m, Q, p, top)
    zero = tuple([0] * m)
    kap0, bet0 = dict(kap), dict(bet)
    kap0[zero] = bet0[zero] = 1
    # 1. the identity kappa * beta = words, content by content
    for mu in kap:
        total = 0
        for sub in itertools.product(*[range(n + 1) for n in mu]):
            rest = tuple(a - b for a, b in zip(mu, sub))
            total += kap0[sub] * bet0[rest]
        if total != multinomial(mu):
            failures.append(f"{tag}: identity fails at content {mu}")
    # 2. entrywise inverse
    kap_inv, _ = kappa_beta(m, inverse_matrix(Q, p), p, top)
    if kap_inv != kap:
        failures.append(f"{tag}: kappa differs for the entrywise inverse")
    # 3. necessary conditions
    for a in range(m):
        d = order(Q[a][a], p)
        if d == 1 and p is not None:
            d = p
        elif d == 1:
            d = None
        if d is not None and d <= top:
            mu = tuple(d if b == a else 0 for b in range(m))
            if kap[mu] != 1:
                failures.append(f"{tag}: letter {a} with diagonal of order {d} gives no kernel")
        for b in range(a + 1, m):
            unit = Q[a][b] * Q[b][a]
            if p is not None:
                unit %= p
            mu = tuple(1 if c in (a, b) else 0 for c in range(m))
            if (kap[mu] == 1) != (unit == 1):
                failures.append(f"{tag}: content {mu} does not match Q_ab Q_ba = 1")
    # 4. reduction modulo a prime ell (Proposition 3 of the note): if all entries
    #    are ell-integral, the letters b whose column lies in the maximal ideal do
    #    not matter, and D is invertible if the operator of the residue matrix on
    #    the other letters is; also for the entrywise inverse.
    free = all(v == 0 for v in kap.values())
    if p is None:
        for ell in (2, 3, 5, 7, 11):
            for M in (Q, inverse_matrix(Q, None)):
                if any(x.denominator % ell == 0 for row in M for x in row):
                    continue
                small = [b for b in range(m) if all(M[a][b].numerator % ell == 0 for a in range(m))]
                rest = [b for b in range(m) if b not in small]
                residue = [[M[a][b].numerator * pow(M[a][b].denominator, -1, ell) % ell for b in rest] for a in rest]
                ok = True
                if rest:
                    res_kap, _ = kappa_beta(len(rest), residue, ell, top)
                    ok = all(v == 0 for v in res_kap.values())
                if ok and not free:
                    failures.append(f"{tag}: not free although the reduction modulo {ell} is")
    # 5. super matrices: the Nichols algebra is the free graded-commutative algebra
    #    (letters with diagonal 1 truncated at the p-th power in characteristic p)
    signs = [[x if p is None else (x if x <= p // 2 else x - p) for x in row] for row in Q]
    parity = [0 if signs[a][a] == 1 else 1 for a in range(m)]
    if all(signs[a][b] == (-1) ** (parity[a] * parity[b]) for a in range(m) for b in range(m)):
        for mu, b in bet.items():
            want = 1
            for a in range(m):
                if p == 2:
                    bound = 1
                elif parity[a]:
                    bound = 1
                else:
                    bound = None if p is None else p - 1
                if bound is not None and mu[a] > bound:
                    want = 0
            if b != want:
                failures.append(f"{tag}: super case, beta at {mu} is {b}, expected {want}")
    return {
        "letters": m, "field": "Q" if p is None else f"F{p}", "Q": label(Qraw), "top": top,
        "kappa": by_length(kap, m, top), "beta": by_length(bet, m, top), "free_in_range": free,
    }


def operator_stratum(failures):
    table = []
    for m, p, mats, top in OPERATOR_PLAN:
        for Q in (mats if mats is not None else all_matrices(m, p)):
            table.append(check_operator(m, p, Q, top, failures))
    m, p, Q, top = ORDER_THREE
    row = check_operator(m, p, Q, top, failures)
    row["note"] = "uniform Q of order 3, two letters"
    if [1] + row["beta"] != [1, 2, 4, 4, 5, 4, 4, 2, 1, 0]:
        failures.append("order three: the Nichols algebra is not the expected 27-dimensional one")
    table.append(row)
    return table


# ------------------------------------------------------------------- stage

def field(p):
    return qpa.Field.rational() if p is None else qpa.Field.prime(p)


def scalar(K, p, x):
    x = F(x)
    if p is None:
        return K.element(x.numerator, x.denominator)
    return K.element(x.numerator * pow(x.denominator, -1, p) % p)


def stage_algebra(K, p, nu, m):
    """Class i is a_i b_i at vertex 1 plus loops l{i}_{v}; paths in traversal order."""
    verts = ["1"] + [str(i + 2) for i in range(m)]
    arrows = []
    for i in range(m):
        arrows += [("1", verts[i + 1], f"a{i}"), (verts[i + 1], "1", f"b{i}")]
    for i in range(m):
        for v in range(m):
            arrows.append((verts[v + 1], verts[v + 1], f"l{i}_{v}"))
    pa = qpa.PathAlgebra(K, qpa.Quiver(verts, arrows))
    g = pa.generator
    at_one = [g(f"a{i}") * g(f"b{i}") for i in range(m)]
    rels = []
    for i in range(m):
        for v in range(m):
            a, b, loop = g(f"a{v}"), g(f"b{v}"), g(f"l{i}_{v}")
            rels.append(at_one[i] * a - a * loop)
            rels.append(b * at_one[i] - (loop * b).scale_left(scalar(K, p, nu[i][v])))
        for j in range(m):
            rels.append(at_one[i] * at_one[j])
            for v in range(m):
                rels.append(g(f"l{i}_{v}") * g(f"l{j}_{v}"))
    return pa.quotient(rels)


def ext_dims(s, t, top):
    """dim Ext^d(s,t), d = 0..top, by Ext^d = Ext^1(Omega^(d-1) s, t)."""
    out = [s.hom_dimension_to(t)]
    cur = s
    for _ in range(top):
        out.append(cur.ext1_dimension(t))
        cur = cur.first_syzygy()
    return out


def check_stage(m, p, nu, top, failures):
    tag = f"stage m={m} p={p} nu={label(nu)}"
    alg = stage_algebra(field(p), p, nu, m)
    dim = int(alg.dimension())
    if dim != (m + 1) * (1 + 3 * m + m * m):
        failures.append(f"{tag}: dimension {dim}")
    s = alg.simple_modules()[0]
    got = ext_dims(s, s, top)
    Q = reduce_matrix([[-F(x) for x in row] for row in nu], p)
    kap, _ = kappa_beta(m, Q, p, top)
    k = [0] + by_length(kap, m, top)
    want = [1] + [k[d] + k[d - 1] for d in range(1, top + 1)]
    if got != want:
        failures.append(f"{tag}: Ext(S,S) is {got}, predicted {want}")
    return {"letters": m, "field": "Q" if p is None else f"F{p}", "nu": label(nu), "top": top,
            "dimension": dim, "ext_self": got, "contractible": all(x == 0 for x in got[1:])}


def stage_stratum(failures):
    table = []
    for m, p, mats, top in STAGE_PLAN:
        for nu in (mats if mats is not None else all_matrices(m, p)):
            table.append(check_stage(m, p, nu, top, failures))
    return table


def digest(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def main():
    start = time.time()
    failures = []
    op_table = operator_stratum(failures)
    print(f"operator: {len(op_table)} cases, {time.time() - start:.1f} s", flush=True)
    st_table = stage_stratum(failures)
    out = {
        "operator": {"cases": len(op_table), "sha256": digest(op_table), "table": op_table,
                     "free_in_range": sum(1 for row in op_table if row["free_in_range"])},
        "stage": {"cases": len(st_table), "sha256": digest(st_table), "table": st_table,
                  "contractible": sum(1 for row in st_table if row["contractible"])},
        "failures": failures,
    }
    path = pathlib.Path("data/auslander-reiten-counterexample/nichols-stage-law.json")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(out, sort_keys=True, indent=1) + "\n")
    print(f"operator: {len(op_table)} cases, {out['operator']['free_in_range']} free in range, table sha256 {out['operator']['sha256']}")
    print(f"stage: {len(st_table)} cases, {out['stage']['contractible']} contractible in range, table sha256 {out['stage']['sha256']}")
    print(f"mismatches: {len(failures)}")
    for line in failures[:20]:
        print("  " + line)
    print(f"certificate: {path} ({path.stat().st_size} bytes, sha256 {hashlib.sha256(path.read_bytes()).hexdigest()})")
    print(f"seconds: {time.time() - start:.1f}")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
