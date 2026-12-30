"""Generic (non-thin) subcategory census engine over GF(2).

Complements subcat.thinreps: works for ANY finite list of indecomposable
quiver representations (arbitrary vertex dimensions), at the cost of
honest linear algebra per subset test. Scope used so far: type D4 (all
orientations), non-thin cyclic Nakayama (Loewy length > #vertices,
e.g. Brauer star algebras), star quivers with rad^2 = 0.

Provenance: the hom-space solver and closure design are promoted from
experiments/image-closed/li_small_census.py (image-closed thread,
2026-07-12), where they were validated by that census's C1-C10 checks;
the GF(2) row/nullspace kernels are shared with subcat.thinreps.

Conventions:
  * left modules as quiver representations; arrow a: s -> t acts by a
    matrix of shape dims[t] x dims[s] (rows are bitmasks over source
    coordinates).
  * X in Gen S  iff trace_S(X) = X (sum of images of all homs Y -> X,
    Y in S); X in Cogen S iff reject_S(X) = 0 (common kernel of all
    homs X -> Y, Y in S).
  * L_Q = { T : ind Gen(add T) = T } (Gen-criterion, pretorsion-partner
    row 22 guard); L_S dual; L_I = fixed points of Gen cap Cogen.
  * R-polynomials: R_Q(A; q) = sum over T in L_Q of q^{#ind T}, likewise
    R_S, R_I.

Sanity guards built into the constructor: every End ring is local
(each endomorphism nilpotent or invertible) and the reps are pairwise
non-isomorphic; combined with a caller-supplied expected count this
certifies a hard-coded indecomposable list.
"""

from __future__ import annotations

from subcat.thinreps import Rep, hom_basis, nullspace2, rank2, reduce_basis


def _columns(phi_v: list[int], dsrc: int) -> list[int]:
    cols = []
    for j in range(dsrc):
        col = 0
        for i, row in enumerate(phi_v):
            if (row >> j) & 1:
                col |= 1 << i
        if col:
            cols.append(col)
    return cols


def _mat_apply(A: list[int], B: list[int]) -> list[int]:
    out = []
    for i in range(len(A)):
        row = 0
        for j in range(len(B)):
            if (A[i] >> j) & 1:
                row ^= B[j]
        out.append(row)
    return out


class RepAlgebra:
    """Census engine over a certified list of indecomposables."""

    def __init__(self, name: str, quiver: list[tuple[int, int]],
                 inds: list[Rep], check: bool = True):
        self.name = name
        self.quiver = quiver
        self.inds = inds
        n = self.n = len(inds)
        self.nverts = len(inds[0].dims)
        homs = [[hom_basis(quiver, X, Y) for Y in inds] for X in inds]
        if check:
            self._certify(homs)
        # trace vectors: per (source y, target x, vertex v) the spanning
        # column vectors of images of all basis homs y -> x
        self.trvec = [
            [
                [
                    [c for phi in homs[y][x] for c in _columns(phi[v], inds[y].dims[v])]
                    for v in range(self.nverts)
                ]
                for x in range(n)
            ]
            for y in range(n)
        ]
        # reject rows: per (x, y, vertex) the rows of all basis homs x -> y
        self.rejrow = [
            [
                [
                    [r for phi in homs[x][y] for r in phi[v]]
                    for v in range(self.nverts)
                ]
                for y in range(n)
            ]
            for x in range(n)
        ]
        self.homs = homs

    def _certify(self, homs) -> None:
        n = len(self.inds)
        for x in range(n):
            basis, dims = homs[x][x], self.inds[x].dims
            for mask in range(1, 1 << len(basis)):
                mat = [[0] * dims[v] for v in range(self.nverts)]
                for i in range(len(basis)):
                    if (mask >> i) & 1:
                        for v in range(self.nverts):
                            for r in range(dims[v]):
                                mat[v][r] ^= basis[i][v][r]
                nil = inv = True
                for v in range(self.nverts):
                    if dims[v] == 0:
                        continue
                    power = mat[v]
                    for _ in range(dims[v]):
                        power = _mat_apply(power, mat[v])
                    if any(power):
                        nil = False
                    if rank2(list(mat[v])) != dims[v]:
                        inv = False
                if not (nil or inv):
                    raise ValueError(f"{self.name}: End({self.inds[x].name}) not local")
        for x in range(n):
            for y in range(x + 1, n):
                if self.inds[x].dims != self.inds[y].dims:
                    continue
                # honest iso test: some GF(2) combination of hom basis
                # X -> Y invertible at every vertex
                basis, dims = homs[x][y], self.inds[x].dims
                for mask in range(1, 1 << len(basis)):
                    mat = [[0] * dims[v] for v in range(self.nverts)]
                    for i in range(len(basis)):
                        if (mask >> i) & 1:
                            for v in range(self.nverts):
                                for r in range(dims[v]):
                                    mat[v][r] ^= basis[i][v][r]
                    if all(rank2(list(mat[v])) == dims[v]
                           for v in range(self.nverts) if dims[v]):
                        raise ValueError(
                            f"{self.name}: {self.inds[x].name} and "
                            f"{self.inds[y].name} are isomorphic")

    # -- membership tests ------------------------------------------------

    def in_gen(self, x: int, members: list[int]) -> bool:
        for v in range(self.nverts):
            d = self.inds[x].dims[v]
            if d == 0:
                continue
            vecs = [w for y in members for w in self.trvec[y][x][v]]
            if rank2(vecs) != d:
                return False
        return True

    def in_cogen(self, x: int, members: list[int]) -> bool:
        for v in range(self.nverts):
            d = self.inds[x].dims[v]
            if d == 0:
                continue
            rows = [r for y in members for r in self.rejrow[x][y][v]]
            if nullspace2(rows, d):
                return False
        return True

    # -- lattice enumeration ---------------------------------------------

    def scan(self):
        """Enumerate all subsets; returns (LQ, LS, LI) as lists of bitmasks."""
        n = self.n
        gen = [0] * (1 << n)
        cog = [0] * (1 << n)
        # precompute membership per (subset, x) lazily is too slow; do the
        # straightforward scan with per-x incremental spans
        LQ, LS, LI = [], [], []
        for Tm in range(1 << n):
            members = [i for i in range(n) if (Tm >> i) & 1]
            q = 0
            s = 0
            for x in range(n):
                if self.in_gen(x, members):
                    q |= 1 << x
                if self.in_cogen(x, members):
                    s |= 1 << x
            if q == Tm:
                LQ.append(Tm)
            if s == Tm:
                LS.append(Tm)
            if q & s == Tm:
                LI.append(Tm)
        return LQ, LS, LI

    def rank_poly(self, masks: list[int]) -> list[int]:
        coeff = [0] * (self.n + 1)
        for m in masks:
            coeff[bin(m).count("1")] += 1
        while len(coeff) > 1 and coeff[-1] == 0:
            coeff.pop()
        return coeff


# ----------------------------------------------------------------------
# Builders
# ----------------------------------------------------------------------


def d4(name: str, orientation: str) -> RepAlgebra:
    """D4: hub = vertex 0, leaves 1, 2, 3; orientation[i] = 'I' means
    leaf i+1 -> hub ("in"), 'O' means hub -> leaf i+1 ("out").
    The 12 indecomposables are hard-coded from the positive roots;
    the constructor certifies local endomorphism rings."""
    assert len(orientation) == 3 and set(orientation) <= {"I", "O"}
    quiver = []
    for i, c in enumerate(orientation):
        leaf = i + 1
        quiver.append((leaf, 0) if c == "I" else (0, leaf))
    lines = [0b01, 0b10, 0b11]  # three distinct lines in k^2, as column masks

    def rep(name_, dims, mats):
        return Rep(name_, dims, mats)

    inds = []
    # simples
    for v in range(4):
        dims = [1 if u == v else 0 for u in range(4)]
        mats = []
        for (s, t) in quiver:
            mats.append([0] * dims[t] if dims[t] else [])
        inds.append(rep(f"S{v}", dims, [
            ([0] * dims[t]) if not (dims[s] and dims[t]) else [1]
            for (s, t) in quiver]))
    # hub + subset of leaves, hub dim 1
    from itertools import combinations
    for r in (1, 2, 3):
        for leaves in combinations((1, 2, 3), r):
            dims = [1] + [1 if u in leaves else 0 for u in (1, 2, 3)]
            mats = []
            for (s, t) in quiver:
                mats.append([1] if dims[s] and dims[t] else [0] * dims[t])
            inds.append(rep("M" + "".join(map(str, leaves)), dims, mats))
    # the doubled hub: dims (2,1,1,1); leaf i sees line l_i
    dims = [2, 1, 1, 1]
    mats = []
    for a, (s, t) in enumerate(quiver):
        leaf = (s if s != 0 else t)
        line = lines[leaf - 1]
        if s == leaf:  # leaf -> hub: k -> k^2, image = line
            mats.append([line & 1, (line >> 1) & 1])
        else:          # hub -> leaf: k^2 -> k, kernel = line
            # row vector r with r . line = 0, r != 0: for lines 01,10,11
            # kernels are 10, 01, 11 respectively
            ker_row = {0b01: 0b10, 0b10: 0b01, 0b11: 0b11}[line]
            mats.append([ker_row])
    inds.append(rep("H2", dims, mats))
    assert len(inds) == 12
    return RepAlgebra(name, quiver, inds)


def cyclic_nakayama_general(name: str, n: int, k: int) -> RepAlgebra:
    """Cyclic Nakayama kQ~_n/rad^k for ANY k >= 2 (vertex dims may exceed 1).
    Indecomposables = uniserial arc modules M(a, j), 1 <= j <= k, realized
    with basis = radical layers; the arrow v -> v+1 shifts basis vectors."""
    quiver = [(v, (v + 1) % n) for v in range(n)]
    inds = []
    for a in range(n):
        for j in range(1, k + 1):
            # basis vectors b_0 .. b_{j-1}; b_i lives at vertex (a+i) mod n
            layers = [[] for _ in range(n)]
            for i in range(j):
                layers[(a + i) % n].append(i)
            dims = [len(l) for l in layers]
            pos = {}
            for v in range(n):
                for r, i in enumerate(layers[v]):
                    pos[i] = (v, r)
            mats = []
            for (s, t) in quiver:
                rows = [0] * dims[t]
                for i in range(j - 1):
                    v, r = pos[i]
                    if v == s:
                        v2, r2 = pos[i + 1]
                        assert v2 == t
                        rows[r2] |= 1 << r
                mats.append(rows)
            inds.append(Rep(f"M({a + 1},{j})", dims, mats))
    return RepAlgebra(name, quiver, inds)



# ----------------------------------------------------------------------
# Dynkin indecomposables via BGP reflection functors
# ----------------------------------------------------------------------


def _coker(rows_of_im: list[int], dim: int):
    """Cokernel data of a subspace of GF(2)^dim spanned by rows_of_im:
    returns (qdim, reduce) where reduce maps a vector to coordinates in
    the complement basis (non-pivot standard positions)."""
    basis = reduce_basis(list(rows_of_im))
    pivots = sorted(b.bit_length() - 1 for b in basis)
    free = [p for p in range(dim) if p not in pivots]
    pos = {p: i for i, p in enumerate(free)}

    def reduce_vec(v: int) -> int:
        for b in basis:
            if (v >> (b.bit_length() - 1)) & 1:
                v ^= b
        out = 0
        for p in range(dim):
            if (v >> p) & 1:
                out |= 1 << pos[p]
        return out

    return len(free), reduce_vec


def source_reflect(quiver, reps, i):
    """BGP reflection at a source i: returns (new_quiver, new_reps);
    zero reps are dropped."""
    out_arrows = [a for a, (s, t) in enumerate(quiver) if s == i]
    assert out_arrows and all(t != i for a, (s, t) in enumerate(quiver) if a not in out_arrows for t in [quiver[a][1]] if s == i)
    assert all(quiver[a][1] != i for a in range(len(quiver)) if a not in out_arrows), "i not a source"
    new_quiver = [
        ((t, s) if a in out_arrows else (s, t))
        for a, (s, t) in enumerate(quiver)
    ]
    targets = [quiver[a][1] for a in out_arrows]
    new_reps = []
    for V in reps:
        # xi: V_i -> sum V_t; matrix rows indexed by stacked target coords
        offs, tot = {}, 0
        for a, t in zip(out_arrows, targets):
            offs[a] = tot
            tot += V.dims[t]
        # image of xi: columns = images of basis of V_i
        im_rows = []
        for j in range(V.dims[i]):
            col = 0
            for a, t in zip(out_arrows, targets):
                for r in range(V.dims[t]):
                    if (V.mats[a][r] >> j) & 1:
                        col |= 1 << (offs[a] + r)
            im_rows.append(col)
        qdim, red = _coker(im_rows, tot)
        dims = list(V.dims)
        dims[i] = qdim
        mats = []
        for a, (s, t) in enumerate(quiver):
            if a not in out_arrows:
                mats.append([row for row in V.mats[a]])
                continue
            # new arrow t -> i: V_t -> coker, columns = reduced injections
            rows = [0] * qdim
            for j in range(V.dims[t]):
                vec = red(1 << (offs[a] + j))
                for r in range(qdim):
                    if (vec >> r) & 1:
                        rows[r] |= 1 << j
            mats.append(rows)
        if sum(dims) > 0:
            new_reps.append(Rep(V.name, dims, mats))
    return new_quiver, new_reps


def dynkin_indecs(quiver: list[tuple[int, int]], nverts: int, nroots: int):
    """All indecomposables of a Dynkin tree quiver: start from the (thin)
    projectives and iterate the inverse Coxeter functor (an admissible
    source-reflection sweep), collecting new dimension vectors until
    nroots are found.  Returns a list of Rep."""
    # thin projectives: P_v supported on {u reachable from v}
    def reach(v):
        seen, st = {v}, [v]
        while st:
            u = st.pop()
            for (s, t) in quiver:
                if s == u and t not in seen:
                    seen.add(t)
                    st.append(t)
        return seen

    reps = []
    for v in range(nverts):
        supp = reach(v)
        dims = [1 if u in supp else 0 for u in range(nverts)]
        mats = [([1] if dims[s] and dims[t] and s in supp and t in supp else [0] * dims[t])
                for (s, t) in quiver]
        reps.append(Rep(f"P{v}", dims, mats))

    found = {tuple(r.dims): r for r in reps}
    current = reps
    guard = 0
    while len(found) < nroots and guard < 4 * nroots:
        guard += 1
        # one inverse-Coxeter sweep: reflect at sources until each vertex
        # has been a source exactly once (admissible ordering exists for
        # acyclic quivers)
        q = quiver
        done = set()
        cur = current
        while len(done) < nverts:
            src = next(v for v in range(nverts) if v not in done and
                       all(t != v for (s, t) in q))
            q, cur = source_reflect(q, cur, src)
            done.add(src)
        assert q == quiver
        current = cur
        for r in cur:
            found.setdefault(tuple(r.dims), r)
    if len(found) != nroots:
        raise ValueError(f"found {len(found)} != {nroots} dim vectors")
    return list(found.values())
