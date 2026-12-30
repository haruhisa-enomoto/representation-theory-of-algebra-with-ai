"""QPA-backed quotient- and submodule-closed lattices.

All module theory is delegated to the Rust QPA port (`import qpa`); this module
only assembles QPA's answers.  In particular closure is computed from QPA's own
`TraceOfModule` (`MatrixModule.right_fac_approximation`) and `RejectOfModule`
(`MatrixModule.reject_of`), and uses collective generation, as it must:

    t_C(X) = sum_{Y in C} t_Y(X),        r_C(X) = intersect_{Y in C} r_Y(X).

Testing single-module quotients instead is the classic wrong criterion; it
reports 26 quotient-closed subcategories for peak `A_3` where the answer is 24.
`test_qpa_lattice.py` pins that fixture.

`Closure.families()` enumerates all `2^|ind A|` subsets and is therefore limited
to roughly twelve indecomposables.  For anything larger use `subcat.qpa_horn`,
which turns the same trace and reject data into Horn rules and hands the closed-
set count to the Rust profiler in `lib/rust/op_profile`; the two agree by test.

The only mathematics written here is GF(p) row reduction applied to matrices QPA
produced.
"""

from __future__ import annotations

import itertools
from collections.abc import Iterable, Iterator, Sequence

import qpa

__all__ = [
    "rref",
    "spans_everything",
    "intersect_spans",
    "to_int",
    "hom_rows",
    "enumerate_ind",
    "enumerate_ind_by_knitting",
    "hom_matrix",
    "arrow_int_matrices",
    "twist_module",
    "Closure",
    "profile",
]


# --------------------------------------------------------- GF(p) row reduction

def rref(rows: Sequence[Sequence[int]], ncols: int, p: int) -> list[list[int]]:
    """Reduced row echelon form over GF(p), zero rows dropped."""
    work = [[x % p for x in r] for r in rows if any(x % p for x in r)]
    pivot = 0
    for col in range(ncols):
        sel = next((i for i in range(pivot, len(work)) if work[i][col]), None)
        if sel is None:
            continue
        work[pivot], work[sel] = work[sel], work[pivot]
        inv = pow(work[pivot][col], p - 2, p)
        work[pivot] = [(x * inv) % p for x in work[pivot]]
        for i in range(len(work)):
            if i != pivot and work[i][col]:
                f = work[i][col]
                work[i] = [(a - f * b) % p for a, b in zip(work[i], work[pivot])]
        pivot += 1
        if pivot == len(work):
            break
    return [r for r in work[:pivot] if any(r)]


def spans_everything(rows: Sequence[Sequence[int]], d: int, p: int) -> bool:
    return len(rref(rows, d, p)) == d


def intersect_spans(a: Sequence[Sequence[int]], b: Sequence[Sequence[int]],
                    d: int, p: int) -> list[list[int]]:
    """Zassenhaus: a basis of rowspace(a) cap rowspace(b) inside GF(p)^d."""
    if not a or not b:
        return []
    block = [list(r) + list(r) for r in a] + [list(r) + [0] * d for r in b]
    red = rref(block, 2 * d, p)
    return [r[d:] for r in red if not any(r[:d]) and any(r[d:])]


# ---------------------------------------------------------------- QPA plumbing

def to_int(matrix, rows: int, cols: int, p: int) -> list[list[int]]:
    """Convert a QPA scalar matrix to integers over GF(p).

    QPA stores a degenerate `0 x c` or `r x 0` block as a dummy `[[0]]`, so the
    true shape has to be supplied by the caller from the dimension vectors.
    """
    if rows == 0 or cols == 0:
        return []
    out = [[int(entry.representative) % p for entry in row] for row in matrix]
    if len(out) != rows or any(len(r) != cols for r in out):
        raise ValueError(f"expected a {rows}x{cols} block, got {out!r}")
    return out


def hom_rows(homomorphism, p: int) -> list[list[list[int]]]:
    """Per-vertex row span of a submodule inclusion, inside its range."""
    source = homomorphism.source.dimension_vector
    target = homomorphism.range.dimension_vector
    return [to_int(homomorphism.vertex_matrices[v], source[v], target[v], p)
            for v in range(len(target))]


def enumerate_ind(algebra, bound: int, verify: bool = True) -> tuple[list, bool]:
    """All indecomposables of length <= `bound`, with a stabilization witness.

    QPA's `AllModulesOfLengthAtMost` is a complete length-by-length enumeration,
    so the list is exhaustive up to `bound`.  With `verify=True` the enumeration
    is repeated at `bound + 1`; agreement witnesses that `bound` was already past
    the top of the Auslander--Reiten quiver.  That doubles the cost, which
    dominates everything else in the pipeline, so pass `verify=False` when the
    bound is known independently -- the witness is then reported as `False`.
    """
    wrapper = qpa.QuiverAlgebra.from_quotient_algebra(algebra)
    here = [m for m in wrapper.all_indec_modules_of_length_at_most(bound)
            if not m.is_zero]
    if not verify:
        return here, False
    beyond = [m for m in wrapper.all_indec_modules_of_length_at_most(bound + 1)
              if not m.is_zero]
    return here, len(here) == len(beyond)


def enumerate_ind_by_knitting(algebra, cap: int = 500) -> tuple[list, bool]:
    """`ind A` by walking the Auslander--Reiten quiver, via QPA's own operations.

    `all_indec_modules_of_length_at_most` builds *every* module up to a length
    bound and then filters, which is exponential in the bound: on a three-vertex
    radical-square-zero algebra it costs 0.02s, 0.11s, 0.83s, 9.27s at bounds
    3, 4, 5, 6 while every other step in the pipeline is free.  Knitting visits
    exactly the indecomposables instead.

    Seeds are the indecomposable projectives, injectives and simples; from each
    `X` the walk follows `DTr X`, `TrD X`, the middle term of the almost split
    sequence ending at `X`, and `rad X`.  Every arrow of `Gamma_A` is of one of
    those forms, and `Gamma_A` is connected for a connected representation-finite
    algebra, so the walk is exhaustive.

    Returns `(indecomposables, complete)`.  `complete` is False only if `cap` was
    exceeded, which is what a representation-infinite algebra does.
    """
    found: list = []

    def add(module) -> int | None:
        if module.is_zero:
            return None
        for existing in found:
            if existing.isomorphic_to(module):
                return None
        found.append(module)
        return len(found) - 1

    queue: list[int] = []
    seeds = (list(algebra.indecomposable_projectives())
             + list(algebra.indecomposable_injectives())
             + list(algebra.simple_modules()))
    for seed in seeds:
        for summand in seed.decompose():
            index = add(summand)
            if index is not None:
                queue.append(index)

    while queue:
        if len(found) > cap:
            return found, False
        X = found[queue.pop()]
        neighbours = []
        translate = X.d_tr(1)
        if not translate.is_zero:
            neighbours.append(translate)
        inverse = X.tr_d(1)
        if not inverse.is_zero:
            neighbours.append(inverse)
        sequence = X.almost_split_sequence()
        if sequence is not None:
            neighbours.append(sequence[0].range)
        radical = X.radical()
        if not radical.is_zero:
            neighbours.append(radical)
        for neighbour in neighbours:
            for summand in neighbour.decompose():
                index = add(summand)
                if index is not None:
                    queue.append(index)
    return found, True


def hom_matrix(inds: Sequence) -> list[list[int]]:
    """`H[i][j] = dim Hom(X_i, X_j)` from QPA's Hom bases."""
    out = []
    for source in inds:
        row = []
        for target in inds:
            basis = source.hom_basis_to(target)
            row.append(0 if basis is None else len(basis))
        out.append(row)
    return out


def arrow_int_matrices(module, arrows, vertex_index, p: int) -> list[list[list[int]]]:
    """Arrow actions of `module` as integer matrices, indexed like `arrows`.

    `arrows` is the quiver's arrow list as `(source, target, name)` in the order
    the algebra was built with; `vertex_index` maps a vertex name to its index.
    """
    dims = module.dimension_vector
    mats = module.arrow_matrices
    return [to_int(mats[i], dims[vertex_index[s]], dims[vertex_index[t]], p)
            for i, (s, t, _) in enumerate(arrows)]


def twist_module(algebra, module, arrows, vertices, vertex_index, arrow_index,
                 sigma_v, sigma_a, p: int):
    """The twist of `module` along a quiver automorphism `sigma`.

    `({}^sigma M)(v) = M(sigma^{-1} v)` and the arrow `a` acts by `M(sigma^{-1} a)`.
    `sigma_v` and `sigma_a` are name-to-name maps; the result is built with QPA's
    checked constructor, so the defining relations are verified.
    """
    dims = module.dimension_vector
    ints = arrow_int_matrices(module, arrows, vertex_index, p)
    inverse_v = {w: v for v, w in sigma_v.items()}
    inverse_a = {b: a for a, b in sigma_a.items()}
    new_dims = [dims[vertex_index[inverse_v[v]]] for v in vertices]
    actions = []
    for source, target, name in arrows:
        if new_dims[vertex_index[source]] and new_dims[vertex_index[target]]:
            actions.append((name, ints[arrow_index[inverse_a[name]]]))
    return algebra.module_from_integer_matrices(new_dims, actions)


# ------------------------------------------------------- closure computation

class Closure:
    """`L_Q` and `L_S` over a fixed finite list of indecomposables.

    Indecomposables are addressed by their index in `inds`; a subcategory is a
    `frozenset` of indices.  The pairwise traces and rejects are computed once
    in the constructor, after which subset tests are pure linear algebra.
    """

    def __init__(self, inds: Sequence, p: int):
        self.p = p
        self.inds = list(inds)
        self.n = len(self.inds)
        self.dims = [m.dimension_vector for m in self.inds]
        self.trace = [[None] * self.n for _ in range(self.n)]
        self.reject = [[None] * self.n for _ in range(self.n)]
        for yi, Y in enumerate(self.inds):
            for xi, X in enumerate(self.inds):
                self.trace[yi][xi] = hom_rows(Y.right_fac_approximation(X), p)
                self.reject[yi][xi] = hom_rows(X.reject_of(Y), p)

    def in_fac(self, subset: Iterable[int], xi: int) -> bool:
        """Is `X_xi` in `Fac(add C)`, i.e. `t_C(X) = X`?"""
        for v, d in enumerate(self.dims[xi]):
            if d == 0:
                continue
            rows = [r for yi in subset for r in self.trace[yi][xi][v]]
            if not spans_everything(rows, d, self.p):
                return False
        return True

    def in_sub(self, subset: Iterable[int], xi: int) -> bool:
        """Is `X_xi` in `Sub(add C)`, i.e. `r_C(X) = 0`?"""
        for v, d in enumerate(self.dims[xi]):
            if d == 0:
                continue
            acc = None
            for yi in subset:
                block = self.reject[yi][xi][v]
                acc = (rref(block, d, self.p) if acc is None
                       else intersect_spans(acc, block, d, self.p))
                if not acc:
                    break
            if acc is None:      # empty subset: the reject is all of X
                return False
            if acc:              # nonzero reject at this vertex
                return False
        return True

    def is_quotient_closed(self, subset) -> bool:
        return not any(xi not in subset and self.in_fac(subset, xi)
                       for xi in range(self.n))

    def is_sub_closed(self, subset) -> bool:
        return not any(xi not in subset and self.in_sub(subset, xi)
                       for xi in range(self.n))

    def all_subsets(self) -> Iterator[tuple[int, ...]]:
        return (c for k in range(self.n + 1)
                for c in itertools.combinations(range(self.n), k))

    def families(self, candidates=None):
        """Return `(L_Q, L_S)` restricted to `candidates` (default: all subsets)."""
        if candidates is None:
            candidates = self.all_subsets()
        lq, ls = [], []
        for candidate in candidates:
            subset = frozenset(candidate)
            if self.is_quotient_closed(subset):
                lq.append(subset)
            if self.is_sub_closed(subset):
                ls.append(subset)
        return lq, ls


def profile(family, weight=len) -> list[int]:
    """Coefficient list of `sum_{C in family} q^{weight(C)}`."""
    sizes = [weight(c) for c in family]
    out = [0] * (max(sizes, default=0) + 1)
    for size in sizes:
        out[size] += 1
    return out
