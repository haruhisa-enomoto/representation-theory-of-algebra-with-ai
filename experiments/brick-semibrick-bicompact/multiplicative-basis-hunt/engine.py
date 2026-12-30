"""Exact F_p engine for two-term presentations over a basic algebra with a multiplicative basis.

The algebra is given by vertices 0..r-1 and a basis in which every product of two
basis elements is a basis element or zero (path bases of monomial algebras, and
their quotients by identifications of parallel paths).

Conventions (as in the earlier probe gen.py, whose corank map is reused):
  A[i][j] = e_i A e_j has basis the classes of paths from j to i,
  the product of b in A[i2][i] and t in A[i][j] is "t followed by b" in A[i2][j].
  A weight g in Z^r has the general presentation f: P^- -> P^+ with
  f_ij in A[i][j] (x) Mat(g_i x -g_j) for g_i>0>g_j.
  e(f,f') = dim Hom(f,f'[1]) = corank of (a,b) |-> a f - f' b.
Ranks are exact over F_p, p = 2^31-1, at random points.  Corank zero at a point
certifies generic corank zero over F_p.  Positive corank at one point is evidence only;
certify.py turns a recorded uncovered weight into an exact certificate.
"""
import itertools
import numpy as np

PR = 2**31 - 1


def rank_mod(M):
    """exact rank over F_PR (destroys M)"""
    if M.size == 0:
        return 0
    if M.shape[0] > M.shape[1]:
        M = np.ascontiguousarray(M.T)
    nr, nc = M.shape
    r = 0
    for c in range(nc):
        if r == nr:
            break
        nz = np.nonzero(M[r:, c])[0]
        if len(nz) == 0:
            continue
        i = r + nz[0]
        if i != r:
            M[[r, i]] = M[[i, r]]
        inv = pow(int(M[r, c]), PR - 2, PR)
        M[r, c:] = (M[r, c:] * inv) % PR
        rows = r + 1 + np.nonzero(M[r + 1:, c])[0]
        if len(rows):
            M[rows, c:] = (M[rows, c:] - M[rows, c][:, None] * M[r, c:][None, :]) % PR
        r += 1
    return r


def lincomb(M, F, axis_t):
    """sum_t M[..t..] * F[t] modulo PR, with M indexed (b,t,u) if axis_t == 1 and (t,b,u) if axis_t == 0.
    Structure constants 0/1 allow one exact integer contraction.  For general constants every product
    is reduced before it is added, since a sum of three products of residues can exceed 63 bits."""
    if int(M.max(initial=0)) <= 1:
        return (np.einsum('btu,tpq->bupq', M, F) if axis_t == 1 else np.einsum('tbu,tpq->bupq', M, F)) % PR
    nb = M.shape[0] if axis_t == 1 else M.shape[1]
    G = np.zeros((nb, M.shape[2]) + F.shape[1:], dtype=np.int64)
    for t in range(F.shape[0]):
        m = M[:, t, :] if axis_t == 1 else M[t]
        if m.any():
            G = (G + (m[:, :, None, None] * F[t][None, None]) % PR) % PR
    return G


class Algebra:
    """basis: dict (i,j) -> list of labels; mult(i2,i,j,b,t) -> index in basis[(i2,j)] or None"""

    def __init__(self, r, blocks, table, seed=20261125):
        self.r = r
        self.dim = {(i, j): blocks[i][j] for i in range(r) for j in range(r)}
        # table[(i2,i,j)] = list of (beta, t, u) with B[i2,i][beta]*B[i,j][t] = B[i2,j][u]
        self.table = table
        self.M = {}
        for i2 in range(r):
            for i in range(r):
                for j in range(r):
                    M = np.zeros((self.dim[i2, i], self.dim[i, j], self.dim[i2, j]), dtype=np.int64)
                    for (b, t, u) in table.get((i2, i, j), ()):
                        M[b, t, u] = 1
                    self.M[i2, i, j] = M
        self.rng = np.random.default_rng(seed)
        self.cache = {}
        self.rig = {}
        self.ecache = {}
        self.ncalls = 0

    def total_dim(self):
        return sum(self.dim.values())

    def cartan(self):
        return [[self.dim[i, j] for j in range(self.r)] for i in range(self.r)]

    def point(self, g):
        if g not in self.cache:
            f = {}
            for i in range(self.r):
                for j in range(self.r):
                    if g[i] > 0 and g[j] < 0 and self.dim[i, j]:
                        f[i, j] = self.rng.integers(0, PR, size=(self.dim[i, j], g[i], -g[j]), dtype=np.int64)
            self.cache[g] = f
        return self.cache[g]

    def emat(self, g, gp):
        r = self.r
        f, fp = self.point(g), self.point(gp)
        plus = [i for i in range(r) if g[i] > 0]
        minus = [j for j in range(r) if g[j] < 0]
        plusp = [i for i in range(r) if gp[i] > 0]
        minusp = [j for j in range(r) if gp[j] < 0]
        tgt = {}
        nt = 0
        for i2 in plusp:
            for j in minus:
                sz = self.dim[i2, j] * gp[i2] * (-g[j])
                tgt[i2, j] = (nt, sz)
                nt += sz
        if nt == 0:
            return None, 0
        rows = []
        for i2 in plusp:
            for i in plus:
                da = self.dim[i2, i]
                if not da:
                    continue
                blockrows = np.zeros((da, gp[i2], g[i], nt), dtype=np.int64)
                for j in minus:
                    if (i, j) not in f or not self.dim[i2, j]:
                        continue
                    M = self.M[i2, i, j]
                    F = f[i, j]
                    G = lincomb(M, F, 1)                       # (beta,u,p,q)
                    st, sz = tgt[i2, j]
                    view = blockrows[:, :, :, st:st + sz].reshape(da, gp[i2], g[i], self.dim[i2, j], gp[i2], -g[j])
                    for p2 in range(gp[i2]):
                        view[:, p2, :, :, p2, :] = np.transpose(G, (0, 2, 1, 3))
                rows.append(blockrows.reshape(-1, nt))
        for j2 in minusp:
            for j in minus:
                db = self.dim[j2, j]
                if not db:
                    continue
                blockrows = np.zeros((db, -gp[j2], -g[j], nt), dtype=np.int64)
                for i2 in plusp:
                    if (i2, j2) not in fp or not self.dim[i2, j]:
                        continue
                    M = self.M[i2, j2, j]
                    Fp = fp[i2, j2]
                    G = lincomb(M, Fp, 0)                      # (beta,u,p2,r)
                    st, sz = tgt[i2, j]
                    view = blockrows[:, :, :, st:st + sz].reshape(db, -gp[j2], -g[j], self.dim[i2, j], gp[i2], -g[j])
                    for q in range(-g[j]):
                        view[:, :, q, :, :, q] = (-np.transpose(G, (0, 3, 1, 2))) % PR
                rows.append(blockrows.reshape(-1, nt))
        if not rows:
            return np.zeros((0, nt), dtype=np.int64), nt
        return np.concatenate(rows, axis=0), nt

    def e(self, g, gp):
        key = (g, gp)
        if key not in self.ecache:
            M, nt = self.emat(g, gp)
            self.ncalls += 1
            self.ecache[key] = 0 if nt == 0 else nt - rank_mod(M)
        return self.ecache[key]

    def rigid(self, g):
        return self.e(g, g) == 0

    def compatible(self, g, gp):
        return self.e(g, gp) == 0 and self.e(gp, g) == 0


def primitive(g):
    return any(g) and np.gcd.reduce([abs(a) for a in g if a]) == 1


def sign_coherent(vecs):
    r = len(vecs[0])
    for i in range(r):
        if any(v[i] > 0 for v in vecs) and any(v[i] < 0 for v in vecs):
            return False
    return True


def close_fan(A, max_ch=300, K=10, norm_cap=24):
    """mutation closure of the two-term silting fan from the chamber of the projectives.
    Across a wall with rays `others` and third ray v, take the first weight
    sum(coef*others) - v, in increasing coefficient sum, that is rigid and compatible."""
    r = A.r
    start = frozenset(tuple(1 if a == b else 0 for a in range(r)) for b in range(r))
    seen = {start}
    queue = [start]
    rays = set(start)
    open_walls = []
    wallcount = {}
    while queue:
        ch = queue.pop(0)
        for v in ch:
            others = [x for x in ch if x != v]
            found = None
            for tot in range(0, K + 1):
                for coef in itertools.product(range(tot + 1), repeat=r - 1):
                    if sum(coef) != tot:
                        continue
                    vp = tuple(sum(c * o[t] for c, o in zip(coef, others)) - v[t] for t in range(r))
                    if vp == v or not any(vp) or max(abs(t) for t in vp) > norm_cap:
                        continue
                    if not sign_coherent(others + [vp]):
                        continue
                    if not A.rigid(vp):
                        continue
                    if all(A.compatible(vp, o) for o in others):
                        found = vp
                        break
                if found:
                    break
            if not found:
                open_walls.append((tuple(others), v))
                continue
            rays.add(found)
            nch = frozenset(others + [found])
            if nch not in seen:
                seen.add(nch)
                queue.append(nch)
                if len(seen) >= max_ch:
                    return dict(closed=False, reason='cap', chambers=len(seen), rays=sorted(rays),
                                open_walls=open_walls)
    return dict(closed=not open_walls, reason='done', chambers=len(seen), rays=sorted(rays),
                open_walls=open_walls, chamber_list=[sorted(c) for c in seen])


def box_weights(r, X):
    ws = [g for g in itertools.product(range(-X, X + 1), repeat=r) if primitive(g)]
    ws.sort(key=lambda g: (max(map(abs, g)), sum(map(abs, g)), g))
    return ws


def box_failures(A, X, stop=1, skip=0):
    out = []
    for g in box_weights(A.r, X):
        if max(map(abs, g)) <= skip:
            continue
        if all(a >= 0 for a in g) or all(a <= 0 for a in g):
            continue
        if not A.rigid(g):
            out.append(g)
            if len(out) >= stop:
                break
    return out


def fresh_corank(A, g, seed):
    """corank of the self-extension map of g at a fresh random point (independent of the cached one)"""
    saved_rng, saved_cache = A.rng, A.cache
    A.rng, A.cache = np.random.default_rng(seed), {}
    try:
        M, nt = A.emat(g, g)
        return 0 if nt == 0 else nt - rank_mod(M)
    finally:
        A.rng, A.cache = saved_rng, saved_cache


def tits(A, g):
    """Full Euler form chi(g,g) = sum g_a g_b dim Hom(P_a,P_b), kept in the output records.
    It is NOT a certificate: chi(g,g) = orbit_form(g) - dim Hom(P^+,P^-), and a rigid weight can have
    chi(g,g) <= 0 (the weight (1,-1) of the Kronecker algebra).  Use orbit_form."""
    return int(sum(g[a] * g[b] * A.dim[b, a] for a in range(A.r) for b in range(A.r)))


def orbit_form(cartan, g):
    """q(g) = dim End(P^-) + dim End(P^+) - dim Hom(P^-,P^+), from the matrix cartan[i][j] = dim e_i A e_j.
    The group Aut(P^-) x Aut(P^+) acts on Hom(P^-,P^+) with the scalars acting trivially, so a dense
    orbit needs q(g) >= 1.  Hence q(g) <= 0 is an exact certificate, over every field, that g is not rigid."""
    r = len(g)
    plus = [i for i in range(r) if g[i] > 0]
    minus = [j for j in range(r) if g[j] < 0]
    return int(sum(g[a] * g[b] * cartan[a][b] for a in plus for b in plus)
               + sum(g[a] * g[b] * cartan[a][b] for a in minus for b in minus)
               - sum(g[i] * (-g[j]) * cartan[i][j] for i in plus for j in minus))


def witness_record(A, g):
    c = [A.e(g, g)] + [fresh_corank(A, g, 1000 + k) for k in range(2)]
    return dict(witness=list(g), coranks=c, tits=tits(A, g))


def euler_ok(res, r):
    if r != 3:
        return True
    return len(res['rays']) - res['chambers'] // 2 == 2 and res['chambers'] % 2 == 0


STAGES = (  # (box bound before the closure, closure caps)
    (2, dict(max_ch=80, norm_cap=10, K=8)),
    (4, dict(max_ch=400, norm_cap=30, K=12)),
)
FINAL_BOX = 6


def classify(A, stages=STAGES, final_box=FINAL_BOX):
    """Staged decision.  'finite': the mutation closure of the fan from the projective chamber is
    complete (exact over F_p).  'E-infinite': some primitive weight in the stated box has positive
    corank at three independent random points (evidence; see certify.py for exact certificates).
    'CANDIDATE': neither within the stated bounds."""
    skip = 0
    last = None
    for X, caps in stages:
        f = box_failures(A, X, skip=skip)
        if f:
            w = witness_record(A, f[0])
            if min(w['coranks']) == 0:
                return dict(status='INCONSISTENT', **w)
            return dict(status='E-infinite', box=X, **w, **({} if last is None else dict(
                chambers=last['chambers'], reason=last['reason'])))
        skip = X
        res = close_fan(A, **caps)
        if res['closed']:
            return dict(status='finite', chambers=res['chambers'], nrays=len(res['rays']),
                        euler=euler_ok(res, A.r), box=X,
                        maxray=max(res['rays'], key=lambda t: sum(map(abs, t))))
        last = res
    f = box_failures(A, final_box, skip=skip)
    if f:
        w = witness_record(A, f[0])
        if min(w['coranks']) == 0:
            return dict(status='INCONSISTENT', **w)
        return dict(status='E-infinite', box=final_box, chambers=last['chambers'], reason=last['reason'], **w)
    return dict(status='CANDIDATE', box=final_box, reason=last['reason'], chambers=last['chambers'],
                open_walls=last['open_walls'][:3],
                maxray=max(last['rays'], key=lambda t: sum(map(abs, t))))


def monomial_algebra(arrows, paths, r=3, classes=None, seed=20261125):
    """arrows: list of (s,t); paths: iterable of tuples of arrow indices (length>=2), factor closed.
    classes: optional dict path -> representative path (identification of parallel paths);
    the caller is responsible for the identification being a congruence."""
    allp = [()] * 0
    basis = {(i, j): [] for i in range(r) for j in range(r)}
    index = {}
    def rep(p):
        return classes.get(p, p) if classes else p
    for v in range(r):
        index[('e', v)] = (v, v, 0)
        basis[v, v].append(('e', v))
    plist = [(a,) for a in range(len(arrows))] + [tuple(p) for p in paths]
    for p in plist:
        if rep(p) != p:
            continue
        s = arrows[p[0]][0]
        t = arrows[p[-1]][1]
        index[p] = (t, s, len(basis[t, s]))
        basis[t, s].append(p)
    pset = set(plist)
    table = {}
    for (i2, i) in basis:
        for (i_, j) in basis:
            if i_ != i:
                continue
            ent = []
            for bi, b in enumerate(basis[i2, i]):
                for ti, t in enumerate(basis[i, j]):
                    if b[0] == 'e' if isinstance(b[0], str) else False:
                        u = t
                    elif t[0] == 'e' if isinstance(t[0], str) else False:
                        u = b
                    else:
                        u = t + b
                        if u not in pset:
                            continue
                        u = rep(u)
                    ent.append((bi, ti, index[u][2]))
            table[i2, i, j] = ent
    blocks = [[len(basis[i, j]) for j in range(r)] for i in range(r)]
    A = Algebra(r, blocks, table, seed=seed)
    A.basis = basis
    return A


if __name__ == '__main__':
    # sanity values: A2 has 5 chambers, linear A3 has 14, k^3 has 8, Kronecker is uncovered at (1,-1) or (-1,1)
    A2 = monomial_algebra([(0, 1)], [], r=2)
    print('A2', classify(A2))
    A3 = monomial_algebra([(0, 1), (1, 2)], [(0, 1)], r=3)
    print('A3', A3.cartan(), classify(A3))
    S3 = monomial_algebra([], [], r=3)
    print('semisimple', classify(S3))
    Kr = monomial_algebra([(0, 1), (0, 1)], [], r=2)
    print('Kronecker', classify(Kr))
    # A3 with rad^2=0
    A3r = monomial_algebra([(0, 1), (1, 2)], [], r=3)
    print('A3 rad2=0', classify(A3r))
    # oriented 3-cycle rad^2=0 and rad^3=0
    C3 = monomial_algebra([(0, 1), (1, 2), (2, 0)], [], r=3)
    print('C3 rad2', classify(C3))
    C3b = monomial_algebra([(0, 1), (1, 2), (2, 0)], [(0, 1), (1, 2), (2, 0)], r=3)
    print('C3 rad3', classify(C3b))
