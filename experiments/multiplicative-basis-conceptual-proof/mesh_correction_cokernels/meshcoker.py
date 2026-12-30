"""Independent computation of coker D_m for periodic scalar mesh categories.

Everything is implemented from the definitions:
  * C = kQ/(r_x), r_x = sum_{a: y->x} c_{x,a} (sigma a) a, paths composed left to right.
  * U_m = (+)_{a:u->v} C_m(u,v),  V_{m+1} = (+)_x C_{m+1}(tau x, x),
  * (D_m f)_x = sum_{a:y->x} c_{x,a} ( f_{sigma a} a + (sigma a) f_a ).

Graded pieces C_m(u,v) are computed degree by degree with monomial bases
(over Z: echelon forms with unit pivots, so that the same basis is a basis
over every field; over F_p: ordinary Gaussian elimination).
"""
import itertools
import sys
import time
from collections import defaultdict


class NonUnitPivot(Exception):
    pass


class InfiniteDimensional(Exception):
    pass


# ----------------------------------------------------------------- rings
class Ring:
    def __init__(self, p=None):
        self.p = p  # None -> Z

    def norm(self, x):
        return x if self.p is None else x % self.p

    def is_unit(self, x):
        if self.p is None:
            return x in (1, -1)
        return x % self.p != 0

    def inv(self, x):
        if self.p is None:
            assert x in (1, -1)
            return x
        return pow(x, -1, self.p)

    def __repr__(self):
        return "Z" if self.p is None else "F_%d" % self.p


# --------------------------------------------------------- sparse echelon
class Echelon:
    """Reduced echelon form of a set of relation vectors (dict col->coef)."""

    def __init__(self, ring):
        self.ring = ring
        self.piv = {}       # pivot col -> row (pivot coefficient 1)
        self.pending = []

    def reduce(self, v):
        v = dict(v)
        norm = self.ring.norm
        for c in list(v.keys()):
            if c in self.piv and c in v:
                coef = v[c]
                for cc, x in self.piv[c].items():
                    nv = norm(v.get(cc, 0) - coef * x)
                    if nv == 0:
                        v.pop(cc, None)
                    else:
                        v[cc] = nv
        return v

    def add(self, v):
        v = self.reduce(v)
        if not v:
            return False
        cand = [c for c, x in v.items() if self.ring.is_unit(x)]
        if not cand:
            self.pending.append(v)
            return False
        c = max(cand)
        inv = self.ring.inv(v[c])
        norm = self.ring.norm
        v = {cc: norm(x * inv) for cc, x in v.items()}
        for c2, row in self.piv.items():
            if c in row:
                coef = row[c]
                for cc, x in v.items():
                    nv = norm(row.get(cc, 0) - coef * x)
                    if nv == 0:
                        row.pop(cc, None)
                    else:
                        row[cc] = nv
        self.piv[c] = v
        return True

    def finish(self):
        progress = True
        while self.pending and progress:
            progress = False
            pend = self.pending
            self.pending = []
            for v in pend:
                if self.add(v):
                    progress = True
        if self.pending:
            raise NonUnitPivot("no unit pivot available over Z")

    def rank(self):
        return len(self.piv)


# ------------------------------------------------------- translation quiver
class TQ:
    def __init__(self, name):
        self.name = name
        self.verts = []
        self.arrows = []          # list of (src, tgt, label)
        self.tau = {}             # vertex -> vertex (partial)
        self.sigma = {}           # arrow index -> arrow index (mate)
        self.coef = {}            # (x, arrow idx into x) -> int
        self._into = None
        self._out = None

    def finalize(self):
        self._into = defaultdict(list)
        self._out = defaultdict(list)
        for i, (s, t, lab) in enumerate(self.arrows):
            self._into[t].append(i)
            self._out[s].append(i)
        self.tau_inv = {v: x for x, v in self.tau.items()}
        self.sigma_inv = {b: a for a, b in self.sigma.items()}
        self.parallel = defaultdict(list)
        for i, (s, t, lab) in enumerate(self.arrows):
            self.parallel[(s, t)].append(i)
        self.loops = [i for i, (s, t, lab) in enumerate(self.arrows) if s == t]
        self.multi = [k for k, l in self.parallel.items() if len(l) > 1]

    def into(self, x):
        return self._into[x]

    def out(self, x):
        return self._out[x]

    def src(self, a):
        return self.arrows[a][0]

    def tgt(self, a):
        return self.arrows[a][1]

    def check(self):
        # mates are bijections tau x -> ... and meshes well formed
        for x in self.verts:
            if x in self.tau:
                tx = self.tau[x]
                mates = [self.sigma[a] for a in self.into(x)]
                assert len(set(mates)) == len(mates)
                assert sorted(mates) == sorted(self.out(tx)), (x, mates, self.out(tx))
                for a in self.into(x):
                    sa = self.sigma[a]
                    assert self.src(sa) == tx and self.tgt(sa) == self.src(a)
                    assert (x, a) in self.coef


# ---------------------------------------------------- rooted tree models
class Tree:
    """Rooted tree: vertices 0..n-1, parent[v] (parent[root] = None)."""

    def __init__(self, name, parent, autos):
        self.name = name
        self.parent = parent
        self.n = len(parent)
        self.autos = autos  # dict label -> permutation list
        self.children = defaultdict(list)
        for v, p in enumerate(parent):
            if p is not None:
                self.children[p].append(v)
        self.root = [v for v, p in enumerate(parent) if p is None][0]
        for lab, perm in autos.items():
            for v in range(self.n):
                pv = parent[v]
                if pv is None:
                    assert parent[perm[v]] is None
                else:
                    assert parent[perm[v]] == perm[pv], (lab, v)


def tree_A(n, root=None):
    parent = [None] * n
    if root is None:
        root = 0
    # path 0-1-...-(n-1), rooted at `root`
    for v in range(n):
        if v < root:
            parent[v] = v + 1
        elif v > root:
            parent[v] = v - 1
    autos = {"id": list(range(n))}
    if n % 2 == 1 and root == (n - 1) // 2:
        autos["refl"] = [n - 1 - v for v in range(n)]
    return Tree("A%d" % n, parent, autos)


def tree_D(n):
    # centre 0, short leaves 1,2, long arm 3..n-1
    parent = [None, 0, 0] + [0] + [v - 1 for v in range(4, n)]
    autos = {"id": list(range(n))}
    if n == 4:
        autos["swap12"] = [0, 2, 1, 3]
        autos["cyc123"] = [0, 2, 3, 1]      # 1->2->3->1
        autos["cyc132"] = [0, 3, 1, 2]      # 1->3->2->1
    else:
        autos["swap12"] = [0, 2, 1] + list(range(3, n))
    return Tree("D%d" % n, parent, autos)


def tree_E(n):
    if n == 6:
        # centre 0; arm1: 1 ; arm2: 2,3 ; arm3: 4,5
        parent = [None, 0, 0, 2, 0, 4]
        autos = {"id": list(range(6)), "refl": [0, 1, 4, 5, 2, 3]}
    elif n == 7:
        parent = [None, 0, 0, 2, 0, 4, 5]
        autos = {"id": list(range(7))}
    elif n == 8:
        parent = [None, 0, 0, 2, 0, 4, 5, 6]
        autos = {"id": list(range(8))}
    return Tree("E%d" % n, parent, autos)


def rooted_quotient(tree, s, rho_label, signed):
    """Z Delta / < (v,j) -> (rho v, j+s) >, with root-away orientation.

    Arrows of Z Delta over the edge parent(v)->v:
        alpha_{v,j}: (p,j) -> (v,j)      beta_{v,j}: (v,j) -> (p,j+1)
    tau(v,j) = (v,j-1).  Mesh at (x,j):
        c_par * beta_{x,j-1} alpha_{x,j} + sum_{w child} c_child * alpha_{w,j-1} beta_{w,j-1}
    with c_par = -1, c_child = +1 in the signed system, all +1 otherwise.
    """
    rho = tree.autos[rho_label]
    rho_inv = [0] * tree.n
    for v in range(tree.n):
        rho_inv[rho[v]] = v

    def rep(v, j):
        # (v,j) ~ (rho^k v, j + k s)
        k = j // s
        jj = j - k * s
        for _ in range(k % _order(rho)) if k >= 0 else ():
            pass
        # apply rho^{-k}
        vv = v
        kk = k % _order(rho)
        for _ in range(kk):
            vv = rho_inv[vv]
        return (vv, jj)

    Q = TQ("%s/<tau^%d %s>" % (tree.name, s, rho_label))
    Q.verts = [(v, j) for j in range(s) for v in range(tree.n)]
    arrow_index = {}

    def add_arrow(kind, v, j):
        key = (kind, rep(v, j)) if kind == "alpha" else (kind, rep(v, j))
        return key

    # arrow orbits: identify (kind, v, j) with (kind, rho v, j+s); representative has j in [0,s)
    def arrow_rep(kind, v, j):
        return (kind,) + rep(v, j)

    for j in range(s):
        for v in range(tree.n):
            p = tree.parent[v]
            if p is None:
                continue
            arrow_index[("alpha", v, j)] = len(Q.arrows)
            Q.arrows.append((rep(p, j), rep(v, j), "alpha_%d_%d" % (v, j)))
    for j in range(s):
        for v in range(tree.n):
            p = tree.parent[v]
            if p is None:
                continue
            arrow_index[("beta", v, j)] = len(Q.arrows)
            Q.arrows.append((rep(v, j), rep(p, j + 1), "beta_%d_%d" % (v, j)))

    def A(kind, v, j):
        return arrow_index[arrow_rep(kind, v, j)]

    for j in range(s):
        for x in range(tree.n):
            X = (x, j)
            Q.tau[X] = rep(x, j - 1)
            p = tree.parent[x]
            if p is not None:
                a = A("alpha", x, j)
                Q.sigma[a] = A("beta", x, j - 1)
                Q.coef[(X, a)] = -1 if signed else 1
            for w in tree.children[x]:
                a = A("beta", w, j - 1)
                Q.sigma[a] = A("alpha", w, j - 1)
                Q.coef[(X, a)] = 1
    Q.finalize()
    Q.check()
    return Q


def _order(perm):
    n = len(perm)
    k = 1
    cur = perm[:]
    ident = list(range(n))
    while cur != ident:
        cur = [perm[c] for c in cur]
        k += 1
    return k


def even_A_quotient(n, r, signed):
    """Z A_{2n} / <eta^r> in the coordinates of periodic-trees.tex:
    vertices (i,m), i=1..n, m mod r; arrows eps_m:(1,m)->(1,m+1),
    a_{i,m}:(i,m)->(i+1,m), b_{i,m}:(i+1,m)->(i,m+2); tau(i,m)=(i,m-2).
    Signed system: arm edge i->i+1 gives +1 at level i, -1 at level i+1;
    central coefficient +1."""
    Q = TQ("A%d/<eta^%d>" % (2 * n, r))
    Q.verts = [(i, m) for m in range(r) for i in range(1, n + 1)]
    idx = {}
    for m in range(r):
        idx[("eps", m)] = len(Q.arrows)
        Q.arrows.append(((1, m), (1, (m + 1) % r), "eps_%d" % m))
    for m in range(r):
        for i in range(1, n):
            idx[("a", i, m)] = len(Q.arrows)
            Q.arrows.append(((i, m), (i + 1, m), "a_%d_%d" % (i, m)))
    for m in range(r):
        for i in range(1, n):
            idx[("b", i, m)] = len(Q.arrows)
            Q.arrows.append(((i + 1, m), (i, (m + 2) % r), "b_%d_%d" % (i, m)))

    def E(m):
        return idx[("eps", m % r)]

    def Aa(i, m):
        return idx[("a", i, m % r)]

    def Bb(i, m):
        return idx[("b", i, m % r)]

    for m in range(r):
        for i in range(1, n + 1):
            X = (i, m)
            Q.tau[X] = (i, (m - 2) % r)
            if i == 1:
                a = E(m - 1)
                Q.sigma[a] = E(m - 2)
                Q.coef[(X, a)] = 1
            if i > 1:
                a = Aa(i - 1, m)
                Q.sigma[a] = Bb(i - 1, m - 2)
                Q.coef[(X, a)] = -1 if signed else 1
            if i < n:
                a = Bb(i, m - 2)
                Q.sigma[a] = Aa(i, m - 2)
                Q.coef[(X, a)] = 1
    Q.finalize()
    Q.check()
    return Q


# ------------------------------------------------- mesh category, left modules
class LeftModule:
    """C(u, -) degree by degree with monomial bases and right multiplications."""

    def __init__(self, Q, u, ring, maxdeg=80):
        self.Q, self.u, self.ring = Q, u, ring
        self.basis = {0: {u: [()]}}
        self.rmul = {}  # (m, v, b) -> list over basis idx i of dict j->coef in C_{m+1}(u, tgt b)
        norm = ring.norm
        for m in range(1, maxdeg + 1):
            prev = self.basis[m - 1]
            self.basis[m] = {}
            for w in Q.verts:
                gens = []
                offset = {}
                for b in Q.into(w):
                    v = Q.src(b)
                    if prev.get(v):
                        offset[b] = len(gens)
                        gens += [(v, i, b) for i in range(len(prev[v]))]
                if not gens:
                    continue
                ech = Echelon(ring)
                if m >= 2 and w in Q.tau:
                    tw = Q.tau[w]
                    for pidx in range(len(self.basis[m - 2].get(tw, []))):
                        rel = {}
                        for a in Q.into(w):
                            sa = Q.sigma[a]
                            lst = self.rmul.get((m - 2, tw, sa))
                            if lst is None:
                                continue
                            c = Q.coef[(w, a)]
                            for j, x in lst[pidx].items():
                                g = offset[a] + j
                                rel[g] = norm(rel.get(g, 0) + c * x)
                        rel = {g: x for g, x in rel.items() if x}
                        ech.add(rel)
                    ech.finish()
                nonpiv = [g for g in range(len(gens)) if g not in ech.piv]
                index = {g: i for i, g in enumerate(nonpiv)}
                if nonpiv:
                    self.basis[m][w] = [prev[gens[g][0]][gens[g][1]] + (gens[g][2],) for g in nonpiv]
                for b, off in offset.items():
                    v = Q.src(b)
                    lst = []
                    for i in range(len(prev[v])):
                        red = ech.reduce({off + i: 1})
                        lst.append({index[c]: x for c, x in red.items()})
                    self.rmul[(m - 1, v, b)] = lst
            if not self.basis[m]:
                del self.basis[m]
                self.top = m - 1
                break
        else:
            raise InfiniteDimensional(str(Q.name))

    def dim(self, m, v):
        return len(self.basis.get(m, {}).get(v, []))

    def nf(self, path, start_vec=None, start_deg=0, start_v=None):
        """Coordinates of a literal path (tuple of arrow indices) from u."""
        Q = self.Q
        norm = self.ring.norm
        vec = {0: 1} if start_vec is None else dict(start_vec)
        v = self.u if start_v is None else start_v
        m = start_deg
        for b in path:
            assert Q.src(b) == v, (Q.arrows[b], v)
            lst = self.rmul.get((m, v, b))
            new = {}
            if lst is not None:
                for i, x in vec.items():
                    for j, y in lst[i].items():
                        new[j] = norm(new.get(j, 0) + x * y)
            vec = {j: x for j, x in new.items() if x}
            v = Q.tgt(b)
            m += 1
            if not vec:
                return Q.tgt(path[-1]), {}
        return v, vec


class MeshCategory:
    def __init__(self, Q, ring, maxdeg=80):
        self.Q, self.ring = Q, ring
        self.mod = {u: LeftModule(Q, u, ring, maxdeg) for u in Q.verts}
        self.top = max(M.top for M in self.mod.values())

    def dim(self, m, u, v):
        return self.mod[u].dim(m, v)

    def total_dim(self):
        return sum(self.dim(m, u, v) for u in self.Q.verts for m in range(self.top + 1) for v in self.Q.verts)

    def derivative(self, m):
        """Matrix of D_m as (rows, cols, entries dict (r,c)->coef)."""
        Q = self.Q
        norm = self.ring.norm
        rows = []
        rowidx = {}
        for x in Q.verts:
            if x not in Q.tau:
                continue
            tx = Q.tau[x]
            for i in range(self.dim(m + 1, tx, x)):
                rowidx[(x, i)] = len(rows)
                rows.append((x, i))
        cols = []
        entries = {}
        for a, (u, v, lab) in enumerate(Q.arrows):
            M = self.mod[u]
            for i, p in enumerate(M.basis.get(m, {}).get(v, [])):
                col = len(cols)
                cols.append((a, i))
                # (sigma a) f_a at row x = v
                if v in Q.tau:
                    sa = Q.sigma[a]
                    tv = Q.tau[v]
                    end, vec = self.mod[tv].nf((sa,) + p)
                    assert end == v
                    c = Q.coef[(v, a)]
                    for j, y in vec.items():
                        r = rowidx[(v, j)]
                        entries[(r, col)] = norm(entries.get((r, col), 0) + c * y)
                # f_{sigma b} b at row x with sigma b = a, b: v -> x, tau x = u
                b = Q.sigma_inv.get(a)
                if b is not None:
                    x = Q.tgt(b)
                    assert Q.tau[x] == u
                    lst = M.rmul.get((m, v, b))
                    c = Q.coef[(x, b)]
                    if lst is not None:
                        for j, y in lst[i].items():
                            r = rowidx[(x, j)]
                            entries[(r, col)] = norm(entries.get((r, col), 0) + c * y)
        entries = {k: x for k, x in entries.items() if x}
        return rows, cols, entries

    # ---- brick test -------------------------------------------------
    def through_vectors(self, x, d, y):
        """Classes in C_d(x,x) of literal paths x -> y -> x with y at an interior position."""
        out = []
        Mx = self.mod[x]
        for i in range(1, d):
            for p in Mx.basis.get(i, {}).get(y, []):
                for q in self.mod[y].basis.get(d - i, {}).get(x, []):
                    end, vec = Mx.nf(p + q)
                    if vec:
                        out.append(vec)
        return out

    def brick_hypothesis(self):
        """Greedy test: returns (holds: bool, residual set T)."""
        Q = self.Q
        T = set(Q.verts)
        cache = {}

        def is_brick(x, S):
            # all radical endomorphisms of x factor through S
            for d in range(1, self.top + 1):
                n = self.dim(d, x, x)
                if n == 0:
                    continue
                ech = Echelon(self.ring)
                for y in S:
                    key = (x, d, y)
                    if key not in cache:
                        cache[key] = self.through_vectors(x, d, y)
                    for vec in cache[key]:
                        ech.add(vec)
                if self.ring.p is None:
                    ech.finish()
                if ech.rank() < n:
                    return False
            return True

        changed = True
        while changed and T:
            changed = False
            for x in sorted(T):
                if is_brick(x, set(Q.verts) - T):
                    T.discard(x)
                    changed = True
                    break
        return (len(T) == 0), sorted(T)


# ------------------------------------------------------ Smith normal form
def smith_diagonal(rows, cols, entries):
    """Elementary divisors (nonzero ones, up to sign) of an integer matrix."""
    nr, nc = len(rows), len(cols)
    if nr == 0 or nc == 0:
        return []
    # dense with sparse rows as dicts for speed
    R = [dict() for _ in range(nr)]
    for (r, c), x in entries.items():
        R[r][c] = x
    # column index sets
    divisors = []
    active_rows = set(range(nr))
    active_cols = set(range(nc))
    while True:
        # find a pivot with minimal absolute value among active
        best = None
        for r in active_rows:
            for c, x in R[r].items():
                if c in active_cols and x != 0:
                    if best is None or abs(x) < best[0]:
                        best = (abs(x), r, c)
                        if best[0] == 1:
                            break
            if best is not None and best[0] == 1:
                break
        if best is None:
            break
        _, pr, pc = best
        while True:
            pv = R[pr][pc]
            # clear column pc using row pr
            changed = False
            for r in list(active_rows):
                if r == pr:
                    continue
                x = R[r].get(pc, 0)
                if x == 0:
                    continue
                q = x // pv
                if q != 0:
                    for c, y in R[pr].items():
                        nv = R[r].get(c, 0) - q * y
                        if nv == 0:
                            R[r].pop(c, None)
                        else:
                            R[r][c] = nv
                if R[r].get(pc, 0) != 0:
                    changed = True
            # clear row pr using column pc (column operations): entries R[pr][c] for c != pc
            for c in list(R[pr].keys()):
                if c == pc or c not in active_cols:
                    continue
                x = R[pr][c]
                q = x // pv
                if q != 0:
                    for r in active_rows:
                        y = R[r].get(pc, 0)
                        if y:
                            nv = R[r].get(c, 0) - q * y
                            if nv == 0:
                                R[r].pop(c, None)
                            else:
                                R[r][c] = nv
                if R[pr].get(c, 0) != 0:
                    changed = True
            if not changed:
                break
            # a remainder appeared: choose new smaller pivot in row pr / col pc
            cand = [(abs(x), pr, c) for c, x in R[pr].items() if c in active_cols and x]
            cand += [(abs(R[r].get(pc, 0)), r, pc) for r in active_rows if R[r].get(pc, 0)]
            _, r2, c2 = min(cand)
            if (r2, c2) != (pr, pc):
                # move pivot: swap logically by re-choosing
                pr, pc = r2, c2
        divisors.append(abs(R[pr][pc]))
        active_rows.discard(pr)
        active_cols.discard(pc)
    # fix divisibility chain: convert to invariant factors via gcd/lcm on prime powers
    return sorted(divisors)


def elementary_divisors_to_invariants(divs):
    """Turn a diagonal (not necessarily divisibility chain) into invariant factors."""
    from math import gcd
    d = sorted(divs)
    # repeatedly enforce d_i | d_{i+1}
    changed = True
    while changed:
        changed = False
        for i in range(len(d)):
            for j in range(i + 1, len(d)):
                g = gcd(d[i], d[j])
                l = d[i] * d[j] // g if g else 0
                if (g, l) != (d[i], d[j]):
                    d[i], d[j] = g, l
                    changed = True
        d.sort()
    return d


def coker_summary(rows, cols, entries):
    divs = elementary_divisors_to_invariants(smith_diagonal(rows, cols, entries))
    rank = len(divs)
    free = len(rows) - rank
    torsion = [d for d in divs if d > 1]
    dimQ = free
    dimF2 = free + sum(1 for d in divs if d % 2 == 0)
    dimF3 = free + sum(1 for d in divs if d % 3 == 0)
    return {"rows": len(rows), "cols": len(cols), "rank": rank, "free": free,
            "torsion": torsion, "dimQ": dimQ, "dimF2": dimF2, "dimF3": dimF3}


def rank_mod_p(rows, cols, entries, p):
    ring = Ring(p)
    ech = Echelon(ring)
    bycol = defaultdict(dict)
    for (r, c), x in entries.items():
        bycol[c][r] = x % p
    for c in range(len(cols)):
        if bycol.get(c):
            ech.add(bycol[c])
    return ech.rank()


# ------------------------------------------------ brute force from literal paths
def brute_force_coker(Q, m, maxpaths=200000):
    """coker D_m over Z straight from literal paths and contextual relations."""
    # enumerate paths of length L from each vertex
    def paths(start, L):
        res = [((), start)]
        for _ in range(L):
            new = []
            for p, v in res:
                for b in Q.out(v):
                    new.append((p + (b,), Q.tgt(b)))
            res = new
        return res

    L = m + 1
    rows = []
    rowidx = {}
    for x in Q.verts:
        if x not in Q.tau:
            continue
        for p, end in paths(Q.tau[x], L):
            if end == x:
                rowidx[(x, p)] = len(rows)
                rows.append((x, p))
    if len(rows) > maxpaths:
        return None
    cols = []
    entries = {}

    def addcol(vec):
        c = len(cols)
        cols.append(c)
        for r, x in vec.items():
            if x:
                entries[(r, c)] = x

    # contextual relations p r_y q of length L ending at x starting at tau x
    for x in Q.verts:
        if x not in Q.tau:
            continue
        tx = Q.tau[x]
        for i in range(L - 1):
            for p, mid in paths(tx, i):
                for y in Q.verts:
                    if y not in Q.tau or Q.tau[y] != mid:
                        continue
                    for q, end in paths(y, L - 2 - i):
                        if end != x:
                            continue
                        vec = defaultdict(int)
                        for a in Q.into(y):
                            sa = Q.sigma[a]
                            w = p + (sa, a) + q
                            vec[rowidx[(x, w)]] += Q.coef[(y, a)]
                        addcol(vec)
    # free derivative columns
    for a, (u, v, lab) in enumerate(Q.arrows):
        for p, end in paths(u, m):
            if end != v:
                continue
            vec = defaultdict(int)
            if v in Q.tau:
                sa = Q.sigma[a]
                vec[rowidx[(v, (sa,) + p)]] += Q.coef[(v, a)]
            b = Q.sigma_inv.get(a)
            if b is not None:
                x = Q.tgt(b)
                vec[rowidx[(x, p + (b,))]] += Q.coef[(x, b)]
            addcol(vec)
    return coker_summary(rows, cols, entries)
