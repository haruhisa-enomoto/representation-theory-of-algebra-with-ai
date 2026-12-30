"""Bounded diagnostic for the two-spoke orthant of B(S;H1,H2).

S = k1 + N, N a subalgebra of strictly lower triangular (h1+h2)x(h1+h2)
block-diagonal matrices.  An object at g=(x,m1,m2) is a pair of matrices
F_i : k^{m_i} -> H_i (x) V, V=k^x, with GL_{m_i} and GL_x(S) acting.
e(F,F') = dim coker[(gamma in S(x)Hom(V',V), a_i in Hom(M_i',M_i))
                     |-> rho_i(gamma) F'_i - F_i a_i].
All ranks are floating SVD ranks at random integer points (evidence only).
"""
import itertools, sys, json
import numpy as np

rng = np.random.default_rng(20261123)
PR = 2147483647            # 2^31-1; all arithmetic is exact in F_PR


def rank(M):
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


class Problem:
    def __init__(self, h1, h2, basis):
        self.h = (h1, h2)
        self.basis = basis                      # list of (h1+h2)^2 matrices, basis[0]=I
        basis = [np.asarray(b).astype(np.int64) % PR for b in basis]
        self.basis = basis
        self.blocks = [[b[:h1, :h1] for b in basis], [b[h1:, h1:] for b in basis]]
        self.s = len(basis)
        self.cache = {}

    def point(self, g):
        if g not in self.cache:
            x, m1, m2 = g
            self.cache[g] = [rng.integers(0, PR, size=(self.h[i], x, m), dtype=np.int64)
                             for i, m in enumerate((m1, m2))]
        return self.cache[g]

    def emat(self, g, gp):
        """matrix of the map whose cokernel is e(F_g, F_gp)"""
        x, m = g[0], g[1:]
        xp, mp = gp[0], gp[1:]
        F, Fp = self.point(g), self.point(gp)
        rows = sum(self.h[i] * x * mp[i] for i in range(2))
        cols = self.s * x * xp + sum(m[i] * mp[i] for i in range(2))
        M = np.zeros((rows, cols), dtype=np.int64)
        r0 = 0
        c_a = self.s * x * xp
        for i in range(2):
            hi = self.h[i]
            nr = hi * x * mp[i]
            if nr:
                blk = M[r0:r0 + nr].reshape(hi, x, mp[i], cols)
                for si, sm in enumerate(self.blocks[i]):
                    T = np.zeros((hi, xp, mp[i]), dtype=np.int64)  # sm @ Fp[i] mod PR
                    for b in range(hi):
                        T = (T + sm[:, b][:, None, None] * Fp[i][b][None]) % PR
                    for v in range(x):
                        c = si * x * xp + v * xp
                        # column (si,v,w): rows (a,v,j) value T[a,w,j]
                        blk[:, v, :, c:c + xp] = np.transpose(T, (0, 2, 1))
                # a_i = E_{l,j}: rows (a,v,j) value -F[a,v,l]
                for l in range(m[i]):
                    for j in range(mp[i]):
                        blk[:, :, j, c_a + l * mp[i] + j] = (-F[i][:, :, l]) % PR
            r0 += nr
            c_a += m[i] * mp[i]
        return M

    def e(self, g, gp):
        M = self.emat(g, gp)
        return M.shape[0] - rank(M)

    def rigid(self, g):
        return self.e(g, g) == 0

    def compatible(self, g, gp):
        return self.e(g, gp) == 0 and self.e(gp, g) == 0


def primitive(g):
    return np.gcd.reduce([abs(a) for a in g if a]) == 1 if any(g) else False


def box_failures(P, X, stop=1):
    """primitive g with 1<=x<=X, 0<=m_i<=h_i x, generic presentation not rigid"""
    out = []
    for x in range(1, X + 1):
        for m1 in range(0, P.h[0] * x + 1):
            for m2 in range(0, P.h[1] * x + 1):
                g = (x, m1, m2)
                if not primitive(g):
                    continue
                if not P.rigid(g):
                    out.append(g)
                    if len(out) >= stop:
                        return out
    return out


def close_chambers(P, max_ch=400, K=12, norm_cap=40):
    """mutation closure of the orthant starting from (P_k[1],P_i,P_j)"""
    top = (1, P.h[0], P.h[1])
    start = frozenset([top, (0, 1, 0), (0, 0, 1)])
    if not (P.rigid(top) and P.compatible(top, (0, 1, 0)) and P.compatible(top, (0, 0, 1))):
        return dict(closed=False, reason='start', chambers=0, rays=[top], open_walls=[])
    seen = {start}
    queue = [start]
    open_walls = []
    rays = set(start)
    while queue:
        ch = queue.pop(0)
        for v in ch:
            u, w = [r for r in ch if r != v]
            if any(u[c] == 0 and w[c] == 0 for c in range(3)):
                continue                                    # boundary wall
            found = None
            for tot in range(0, K + 1):
                for a in range(tot + 1):
                    b = tot - a
                    vp = tuple(a * u[c] + b * w[c] - v[c] for c in range(3))
                    if min(vp) < 0 or vp == v or not any(vp):
                        continue
                    if max(vp) > norm_cap:
                        continue
                    if not P.rigid(vp):
                        continue
                    if P.compatible(vp, u) and P.compatible(vp, w):
                        found = vp
                        break
                if found:
                    break
            if not found:
                open_walls.append((u, w, v))
                continue
            rays.add(found)
            nch = frozenset([u, w, found])
            if nch not in seen:
                seen.add(nch)
                queue.append(nch)
                if len(seen) >= max_ch:
                    return dict(closed=False, reason='cap', chambers=len(seen),
                                rays=sorted(rays), open_walls=open_walls)
    return dict(closed=not open_walls, reason='done', chambers=len(seen),
                rays=sorted(rays), open_walls=open_walls)


# ---------- enumeration of S ----------

def partitions(items):
    if not items:
        yield []
        return
    first, rest = items[0], items[1:]
    for p in partitions(rest):
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]
        yield [[first]] + p


def unit(h, r, c):
    E = np.zeros((h, h), dtype=np.int64)
    E[r, c] = 1
    return E


def span_basis(mats, p=PR):
    """echelon basis mod p of the span; returns list of flattened int tuples"""
    rows = [m.flatten() % p for m in mats]
    basis = []
    piv = []
    for r in rows:
        r = r.copy()
        for b, pc in zip(basis, piv):
            if r[pc]:
                r = (r - r[pc] * b) % p
        nz = np.nonzero(r)[0]
        if len(nz):
            pc = nz[0]
            r = (r * pow(int(r[pc]), p - 2, p)) % p
            for k in range(len(basis)):
                if basis[k][pc]:
                    basis[k] = (basis[k] - basis[k][pc] * r) % p
            basis.append(r)
            piv.append(pc)
    order = np.argsort(piv)
    return [basis[k] for k in order]


def generated_algebra(gens, h, p=PR):
    basis = span_basis(gens, p)
    while True:
        mats = [b.reshape(h, h) for b in basis]
        new = list(mats)
        for A in mats:
            for B in mats:
                new.append(np.array((A.astype(object) @ B.astype(object)) % p, dtype=np.int64))
        nb = span_basis(new, p)
        if len(nb) == len(basis):
            return nb
        basis = nb


def staircases(h):
    """order ideals (closed under row+1 and col-1) among cells of depth>=2"""
    cells = [(r, c) for r in range(h) for c in range(h) if r - c >= 2]
    out = set()
    for k in range(len(cells) + 1):
        for sub in itertools.combinations(cells, k):
            sset = set(sub)
            ok = all(((r + 1, c) in sset or r + 1 >= h) and ((r, c - 1) in sset or c - 1 < 0)
                     for (r, c) in sset)
            if ok:
                out.add(frozenset(sset))
    return sorted(out, key=lambda s: (len(s), sorted(s)))


def family(h1, h2, p=PR):
    h = h1 + h2
    pos = [(a + 1, a) for a in range(h1 - 1)] + [(h1 + a + 1, h1 + a) for a in range(h2 - 1)]
    seen = {}
    for part in partitions(pos):
        gens0 = [sum(unit(h, r, c) for (r, c) in blk) for blk in part]
        for I1 in staircases(h1):
            for I2 in staircases(h2):
                gens = list(gens0) + [unit(h, r, c) for (r, c) in I1] + \
                       [unit(h, h1 + r, h1 + c) for (r, c) in I2]
                N = generated_algebra(gens, h, p)
                key = tuple(tuple(int(t) for t in b) for b in N)
                if key not in seen:
                    seen[key] = dict(partition=part, I1=sorted(I1), I2=sorted(I2), dim=len(N) + 1)
    out = []
    for key, info in seen.items():
        mats = [np.eye(h, dtype=np.int64)] + [np.array(b, dtype=np.int64).reshape(h, h) for b in key]
        out.append((info, mats))
    return out


def x1_ok(P):
    for m1 in range(P.h[0] + 1):
        for m2 in range(P.h[1] + 1):
            if (m1, m2) != (0, 0) and not P.rigid((1, m1, m2)):
                return (1, m1, m2)
    return None


if __name__ == '__main__':
    h1, h2 = int(sys.argv[1]), int(sys.argv[2])
    X = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    fam = family(h1, h2)
    print(f'family ({h1},{h2}): {len(fam)} algebras', flush=True)
    for idx, (info, mats) in enumerate(fam):
        P = Problem(h1, h2, mats)
        bad = x1_ok(P)
        if bad:
            print(json.dumps(dict(idx=idx, dim=info['dim'], status='E-infinite', witness=bad)), flush=True)
            continue
        res = close_chambers(P)
        if res['closed']:
            print(json.dumps(dict(idx=idx, dim=info['dim'], status='finite', chambers=res['chambers'],
                                  nrays=len(res['rays']), partition=str(info['partition']),
                                  I1=str(info['I1']), I2=str(info['I2']))), flush=True)
            continue
        fails = box_failures(P, X)
        print(json.dumps(dict(idx=idx, dim=info['dim'],
                              status='E-infinite' if fails else 'CANDIDATE',
                              witness=fails[:1], reason=res['reason'], chambers=res['chambers'],
                              open_walls=res['open_walls'][:3], partition=str(info['partition']),
                              I1=str(info['I1']), I2=str(info['I2']),
                              maxray=max(res['rays'], key=sum))), flush=True)


