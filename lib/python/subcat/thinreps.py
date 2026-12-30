"""Thin-representation census engine for enumeration work.

Scope: basic algebras all of whose indecomposables have vertex dimensions
<= 1 ("thin"): path algebras of type-A lines with arbitrary orientation,
their monomial (radical-power) quotients, and cyclic Nakayama algebras
kQ~_n/rad^k with k <= n.  For such algebras every submodule, quotient and
trace of an indecomposable is determined by its SUPPORT, so subcategory
lattices (L_Q, L_S, L_I) and the pretorsion criterion reduce to finite
set combinatorics after honest GF(2) hom-space computations.

Provenance: the GF(2) linear algebra, Rep container and hom_basis solver
are promoted (with light edits) from
experiments/image-closed/li_small_census.py (claude, image-closed thread,
2026-07-12), where they were validated by that census's C1-C10 checks.
The thin support-table engine and the Theorem-A pretorsion counter are
new here (enumeration thread).

Conventions:
  * Ground field GF(2); left modules as quiver representations; an arrow
    a: s -> t of a representation M is a matrix M_a of shape
    dim M_t x dim M_s (rows are bitmasks over source-space coordinates).
  * Gen S / Cogen S computed honestly: X in Gen S iff trace_S(X) = X
    (sum of images of all homs Y -> X, Y in S); X in Cogen S iff
    reject_S(X) = 0 (common kernel of all homs X -> Y, Y in S).
  * L_Q = additive quotient-closed = { T : ind Gen(add T) = T }
    (Gen-criterion, pretorsion-partner ledger row 22 guard);
    L_S dual; L_I = fixed points of h(T) = ind Gen(add T) & ind Cogen(add T).
  * Pretorsion criterion = pretorsion-partner ledger row 1 (Theorem A):
    (T,F) pretorsion iff for every indecomposable X, with t = t_T,
    r = r_F:  r(X) = r(t(X))  and  t(X/r(X)) = t(X)/r(X)
    (the second equality read inside X/r(X): image of t(X) equals the
    trace of the quotient).  Both equalities are support equalities in
    the thin setting.  A strict variant (r(X) <= r(t(X)) instead of
    equality) is exposed for calibration; `pretorsion_count` verifies
    the chosen form against stored censuses in the tests.
"""

from __future__ import annotations

from itertools import combinations


# ----------------------------------------------------------------------
# GF(2) linear algebra on bitmask rows (promoted from li_small_census.py)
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


class Rep:
    """Quiver representation: dims per vertex, one matrix per arrow."""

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


# ----------------------------------------------------------------------
# Thin case builders
# ----------------------------------------------------------------------


def line_quiver(orientation: str) -> list[tuple[int, int]]:
    """Arrows of the A_{len+1} line: orientation[i] = 'R' gives i -> i+1,
    'L' gives i+1 -> i."""
    quiver = []
    for i, c in enumerate(orientation):
        if c == "R":
            quiver.append((i, i + 1))
        elif c == "L":
            quiver.append((i + 1, i))
        else:
            raise ValueError(f"bad orientation letter {c!r}")
    return quiver


def _interval_rep(nverts: int, quiver: list[tuple[int, int]], a: int, b: int) -> Rep:
    dims = [1 if a <= v <= b else 0 for v in range(nverts)]
    mats = []
    for (s, t) in quiver:
        mats.append([1] if dims[s] and dims[t] else [0] * dims[t])
    return Rep(f"M[{a + 1},{b + 1}]", dims, mats)


def _max_run_ok(orientation: str, a: int, b: int, max_run: int) -> bool:
    """True iff the interval [a,b] (vertices) contains no monotone oriented
    path of max_run arrows, i.e. survives rad^{max_run} = 0."""
    run = 0
    for i in range(a, b):
        if i > a and orientation[i] == orientation[i - 1]:
            run += 1
        else:
            run = 1
        if run >= max_run:
            return False
    return True


def line_algebra(name: str, orientation: str, max_run: int | None = None) -> dict:
    """Type-A line with the given orientation word; with max_run = l, the
    monomial quotient kQ/rad^l (indecomposables = interval modules whose
    monotone runs have < l arrows; for the linear word this is the
    Nakayama kA_n/rad^l)."""
    nverts = len(orientation) + 1
    quiver = line_quiver(orientation)
    inds = [
        _interval_rep(nverts, quiver, a, b)
        for a in range(nverts)
        for b in range(a, nverts)
        if max_run is None or _max_run_ok(orientation, a, b, max_run)
    ]
    return {"name": name, "nverts": nverts, "quiver": quiver, "inds": inds}


def cyclic_nakayama(name: str, n: int, k: int) -> dict:
    """Cyclic Nakayama kQ~_n/rad^k with 2 <= k <= n (all vertex dims <= 1).
    Indecomposables = uniserial arc modules M(a, l), 1 <= l <= k."""
    assert 2 <= k <= n
    quiver = [(v, (v + 1) % n) for v in range(n)]
    inds = []
    for a in range(n):
        for l in range(1, k + 1):
            pos = {(a + i) % n: i for i in range(l)}
            dims = [1 if v in pos else 0 for v in range(n)]
            mats = []
            for v in range(n):
                w = (v + 1) % n
                if v in pos and w in pos and pos[w] == pos[v] + 1:
                    mats.append([1])
                else:
                    mats.append([0] * dims[w])
            inds.append(Rep(f"M({a + 1},{l})", dims, mats))
    return {"name": name, "nverts": n, "quiver": quiver, "inds": inds}


# ----------------------------------------------------------------------
# The thin engine
# ----------------------------------------------------------------------


class ThinAlgebra:
    """Support-combinatorics engine for a thin case (all ind dims <= 1)."""

    def __init__(self, case: dict):
        self.name = case["name"]
        self.nverts = case["nverts"]
        self.quiver = case["quiver"]
        self.inds = case["inds"]
        n = self.n = len(self.inds)

        for rep in self.inds:
            if any(d > 1 for d in rep.dims):
                raise ValueError(f"{self.name}: {rep.name} is not thin")

        self.supp = [
            sum(1 << v for v in range(self.nverts) if rep.dims[v])
            for rep in self.inds
        ]
        # active edges of each ind (edge index -> nonzero matrix)
        self.edges = [
            frozenset(
                a for a, (s, t) in enumerate(self.quiver)
                if rep.dims[s] and rep.dims[t] and rep.mats[a] == [1]
            )
            for rep in self.inds
        ]
        self._sig = {
            (self.supp[i], self.edges[i]): i for i in range(n)
        }
        if len(self._sig) != n:
            raise ValueError(f"{self.name}: signature collision in ind list")

        # trS[y][x]: support of the trace of add(ind_y) in ind_x;
        # nzS[x][y]: vertices of ind_x where some hom ind_x -> ind_y is nonzero.
        self.trS = [[0] * n for _ in range(n)]
        self.nzS = [[0] * n for _ in range(n)]
        for y in range(n):
            for x in range(n):
                mask = 0
                for phi in hom_basis(self.quiver, self.inds[y], self.inds[x]):
                    for v in range(self.nverts):
                        if phi[v] and phi[v][0]:
                            mask |= 1 << v
                self.trS[y][x] = mask
        for x in range(n):
            for y in range(n):
                mask = 0
                for phi in hom_basis(self.quiver, self.inds[x], self.inds[y]):
                    for v in range(self.nverts):
                        if phi[v] and phi[v][0]:
                            mask |= 1 << v
                self.nzS[x][y] = mask
        self._comp_cache: dict[tuple[int, int], tuple[int, ...]] = {}

    # -- submodule/quotient component identification ------------------

    def comps(self, x: int, sub: int) -> tuple[int, ...]:
        """Indecomposable summands (as ind indices) of the subquotient of
        ind_x supported on the vertex set `sub` (which must be a support
        of a submodule or quotient of ind_x): connected components under
        ind_x's active edges, identified by (support, edges) signature."""
        key = (x, sub)
        got = self._comp_cache.get(key)
        if got is not None:
            return got
        verts = [v for v in range(self.nverts) if (sub >> v) & 1]
        adj: dict[int, list[int]] = {v: [] for v in verts}
        active: dict[frozenset[int], set[int]] = {}
        for a in self.edges[x]:
            s, t = self.quiver[a]
            if (sub >> s) & 1 and (sub >> t) & 1:
                adj[s].append(t)
                adj[t].append(s)
        seen: set[int] = set()
        out = []
        for v in verts:
            if v in seen:
                continue
            comp = {v}
            stack = [v]
            while stack:
                u = stack.pop()
                for w in adj[u]:
                    if w not in comp:
                        comp.add(w)
                        stack.append(w)
            seen |= comp
            cmask = sum(1 << u for u in comp)
            cedges = frozenset(
                a for a in self.edges[x]
                if (cmask >> self.quiver[a][0]) & 1 and (cmask >> self.quiver[a][1]) & 1
            )
            out.append(self._sig[(cmask, cedges)])
        res = tuple(out)
        self._comp_cache[key] = res
        return res

    # -- subcategory lattices ------------------------------------------

    def gen_masks(self, T: int) -> list[int]:
        """Per-ind trace supports t_T(ind_x) for the ind-set bitmask T."""
        out = []
        for x in range(self.n):
            m = 0
            t = T
            while t:
                y = (t & -t).bit_length() - 1
                m |= self.trS[y][x]
                t &= t - 1
            out.append(m)
        return out

    def rej_masks(self, F: int) -> list[int]:
        """Per-ind reject supports r_F(ind_x) for the ind-set bitmask F."""
        out = []
        for x in range(self.n):
            nz = 0
            f = F
            while f:
                y = (f & -f).bit_length() - 1
                nz |= self.nzS[x][y]
                f &= f - 1
            out.append(self.supp[x] & ~nz)
        return out

    def q_of(self, T: int) -> int:
        """ind Gen(add T) as an ind-set bitmask."""
        tm = self.gen_masks(T)
        return sum(1 << x for x in range(self.n) if tm[x] == self.supp[x])

    def s_of(self, F: int) -> int:
        rm = self.rej_masks(F)
        return sum(1 << x for x in range(self.n) if rm[x] == 0)

    def enumerate_LQ(self) -> list[int]:
        return [T for T in range(1 << self.n) if self.q_of(T) == T]

    def enumerate_LS(self) -> list[int]:
        return [F for F in range(1 << self.n) if self.s_of(F) == F]

    def enumerate_LI(self) -> list[int]:
        return [T for T in range(1 << self.n) if self.q_of(T) & self.s_of(T) == T]

    # -- pretorsion (Theorem A, pretorsion-partner row 1) ---------------

    def pretorsion_pairs(
        self,
        LQ: list[int] | None = None,
        LS: list[int] | None = None,
        strict_reject: bool = True,
    ) -> list[tuple[int, int]]:
        """All pretorsion (T, F) in L_Q x L_S by the Theorem A criterion.

        strict_reject=True uses r(X) = r(t(X)); False relaxes to
        r(X) <= r(t(X)) (calibration variant).  Both use the trace
        condition t(X/r(X)) = image of t(X) in X/r(X).
        """
        if LQ is None:
            LQ = self.enumerate_LQ()
        if LS is None:
            LS = self.enumerate_LS()
        n, supp = self.n, self.supp
        t_tabs = [(T, self.gen_masks(T)) for T in LQ]
        r_tabs = [(F, self.rej_masks(F)) for F in LS]
        pairs = []
        for T, tm in t_tabs:
            # component lists of t(X) inside X, per X (independent of F)
            tcomps = [self.comps(x, tm[x]) for x in range(n)]
            for F, rm in r_tabs:
                ok = True
                for x in range(n):
                    r, t = rm[x], tm[x]
                    # r(t(X)) = union of rejects of the summands of t(X)
                    rt = 0
                    for c in tcomps[x]:
                        rt |= rm[c]
                    if strict_reject:
                        if r != rt:
                            ok = False
                            break
                    elif r & ~rt:
                        ok = False
                        break
                    # t(X/r) vs image of t(X) in X/r
                    quot = supp[x] & ~r
                    tq = 0
                    for c in self.comps(x, quot):
                        tq |= tm[c]
                    if tq != t & ~r:
                        ok = False
                        break
                if ok:
                    pairs.append((T, F))
        return pairs

    def pretorsion_count(self, strict_reject: bool = True) -> dict:
        LQ, LS = self.enumerate_LQ(), self.enumerate_LS()
        pairs = self.pretorsion_pairs(LQ, LS, strict_reject)
        torsion = sum(1 for T, F in pairs if T & F == 0)
        partners: dict[int, list[int]] = {}
        for T, F in pairs:
            partners.setdefault(T, []).append(F)
        im_phi = set()
        for T, Fs in partners.items():
            m = Fs[0]
            for F in Fs[1:]:
                m &= F
            im_phi.add(m)
        middles = {T & F for T, F in pairs}
        return {
            "case": self.name,
            "n_ind": self.n,
            "LQ": len(LQ),
            "LS": len(LS),
            "PT": len(pairs),
            "torsion": torsion,
            "im_phi": len(im_phi),
            "middles": len(middles),
        }


# ----------------------------------------------------------------------
# Orientation bookkeeping
# ----------------------------------------------------------------------


def orientation_classes(nverts: int) -> list[list[str]]:
    """Orientation words of the A_nverts line grouped into quiver-iso
    classes: w ~ reverse(flip(w)) (vertex relabelling i -> n+1-i).
    Returns the classes sorted by representative."""
    words = []
    for mask in range(1 << (nverts - 1)):
        words.append("".join("R" if (mask >> i) & 1 == 0 else "L"
                             for i in range(nverts - 1)))
    seen: set[str] = set()
    classes = []
    for w in sorted(words):
        if w in seen:
            continue
        mate = "".join("R" if c == "L" else "L" for c in reversed(w))
        cls = sorted({w, mate})
        seen.update(cls)
        classes.append(cls)
    return classes


def opposite_word(w: str) -> str:
    """Orientation word of the opposite algebra (all arrows reversed)."""
    return "".join("R" if c == "L" else "L" for c in w)


def tree_string_algebra(name: str, nverts: int,
                        arrows: list[tuple[int, int]],
                        relations: list[tuple[int, int]]) -> dict:
    """String algebra on a tree quiver: `arrows` are the directed edges of
    a tree, `relations` a list of forbidden length-2 paths given as pairs
    of arrow INDICES (a, b) meaning the composite (first a, then b:
    head(a) = tail(b)) is zero. The caller must ensure the string-algebra
    conditions (per vertex at most 2 in / 2 out; per arrow at most one
    surviving composition on each side); every tree string algebra is
    representation-finite and thin.

    Indecomposables = simples + string modules for the reduced walks of
    the tree: for each pair of distinct vertices, the unique tree path,
    kept iff every same-direction consecutive arrow pair avoids
    `relations`."""
    from itertools import combinations

    adj: dict[int, list[tuple[int, int, bool]]] = {v: [] for v in range(nverts)}
    for a, (s, t) in enumerate(arrows):
        adj[s].append((t, a, True))   # traverse forward
        adj[t].append((s, a, False))  # traverse backward
    rel = set(relations)

    def tree_path(u, v):
        # unique path in the tree: BFS
        prev = {u: None}
        queue = [u]
        while queue:
            w = queue.pop(0)
            if w == v:
                break
            for (x, a, fwd) in adj[w]:
                if x not in prev:
                    prev[x] = (w, a, fwd)
                    queue.append(x)
        path = []
        w = v
        while prev[w] is not None:
            pw, a, fwd = prev[w]
            path.append((a, fwd))
            w = pw
        return list(reversed(path))

    def walk_ok(path):
        # consecutive same-direction pairs must avoid relations
        for (a1, f1), (a2, f2) in zip(path, path[1:]):
            if f1 and f2 and (a1, a2) in rel:
                return False
            if (not f1) and (not f2) and (a2, a1) in rel:
                return False
        return True

    inds = []
    for v in range(nverts):
        dims = [1 if u == v else 0 for u in range(nverts)]
        inds.append(Rep(f"S{v}", dims,
                        [([1] if dims[s] and dims[t] else [0] * dims[t])
                         for (s, t) in arrows]))
    for u, v in combinations(range(nverts), 2):
        path = tree_path(u, v)
        if not walk_ok(path):
            continue
        supp = {u, v}
        for (a, _) in path:
            supp.update(arrows[a])
        active = {a for (a, _) in path}
        dims = [1 if w in supp else 0 for w in range(nverts)]
        mats = [([1] if a in active else [0] * dims[t] if dims[t] else [])
                for a, (s, t) in enumerate(arrows)]
        inds.append(Rep(f"W{u}-{v}", dims, mats))
    return {"name": name, "nverts": nverts, "quiver": arrows, "inds": inds}
