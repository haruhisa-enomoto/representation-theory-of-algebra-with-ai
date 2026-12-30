"""Exact checks for the note

    threads/auslander-reiten-counterexample/notes/
    2026-12-10-134020-a-twisted-stage-with-several-classes-contracts-a-wedge-exactly-off-the-roots-of-unity.md

Two parts.

OPERATOR  The operator D_r on words of length r in m letters,

              D_r(w) = sum_j Q^(j-1) * (letter w_j moved to the front),

          and its corank kappa_r(Q) (Theorem 1 and Proposition 2 of the note).
          Exact arithmetic over Q and over F_p; the operator preserves the
          multiset of letters, so the rank is computed block by block.

STAGE     A family of ordinary algebras: vertex 1 with m two-cycles
          a_i: 1 -> v_i, b_i: v_i -> 1 and a_i b_i = 0 (the base, a wedge of m
          two-spheres at the simple S_1), and its twisted stage with m classes
          and parameter nu.  Predicted (Theorem 1, n = 2, Q = -nu):

              dim Ext^d(S_1, S_1) = kappa_d(Q) + kappa_(d-1)(Q)   for d >= 1.

          Engine: qpa-rust through `import qpa`, exact arithmetic.

Run from the repository root:

    uv run python experiments/auslander-reiten-counterexample/verify_twisted_stage_wedge_law.py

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

import qpa

PRIMES = [2, 3, 5, 7, 11, 13]
Q_VALUES = [Fraction(x) for x in ("1", "-1", "2", "-2", "3", "-3", "1/2", "-1/2")]
OPERATOR_RANGE = {2: 9, 3: 6, 4: 5}       # letters -> largest word length
STAGE_PLAN = [
    # letters, field label, prime, parameters, top degree
    (2, "Q", None, Q_VALUES, 7),
    (3, "Q", None, [Fraction(x) for x in ("1", "-1", "2", "-2")], 5),
] + [(2, f"F{p}", p, [Fraction(x) for x in range(1, p)], 8) for p in PRIMES] + [
    (3, f"F{p}", p, [Fraction(x) for x in range(1, p)], 6) for p in [2, 3, 5, 7]
]
DUAL_TOP = 5


# ---------------------------------------------------------------- operator

def rank(matrix, p):
    """Rank of a square matrix over Q (p is None) or over F_p."""
    if p is None:
        rows = [[Fraction(x) for x in row] for row in matrix]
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


def reduce(x, p):
    """The value of the rational number x in the field."""
    x = Fraction(x)
    return x if p is None else x.numerator * pow(x.denominator, -1, p) % p


def kappa(m, r, q, p):
    """Corank of D_r on words of length r in m letters."""
    q = reduce(q, p)
    total = 0
    for content in itertools.combinations_with_replacement(range(m), r):
        words = sorted(set(itertools.permutations(content)))
        index = {w: i for i, w in enumerate(words)}
        matrix = [[0] * len(words) for _ in words]
        for w in words:
            power = 1
            for j in range(r):
                target = (w[j],) + w[:j] + w[j + 1:]
                matrix[index[target]][index[w]] += power
                power = power * q if p is None else power * q % p
        total += len(words) - rank(matrix, p)
    return total


def is_one(x, p):
    return x == 1 if p is None else x % p == 1


def zagier_clear(q, p, r):
    """True if Q^(k(k-1)) != 1 for 2 <= k <= r."""
    q = reduce(q, p)
    for k in range(2, r + 1):
        x = q ** (k * (k - 1)) if p is None else pow(q, k * (k - 1), p)
        if is_one(x, p):
            return False
    return True


def order(q, p, bound):
    """Multiplicative order of Q if it is at most bound, else None."""
    q = reduce(q, p)
    x = q
    for d in range(1, bound + 1):
        if is_one(x, p):
            return d
        x = x * q if p is None else x * q % p
    return None


def series_q_one(m, top):
    """Coefficients of (1-s)^m / (1-ms)."""
    num = [(-1) ** i * comb(m, i) for i in range(top + 1)]
    out = []
    for d in range(top + 1):
        out.append(num[d] + (m * out[d - 1] if d else 0))
    return out


def series_q_minus_one(m, top):
    """Coefficients of 1 / ((1-ms)(1+s)^m)."""
    out = [1] + [0] * top
    for _ in range(m):                      # divide by (1+s)
        for d in range(1, top + 1):
            out[d] -= out[d - 1]
    for d in range(1, top + 1):             # divide by (1-ms)
        out[d] += m * out[d - 1]
    return out


def comb(n, k):
    out = 1
    for i in range(k):
        out = out * (n - i) // (i + 1)
    return out


def operator_stratum(failures):
    table = []
    cache = {}
    fields = [("Q", None, Q_VALUES)] + [(f"F{p}", p, [Fraction(x) for x in range(1, p)]) for p in PRIMES]
    for m, top in OPERATOR_RANGE.items():
        for label, p, values in fields:
            for q in values:
                ks = [kappa(m, r, q, p) for r in range(1, top + 1)]
                cache[(m, label, str(q))] = ks
                table.append({"letters": m, "field": label, "Q": str(q), "kappa": ks})
                where = f"operator m={m} {label} Q={q}"
                qq = reduce(q, p)
                for r in range(1, top + 1):
                    if zagier_clear(q, p, r) and ks[r - 1] != 0:
                        failures.append(f"{where}: kappa_{r} != 0 although Q^(k(k-1)) != 1 for k <= {r}")
                    if 2 <= r <= m and (ks[r - 1] == 0) != zagier_clear(q, p, r):
                        # with at least r letters the regular representation occurs
                        failures.append(f"{where}: r={r} disagrees with the determinant criterion")
                d = order(q, p, top)
                if d is not None and d >= 2 and ks[d - 1] == 0:
                    failures.append(f"{where}: Q has order {d} but kappa_{d} = 0")
                if d == 1 and m >= 2 and top >= 2 and ks[1] == 0:
                    failures.append(f"{where}: Q = 1 but kappa_2 = 0")
                if p is None and qq not in (1, -1) and any(ks):
                    failures.append(f"{where}: rational Q, not 1 or -1, but some kappa is not 0")
                if p is None and qq == 1 and [1] + ks != series_q_one(m, top):
                    failures.append(f"{where}: differs from (1-s)^m/(1-ms)")
                if is_one(-qq if p is None else (-qq) % p, p) and [1] + ks != series_q_minus_one(m, top):
                    failures.append(f"{where}: differs from 1/((1-ms)(1+s)^m)")
    return table, cache


# ------------------------------------------------------------------- stage

def field(p):
    return qpa.Field.rational() if p is None else qpa.Field.prime(p)


def scalar(F, p, x):
    x = Fraction(x)
    if p is None:
        return F.element(x.numerator, x.denominator)
    return F.element(x.numerator * pow(x.denominator, -1, p) % p)


def base_quiver(m):
    verts = ["1"] + [str(i + 2) for i in range(m)]
    arrows = []
    for i in range(m):
        arrows += [("1", verts[i + 1], f"a{i}"), (verts[i + 1], "1", f"b{i}")]
    return verts, arrows


def base_algebra(F, m):
    verts, arrows = base_quiver(m)
    pa = qpa.PathAlgebra(F, qpa.Quiver(verts, arrows))
    return pa.quotient([pa.generator(f"a{i}") * pa.generator(f"b{i}") for i in range(m)])


def stage_algebra(F, p, nu, m):
    """Class i has the component a_i b_i at vertex 1 and a loop l{i}_{v} at vertex v+2.

    Relations (paths in traversal order): the classes commute with the arrows
    a_v, commute with the arrows b_v up to nu, and multiply to zero.
    """
    verts, arrows = base_quiver(m)
    for i in range(m):
        for v in range(m):
            arrows.append((verts[v + 1], verts[v + 1], f"l{i}_{v}"))
    pa = qpa.PathAlgebra(F, qpa.Quiver(verts, arrows))
    g = pa.generator
    s = scalar(F, p, nu)
    at_one = [g(f"a{i}") * g(f"b{i}") for i in range(m)]
    rels = []
    for i in range(m):
        for v in range(m):
            a, b, loop = g(f"a{v}"), g(f"b{v}"), g(f"l{i}_{v}")
            rels.append(at_one[i] * a - a * loop)
            rels.append(b * at_one[i] - (loop * b).scale_left(s))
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


def regular(alg):
    return qpa.MatrixModule.direct_sum(alg.indecomposable_projectives())


def dual_prediction(base_dual, m, top):
    """Coefficients of base_dual(t) * (m - t) / (1 - m t)."""
    factor = [m] + [(m * m - 1) * m ** (d - 1) for d in range(1, top + 1)]
    return [sum(base_dual[i] * factor[d - i] for i in range(min(d, len(base_dual) - 1) + 1)) for d in range(top + 1)]


def stage_stratum(failures):
    table = []
    for m, label, p, values, top in STAGE_PLAN:
        F = field(p)
        base = base_algebra(F, m)
        base_dim = int(base.dimension())
        sb = base.simple_modules()[0]
        base_self = ext_dims(sb, sb, 5)
        base_dual = ext_dims(sb, regular(base), 5)
        if base_dim != 1 + 3 * m + m * m or base_self != [1, 0, m, 0, 0, 0]:
            failures.append(f"base m={m} {label}: dimension {base_dim}, Ext {base_self}")
        for nu in values:
            where = f"stage m={m} {label} nu={nu}"
            alg = stage_algebra(F, p, nu, m)
            got_dim = int(alg.dimension())
            s = alg.simple_modules()[0]
            got = ext_dims(s, s, top)
            ks = [0] + [kappa(m, r, -nu, p) for r in range(1, top + 1)]
            want = [1] + [ks[d] + ks[d - 1] for d in range(1, top + 1)]
            dual = ext_dims(s, regular(alg), DUAL_TOP)
            dual_want = dual_prediction(base_dual, m, DUAL_TOP)
            if got_dim != (m + 1) * base_dim:
                failures.append(f"{where}: dimension {got_dim}")
            if got != want:
                failures.append(f"{where}: Ext(S,S) {got}, predicted {want}")
            if dual != dual_want:
                failures.append(f"{where}: Ext(S,Gamma) {dual}, expected {dual_want}")
            table.append({"letters": m, "field": label, "nu": str(nu), "Q": str(-nu), "dimension": got_dim,
                          "top": top, "ext_self": got, "predicted": want, "contractible": got == [1] + [0] * top,
                          "ext_regular": dual})
    return table


def digest(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def main():
    start = time.time()
    failures = []
    op_table, _ = operator_stratum(failures)
    st_table = stage_stratum(failures)
    out = {
        "operator": {"cases": len(op_table), "sha256": digest(op_table), "table": op_table},
        "stage": {"cases": len(st_table), "sha256": digest(st_table), "table": st_table,
                  "contractible": sum(1 for row in st_table if row["contractible"])},
        "failures": failures,
    }
    path = pathlib.Path("data/auslander-reiten-counterexample/twisted-stage-wedge-law.json")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(out, sort_keys=True, indent=1) + "\n")
    print(f"operator: {len(op_table)} cases, table sha256 {out['operator']['sha256']}")
    print(f"stage: {len(st_table)} cases, {out['stage']['contractible']} contractible, table sha256 {out['stage']['sha256']}")
    print(f"mismatches: {len(failures)}")
    for line in failures[:20]:
        print("  " + line)
    print(f"certificate: {path} ({path.stat().st_size} bytes, sha256 {hashlib.sha256(path.read_bytes()).hexdigest()})")
    print(f"seconds: {time.time() - start:.1f}")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
