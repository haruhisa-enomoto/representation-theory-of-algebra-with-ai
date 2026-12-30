"""Small-characteristic version of engine.py: exact arithmetic in GF(p^k) by discrete logarithms.

Field elements are stored by their logarithm to the base of the root x of the Conway polynomial
(the model used by GAP and by the QPA engine), with the value Z = q-1 standing for zero.
A positive corank at one point is retested at two fresh points and the minimum is kept, since
the fields used here (about 6*10^4 elements) are much smaller than the prime field of engine.py.
"""
import numpy as np
import engine

CONWAY = {  # constant coefficient first, from qpa.Field.extension(p, k).conway_polynomial
    (2, 16): [1, 0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    (3, 10): [2, 1, 0, 0, 2, 2, 2, 0, 0, 0, 1],
    (5, 7): [3, 3, 0, 0, 0, 0, 0, 1],
}


class ZechField:
    def __init__(self, p, k, conway=None):
        conway = CONWAY[p, k] if conway is None else conway
        assert len(conway) == k + 1 and conway[k] == 1
        self.p, self.k = p, k
        q = p ** k
        self.q, self.Z, self.n = q, q - 1, q - 1
        digits = np.zeros((q - 1, k), dtype=np.int64)
        c = [1] + [0] * (k - 1)
        for i in range(q - 1):
            digits[i] = c
            t = c[k - 1]
            c = [0] + c[:-1]
            c = [(c[j] - t * conway[j]) % p for j in range(k)]
        assert c == [1] + [0] * (k - 1), 'the root of the polynomial is not primitive'
        weights = p ** np.arange(k, dtype=np.int64)
        self.exp_code = digits @ weights                     # log -> code
        self.log_of_code = np.full(q, self.Z, dtype=np.int64)
        self.log_of_code[self.exp_code] = np.arange(q - 1)
        assert len(set(self.exp_code.tolist())) == q - 1
        one_plus = digits.copy()
        one_plus[:, 0] = (one_plus[:, 0] + 1) % p
        self.zech = np.append(self.log_of_code[one_plus @ weights], self.Z)   # zech[Z] unused
        self.neg_shift = 0 if p == 2 else (q - 1) // 2
        self.digits = digits

    def random(self, rng, shape):
        return self.log_of_code[rng.integers(0, self.q, size=shape)]

    def mul(self, a, b):
        r = (a + b) % self.n
        return np.where((a == self.Z) | (b == self.Z), self.Z, r)

    def add(self, a, b):
        a, b = np.broadcast_arrays(a, b)
        az, bz = a == self.Z, b == self.Z
        d = np.where(az | bz, 0, (b - a) % self.n)
        z = self.zech[d]
        r = np.where(z == self.Z, self.Z, (a + z) % self.n)
        return np.where(az, b, np.where(bz, a, r))

    def neg(self, a):
        return np.where(a == self.Z, self.Z, (a + self.neg_shift) % self.n)

    def rank(self, M):
        """rank of a matrix given in logarithmic form (destroys M)"""
        if M.size == 0:
            return 0
        if M.shape[0] > M.shape[1]:
            M = np.ascontiguousarray(M.T)
        nr, nc = M.shape
        Z, n = self.Z, self.n
        r = 0
        for c in range(nc):
            if r == nr:
                break
            nz = np.nonzero(M[r:, c] != Z)[0]
            if len(nz) == 0:
                continue
            i = r + nz[0]
            if i != r:
                M[[r, i]] = M[[i, r]]
            piv = M[r, c]
            row = M[r, c:]
            row[:] = np.where(row == Z, Z, (row - piv) % n)
            rows = r + 1 + np.nonzero(M[r + 1:, c] != Z)[0]
            if len(rows):
                fac = self.neg(M[rows, c])
                M[rows, c:] = self.add(M[rows, c:], self.mul(fac[:, None], row[None, :]))
            r += 1
        return r

    def coefficients(self, a):
        """polynomial-basis coefficients of an element given by its logarithm"""
        return [0] * self.k if a == self.Z else [int(t) for t in self.digits[a]]


class Algebra(engine.Algebra):
    def __init__(self, base, field, seed=20261125):
        """base: an engine.Algebra (its structure constants are 0/1 and are reused)"""
        self.r, self.dim, self.table, self.M = base.r, base.dim, base.table, base.M
        self.basis = getattr(base, 'basis', None)
        self.F = field
        self.rng = np.random.default_rng(seed)
        self.cache, self.ecache, self.ncalls = {}, {}, 0

    def point(self, g, cache=None, rng=None):
        cache = self.cache if cache is None else cache
        rng = self.rng if rng is None else rng
        if g not in cache:
            f = {}
            for i in range(self.r):
                for j in range(self.r):
                    if g[i] > 0 and g[j] < 0 and self.dim[i, j]:
                        f[i, j] = self.F.random(rng, (self.dim[i, j], g[i], -g[j]))
            cache[g] = f
        return cache[g]

    def _lin(self, M, F, axis_t):
        """sum_t M[...t...] * F[t]: M is 0/1 with index order (b,t,u) if axis_t == 1, (t,b,u) if 0"""
        Fd = self.F
        nb = M.shape[1 - axis_t] if axis_t == 1 else M.shape[1]
        nu = M.shape[2]
        G = np.full((nb, nu) + F.shape[1:], Fd.Z, dtype=np.int64)
        for t in range(F.shape[0]):
            m = M[:, t, :] if axis_t == 1 else M[t]
            if not m.any():
                continue
            term = np.where(m[:, :, None, None] == 1, F[t][None, None], Fd.Z)
            G = Fd.add(G, term)
        return G

    def emat(self, g, gp, f=None, fp=None):
        r, Fd = self.r, self.F
        f = self.point(g) if f is None else f
        fp = self.point(gp) if fp is None else fp
        plus = [i for i in range(r) if g[i] > 0]
        minus = [j for j in range(r) if g[j] < 0]
        plusp = [i for i in range(r) if gp[i] > 0]
        minusp = [j for j in range(r) if gp[j] < 0]
        tgt, nt = {}, 0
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
                blockrows = np.full((da, gp[i2], g[i], nt), Fd.Z, dtype=np.int64)
                for j in minus:
                    if (i, j) not in f or not self.dim[i2, j]:
                        continue
                    G = self._lin(self.M[i2, i, j], f[i, j], 1)          # (beta,u,p,q)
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
                blockrows = np.full((db, -gp[j2], -g[j], nt), Fd.Z, dtype=np.int64)
                for i2 in plusp:
                    if (i2, j2) not in fp or not self.dim[i2, j]:
                        continue
                    G = self._lin(self.M[i2, j2, j], fp[i2, j2], 0)      # (beta,u,p2,r)
                    st, sz = tgt[i2, j]
                    view = blockrows[:, :, :, st:st + sz].reshape(db, -gp[j2], -g[j], self.dim[i2, j], gp[i2], -g[j])
                    for q in range(-g[j]):
                        view[:, :, q, :, :, q] = Fd.neg(np.transpose(G, (0, 3, 1, 2)))
                rows.append(blockrows.reshape(-1, nt))
        if not rows:
            return np.full((0, nt), Fd.Z, dtype=np.int64), nt
        return np.concatenate(rows, axis=0), nt

    def corank_at(self, g, gp, seed=None):
        if seed is None:
            M, nt = self.emat(g, gp)
        else:
            rng, cache = np.random.default_rng(seed), {}
            f = self.point(g, cache, rng)
            fp = f if gp == g else self.point(gp, cache, rng)
            M, nt = self.emat(g, gp, f, fp)
        self.ncalls += 1
        return 0 if nt == 0 else nt - self.F.rank(M)

    def e(self, g, gp):
        key = (g, gp)
        if key not in self.ecache:
            c = self.corank_at(g, gp)
            s = 0
            while c > 0 and s < 2:
                s += 1
                c = min(c, self.corank_at(g, gp, seed=(hash(key) % 10**6) * 10 + s))
            self.ecache[key] = c
        return self.ecache[key]


def witness_record(A, g):
    c = [A.e(g, g)] + [A.corank_at(g, g, seed=5000 + k) for k in range(3)]
    return dict(witness=list(g), coranks=c, tits=engine.tits(A, g))


def classify(A, stages=engine.STAGES, final_box=engine.FINAL_BOX):
    """same staged decision as engine.classify, over the field of A"""
    skip, last = 0, None
    for X, caps in stages:
        f = engine.box_failures(A, X, skip=skip)
        if f:
            w = witness_record(A, f[0])
            st = 'E-infinite' if min(w['coranks']) > 0 else 'INCONSISTENT'
            return dict(status=st, box=X, **w, **({} if last is None else dict(chambers=last['chambers'], reason=last['reason'])))
        skip = X
        res = engine.close_fan(A, **caps)
        if res['closed']:
            return dict(status='finite', chambers=res['chambers'], nrays=len(res['rays']),
                        euler=engine.euler_ok(res, A.r), box=X,
                        maxray=max(res['rays'], key=lambda t: sum(map(abs, t))))
        last = res
    f = engine.box_failures(A, final_box, skip=skip)
    if f:
        w = witness_record(A, f[0])
        st = 'E-infinite' if min(w['coranks']) > 0 else 'INCONSISTENT'
        return dict(status=st, box=final_box, chambers=last['chambers'], reason=last['reason'], **w)
    return dict(status='CANDIDATE', box=final_box, reason=last['reason'], chambers=last['chambers'],
                open_walls=last['open_walls'][:3], maxray=max(last['rays'], key=lambda t: sum(map(abs, t))))


if __name__ == '__main__':
    import sys, time
    for (p, k) in ((2, 16), (3, 10), (5, 7)):
        t = time.time()
        Fd = ZechField(p, k)
        # field axioms on random samples
        rng = np.random.default_rng(1)
        a, b, c = (Fd.random(rng, 2000) for _ in range(3))
        assert (Fd.mul(a, Fd.add(b, c)) == Fd.add(Fd.mul(a, b), Fd.mul(a, c))).all()
        assert (Fd.add(a, Fd.neg(a)) == Fd.Z).all() and (Fd.add(Fd.add(a, b), c) == Fd.add(a, Fd.add(b, c))).all()
        print('GF(%d^%d)' % (p, k), 'tables', round(time.time() - t, 2), 's')
        for name, (arrows, paths, r) in dict(A2=([(0, 1)], [], 2), A3=([(0, 1), (1, 2)], [(0, 1)], 3),
                                             Kronecker=([(0, 1), (0, 1)], [], 2),
                                             C3rad3=([(0, 1), (1, 2), (2, 0)], [(0, 1), (1, 2), (2, 0)], 3)).items():
            A = Algebra(engine.monomial_algebra(arrows, paths, r=r), Fd)
            res = classify(A)
            print('  ', name, {k_: res[k_] for k_ in res if k_ in ('status', 'chambers', 'witness', 'coranks')})
