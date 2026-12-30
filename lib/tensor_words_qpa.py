"""Outer tensor modules over A1 (x)_k A2 and word-family verification.

The engine's `MatrixModule.tensor_product` is QPA's TensorProductOfModules
(the inner tensor over the algebra), so outer tensor modules X (x)_k Y over
`A1 (x)_k A2` are built here explicitly: on the product quiver (vertices
`u_w`, arrows `u_b` and `a_w`), the vertex space at `u_w` is
`X_u (x) Y_w` with basis ordered pairs (i, j), i outer, and the actions are
Kronecker products `I (x) Y_b` and `X_a (x) I`.  The checked module
constructor re-verifies the tensor algebra's relations, so a successful
construction is engine-validated.

This is the independent verification path for tensor-word candidates
(sibling thread claim 20): all Ext computations run over the actual
tensor-product algebra; no Künneth reasoning is trusted.
"""

from __future__ import annotations

import itertools

import qpa

from lib.boundedness_qpa import (
    SyzygyClosureCheck,
    mutually_orthogonal,
    self_orthogonal_closure,
)


def _kronecker(a, b, rows_a, cols_a, rows_b, cols_b):
    out = [[0] * (cols_a * cols_b) for _ in range(rows_a * rows_b)]
    for i in range(rows_a):
        for k in range(cols_a):
            aik = a[i][k]
            if not aik:
                continue
            for j in range(rows_b):
                for l in range(cols_b):
                    if b[j][l]:
                        out[i * rows_b + j][k * cols_b + l] ^= aik * b[j][l] & 1
    return out


def _identity(n):
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]


def _module_data(module):
    dims = list(module.dimension_vector)
    mats = [[[0 if entry.is_zero else int(entry.representative)
              for entry in row] for row in mat]
            for mat in module.arrow_matrices]
    return dims, mats


def outer_tensor(tensor, left_algebra, right_algebra, X, Y):
    """Build X (x)_k Y as a right module over tensor.algebra (GF(2))."""
    lq = left_algebra.quiver
    rq = right_algebra.quiver
    l_vertices = list(lq.vertices)
    r_vertices = list(rq.vertices)
    l_arrows = list(lq.arrows)
    r_arrows = list(rq.arrows)
    dx, mx = _module_data(X)
    dy, my = _module_data(Y)
    x_mat = {name: mat for (_, _, name), mat in zip(l_arrows, mx)}
    y_mat = {name: mat for (_, _, name), mat in zip(r_arrows, my)}
    x_dim = dict(zip(l_vertices, dx))
    y_dim = dict(zip(r_vertices, dy))

    TA = tensor.algebra
    tq = TA.quiver
    t_vertices = list(tq.vertices)
    dims = []
    for name in t_vertices:
        u, w = name.split("_", 1)
        dims.append(x_dim[u] * y_dim[w])

    actions = []
    for (src, tgt, name) in tq.arrows:
        u_or_a, w_or_b = name.split("_", 1)
        if u_or_a in x_dim:
            u, b = u_or_a, w_or_b
            bs, bt, _ = next(t for t in r_arrows if t[2] == b)
            rows = x_dim[u] * y_dim[bs]
            cols = x_dim[u] * y_dim[bt]
            if rows == 0 or cols == 0:
                continue
            mat = _kronecker(_identity(x_dim[u]), y_mat[b],
                             x_dim[u], x_dim[u], y_dim[bs], y_dim[bt])
        else:
            a, w = u_or_a, w_or_b
            as_, at, _ = next(t for t in l_arrows if t[2] == a)
            rows = x_dim[as_] * y_dim[w]
            cols = x_dim[at] * y_dim[w]
            if rows == 0 or cols == 0:
                continue
            mat = _kronecker(x_mat[a], _identity(y_dim[w]),
                             x_dim[as_], x_dim[at], y_dim[w], y_dim[w])
        actions.append((name, mat))
    return TA.quotient_algebra.module_from_integer_matrices(dims, actions)


def verify_word_family(algebra, letters, words, type_bound=200,
                       dimension_bound=4000):
    """Independently verify a t=2 tensor-word family over algebra (x) algebra.

    letters: dict name -> MatrixModule over `algebra` (a QuiverAlgebra).
    words: list of (name, name) pairs.
    Returns a report dict; report["witness"] is true iff the family is a
    verified basic self-orthogonal module with more summands than the
    tensor algebra has simples.
    """
    tensor = algebra.tensor_product(algebra)
    TA = tensor.algebra
    rank2 = len(TA.quotient_algebra.simple_modules())
    modules = {}
    for u in words:
        modules[u] = outer_tensor(tensor, algebra, algebra,
                                  letters[u[0]], letters[u[1]])
    report = {"rank": rank2, "summands": len(words), "checks": []}
    ok = True
    names = list(words)
    for u in names:
        m = modules[u]
        if not m.is_indecomposable:
            report["checks"].append(f"{u}: DECOMPOSABLE")
            ok = False
    for u, v in itertools.combinations(names, 2):
        if modules[u].isomorphic_to(modules[v]):
            report["checks"].append(f"{u} iso {v}")
            ok = False
    closures = {}
    for u in names:
        closure = self_orthogonal_closure(modules[u], type_bound,
                                          dimension_bound)
        closures[u] = closure
        if closure.status != "certified":
            report["checks"].append(f"{u}: self-orthogonality {closure.status}")
            ok = False
    if ok:
        for u, v in itertools.combinations(names, 2):
            if not mutually_orthogonal(modules[u], closures[u],
                                       modules[v], closures[v]):
                report["checks"].append(f"{u} vs {v}: cross-Ext nonzero")
                ok = False
    report["witness"] = ok and len(words) > rank2
    return report
