"""Quiver representations over GF(2) and Gen/Cogen closure machinery.

Promoted from experiments/image-closed/li_small_census.py (2026-07-12) when a
second experiment needed it. Conventions:

  * Left modules as quiver representations over GF(2); matrices act on column
    vectors, so an arrow a: s -> t of a representation M is a matrix M_a of
    shape dim M_t x dim M_s, encoded as a list of row bitmasks.
  * ind A is hard-coded per case from classical classifications (documented in
    each builder); cases may declare monomial `relations` (paths as arrow-index
    lists, first arrow first) which callers should verify act as zero.
  * Gen S / Cogen S = quotients / submodules of finite direct sums from S;
    X in Gen S iff trace_S(X) = X; X in Cogen S iff reject_S(X) = 0.
"""

from __future__ import annotations

# ----------------------------------------------------------------------
# GF(2) linear algebra on bitmask vectors / rows
# ----------------------------------------------------------------------


def reduce_basis(rows: list[int]) -> list[int]:
    """Basis (distinct leading bits, descending) of the GF(2) span of rows."""
    basis: list[int] = []
    for row in rows:
        for b in basis:
            row = min(row, row ^ b)
        if row:
            basis.append(row)
            basis.sort(reverse=True)
    return basis


def rank2(rows: list[int]) -> int:
    return len(reduce_basis(rows))


def nullspace2(rows: list[int], ncols: int) -> list[int]:
    """Basis of {x : every row . x = 0} over GF(2); rows have length ncols."""
    pivots: dict[int, int] = {}
    for row in rows:
        for p in sorted(pivots, reverse=True):
            if (row >> p) & 1:
                row ^= pivots[p]
        if row:
            p = row.bit_length() - 1
            for p2 in list(pivots):
                if (pivots[p2] >> p) & 1:
                    pivots[p2] ^= row
            pivots[p] = row
    basis: list[int] = []
    for free in range(ncols):
        if free in pivots:
            continue
        vec = 1 << free
        for p, row in pivots.items():
            if (row >> free) & 1:
                vec |= 1 << p
        basis.append(vec)
    return basis


def intersect_dim(a: list[int], b: list[int]) -> int:
    """Dimension of span(a) & span(b)."""
    ra, rb = reduce_basis(a), reduce_basis(b)
    return len(ra) + len(rb) - rank2(ra + rb)


def mat_apply(A: list[int], B: list[int]) -> list[int]:
    """Rows of the composite A.B (B applied first) for row-bitmask matrices."""
    out = []
    for i in range(len(A)):
        row = 0
        for j in range(len(B)):
            if (A[i] >> j) & 1:
                row ^= B[j]
        out.append(row)
    return out


def columns(phi_v: list[int], dsrc: int) -> list[int]:
    """Column vectors (bitmasks over target rows) of one vertex matrix."""
    cols = []
    for j in range(dsrc):
        col = 0
        for i, row in enumerate(phi_v):
            if (row >> j) & 1:
                col |= 1 << i
        if col:
            cols.append(col)
    return cols


# ----------------------------------------------------------------------
# Representations and Hom spaces
# ----------------------------------------------------------------------


class Rep:
    """Quiver representation: dims per vertex, one row-bitmask matrix per arrow."""

    def __init__(self, name: str, dims: list[int], mats: list[list[int]]):
        self.name = name
        self.dims = dims
        self.mats = mats


def hom_basis(quiver: list[tuple[int, int]], M: Rep, N: Rep) -> list[list[list[int]]]:
    """Basis of Hom(M, N); each element is a per-vertex matrix phi_v (row lists)."""
    nv = len(M.dims)
    off, total = [0] * nv, 0
    for v in range(nv):
        off[v] = total
        total += N.dims[v] * M.dims[v]
    if total == 0:
        return []

    def var(v: int, i: int, j: int) -> int:
        return off[v] + i * M.dims[v] + j

    eqs: list[int] = []
    for a, (s, t) in enumerate(quiver):
        Ma, Na = M.mats[a], N.mats[a]
        for i in range(N.dims[t]):
            for j in range(M.dims[s]):
                eq = 0
                for k in range(M.dims[t]):  # (phi_t . M_a)_{ij}
                    if (Ma[k] >> j) & 1:
                        eq ^= 1 << var(t, i, k)
                for l in range(N.dims[s]):  # (N_a . phi_s)_{ij}
                    if (Na[i] >> l) & 1:
                        eq ^= 1 << var(s, l, j)
                if eq:
                    eqs.append(eq)
    homs = []
    for sol in nullspace2(eqs, total):
        mat = []
        for v in range(nv):
            rows = []
            for i in range(N.dims[v]):
                row = 0
                for j in range(M.dims[v]):
                    if (sol >> var(v, i, j)) & 1:
                        row |= 1 << j
                rows.append(row)
            mat.append(rows)
        homs.append(mat)
    return homs


class GenCogenEngine:
    """Precomputed Hom data for a case dict; Gen/Cogen membership and the
    closure operators q, s, h = q & s on subsets of ind (bitmasks)."""

    def __init__(self, case: dict):
        self.case = case
        self.quiver = case["quiver"]
        self.inds = case["inds"]
        self.n = len(self.inds)
        self.homs = [
            [hom_basis(self.quiver, X, Y) for Y in self.inds] for X in self.inds
        ]
        self.trvec: list[list[list[list[int]]]] = []
        for y in range(self.n):
            row = []
            for x in range(self.n):
                per_vertex: list[list[int]] = [[] for _ in self.inds[x].dims]
                for phi in self.homs[y][x]:
                    for v in range(len(per_vertex)):
                        per_vertex[v].extend(columns(phi[v], self.inds[y].dims[v]))
                row.append(per_vertex)
            self.trvec.append(row)

    def relations_hold(self) -> bool:
        for path in self.case.get("relations", []):
            for i in range(len(path) - 1):
                assert self.quiver[path[i]][1] == self.quiver[path[i + 1]][0]
            for rep in self.inds:
                comp = rep.mats[path[0]]
                for arrow in path[1:]:
                    comp = mat_apply(rep.mats[arrow], comp)
                if any(comp):
                    return False
        return True

    def trace_full(self, x: int, mem: list[int], extra=None) -> bool:
        for v, d in enumerate(self.inds[x].dims):
            vecs = [w for y in mem for w in self.trvec[y][x][v]]
            if extra is not None:
                vecs = vecs + extra[v]
            if rank2(vecs) != d:
                return False
        return True

    def reject_kernel(self, x: int, mem: list[int]) -> list[list[int]]:
        out = []
        for v, d in enumerate(self.inds[x].dims):
            rows = [r for y in mem for phi in self.homs[x][y] for r in phi[v]]
            out.append(nullspace2(rows, d))
        return out

    def reject_zero(self, x: int, mem: list[int], within=None) -> bool:
        ker = self.reject_kernel(x, mem)
        for v in range(len(self.inds[x].dims)):
            if within is not None:
                if intersect_dim(ker[v], within[v]):
                    return False
            elif ker[v]:
                return False
        return True

    def closures(self) -> tuple[list[int], list[int], list[int]]:
        """Arrays q, s, h over all 2^n subsets of ind."""
        n = self.n
        q = [0] * (1 << n)
        s = [0] * (1 << n)
        for T in range(1 << n):
            mem = [i for i in range(n) if (T >> i) & 1]
            for x in range(n):
                if self.trace_full(x, mem):
                    q[T] |= 1 << x
                if self.reject_zero(x, mem):
                    s[T] |= 1 << x
        h = [q[T] & s[T] for T in range(1 << n)]
        return q, s, h


# ----------------------------------------------------------------------
# Case builders (each documents the classical classification it encodes)
# ----------------------------------------------------------------------


def interval_rep(nverts: int, quiver: list[tuple[int, int]], a: int, b: int) -> Rep:
    dims = [1 if a <= v <= b else 0 for v in range(nverts)]
    mats = []
    for (s, t) in quiver:
        mats.append([1] if dims[s] and dims[t] else [0] * dims[t])
    return Rep(f"M[{a + 1},{b + 1}]", dims, mats)


def jordan_rep(j: int) -> Rep:
    rows = [0 if i == 0 else (1 << (i - 1)) for i in range(j)]
    return Rep(f"M_{j}", [j], [rows])


def closure_along(nverts: int, quiver: list[tuple[int, int]], v: int, forward: bool) -> frozenset[int]:
    seen, frontier = {v}, [v]
    while frontier:
        u = frontier.pop()
        for (s, t) in quiver:
            a, b = (s, t) if forward else (t, s)
            if a == u and b not in seen:
                seen.add(b)
                frontier.append(b)
    return frozenset(seen)


def build_type_a(name: str, nverts: int, quiver: list[tuple[int, int]], max_len: int | None = None) -> dict:
    """Type A path algebra (indecomposables = interval modules, Gabriel); with
    max_len = j, the linear Nakayama kA_n/rad^j (intervals of length <= j,
    which satisfy the monomial relations automatically)."""
    inds = [
        interval_rep(nverts, quiver, a, b)
        for a in range(nverts)
        for b in range(a, nverts)
        if max_len is None or b - a + 1 <= max_len
    ]
    if max_len is None:
        proj_supports = {closure_along(nverts, quiver, v, True) for v in range(nverts)}
        inj_supports = {closure_along(nverts, quiver, v, False) for v in range(nverts)}
    else:
        assert quiver == [(v, v + 1) for v in range(nverts - 1)]
        proj_supports = {
            frozenset(range(v, min(v + max_len, nverts))) for v in range(nverts)
        }
        inj_supports = {
            frozenset(range(max(0, w - max_len + 1), w + 1)) for w in range(nverts)
        }
    projs, injs = set(), set()
    for i, rep in enumerate(inds):
        supp = frozenset(v for v in range(nverts) if rep.dims[v])
        if supp in proj_supports:
            projs.add(i)
        if supp in inj_supports:
            injs.add(i)
    relations = []
    if max_len is not None:
        relations = [list(range(i, i + max_len)) for i in range(nverts - max_len)]
    return {"name": name, "quiver": quiver, "inds": inds, "proj": projs,
            "inj": injs, "relations": relations}


def build_loop(name: str, n: int) -> dict:
    """k[x]/x^n: indecomposables M_j = k[x]/x^j; local self-injective, so the
    free module M_n is the unique indecomposable projective = injective."""
    inds = [jordan_rep(j) for j in range(1, n + 1)]
    return {"name": name, "quiver": [(0, 0)], "inds": inds,
            "proj": {n - 1}, "inj": {n - 1}, "relations": [[0] * n]}


def cyclic_interval_rep(n: int, a: int, l: int) -> Rep:
    pos = {(a + i) % n: i for i in range(l)}
    dims = [1 if v in pos else 0 for v in range(n)]
    mats = []
    for v in range(n):
        w = (v + 1) % n
        if v in pos and w in pos and pos[w] == pos[v] + 1:
            mats.append([1])
        else:
            mats.append([0] * dims[w])
    return Rep(f"M({a + 1},{l})", dims, mats)


def build_cyclic_nakayama(name: str, n: int, k: int) -> dict:
    """Cyclic Nakayama kQ~/rad^k with 2 <= k <= n (vertex dims <= 1).
    Self-injective; P_a = I_{a+k-1} = M(a, k), the uniserial of length k."""
    assert 2 <= k <= n
    quiver = [(v, (v + 1) % n) for v in range(n)]
    inds = [cyclic_interval_rep(n, a, l) for a in range(n) for l in range(1, k + 1)]
    pi = {i for i, rep in enumerate(inds) if sum(rep.dims) == k}
    return {"name": name, "quiver": quiver, "inds": inds, "proj": pi, "inj": pi,
            "relations": [[(v + t) % n for t in range(k)] for v in range(n)]}


def build_looptrap(name: str, k: int) -> dict:
    """Loop-trap string algebra: u --a--> v with loop rho, relations rho^k,
    rho.a. Strings: trivials, a, rho^j (j<k), a^{-1}rho^j (1<=j<k), giving
    2k+1 indecomposables; P_u = M_a, P_v = M_rho^{k-1}, I_u = S_u,
    I_v = N_{k-1} = D(P_v^op). See the image-closed thread note
    2026-07-12-2130 for the classification details."""
    quiver = [(0, 1), (1, 1)]

    def rho_rows(d: int) -> list[int]:
        return [0 if i == 0 else (1 << (i - 1)) for i in range(d)]

    inds = [
        Rep("S_u", [1, 0], [[], []]),
        Rep("S_v", [0, 1], [[0], [0]]),
        Rep("M_a", [1, 1], [[1], [0]]),
    ]
    for j in range(1, k):
        inds.append(Rep(f"M_rho{j}", [0, j + 1], [[0] * (j + 1), rho_rows(j + 1)]))
    for j in range(1, k):
        # N_j = string a^{-1}rho^j: a hits the socle end (rho.a = 0).
        inds.append(Rep(f"N_{j}", [1, j + 1], [[0] * j + [1], rho_rows(j + 1)]))
    names = {rep.name: i for i, rep in enumerate(inds)}
    return {
        "name": name, "quiver": quiver, "inds": inds,
        "proj": {names["M_a"], names[f"M_rho{k - 1}"]},
        "inj": {names["S_u"], names[f"N_{k - 1}"]},
        "relations": [[0, 1], [1] * k],
    }


def build_d4_subspace(name: str) -> dict:
    """D4 subspace orientation (arms 0,1,2 -> center 3, hereditary):
    12 indecomposables = positive roots (Gabriel); the highest root (1,1,1;2)
    uses the three distinct GF(2) lines (1,0),(0,1),(1,1)."""
    quiver = [(0, 3), (1, 3), (2, 3)]

    def rep(nm, d0, d1, d2, d3, m0, m1, m2):
        return Rep(nm, [d0, d1, d2, d3], [m0, m1, m2])

    inds = [
        rep("S_0", 1, 0, 0, 0, [], [], []),
        rep("S_1", 0, 1, 0, 0, [], [], []),
        rep("S_2", 0, 0, 1, 0, [], [], []),
        rep("S_c", 0, 0, 0, 1, [0], [0], [0]),
        rep("P_0", 1, 0, 0, 1, [1], [0], [0]),
        rep("P_1", 0, 1, 0, 1, [0], [1], [0]),
        rep("P_2", 0, 0, 1, 1, [0], [0], [1]),
        rep("X_01", 1, 1, 0, 1, [1], [1], [0]),
        rep("X_02", 1, 0, 1, 1, [1], [0], [1]),
        rep("X_12", 0, 1, 1, 1, [0], [1], [1]),
        rep("I_c", 1, 1, 1, 1, [1], [1], [1]),
        rep("H", 1, 1, 1, 2, [1, 0], [0, 1], [1, 1]),
    ]
    names = {rep.name: i for i, rep in enumerate(inds)}
    return {
        "name": name, "quiver": quiver, "inds": inds,
        "proj": {names["S_c"], names["P_0"], names["P_1"], names["P_2"]},
        "inj": {names["S_0"], names["S_1"], names["S_2"], names["I_c"]},
    }


def build_two_socket_trap(name: str) -> dict:
    """Two-socket loop-trap B2: u1 --a1--> v <--a2-- u2 with loop rho at v,
    relations rho^2 = rho.a1 = rho.a2 = 0 (radical-square-zero).

    Indecomposable list is CERTIFIABLY COMPLETE via the rad^2-zero
    dictionary (image-closed thread note 2026-07-12: for rad^2-zero A,
    non-simple indecomposables correspond bijectively to non-simple
    indecomposable representations of the separated quiver via
    (top, rad = soc, structure map); here the separated quiver is the D4
    subspace quiver u1, u2, v -> v', so ind B2 = 3 simples + 8 modules
    matching the 8 non-simple D4 roots):
      P_u1 = (1,0;1), P_u2 = (0,1;1), P_v = M_rho = (0,0;2),
      W12 = (1,1;1) (both sockets share the socle),
      N1 = (1,0;2), N2 = (0,1;2) (socket + loop share the socle),
      Y = I_v = (1,1;2) (all three share; = D(P_v^op)),
      Z = (1,1;3) (socle 2-dim; a1, a2, rho-top hit three distinct lines
      - the highest D4 root).
    Projectives: P_u1, P_u2, P_v (rho kills the sockets). Injectives:
    S_u1, S_u2 (a_i acts injectively on every u_i-space), Y."""
    quiver = [(0, 2), (1, 2), (2, 2)]
    inds = [
        Rep("S_u1", [1, 0, 0], [[], [], []]),
        Rep("S_u2", [0, 1, 0], [[], [], []]),
        Rep("S_v", [0, 0, 1], [[0], [0], [0]]),
        Rep("P_u1", [1, 0, 1], [[1], [0], [0]]),
        Rep("P_u2", [0, 1, 1], [[0], [1], [0]]),
        # v-basis order (socle..., top): rho sends the top vector to socle.
        Rep("P_v", [0, 0, 2], [[0, 0], [0, 0], [2, 0]]),
        Rep("W12", [1, 1, 1], [[1], [1], [0]]),
        Rep("N1", [1, 0, 2], [[1, 0], [0, 0], [2, 0]]),
        Rep("N2", [0, 1, 2], [[0, 0], [1, 0], [2, 0]]),
        Rep("Y", [1, 1, 2], [[1, 0], [1, 0], [2, 0]]),
        Rep("Z", [1, 1, 3], [[1, 0, 0], [0, 1, 0], [4, 4, 0]]),
    ]
    names = {rep.name: i for i, rep in enumerate(inds)}
    return {
        "name": name, "quiver": quiver, "inds": inds,
        "proj": {names["P_u1"], names["P_u2"], names["P_v"]},
        "inj": {names["S_u1"], names["S_u2"], names["Y"]},
        "relations": [[0, 2], [1, 2], [2, 2]],
    }
