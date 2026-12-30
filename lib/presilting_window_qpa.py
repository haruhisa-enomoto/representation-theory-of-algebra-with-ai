"""Complexes of projectives as modules over ``A (x) R_N`` (Chang--Tang model).

A complex ``X^0 -> X^1 -> ... -> X^N`` of right modules over a finite-dimensional
quotient algebra ``A`` is a right module over ``B = A (x) R_N``, where ``R_N``
is the radical-square-zero line algebra on ``N+1`` vertices.  Chang--Tang
(arXiv:2608.20722v1, TeX lines 369--570) prove that for a termwise projective
``X`` and any ``B``-module ``Y``

    Ext_B^r(X, Y) = Hom_{K^b(proj A)}(X, Y[r])    for every r >= 1,

and ``pd_B X <= N``.  This module assembles such ``B``-modules from engine
data, so that every homotopy-category Ext used in a presilting search is a
QPA Ext computation over ``B``; only block bookkeeping over ``GF(2)`` is done
here.  The constructor of the engine re-verifies all relations of ``B`` for
every assembled module.

The coefficient field is ``GF(2)`` throughout (bitmask enumeration of
differentials).
"""

from __future__ import annotations

import itertools
import time
from collections import deque

import qpa


# ---------------------------------------------------------------- GF(2) tools


def gf2_rank(rows):
    if not rows or not rows[0]:
        return 0
    rows = [int("".join(str(x) for x in row), 2) for row in rows]
    return gf2_rank_ints(rows)


def gf2_rank_ints(vectors):
    rows = list(vectors)
    rank = 0
    while rows:
        pivot = max(rows)
        if pivot == 0:
            break
        rows.remove(pivot)
        top = 1 << (pivot.bit_length() - 1)
        rows = [r ^ pivot if r & top else r for r in rows]
        rank += 1
    return rank


def gf2_matmul(a, b):
    if not a or not b:
        return [[0] * (len(b[0]) if b else 0) for _ in a]
    cols = len(b[0])
    out = []
    for row in a:
        acc = [0] * cols
        for k, entry in enumerate(row):
            if entry:
                brow = b[k]
                for j in range(cols):
                    acc[j] ^= brow[j]
        out.append(acc)
    return out


def gf2_kernel_basis(vectors):
    """Tags (bitmasks over the input index set) spanning the linear relations."""
    reduced = []
    for index, vec in enumerate(vectors):
        tag = 1 << index
        for pvec, ptag in reduced:
            if vec & (pvec & -pvec):
                vec ^= pvec
                tag ^= ptag
        if vec:
            reduced.append((vec, tag))
            reduced.sort(key=lambda p: p[0] & -p[0])
        else:
            yield tag


# ------------------------------------------------------------ engine helpers


def build_line(field, window):
    """The radical-square-zero line algebra ``w0 -> w1 -> ... -> w{window}``."""
    assert window >= 1
    vertices = [f"w{i}" for i in range(window + 1)]
    arrows = [(f"w{i}", f"w{i + 1}", f"e{i}") for i in range(window)]
    parent = qpa.PathAlgebra(field, qpa.Quiver(vertices, arrows))
    relations = [
        parent.generator(f"e{i}") * parent.generator(f"e{i + 1}")
        for i in range(window - 1)
    ]
    return parent.quotient(relations)


def scalar_int(entry):
    return 0 if entry.is_zero else int(entry.representative) & 1


def module_data(module):
    dims = list(module.dimension_vector)
    mats = [
        [[scalar_int(e) for e in row] for row in mat]
        for mat in module.arrow_matrices
    ]
    return dims, mats


def hom_data(hom):
    return [[[scalar_int(e) for e in row] for row in mat] for mat in hom.vertex_matrices]


def syzygy_chain(module, degrees):
    """``[X, Omega X, ..., Omega^{degrees-1} X]``."""
    chain = []
    current = module
    for _ in range(degrees):
        chain.append(current)
        if not current.is_zero:
            current = current.first_syzygy()
    return chain


def ext_profile(source_chain, target):
    """``[dim Ext^1, ..., dim Ext^len]`` from source to target via the chain."""
    return [
        0 if source.is_zero else source.ext1(target).dimension
        for source in source_chain
    ]


class TensorWindow:
    """A quotient algebra ``A`` over ``GF(2)`` with its window tensor algebra."""

    def __init__(self, algebra, window, field=None):
        self.A = algebra
        self.window = window
        self.field = field if field is not None else qpa.Field.prime(2)
        self.A_alg = qpa.QuiverAlgebra.from_quotient_algebra(algebra)
        self.R = build_line(self.field, window)
        self.R_alg = qpa.QuiverAlgebra.from_quotient_algebra(self.R)
        self.tensor = self.A_alg.tensor_product(self.R_alg)
        self.B = self.tensor.algebra.quotient_algebra
        self.vertices = list(self.A_alg.quiver.vertices)
        self.arrows = list(self.A_alg.quiver.arrows)
        self.line_vertices = list(self.R_alg.quiver.vertices)
        self.line_arrows = list(self.R_alg.quiver.arrows)
        self.projectives = algebra.indecomposable_projectives()
        self.pdata = [module_data(p) for p in self.projectives]
        self.rank = len(self.projectives)
        self.rad = {
            (i, j): self._radical_basis(i, j)
            for i in range(self.rank)
            for j in range(self.rank)
        }
        self.simple_pd = [s.projective_dimension(12) for s in algebra.simple_modules()]
        tq = self.tensor.algebra.quiver
        self.t_vertices = list(tq.vertices)
        self.t_arrows = list(tq.arrows)

    # -- radical Hom bases between indecomposable projectives -------------

    def _radical_basis(self, i, j):
        basis = self.projectives[i].hom_basis_to(self.projectives[j]) or []
        if i != j:
            return [hom_data(f) for f in basis]
        combos = []
        for mask in range(1, 1 << len(basis)):
            f = None
            for k, g in enumerate(basis):
                if mask >> k & 1:
                    f = g if f is None else f.add(g)
            if not f.is_surjective:
                combos.append(hom_data(f))
        flat = []
        chosen = []
        for data in combos:
            vec = 0
            for mat in data:
                for row in mat:
                    for x in row:
                        vec = (vec << 1) | x
            if gf2_rank_ints(flat + [vec]) > len(flat):
                flat.append(vec)
                chosen.append(data)
        assert len(chosen) == len(basis) - 1, (len(chosen), len(basis))
        return chosen

    # -- block assembly for sums of indecomposable projectives -------------

    def term_dims(self, summands):
        return [sum(self.pdata[i][0][u] for i in summands) for u in range(len(self.vertices))]

    def term_arrow_matrices(self, summands):
        mats = []
        dims = self.term_dims(summands)
        for ai, (src, tgt, _) in enumerate(self.arrows):
            us = self.vertices.index(src)
            ut = self.vertices.index(tgt)
            mat = [[0] * dims[ut] for _ in range(dims[us])]
            r0 = c0 = 0
            for i in summands:
                block = self.pdata[i][1][ai]
                br = self.pdata[i][0][us]
                bc = self.pdata[i][0][ut]
                if br and bc:
                    for r in range(br):
                        for c in range(bc):
                            mat[r0 + r][c0 + c] = block[r][c]
                r0 += br
                c0 += bc
            mats.append(mat)
        return mats

    def differential_matrices(self, source, target, masks):
        """Vertex matrices of the block map with bitmask entries over rad bases."""
        out = []
        sdims = self.term_dims(source)
        tdims = self.term_dims(target)
        for u in range(len(self.vertices)):
            mat = [[0] * tdims[u] for _ in range(sdims[u])]
            r0 = 0
            for s, i in enumerate(source):
                c0 = 0
                for t, j in enumerate(target):
                    mask = masks[s * len(target) + t]
                    br = self.pdata[i][0][u]
                    bc = self.pdata[j][0][u]
                    if mask and br and bc:
                        for k, data in enumerate(self.rad[(i, j)]):
                            if mask >> k & 1:
                                block = data[u]
                                for r in range(br):
                                    brow = block[r]
                                    mrow = mat[r0 + r]
                                    for c in range(bc):
                                        if brow[c]:
                                            mrow[c0 + c] ^= 1
                    c0 += self.pdata[j][0][u]
                r0 += self.pdata[i][0][u]
            out.append(mat)
        return out

    # -- B-modules from complexes and back --------------------------------

    def tensor_module(self, terms, diffs, offset):
        term_dims = [self.term_dims(t) for t in terms]
        term_mats = [self.term_arrow_matrices(t) for t in terms]
        return self.tensor_module_from_data(term_dims, term_mats, diffs, offset)

    def tensor_module_from_data(self, term_dims, term_mats, diffs, offset):
        """Right ``B``-module of the complex placed with its first term at ``offset``."""
        length = len(term_dims)
        assert 0 <= offset and offset + length - 1 <= self.window
        dims = []
        for name in self.t_vertices:
            u, w = name.split("_", 1)
            j = self.line_vertices.index(w) - offset
            ui = self.vertices.index(u)
            dims.append(term_dims[j][ui] if 0 <= j < length else 0)
        actions = []
        arrow_names = [a[2] for a in self.arrows]
        line_names = [a[2] for a in self.line_arrows]
        for src, tgt, name in self.t_arrows:
            first, second = name.split("_", 1)
            if first in self.vertices:
                ui = self.vertices.index(first)
                j = line_names.index(second) - offset
                if not (0 <= j < length - 1):
                    continue
                mat = diffs[j][ui]
                rows = term_dims[j][ui]
                cols = term_dims[j + 1][ui]
            else:
                ai = arrow_names.index(first)
                j = self.line_vertices.index(second) - offset
                if not (0 <= j < length):
                    continue
                mat = term_mats[j][ai]
                asrc, atgt, _ = self.arrows[ai]
                rows = term_dims[j][self.vertices.index(asrc)]
                cols = term_dims[j][self.vertices.index(atgt)]
            if rows == 0 or cols == 0:
                continue
            actions.append((name, mat))
        return self.B.module_from_integer_matrices(dims, actions)

    def complex_data(self, module):
        """Recover ``(offset, term_dims, term_mats, diff_mats)`` from a ``B``-module."""
        dims, mats = module_data(module)
        by_vertex = dict(zip(self.t_vertices, dims))
        by_arrow = {a[2]: m for a, m in zip(self.t_arrows, mats)}
        totals = [
            sum(by_vertex[f"{u}_{w}"] for u in self.vertices) for w in self.line_vertices
        ]
        support = [j for j, total in enumerate(totals) if total]
        if not support:
            return None
        lo, hi = support[0], support[-1]
        assert support == list(range(lo, hi + 1)), "support must be an interval"
        term_dims = []
        term_mats = []
        for j in range(lo, hi + 1):
            w = self.line_vertices[j]
            term_dims.append([by_vertex[f"{u}_{w}"] for u in self.vertices])
            row = []
            for asrc, atgt, aname in self.arrows:
                mat = by_arrow.get(f"{aname}_{w}")
                rows = by_vertex[f"{asrc}_{w}"]
                cols = by_vertex[f"{atgt}_{w}"]
                if mat is None or rows == 0 or cols == 0:
                    mat = [[0] * cols for _ in range(rows)]
                row.append(mat)
            term_mats.append(row)
        diff_mats = []
        for j in range(lo, hi):
            ename = self.line_arrows[j][2]
            per_vertex = []
            for u in self.vertices:
                mat = by_arrow.get(f"{u}_{ename}")
                rows = by_vertex[f"{u}_{self.line_vertices[j]}"]
                cols = by_vertex[f"{u}_{self.line_vertices[j + 1]}"]
                if mat is None or rows == 0 or cols == 0:
                    mat = [[0] * cols for _ in range(rows)]
                per_vertex.append(mat)
            diff_mats.append(per_vertex)
        return lo, term_dims, term_mats, diff_mats

    def support(self, module):
        data = self.complex_data(module)
        if data is None:
            return None
        return data[0], data[0] + len(data[1]) - 1

    # -- homological tests ------------------------------------------------

    def rigidity(self, module):
        """``(is_rigid, chain)`` with all ``Ext_B^{1..window}(X,X)`` decided lazily."""
        if module.ext1(module).dimension:
            return False, None
        chain = [module]
        for _ in range(2, self.window + 1):
            chain.append(chain[-1].first_syzygy())
            if not chain[-1].is_zero and chain[-1].ext1(module).dimension:
                return False, None
        while len(chain) < self.window:
            chain.append(chain[-1].first_syzygy())
        return True, chain

    def is_contractible_disk(self, module):
        """A projective ``B``-module with two-term support is a contractible disk."""
        if not module.is_projective:
            return False
        support = self.support(module)
        return support is not None and support[1] - support[0] == 1

    def universal_extension(self, source, target):
        """The middle term of the universal extension ``0 -> target^e -> E -> source -> 0``."""
        ext = source.ext1(target)
        e = ext.dimension
        if e == 0:
            return 0, None
        target_sum = qpa.MatrixModule.direct_sum([target] * e)
        inclusions = target_sum.direct_sum_inclusions()
        terms = [basis.compose(inclusion) for basis, inclusion in zip(ext.basis, inclusions)]
        cocycle = terms[0]
        for term in terms[1:]:
            cocycle = cocycle.add(term)
        pushout = ext.syzygy_inclusion.push_out_with(cocycle)
        if pushout is None:
            raise RuntimeError("universal extension pushout failed")
        return e, pushout[0].range


# ---------------------------------------------------- differential enumeration


def shapes(rank, window, bound):
    """Summand-type sequences of length ``L <= window+1`` with total size ``<= bound``."""
    types = list(range(rank))
    out = []
    for length in range(1, window + 2):
        if length == 1:
            out.extend([((i,),) for i in types])
            continue
        multisets = []
        for size in range(1, bound + 1):
            multisets.extend(itertools.combinations_with_replacement(types, size))
        for combo in itertools.product(multisets, repeat=length):
            if sum(len(c) for c in combo) <= bound:
                out.append(combo)
    return out


def transvection_orbit_reps(source, target, masks_list):
    """Orbit representatives under row/column transvections among equal types."""
    ns, nt = len(source), len(target)
    same_rows = [(s, s2) for s in range(ns) for s2 in range(ns) if s != s2 and source[s] == source[s2]]
    same_cols = [(t, t2) for t in range(nt) for t2 in range(nt) if t != t2 and target[t] == target[t2]]
    if not same_rows and not same_cols:
        return list(masks_list)
    seen = set()
    reps = []
    for start in masks_list:
        if start in seen:
            continue
        reps.append(start)
        queue = deque([start])
        seen.add(start)
        while queue:
            cur = queue.popleft()
            for s, s2 in same_rows:
                nxt = list(cur)
                for t in range(nt):
                    nxt[s * nt + t] ^= cur[s2 * nt + t]
                nxt = tuple(nxt)
                if nxt not in seen:
                    seen.add(nxt)
                    queue.append(nxt)
            for t, t2 in same_cols:
                nxt = list(cur)
                for s in range(ns):
                    nxt[s * nt + t] ^= cur[s * nt + t2]
                nxt = tuple(nxt)
                if nxt not in seen:
                    seen.add(nxt)
                    queue.append(nxt)
    return reps


def all_masks(tw, source, target):
    ranges = [range(1 << len(tw.rad[(i, j)])) for i in source for j in target]
    return itertools.product(*ranges)


def kernel_masks(tw, middle, target, d0_mats):
    """All ``d1`` bitmask tuples with ``d0 * d1 = 0`` (linear in ``d1``)."""
    bits = []
    for s, i in enumerate(middle):
        for t, j in enumerate(target):
            for k in range(len(tw.rad[(i, j)])):
                bits.append((s, t, k))
    images = []
    for s, t, k in bits:
        masks = [0] * (len(middle) * len(target))
        masks[s * len(target) + t] = 1 << k
        d1 = tw.differential_matrices(middle, target, masks)
        vec = 0
        for u in range(len(tw.vertices)):
            prod = gf2_matmul(d0_mats[u], d1[u])
            for row in prod:
                for x in row:
                    vec = (vec << 1) | x
        images.append(vec)
    kernel = list(gf2_kernel_basis(images))
    results = []
    for coeffs in itertools.product((0, 1), repeat=len(kernel)):
        acc = 0
        for c, tag in zip(coeffs, kernel):
            if c:
                acc ^= tag
        masks = [0] * (len(middle) * len(target))
        for idx, (s, t, k) in enumerate(bits):
            if acc >> idx & 1:
                masks[s * len(target) + t] |= 1 << k
        results.append(tuple(masks))
    return results


def has_split_stalk(shape, diffs):
    """A summand with zero incoming and outgoing blocks splits off as a stalk."""
    length = len(shape)
    if length == 1:
        return False
    for j, summands in enumerate(shape):
        for s in range(len(summands)):
            out_zero = True
            if j < length - 1:
                nt = len(shape[j + 1])
                out_zero = all(diffs[j][s * nt + t] == 0 for t in range(nt))
            in_zero = True
            if j > 0:
                nt = len(summands)
                in_zero = all(diffs[j - 1][s2 * nt + s] == 0 for s2 in range(len(shape[j - 1])))
            if out_zero and in_zero:
                return True
    return False


def invariants(tw, shape, diff_mats):
    ranks = [tuple(gf2_rank(m) for m in mats) for mats in diff_mats]
    dims = [tw.term_dims(t) for t in shape]
    homology = []
    for j in range(len(shape)):
        h = []
        for u in range(len(tw.vertices)):
            r_out = ranks[j][u] if j < len(diff_mats) else 0
            r_in = ranks[j - 1][u] if j > 0 else 0
            h.append(dims[j][u] - r_out - r_in)
        homology.append(tuple(h))
    return tuple(ranks), tuple(homology)


def top_cohomology_of_candidate(tw, shape, diff_mats):
    """``coker`` of the last differential of a candidate as an ``A``-module."""
    last = qpa.MatrixModule.direct_sum([tw.projectives[i] for i in shape[-1]])
    prev = qpa.MatrixModule.direct_sum([tw.projectives[i] for i in shape[-2]])
    dims_prev = tw.term_dims(shape[-2])
    dims_last = tw.term_dims(shape[-1])
    mats = pad_zero_blocks(tw, scalar_matrices(tw, diff_mats[-1]), dims_prev, dims_last)
    return prev.homomorphism_to(last, mats).cokernel()


def rigid_for_shape(tw, shape, log=print, prefilter=True):
    """Rigid indecomposable minimal complexes of one shape, up to isomorphism.

    Returns ``(found, stats)`` where ``found`` is a list of pool entries
    (shape, differential bitmasks, invariants, the ``B``-module at offset 0,
    its syzygy chain, and the differential and term data).
    """
    window = tw.window
    started = time.perf_counter()
    length = len(shape)
    candidates = []
    if length == 1:
        candidates.append(())
    else:
        d0_reps = transvection_orbit_reps(shape[0], shape[1], all_masks(tw, shape[0], shape[1]))
        if length == 2:
            candidates.extend((d0,) for d0 in d0_reps)
        else:
            middle_repeats = any(
                shape[1][s] == shape[1][s2] for s in range(len(shape[1])) for s2 in range(s)
            )
            for d0 in d0_reps:
                if all(m == 0 for m in d0):
                    continue
                d0_mats = tw.differential_matrices(shape[0], shape[1], d0)
                d1_all = kernel_masks(tw, shape[1], shape[2], d0_mats)
                d1_reps = d1_all if middle_repeats else transvection_orbit_reps(shape[1], shape[2], d1_all)
                for d1 in d1_reps:
                    if length == 3:
                        candidates.append((d0, d1))
                        continue
                    d1_mats = tw.differential_matrices(shape[1], shape[2], d1)
                    for d2 in kernel_masks(tw, shape[2], shape[3], d1_mats):
                        if length == 4:
                            candidates.append((d0, d1, d2))
                        else:
                            raise NotImplementedError("windows above three terms per shape are not enumerated")
    indecomposable = 0
    prefiltered = 0
    found = []
    for diffs in candidates:
        if has_split_stalk(shape, diffs):
            continue
        diff_mats = [tw.differential_matrices(shape[j], shape[j + 1], diffs[j]) for j in range(length - 1)]
        if prefilter and length >= 2:
            N = top_cohomology_of_candidate(tw, shape, diff_mats)
            if not N.is_zero and N.ext1(N).dimension:
                prefiltered += 1
                continue
        module = tw.tensor_module(shape, diff_mats, 0)
        if length > 1:
            flag = module.is_indecomposable
            if flag is None:
                flag = len(module.decompose()) == 1
            if not flag:
                continue
        indecomposable += 1
        rigid, chain = tw.rigidity(module)
        if not rigid:
            continue
        inv = invariants(tw, shape, diff_mats)
        if any(inv2 == inv and module.isomorphic_to(m2) for inv2, m2, _ in found):
            continue
        entry = {
            "shape": [list(t) for t in shape],
            "differentials": [list(d) for d in diffs],
            "ranks": [list(r) for r in inv[0]],
            "homology": [list(h) for h in inv[1]],
            "module": module,
            "chain": chain,
            "diff_mats": diff_mats,
            "term_dims": [tw.term_dims(t) for t in shape],
            "term_mats": [tw.term_arrow_matrices(t) for t in shape],
        }
        found.append((inv, module, entry))
    stats = {
        "shape": [list(t) for t in shape],
        "candidates_after_symmetry": len(candidates),
        "prefiltered_by_top_cohomology": prefiltered,
        "indecomposable_tested": indecomposable,
        "rigid_types": len(found),
        "seconds": round(time.perf_counter() - started, 2),
    }
    log(
        f"  shape {[list(t) for t in shape]}: reps {len(candidates)}, prefiltered {prefiltered}, "
        f"indec {indecomposable}, rigid {len(found)}, {stats['seconds']}s"
    )
    return [entry for _, _, entry in found], stats


def enumerate_rigid(tw, bound, log=print):
    """Rigid indecomposable minimal complexes with at most ``bound`` projective summands.

    Returns ``(pool, stats)`` over all shapes of ``shapes(tw.rank, tw.window, bound)``.
    """
    pool = []
    stats = []
    for shape in shapes(tw.rank, tw.window, bound):
        found, shape_stats = rigid_for_shape(tw, shape, log)
        pool.extend(found)
        stats.append(shape_stats)
    return pool, stats


# ------------------------------------------------------- compatibility graph


def supports_meet(off_x, len_x, off_y, len_y, shift):
    lo = max(off_x, off_y - shift)
    hi = min(off_x + len_x - 1, off_y + len_y - 1 - shift)
    return lo <= hi


def compatibility(tw, placed, log=print):
    """Symmetric compatibility (all positive Ext both ways) among placed objects.

    Each placed entry needs ``module``, ``chain`` (syzygy chain of length
    ``window``), ``offset`` and ``length``.  Returns ``(adjacency, ext1)``
    where ``ext1[x][y]`` records ``dim Ext_B^1(X, Y)`` when it was computed.
    """
    window = tw.window
    n = len(placed)
    ok = [[True] * n for _ in range(n)]
    ext1 = [[None] * n for _ in range(n)]
    computed = 0
    for x in range(n):
        for y in range(n):
            if x == y:
                continue
            X = placed[x]
            Y = placed[y]
            for r in range(1, window + 1):
                if not supports_meet(X["offset"], X["length"], Y["offset"], Y["length"], r):
                    if r == 1:
                        ext1[x][y] = 0
                    continue
                source = X["chain"][r - 1]
                if source.is_zero:
                    continue
                computed += 1
                dim = source.ext1(Y["module"]).dimension
                if r == 1:
                    ext1[x][y] = dim
                if dim:
                    ok[x][y] = False
                    break
    adjacency = {x: {y for y in range(n) if y != x and ok[x][y] and ok[y][x]} for x in range(n)}
    log(f"  compatibility: {n} placed objects, {computed} Ext computations")
    return adjacency, ext1


def maximum_cliques(vertices, adjacency):
    best = []
    all_best = []

    def expand(clique, candidates):
        nonlocal best, all_best
        if len(clique) + len(candidates) < len(best):
            return
        if not candidates:
            if len(clique) > len(best):
                best = clique
                all_best = [clique]
            elif len(clique) == len(best) and clique:
                all_best.append(clique)
            return
        while candidates:
            vertex = candidates.pop()
            expand(clique + [vertex], [c for c in candidates if c in adjacency[vertex]])
            if len(clique) + len(candidates) < len(best):
                return

    expand([], list(vertices))
    return best, all_best


# ------------------------------------------------ two-term chains and certificates


def stalk_module(tw, projective_index, position):
    """The ``B``-module of the stalk complex ``P_i`` placed at ``position``."""
    return tw.tensor_module([(projective_index,)], [], position)


def a_module_from_term(tw, dims, mats):
    """An ``A``-module from term data (dimension vector and arrow matrices)."""
    actions = []
    for ai, (src, tgt, name) in enumerate(tw.arrows):
        rows = dims[tw.vertices.index(src)]
        cols = dims[tw.vertices.index(tgt)]
        if rows and cols:
            actions.append((name, mats[ai]))
    return tw.A.module_from_integer_matrices(list(dims), actions)


def scalar_matrices(tw, mats):
    """Convert integer vertex matrices to exact field scalars for the engine."""
    one = tw.field.element(1)
    zero = tw.field.element(0)
    return [[[one if x else zero for x in row] for row in mat] for mat in mats]


def pad_zero_blocks(tw, mats, dims_source, dims_target):
    """Replace empty vertex blocks by the engine's placeholder zero matrices.

    The engine represents a block whose source or target vertex space is
    zero-dimensional by a zero matrix with each zero dimension replaced by 1.
    """
    zero = tw.field.element(0)
    out = []
    for u, mat in enumerate(mats):
        rows, cols = dims_source[u], dims_target[u]
        if rows == 0 or cols == 0:
            out.append([[zero] * max(1, cols) for _ in range(max(1, rows))])
        else:
            out.append(mat)
    return out


def top_cohomology(tw, module):
    """``coker`` of the last differential of the complex ``module`` as an ``A``-module.

    Returns the zero ``A``-module convention ``None`` when the complex is a
    stalk (no differential) in which case the top cohomology is the term itself.
    """
    data = tw.complex_data(module)
    assert data is not None
    offset, term_dims, term_mats, diff_mats = data
    last = a_module_from_term(tw, term_dims[-1], term_mats[-1])
    if len(term_dims) == 1:
        return last
    prev = a_module_from_term(tw, term_dims[-2], term_mats[-2])
    mats = pad_zero_blocks(tw, scalar_matrices(tw, diff_mats[-1]), term_dims[-2], term_dims[-1])
    hom = prev.homomorphism_to(last, mats)
    return hom.cokernel()


def in_fac(tw, module, generator):
    """Whether ``module`` lies in ``Fac(generator)`` (trace test, engine Hom basis)."""
    if module.is_zero:
        return True
    if generator is None or generator.is_zero:
        return False
    basis = generator.hom_basis_to(module) or []
    if not basis:
        return False
    power = qpa.MatrixModule.direct_sum([generator] * len(basis))
    dims_g = list(generator.dimension_vector)
    dims_m = list(module.dimension_vector)
    stacked = []
    for u in range(len(dims_g)):
        rows = []
        if dims_g[u] and dims_m[u]:
            for f in basis:
                rows.extend(f.vertex_matrices[u])
        stacked.append(rows)
    dims_p = list(power.dimension_vector)
    total = power.homomorphism_to(module, pad_zero_blocks(tw, stacked, dims_p, dims_m))
    return total.is_surjective


def left_mutation_summand(tw, mutated, partner_shift):
    """New summand of the left mutation at ``mutated`` with partner ``partner_shift``.

    ``partner_shift`` is the partner ``W`` placed one position to the right
    (the ``B``-module of ``W[-1]``).  The universal extension of ``mutated`` by
    copies of ``W[-1]`` is the shifted cone of the universal left
    ``add W``-approximation; its unique indecomposable summand that is neither
    a copy of ``W[-1]`` nor a contractible disk is ``Cone(f)[-1]`` for the
    minimal approximation ``f``.  Returns that summand's complex data shifted
    back by one position, or ``None`` when ``Hom(mutated, W) = 0``.
    """
    e, middle = tw.universal_extension(mutated, partner_shift)
    if e == 0:
        return None
    candidates = []
    for part in middle.decompose():
        if tw.is_contractible_disk(part):
            continue
        if part.dimension == partner_shift.dimension and part.isomorphic_to(partner_shift):
            continue
        candidates.append(part)
    assert len(candidates) == 1, f"expected one new summand, found {len(candidates)}"
    offset, term_dims, term_mats, diff_mats = tw.complex_data(candidates[0])
    assert offset >= 1, "the cone must sit strictly right of the window start"
    return offset - 1, term_dims, term_mats, diff_mats


def descending_chain(tw, side, depth, log=print):
    """Two-term silting objects ``A = U_0 > U_1 > ... > U_depth`` on one side.

    Conventions: window ``[0, 3]``; ``A`` is the pair of stalks at position 2,
    ``A[1]`` the stalks at position 1, and two-term silting objects live in
    ``[1, 2]``.  ``side`` is the index ``j`` of the projective mutated first.
    Each element is returned as a pair of ``B``-modules (older, newer) with
    the ``A``-module ``H^2`` of the whole object, whose ``Fac`` is its torsion
    class.  The chain stops early when a mutation produces a stalk at
    position 1 (a projective entering the support part) that would leave the
    window logic, which is reported in the log.
    """
    assert tw.window >= 3 and tw.rank == 2
    old = stalk_module(tw, side, 2)
    new = stalk_module(tw, 1 - side, 2)
    chain = []

    def top(module):
        lo, hi = tw.support(module)
        return top_cohomology(tw, module) if hi == 2 else None

    def generator(parts):
        parts = [t for t in parts if t is not None and not t.is_zero]
        return qpa.MatrixModule.direct_sum(parts) if parts else None

    chain.append({"objects": (old, new), "torsion_generator": generator([top(old), top(new)])})
    for step in range(depth):
        partner_shift_data = tw.complex_data(new)
        po, pd_, pm, pdm = partner_shift_data
        partner_shift = tw.tensor_module_from_data(pd_, pm, pdm, po + 1)
        result = left_mutation_summand(tw, old, partner_shift)
        if result is None:
            log(f"  chain side {side}: no map from the mutated summand at step {step + 1}; stopping")
            break
        offset, term_dims, term_mats, diff_mats = result
        newer = tw.tensor_module_from_data(term_dims, term_mats, diff_mats, offset)
        old, new = new, newer
        gens = [top(old), top(new)]
        chain.append({"objects": (old, new), "torsion_generator": generator(gens)})
        log(
            f"  chain side {side} step {step + 1}: new summand support {tw.support(newer)}, "
            f"dim {newer.dimension}, torsion generator dims {[list(g.dimension_vector) for g in gens if g is not None]}"
        )
    return chain


def completability_certificate(tw, chains, candidate, depth):
    """Certify partial-siltingness of a three-term rigid complex through claim 53.

    ``candidate`` is the ``B``-module of a minimal complex supported in
    ``[0, 2]`` (three terms) in the conventions of ``descending_chain``.  Let
    ``N`` be its top cohomology.  Returns a dict with the side, the first step
    at which ``N`` leaves the torsion classes of the descending chain (a
    certificate of completability), or ``None`` when ``N`` stays inside up to
    ``depth`` (a survivor).
    """
    N = top_cohomology(tw, candidate)
    if N.is_zero:
        return {"verdict": "completable", "reason": "zero top cohomology"}
    top_dims = list(N.top().dimension_vector)
    sides = [j for j in range(tw.rank) if top_dims[j] == 0]
    if len(sides) == 0:
        return {"verdict": "completable", "reason": "top contains both simples"}
    if len(sides) == 2:
        return {"verdict": "completable", "reason": "zero top"}
    side = sides[0]
    if sum(1 for u in range(tw.rank) if N.dimension_vector[u]) == 1:
        return {"verdict": "completable", "reason": "top cohomology supported at one vertex", "side": side}
    chain = chains[side]
    for i, element in enumerate(chain):
        if i == 0:
            continue
        if not in_fac(tw, N, element["torsion_generator"]):
            return {"verdict": "completable", "reason": f"leaves the chain at step {i}", "side": side, "step": i}
    return {"verdict": "survivor", "side": side, "depth": len(chain) - 1, "top_cohomology_dimension_vector": list(N.dimension_vector)}


def minimal_left_approximation(tw, source, target):
    """Homomorphisms ``source -> target`` forming a minimal left ``add target``-approximation.

    ``target`` must be indecomposable (local endomorphism ring).  A family
    ``g_1, ..., g_m`` is a left approximation exactly when it generates
    ``Hom(source, target)`` under post-composition by ``End(target)``, and it
    is minimal when its classes modulo ``rad End(target) . Hom`` are linearly
    independent; the returned family lifts a basis of that quotient.
    """
    basis = source.hom_basis_to(target) or []
    if not basis:
        return []
    radical = target.endomorphism_algebra().radical_basis_matrices
    dims_t = list(target.dimension_vector)
    total_t = sum(dims_t)

    def flatten(matrix_rows):
        vec = 0
        for row in matrix_rows:
            for x in row:
                vec = (vec << 1) | (0 if x.is_zero else 1)
        return vec

    linear = [f.underlying_linear_matrix() for f in basis]
    span = []

    def reduce(vec, pivots):
        for pvec in pivots:
            if vec & (pvec & -pvec):
                vec ^= pvec
        return vec

    def add_pivot(vec, pivots):
        vec = reduce(vec, pivots)
        if vec:
            pivots.append(vec)
            pivots.sort(key=lambda v: v & -v)
        return bool(vec)

    for lin in linear:
        for rad in radical:
            # composite: source --f--> target --r--> target, matrix product in row convention
            rows_f = len(lin)
            product = []
            for i in range(rows_f):
                row = []
                for j in range(total_t):
                    acc = 0
                    for k in range(total_t):
                        a = lin[i][k]
                        b = rad[k][j]
                        if not a.is_zero and not b.is_zero:
                            acc ^= 1
                    row.append(acc)
                product.append(row)
            vec = 0
            for row in product:
                for x in row:
                    vec = (vec << 1) | x
            add_pivot(vec, span)
    chosen = []
    pivots = list(span)
    for f, lin in zip(basis, linear):
        if add_pivot(flatten(lin), pivots):
            chosen.append(f)
    return chosen


def module_descending_chain(tw, side, depth, log=print):
    """Support tau-tilting modules along the descending two-term chain, in ``mod A``.

    ``U_0 = A`` with module ``P_0 (+) P_1``; ``U_1`` is the left mutation at
    ``P_side``; ``U_{i+1}`` is the lower mutation of ``U_i`` at its older
    summand.  Each step replaces the older summand ``X`` by ``Y``, the summand
    of the cokernel of the universal map ``X -> M'^h`` (``h = dim Hom(X, M')``,
    ``M'`` the remaining summand) that is not isomorphic to ``M'``; the
    cokernel of a non-minimal left approximation differs from that of the
    minimal one by copies of ``M'`` only.  When no such summand exists the
    projective cover of ``X`` enters the support part and the chain stops.
    Returns a list of dicts with the torsion generator ``M'` (+) Y`` whose
    ``Fac`` is the torsion class (Adachi--Iyama--Reiten, two complements:
    the lower completion of ``M'`` has torsion class ``Fac M'``, which the
    generator also has since ``Y`` lies in ``Fac M'``).
    """
    assert tw.rank == 2
    projectives = tw.projectives
    old = projectives[side]
    new = projectives[1 - side]
    chain = [{"older": old, "newer": new, "torsion_generator": qpa.MatrixModule.direct_sum([old, new])}]
    for step in range(depth):
        chosen = minimal_left_approximation(tw, old, new)
        if not chosen:
            log(f"  module chain side {side}: Hom(X, M') = 0 at step {step + 1}; stopping")
            break
        power = qpa.MatrixModule.direct_sum([new] * len(chosen))
        dims_o = list(old.dimension_vector)
        dims_n = list(new.dimension_vector)
        mats = []
        for u in range(len(dims_o)):
            rows = []
            if dims_o[u] and dims_n[u]:
                for r in range(dims_o[u]):
                    row = []
                    for f in chosen:
                        row.extend(f.vertex_matrices[u][r])
                    rows.append(row)
            mats.append(rows)
        approximation = old.homomorphism_to(power, pad_zero_blocks(tw, mats, dims_o, list(power.dimension_vector)))
        coker = approximation.cokernel()
        if coker.is_zero:
            log(f"  module chain side {side}: zero cokernel at step {step + 1}; a projective enters the support; stopping")
            break
        parts = coker.decompose()
        candidates = [part for part in parts if not (part.dimension == new.dimension and part.isomorphic_to(new))]
        if not candidates:
            log(f"  module chain side {side}: cokernel lies in add M' at step {step + 1}; a projective enters the support; stopping")
            break
        assert len(candidates) == 1 and len(parts) == 1, f"expected an indecomposable cokernel, found {len(parts)} parts"
        newer = candidates[0]
        old, new = new, newer
        chain.append({"older": old, "newer": new, "torsion_generator": qpa.MatrixModule.direct_sum([old, new])})
        log(
            f"  module chain side {side} step {step + 1}: new tau-rigid module dim {list(newer.dimension_vector)}, "
            f"remaining {list(old.dimension_vector)}"
        )
    return chain


def left_kernel_masks(tw, source, middle, d1_mats):
    """All ``d0`` bitmask tuples ``source -> middle`` with ``d0 * d1 = 0`` (linear in ``d0``)."""
    bits = []
    for s, i in enumerate(source):
        for t, j in enumerate(middle):
            for k in range(len(tw.rad[(i, j)])):
                bits.append((s, t, k))
    images = []
    for s, t, k in bits:
        masks = [0] * (len(source) * len(middle))
        masks[s * len(middle) + t] = 1 << k
        d0 = tw.differential_matrices(source, middle, masks)
        vec = 0
        for u in range(len(tw.vertices)):
            prod = gf2_matmul(d0[u], d1_mats[u])
            for row in prod:
                for x in row:
                    vec = (vec << 1) | x
        images.append(vec)
    kernel = list(gf2_kernel_basis(images))
    results = []
    for coeffs in itertools.product((0, 1), repeat=len(kernel)):
        acc = 0
        for c, tag in zip(coeffs, kernel):
            if c:
                acc ^= tag
        masks = [0] * (len(source) * len(middle))
        for idx, (s, t, k) in enumerate(bits):
            if acc >> idx & 1:
                masks[s * len(middle) + t] |= 1 << k
        results.append(tuple(masks))
    return results
