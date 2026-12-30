"""GF(2) Auslander-category linear algebra.

Shared machinery for experiments on coordinate quotients of the Auslander
category `add G` of a representation-finite algebra, built from the QPA
oracle's hom bases (`subcat.faithful_oracle.parse_oracle`).

Conventions: GF(2); zero-based QPA indecomposable indices; hom bases are
source-dim x target-dim matrices acting on row vectors (composition
`x -> y -> z` is `mat_mul(f, g)`); covariant modules (right modules over
`End(G)^op`) act by post-composition, contravariant (left) modules by
pre-composition.  Verified handedness (claim 76): the covariant second
syzygy of a coordinate quotient vanishes exactly for submodule-closed
subsets, the contravariant one exactly for quotient-closed subsets.
"""
from __future__ import annotations


# ---------------------------------------------------------------- GF(2) LA


def rref(rows: list[int]) -> list[int]:
    basis: list[int] = []
    for r in rows:
        for b in basis:
            r = min(r, r ^ b)
        if r:
            basis.append(r)
            basis.sort(reverse=True)
    for i, b in enumerate(basis):
        for j, c in enumerate(basis):
            if i != j and c & (1 << (b.bit_length() - 1)):
                basis[j] = c ^ b
    return sorted(basis, reverse=True)


def in_span(basis: list[int], v: int) -> bool:
    for b in basis:
        v = min(v, v ^ b)
    return v == 0


def solve_in_span(basis_rows: list[int], v: int) -> int | None:
    """Express v as XOR of a subset of basis_rows; return chooser mask."""
    pivots: list[tuple[int, int]] = []
    for i, r in enumerate(basis_rows):
        tag = 1 << i
        for pr, pt in pivots:
            if r & (1 << (pr.bit_length() - 1)):
                r ^= pr
                tag ^= pt
        if r:
            pivots.append((r, tag))
            pivots.sort(key=lambda x: -x[0])
    tag = 0
    for pr, pt in pivots:
        if v & (1 << (pr.bit_length() - 1)):
            v ^= pr
            tag ^= pt
    return tag if v == 0 else None


def mat_mul(a: list[int], b: list[int], bcols: int) -> list[int]:
    """a: rows x k as row-ints, b: k x bcols as row-ints."""
    out = []
    for row in a:
        acc = 0
        idx = 0
        r = row
        while r:
            if r & 1:
                acc ^= b[idx]
            r >>= 1
            idx += 1
        out.append(acc)
    return out


def identity(nrows: int) -> list[int]:
    return [1 << i for i in range(nrows)]


def kernel_basis(rows: list[int], ncols: int) -> list[int]:
    """Left kernel of the matrix given by row-ints (width ncols)."""
    pivots: list[tuple[int, int]] = []
    kernel: list[int] = []
    for i, r in enumerate(rows):
        tag = 1 << i
        for pr, pt in pivots:
            if r & (1 << (pr.bit_length() - 1)):
                r ^= pr
                tag ^= pt
        if r:
            pivots.append((r, tag))
            pivots.sort(key=lambda x: -x[0])
        else:
            kernel.append(tag)
    return kernel


def vec_apply(v: int, act_rows: list[int]) -> int:
    acc = 0
    idx = 0
    while v:
        if v & 1:
            acc ^= act_rows[idx]
        v >>= 1
        idx += 1
    return acc


# ------------------------------------------------------------ category data


class AuslanderCategory:
    """add(G) with explicit GF(2) hom bases and composition."""

    def __init__(self, parsed: dict):
        self.n = len(parsed["dimensions"])
        self.dims = parsed["dimensions"]
        self.hom: dict[tuple[int, int], list[list[int]]] = {}
        for (x, y), rows in parsed["images"].items():
            dx = self.dims[x]
            mats = []
            for h in range(len(rows) // dx):
                mats.append(
                    [
                        sum(
                            (rows[h * dx + i][j] & 1) << j
                            for j in range(self.dims[y])
                        )
                        for i in range(dx)
                    ]
                )
            self.hom[(x, y)] = mats
        for x in range(self.n):
            self.hom.setdefault((x, x), [])
            ident = identity(self.dims[x])
            flat = [self.flatten(m, self.dims[x]) for m in self.hom[(x, x)]]
            if not in_span(rref(flat), self.flatten(ident, self.dims[x])):
                raise AssertionError(f"identity of {x} missing from End basis")
        self._rad_end: dict[int, list[list[int]]] = {}

    def flatten(self, mat: list[int], ncols: int) -> int:
        acc = 0
        for i, r in enumerate(mat):
            acc |= r << (i * ncols)
        return acc

    def hom_basis(self, x: int, y: int) -> list[list[int]]:
        return self.hom.get((x, y), [])

    def rad_end(self, x: int) -> list[list[int]]:
        """Basis of rad End(x): the non-invertible elements (End local)."""
        if x in self._rad_end:
            return self._rad_end[x]
        basis = self.hom_basis(x, x)
        d = len(basis)
        dx = self.dims[x]
        rad_flat: list[int] = []
        rad_mats: list[list[int]] = []
        for mask in range(1, 1 << d):
            mat = [0] * dx
            m = mask
            idx = 0
            while m:
                if m & 1:
                    for i in range(dx):
                        mat[i] ^= basis[idx][i]
                m >>= 1
                idx += 1
            if len(rref(mat[:])) == dx:
                continue
            flat = self.flatten(mat, dx)
            if not in_span(rad_flat, flat):
                rad_flat = rref(rad_flat + [flat])
                rad_mats.append(mat)
        self._rad_end[x] = rad_mats
        return rad_mats


class FunctorModule:
    """Finite sum of representable projectives over the category.

    Covariant (`covariant=True`): P_x has components Hom(x, y), right
    action by post-composition.  Contravariant: components Hom(y, x),
    action by pre-composition.  Vectors at component y are concatenated
    hom-basis coefficient blocks over the summand list.
    """

    def __init__(self, cat: AuslanderCategory, covariant: bool,
                 summands: list[int]):
        self.cat = cat
        self.cov = covariant
        self.summands = list(summands)
        self.block: dict[int, list[tuple[int, int]]] = {}
        self.amb_dim = [0] * cat.n
        for y in range(cat.n):
            offs = []
            off = 0
            for x in self.summands:
                d = len(
                    cat.hom_basis(x, y) if covariant else cat.hom_basis(y, x)
                )
                offs.append((off, d))
                off += d
            self.block[y] = offs
            self.amb_dim[y] = off

    def action_matrix(self, y: int, z: int, hmat: list[int]) -> list[int]:
        """Ambient action rows (amb_dim[y] x amb_dim[z]) of the hom hmat
        (y->z for covariant, z->y for contravariant)."""
        cat = self.cat
        rows = [0] * self.amb_dim[y]
        for si, x in enumerate(self.summands):
            off_y, dy = self.block[y][si]
            off_z, dz = self.block[z][si]
            if dy == 0 or dz == 0:
                continue
            basis_y = (
                cat.hom_basis(x, y) if self.cov else cat.hom_basis(y, x)
            )
            basis_z = (
                cat.hom_basis(x, z) if self.cov else cat.hom_basis(z, x)
            )
            width = cat.dims[z] if self.cov else cat.dims[x]
            flat_z = [cat.flatten(m, width) for m in basis_z]
            for bi in range(dy):
                f = basis_y[bi]
                if self.cov:
                    comp = mat_mul(f, hmat, cat.dims[z])
                else:
                    comp = mat_mul(hmat, f, cat.dims[x])
                tag = solve_in_span(flat_z, cat.flatten(comp, width))
                if tag is None:
                    raise AssertionError("composition left hom span")
                rows[off_y + bi] |= tag << off_z
        return rows


def radical_generators(cat: AuslanderCategory, y: int, covariant: bool):
    """Generators of the category radical moving component y to z."""
    for z in range(cat.n):
        if covariant:
            mats = cat.hom_basis(y, z) if z != y else cat.rad_end(y)
        else:
            mats = cat.hom_basis(z, y) if z != y else cat.rad_end(y)
        for m in mats:
            yield z, m


def submodule_radical(proj: FunctorModule,
                      comp: dict[int, list[int]]) -> dict[int, list[int]]:
    """Components of comp * rad(category) inside proj's ambient."""
    cat = proj.cat
    out: dict[int, list[int]] = {y: [] for y in range(cat.n)}
    for y in range(cat.n):
        for z, hmat in radical_generators(cat, y, proj.cov):
            act = proj.action_matrix(y, z, hmat)
            for v in comp[y]:
                out[z].append(vec_apply(v, act))
    return {y: rref(out[y]) for y in range(cat.n)}


def module_dim(comp: dict[int, list[int]]) -> int:
    return sum(len(b) for b in comp.values())


def top_vector(proj: FunctorModule, comp: dict[int, list[int]]) -> list[int]:
    rad = submodule_radical(proj, comp)
    return [len(comp[y]) - len(rad[y]) for y in range(proj.cat.n)]


def factoring_ideal_components(
    cat: AuslanderCategory,
    proj: FunctorModule,
    e_set,
) -> dict[int, list[int]]:
    """Components of the ideal of maps factoring through add(E), inside
    the ambient of proj = sum of representables at proj.summands."""
    out: dict[int, list[int]] = {}
    for y in range(cat.n):
        vecs: list[int] = []
        for si, x in enumerate(proj.summands):
            off, d = proj.block[y][si]
            if d == 0:
                continue
            if proj.cov:
                target_basis = cat.hom_basis(x, y)
                width = cat.dims[y]
            else:
                target_basis = cat.hom_basis(y, x)
                width = cat.dims[x]
            flat_basis = [cat.flatten(m, width) for m in target_basis]
            fac_flat: list[int] = []
            for e in e_set:
                if proj.cov:
                    first = cat.hom_basis(x, e)
                    second = cat.hom_basis(e, y)
                else:
                    first = cat.hom_basis(y, e)
                    second = cat.hom_basis(e, x)
                for f1 in first:
                    for f2 in second:
                        comp_mat = mat_mul(f1, f2, width)
                        fac_flat.append(cat.flatten(comp_mat, width))
            for fv in rref(fac_flat):
                tag = solve_in_span(flat_basis, fv)
                if tag is None:
                    raise AssertionError("factoring map outside hom span")
                vecs.append(tag << off)
        out[y] = rref(vecs)
    return out


def projective_cover_lifts(
    proj: FunctorModule, comp: dict[int, list[int]]
) -> list[tuple[int, int]]:
    """Choose top lifts (component z, ambient vector) of the submodule
    comp of proj; the lifts generate comp and index its projective
    cover."""
    rad = submodule_radical(proj, comp)
    lifts: list[tuple[int, int]] = []
    for z in range(proj.cat.n):
        have = list(rad[z])
        for v in comp[z]:
            red = v
            for b in have:
                red = min(red, red ^ b)
            if red:
                have = rref(have + [red])
                lifts.append((z, v))
    return lifts


# ------------------------------------------------- quotient-module algebra


class QuotientModule:
    """A quotient of a finite sum of representables by a relation
    subspace: components (ambient of pm) / rels[y]."""

    def __init__(self, pm: FunctorModule, rels: dict[int, list[int]]):
        self.pm = pm
        self.rels = {y: rref(rels.get(y, [])) for y in range(pm.cat.n)}

    def dims(self) -> list[int]:
        return [
            self.pm.amb_dim[y] - len(self.rels[y])
            for y in range(self.pm.cat.n)
        ]


def hom_space(u: QuotientModule, t: QuotientModule) -> list[dict]:
    """Basis of Hom over the category between two quotient modules, with
    the same variance.  Each hom is returned as {y: rows} mapping the
    ambient of u at y to the ambient of t at y (well defined mod rels).

    Solved as the kernel of the linear system expressing: rels(u) map into
    rels(t), and commutation with every hom generator modulo rels(t).
    """
    if u.pm.cov != t.pm.cov:
        raise ValueError("variance mismatch")
    cat = u.pm.cat
    n = cat.n
    # unknowns: for each y, matrix amb_u[y] x amb_t[y]
    offsets = {}
    total = 0
    for y in range(n):
        offsets[y] = total
        total += u.pm.amb_dim[y] * t.pm.amb_dim[y]

    def var(y: int, i: int, j: int) -> int:
        return offsets[y] + i * t.pm.amb_dim[y] + j

    rows: list[int] = []

    def add_row(terms):
        acc = 0
        for v in terms:
            acc ^= 1 << v
        if acc:
            rows.append(acc)

    # φ(rels_u) ⊆ rels_t: for each relation r at y and each functional
    # killing rels_t... express: φ(r) ≡ 0 mod rels_t: reduce basis of the
    # image constraint: for each r, φ(r) must lie in span(rels_t[y]):
    # equivalently for each complementary coordinate functional c (basis of
    # (ambient/rels_t)^*), c(φ(r)) = 0.
    def cofunctionals(rel_basis: list[int], width: int) -> list[int]:
        # pivot positions of rref(rel_basis) are eliminated; remaining
        # coordinates give functionals after reduction.  We produce, for
        # each non-pivot coordinate j, the functional "coefficient of j in
        # the reduced form".  Reduction matrix applied to unit vectors:
        pivots = [b.bit_length() - 1 for b in rel_basis]
        piv_set = set(pivots)
        return [j for j in range(width) if j not in piv_set]

    def reduce_vec(vec: int, rel_basis: list[int]) -> int:
        for b in rel_basis:
            vec = min(vec, vec ^ b)
        return vec

    for y in range(n):
        free = cofunctionals(t.rels[y], t.pm.amb_dim[y])
        for r in u.rels[y]:
            # φ(r)_j for reduced coordinates j must vanish; φ(r) = sum of
            # rows of the unknown matrix selected by bits of r; the
            # reduction mod rels_t mixes coordinates, so express: the
            # reduced form of φ(r) has coordinate j equal to a linear form
            # in the unknowns.  Work with reduction of unit images.
            for j in free:
                terms = []
                bits_r = r
                i = 0
                while bits_r:
                    if bits_r & 1:
                        # coefficient of coordinate j in reduce(e_i-image):
                        # reduction is linear; the reduced coordinate j of
                        # φ(e_i) is a combination of raw coordinates of
                        # φ(e_i) determined by rels_t; precompute below
                        terms.append((i, j))
                    bits_r >>= 1
                    i += 1
                # build row using reduction coefficients
                acc = 0
                for (i, jj) in terms:
                    # reduced coordinate jj of φ(e_i): coefficient vector
                    # over raw coordinates: reduce unit raw vectors
                    for jraw in range(t.pm.amb_dim[y]):
                        red = reduce_vec(1 << jraw, t.rels[y])
                        if (red >> jj) & 1:
                            acc ^= 1 << var(y, i, jraw)
                if acc:
                    rows.append(acc)
    # commutation: for each y, each generator hom h: y->z (covariant; for
    # contravariant handled by action_matrix semantics), each ambient
    # basis vector e_i at y, each free coordinate j at z:
    for y in range(n):
        for z in range(n):
            gens = (
                cat.hom_basis(y, z) if u.pm.cov else cat.hom_basis(z, y)
            )
            for h in gens:
                act_u = u.pm.action_matrix(y, z, h)
                act_t = t.pm.action_matrix(y, z, h)
                free = cofunctionals(t.rels[z], t.pm.amb_dim[z])
                for i in range(u.pm.amb_dim[y]):
                    ui = act_u[i]  # φ must satisfy φ_z(e_i·h) = φ_y(e_i)·h
                    for j in free:
                        acc = 0
                        # LHS: φ_z applied to ui (raw), coordinate j after
                        # reduction
                        b = ui
                        k = 0
                        while b:
                            if b & 1:
                                for jraw in range(t.pm.amb_dim[z]):
                                    red = reduce_vec(
                                        1 << jraw, t.rels[z]
                                    )
                                    if (red >> j) & 1:
                                        acc ^= 1 << var(z, k, jraw)
                            b >>= 1
                            k += 1
                        # RHS: (φ_y(e_i))·h then reduce, coordinate j
                        for jraw_y in range(t.pm.amb_dim[y]):
                            img = act_t[jraw_y]
                            red = reduce_vec_coord(img, t.rels[z], j)
                            if red:
                                acc ^= 1 << var(y, i, jraw_y)
                        if acc:
                            rows.append(acc)
    sol = kernel_basis(rows and _transpose_rows(rows, total) or [0] * total, 0)
    # kernel_basis computes the left kernel of the matrix whose rows are
    # the constraint gradients over the unknowns; we need null space of
    # the constraint system: unknown-vectors v with row·v = 0 for all
    # rows.  Transpose: treat unknowns as rows.
    # reduce each solution modulo rels(t) rowwise and deduplicate: ambient
    # matrices valued in rels(t) are the zero hom of quotients
    def reduce_row(vec: int, rel_basis: list[int]) -> int:
        for b in rel_basis:
            vec = min(vec, vec ^ b)
        return vec

    seen: list[int] = []
    homs = []
    for tag in sol:
        mat = {}
        flat = 0
        shift = 0
        for y in range(n):
            rows_y = []
            for i in range(u.pm.amb_dim[y]):
                acc = 0
                for j in range(t.pm.amb_dim[y]):
                    if (tag >> var(y, i, j)) & 1:
                        acc |= 1 << j
                acc = reduce_row(acc, t.rels[y])
                rows_y.append(acc)
                flat |= acc << shift
                shift += t.pm.amb_dim[y]
            mat[y] = rows_y
        red = flat
        for b in seen:
            red = min(red, red ^ b)
        if red:
            seen.append(red)
            seen.sort(reverse=True)
            homs.append(mat)
    return homs


def reduce_vec_coord(vec: int, rel_basis: list[int], coord: int) -> int:
    for b in rel_basis:
        vec = min(vec, vec ^ b)
    return (vec >> coord) & 1


def _transpose_rows(rows: list[int], width: int) -> list[int]:
    out = [0] * width
    for r_i, row in enumerate(rows):
        b = row
        j = 0
        while b:
            if b & 1:
                out[j] |= 1 << r_i
            b >>= 1
            j += 1
    return out


def kernel_into_quotient(img_rows: list[int], rels: list[int]) -> list[int]:
    """Kernel of the map (coefficient space of img_rows) -> ambient/rels."""
    stacked = list(img_rows) + list(rels)
    tags = kernel_basis(stacked, 0)
    width = len(img_rows)
    mask = (1 << width) - 1
    return rref([t & mask for t in tags])


def present_subquotient(
    pm: FunctorModule,
    rels: dict[int, list[int]],
    sub: dict[int, list[int]],
) -> tuple[list[int], dict[int, list[int]]]:
    """Present the submodule spanned by `sub` (ambient vectors, implicitly
    modulo `rels`) of the quotient pm/rels as (cover summands, relations).

    The submodule must be action-stable modulo rels (kernels and traces
    are).  Requires the cover to exist inside pm's variance.
    """
    cat = pm.cat
    n = cat.n
    full = {y: rref(list(sub.get(y, [])) + list(rels.get(y, []))) for y in range(n)}
    base = {y: rref(list(rels.get(y, []))) for y in range(n)}
    # radical image of the subquotient: push full through category radical,
    # add rels
    rad: dict[int, list[int]] = {y: [] for y in range(n)}
    for y in range(n):
        for z, hmat in radical_generators(cat, y, pm.cov):
            act = pm.action_matrix(y, z, hmat)
            for v in full[y]:
                rad[z].append(vec_apply(v, act))
    lifts: list[tuple[int, int]] = []
    for z in range(n):
        have = rref(base[z] + rad[z])
        for v in full[z]:
            red = v
            for b in have:
                red = min(red, red ^ b)
            if red:
                have = rref(have + [red])
                lifts.append((z, v))
    summands = [z for z, _ in lifts]
    cover = FunctorModule(cat, pm.cov, summands)
    new_rels: dict[int, list[int]] = {}
    for y in range(n):
        rows = [0] * cover.amb_dim[y]
        for ci, (z, v) in enumerate(lifts):
            off, d = cover.block[y][ci]
            basis = cat.hom_basis(z, y) if pm.cov else cat.hom_basis(y, z)
            for bi in range(d):
                act = pm.action_matrix(z, y, basis[bi])
                rows[off + bi] = vec_apply(v, act)
        new_rels[y] = kernel_into_quotient(rows, base[y])
    return summands, new_rels


def module_pd_le_one(q: "QuotientModule") -> bool:
    """Projective dimension at most one for a quotient module (gldim<=2
    ambient: certified by the projectivity-by-dimension count of the cover
    kernel)."""
    cat = q.pm.cat
    n = cat.n
    rad: dict[int, list[int]] = {y: [] for y in range(n)}
    for y in range(n):
        for z, hmat in radical_generators(cat, y, q.pm.cov):
            act = q.pm.action_matrix(y, z, hmat)
            for bi in range(q.pm.amb_dim[y]):
                rad[z].append(act[bi])
    lifts: list[tuple[int, int]] = []
    for z in range(n):
        have = rref(q.rels[z] + rad[z])
        for bi in range(q.pm.amb_dim[z]):
            v = 1 << bi
            red = v
            for b in have:
                red = min(red, red ^ b)
            if red:
                have = rref(have + [red])
                lifts.append((z, v))
    if not lifts:
        return all(
            q.pm.amb_dim[y] - len(q.rels[y]) == 0 for y in range(n)
        )
    cover = FunctorModule(cat, q.pm.cov, [z for z, _ in lifts])
    ker: dict[int, list[int]] = {}
    for y in range(n):
        rows = [0] * cover.amb_dim[y]
        for ci, (z, v) in enumerate(lifts):
            off, d = cover.block[y][ci]
            basis = cat.hom_basis(z, y) if q.pm.cov else cat.hom_basis(y, z)
            for bi in range(d):
                act = q.pm.action_matrix(z, y, basis[bi])
                rows[off + bi] = vec_apply(v, act)
        ker[y] = kernel_into_quotient(rows, q.rels[y])
    dim_k = module_dim(ker)
    if dim_k == 0:
        return True
    ktop = top_vector(cover, ker)
    pdims = [
        sum(FunctorModule(cat, q.pm.cov, [x]).amb_dim) for x in range(n)
    ]
    return sum(ktop[x] * pdims[x] for x in range(n)) == dim_k
