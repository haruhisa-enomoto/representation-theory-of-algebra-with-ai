"""General rank-r engine over F_PR for a basic algebra given as a matrix algebra.

Input: block sizes d=(d_1..d_r) and generator matrices (size n=sum d), each
supported in one block (i,j) (rows block i, columns block j).  The category
has objects 1..r, Hom(j,i)=A_ij = e_i A e_j, composition = matrix product.
A two-term object at g in Z^r is f: P^- -> P^+ with f_ij in A_ij (x) Mat(n_i x n_j),
i in supp g^+, j in supp g^-.  e(f,f') = dim Hom(f,f'[1])
  = dim coker[(a,b) |-> a f - f' b],  a: P^+ -> P'^+,  b: P^- -> P'^-.
Ranks are exact over F_PR at random points (evidence for the generic value;
e=0 at a point certifies generic e=0 over F_PR).
"""
import itertools
import numpy as np
from probe import PR, rank, span_basis

rng = np.random.default_rng(20261123)


def mulmod(A, B):
    return np.array((A.astype(object) @ B.astype(object)) % PR, dtype=np.int64)


class Algebra:
    def __init__(self, d, gens):
        self.d = tuple(d)
        self.r = len(d)
        self.n = sum(d)
        off = np.cumsum((0,) + self.d)
        self.off = off
        n = self.n
        idem = []
        for i in range(self.r):
            e = np.zeros((n, n), dtype=np.int64)
            for t in range(off[i], off[i + 1]):
                e[t, t] = 1
            idem.append(e)
        gens = [np.asarray(g).astype(np.int64) % PR for g in gens]
        # nonunital closure of gens, then add idempotents
        basis = span_basis(gens)
        while True:
            mats = [b.reshape(n, n) for b in basis]
            new = list(mats) + [mulmod(a, b) for a in mats for b in mats]
            nb = span_basis(new)
            if len(nb) == len(basis):
                break
            basis = nb
        self.radical_dim = len(basis)
        mats = [b.reshape(n, n) for b in basis]
        # block decomposition (generators are block-homogeneous, so the span is block-graded)
        self.B = {}
        for i in range(self.r):
            for j in range(self.r):
                blk = []
                for m in mats:
                    z = np.zeros_like(m)
                    z[off[i]:off[i + 1], off[j]:off[j + 1]] = m[off[i]:off[i + 1], off[j]:off[j + 1]]
                    blk.append(z)
                if i == j:
                    blk.append(idem[i])
                bb = span_basis(blk) if blk else []
                self.B[i, j] = [b.reshape(n, n) for b in bb]
        self.dim = {k: len(v) for k, v in self.B.items()}
        # pivots for coordinate extraction (span_basis returns reduced echelon rows)
        self.piv = {}
        for k, v in self.B.items():
            self.piv[k] = [int(np.nonzero(b.flatten())[0][0]) for b in v]
        # structure constants M[i2,i,j][beta,t,u]: B[i2,i][beta] * B[i,j][t] = sum_u M b_u
        self.M = {}
        for i2 in range(self.r):
            for i in range(self.r):
                for j in range(self.r):
                    M = np.zeros((self.dim[i2, i], self.dim[i, j], self.dim[i2, j]), dtype=np.int64)
                    for bi, b in enumerate(self.B[i2, i]):
                        for ti, t in enumerate(self.B[i, j]):
                            prod = mulmod(b, t).flatten()
                            M[bi, ti, :] = prod[self.piv[i2, j]] if self.piv[i2, j] else 0
                    self.M[i2, i, j] = M
        self.cache = {}

    def check_graded(self):
        """sanity: total dimension equals sum of block dimensions"""
        return sum(self.dim.values()) == self.radical_dim + self.r

    def point(self, g):
        if g not in self.cache:
            f = {}
            for i in range(self.r):
                for j in range(self.r):
                    if g[i] > 0 and g[j] < 0 and self.dim[i, j]:
                        f[i, j] = rng.integers(0, PR, size=(self.dim[i, j], g[i], -g[j]), dtype=np.int64)
            self.cache[g] = f
        return self.cache[g]

    def emat(self, g, gp):
        r = self.r
        f, fp = self.point(g), self.point(gp)
        plus = [i for i in range(r) if g[i] > 0]
        minus = [j for j in range(r) if g[j] < 0]
        plusp = [i for i in range(r) if gp[i] > 0]
        minusp = [j for j in range(r) if gp[j] < 0]
        # target blocks (i2 in plusp, j in minus): shape (dim, gp[i2], -g[j])
        tgt = {}
        nt = 0
        for i2 in plusp:
            for j in minus:
                sz = self.dim[i2, j] * gp[i2] * (-g[j])
                tgt[i2, j] = (nt, sz)
                nt += sz
        if nt == 0:
            return np.zeros((0, 0), dtype=np.int64), 0
        rows = []
        # a-part: a[i2,i][beta,p2,p]
        for i2 in plusp:
            for i in plus:
                da = self.dim[i2, i]
                if not da:
                    continue
                blockrows = np.zeros((da, gp[i2], g[i], nt), dtype=np.int64)
                for j in minus:
                    if (i, j) not in f or not self.dim[i2, j]:
                        continue
                    M = self.M[i2, i, j]                      # (beta,t,u)
                    F = f[i, j]                                # (t,p,q)
                    G = np.zeros((da, self.dim[i2, j], g[i], -g[j]), dtype=np.int64)
                    for t in range(F.shape[0]):
                        G = (G + M[:, t, :, None, None] * F[t][None, None]) % PR   # (beta,u,p,q)
                    st, sz = tgt[i2, j]
                    view = blockrows[:, :, :, st:st + sz].reshape(da, gp[i2], g[i], self.dim[i2, j], gp[i2], -g[j])
                    for p2 in range(gp[i2]):
                        view[:, p2, :, :, p2, :] = np.transpose(G, (0, 2, 1, 3))  # (beta,p,u,q)
                rows.append(blockrows.reshape(-1, nt))
        # b-part: b[j2,j][beta,r,q], contributes -(f' b)[i2,j][u,p2,q]
        for j2 in minusp:
            for j in minus:
                db = self.dim[j2, j]
                if not db:
                    continue
                blockrows = np.zeros((db, -gp[j2], -g[j], nt), dtype=np.int64)
                for i2 in plusp:
                    if (i2, j2) not in fp or not self.dim[i2, j]:
                        continue
                    M = self.M[i2, j2, j]                     # (t,beta,u)
                    Fp = fp[i2, j2]                            # (t,p2,r)
                    G = np.zeros((db, self.dim[i2, j], gp[i2], -gp[j2]), dtype=np.int64)
                    for t in range(Fp.shape[0]):
                        G = (G + M[t][:, :, None, None] * Fp[t][None, None]) % PR  # (beta,u,p2,r)
                    st, sz = tgt[i2, j]
                    view = blockrows[:, :, :, st:st + sz].reshape(db, -gp[j2], -g[j], self.dim[i2, j], gp[i2], -g[j])
                    for q in range(-g[j]):
                        view[:, :, q, :, :, q] = (-np.transpose(G, (0, 3, 1, 2))) % PR  # (beta,r,u,p2)
                rows.append(blockrows.reshape(-1, nt))
        if nt == 0:
            return np.zeros((0, 0), dtype=np.int64), 0
        if not rows:
            return np.zeros((0, nt), dtype=np.int64), nt
        return np.concatenate(rows, axis=0), nt

    def e(self, g, gp):
        M, nt = self.emat(g, gp)
        return nt - rank(M)

    def rigid(self, g):
        return self.e(g, g) == 0

    def compatible(self, g, gp):
        return self.e(g, gp) == 0 and self.e(gp, g) == 0


def primitive(g):
    return any(g) and np.gcd.reduce([abs(a) for a in g if a]) == 1


def close_fan(A, max_ch=400, K=10, norm_cap=30):
    """mutation closure of the whole two-term silting fan from the chamber of A"""
    r = A.r
    start = frozenset(tuple(1 if a == b else 0 for a in range(r)) for b in range(r))
    seen = {start}
    queue = [start]
    rays = set(start)
    open_walls = []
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
                open_walls=open_walls)


def box_failures(A, X, stop=1):
    out = []
    rngs = sorted(itertools.product(range(-X, X + 1), repeat=A.r), key=lambda g: (max(map(abs, g)), sum(map(abs, g))))
    for g in rngs:
        if not primitive(g):
            continue
        if not A.rigid(g):
            out.append(g)
            if len(out) >= stop:
                break
    return out


def classify(A, Xpre=2, Xpost=4, max_ch=400, norm_cap=30):
    f = box_failures(A, Xpre)
    if f:
        return dict(status='E-infinite', witness=f[0])
    res = close_fan(A, max_ch=max_ch, norm_cap=norm_cap)
    if res['closed']:
        return dict(status='finite', chambers=res['chambers'], nrays=len(res['rays']),
                    maxray=max(res['rays'], key=lambda t: sum(map(abs, t))))
    f = box_failures(A, Xpost)
    return dict(status='E-infinite' if f else 'CANDIDATE', witness=f[:1], reason=res['reason'],
                chambers=res['chambers'], open_walls=res['open_walls'][:3],
                maxray=max(res['rays'], key=lambda t: sum(map(abs, t))))


def unit(n, p, q):
    E = np.zeros((n, n), dtype=np.int64)
    E[p, q] = 1
    return E


if __name__ == '__main__':
    # sanity: path algebras.  A2 (5 chambers), Kronecker (E-infinite at (1,-1) or (-1,1)),
    # A3 linear (14 chambers), A1xA1xA1 (8 chambers)
    A2 = Algebra((1, 1), [unit(2, 1, 0)])
    print('A2', classify(A2))
    Kr = Algebra((1, 2), [unit(3, 1, 0), unit(3, 2, 0)])
    print('Kronecker', classify(Kr))
    A3 = Algebra((1, 1, 1), [unit(3, 1, 0), unit(3, 2, 1)])
    print('A3', A3.dim, classify(A3))
    S3 = Algebra((1, 1, 1), [])
    print('semisimple', classify(S3))
