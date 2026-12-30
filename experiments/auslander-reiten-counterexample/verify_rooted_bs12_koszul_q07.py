"""Deterministic QPA verification for ARC-Q07 (rooted/truncated Baumslag-Solitar algebras).

Verifies four finite computational families using qpa-rust (`import qpa`):
  1. Family 1 (Unrooted BS^+(1, q) 3-layer Koszul compilation & Fox-Lyndon resonances):
     - U_2 (dim = 18, gldim = 2, 3 vertices) over Q, GF(2), GF(3), GF(7) on cycle modules M_x (N_x = 2x + 1),
       and its materialized Koszul dual U_2^! (dim = 16, det = -1, gldim = 2) with tilted ordinary modules X_1, X_2, X_4
       over Q, GF(2), GF(3), confirming Ext^{0..3} = [omega_q(g), omega_q(g) + omega_{q,k}(g), omega_{q,k}(g), 0],
       including char-3 jump [2, 3, 1, 0] at g = 3 and char-7 jump [3, 5, 2, 0] at g = 7.
     - U_3 (dim = 21, gldim = 2, 3 vertices) over Q, GF(2), GF(3) on M_0, M_1 (N = 1, 4), confirming char-2 jumps
       [1, 2, 1, 0] at g = 1 and [3, 6, 3, 0] at g = 4 because q = 3 == 1 (mod 2).
  2. Family 2 (Naively rooted BS_raw(1, 2) 3-layer Koszul pair A_raw(2) & A_raw(2)^!):
     - 6-vertex sparse 3-layer Koszul algebra A_raw(2) (dim = 56, gldim = 2, sparse dual rank = 41) AND
       materialized full-commuting Koszul dual A_raw(2)^! (dim = 51, det = +1, gldim = 2) with tilted ordinary
       modules X_0..X_3 (dims = 10, 23, 36, 49) across Q, GF(2), GF(3) for all 16 pairs x, y in {0, 1, 2, 3}:
         Ext^{0..3}(M_x, M_y) = [0, 0, x + y + 1, 0] (x != y),  [1, 0, 2x, 0] (x == y).
  3. Family 3 (Radix-3 naively rooted BS_raw(1, 3) & Kummer mu_{q-1} characteristic-2 jump):
     - 6-vertex 3-layer Koszul algebra A_raw(3) (dim = 106, gldim = 2, sparse dual rank = 65) across Q, GF(3), GF(2)
       for all 9 pairs x, y in {0, 1, 2} (cycle lengths N_x = 1, 4, 7):
         Ext^{0..3}(M_x, M_y) = [0, 0, 2(x + y) + 1, 0] (x != y) over all fields;
         Ext^{0..3}(M_x, M_x) = [1, 0, 4x, 0] over Q and GF(3), vs [1, 1, 4x + 1, 0] over GF(2) (since 1 - q = -2 == 0 mod 2).
  4. Family 4 (State-free root-return obstructions at q = 2):
     - Exact coranks of [delta_h | W_+(y) | W_-(x)] for pure odd-row boundary supports over Q and GF(2):
       corank == 0 (unimodular basis!) on the diagonal x == y (0 <= x <= 6), corank >= 2 for all 1 <= y - x <= 7
       (exceeding the capacity 1 of a single holonomy column g), and corank == 3 at t = y - x = 6
       (verifying the odd-k telescoping relation sum_{u=1}^{k-1} delta_{2u} in span_Z(e_odd)).
     - Exhaustive check over all 43,890 1- and 2-term state-free root-word operators built from length <= 3 words in
       {I, T, T^-1, D, D^-1} (with optional P-killing) on odd indices: 429 left and 429 right operators pass (0, y) / (x, 0)
       for 1 <= x, y <= 6 over GF(2), 20,736 pairs survive 0 <= x, y <= 1, and 0 pairs survive 0 <= x, y <= 2.

Writes machine-readable JSON output to `data/auslander-reiten-counterexample/rooted-bs12-koszul-q07.json`.
"""

from __future__ import annotations

from collections import defaultdict
import itertools
import json
import math
from pathlib import Path
import time

import qpa
from sympy import Matrix, SparseMatrix, eye, zeros


OUT_JSON = Path("data/auslander-reiten-counterexample/rooted-bs12-koszul-q07.json")


def ext_dims(src, dst, max_deg: int = 3) -> list[int]:
    """Compute [dim Hom(src, dst), dim Ext^1(src, dst), ..., dim Ext^{max_deg}(src, dst)] via QPA syzygies."""
    dims = [int(src.hom_dimension_to(dst))]
    cur = src
    for d in range(1, max_deg + 1):
        if d > 1:
            cur = cur.first_syzygy()
        dims.append(int(cur.ext1_dimension(dst)))
    return dims


def check_gldim_le_2(alg) -> int:
    """In a finite-dimensional acyclic path-algebra quotient, gldim = max_{i,j} {d : Ext^d(S_i, S_j) != 0}."""
    simples = alg.simple_modules()
    ds = qpa.MatrixModule.direct_sum(simples)
    max_d = 0
    for s in simples:
        ed = ext_dims(s, ds, 3)
        if ed[3] != 0:
            raise AssertionError(f"Expected Ext^3(S, direct_sum S) == 0, got {ed}")
        for d in (1, 2):
            if ed[d] > 0:
                max_d = max(max_d, d)
    return max_d


def fox_lyndon_prediction(q: int, nx: int, ny: int, char_p: int) -> list[int]:
    """Theoretical Ext^{0..3}_{k BS^+(1,q)}(M_x, M_y) from Theorem 2."""
    g = math.gcd(nx, ny)
    visited = set()
    omega_q = 0
    omega_qk = 0
    for r in range(g):
        if r in visited:
            continue
        orb = []
        cur = r
        while cur not in visited:
            visited.add(cur)
            orb.append(cur)
            cur = (q * cur) % g
        omega_q += 1
        L = len(orb)
        q_pow_minus_1 = (q**L) - 1
        if char_p > 0 and (q_pow_minus_1 % char_p == 0):
            omega_qk += 1
    return [omega_q, omega_q + omega_qk, omega_qk, 0]


# ---------------------------------------------------------------------------
# Self-contained Multi-Sorted 3-Layer Koszul Higman Compiler & Koszul Dualizer
# ---------------------------------------------------------------------------


class SymExpr:
    """Integer linear combination of constants ('1','1'), variables ('1', v), and quadratic products (v1, v2)."""

    def __init__(self, terms: dict[tuple[str, str], int] | None = None):
        self.terms: dict[tuple[str, str], int] = {k: v for k, v in (terms or {}).items() if v != 0}

    @staticmethod
    def zero() -> SymExpr:
        return SymExpr()

    @staticmethod
    def one() -> SymExpr:
        return SymExpr({("1", "1"): 1})

    @staticmethod
    def var(name: str) -> SymExpr:
        return SymExpr({("1", name): 1})

    def __add__(self, other: SymExpr) -> SymExpr:
        out = dict(self.terms)
        for k, v in other.terms.items():
            out[k] = out.get(k, 0) + v
        return SymExpr(out)

    def __sub__(self, other: SymExpr) -> SymExpr:
        out = dict(self.terms)
        for k, v in other.terms.items():
            out[k] = out.get(k, 0) - v
        return SymExpr(out)

    def is_zero(self) -> bool:
        return not self.terms

    def is_at_most_linear(self) -> bool:
        return all(L == "1" or R == "1" for L, R in self.terms)


class HigmanSystem:
    """Multi-sorted block-matrix quadraticizer over Z compiling directly to a 3-layer QPA Koszul algebra."""

    def __init__(self, block_sorts: list[str]):
        self.block_sorts = block_sorts
        self.n_blocks = len(block_sorts)
        self.var_types: dict[str, tuple[str, str]] = {}
        self.aux_defs: list[tuple[str, SymExpr]] = []
        self.equations: list[tuple[str, str, SymExpr]] = []
        self._aux_counter = 0
        self._expr_cache: dict[tuple[str, str, tuple[tuple[tuple[str, str], int], ...]], str] = {}

    def new_var(self, name: str, t_sort: str, s_sort: str) -> SymExpr:
        assert name not in self.var_types, f"Duplicate variable {name}"
        self.var_types[name] = (t_sort, s_sort)
        return SymExpr.var(name)

    def zero_mat(self, rows: int | None = None, cols: int | None = None) -> list[list[SymExpr]]:
        r = rows if rows is not None else self.n_blocks
        c = cols if cols is not None else self.n_blocks
        return [[SymExpr.zero() for _ in range(c)] for _ in range(r)]

    def linearize_entry(self, t_sort: str, s_sort: str, expr: SymExpr) -> SymExpr:
        if expr.is_at_most_linear():
            return expr
        key = (t_sort, s_sort, tuple(sorted(expr.terms.items())))
        if key in self._expr_cache:
            return SymExpr.var(self._expr_cache[key])
        self._aux_counter += 1
        nm = f"aux_{self._aux_counter}"
        self.var_types[nm] = (t_sort, s_sort)
        self.aux_defs.append((nm, expr))
        self._expr_cache[key] = nm
        return SymExpr.var(nm)

    def mul_expr(self, t_sort: str, mid_sort: str, s_sort: str, a: SymExpr, b: SymExpr) -> SymExpr:
        if a.is_zero() or b.is_zero():
            return SymExpr.zero()
        if a.terms == {("1", "1"): 1}:
            return b
        if b.terms == {("1", "1"): 1}:
            return a
        a_lin = self.linearize_entry(t_sort, mid_sort, a)
        b_lin = self.linearize_entry(mid_sort, s_sort, b)
        out: dict[tuple[str, str], int] = {}
        for (La, Ra), ca in a_lin.terms.items():
            va = Ra if La == "1" else La
            for (Lb, Rb), cb in b_lin.terms.items():
                vb = Rb if Lb == "1" else Lb
                if va == "1":
                    k = ("1", vb)
                elif vb == "1":
                    k = ("1", va)
                else:
                    k = (va, vb)
                out[k] = out.get(k, 0) + ca * cb
        return SymExpr(out)

    def mat_mul(self, A: list[list[SymExpr]], B: list[list[SymExpr]]) -> list[list[SymExpr]]:
        out = self.zero_mat()
        for i in range(self.n_blocks):
            for k in range(self.n_blocks):
                if A[i][k].is_zero():
                    continue
                for j in range(self.n_blocks):
                    if B[k][j].is_zero():
                        continue
                    out[i][j] = out[i][j] + self.mul_expr(
                        self.block_sorts[i], self.block_sorts[k], self.block_sorts[j], A[i][k], B[k][j]
                    )
        return out

    def mat_sub(self, A: list[list[SymExpr]], B: list[list[SymExpr]]) -> list[list[SymExpr]]:
        return [[A[i][j] - B[i][j] for j in range(self.n_blocks)] for i in range(self.n_blocks)]

    def add_mat_eq(self, M: list[list[SymExpr]]) -> None:
        for i in range(self.n_blocks):
            for j in range(self.n_blocks):
                if not M[i][j].is_zero():
                    self.equations.append((self.block_sorts[i], self.block_sorts[j], M[i][j]))

    def finalize_equations(self) -> list[tuple[str, str, list[tuple[int, str, str]]]]:
        quad_L: set[str] = set()
        quad_R: set[str] = set()
        raw_list: list[tuple[str, str, SymExpr]] = []
        for nm, expr in self.aux_defs:
            ts, ss = self.var_types[nm]
            raw_list.append((ts, ss, SymExpr.var(nm) - expr))
        raw_list.extend(self.equations)
        for _, _, ex in raw_list:
            for (L, R), _ in ex.terms.items():
                if L != "1" and R != "1":
                    quad_L.add(L)
                    quad_R.add(R)
        all_eqs: list[tuple[str, str, list[tuple[int, str, str]]]] = []
        for ts, ss, ex in raw_list:
            row: list[tuple[int, str, str]] = []
            for (L, R), c in sorted(ex.terms.items()):
                if L == "1" and R == "1":
                    row.append((c, "1", "1"))
                elif L == "1":
                    v = R
                    if v in quad_L and v not in quad_R:
                        row.append((c, v, "1"))
                    else:
                        row.append((c, "1", v))
                else:
                    row.append((c, L, R))
            all_eqs.append((ts, ss, row))
        return all_eqs

    def compile_to_qpa(self, field, sorts_unique: list[str]):
        all_eqs = self.finalize_equations()
        qpa_early = sorted({R for _, _, eq in all_eqs for _, L, R in eq if R != "1"})
        qpa_late = sorted({L for _, _, eq in all_eqs for _, L, R in eq if L != "1"})
        both = sorted(set(qpa_early) & set(qpa_late))

        verts = [f"{s}0" for s in sorts_unique] + [f"{s}1" for s in sorts_unique] + [f"{s}2" for s in sorts_unique]
        arrows = []
        for s in sorts_unique:
            arrows.append((f"{s}0", f"{s}1", f"i_{s}_0"))
            arrows.append((f"{s}1", f"{s}2", f"i_{s}_1"))
        for nm in qpa_early:
            ts, ss = self.var_types[nm]
            arrows.append((f"{ss}0", f"{ts}1", f"{nm}__0"))
        for nm in qpa_late:
            ts, ss = self.var_types[nm]
            arrows.append((f"{ss}1", f"{ts}2", f"{nm}__1"))

        pa = qpa.PathAlgebra(field, qpa.Quiver(verts, arrows))
        G = {n: pa.generator(n) for _, _, n in arrows}
        rels = []
        for nm in both:
            ts, ss = self.var_types[nm]
            rels.append(G[f"{nm}__0"] * G[f"i_{ts}_1"] - G[f"i_{ss}_0"] * G[f"{nm}__1"])
        for ts, ss, eq in all_eqs:
            acc = None
            for coeff, L, R in eq:
                if L == "1" and R == "1":
                    p = G[f"i_{ss}_0"] * G[f"i_{ts}_1"]
                elif L == "1":
                    t_r, _ = self.var_types[R]
                    p = G[f"{R}__0"] * G[f"i_{t_r}_1"]
                elif R == "1":
                    _, s_l = self.var_types[L]
                    p = G[f"i_{s_l}_0"] * G[f"{L}__1"]
                else:
                    p = G[f"{R}__0"] * G[f"{L}__1"]
                if coeff == -1:
                    p = -p
                elif coeff != 1:
                    p = p.scale_left(field.element(coeff))
                acc = p if acc is None else (acc + p)
            rels.append(acc)

        alg = pa.quotient(rels)
        qa = qpa.QuiverAlgebra.from_quotient_algebra(alg)
        meta = {
            "num_vertices": len(verts),
            "num_primary_and_aux_vars": len(self.var_types),
            "num_aux_vars": len(self.aux_defs),
            "num_early_vars": len(qpa_early),
            "num_late_vars": len(qpa_late),
            "num_both_vars": len(both),
            "num_arrows": len(arrows),
            "num_relations": len(rels),
            "algebra_dim": int(alg.dimension()),
            "sparse_koszul_dual_dim": len(verts) + len(arrows) + len(rels),
        }
        return alg, qa, verts, arrows, meta

    def make_qpa_module(
        self,
        field,
        qa,
        verts: list[str],
        arrows: list[tuple[str, str, str]],
        sort_dims: dict[str, int],
        base_col_mats: dict[str, list[list[int]]],
    ):
        all_col_mats = dict(base_col_mats)
        for nm, expr in self.aux_defs:
            ts, ss = self.var_types[nm]
            dr, dc = sort_dims[ts], sort_dims[ss]
            acc = [[0] * dc for _ in range(dr)]
            for (L, R), coeff in expr.terms.items():
                if L == "1" and R == "1":
                    for i in range(dr):
                        acc[i][i] += coeff
                elif L == "1":
                    M = all_col_mats[R]
                    for i in range(dr):
                        for j in range(dc):
                            acc[i][j] += coeff * M[i][j]
                elif R == "1":
                    M = all_col_mats[L]
                    for i in range(dr):
                        for j in range(dc):
                            acc[i][j] += coeff * M[i][j]
                else:
                    ML = all_col_mats[L]
                    MR = all_col_mats[R]
                    dm = len(MR)
                    for i in range(dr):
                        for k in range(dm):
                            if ML[i][k]:
                                vik = coeff * ML[i][k]
                                for j in range(dc):
                                    acc[i][j] += vik * MR[k][j]
            all_col_mats[nm] = acc

        zero, one = field.element(0), field.element(1)
        dims = [sort_dims[v[:-1]] for v in verts]
        v_dims = dict(zip(verts, dims))
        acts = []
        for sv, tv, n in arrows:
            ds, dt = v_dims[sv], v_dims[tv]
            if ds == 0 or dt == 0:
                continue
            if n.startswith("i_"):
                acts.append((n, [[one if r == c else zero for c in range(dt)] for r in range(ds)]))
            else:
                base = n.split("__", 1)[0]
                M_col = all_col_mats[base]
                M_qpa = [[field.element(M_col[c][r]) for c in range(dt)] for r in range(ds)]
                acts.append((n, M_qpa))
        return qa.right_module_over_path_algebra_with_dimensions(dims, acts)


def build_koszul_dual_and_tilted_modules(
    field,
    sorts: list[str],
    var_types: dict[str, tuple[str, str]],
    col_eqs: list[tuple[str, str, list[tuple[int, str, str]]]],
    mark_builders: list[tuple[dict[str, int], dict[str, list[list[int]]]]],
):
    """Materialize the full-commuting 3-layer Koszul dual A^! and tilted ordinary modules X(M) in QPA."""
    verts = [f"{s}0" for s in sorts] + [f"{s}1" for s in sorts] + [f"{s}2" for s in sorts]
    arrows = []
    for s in sorts:
        arrows.append((f"{s}0", f"{s}1", f"link_{s}_0"))
        arrows.append((f"{s}1", f"{s}2", f"link_{s}_1"))
    for nm in sorted(var_types):
        ts, ss = var_types[nm]
        arrows.append((f"{ss}0", f"{ts}1", f"{nm}_0"))
        arrows.append((f"{ss}1", f"{ts}2", f"{nm}_1"))

    relations = []
    for nm in sorted(var_types):
        ts, ss = var_types[nm]
        relations.append([[1, [f"link_{ss}_0", f"{nm}_1"]], [-1, [f"{nm}_0", f"link_{ts}_1"]]])
    for ts, ss, eq in col_eqs:
        row = []
        for coeff, L, R in eq:
            if L == "1" and R == "1":
                row.append([coeff, [f"link_{ss}_0", f"link_{ts}_1"]])
            elif L == "1":
                t_r, _ = var_types[R]
                row.append([coeff, [f"{R}_0", f"link_{t_r}_1"]])
            elif R == "1":
                _, s_l = var_types[L]
                row.append([coeff, [f"link_{s_l}_0", f"{L}_1"]])
            else:
                row.append([coeff, [f"{R}_0", f"{L}_1"]])
        relations.append(row)

    words = sorted((a, b) for _, t, a in arrows for s, _, b in arrows if s == t)
    word_index = {w: i for i, w in enumerate(words)}
    mat = SparseMatrix(
        len(relations),
        len(words),
        {(i, word_index[tuple(w)]): c for i, r in enumerate(relations) for c, w in r},
    )
    reduced, pivots = mat.rref()
    det_val = int(mat[:, list(pivots)].det(method="domain-ge"))
    if abs(det_val) != 1:
        raise AssertionError(f"Non-saturated Z-relation sublattice: pivot det = {det_val}")
    pivot_set = set(pivots)
    dual_arrows = [(t, s, "d_" + name) for s, t, name in arrows]
    pa = qpa.PathAlgebra(field, qpa.Quiver(verts, dual_arrows))
    G = {n: pa.generator(n) for _, _, n in dual_arrows}
    dual_rels = []
    for i, (a, b) in enumerate(words):
        if i in pivot_set:
            continue
        acc = G["d_" + b] * G["d_" + a]
        for row_idx, col_idx in enumerate(pivots):
            c = reduced[row_idx, i]
            if c:
                assert c.q == 1
                ic = int(c)
                x_w, y_w = words[col_idx]
                term = G["d_" + y_w] * G["d_" + x_w]
                if ic == 1:
                    acc = acc - term
                elif ic == -1:
                    acc = acc + term
                else:
                    acc = acc - term.scale_left(field.element(ic))
        dual_rels.append(acc)
    dual_alg = pa.quotient(dual_rels)
    dual_qa = qpa.QuiverAlgebra.from_quotient_algebra(dual_alg)

    ends = {name: (s, t) for s, t, name in arrows}
    n_vars = len(var_types)
    commutation = {f"{nm}_0": idx for idx, nm in enumerate(sorted(var_types))}
    comm_rows = set(range(n_vars))

    tilted_mods = []
    for sort_dims, col_mats in mark_builders:
        def rank_v(v_name: str) -> int:
            return sort_dims[v_name[:-1]]

        def action_col(arr_name: str) -> Matrix:
            s_v, t_v = ends[arr_name]
            if arr_name.startswith("link_"):
                return eye(rank_v(s_v))
            base = arr_name.rsplit("_", 1)[0]
            M = col_mats[base]
            if not M or not M[0]:
                return zeros(rank_v(t_v), rank_v(s_v))
            return Matrix(M)

        slots = defaultdict(list)
        for i, row in enumerate(relations):
            if i not in comm_rows:
                a, b = row[0][1]
                slots[ends[a][0]].append((i, rank_v(ends[b][1])))
        for s_v, t_v, name in arrows:
            if s_v.endswith("1") and not name.startswith("link_"):
                slots[s_v].append((name, rank_v(t_v)))
        for v in verts:
            if v.endswith("2"):
                slots[v].append(("vertex", rank_v(v)))

        spans = {}
        dimensions = {}
        for v in verts:
            off = 0
            spans[v] = {}
            for key, width in slots[v]:
                spans[v][key] = slice(off, off + width)
                off += width
            dimensions[v] = off

        acts = []
        for v, w, arrow in arrows:
            dw, dv = dimensions[w], dimensions[v]
            if dw == 0 or dv == 0:
                continue
            matrix = zeros(dv, dw)
            if v.endswith("1"):
                if arrow.startswith("link_"):
                    for key, block in spans[v].items():
                        if block.stop > block.start and dw > 0:
                            matrix[block, :] = -action_col(key)
                else:
                    block = spans[v][arrow]
                    if block.stop > block.start and dw > 0:
                        matrix[block, :] = eye(rank_v(w))
            else:
                projected = {}
                for i, row in enumerate(relations):
                    first, last = row[0][1]
                    if ends[first][0] != v:
                        continue
                    val = zeros(rank_v(ends[last][1]), dw)
                    for coeff, (a, b) in row:
                        if a == arrow and b in spans[w]:
                            tgt = spans[w][b]
                            if tgt.stop > tgt.start:
                                val[:, tgt] += coeff * eye(tgt.stop - tgt.start)
                    projected[i] = val
                for i, block in spans[v].items():
                    if block.stop == block.start:
                        continue
                    val = projected[i].copy()
                    for coeff, (a, b) in relations[i]:
                        if a in commutation:
                            act_b = action_col(b)
                            proj_ca = projected[commutation[a]]
                            if act_b.rows > 0 and act_b.cols > 0 and proj_ca.rows > 0:
                                val += coeff * act_b * proj_ca
                    matrix[block, :] = val
            mT = matrix.T
            qpa_mat = [[field.element(int(mT[r, c])) for c in range(dv)] for r in range(dw)]
            acts.append(("d_" + arrow, qpa_mat))

        dims_list = [dimensions[v] for v in verts]
        tilted_mods.append(dual_qa.right_module_over_path_algebra_with_dimensions(dims_list, acts))

    return dual_alg, det_val, tilted_mods


# ---------------------------------------------------------------------------
# Family 1: Unrooted BS^+(1, q) 3-layer Koszul algebras U_q and dual U_2^!
# ---------------------------------------------------------------------------


def build_unrooted_uq(field, q: int):
    verts = ["v0", "v1", "v2"]
    early = ["i0", "T0", "D0"] + [f"W{m}" for m in range(1, q)]
    late = ["i1", "T1", "D1"]
    arrows = [("v0", "v1", n) for n in early] + [("v1", "v2", n) for n in late]
    pa = qpa.PathAlgebra(field, qpa.Quiver(verts, arrows))
    G = {n: pa.generator(n) for _, _, n in arrows}
    rels = [
        G["T0"] * G["i1"] - G["i0"] * G["T1"],
        G["D0"] * G["i1"] - G["i0"] * G["D1"],
        G["W1"] * G["i1"] - G["D0"] * G["T1"],
    ]
    for m in range(2, q):
        rels.append(G[f"W{m}"] * G["i1"] - G[f"W{m-1}"] * G["T1"])
    rels.append(G["T0"] * G["D1"] - G[f"W{q-1}"] * G["T1"])
    alg = pa.quotient(rels)
    qa = qpa.QuiverAlgebra.from_quotient_algebra(alg)

    def make_mod(x: int):
        N = q * x + 1
        zero, one = field.element(0), field.element(1)
        I_mat = [[one if r == c else zero for c in range(N)] for r in range(N)]
        T_mat = [[one if (r + 1) % N == c else zero for c in range(N)] for r in range(N)]
        D_mat = [[one if (q * r) % N == c else zero for c in range(N)] for r in range(N)]
        acts = [
            ("i0", I_mat), ("T0", T_mat), ("D0", D_mat),
            ("i1", I_mat), ("T1", T_mat), ("D1", D_mat),
        ]
        for m in range(1, q):
            Wm_mat = [[one if (q * r + m) % N == c else zero for c in range(N)] for r in range(N)]
            acts.append((f"W{m}", Wm_mat))
        return qa.right_module_over_path_algebra_with_dimensions([N, N, N], acts)

    return alg, len(arrows), len(rels), make_mod


def verify_family_1(fields: dict[str, tuple[int, object]]) -> dict[str, object]:
    out_uq = []
    for q_val, field_keys in [(2, ["Q", "GF2", "GF3", "GF7"]), (3, ["Q", "GF2", "GF3"])]:
        for fk in field_keys:
            char_p, fld = fields[fk]
            alg, n_arr, n_rel, mk = build_unrooted_uq(fld, q_val)
            alg_dim = int(alg.dimension())
            expected_dim = 3 * q_val + 12
            if alg_dim != expected_dim:
                raise AssertionError(f"U_{q_val} over {fk}: dim {alg_dim} != {expected_dim}")
            gd = check_gldim_le_2(alg)
            if gd != 2:
                raise AssertionError(f"U_{q_val} over {fk}: gldim {gd} != 2")
            pairs = [(1, 2), (1, 4), (3, 3)] if q_val == 2 else [(0, 1), (1, 1)]
            pair_rows = []
            for x, y in pairs:
                nx, ny = q_val * x + 1, q_val * y + 1
                got = ext_dims(mk(x), mk(y), 3)
                exp = fox_lyndon_prediction(q_val, nx, ny, char_p)
                if got != exp:
                    raise AssertionError(f"U_{q_val} over {fk} at (x={x}, y={y}): got {got}, expected {exp}")
                pair_rows.append({"x": x, "y": y, "Nx": nx, "Ny": ny, "gcd": math.gcd(nx, ny), "ext_0_to_3": got})
            out_uq.append({
                "q": q_val,
                "field": fk,
                "char": char_p,
                "algebra_dim": alg_dim,
                "num_arrows": n_arr,
                "num_relations": n_rel,
                "sparse_koszul_dual_dim": 3 + n_arr + n_rel,
                "gldim": gd,
                "pairs": pair_rows,
            })

    # Materialize Koszul dual U_2^! (full double-copy, dim = 16, det = -1, gldim = 2):
    u2_vars = {"T": ("V", "V"), "D": ("V", "V"), "W": ("V", "V")}
    u2_eqs = [
        ("V", "V", [(1, "1", "W"), (-1, "T", "D")]),
        ("V", "V", [(1, "D", "T"), (-1, "T", "W")]),
    ]

    def u2_mark(x: int):
        N = 2 * x + 1
        Tm = [[1 if (c + 1) % N == r else 0 for c in range(N)] for r in range(N)]
        Dm = [[1 if (2 * c) % N == r else 0 for c in range(N)] for r in range(N)]
        Wm = [[1 if (2 * c + 1) % N == r else 0 for c in range(N)] for r in range(N)]
        return ({"V": N}, {"T": Tm, "D": Dm, "W": Wm})

    out_u2_dual = []
    for fk in ["Q", "GF2", "GF3"]:
        char_p, fld = fields[fk]
        d_alg, det_v, t_mods = build_koszul_dual_and_tilted_modules(
            fld, ["V"], u2_vars, u2_eqs, [u2_mark(1), u2_mark(2), u2_mark(4)]
        )
        d_dim = int(d_alg.dimension())
        gd = check_gldim_le_2(d_alg)
        if d_dim != 16 or gd != 2:
            raise AssertionError(f"U_2^! over {fk}: dim={d_dim}, gldim={gd}")
        e12 = ext_dims(t_mods[0], t_mods[1], 3)
        e14 = ext_dims(t_mods[0], t_mods[2], 3)
        if e12 != fox_lyndon_prediction(2, 3, 5, char_p) or e14 != fox_lyndon_prediction(2, 3, 9, char_p):
            raise AssertionError(f"U_2^! tilted Ext mismatch over {fk}: e12={e12}, e14={e14}")
        out_u2_dual.append({
            "field": fk,
            "dual_algebra_dim": d_dim,
            "pivot_det": det_v,
            "gldim": gd,
            "tilted_module_dims_x_1_2_4": [int(m.dimension) for m in t_mods],
            "ext_X1_X2": e12,
            "ext_X1_X4": e14,
        })

    return {"unrooted_Uq": out_uq, "unrooted_U2_koszul_dual": out_u2_dual}


# ---------------------------------------------------------------------------
# Family 2: Naively rooted BS_raw(1, 2) 3-layer Koszul pair A_raw(2) & A_raw(2)^!
# ---------------------------------------------------------------------------


def build_naive_rooted_bs1q_system(q: int) -> HigmanSystem:
    """General radix-q naively rooted BS_raw(1, q): D T = T^q D on P + C_1 + ... + C_q (sorts P, B)."""
    sys = HigmanSystem(["P"] + ["B"] * q)
    I1 = SymExpr.one
    T = sys.zero_mat()
    for c_idx in range(1, q):
        T[c_idx + 1][c_idx] = I1()
    T[0][0] = sys.new_var("t00", "P", "P")
    T[0][q] = sys.new_var(f"t0{q}", "P", "B")
    T[1][0] = sys.new_var("t10", "B", "P")
    T[1][q] = sys.new_var(f"t1{q}", "B", "B")

    D = sys.zero_mat()
    D[0][0] = I1()
    for a in range(1, q + 1):
        for b in range(1, q + 1):
            D[a][b] = sys.new_var(f"d{a}{b}", "B", "B")

    DT = sys.mat_mul(D, T)
    TqD = D
    for _ in range(q):
        TqD = sys.mat_mul(T, TqD)
    sys.add_mat_eq(sys.mat_sub(DT, TqD))
    return sys


def make_naive_rooted_bs1q_mark(q: int, x: int) -> tuple[dict[str, int], dict[str, list[list[int]]]]:
    N = q * x + 1
    P_idx = [0]
    C_idx = {a: [q * m + a for m in range(x)] for a in range(1, q + 1)}

    def sub(tl: list[int], sl: list[int], fn) -> list[list[int]]:
        tp = {val: p for p, val in enumerate(tl)}
        m = [[0] * len(sl) for _ in range(len(tl))]
        for si, sv in enumerate(sl):
            im = fn(sv)
            if im in tp:
                m[tp[im]][si] = 1
        return m

    T_fn = lambda i: (i + 1) % N
    D_fn = lambda i: (q * i) % N
    mats = {
        "t00": sub(P_idx, P_idx, T_fn),
        f"t0{q}": sub(P_idx, C_idx[q], T_fn),
        "t10": sub(C_idx[1], P_idx, T_fn),
        f"t1{q}": sub(C_idx[1], C_idx[q], T_fn),
    }
    for a in range(1, q + 1):
        for b in range(1, q + 1):
            mats[f"d{a}{b}"] = sub(C_idx[a], C_idx[b], D_fn)
    return ({"P": 1, "B": x}, mats)


def verify_family_2(fields: dict[str, tuple[int, object]]) -> dict[str, object]:
    sys2 = build_naive_rooted_bs1q_system(2)
    ar2_vars = {
        "a": ("P", "P"), "b": ("P", "B"), "c": ("B", "P"), "d": ("B", "B"),
        "e": ("B", "B"), "f": ("B", "B"), "j": ("B", "B"), "k": ("B", "B"),
        "w1": ("P", "B"), "w2": ("P", "B"),
    }
    ar2_eqs = [
        ("P", "B", [(1, "1", "w1"), (-1, "b", "j")]),
        ("P", "B", [(1, "1", "w2"), (-1, "b", "k")]),
        ("P", "P", [(1, "1", "a"), (-1, "a", "a")]),
        ("P", "B", [(1, "a", "w1"), (1, "b", "e")]),
        ("P", "B", [(1, "1", "b"), (-1, "a", "w2"), (-1, "b", "f")]),
        ("B", "P", [(1, "e", "c"), (-1, "c", "a")]),
        ("B", "B", [(1, "1", "f"), (-1, "c", "w1"), (-1, "d", "e")]),
        ("B", "B", [(1, "e", "d"), (-1, "c", "w2"), (-1, "d", "f")]),
        ("B", "P", [(1, "j", "c"), (-1, "1", "c")]),
        ("B", "B", [(1, "1", "k"), (-1, "d", "j")]),
        ("B", "B", [(1, "j", "d"), (-1, "d", "k")]),
    ]

    def ar2_dual_mark(x: int):
        N = 2 * x + 1
        P_idx, O_idx, I_idx = [0], [2 * m + 1 for m in range(x)], [2 * m + 2 for m in range(x)]

        def sub(tl, sl, fn):
            tp = {val: p for p, val in enumerate(tl)}
            m = [[0] * len(sl) for _ in range(len(tl))]
            for si, sv in enumerate(sl):
                im = fn(sv)
                if im in tp:
                    m[tp[im]][si] = 1
            return m

        T_fn, D_fn, TD_fn = lambda i: (i + 1) % N, lambda i: (2 * i) % N, lambda i: (2 * i + 1) % N
        return ({"P": 1, "B": x}, {
            "a": sub(P_idx, P_idx, T_fn), "b": sub(P_idx, I_idx, T_fn),
            "c": sub(O_idx, P_idx, T_fn), "d": sub(O_idx, I_idx, T_fn),
            "e": sub(O_idx, O_idx, D_fn), "f": sub(O_idx, I_idx, D_fn),
            "j": sub(I_idx, O_idx, D_fn), "k": sub(I_idx, I_idx, D_fn),
            "w1": sub(P_idx, O_idx, TD_fn), "w2": sub(P_idx, I_idx, TD_fn),
        })

    records = []
    for fk in ["Q", "GF2", "GF3"]:
        _, fld = fields[fk]
        alg, qa, verts, arrows, meta = sys2.compile_to_qpa(fld, ["P", "B"])
        gd = check_gldim_le_2(alg)
        if meta["algebra_dim"] != 56 or meta["sparse_koszul_dual_dim"] != 41 or gd != 2:
            raise AssertionError(f"A_raw(2) over {fk} unexpected metadata: {meta}, gldim={gd}")
        mods = [sys2.make_qpa_module(fld, qa, verts, arrows, *make_naive_rooted_bs1q_mark(2, x)) for x in range(4)]

        d_alg, det_v, t_mods = build_koszul_dual_and_tilted_modules(
            fld, ["P", "B"], ar2_vars, ar2_eqs, [ar2_dual_mark(x) for x in range(4)]
        )
        d_dim = int(d_alg.dimension())
        d_gd = check_gldim_le_2(d_alg)
        t_dims = [int(m.dimension) for m in t_mods]
        if d_dim != 51 or d_gd != 2 or t_dims != [10, 23, 36, 49]:
            raise AssertionError(f"A_raw(2)^! over {fk}: dim={d_dim}, gldim={d_gd}, t_dims={t_dims}")

        grid = {}
        for x in range(4):
            for y in range(4):
                exp = [1, 0, 2 * x, 0] if x == y else [0, 0, x + y + 1, 0]
                got_primal = ext_dims(mods[x], mods[y], 3)
                got_dual = ext_dims(t_mods[x], t_mods[y], 3)
                if got_primal != exp or got_dual != exp:
                    raise AssertionError(
                        f"BS_raw(1,2) mismatch over {fk} at ({x},{y}): primal={got_primal}, dual={got_dual}, exp={exp}"
                    )
                grid[f"({x},{y})"] = got_primal

        records.append({
            "field": fk,
            "primal_meta": meta,
            "primal_gldim": gd,
            "full_dual_dim": d_dim,
            "full_dual_pivot_det": det_v,
            "full_dual_gldim": d_gd,
            "tilted_module_dims_x_0_to_3": t_dims,
            "ext_grid_0_to_3": grid,
        })
    return {"naive_rooted_bs12": records}


# ---------------------------------------------------------------------------
# Family 3: Radix-3 naively rooted BS_raw(1, 3) & Kummer mu_2 jump in char 2
# ---------------------------------------------------------------------------


def verify_family_3(fields: dict[str, tuple[int, object]]) -> dict[str, object]:
    sys3 = build_naive_rooted_bs1q_system(3)
    records = []
    for fk in ["Q", "GF3", "GF2"]:
        char_p, fld = fields[fk]
        alg, qa, verts, arrows, meta = sys3.compile_to_qpa(fld, ["P", "B"])
        gd = check_gldim_le_2(alg)
        if meta["algebra_dim"] != 106 or meta["sparse_koszul_dual_dim"] != 65 or gd != 2:
            raise AssertionError(f"A_raw(3) over {fk} unexpected metadata: {meta}, gldim={gd}")
        mods = [sys3.make_qpa_module(fld, qa, verts, arrows, *make_naive_rooted_bs1q_mark(3, x)) for x in range(3)]
        grid = {}
        for x in range(3):
            for y in range(3):
                if x != y:
                    exp = [0, 0, 2 * (x + y) + 1, 0]
                elif char_p == 2:
                    exp = [1, 1, 4 * x + 1, 0]
                else:
                    exp = [1, 0, 4 * x, 0]
                got = ext_dims(mods[x], mods[y], 3)
                if got != exp:
                    raise AssertionError(f"BS_raw(1,3) mismatch over {fk} at ({x},{y}): got {got}, exp {exp}")
                grid[f"({x},{y})"] = got
        records.append({
            "field": fk,
            "char": char_p,
            "meta": meta,
            "gldim": gd,
            "cycle_lengths": [3 * x + 1 for x in range(3)],
            "ext_grid_0_to_2": grid,
        })
    return {"naive_rooted_bs13": records}


# ---------------------------------------------------------------------------
# Family 4: State-free root-return corank & exhaustive 43,890 word-operator check
# ---------------------------------------------------------------------------


def odd_support_coranks() -> dict[str, object]:
    """Compute corank of [delta_h | e_{odd > 0} | e_{odd < 0}] in [-2x, 2y] over Q and GF(2)."""
    diag_rows = []
    for x in range(7):
        n_rows = 4 * x + 1
        sh = 2 * x
        cols = []
        for h in range(-x, x + 1):
            v = [0] * n_rows
            v[sh + 2 * h] += 1
            v[sh + h] -= 2
            cols.append(v)
        for h_i in range(1, x + 1):
            vp = [0] * n_rows
            vp[sh + (2 * h_i - 1)] = 1
            vm = [0] * n_rows
            vm[sh - (2 * h_i - 1)] = 1
            cols.extend([vp, vm])
        M = Matrix(cols).T
        rk_q = int(M.rank())
        # Bitwise GF(2) rank:
        basis = []
        for col in cols:
            bits = 0
            for idx, val in enumerate(col):
                if val & 1:
                    bits |= 1 << idx
            for b in basis:
                if (bits ^ b) < bits:
                    bits ^= b
            if bits:
                basis.append(bits)
                basis.sort(reverse=True)
        corank_q = n_rows - rk_q
        corank_f2 = n_rows - len(basis)
        if corank_q != 0 or corank_f2 != 0:
            raise AssertionError(f"Diagonal x={x}: corank_q={corank_q}, corank_f2={corank_f2}")
        diag_rows.append({"x": x, "corank_Q": corank_q, "corank_GF2": corank_f2})

    off_diag_rows = []
    for x, y in [(0, t) for t in range(1, 8)] + [(1, 7), (2, 8)]:
        t = y - x
        n_rows = 2 * x + 2 * y + 1
        sh = 2 * x
        cols = []
        for h in range(-x, y + 1):
            v = [0] * n_rows
            v[sh + 2 * h] += 1
            v[sh + h] -= 1
            v[sh + h + t] -= 1
            cols.append(v)
        for h_i in range(1, y + 1):
            vp = [0] * n_rows
            vp[sh + (2 * h_i - 1)] = 1
            cols.append(vp)
        for j_i in range(1, x + 1):
            vm = [0] * n_rows
            vm[sh - (2 * j_i - 1)] = 1
            cols.append(vm)
        rk_q = int(Matrix(cols).T.rank())
        basis = []
        for col in cols:
            bits = 0
            for idx, val in enumerate(col):
                if val & 1:
                    bits |= 1 << idx
            for b in basis:
                if (bits ^ b) < bits:
                    bits ^= b
            if bits:
                basis.append(bits)
                basis.sort(reverse=True)
        cq = n_rows - rk_q
        cf2 = n_rows - len(basis)
        if cq < 2 or cf2 < 2:
            raise AssertionError(f"Expected corank >= 2 at ({x},{y}), got Q={cq}, GF2={cf2}")
        if t == 6 and (cq != 3 or cf2 != 3):
            raise AssertionError(f"Expected corank == 3 at t=6 ({x},{y}), got Q={cq}, GF2={cf2}")
        off_diag_rows.append({"x": x, "y": y, "t": t, "corank_Q": cq, "corank_GF2": cf2})

    return {"diagonal_0_to_6": diag_rows, "off_diagonal_samples": off_diag_rows}


def exhaustive_state_free_word_check() -> dict[str, object]:
    """Exhaust all 43,890 1- and 2-term length <= 3 (T^{+-1}, D^{+-1}, P) word operators over GF(2)."""

    def make_ops(y: int) -> dict[str, list[int]]:
        N = 2 * y + 1
        inv2 = y + 1
        T = lambda i: (i + 1) % N
        Ti = lambda i: (i - 1) % N
        D = lambda i: (2 * i) % N
        Di = lambda i: (inv2 * i) % N
        prim = {"I": lambda i: i, "T": T, "Ti": Ti, "D": D, "Di": Di}
        words = {"I": [i for i in range(1, N, 2)]}
        cur = dict(prim)
        for _ in range(1, 4):
            nxt = {}
            for wn, fn in cur.items():
                vec = tuple(fn(i) for i in range(1, N, 2))
                if vec not in words.values():
                    words[wn] = list(vec)
                for pn, pfn in prim.items():
                    if pn != "I":
                        nxt[f"{pn}*{wn}"] = (lambda f1=pfn, f2=fn: (lambda i: f1(f2(i))))()
            cur = nxt
        return words

    w_by_y = {y: make_ops(y) for y in range(1, 8)}
    w_names = [wn for wn in w_by_y[4] if all(wn in w_by_y[y] for y in range(1, 8))]

    def reduce_basis(vecs: list[int]) -> list[int]:
        basis: list[int] = []
        for x in vecs:
            for b in basis:
                if (x ^ b) < x:
                    x ^= b
            if x:
                basis.append(x)
                basis.sort(reverse=True)
        return basis

    def delta_bits(x: int, y: int) -> list[int]:
        t = y - x
        sh0 = 2 * x
        cols = []
        for h in range(-x, y + 1):
            v = 0
            for r in (2 * h, h, h + t):
                v ^= 1 << (sh0 + r)
            cols.append(v)
        return cols

    def eval_L_bits(y: int, spec: list[tuple[int, str, bool]], sh0: int) -> list[int]:
        cols = []
        for h_i in range(y):
            v = 0
            for _, wn, kp in spec:
                pos = w_by_y[y][wn][h_i]
                if kp and pos == 0:
                    continue
                v ^= 1 << (sh0 + pos)
            cols.append(v)
        return cols

    def eval_M_bits(x: int, spec: list[tuple[int, str, bool]], sh0: int) -> list[int]:
        cols = []
        for j_i in range(x):
            v = 0
            for _, wn, kp in spec:
                pos = w_by_y[x][wn][j_i]
                if kp and pos == 0:
                    continue
                v ^= 1 << (sh0 - pos)
            cols.append(v)
        return cols

    candidates: list[list[tuple[int, str, bool]]] = []
    for wn in w_names:
        candidates.append([(1, wn, False)])
        candidates.append([(1, wn, True)])
    for w1, w2 in itertools.combinations(w_names, 2):
        for kp1 in (False, True):
            for kp2 in (False, True):
                candidates.append([(1, w1, kp1), (-1, w2, kp2)])
                candidates.append([(1, w1, kp1), (1, w2, kp2)])

    if len(w_names) != 105 or len(candidates) != 43890:
        raise AssertionError(f"Unexpected word pool sizes: {len(w_names)}, {len(candidates)}")

    base_0y = {y: reduce_basis(delta_bits(0, y) + [1 << (2 * y)]) for y in range(1, 7)}
    base_x0 = {x: reduce_basis(delta_bits(x, 0) + [1 << 0]) for x in range(1, 7)}

    good_L = []
    good_M = []
    for spec in candidates:
        if all(len(reduce_basis(base_0y[y] + eval_L_bits(y, spec, 0))) == 2 * y + 1 for y in range(1, 7)):
            good_L.append(spec)
        if all(len(reduce_basis(base_x0[x] + eval_M_bits(x, spec, 2 * x))) == 2 * x + 1 for x in range(1, 7)):
            good_M.append(spec)

    if len(good_L) != 429 or len(good_M) != 429:
        raise AssertionError(f"Expected 429 good_L and 429 good_M, got {len(good_L)}, {len(good_M)}")

    # Count survivors at max_n = 1 and max_n = 2:
    b11 = reduce_basis(delta_bits(1, 1))
    L1 = [eval_L_bits(1, sp, 2) for sp in good_L]
    M1 = [eval_M_bits(1, sp, 2) for sp in good_M]
    surv_n1 = []
    for i, l1 in enumerate(L1):
        b_l = reduce_basis(b11 + l1)
        if len(b_l) < 4:
            continue
        for j, m1 in enumerate(M1):
            if len(reduce_basis(b_l + m1)) == 5:
                surv_n1.append((i, j))

    # Test surviving pairs from max_n = 1 on (1, 2), (2, 1), (2, 2):
    b12 = reduce_basis(delta_bits(1, 2) + [1 << 6])
    b21 = reduce_basis(delta_bits(2, 1) + [1 << 0])
    b22 = reduce_basis(delta_bits(2, 2))
    surv_n2 = 0
    for i, j in surv_n1:
        if len(reduce_basis(b12 + eval_L_bits(2, good_L[i], 2) + eval_M_bits(1, good_M[j], 2))) < 7:
            continue
        if len(reduce_basis(b21 + eval_L_bits(1, good_L[i], 4) + eval_M_bits(2, good_M[j], 4))) < 7:
            continue
        if len(reduce_basis(b22 + eval_L_bits(2, good_L[i], 4) + eval_M_bits(2, good_M[j], 4))) < 9:
            continue
        surv_n2 += 1

    if len(surv_n1) != 20736 or surv_n2 != 0:
        raise AssertionError(f"Unexpected survival counts: max_n=1 -> {len(surv_n1)}, max_n=2 -> {surv_n2}")

    return {
        "distinct_length_le_3_word_maps": len(w_names),
        "total_1_and_2_term_candidates": len(candidates),
        "good_L_passing_0_y_for_y_1_to_6_GF2": len(good_L),
        "good_M_passing_x_0_for_x_1_to_6_GF2": len(good_M),
        "surviving_pairs_on_0_le_x_y_le_1_GF2": len(surv_n1),
        "surviving_pairs_on_0_le_x_y_le_2_GF2": surv_n2,
    }


def main() -> None:
    t0 = time.time()
    fields: dict[str, tuple[int, object]] = {
        "Q": (0, qpa.Field.rational()),
        "GF2": (2, qpa.Field.prime(2)),
        "GF3": (3, qpa.Field.prime(3)),
        "GF7": (7, qpa.Field.prime(7)),
    }

    fam1 = verify_family_1(fields)
    fam2 = verify_family_2(fields)
    fam3 = verify_family_3(fields)
    fam4 = {
        "odd_support_coranks": odd_support_coranks(),
        "state_free_word_operator_exhaustion": exhaustive_state_free_word_check(),
    }
    elapsed = round(time.time() - t0, 3)

    payload = {
        "question": "ARC-Q07",
        "backend": "qpa-rust 0.2.1 (Python `qpa` binding)",
        "elapsed_seconds": elapsed,
        "all_predictions_confirmed": True,
        "family_1_unrooted_bs1q": fam1,
        "family_2_naive_rooted_bs12": fam2,
        "family_3_naive_rooted_bs13": fam3,
        "family_4_state_free_obstructions": fam4,
    }

    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"ARC-Q07 QPA verification succeeded in {elapsed:.3f}s -> {OUT_JSON}")


if __name__ == "__main__":
    main()
