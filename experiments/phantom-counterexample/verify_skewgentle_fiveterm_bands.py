import importlib.util, json
spec = importlib.util.spec_from_file_location(
    "vt", "experiments/phantom-counterexample/verify_three_term_minimal_patterns.py")
vt = importlib.util.module_from_spec(spec)
spec.loader.exec_module(vt)
import qpa
f = vt.field
P = vt.PRIME

qv = qpa.Quiver.indexed(6, [(1, 3, 'ap'), (2, 3, 'am'), (3, 4, 'b'),
                            (4, 5, 'gp'), (4, 6, 'gm')])
pa = qpa.PathAlgebra(f, qv)
ap, am, b, gp, gm = (pa.generator(x) for x in ('ap', 'am', 'b', 'gp', 'gm'))
A = pa.quotient([ap * b, am * b, b * gp, b * gm])
projs = list(A.indecomposable_projectives())
P1p, P1m, P2, P3, P4p, P4m = projs
DS = qpa.MatrixModule.direct_sum

def iszero(m):
    z = m.is_zero
    return z() if callable(z) else z

def run_complex(terms, label):
    N = len(terms)
    HB = {}
    for i in range(N):
        for j in range(N):
            HB[(i, j)] = terms[i].hom_basis_to(terms[j])
    # differentials: sum of all radical basis elements consistent with d^2=0
    def isiso(m):
        z = m.is_isomorphism
        return z() if callable(z) else z

    def radical_elts(i, j):
        out = []
        for e in HB[(i, j)]:
            bad = False
            for S in projs:
                us = S.hom_basis_to(terms[i])
                vs = terms[j].hom_basis_to(S)
                for u in us:
                    for v in vs:
                        c = vt.comp(vt.comp(u, e), v)
                        if not iszero(c) and isiso(c):
                            bad = True
            if not bad:
                out.append(e)
        return out
    D = {}
    for k in range(N - 1):
        parts = radical_elts(k, k + 1)
        D[k] = vt.lincomb(parts, [1] * len(parts))
    ok = all(iszero(vt.comp(D[k], D[k + 1])) for k in range(N - 2))
    print(label, 'd^2=0:', ok, 'diff part counts:',
          [len(radical_elts(k, k + 1)) for k in range(N - 1)], flush=True)
    if not ok:
        return None

    def vlen(i, j):
        bas = HB[(i, j)]
        return len(vt.vec(bas[0])) if bas else 0

    def full_hom(rho):
        K = [k for k in range(N) if 0 <= k + rho < N and HB[(k, k + rho)]]
        dims = {k: len(HB[(k, k + rho)]) for k in K}
        tot = sum(dims.values())
        if tot == 0:
            return 0
        rows_blocks = []
        for k in range(N - 1):
            j = k + rho + 1
            if not (0 <= j < N):
                continue
            L = vlen(k, j)
            if L == 0:
                continue
            cols = []
            for kk in K:
                for e in HB[(kk, kk + rho)]:
                    v = [0] * L
                    if kk == k + 1:
                        c = vt.comp(D[k], e)
                        v = [(x + y) % P for x, y in zip(v, vt.vec(c))]
                    if kk == k and (k + rho) in D:
                        c = vt.comp(e, D[k + rho])
                        v = [(x - y) % P for x, y in zip(v, vt.vec(c))]
                    cols.append(v)
            for i2 in range(L):
                rows_blocks.append([col[i2] for col in cols])
        r = vt.rank(rows_blocks) if rows_blocks else 0
        Z = tot - r
        hcols = []
        for k in range(N):
            j = k + rho - 1
            if not (0 <= j < N) or not HB[(k, j)]:
                continue
            for e in HB[(k, j)]:
                vecparts = []
                for kk in K:
                    L2 = len(vt.vec(HB[(kk, kk + rho)][0]))
                    v = [0] * L2
                    if kk == k and (kk + rho - 1) in D:
                        c = vt.comp(e, D[kk + rho - 1])
                        v = [(x + y) % P for x, y in zip(v, vt.vec(c))]
                    if k == kk + 1 and kk in D:
                        c = vt.comp(D[kk], e)
                        v = [(x + y) % P for x, y in zip(v, vt.vec(c))]
                    vecparts.extend(v)
                hcols.append(vecparts)
        br = vt.rank(hcols) if hcols else 0
        return Z - br

    homs = {rho: full_hom(rho) for rho in range(-(N), N + 1)}
    nz = {k: v for k, v in homs.items() if v}
    chi = sum(((-1) ** (r % 2)) * v for r, v in homs.items())
    print(label, 'HOMS:', nz, 'chi:', chi, flush=True)
    return nz

# same-tag unfolding: class zero
run_complex([P4p, DS([P3, P4p]), DS([P2, P3]), DS([P1p, P2]), P1p], 'X(+,+)')
run_complex([P4m, DS([P3, P4p]), DS([P2, P3]), DS([P1m, P2]), P1p], 'X(+,-)mixed')
run_complex([P4p, DS([P3, P4m]), DS([P2, P3]), DS([P1p, P2]), P1m], 'X(-,-)swap')
