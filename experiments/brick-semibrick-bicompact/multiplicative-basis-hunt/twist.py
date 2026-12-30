"""Scalar twists of an identification of parallel paths.

For a congruence on the nonzero paths with representatives rep(p), a twist assigns a nonzero
scalar lam_p to every non-representative path, to impose p = lam_p * rep(p).  The classes stay a
basis exactly when lam_u = lam_p * lam_{u'} for u = p.a (or a.p), u' = rep(p).a (or a.rep(p)).
Rescaling the arrows changes lam_p by the character deg(p) - deg(rep(p)).  With M the abelian
group Z^N modulo these constraints and phi: M -> Z^arrows the degree difference, the twists up
to rescaling are Hom(ker phi, k^*).  We record its rank e and the torsion of M.
"""
import itertools
import numpy as np
import sympy
from sympy.matrices.normalforms import smith_normal_form


def twist_data(arrows, paths, cong):
    paths = [tuple(p) for p in paths]
    pset = set(paths)
    rep = {}
    for c in cong:
        for p in c:
            rep[p] = c[0]
    var = [p for p in paths if rep[p] != p]
    idx = {p: n for n, p in enumerate(var)}
    N, na = len(var), len(arrows)
    rows = []
    for p in var:
        r = rep[p]
        for a in range(na):
            for side in (0, 1):
                u = p + (a,) if side == 0 else (a,) + p
                ur = r + (a,) if side == 0 else (a,) + r
                if u not in pset:
                    continue
                row = [0] * N
                for q, s in ((u, 1), (p, -1), (ur, -1)):
                    if q in idx:
                        row[idx[q]] += s
                if any(row):
                    rows.append(row)
    chi = []
    for p in var:
        d = [0] * na
        for a in p:
            d[a] += 1
        for a in rep[p]:
            d[a] -= 1
        chi.append(d)
    C = sympy.Matrix(rows) if rows else sympy.zeros(0, N)
    rankC = C.rank() if rows else 0
    X = sympy.Matrix(chi) if N else sympy.zeros(0, na)
    # rank of phi on M tensor Q = rank of chi restricted to the quotient = rank([C; chi^T-compatible]) :
    # phi is defined on Z^N/C, so its rank is rank of chi modulo row space interplay; compute via
    # the nullspace of C (homomorphisms M -> Q) and the image of the gauge characters in it.
    null = C.nullspace() if rows else [sympy.eye(N)[:, i] for i in range(N)]
    free = len(null)
    gauge = X.rank() if N else 0            # characters x = chi * tau all satisfy the constraints
    tors = []
    if rows:
        S = smith_normal_form(C, domain=sympy.ZZ)
        for i in range(min(S.shape)):
            d = abs(int(S[i, i]))
            if d > 1:
                tors.append(d)
    return dict(var=var, rep=rep, C=rows, chi=chi, free=free, e=free - gauge, torsion=tors,
                null=[[sympy.Rational(x) for x in v] for v in null])


def integer_nullspace(td):
    out = []
    for v in td['null']:
        den = 1
        for x in v:
            den = sympy.ilcm(den, x.q)
        out.append([int(x * den) for x in v])
    return out


def modular_nullspace(rows, N, ell):
    """basis of {y in (Z/ell)^N : C y = 0} for a prime ell"""
    if not rows:
        return [[1 if i == j else 0 for j in range(N)] for i in range(N)]
    M = sympy.Matrix(rows)
    ns = M.nullspace(iszerofunc=lambda x: x % ell == 0) if False else None
    # plain Gaussian elimination mod ell
    A = [[x % ell for x in r] for r in rows]
    piv = []
    r = 0
    for c in range(N):
        k = next((i for i in range(r, len(A)) if A[i][c] % ell), None)
        if k is None:
            continue
        A[r], A[k] = A[k], A[r]
        inv = pow(A[r][c], -1, ell)
        A[r] = [(x * inv) % ell for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c] % ell:
                f = A[i][c]
                A[i] = [(x - f * y) % ell for x, y in zip(A[i], A[r])]
        piv.append(c)
        r += 1
    freec = [c for c in range(N) if c not in piv]
    basis = []
    for fc in freec:
        y = [0] * N
        y[fc] = 1
        for i, pc in enumerate(piv):
            y[pc] = (-A[i][fc]) % ell
        basis.append(y)
    return basis


def sample_twist(td, prime, rng, kind):
    """kind: 'generic' (random point of the identity component), 'sign' or 'cube' (random point of
    order dividing 2 or 3).  Returns dict path -> scalar mod prime, or None if only the trivial one exists."""
    N = len(td['var'])
    g = 7                                   # primitive root modulo 2^31 - 1
    assert prime == 2**31 - 1
    x = [0] * N
    if kind == 'generic':
        basis = integer_nullspace(td)
        if not basis:
            return None
        for v in basis:
            n = int(rng.integers(1, prime - 1))
            x = [(xi + n * vi) % (prime - 1) for xi, vi in zip(x, v)]
    else:
        ell = 2 if kind == 'sign' else 3
        basis = modular_nullspace(td['C'], N, ell)
        if not basis:
            return None
        y = [0] * N
        while not any(y):
            y = [0] * N
            for v in basis:
                n = int(rng.integers(0, ell))
                y = [(yi + n * vi) % ell for yi, vi in zip(y, v)]
        x = [yi * ((prime - 1) // ell) for yi in y]
    lam = {p: pow(g, xi, prime) for p, xi in zip(td['var'], x)}
    # verify the constraints
    for row in td['C']:
        s = sum(r * xi for r, xi in zip(row, x)) % (prime - 1)
        assert s == 0
    return lam


if __name__ == '__main__':
    import sys, json, collections
    rows = [json.loads(l) for l in open(sys.argv[1])][1:]
    stat = collections.Counter()
    for r in rows:
        arrows = [tuple(a) for a in r['arrows']]
        paths = [tuple(p) for p in r['paths']]
        merged = [tuple(tuple(p) for p in c) for c in r['merged']]
        inm = set(p for c in merged for p in c)
        cong = merged + [(p,) for p in paths if p not in inm]
        td = twist_data(arrows, paths, cong)
        stat[(td['e'], tuple(td['torsion']))] += 1
    print(sorted(stat.items()))


def twisted_algebra(arrows, paths, cong, lam, seed=20261125):
    """engine.Algebra of the quotient by p = lam_p * rep(p); lam: dict path -> scalar (missing = 1)"""
    import engine
    classes = {p: c[0] for c in cong for p in c[1:]}
    A = engine.monomial_algebra(arrows, paths, classes=classes, seed=seed)
    for (i2, i, j), ent in A.table.items():
        for (b, t, u) in ent:
            pb, pt = A.basis[i2, i][b], A.basis[i, j][t]
            if isinstance(pb[0], str) or isinstance(pt[0], str):
                continue
            c = lam.get(pt + pb, 1)
            if c != 1:
                A.M[i2, i, j][b, t, u] = c % engine.PR
    return A


def cong_of_row(r):
    paths = [tuple(p) for p in r['paths']]
    merged = [tuple(tuple(p) for p in c) for c in r['merged']]
    inm = set(p for c in merged for p in c)
    return paths, merged + [(p,) for p in paths if p not in inm]
