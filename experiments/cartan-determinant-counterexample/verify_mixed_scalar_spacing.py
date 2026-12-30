"""Verify the fixed layouts and both one-sided leading-pattern tests at one integral operation point."""
import argparse
import json
import platform
from functools import cache
from itertools import product

import numpy as np
import scipy
from scipy import sparse


PRIME = 101
SITES = range(5)
SATELLITE = 5
IDENTITY = np.eye(6, dtype=np.int64)
SOURCE = IDENTITY[:3]
SINK = IDENTITY[3:]
generator_state = 2


def coefficients(shape):
    """Integral coefficients in [1,100], filled in row-major order."""
    global generator_state
    result = np.empty(shape, dtype=np.int64)
    for index in np.ndindex(shape):
        generator_state = 48271 * generator_state % 2147483647
        result[index] = 1 + generator_state % 100
    return result


def rref(matrix):
    reduced = np.array(matrix, dtype=np.int64, copy=True) % PRIME
    pivots = []
    for column in range(reduced.shape[1]):
        row = len(pivots)
        candidates = np.flatnonzero(reduced[row:, column])
        if not candidates.size:
            continue
        selected = row + candidates[0]
        reduced[[row, selected]] = reduced[[selected, row]]
        reduced[row] = reduced[row] * pow(int(reduced[row, column]), -1, PRIME) % PRIME
        factors = reduced[:, column].copy()
        factors[row] = 0
        reduced = (reduced - factors[:, None] * reduced[row]) % PRIME
        pivots.append(column)
        if len(pivots) == reduced.shape[0]:
            break
    return reduced[:len(pivots)], pivots


def kernel(matrix):
    reduced, pivots = rref(matrix)
    free = np.array(sorted(set(range(matrix.shape[1])) - set(pivots)), dtype=int)
    basis = np.zeros((matrix.shape[1], len(free)), dtype=np.int64)
    basis[free, np.arange(len(free))] = 1
    if pivots:
        basis[pivots, :] = -reduced[:, free] % PRIME
    return basis


def old_middles(i, j):
    return tuple(k for k in SITES if k != i and k != j)


# The following initialization order specifies the same integer point across layouts.
pure_left = coefficients((5, 5, 6))
pure_right = coefficients((5, 5, 6))


@cache
def old_products(i, j):
    """One scalar per copy per middle; first one or two entries are brick rows."""
    middles = old_middles(i, j) + (() if i == j else (SATELLITE,))
    terms = [(IDENTITY, coefficients((len(middles),))) for _ in range(2 if i == j else 1)]
    if i != j:
        if i < j:
            terms.append((SOURCE, coefficients((len(middles),))))
        for label, count in enumerate((2, 2, 2) if i < j else (3, 4, 3)):
            for _ in range(count):
                terms.append((SINK[label:label + 1], coefficients((len(middles),))))
    return terms


for edge in product(SITES, repeat=2):
    old_products(*edge)


def terminal_lines():
    """Retain the two integral y rows and their shared mod-101 kernel at each head."""
    planes, lines = [], []
    for j in SITES:
        while True:
            plane = coefficients((2, 3))
            top_rows = np.hstack((plane, np.zeros((2, 3), dtype=np.int64)))
            line = kernel(np.vstack((SINK, top_rows)))
            incident = (row for k in SITES if k != j
                        for row in (pure_left[j, k], pure_right[k, j]))
            if line.shape[1] == 1 and all(int((row @ line).item()) % PRIME for row in incident):
                break
        planes.append(plane)
        lines.append(line)
    return planes, lines


planes, weak_lines = terminal_lines()


@cache
def diagonal_single_products(i):
    """Packet and J projections used only with one scalar middle; H is unused."""
    terms = []
    for _ in range(2):
        terms.append((SOURCE, SINK, coefficients((4,))))
        terms.append((SOURCE, SOURCE, coefficients((4,))))
        for label in range(3):
            terms.append((SINK[label:label + 1], SINK, coefficients((4,))))
            if label != 2:
                terms.append((SINK[label:label + 1], SOURCE, coefficients((4,))))
    return terms


for site in SITES:
    diagonal_single_products(site)


def old_right(l, j, omit_right=False):
    leaf_rows = SINK if l < j else SINK[:1]
    return kernel(leaf_rows if omit_right else np.vstack((pure_right[l, j], leaf_rows)))


@cache
def single(i, j):
    middles = old_middles(i, j) + (() if i == j else (SATELLITE,))
    bases = []
    for k in middles:
        if k == SATELLITE:
            lhs = IDENTITY if i < j else kernel(SOURCE)
            rhs = weak_lines[j]
        else:
            lhs = kernel(pure_left[i, k][None, :])
            rhs = old_right(k, j)
        bases.append(np.kron(lhs, rhs))

    terms = [(lhs, IDENTITY, values) for lhs, values in old_products(i, j)]
    if i == j:
        terms.extend(diagonal_single_products(i))
    rows = np.vstack([
        np.hstack([values[a] * (np.kron(lhs, rhs) @ basis) % PRIME
                   for a, basis in enumerate(bases)]) for lhs, rhs, values in terms
    ])
    rem = kernel(rows)
    lifted = np.zeros((6, len(middles), 6, rem.shape[1]), dtype=np.int64)
    offset = 0
    for a, basis in enumerate(bases):
        width = basis.shape[1]
        lifted[:, a, :, :] = (basis @ rem[offset:offset + width] % PRIME).reshape(6, 6, -1)
        offset += width
    return lifted


@cache
def first_merge(i, l, omit_left=False):
    """Coefficients in each old k after merging the first pair of a double spacing."""
    middles = old_middles(i, l)
    bases = [IDENTITY if omit_left else kernel(pure_left[i, k][None, :]) for k in middles]
    rows = np.vstack([
        np.hstack([values[a] * (face @ basis) % PRIME for a, basis in enumerate(bases)])
        for face, values in old_products(i, l)
    ])
    rem = kernel(rows)
    result = {}
    offset = 0
    for k, basis in zip(middles, bases):
        width = basis.shape[1]
        result[k] = basis @ rem[offset:offset + width] % PRIME
        offset += width
    return result


@cache
def double(i, j, omission="none"):
    blocks = []
    for l in SITES:
        if l == j:
            continue
        omit_right = omission == "right" or (omission == "right_from_five" and l == 4)
        rhs = old_right(l, j, omit_right)
        initial = first_merge(i, l, omission == "left")
        blocks.append(({(k, l): np.kron(lhs, rhs) for k, lhs in initial.items()}, l))
    if i == j:
        for k in SITES:
            if k == i:
                continue
            reverse_leaves = SINK[:2] if k < j else SINK[:1]
            lhs = kernel(reverse_leaves if omission == "left" else np.vstack((pure_left[i, k], reverse_leaves)))
            blocks.append(({(k, SATELLITE): np.kron(lhs, weak_lines[j])}, SATELLITE))

    pairs = sorted({pair for block, _ in blocks for pair in block})
    widths = [next(iter(block.values())).shape[1] for block, _ in blocks]
    rows = []
    for k in SITES:
        if k == i:
            continue
        middles = old_middles(k, j) + (() if k == j else (SATELLITE,))
        brick_count = 2 if k == j else 1
        for _, values in old_products(k, j)[:brick_count]:
            row = np.zeros((36, sum(widths)), dtype=np.int64)
            offset = 0
            for (block, l), width in zip(blocks, widths):
                if (k, l) in block:
                    row[:, offset:offset + width] = values[middles.index(l)] * block[k, l] % PRIME
                offset += width
            rows.append(row)
    rem = kernel(np.vstack(rows))
    result = np.zeros((6, len(pairs), 6, rem.shape[1]), dtype=np.int64)
    offset = 0
    for (block, _), width in zip(blocks, widths):
        for pair, basis in block.items():
            lifted = basis @ rem[offset:offset + width] % PRIME
            result[:, pairs.index(pair), :, :] = lifted.reshape(6, 6, -1)
        offset += width
    return result


def direct_intersection_is_zero(left, right):
    """Rank of the two tensor-product inclusions; preserve the shared cut V."""
    h, g = left.shape[-1], right.shape[-1]
    if min(h, g) == 0:
        return True
    left_support, _ = rref(left.reshape(-1, 6 * h))
    lhs = left_support.reshape(-1, 6, h)
    raw = right.reshape(6, -1, g).transpose(1, 0, 2)
    right_support, _ = rref(raw.reshape(-1, 6 * g))
    rhs = right_support.reshape(-1, 6, g).transpose(1, 0, 2)
    x, y = lhs.shape[0], rhs.shape[1]
    a = sparse.kron(sparse.csr_matrix(lhs.reshape(x * 6, h)),
                    sparse.eye(y, dtype=np.int64), format="csr")
    b = sparse.kron(sparse.eye(x, dtype=np.int64),
                    sparse.csr_matrix(rhs.reshape(6 * y, g)), format="csr")
    joined = sparse.hstack((a, b), format="csr")
    return len(rref(joined.toarray().T)[1]) == joined.shape[1]


def scalar_block(i, j, length):
    candidates = ((i, *interior, j) for interior in product(SITES, repeat=length - 1))
    paths = [p for p in candidates if all(a != b for a, b in zip(p, p[1:]))]
    equations = {}
    for c, path in enumerate(paths):
        for position in range(1, length):
            start, middle, end = path[position-1:position+2]
            index = old_middles(start, end).index(middle)
            for copy, (_, values) in enumerate(old_products(start, end)[:2 if start == end else 1]):
                key = (position, path[:position] + path[position+1:], copy)
                if key not in equations:
                    equations[key] = np.zeros(len(paths), dtype=np.int64)
                equations[key][c] = values[index]
    solutions = kernel(np.vstack(list(equations.values())))
    if length == 5 or i == j:
        assert solutions.shape[1] == 0
        return 0
    assert solutions.shape[1] == 1
    support = [word for c, word in enumerate(paths) if solutions[c,0]]
    assert {word[1] for word in support} == set(SITES) - {i}
    assert {word[2] for word in support} == set(SITES)
    assert {word[3] for word in support} == set(SITES) - {j}
    # On the scalar kernel line these first merges reduce to scalar multiples
    # of the indicated Y or Z maps on the left endpoint.
    visible = []
    word_coefficient = {path: int(solutions[c, 0]) for c, path in enumerate(paths)}
    for middle in SITES:
        if middle == i:
            continue
        for projected, coeff in old_products(i, middle)[1:]:
            for next_site in SITES:
                value = sum(coeff[a] * word_coefficient.get((i, k, middle, next_site, j), 0)
                            for a, k in enumerate(old_middles(i, middle)))
                if value % PRIME:
                    visible.extend(projected)
                    break
    assert len(rref(np.array(visible))[1]) == (6 if i < 4 else 3)
    all_rows = np.vstack((np.array(visible), [pure_left[i, k] for k in SITES if k != i]))
    assert len(rref(all_rows)[1]) == 6
    return len(support)


def check_pairs(tests):
    results = {}
    for name, first, second in tests:
        checked = 0
        failures = []
        for i, j, k in product(SITES, repeat=3):
            left, right = first(i, j), second(j, k)
            if min(left.shape[-1], right.shape[-1]):
                checked += 1
                if not direct_intersection_is_zero(left, right):
                    failures.append([i + 1, j + 1, k + 1])
        results[name] = {"triples": 125, "nonzero_local_pairs": checked,
                         "nonzero_overlap": failures}
    assert not any(data["nonzero_overlap"] for data in results.values())
    return results


STRICT_J = (
    (2, 1, 2, 0, 0),
    (0, 2, 0, 1, 0),
    (1, 0, 2, 1, 0),
    (0, 3, 3, 2, 1),
    (3, 0, 2, 2, 2),
)
THIRD_IDENTITY = np.eye(3, dtype=np.int64)


def mark_identity(a):
    return IDENTITY if a == 2 else THIRD_IDENTITY


def source_projection(a):
    return SOURCE if a == 2 else THIRD_IDENTITY


def sink_projection(a):
    return SINK if a == 2 else THIRD_IDENTITY


def packet_right_projection(a):
    return SOURCE if a == 2 else np.zeros((3, 3), dtype=np.int64)


def left_projection(M, a, side):
    if a == 2:
        return M
    if M.shape[0] == 6:
        return THIRD_IDENTITY
    if M.shape[0] == 3:
        return (
            THIRD_IDENTITY
            if np.array_equal(M, SOURCE) or side != "left"
            else np.zeros((3, 3), dtype=np.int64)
        )
    return np.zeros((1, 3), dtype=np.int64)


# preserve scalar coefficients of old brick, source, left leaves from existing verifier.
@cache
def mixed_extra_products():
    # These coefficients follow the common terminal planes and diagonal products in the integer stream.
    return {
        (i, j): [coefficients((4,)) for _ in range(STRICT_J[i][j])]
        for i, j in product(SITES, repeat=2)
        if i != j
    }


def right_mark_space(k, j, b, omit):
    if b == 3:
        return np.zeros((3, 0), dtype=np.int64) if k < j else THIRD_IDENTITY[:, 1:]
    rows = SINK if k < j else SINK[:1]
    if not omit:
        rows = np.vstack((pure_right[k, j], rows))
    return kernel(rows)


def left_mark_space(i, k, a, omit=False):
    if a == 3:
        return THIRD_IDENTITY
    return IDENTITY if omit else kernel(pure_left[i, k][None, :])


def terminal_mark_space(j, b):
    return weak_lines[j] if b == 2 else np.zeros((3, 0), dtype=np.int64)


@cache
def mixed_single(i, j, a, b, omit=False):
    """Build the single-spacing kernel retaining both exterior mark spaces."""
    mids = old_middles(i, j) + (() if i == j else (5,))
    bases = []
    for k in mids:
        if k == 5:
            L = mark_identity(a) if i < j or a == 3 else kernel(SOURCE)
            R = terminal_mark_space(j, b)
        else:
            L, R = left_mark_space(i, k, a), right_mark_space(k, j, b, omit)
        bases.append(np.kron(L, R))
    terms = [
        (left_projection(M, a, "left"), mark_identity(b), c)
        for M, c in old_products(i, j)
    ]
    if i != j:
        terms.extend(
            (source_projection(a), sink_projection(b), c)
            for c in mixed_extra_products()[i, j]
        )
    else:
        for M, N, c in diagonal_single_products(i):
            left = left_projection(M, a, "left")
            right = (
                sink_projection(b)
                if np.array_equal(N, SINK)
                else packet_right_projection(b)
            )
            terms.append((left, right, c))
    rows = np.vstack(
        [
            np.hstack(
                [
                    c[v] * (np.kron(M, N) @ basis) % PRIME
                    for v, basis in enumerate(bases)
                ]
            )
            for M, N, c in terms
        ]
    )
    ker = kernel(rows)
    out = np.zeros(
        (len(mark_identity(a)), len(mids), len(mark_identity(b)), ker.shape[-1]),
        dtype=np.int64,
    )
    n = 0
    for m, B in enumerate(bases):
        d = B.shape[-1]
        out[:, m, :, :] = (B @ ker[n : n + d] % PRIME).reshape(
            len(mark_identity(a)), len(mark_identity(b)), -1
        )
        n += d
    return out


@cache
def mixed_first_merge(i, l, a, drop_initial=False):
    """Keep the first-merge kernel separated by the old middle index."""
    mids = old_middles(i, l)
    bases = [left_mark_space(i, k, a, drop_initial) for k in mids]
    terms = [(left_projection(M, a, "left"), c) for M, c in old_products(i, l)]
    ker = kernel(
        np.vstack(
            [
                np.hstack([c[ki] * (M @ B) % PRIME for ki, B in enumerate(bases)])
                for M, c in terms
            ]
        )
    )
    out = {}
    n = 0
    for k, B in zip(mids, bases):
        d = B.shape[-1]
        out[k] = B @ ker[n : n + d] % PRIME
        n += d
    return out


@cache
def mixed_double(i, j, a, b, omit=False, drop_initial=False):
    """Build the two-scalar kernel, with the indicated pure P constraints removed."""
    blocks = []
    for l in range(5):
        if l != j:
            R = right_mark_space(l, j, b, omit)
            blocks.append(
                (
                    {
                        (k, l): np.kron(A, R)
                        for k, A in mixed_first_merge(i, l, a, drop_initial).items()
                    },
                    l,
                )
            )
    if i == j and b == 2:
        for k in range(5):
            if k != i:
                L = (
                    THIRD_IDENTITY
                    if a == 3
                    else kernel(
                        np.vstack((pure_left[i, k], SINK[:2] if k < j else SINK[:1]))
                    )
                )
                blocks.append(({(k, 5): np.kron(L, terminal_mark_space(j, b))}, 5))
    pairs = sorted({kl for B, _ in blocks for kl in B})
    widths = [next(iter(B.values())).shape[-1] for B, _ in blocks]
    dim = len(mark_identity(a)) * len(mark_identity(b))
    rows = []
    for k in range(5):
        if k != i:
            mids = old_middles(k, j) + (() if k == j else (5,))
            for M, c in old_products(k, j)[: 2 if k == j else 1]:
                v = np.zeros((dim, sum(widths)), dtype=np.int64)
                n = 0
                for (B, l), d in zip(blocks, widths):
                    if (k, l) in B:
                        v[:, n : n + d] = c[mids.index(l)] * B[k, l] % PRIME
                    n += d
                rows.append(v)
    ker = kernel(np.vstack(rows))
    out = np.zeros(
        (len(mark_identity(a)), len(pairs), len(mark_identity(b)), ker.shape[-1]),
        dtype=np.int64,
    )
    n = 0
    for (B, l), d in zip(blocks, widths):
        for kl, M in B.items():
            out[:, pairs.index(kl), :, :] = (M @ ker[n : n + d] % PRIME).reshape(
                len(mark_identity(a)), len(mark_identity(b)), -1
            )
        n += d
    return out


def overlap_basis(K, L):
    """Intersect the two local kernels on their shared mark and lift to the path coordinates."""
    da, n1, d, h = K.shape
    _, n2, db, e = L.shape

    def zero():
        return np.zeros((da, n1, d, n2, db, 0), dtype=np.int64)

    if not h or not e:
        return zero()
    X = K.reshape(da * n1, d * h)
    ix = rref(X.T)[1]
    M = X[ix, :]
    cols = rref(M)[1]
    r = len(ix)
    inv = rref(np.hstack((M[:, cols], np.eye(r, dtype=np.int64))))[0][:, r:]
    ext = X[:, cols] @ inv % PRIME
    assert np.array_equal(X, ext @ M % PRIME)
    ann = kernel(M.reshape(r * d, h).T).T
    C = (
        np.einsum("zra,abe->zbre", ann.reshape(-1, r, d), L.reshape(d, -1, e)).reshape(
            -1, r * e
        )
        % PRIME
    )
    H = kernel(C)
    if not H.shape[1]:
        return zero()
    red = np.einsum("amye,reh->ramyh", L, H.reshape(r, e, -1)) % PRIME
    return (np.einsum("xr,ramyh->xamyh", ext, red) % PRIME).reshape(
        da, n1, d, n2, db, -1
    )


def single_middles(i, j):
    return [(k,) for k in old_middles(i, j)] + ([] if i == j else [(("v", i, j),)])


def double_middles(i, j, b):
    arr = [(k, l) for l in SITES if l != j for k in old_middles(i, l)]
    if i == j and b == 2:
        arr.extend((k, 5) for k in SITES if k != i)
    return [(k, l if l != 5 else ("v", k, j)) for k, l in sorted(arr)]


def coupled_layouts(i, k, a):
    """Join the two possible positions of the central mark in the same five-arrow word."""
    projections = []
    blocks = []
    for j in SITES:
        for pattern in ("A", "B"):
            if pattern == "A":
                L = mixed_single(i, j, a, 2)
                R = mixed_double(j, k, 2, 3, False, True)
                aa = single_middles(i, j)
                bb = double_middles(j, k, 3)
            else:
                L = mixed_double(i, j, a, 2, True)
                R = mixed_single(j, k, 2, 3)
                aa = double_middles(i, j, 2)
                bb = single_middles(j, k)
            X = overlap_basis(L, R)
            assert (len(aa), len(bb)) == (X.shape[1], X.shape[3])
            if not X.shape[-1]:
                continue
            desc = (j + 1, pattern, X.shape[-1])
            dd = {}
            for t, u in enumerate(aa):
                for z, v in enumerate(bb):
                    word = (i,) + u + (j,) + v + (k,)
                    if not (isinstance(word[2], int) and isinstance(word[3], int)):
                        continue
                    row = (pure_left if pattern == "A" else pure_right)[
                        word[2], word[3]
                    ]
                    coeff = np.einsum("ambh,m->abh", X[:, t, :, z, :, :], row) % PRIME
                    if coeff.any():
                        dd[word] = coeff.reshape(-1, X.shape[-1])
            blocks.append(desc)
            projections.append(dd)
    if not blocks:
        return [], 0
    rows = []
    all_words = set().union(*(set(q) for q in projections))
    for w in sorted(all_words, key=repr):
        rows.append(
            np.hstack(
                [
                    q[w]
                    if w in q
                    else np.zeros((len(mark_identity(a)) * 3, z), dtype=np.int64)
                    for q, (_, _, z) in zip(projections, blocks)
                ]
            )
        )
    N = sum(z for _, _, z in blocks)
    kern = kernel(np.vstack(rows)) if rows else np.eye(N, dtype=np.int64)
    return blocks, kern.shape[1]


def nullity_table(fun, a, b, omit=False):
    return [[fun(i, j, a, b, omit).shape[-1] for j in SITES] for i in SITES]


def partially_restored_double(shifted, head, possible_tails):
    """Restore the pure left P comparison on channels missing a competing shifted mark."""
    X = mixed_double(shifted, head, 2, 3, False, True)
    width = X.shape[-1]
    if not width:
        return 0
    rows = []
    for t, (site, other) in enumerate(double_middles(shifted, head, 3)):
        if site not in possible_tails:
            rows.append(
                np.einsum("abh,a->bh", X[:, t, :, :], pure_left[shifted, site]) % PRIME
            )
    return kernel(np.vstack(rows)).shape[1] if rows else width


def single_with_common_right(tail, head, closed):
    X = mixed_single(tail, head, 2, 3)
    width = X.shape[-1]
    if not width:
        return 0
    rows = [
        np.einsum("ambh,a->mbh", X, pure_right[r, tail]).reshape(-1, width) % PRIME
        for r in closed
        if r != tail
    ]
    return kernel(np.vstack(rows)).shape[1] if rows else width


def certify_mixed_marks():
    """Check the isolated degree-two to degree-three transitions at one integral point."""
    dimensions = {
        f"{f.__name__.removeprefix('mixed_')}_{a}{b}": nullity_table(f, a, b, b == 2)
        for f in (mixed_single, mixed_double)
        for a, b in ((2, 3), (3, 2), (3, 3))
    }
    X = mixed_double(4, 0, 2, 3)
    support = rref(X.reshape(6, -1).T)[0]
    tests = [
        kernel(
            np.einsum("ambh,a->mbh", X, pure_right[r, 4]).reshape(-1, X.shape[-1])
            % PRIME
        ).shape[1]
        for r in range(4)
    ]
    assert support.shape == (1, 6) and not any(tests)
    assert len(rref(np.vstack((support, weak_lines[4].T)))[1]) == 2
    double_report = {
        "dimensions": dimensions,
        "five_to_one_left_support": support.tolist(),
        "weak_head_five_line": weak_lines[4].T.tolist(),
        "old_incoming_kernel": tests,
    }
    single_pairs = []
    for a, i, j, k in product((2, 3), SITES, SITES, SITES):
        L = mixed_single(i, j, a, 2)
        R = mixed_single(j, k, 2, 3)
        if L.shape[-1] and R.shape[-1]:
            d = overlap_basis(L, R).shape[-1]
            single_pairs.append([a, i + 1, j + 1, k + 1, L.shape[-1], R.shape[-1], d])
            assert d == 0
    combined = []
    for a, i, k in product((2, 3), SITES, SITES):
        dimensions_blocks, d = coupled_layouts(i, k, a)
        assert d == 0
        combined.append(
            {
                "previous_grade": a,
                "old_endpoints": [i + 1, k + 1],
                "blocks_j_layout_width": dimensions_blocks,
                "columns": sum(z for _, _, z in dimensions_blocks),
                "nullity": d,
            }
        )
    prefix = []
    for head in SITES:
        tails = {t for t in range(4) if mixed_single(t, head, 2, 3).shape[-1]}
        displaced = [partially_restored_double(r, head, tails) for r in SITES]
        closed = {r for r in SITES if not displaced[r]}
        tested = [
            [j + 1, single_with_common_right(j, head, closed)] for j in sorted(tails)
        ]
        assert not any(d for _, d in tested)
        prefix.append(
            {
                "head": head + 1,
                "initial_viable_tails": [j + 1 for j in sorted(tails)],
                "shifted_double_nullities": displaced,
                "tail_nullities_after_common_beta": tested,
            }
        )
    return {
        "field": PRIME,
        "python": platform.python_version(),
        "numpy": np.__version__,
        "scipy": scipy.__version__,
        "local_mixed": double_report,
        "single_single_with_both_domains_nonzero": single_pairs,
        "single_single_total_comparisons": 250,
        "coupled_single_double": combined,
        "initial_triple_single": prefix,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--isolated", action="store_true",
                        help="test arbitrary spacings between isolated degree-two old marks")
    parser.add_argument("--mixed", action="store_true",
                        help="test coupled mixed-degree layouts on the strict three-swap profile")
    options = parser.parse_args()
    if options.mixed:
        print(json.dumps(certify_mixed_marks(), indent=2))
        return
    isolated = options.isolated
    def no_left(i, j):
        return double(i, j, "left")
    def no_right(i, j):
        return double(i, j, "right")
    tests = [
        ("single_single", single, single),
        ("single_double", single, double),
        ("double_single", double, single),
        ("double_double", double, double),
        ("no_left_double_single", no_left, single),
        ("no_left_double_double", no_left, double),
        ("single_no_right_double", single, no_right),
        ("double_no_right_double", double, no_right),
    ]
    if isolated:
        def from_five(i, j):
            return double(i, j, "right_from_five")

        tests = [
            ("single_single", single, single),
            ("single_no_right_double", single, no_right),
            ("no_right_from_five_double_no_right_double", from_five, no_right),
        ]
        results = check_pairs(tests)
        print(json.dumps({
            "field_prime": PRIME,
            "generator_initial_state": 2,
            "old_length_four_kernel_support": [[scalar_block(i, j, 4) for j in SITES] for i in SITES],
            "old_length_five_nullities": [[scalar_block(i, j, 5) for j in SITES] for i in SITES],
            "versions": {"python": platform.python_version(), "numpy": np.__version__,
                         "scipy": scipy.__version__},
            "terminal_y_planes": [plane.tolist() for plane in planes],
            "local_double_nullities": {
                side: [[double(i, j, side).shape[-1] for j in SITES] for i in SITES]
                for side in ("none", "right_from_five", "right")
            },
            "comparisons": results,
        }, indent=2))
        return
    results = check_pairs(tests)
    print(json.dumps({
        "field_prime": PRIME,
        "generator_initial_state": 2,
        "versions": {"python": platform.python_version(), "numpy": np.__version__,
                     "scipy": scipy.__version__},
        "terminal_y_planes": [plane.tolist() for plane in planes],
        "weak_terminal_y_lines": [line[:3, 0].tolist() for line in weak_lines],
        "local_single_nullities": [[single(i, j).shape[-1] for j in SITES] for i in SITES],
        "local_double_nullities": {
            side: [[double(i, j, side).shape[-1] for j in SITES] for i in SITES]
            for side in ("none", "left", "right")
        },
        "comparisons": results,
    }, indent=2))


if __name__ == "__main__":
    main()
