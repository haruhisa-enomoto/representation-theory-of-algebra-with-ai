"""Two-term-complex-level exchange normalization for the dual-rotation law.

Status 2026-07-16: complete and recorded; all built-in checks pass (A2
reproduces the v3 6/6 bijection exactly) and the paired artifacts are
`data/op-invariance/complex_level_exchange.json` and
`results/op-invariance/complex_level_exchange.md`.

Fourth iteration of the O13 normalization (after
`legal_exchange_normalization.py`, "v3").  The hom-vacuum obstruction note
(`threads/op-invariance/notes/2026-07-16-081019-claude-loop-sector-hom-vacuum-obstruction.md`)
showed that on the loop control the stuck dual-rotated pieces admit no
module-level approximation in either direction, so the exchange is lifted
to the homotopy category of two-term complexes of covariant representable
projectives.  A bad piece is replaced by the minimized cocone of a greedy
covering chain map from the remaining summands, where the shifted stalks
(W-hat -> 0) for W in F are always-available ambient summands.

Conventions
-----------
* GF(2); zero-based QPA indecomposable indices; covariant right modules
  (claim 76 handedness).  All complexes are two-term complexes
  C = (P1 -d-> P0) of finite sums of covariant representables X^ =
  Hom(X, -), in homological degrees (-1, 0).
* Yoneda direction: a functor map X^ -> Y^ between covariant
  representables is given by an A-map g: Y -> X acting by
  PRE-composition (f in Hom(X, y) maps to mat_mul(g, f)).  A block map
  Phi: (+)_j X_j^ -> (+)_i Y_i^ is stored as rep(Phi)[i][j] = A-map
  Y_i -> X_j (target block index first); block reps compose like
  ordinary matrices: rep(Psi o Phi) = rep(Psi) * rep(Phi).  Verified at
  runtime: the chain-hom space from (0 -> X^) to (0 -> Y^) on A2_linear
  has dimension dim Hom_A(Y, X) (check 1).
* A complex is (s1, s0, dmat) with dmat[i][j] the A-map s0[i] -> s1[j]
  representing the differential component s1[j]^ -> s0[i]^.  H0 =
  coker d (a QuotientModule of P0), H-1 = ker d (componentwise left
  kernel of the ambient action of d); H-1 != 0 is the complex-level
  analogue of pd 2.
* Tr blocks: for quotient-closed E the v3 `pres` data gives the
  transpose complex ((+)_j X_j^ -> (+)_i z_i^) over the rest objects;
  it is split into connected components of the bipartite support of
  pres.  Zero columns of pres are exactly the Eperp objects (asserted);
  they are carried by the module part as stalks (0 -> X^) exactly as in
  v3, not duplicated as shifted stalks.  Blocks are homotopy-minimized.
* Piece list per (E, F): minimized Tr blocks, plus stalks (0 -> X^) for
  X in (E \\ F) u (Eperp \\ F) [module part], plus shifted stalks
  (W^ -> 0) for W in F [ambient summands: always part of the object,
  never counted in the module part, never tested bad].
* Exchange: chain maps (mod homotopy) from every other summand into the
  bad piece C are selected greedily towards joint surjectivity on H0(C)
  and joint surjectivity on H-1(C).  The ambient shifted stalks
  contribute maps in both degrees: their genuine chain maps
  (W^ -> 0) -> C (which land in ker d and hit H-1), and their
  degree-one maps W^[1] -> C[1], implemented as chain maps from the
  unshifted form (0 -> W^) (which land in C0 and hit H0 - these are
  exactly v3's F-projective epi sources, legal because the shifted
  stalk is an ambient summand).  Degree-0-only sourcing provably fails
  v3 parity: on A2 with E={1,2}=F the bad Tr block C = (0^ -> 1^) has
  Hom_K((1^->0), C) = 0, so H0(C) is not coverable and the cocone stays
  three-term.  The covering is mandatory on BOTH cohomologies (v3's
  "no epi -> stuck" semantics): an uncovered H-1 leaks into the
  replacement's H0 through the long exact sequence and fabricates
  acceptances (measured on A2 E={1}, F={1}), and an uncovered H0
  leaves the C0-degree part alive.  When the covering succeeds the
  replacement is the minimized cocone B1 -> B0 (+) C1 -> C0 of the
  combined map (contractible summands cancelled by block Gaussian
  elimination of invertible differential entries); its C0-degree part
  always cancels (split epi onto a projective), so the replacement is a
  genuine two-term complex in the (-1, 0) window.  When the covering
  fails no replacement is taken; the reduced shape of the best-effort
  cocone is recorded as the failure datum: "three-term" (both outer
  degrees survive), "shifted" (only the C0-degree part survives; taking
  it re-graded would be an illegal [1]-shift, measured to fabricate
  acceptances on A2 E={2}, F={2}), or "stuck" (no C0-part survives but
  H-1 was uncovered, or no useful chain map at all).
* Acceptance (per E, over submodule-closed F with |F| = |E|): after at
  most n+3 exchanges every piece has H-1 = 0 and H0 free of F-support,
  the total top count of (+)H0 is n - |F|, and (+)H0 is faithful over
  Gamma/(F).  Failure modes: stuck / three-term / shifted / cycle /
  blowup (complex ambient dimension cap 8x the total projective
  dimension).
* Scope is exactly the listed fixed algebras over GF(2).

Run at repository root:

    timeout 550 uv run python experiments/op-invariance/complex_level_exchange.py
"""
from __future__ import annotations

from datetime import datetime
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib/python"))

from subcat.faithful_oracle import FL1_CASES, oracle_program, parse_oracle  # noqa: E402
from subcat.qpa_closure import closure_families  # noqa: E402
from subcat.qpa_pipeline_lib import run_gap_program  # noqa: E402
from subcat.auslander_category import (  # noqa: E402
    AuslanderCategory,
    FunctorModule,
    QuotientModule,
    factoring_ideal_components,
    kernel_basis,
    mat_mul,
    projective_cover_lifts,
    radical_generators,
    rref,
    solve_in_span,
    vec_apply,
)

OUT_JSON = ROOT / "data/op-invariance/complex_level_exchange.json"
OUT_MD = ROOT / "results/op-invariance/complex_level_exchange.md"
V3_JSON = ROOT / "data/op-invariance/legal_exchange_normalization.json"
COMMAND = (
    "timeout 550 uv run python "
    "experiments/op-invariance/complex_level_exchange.py"
)
CONVENTIONS = (
    "GF(2); zero-based QPA indecomposable indices; covariant right modules "
    "(claim 76 handedness); pieces are two-term complexes (P1 -> P0) of "
    "sums of representables in degrees (-1, 0), differential stored as "
    "Yoneda A-map blocks dmat[i][j]: s0[i] -> s1[j]; H0 = coker, H-1 = ker; "
    "a legal exchange replaces a bad piece (F-support in H0 or H-1 != 0) by "
    "the minimized cocone of a greedy chain-map covering (jointly "
    "surjective on H0 and on H-1) from the remaining summands plus the "
    "ambient shifted stalks (W^ -> 0), W in F, the latter contributing "
    "both their degree-0 chain maps (into ker d, hitting H-1) and their "
    "degree-one maps W^[1] -> C[1] realized as chain maps from (0 -> W^) "
    "(into C0, hitting H0; v3's F-projective epi sources); the covering "
    "is mandatory on both H0 and H-1, otherwise no replacement is taken "
    "and the reduced cocone shape is recorded (three-term/shifted/stuck); "
    "acceptance = all H-1 = 0 + "
    "H0 F-support free + top count n-|F| + faithful over Gamma/(F); "
    "scope is exactly the listed fixed algebras over GF(2)"
)

EXTRA_CASES: dict[str, dict] = {
    "A2_linear": {
        "vertices": ["1", "2"],
        "arrows": [("a", "1", "2")],
        "mono": [],
        "bi": [],
    },
    "A3_linear": {
        "vertices": ["1", "2", "3"],
        "arrows": [("a", "1", "2"), ("b", "2", "3")],
        "mono": [],
        "bi": [],
    },
}

CASE_NAMES = ["A2_linear", "A3_linear", "A3_zigzag", "lollipop_r3"]


def get_case(name: str) -> dict:
    return EXTRA_CASES.get(name) or FL1_CASES[name]


# --------------------------------------------------------- GF(2) helpers


def gf2_rank(mat: list[int]) -> int:
    return len(rref(list(mat)))


def gf2_inverse(mat: list[int], dim: int) -> list[int]:
    """Inverse of a dim x dim row-int matrix (rows act on row vectors)."""
    aug = [mat[i] | (1 << (dim + i)) for i in range(dim)]
    r = 0
    for col in range(dim):
        piv = None
        for i in range(r, dim):
            if (aug[i] >> col) & 1:
                piv = i
                break
        if piv is None:
            raise AssertionError("gf2_inverse: singular matrix")
        aug[r], aug[piv] = aug[piv], aug[r]
        for i in range(dim):
            if i != r and (aug[i] >> col) & 1:
                aug[i] ^= aug[r]
        r += 1
    return [aug[i] >> dim for i in range(dim)]


def amap_zero(cat: AuslanderCategory, a: int) -> list[int]:
    """Zero A-map with source object a (rows = dims[a])."""
    return [0] * cat.dims[a]


def amap_nonzero(m: list[int]) -> bool:
    return any(m)


def amap_add(m1: list[int], m2: list[int]) -> list[int]:
    return [r1 ^ r2 for r1, r2 in zip(m1, m2)]


def amap_invertible(cat: AuslanderCategory, m: list[int], a: int, b: int) -> bool:
    """Is the A-map a -> b (matrix dims[a] x dims[b]) invertible?"""
    if cat.dims[a] != cat.dims[b]:
        return False
    return gf2_rank(m) == cat.dims[a]


# ------------------------------------------------------- per-case caches

_FLATPAIR: dict = {}
_CHAIN_CACHE: dict = {}


def clear_caches() -> None:
    _FLATPAIR.clear()
    _CHAIN_CACHE.clear()


def flatpair(cat: AuslanderCategory, a: int, b: int) -> list[int]:
    """Flattened hom basis of Hom_A(a, b)."""
    key = (a, b)
    if key not in _FLATPAIR:
        _FLATPAIR[key] = [
            cat.flatten(m, cat.dims[b]) for m in cat.hom_basis(a, b)
        ]
    return _FLATPAIR[key]


# ------------------------------------------------------ two-term complex


def yoneda_rows(
    cat: AuslanderCategory,
    src_pm: FunctorModule,
    dst_pm: FunctorModule,
    amap: list[list[list[int]]],
    y: int,
) -> list[int]:
    """Ambient action rows at object y of the Yoneda block map
    src_pm -> dst_pm given by amap[i][j]: dst_obj[i] -> src_obj[j]."""
    rows = [0] * src_pm.amb_dim[y]
    for j, a in enumerate(src_pm.summands):
        off_s, ds = src_pm.block[y][j]
        if ds == 0:
            continue
        basis_a = cat.hom_basis(a, y)
        for i, b in enumerate(dst_pm.summands):
            m = amap[i][j]
            if not amap_nonzero(m):
                continue
            off_d, dd = dst_pm.block[y][i]
            if dd == 0:
                continue  # Hom(b, y) = 0: composite is zero
            fl = flatpair(cat, b, y)
            for bi in range(ds):
                comp = mat_mul(m, basis_a[bi], cat.dims[y])
                tag = solve_in_span(fl, cat.flatten(comp, cat.dims[y]))
                if tag is None:
                    raise AssertionError("Yoneda composite left hom span")
                rows[off_s + bi] |= tag << off_d
    return rows


class Cx:
    """Two-term complex (P1 -d-> P0) of covariant representable sums.

    dmat[i][j] (i over s0, j over s1) is the A-map s0[i] -> s1[j]
    representing the differential component s1[j]^ -> s0[i]^."""

    def __init__(self, cat: AuslanderCategory, s1: list[int], s0: list[int],
                 dmat: list[list[list[int]]]):
        self.cat = cat
        self.s1 = list(s1)
        self.s0 = list(s0)
        self.dmat = dmat
        self.p1 = FunctorModule(cat, True, self.s1)
        self.p0 = FunctorModule(cat, True, self.s0)
        self._drows: dict[int, list[int]] = {}
        self._ker: dict[int, list[int]] | None = None
        self._h0: QuotientModule | None = None

    def d_rows(self, y: int) -> list[int]:
        if y not in self._drows:
            self._drows[y] = yoneda_rows(
                self.cat, self.p1, self.p0, self.dmat, y
            )
        return self._drows[y]

    def ker(self) -> dict[int, list[int]]:
        if self._ker is None:
            self._ker = {
                y: rref(kernel_basis(self.d_rows(y), 0))
                for y in range(self.cat.n)
            }
        return self._ker

    def h0(self) -> QuotientModule:
        if self._h0 is None:
            self._h0 = QuotientModule(
                self.p0,
                {y: list(self.d_rows(y)) for y in range(self.cat.n)},
            )
        return self._h0

    def has_kernel(self) -> bool:
        return any(self.ker()[y] for y in range(self.cat.n))

    def is_empty(self) -> bool:
        return not self.s1 and not self.s0

    def total_dim(self) -> int:
        return sum(self.p1.amb_dim) + sum(self.p0.amb_dim)

    def sig(self) -> tuple:
        return (
            tuple(self.s1),
            tuple(self.s0),
            tuple(tuple(tuple(m) for m in row) for row in self.dmat),
        )


def stalk0(cat: AuslanderCategory, x: int) -> Cx:
    """Module stalk (0 -> X^)."""
    return Cx(cat, [], [x], [[]])


def stalk1(cat: AuslanderCategory, w: int) -> Cx:
    """Shifted stalk (W^ -> 0)."""
    return Cx(cat, [w], [], [])


def has_support(q: QuotientModule, f_set) -> bool:
    d = q.dims()
    return any(d[w] for w in f_set)


def piece_top(q: QuotientModule) -> list[int]:
    cat = q.pm.cat
    n = cat.n
    rad: dict[int, list[int]] = {y: [] for y in range(n)}
    for y in range(n):
        for z, hmat in radical_generators(cat, y, q.pm.cov):
            act = q.pm.action_matrix(y, z, hmat)
            for bi in range(q.pm.amb_dim[y]):
                rad[z].append(act[bi])
    out = []
    for y in range(n):
        r = q.rels[y]
        plus = rref(list(r) + rad[y])
        out.append((q.pm.amb_dim[y] - len(r)) - (len(plus) - len(r)))
    return out


# --------------------------------------------------- chain maps mod htpy


def chain_homs(cat: AuslanderCategory, U: Cx, C: Cx) -> list[tuple]:
    """Basis of the chain-hom space Hom(U, C) modulo homotopy.

    Each element is (g1, g0): g1[l][j] = A-map C.s1[l] -> U.s1[j]
    (component f1: U.P1 -> C.P1), g0[k][i] = A-map C.s0[k] -> U.s0[i]
    (component f0: U.P0 -> C.P0), satisfying dC o f1 = f0 o dU."""
    key = (U.sig(), C.sig())
    if key in _CHAIN_CACHE:
        return _CHAIN_CACHE[key]
    g1_slot: dict[tuple[int, int], tuple[int, list]] = {}
    g0_slot: dict[tuple[int, int], tuple[int, list]] = {}
    base = 0
    for l, cl in enumerate(C.s1):
        for j, uj in enumerate(U.s1):
            b = cat.hom_basis(cl, uj)
            g1_slot[(l, j)] = (base, b)
            base += len(b)
    for k, ck in enumerate(C.s0):
        for i, ui in enumerate(U.s0):
            b = cat.hom_basis(ck, ui)
            g0_slot[(k, i)] = (base, b)
            base += len(b)
    total = base
    if total == 0:
        _CHAIN_CACHE[key] = []
        return []
    # chain condition dC o f1 + f0 o dU = 0: equations indexed by
    # (k over C.s0, j over U.s1), valued in matrices C.s0[k] -> U.s1[j]
    eq_off: dict[tuple[int, int], int] = {}
    w = 0
    for k, ck in enumerate(C.s0):
        for j, uj in enumerate(U.s1):
            eq_off[(k, j)] = w
            w += cat.dims[ck] * cat.dims[uj]
    effect = [0] * total
    for (l, j), (b0, basis) in g1_slot.items():
        uj = U.s1[j]
        for bi, m in enumerate(basis):
            acc = 0
            for k in range(len(C.s0)):
                dm = C.dmat[k][l]
                if amap_nonzero(dm):
                    comp = mat_mul(dm, m, cat.dims[uj])
                    acc |= cat.flatten(comp, cat.dims[uj]) << eq_off[(k, j)]
            effect[b0 + bi] = acc
    for (k, i), (b0, basis) in g0_slot.items():
        for bi, m in enumerate(basis):
            acc = 0
            for j, uj in enumerate(U.s1):
                dm = U.dmat[i][j]
                if amap_nonzero(dm):
                    comp = mat_mul(m, dm, cat.dims[uj])
                    acc |= cat.flatten(comp, cat.dims[uj]) << eq_off[(k, j)]
            effect[b0 + bi] = acc
    sols = kernel_basis(effect, 0)
    # homotopy subspace: h[l][i] in Hom(C.s1[l], U.s0[i]) induces
    # g1 = h o dU (per slot (l, j)), g0 = dC o h (per slot (k, i))
    hvecs: list[int] = []
    for l, cl in enumerate(C.s1):
        for i, ui in enumerate(U.s0):
            for m in cat.hom_basis(cl, ui):
                vec = 0
                for j, uj in enumerate(U.s1):
                    dm = U.dmat[i][j]
                    if amap_nonzero(dm):
                        comp = mat_mul(m, dm, cat.dims[uj])
                        b0, _ = g1_slot[(l, j)]
                        tag = solve_in_span(
                            flatpair(cat, cl, uj),
                            cat.flatten(comp, cat.dims[uj]),
                        )
                        if tag is None:
                            raise AssertionError("homotopy g1 left hom span")
                        vec |= tag << b0
                for k, ck in enumerate(C.s0):
                    dm = C.dmat[k][l]
                    if amap_nonzero(dm):
                        comp = mat_mul(dm, m, cat.dims[ui])
                        b0, _ = g0_slot[(k, i)]
                        tag = solve_in_span(
                            flatpair(cat, ck, ui),
                            cat.flatten(comp, cat.dims[ui]),
                        )
                        if tag is None:
                            raise AssertionError("homotopy g0 left hom span")
                        vec |= tag << b0
                if vec:
                    hvecs.append(vec)
    hspan = rref(hvecs)
    out = []
    seen: list[int] = []
    for tag in sols:
        red = tag
        for b in hspan:
            red = min(red, red ^ b)
        for b in seen:
            red = min(red, red ^ b)
        if not red:
            continue
        seen = rref(seen + [red])
        g1 = [
            [amap_zero(cat, cl) for _ in U.s1] for cl in C.s1
        ]
        g0 = [
            [amap_zero(cat, ck) for _ in U.s0] for ck in C.s0
        ]
        for (l, j), (b0, basis) in g1_slot.items():
            for bi, m in enumerate(basis):
                if (red >> (b0 + bi)) & 1:
                    g1[l][j] = amap_add(g1[l][j], m)
        for (k, i), (b0, basis) in g0_slot.items():
            for bi, m in enumerate(basis):
                if (red >> (b0 + bi)) & 1:
                    g0[k][i] = amap_add(g0[k][i], m)
        out.append((g1, g0))
    _CHAIN_CACHE[key] = out
    return out


# ------------------------------------------------- complex minimization


def minimize3(
    cat: AuslanderCategory,
    sm1: list[int],
    t0: list[int],
    t1: list[int],
    amat: list[list[list[int]]],
    bmat: list[list[list[int]]],
) -> tuple[list[int], list[int], list[int], list, list]:
    """Cancel homotopy-contractible summand pairs of the three-term
    complex T-1 -> T0 -> T1 (degrees -1, 0, 1).

    amat[i][j]: A-map t0[i] -> sm1[j] (rep of d: T-1 -> T0);
    bmat[k][i]: A-map t1[k] -> t0[i] (rep of d: T0 -> T1).
    Gaussian elimination on invertible entries; the composite stays zero
    and cancelled rows/columns are asserted to vanish."""
    sm1 = list(sm1)
    t0 = list(t0)
    t1 = list(t1)
    amat = [[list(m) for m in row] for row in amat]
    bmat = [[list(m) for m in row] for row in bmat]
    while True:
        # prefer cancelling a T0/T1 pair (kills C0-degree summands)
        pair = None
        for k in range(len(t1)):
            for i in range(len(t0)):
                if amap_invertible(cat, bmat[k][i], t1[k], t0[i]):
                    pair = ("b", k, i)
                    break
            if pair:
                break
        if pair is None:
            for i in range(len(t0)):
                for j in range(len(sm1)):
                    if amap_invertible(cat, amat[i][j], t0[i], sm1[j]):
                        pair = ("a", i, j)
                        break
                if pair:
                    break
        if pair is None:
            break
        if pair[0] == "b":
            _, k0, i0 = pair
            dim = cat.dims[t1[k0]]
            inv = gf2_inverse(bmat[k0][i0], dim)  # t0[i0] -> t1[k0]
            # column operations E[i0][i2] = inv * B[k0][i2]
            emap = {}
            for i2 in range(len(t0)):
                if i2 == i0 or not amap_nonzero(bmat[k0][i2]):
                    continue
                emap[i2] = mat_mul(inv, bmat[k0][i2], cat.dims[t0[i2]])
            # update A row i0 = A[i0] + sum E[i0][i2] * A[i2]
            for i2, c in emap.items():
                for j in range(len(sm1)):
                    if amap_nonzero(amat[i2][j]):
                        amat[i0][j] = amap_add(
                            amat[i0][j],
                            mat_mul(c, amat[i2][j], cat.dims[sm1[j]]),
                        )
            for j in range(len(sm1)):
                if amap_nonzero(amat[i0][j]):
                    raise AssertionError("minimize: A row failed to vanish")
            # update B block
            for i2, c in emap.items():
                for k2 in range(len(t1)):
                    if k2 == k0 or not amap_nonzero(bmat[k2][i0]):
                        continue
                    bmat[k2][i2] = amap_add(
                        bmat[k2][i2],
                        mat_mul(bmat[k2][i0], c, cat.dims[t0[i2]]),
                    )
            del bmat[k0]
            for row in bmat:
                del row[i0]
            del amat[i0]
            del t1[k0]
            del t0[i0]
        else:
            _, i0, j0 = pair
            dim = cat.dims[t0[i0]]
            inv = gf2_inverse(amat[i0][j0], dim)  # sm1[j0] -> t0[i0]
            for i2 in range(len(t0)):
                if i2 == i0 or not amap_nonzero(amat[i2][j0]):
                    continue
                c = mat_mul(amat[i2][j0], inv, cat.dims[t0[i0]])
                for j in range(len(sm1)):
                    if amap_nonzero(amat[i0][j]):
                        amat[i2][j] = amap_add(
                            amat[i2][j],
                            mat_mul(c, amat[i0][j], cat.dims[sm1[j]]),
                        )
                for k in range(len(t1)):
                    if amap_nonzero(bmat[k][i2]):
                        bmat[k][i0] = amap_add(
                            bmat[k][i0],
                            mat_mul(bmat[k][i2], c, cat.dims[t0[i0]]),
                        )
            for k in range(len(t1)):
                if amap_nonzero(bmat[k][i0]):
                    raise AssertionError("minimize: B column failed to vanish")
            del amat[i0]
            for row in amat:
                del row[j0]
            for row in bmat:
                del row[i0]
            del t0[i0]
            del sm1[j0]
    return sm1, t0, t1, amat, bmat


def minimize_two_term(cat: AuslanderCategory, cx: Cx) -> Cx:
    """Homotopy-minimize a two-term complex (strip contractibles)."""
    _, t0, t1, _, bmat = minimize3(
        cat, [], list(cx.s1), list(cx.s0), [[] for _ in cx.s1], cx.dmat
    )
    return Cx(cat, t0, t1, bmat)


def split_blocks(cat: AuslanderCategory, cx: Cx) -> list[Cx]:
    """Connected components of the bipartite support of the differential."""
    nr, nc = len(cx.s0), len(cx.s1)
    parent = list(range(nr + nc))

    def find(a: int) -> int:
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    def union(a: int, b: int) -> None:
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb

    for i in range(nr):
        for j in range(nc):
            if amap_nonzero(cx.dmat[i][j]):
                union(i, nr + j)
    groups: dict[int, tuple[list[int], list[int]]] = {}
    for i in range(nr):
        groups.setdefault(find(i), ([], []))[0].append(i)
    for j in range(nc):
        groups.setdefault(find(nr + j), ([], []))[1].append(j)
    out = []
    for rows_c, cols_c in groups.values():
        s0 = [cx.s0[i] for i in rows_c]
        s1 = [cx.s1[j] for j in cols_c]
        dmat = [[cx.dmat[i][j] for j in cols_c] for i in rows_c]
        out.append(Cx(cat, s1, s0, dmat))
    return out


# --------------------------------------------------------- the exchange


def complex_exchange(
    cat: AuslanderCategory, bad: Cx, sources: list[Cx]
) -> tuple[Cx | None, str]:
    """Exchange the bad piece along the minimized cocone of a greedy
    covering chain map from the sources.  Returns (piece, tag) with tag
    in {"two-term", "shifted"} or (None, "stuck"/"three-term")."""
    n = cat.n
    ker_c = bad.ker()
    h0_span = {y: list(bad.h0().rels[y]) for y in range(n)}
    h0_need = {y: bad.p0.amb_dim[y] for y in range(n)}
    hm1_span: dict[int, list[int]] = {y: [] for y in range(n)}
    hm1_need = {y: len(ker_c[y]) for y in range(n)}

    def covered() -> bool:
        return all(
            len(h0_span[y]) == h0_need[y]
            and len(hm1_span[y]) == hm1_need[y]
            for y in range(n)
        )

    chosen: list[tuple[Cx, list, list]] = []
    for u in sources:
        if covered():
            break
        for g1, g0 in chain_homs(cat, u, bad):
            if covered():
                break
            useful = False
            for y in range(n):
                if u.p0.amb_dim[y] == 0:
                    continue
                rows0 = yoneda_rows(cat, u.p0, bad.p0, g0, y)
                for v in rows0:
                    red = v
                    for b in h0_span[y]:
                        red = min(red, red ^ b)
                    if red:
                        h0_span[y] = rref(h0_span[y] + [red])
                        useful = True
            ker_u = u.ker()
            for y in range(n):
                if not ker_u[y]:
                    continue
                rows1 = yoneda_rows(cat, u.p1, bad.p1, g1, y)
                for v in ker_u[y]:
                    img = vec_apply(v, rows1)
                    red = img
                    for b in hm1_span[y]:
                        red = min(red, red ^ b)
                    if red:
                        hm1_span[y] = rref(hm1_span[y] + [red])
                        useful = True
            if useful:
                chosen.append((u, g1, g0))
    if not chosen:
        return None, "stuck"
    # cocone: T-1 = B1, T0 = B0 (+) C1, T1 = C0
    sm1: list[int] = []
    t0: list[int] = []
    for u, _, _ in chosen:
        sm1.extend(u.s1)
        t0.extend(u.s0)
    n_b0 = len(t0)
    t0.extend(bad.s1)
    t1 = list(bad.s0)
    amat: list[list[list[int]]] = []
    col_base = []
    cb = 0
    for u, _, _ in chosen:
        col_base.append(cb)
        cb += len(u.s1)
    # B0 rows: block-diagonal dU
    for t, (u, _, _) in enumerate(chosen):
        for i2 in range(len(u.s0)):
            row = []
            for t2, (u2, _, _) in enumerate(chosen):
                for j2 in range(len(u2.s1)):
                    if t2 == t:
                        row.append(u.dmat[i2][j2])
                    else:
                        row.append(amap_zero(cat, u.s0[i2]))
            amat.append(row)
    # C1 rows: f1 components
    for l in range(len(bad.s1)):
        row = []
        for t, (u, g1, _) in enumerate(chosen):
            for j2 in range(len(u.s1)):
                row.append(g1[l][j2])
        amat.append(row)
    bmat: list[list[list[int]]] = []
    for k in range(len(bad.s0)):
        row = []
        for t, (u, _, g0) in enumerate(chosen):
            for i2 in range(len(u.s0)):
                row.append(g0[k][i2])
        for l in range(len(bad.s1)):
            row.append(bad.dmat[k][l])
        bmat.append(row)
    # composite must vanish (chain condition, block form)
    for k in range(len(t1)):
        for j in range(len(sm1)):
            acc = amap_zero(cat, t1[k])
            for i in range(len(t0)):
                if amap_nonzero(bmat[k][i]) and amap_nonzero(amat[i][j]):
                    acc = amap_add(
                        acc, mat_mul(bmat[k][i], amat[i][j], cat.dims[sm1[j]])
                    )
            if amap_nonzero(acc):
                raise AssertionError("cocone composite nonzero")
    was_covered = covered()
    sm1, t0, t1, amat, bmat = minimize3(cat, sm1, t0, t1, amat, bmat)
    if was_covered:
        if t1:
            raise AssertionError(
                "covered exchange left a C0-degree part after reduction"
            )
        return Cx(cat, sm1, t0, amat), "two-term"
    # covering failed: no replacement (v3 "no epi -> stuck" semantics);
    # record the reduced shape of the best-effort cocone as the datum
    if t1 and sm1:
        return None, "three-term"
    if t1:
        return None, "shifted"
    return None, "stuck"


# --------------------------------------------------------- faithfulness


def faithful_sum(
    pieces: list[QuotientModule], f_set, cat: AuslanderCategory
) -> bool:
    n = cat.n
    for y in range(n):
        if y in f_set:
            continue
        for z in range(n):
            if z in f_set:
                continue
            basis = cat.hom_basis(y, z)
            if not basis:
                continue
            rows = []
            for hmat in basis:
                acc = 0
                shift = 0
                for q in pieces:
                    act = q.pm.action_matrix(y, z, hmat)
                    for bi in range(q.pm.amb_dim[y]):
                        img = act[bi]
                        for b in q.rels[z]:
                            img = min(img, img ^ b)
                        acc |= img << shift
                        shift += q.pm.amb_dim[z]
                rows.append(acc)
            kill_tags = kernel_basis(rows, 0)
            if not kill_tags:
                continue
            width = cat.dims[z]
            fac_flat: list[int] = []
            for e in f_set:
                for f1 in cat.hom_basis(y, e):
                    for f2 in cat.hom_basis(e, z):
                        fac_flat.append(
                            cat.flatten(mat_mul(f1, f2, width), width)
                        )
            fac_flat = rref(fac_flat)
            for tag in kill_tags:
                acc_mat = [0] * cat.dims[y]
                idx = 0
                t = tag
                while t:
                    if t & 1:
                        hb = basis[idx]
                        for r_i in range(cat.dims[y]):
                            acc_mat[r_i] ^= hb[r_i]
                    t >>= 1
                    idx += 1
                flat = cat.flatten(acc_mat, width)
                red = flat
                for b in fac_flat:
                    red = min(red, red ^ b)
                if red:
                    return False
    return True


# ------------------------------------------------------- Tr construction


def tr_presentation(
    cat: AuslanderCategory, e: frozenset, rest_objs: list[int]
) -> tuple[list[int], list[list[list[int]]]]:
    """v3 pres data: minimal generators z_i of the ideal through add(E)
    inside the contravariant projective over the rest objects; pres[i][j]
    is the A-map z_i -> x_j."""
    tr_summands: list[int] = []
    pres: list[list[list[int]]] = []
    if rest_objs and e:
        proj_c = FunctorModule(cat, False, rest_objs)
        k1 = factoring_ideal_components(cat, proj_c, e)
        lifts = projective_cover_lifts(proj_c, k1)
        for z, v in lifts:
            tr_summands.append(z)
            mats = []
            for si, x in enumerate(rest_objs):
                off, d = proj_c.block[z][si]
                coeffs = (v >> off) & ((1 << d) - 1)
                mat = [0] * cat.dims[z]
                idx = 0
                cc = coeffs
                while cc:
                    if cc & 1:
                        hb = cat.hom_basis(z, x)[idx]
                        for r_i in range(cat.dims[z]):
                            mat[r_i] ^= hb[r_i]
                    cc >>= 1
                    idx += 1
                mats.append(mat)
            pres.append(mats)
    return tr_summands, pres


def v3_tr_dims(
    cat: AuslanderCategory,
    tr_summands: list[int],
    pres: list[list[list[int]]],
    rest_objs: list[int],
) -> list[int]:
    """Component dimensions of the v3 Tr quotient module (inline rerun of
    the v3 tr_rels construction), for the H0 cross-check."""
    n = cat.n
    if not tr_summands:
        return [0] * n
    pm_tr = FunctorModule(cat, True, tr_summands)
    tr_rels: dict[int, list[int]] = {y: [] for y in range(n)}
    for y in range(n):
        vecs = []
        for sj, x in enumerate(rest_objs):
            for g in cat.hom_basis(x, y):
                vec = 0
                for i, z in enumerate(tr_summands):
                    comp = mat_mul(pres[i][sj], g, cat.dims[y])
                    flat = [
                        cat.flatten(m, cat.dims[y])
                        for m in cat.hom_basis(z, y)
                    ]
                    tag = solve_in_span(flat, cat.flatten(comp, cat.dims[y]))
                    if tag is None:
                        raise AssertionError("dual image escaped")
                    off, _ = pm_tr.block[y][i]
                    vec |= tag << off
                vecs.append(vec)
        tr_rels[y] = rref(vecs)
    return QuotientModule(pm_tr, tr_rels).dims()


def tr_blocks(
    cat: AuslanderCategory,
    e: frozenset,
    rest_objs: list[int],
    eperp: list[int],
) -> tuple[list[Cx], list[int]]:
    """Minimized relation-connectivity blocks of the transpose complex
    ((+)_j X_j^ -> (+)_i z_i^).  Zero columns of pres are asserted to be
    exactly the Eperp objects and are dropped (the module part carries
    them, matching v3).  Also returns the v3 Tr dims for the cross-check."""
    tr_summands, pres = tr_presentation(cat, e, rest_objs)
    nr = len(tr_summands)
    zero_cols = [
        j
        for j in range(len(rest_objs))
        if all(not amap_nonzero(pres[i][j]) for i in range(nr))
    ]
    if {rest_objs[j] for j in zero_cols} != set(eperp):
        raise AssertionError(
            f"zero pres columns {sorted(rest_objs[j] for j in zero_cols)} "
            f"!= Eperp {sorted(eperp)} for E={sorted(e)}"
        )
    keep_cols = [j for j in range(len(rest_objs)) if j not in set(zero_cols)]
    s1 = [rest_objs[j] for j in keep_cols]
    s0 = list(tr_summands)
    dmat = [[pres[i][j] for j in keep_cols] for i in range(nr)]
    full = Cx(cat, s1, s0, dmat)
    blocks: list[Cx] = []
    for blk in split_blocks(cat, full):
        m = minimize_two_term(cat, blk)
        if m.is_empty():
            continue
        blocks.extend(
            b for b in split_blocks(cat, m) if not b.is_empty()
        )
    v3dims = v3_tr_dims(cat, tr_summands, pres, rest_objs)
    h0dims = [0] * cat.n
    for b in blocks:
        for y, d in enumerate(b.h0().dims()):
            h0dims[y] += d
    if h0dims != v3dims:
        raise AssertionError(
            f"H0 of Tr blocks {h0dims} != v3 Tr dims {v3dims} "
            f"for E={sorted(e)}"
        )
    return blocks, v3dims


# --------------------------------------------------------------- checks


def yoneda_direction_check(cat: AuslanderCategory) -> int:
    """Check 1: chain-hom dim from (0 -> X^) to (0 -> Y^) equals
    dim Hom_A(Y, X)."""
    pairs = 0
    for x in range(cat.n):
        for y in range(cat.n):
            got = len(chain_homs(cat, stalk0(cat, x), stalk0(cat, y)))
            want = len(cat.hom_basis(y, x))
            if got != want:
                raise AssertionError(
                    f"Yoneda direction: dim chain-hom((0->{x}^),(0->{y}^)) "
                    f"= {got} but dim Hom_A({y},{x}) = {want}"
                )
            pairs += 1
    return pairs


# ------------------------------------------------------------- the sweep


def analyze_case(name: str) -> dict:
    config = get_case(name)
    status, output = run_gap_program(oracle_program(config), 600)
    if status != "ok":
        raise RuntimeError((name, "oracle", output[-2000:]))
    parsed = parse_oracle(output)
    cat = AuslanderCategory(parsed)
    clear_caches()
    n = cat.n
    lq, ls = closure_families(n, parsed["dimensions"], parsed["images"])
    fam_q = sorted({frozenset(c) for c in lq}, key=lambda c: (len(c), sorted(c)))
    fam_s = sorted({frozenset(c) for c in ls}, key=lambda c: (len(c), sorted(c)))

    if name == "A2_linear":
        pairs = yoneda_direction_check(cat)
        print(f"check1 (Yoneda direction, A2): OK over {pairs} stalk pairs")

    base = sum(
        sum(FunctorModule(cat, True, [x]).amb_dim) for x in range(n)
    )
    dim_cap = 8 * base

    records = []
    h0_checked = 0
    for e in fam_q:
        rest_objs = [x for x in range(n) if x not in e]
        eperp = [
            x
            for x in rest_objs
            if all(len(cat.hom_basis(w, x)) == 0 for w in e)
        ]
        blocks, _ = tr_blocks(cat, e, rest_objs, eperp)
        h0_checked += 1

        accepted: list[list[int]] = []
        details = []
        for f in fam_s:
            if len(f) != len(e):
                continue
            pieces: list[Cx] = list(blocks)
            for x in sorted(e):
                if x not in f:
                    pieces.append(stalk0(cat, x))
            for x in eperp:
                if x not in f:
                    pieces.append(stalk0(cat, x))
            ambient = [stalk1(cat, w) for w in sorted(f)]
            # degree-one chain maps W^[1] -> C[1] from the ambient
            # shifted stalks, implemented as chain maps from the
            # unshifted form (0 -> W^): these hit H0 (the v3 F-projective
            # epi sources; Ext-level legality via the ambient summand)
            ambient_deg1 = [stalk0(cat, w) for w in sorted(f)]
            outcome = "ok"
            events: list[str] = []
            seen_states = set()
            for _ in range(n + 3):
                if sum(p.total_dim() for p in pieces) > dim_cap:
                    outcome = "blowup"
                    break
                state = tuple(sorted(p.sig() for p in pieces))
                if state in seen_states:
                    outcome = "cycle"
                    break
                seen_states.add(state)
                bad_idx = None
                for i, p in enumerate(pieces):
                    if has_support(p.h0(), f) or p.has_kernel():
                        bad_idx = i
                        break
                if bad_idx is None:
                    break
                bad = pieces.pop(bad_idx)
                new_piece, tag = complex_exchange(
                    cat, bad, pieces + ambient + ambient_deg1
                )
                events.append(tag)
                if new_piece is None:
                    outcome = tag
                    break
                if not new_piece.is_empty():
                    pieces.append(new_piece)
            else:
                outcome = "cycle"
            record: dict = {
                "F": sorted(f),
                "outcome": outcome,
                "events": events,
            }
            if outcome == "ok":
                h0s = [p.h0() for p in pieces]
                tops = [sum(piece_top(q)) for q in h0s]
                record["top_total"] = sum(tops)
                record["summand_ok"] = sum(tops) == n - len(f)
                record["faithful"] = faithful_sum(h0s, f, cat)
                record["accepted"] = (
                    record["summand_ok"] and record["faithful"]
                )
            else:
                record["accepted"] = False
            details.append(record)
            if record["accepted"]:
                accepted.append(sorted(f))
        records.append(
            {
                "E": sorted(e),
                "size": len(e),
                "accepted": accepted,
                "details": details,
            }
        )
    print(
        f"check2 (H0 of Tr blocks == v3 Tr dims, {name}): OK over "
        f"{h0_checked} quotient-closed E"
    )
    unique = all(len(r["accepted"]) == 1 for r in records)
    image_counts: dict[tuple, int] = {}
    for r in records:
        for f in r["accepted"]:
            image_counts[tuple(f)] = image_counts.get(tuple(f), 0) + 1
    bijection = (
        unique
        and all(v == 1 for v in image_counts.values())
        and len(image_counts) == len(records)
    )
    ev_totals: dict[str, int] = {}
    out_totals: dict[str, int] = {}
    for r in records:
        for det in r["details"]:
            out_totals[det["outcome"]] = out_totals.get(det["outcome"], 0) + 1
            for ev in det["events"]:
                ev_totals[ev] = ev_totals.get(ev, 0) + 1
    return {
        "n": n,
        "num_q_closed": len(fam_q),
        "unique": unique,
        "bijection": bijection,
        "outcome_totals": out_totals,
        "event_totals": ev_totals,
        "records": records,
    }


def check_a2_against_v3(result: dict) -> None:
    if not V3_JSON.exists():
        print("check3 (A2 map vs v3): SKIPPED (v3 data file missing)")
        return
    v3 = json.loads(V3_JSON.read_text())
    v3_map = {
        tuple(rec["E"]): [tuple(f) for f in rec["accepted"]]
        for rec in v3["results"]["A2_linear"]["records"]
    }
    my_map = {
        tuple(rec["E"]): [tuple(f) for f in rec["accepted"]]
        for rec in result["records"]
    }
    if my_map != v3_map:
        raise AssertionError(
            f"A2 map differs from v3: mine={my_map} v3={v3_map}"
        )
    print("check3 (A2 map vs v3 6/6 bijection): OK")


def main() -> None:
    results = {}
    for name in CASE_NAMES:
        results[name] = analyze_case(name)
        r = results[name]
        if name == "A2_linear":
            check_a2_against_v3(r)
        stats = {
            "unique-image": sum(
                1 for rec in r["records"] if len(rec["accepted"]) == 1
            ),
            "none": sum(
                1 for rec in r["records"] if not rec["accepted"]
            ),
            "multi": sum(
                1 for rec in r["records"] if len(rec["accepted"]) > 1
            ),
        }
        print(
            f"{name}: n={r['n']} #LQ={r['num_q_closed']} "
            f"unique={r['unique']} bijection={r['bijection']} {stats} "
            f"outcomes={r['outcome_totals']} events={r['event_totals']}"
        )
    stamp = datetime.now().astimezone().isoformat(timespec="seconds")
    payload = {
        "script": "experiments/op-invariance/complex_level_exchange.py",
        "command": COMMAND,
        "conventions": CONVENTIONS,
        "date": stamp,
        "results": results,
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=1, sort_keys=True))
    lines = [
        "# Two-term-complex-level exchange normalization",
        "",
        f"Script: `{payload['script']}`",
        f"Command: `{COMMAND}`",
        f"Date: {stamp}",
        f"Conventions: {CONVENTIONS}",
        "",
        "| case | n | #LQ | unique | none | multi | three-term | shifted "
        "| bijection |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---|",
    ]
    for name in CASE_NAMES:
        r = results[name]
        uni = sum(1 for rec in r["records"] if len(rec["accepted"]) == 1)
        non = sum(1 for rec in r["records"] if not rec["accepted"])
        mul = sum(1 for rec in r["records"] if len(rec["accepted"]) > 1)
        tt = r["event_totals"].get("three-term", 0)
        sh = r["event_totals"].get("shifted", 0)
        lines.append(
            f"| {name} | {r['n']} | {r['num_q_closed']} | {uni} | {non} | "
            f"{mul} | {tt} | {sh} | {r['bijection']} |"
        )
    lines.append("")
    lines.append(
        "Outcome totals per case (over all (E, F) attempts with "
        "|F| = |E|): "
        + "; ".join(
            f"{name}: {results[name]['outcome_totals']}"
            for name in CASE_NAMES
        )
    )
    lines.append("")
    for name in CASE_NAMES:
        r = results[name]
        lines.append(f"## {name}: accepted map")
        lines.append("")
        for rec in r["records"]:
            lines.append(
                f"- E={rec['E']} -> "
                f"{rec['accepted'] if rec['accepted'] else 'NONE'}"
            )
        lines.append("")
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(lines) + "\n")
    print(f"wrote {OUT_JSON.relative_to(ROOT)} and {OUT_MD.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
