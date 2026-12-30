"""Exact QPA checks for ARC-Q05: degree reflection +q -> 2 - q, Mix splitting, and the circle no-go theorem.

This script checks four finite-dimensional bound-quiver families with qpa-rust (`import qpa`):

1. Admissible 3-block reflection algebras B_q of dimension 14(q + 1) on 3(q + 1) vertices
   for q = 1, 2, 3, 4 over Q, GF(3), and GF(4) (characteristic 2), realizing the two-functor
   cone E_q = cone(i_1(N_q) -> i_2(N_q)) on the q-spherelike module N_q over the radical-square-zero
   algebra C_q of global dimension q (dim C_q = 2q + 2). Prediction:
     - q = 1: H*(RHom(E_1, E_1)) = {0: 1, 1: 1}   (2 - 1 = +1, circle returns to a circle),
     - q = 2: H*(RHom(E_2, E_2)) = {0: 2}         (2 - 2 =  0, dual numbers, presilting),
     - q = 3: H*(RHom(E_3, E_3)) = {-1: 1, 0: 1}  (2 - 3 = -1, negative circle Lambda(u_{-1})),
     - q = 4: H*(RHom(E_4, E_4)) = {-2: 1, 0: 1}  (2 - 4 = -2, Lambda(u_{-2})).

2. Mixed complex decomposition H*(Mix(N_q, N_q)) = H*(RHom_{B_q}(i_1(N_q), i_2(N_q))) over Q
   for q = 1, 2, 3, 4, verifying Mix(N_q, N_q) ~= RHom_{C_q}(N_q, N_q) + Q(N_q, N_q) with
   H*(Q(N_q, N_q)) concentrated in degrees {1 - q, +q} (D(Q) ~= Q[+1], concentrated in {0, 1}
   precisely at q = 1), together with the properly q-spherelike extension C'_q (dim C'_q = 2q + 4,
   adding one sink q + 1 so S_{C'_q}(N_q) is not N_q[q], i.e. HKP asphericality Q^{HKP}_{N_q} != 0)
   for q = 1, 3 over Q.

3. Prime-field GF(2) reflection algebras B_q^{(GF(2))} for q = 1, 2, 3 (dim = 35, 49, 63),
   replacing a_1 : 0 -> 1 by two parallel arrows twisted by the order-3 automorphism
   [[0, 1], [1, 1]] in GL_2(GF(2)) so N_q is a wedge S^q v S^q (Ext^q = GF(2)^2) and
   RHom(E_q, E_q) reflects +q -> 2 - q with multiplicity 2 ({0: 1, 1: 2}, {0: 3}, {-1: 2, 0: 1}).

4. Non-cone and multi-summand circle tests in <i_1(N_1), i_2(N_1)> subset K^b(proj B_1) (q = 1)
   over Q, verifying chi_{>=1}(RHom_{B_1}(Z, Z)) >= 1 and positive self-Ext nonvanishing on
   the Jordan-length-2 self-extension cone, shifted cones, and split/glued multi-summand complexes.

Conventions: QPA path products are in chronological traversal order (a * b means arrow a followed
by arrow b), and modules are QPA right modules, matching notes/2026-12-08-212103.
"""

from __future__ import annotations

from datetime import datetime, timezone
import hashlib
import importlib.metadata
import json
from pathlib import Path
import platform
import sys

import qpa


def ext_dimensions(source, target, max_deg: int) -> list[int]:
    dims = [source.hom_dimension_to(target)]
    cur = source
    for d in range(1, max_deg + 1):
        if d > 1:
            cur = cur.first_syzygy()
        dims.append(cur.ext1_dimension(target))
    return dims


def qpa_field_rank(field, mat: list[list]) -> int:
    if not mat or not mat[0]:
        return 0
    zero = field.element(0)
    one = field.element(1)
    a_mat = [row[:] for row in mat]
    rows, cols = len(a_mat), len(a_mat[0])
    r = 0
    for c in range(cols):
        piv = next((rr for rr in range(r, rows) if a_mat[rr][c] != zero), None)
        if piv is None:
            continue
        a_mat[r], a_mat[piv] = a_mat[piv], a_mat[r]
        inv = one / a_mat[r][c]
        a_mat[r] = [x * inv for x in a_mat[r]]
        for rr in range(rows):
            if rr != r and a_mat[rr][c] != zero:
                fac = a_mat[rr][c]
                a_mat[rr] = [a_mat[rr][cc] - fac * a_mat[r][cc] for cc in range(cols)]
        r += 1
    return r


def hom_complex_cohomology_qpa(
    field,
    src_terms: dict[int, object],
    src_diffs: dict[int, object],
    dst_terms: dict[int, object],
    dst_diffs: dict[int, object],
    deg_range: range,
) -> dict[str, int]:
    """Compute H^n(Hom^*_B(src, dst)) for bounded projective complexes using QPA hom_basis_to and compose."""
    for terms, diffs in ((src_terms, src_diffs), (dst_terms, dst_diffs)):
        for d in sorted(diffs):
            if (d + 1) in diffs:
                comp = diffs[d].compose(diffs[d + 1])
                if not comp.is_zero:
                    raise AssertionError(f"Complex differential d^2 != 0 at degree {d}")

    hom_bases: dict[tuple[int, int], list] = {}
    basis_vecs: dict[tuple[int, int], list[list]] = {}
    for i in src_terms:
        for j in dst_terms:
            b_list = src_terms[i].hom_basis_to(dst_terms[j])
            hom_bases[(i, j)] = b_list
            basis_vecs[(i, j)] = [
                [x for row in h.underlying_linear_matrix() for x in row] for h in b_list
            ]

    zero = field.element(0)
    one = field.element(1)
    minus_one = field.element(-1)

    def coords_in_basis(i: int, j: int, morph) -> list:
        b_vecs = basis_vecs[(i, j)]
        if not b_vecs:
            return []
        v = [x for row in morph.underlying_linear_matrix() for x in row]
        m_len = len(v)
        k_dim = len(b_vecs)
        aug = [[b_vecs[col][row] for col in range(k_dim)] + [v[row]] for row in range(m_len)]
        r = 0
        for col in range(k_dim):
            piv = next((rr for rr in range(r, m_len) if aug[rr][col] != zero), None)
            if piv is None:
                raise AssertionError("QPA hom_basis_to vectors not linearly independent")
            aug[r], aug[piv] = aug[piv], aug[r]
            inv = one / aug[r][col]
            aug[r] = [x * inv for x in aug[r]]
            for rr in range(m_len):
                if rr != r and aug[rr][col] != zero:
                    fac = aug[rr][col]
                    aug[rr] = [aug[rr][cc] - fac * aug[r][cc] for cc in range(k_dim + 1)]
            r += 1
        return [aug[idx][k_dim] for idx in range(k_dim)]

    all_degs = range(min(deg_range) - 1, max(deg_range) + 2)
    space_slots: dict[int, list[tuple[int, int, int, int]]] = {}
    space_dims: dict[int, int] = {}
    for n in all_degs:
        slots = []
        cur = 0
        for i in sorted(src_terms):
            j = i + n
            if j in dst_terms:
                d = len(hom_bases[(i, j)])
                if d > 0:
                    slots.append((i, j, cur, d))
                    cur += d
        space_slots[n] = slots
        space_dims[n] = cur

    diff_ranks: dict[int, int] = {}
    for n in range(min(deg_range) - 1, max(deg_range) + 1):
        src_slots = space_slots[n]
        dst_slots = space_slots[n + 1]
        dst_offset = {(i, j): off for (i, j, off, _) in dst_slots}
        mat = [[zero] * space_dims[n] for _ in range(space_dims[n + 1])]
        sgn_n = minus_one if (n % 2 != 0) else one
        for (i, j, src_off, _) in src_slots:
            for k_idx, f_morph in enumerate(hom_bases[(i, j)]):
                col = src_off + k_idx
                if j in dst_diffs and (i, j + 1) in dst_offset:
                    comp1 = f_morph.compose(dst_diffs[j])
                    c1 = coords_in_basis(i, j + 1, comp1)
                    off1 = dst_offset[(i, j + 1)]
                    for idx, val in enumerate(c1):
                        mat[off1 + idx][col] = mat[off1 + idx][col] + val
                if (i - 1) in src_diffs and (i - 1, j) in dst_offset:
                    comp2 = src_diffs[i - 1].compose(f_morph)
                    c2 = coords_in_basis(i - 1, j, comp2)
                    off2 = dst_offset[(i - 1, j)]
                    for idx, val in enumerate(c2):
                        mat[off2 + idx][col] = mat[off2 + idx][col] - sgn_n * val
        diff_ranks[n] = qpa_field_rank(field, mat)

    out: dict[str, int] = {}
    for n in deg_range:
        val = space_dims[n] - diff_ranks[n] - diff_ranks[n - 1]
        if val != 0:
            out[str(n)] = val
    return out


def arrow_left_mult_hom(field, verts: list[str], arrows: list[tuple[str, str, str]], projs: list, arr_name: str):
    v_idx = {v: i for i, v in enumerate(verts)}
    arr_idx = next(i for i, (_, _, n) in enumerate(arrows) if n == arr_name)
    dst_v, src_v, _ = arrows[arr_idx]
    p_src = projs[v_idx[src_v]]
    p_dst = projs[v_idx[dst_v]]
    target_vec = p_dst.arrow_matrices[arr_idx][0]
    basis = p_src.hom_basis_to(p_dst)
    zero = field.element(0)
    one = field.element(1)
    k_dim = len(basis)
    m_len = len(target_vec)
    cols = [h.vertex_matrices[v_idx[src_v]][0] for h in basis]
    aug = [[cols[c][r] for c in range(k_dim)] + [target_vec[r]] for r in range(m_len)]
    r = 0
    for c in range(k_dim):
        piv = next((rr for rr in range(r, m_len) if aug[rr][c] != zero), None)
        if piv is None:
            raise AssertionError(f"Arrow left multiplication lift failed for {arr_name}")
        aug[r], aug[piv] = aug[piv], aug[r]
        inv = one / aug[r][c]
        aug[r] = [x * inv for x in aug[r]]
        for rr in range(m_len):
            if rr != r and aug[rr][c] != zero:
                fac = aug[rr][c]
                aug[rr] = [aug[rr][cc] - fac * aug[r][cc] for cc in range(k_dim + 1)]
        r += 1
    res = p_src.zero_map_to(p_dst)
    for c_idx, h in enumerate(basis):
        coeff = aug[c_idx][k_dim]
        if coeff != zero:
            res = res.add(h.scale(coeff))
    return res


def block_map(source_sum, target_sum, block_dict: dict[tuple[int, int], object]):
    projs = source_sum.direct_sum_projections() if source_sum.is_direct_sum else [source_sum.identity()]
    incls = target_sum.direct_sum_inclusions() if target_sum.is_direct_sum else [target_sum.identity()]
    total = source_sum.zero_map_to(target_sum)
    for (r_out, c_in), f in block_dict.items():
        total = total.add(projs[c_in].compose(f).compose(incls[r_out]))
    return total


def build_cq_and_spherelike(field, q: int, extra_sink: bool = False):
    """Build C_q (or properly q-spherelike C'_q with extra sink q+1) and module N_q."""
    n_verts = q + 2 if extra_sink else q + 1
    verts = [str(i) for i in range(n_verts)]
    arrows = [(str(i - 1), str(i), f"a_{i}") for i in range(1, q + 1)] + [("0", str(q), "c")]
    if extra_sink:
        arrows.append((str(q), str(q + 1), "d_out"))
    pa = qpa.PathAlgebra(field, qpa.Quiver(verts, arrows))
    g = {name: pa.generator(name) for _, _, name in arrows}
    rels = [g[f"a_{i}"] * g[f"a_{i+1}"] for i in range(1, q)]
    if extra_sink:
        rels.append(g[f"a_{q}"] * g["d_out"])
        rels.append(g["c"] * g["d_out"])
    alg = pa.quotient(rels)
    qa = qpa.QuiverAlgebra.from_quotient_algebra(alg)
    dims = [1 if i in (0, q) else 0 for i in range(n_verts)]
    nq = qa.right_module_over_path_algebra_with_dimensions(dims, [("c", [[field.element(1)]])])
    return alg, nq


def build_bq_admissible(field, q: int, lam_elem, extra_sink: bool = False):
    """Build the minimal admissible 3-block reflection algebra B_q (or B'_q when extra_sink=True)."""
    max_v = q + 1 if extra_sink else q
    verts = [f"b{b}_{i}" for b in (1, 2, 3) for i in range(max_v + 1)]
    arrows = []
    for b in (1, 2, 3):
        for i in range(1, q + 1):
            arrows.append((f"b{b}_{i-1}", f"b{b}_{i}", f"a{b}_{i}"))
        arrows.append((f"b{b}_0", f"b{b}_{q}", f"c{b}"))
        if extra_sink:
            arrows.append((f"b{b}_{q}", f"b{b}_{q+1}", f"dout{b}"))
    for i in range(max_v + 1):
        arrows.append((f"b3_{i}", f"b2_{i}", f"u_{i}"))
    for i in range(max_v + 1):
        arrows.append((f"b2_{i}", f"b1_{i}", f"s_{i}"))
        arrows.append((f"b2_{i}", f"b1_{i}", f"r_{i}"))
    for i in range(1, q + 1):
        arrows.append((f"b3_{i}", f"b1_{i-1}", f"ad_{i}"))
    arrows.append((f"b3_{q}", f"b1_0", "cd"))
    if extra_sink:
        arrows.append((f"b3_{q+1}", f"b1_{q}", "doutd"))

    pa = qpa.PathAlgebra(field, qpa.Quiver(verts, arrows))
    g = {name: pa.generator(name) for _, _, name in arrows}

    ed = {0: g["a3_1"] * g["ad_1"]}
    for i in range(1, q + 1):
        ed[i] = g[f"ad_{i}"] * g[f"a1_{i}"]
    if extra_sink:
        ed[q + 1] = g["doutd"] * g["dout1"]

    rels = []
    for b in (1, 2, 3):
        for i in range(1, q):
            rels.append(g[f"a{b}_{i}"] * g[f"a{b}_{i+1}"])
        if extra_sink:
            rels.append(g[f"a{b}_{q}"] * g[f"dout{b}"])
            rels.append(g[f"c{b}"] * g[f"dout{b}"])

    for i in range(1, q + 1):
        rels.append(g[f"a3_{i}"] * g[f"u_{i}"] - g[f"u_{i-1}"] * g[f"a2_{i}"])
    rels.append(g["c3"] * g[f"u_{q}"] - g["u_0"] * g["c2"])
    if extra_sink:
        rels.append(g["dout3"] * g[f"u_{q+1}"] - g[f"u_{q}"] * g["dout2"])

    for i in range(1, q + 1):
        rels.append(g[f"a2_{i}"] * g[f"r_{i}"] - g[f"r_{i-1}"] * g[f"a1_{i}"])
        if i == 1:
            rels.append(g["a2_1"] * g["s_1"] - (g["s_0"] * g["a1_1"]).scale_left(lam_elem))
        else:
            rels.append(g[f"a2_{i}"] * g[f"s_{i}"] - g[f"s_{i-1}"] * g[f"a1_{i}"])
    rels.append(g["c2"] * g[f"r_{q}"] - g["r_0"] * g["c1"])
    rels.append(g["c2"] * g[f"s_{q}"] - g["s_0"] * g["c1"])
    if extra_sink:
        rels.append(g["dout2"] * g[f"r_{q+1}"] - g[f"r_{q}"] * g["dout1"])
        rels.append(g["dout2"] * g[f"s_{q+1}"] - g[f"s_{q}"] * g["dout1"])

    for i in range(2, q + 1):
        rels.append(g[f"a3_{i}"] * g[f"ad_{i}"] - ed[i - 1])
    rels.append(g["c3"] * g["cd"] - ed[0])
    rels.append(g["cd"] * g["c1"] - ed[q])
    if extra_sink:
        rels.append(g["dout3"] * g["doutd"] - ed[q])

    for i in range(1, q + 1):
        rels.append(ed[i - 1] * g[f"a1_{i}"])
        rels.append(g[f"a3_{i}"] * ed[i])
    rels.append(ed[0] * g["c1"])
    rels.append(g["c3"] * ed[q])
    rels.append(g["ad_1"] * g["c1"])
    rels.append(g["cd"] * g["a1_1"])
    rels.append(g["c3"] * g[f"ad_{q}"])
    rels.append(g[f"a3_{q}"] * g["cd"])
    if extra_sink:
        rels.append(ed[q] * g["dout1"])
        rels.append(g["dout3"] * ed[q + 1])
        rels.append(g[f"ad_{q}"] * g["dout1"] if q == 0 else g["doutd"] * g["a1_1"] if q == 0 else (ed[q] * g["dout1"]))
        # Cross products into/out of doutd : (3, q+1) -> (1, q):
        # Out of (1, q) is dout1 (already = ed[q+1]). Into (3, q+1) is dout3 (already = ed[q]).
        # Out of ad_q : (3, q) -> (1, q-1) has no dout1 unless q==0. Out of cd : (3, q) -> (1, 0) has dout1 only if q==0.
        # Into ad_q or cd from dout3: dout3 ends at q+1 != q, so no composition!

    rels.append(g["u_0"] * g["s_0"] - ed[0])
    rels.append(g["u_0"] * g["r_0"] + ed[0])
    for i in range(1, max_v + 1):
        rels.append(g[f"u_{i}"] * g[f"s_{i}"])
        rels.append(g[f"u_{i}"] * g[f"r_{i}"])

    alg = pa.quotient([r for r in rels if not r.is_zero])
    return alg, verts, arrows


def build_i1_i2_and_eq(field, q: int, lam_elem, extra_sink: bool = False):
    alg, verts, arrows = build_bq_admissible(field, q, lam_elem, extra_sink=extra_sink)
    projs = alg.indecomposable_projectives()
    v_idx = {v: i for i, v in enumerate(verts)}
    p_at = lambda b, i: projs[v_idx[f"b{b}_{i}"]]
    arr = lambda name: arrow_left_mult_hom(field, verts, arrows, projs, name)

    one = field.element(1)
    minus_one = field.element(-1)
    inv_lam = one / lam_elem

    # 1. i_1(N_q) = Q^{(1)} in degrees -q .. 0
    i1_terms = {-k: p_at(1, k) for k in range(q + 1)}
    i1_diffs = {-k: arr(f"a1_{k}") for k in range(1, q + 1)}

    # 2. i_2(N_q) = fib(Q^{(2)} --u--> Q^{(3)}) in degrees -q .. +1
    i2_specs: dict[int, list] = {}
    for d in range(-q, 2):
        sp = []
        if 0 <= 1 - d <= q:
            sp.append(("3", 1 - d, p_at(3, 1 - d)))
        if 0 <= -d <= q:
            sp.append(("2", -d, p_at(2, -d)))
        if sp:
            i2_specs[d] = sp
    i2_terms = {d: qpa.MatrixModule.direct_sum([s[2] for s in sp]) for d, sp in i2_specs.items()}
    i2_diffs = {}
    for d in range(min(i2_terms), max(i2_terms)):
        src_sp, dst_sp = i2_specs[d], i2_specs[d + 1]
        s_pos = {(s[0], s[1]): idx for idx, s in enumerate(src_sp)}
        d_pos = {(s[0], s[1]): idx for idx, s in enumerate(dst_sp)}
        blks = {}
        for (tag, k, _) in src_sp:
            cin = s_pos[(tag, k)]
            if tag == "3" and k >= 1:
                blks[(d_pos[("3", k - 1)], cin)] = arr(f"a3_{k}").scale(minus_one)
            elif tag == "2":
                if k >= 1:
                    blks[(d_pos[("2", k - 1)], cin)] = arr(f"a2_{k}")
                blks[(d_pos[("3", k)], cin)] = arr(f"u_{k}")
        i2_diffs[d] = block_map(i2_terms[d], i2_terms[d + 1], blks)

    # 3. E_q = cone(i_1(N_q) --alpha--> i_2(N_q)) in degrees -(q+1) .. +1
    eq_specs: dict[int, list] = {}
    for d in range(-(q + 1), 2):
        sp = []
        if 0 <= 1 - d <= q:
            sp.append(("3", 1 - d, p_at(3, 1 - d)))
        if 0 <= -d <= q:
            sp.append(("2", -d, p_at(2, -d)))
        if 0 <= -1 - d <= q:
            sp.append(("1", -1 - d, p_at(1, -1 - d)))
        if sp:
            eq_specs[d] = sp
    eq_terms = {d: qpa.MatrixModule.direct_sum([s[2] for s in sp]) for d, sp in eq_specs.items()}
    eq_diffs = {}
    for d in range(min(eq_terms), max(eq_terms)):
        src_sp, dst_sp = eq_specs[d], eq_specs[d + 1]
        s_pos = {(s[0], s[1]): idx for idx, s in enumerate(src_sp)}
        d_pos = {(s[0], s[1]): idx for idx, s in enumerate(dst_sp)}
        blks = {}
        for (tag, k, _) in src_sp:
            cin = s_pos[(tag, k)]
            if tag == "3" and k >= 1:
                blks[(d_pos[("3", k - 1)], cin)] = arr(f"a3_{k}").scale(minus_one)
            elif tag == "2":
                if k >= 1:
                    blks[(d_pos[("2", k - 1)], cin)] = arr(f"a2_{k}")
                blks[(d_pos[("3", k)], cin)] = arr(f"u_{k}")
            elif tag == "1":
                if k >= 1:
                    blks[(d_pos[("1", k - 1)], cin)] = arr(f"a1_{k}").scale(minus_one)
                alpha_k = arr("s_0").add(arr("r_0")) if k == 0 else arr(f"s_{k}").scale(inv_lam).add(arr(f"r_{k}"))
                blks[(d_pos[("2", k)], cin)] = alpha_k
        eq_diffs[d] = block_map(eq_terms[d], eq_terms[d + 1], blks)

    return alg, (i1_terms, i1_diffs), (i2_terms, i2_diffs), (eq_terms, eq_diffs), p_at, arr


def build_gf2_wedge_reflection(q: int):
    """Build B_q^{(GF(2))} over GF(2) where 0 -> 1 has two parallel arrows a_1, b_1 twisted by
    Sigma = [[0, 1], [1, 1]] in GL_2(GF(2)) (order 3, det(I - Sigma) = 1 in GF(2))."""
    field = qpa.Field.prime(2)
    verts = [f"b{b}_{i}" for b in (1, 2, 3) for i in range(q + 1)]
    arrows = []
    for b in (1, 2, 3):
        arrows.append((f"b{b}_0", f"b{b}_1", f"a{b}_1"))
        arrows.append((f"b{b}_0", f"b{b}_1", f"apr{b}_1"))
        for i in range(2, q + 1):
            arrows.append((f"b{b}_{i-1}", f"b{b}_{i}", f"a{b}_{i}"))
        arrows.append((f"b{b}_0", f"b{b}_{q}", f"c{b}"))
    for i in range(q + 1):
        arrows.append((f"b3_{i}", f"b2_{i}", f"u_{i}"))
        arrows.append((f"b2_{i}", f"b1_{i}", f"s_{i}"))
        arrows.append((f"b2_{i}", f"b1_{i}", f"r_{i}"))
    arrows.append((f"b3_1", f"b1_0", "ad_1"))
    arrows.append((f"b3_1", f"b1_0", "aprd_1"))
    for i in range(2, q + 1):
        arrows.append((f"b3_{i}", f"b1_{i-1}", f"ad_{i}"))
    arrows.append((f"b3_{q}", f"b1_0", "cd"))

    pa = qpa.PathAlgebra(field, qpa.Quiver(verts, arrows))
    g = {name: pa.generator(name) for _, _, name in arrows}
    ed = {0: g["a3_1"] * g["ad_1"], 1: g["ad_1"] * g["a1_1"]}
    for i in range(2, q + 1):
        ed[i] = g[f"ad_{i}"] * g[f"a1_{i}"]

    rels = []
    for b in (1, 2, 3):
        if q >= 2:
            rels.append(g[f"a{b}_1"] * g[f"a{b}_2"])
            rels.append(g[f"apr{b}_1"] * g[f"a{b}_2"])
        for i in range(2, q):
            rels.append(g[f"a{b}_{i}"] * g[f"a{b}_{i+1}"])

    rels.append(g["a3_1"] * g["u_1"] - g["u_0"] * g["a2_1"])
    rels.append(g["apr3_1"] * g["u_1"] - g["u_0"] * g["apr2_1"])
    for i in range(2, q + 1):
        rels.append(g[f"a3_{i}"] * g[f"u_{i}"] - g[f"u_{i-1}"] * g[f"a2_{i}"])
    rels.append(g["c3"] * g[f"u_{q}"] - g["u_0"] * g["c2"])

    # r is identity; s twists (a_1, apr_1) by Sigma: a2_1 * s_1 = s_0 * apr1_1, apr2_1 * s_1 = s_0 * (a1_1 + apr1_1)
    rels.append(g["a2_1"] * g["r_1"] - g["r_0"] * g["a1_1"])
    rels.append(g["apr2_1"] * g["r_1"] - g["r_0"] * g["apr1_1"])
    rels.append(g["a2_1"] * g["s_1"] - g["s_0"] * g["apr1_1"])
    rels.append(g["apr2_1"] * g["s_1"] - g["s_0"] * g["a1_1"] - g["s_0"] * g["apr1_1"])
    for i in range(2, q + 1):
        rels.append(g[f"a2_{i}"] * g[f"r_{i}"] - g[f"r_{i-1}"] * g[f"a1_{i}"])
        rels.append(g[f"a2_{i}"] * g[f"s_{i}"] - g[f"s_{i-1}"] * g[f"a1_{i}"])
    rels.append(g["c2"] * g[f"r_{q}"] - g["r_0"] * g["c1"])
    rels.append(g["c2"] * g[f"s_{q}"] - g["s_0"] * g["c1"])

    rels.append(g["apr3_1"] * g["aprd_1"] - ed[0])
    rels.append(g["aprd_1"] * g["apr1_1"] - ed[1])
    rels.append(g["a3_1"] * g["aprd_1"])
    rels.append(g["apr3_1"] * g["ad_1"])
    rels.append(g["ad_1"] * g["apr1_1"])
    rels.append(g["aprd_1"] * g["a1_1"])
    for i in range(2, q + 1):
        rels.append(g[f"a3_{i}"] * g[f"ad_{i}"] - ed[i - 1])
    rels.append(g["c3"] * g["cd"] - ed[0])
    rels.append(g["cd"] * g["c1"] - ed[q])

    rels.append(ed[0] * g["a1_1"])
    rels.append(ed[0] * g["apr1_1"])
    rels.append(g["a3_1"] * ed[1])
    rels.append(g["apr3_1"] * ed[1])
    for i in range(2, q + 1):
        rels.append(ed[i - 1] * g[f"a1_{i}"])
        rels.append(g[f"a3_{i}"] * ed[i])
    rels.append(ed[0] * g["c1"])
    rels.append(g["c3"] * ed[q])
    rels.append(g["ad_1"] * g["c1"])
    rels.append(g["aprd_1"] * g["c1"])
    rels.append(g["cd"] * g["a1_1"])
    rels.append(g["cd"] * g["apr1_1"])
    if q == 1:
        rels.append(g["c3"] * g["ad_1"])
        rels.append(g["c3"] * g["aprd_1"])
        rels.append(g["a3_1"] * g["cd"])
        rels.append(g["apr3_1"] * g["cd"])
    else:
        rels.append(g["c3"] * g[f"ad_{q}"])
        rels.append(g[f"a3_{q}"] * g["cd"])

    rels.append(g["u_0"] * g["s_0"] - ed[0])
    rels.append(g["u_0"] * g["r_0"] + ed[0])
    for i in range(1, q + 1):
        rels.append(g[f"u_{i}"] * g[f"s_{i}"])
        rels.append(g[f"u_{i}"] * g[f"r_{i}"])

    alg = pa.quotient([r for r in rels if not r.is_zero])
    projs = alg.indecomposable_projectives()
    v_idx = {v: i for i, v in enumerate(verts)}
    p_at = lambda b, i: projs[v_idx[f"b{b}_{i}"]]
    arr = lambda name: arrow_left_mult_hom(field, verts, arrows, projs, name)

    # Projective resolution of N_q over C_q^{(2)}:
    # deg 0: P_0; deg -1: P_1 + P_1 via (a_1, apr_1); deg -k (k>=2): P_k + P_k via diag(a_k, a_k)!
    # Under s, Sigma^{-1} = [[1, 1], [1, 0]]:
    # Check: a2_1 * s_1 = s_0 * apr1_1, apr2_1 * s_1 = s_0 * (a1_1 + apr1_1).
    # So (a2_1 + apr2_1) * s_1 = s_0 * a1_1, and a2_1 * s_1 = s_0 * apr1_1!
    p_double_cache = {}
    for b_id in (1, 2, 3):
        p_double_cache[(b_id, 0)] = qpa.MatrixModule.direct_sum([p_at(b_id, 0)])
        for k_id in range(1, q + 1):
            p_double_cache[(b_id, k_id)] = qpa.MatrixModule.direct_sum([p_at(b_id, k_id), p_at(b_id, k_id)])
    p_double = lambda b, k: p_double_cache[(b, k)]

    def d_block(b: int, k: int):
        if k == 1:
            return block_map(p_double(b, 1), p_double(b, 0), {(0, 0): arr(f"a{b}_1"), (0, 1): arr(f"apr{b}_1")})
        ak = arr(f"a{b}_{k}")
        return block_map(p_double(b, k), p_double(b, k - 1), {(0, 0): ak, (1, 1): ak})

    def u_block(k: int):
        uk = arr(f"u_{k}")
        if k == 0:
            return uk
        return block_map(p_double(2, k), p_double(3, k), {(0, 0): uk, (1, 1): uk})

    def alpha_block(k: int):
        if k == 0:
            return arr("s_0").add(arr("r_0"))
        sk, rk = arr(f"s_{k}"), arr(f"r_{k}")
        # On 2-summand block (col 0 = a_1-branch, col 1 = apr_1-branch):
        # r acts as I_2; s^{-1} acts as [[1, 1], [1, 0]]:
        # col 0 -> row 0 (sk + rk) + row 1 (sk); col 1 -> row 0 (sk) + row 1 (rk)!
        # Check at k=1:
        # d_2 o alpha_1 on col 0: a2_1*(sk+rk) + apr2_1*sk = s_0*apr1_1 + r_0*a1_1 + s_0*(a1_1+apr1_1) = (s_0+r_0)*a1_1!
        # d_2 o alpha_1 on col 1: a2_1*sk + apr2_1*rk = s_0*apr1_1 + r_0*apr1_1 = (s_0+r_0)*apr1_1! Exact!
        return block_map(
            p_double(1, k),
            p_double(2, k),
            {(0, 0): sk.add(rk), (1, 0): sk, (0, 1): sk, (1, 1): rk},
        )

    eq_specs = {}
    for d in range(-(q + 1), 2):
        sp = []
        if 0 <= 1 - d <= q:
            sp.append(("3", 1 - d, p_double(3, 1 - d)))
        if 0 <= -d <= q:
            sp.append(("2", -d, p_double(2, -d)))
        if 0 <= -1 - d <= q:
            sp.append(("1", -1 - d, p_double(1, -1 - d)))
        if sp:
            eq_specs[d] = sp
    eq_terms = {d: qpa.MatrixModule.direct_sum([s[2] for s in sp]) for d, sp in eq_specs.items()}
    eq_diffs = {}
    for d in range(min(eq_terms), max(eq_terms)):
        src_sp, dst_sp = eq_specs[d], eq_specs[d + 1]
        s_pos = {(s[0], s[1]): idx for idx, s in enumerate(src_sp)}
        d_pos = {(s[0], s[1]): idx for idx, s in enumerate(dst_sp)}
        blks = {}
        for (tag, k, _) in src_sp:
            cin = s_pos[(tag, k)]
            if tag == "3" and k >= 1:
                blks[(d_pos[("3", k - 1)], cin)] = d_block(3, k)
            elif tag == "2":
                if k >= 1:
                    blks[(d_pos[("2", k - 1)], cin)] = d_block(2, k)
                blks[(d_pos[("3", k)], cin)] = u_block(k)
            elif tag == "1":
                if k >= 1:
                    blks[(d_pos[("1", k - 1)], cin)] = d_block(1, k)
                blks[(d_pos[("2", k)], cin)] = alpha_block(k)
        eq_diffs[d] = block_map(eq_terms[d], eq_terms[d + 1], blks)

    coh = hom_complex_cohomology_qpa(field, eq_terms, eq_diffs, eq_terms, eq_diffs, range(-3, 4))
    return int(alg.dimension()), coh


def check_circle_nogo_variants_q1(field):
    """Test multi-summand and non-cone circle complexes inside <i_1(N_1), i_2(N_1)> subset K^b(proj B_1)."""
    alg, (i1_t, i1_d), (i2_t, i2_d), (eq_t, eq_d), p_at, arr = build_i1_i2_and_eq(
        field, 1, field.element(-1)
    )
    out = {}

    def record(name: str, terms, diffs):
        coh = hom_complex_cohomology_qpa(field, terms, diffs, terms, diffs, range(-3, 5))
        chi_ge1 = sum(((-1) ** (int(d) - 1)) * c for d, c in coh.items() if int(d) >= 1)
        has_pos = any(int(d) >= 1 and c > 0 for d, c in coh.items())
        out[name] = {"rhom_self": coh, "chi_ge_1": chi_ge1, "has_positive_ext": has_pos}

    # Variant A: standard 2-restriction cone E_1
    record("standard_cone_E1", eq_t, eq_d)

    # Variant B: Jordan-length-2 self-extension J_2 on Block 1 (4-dimensional Kronecker module
    # k^2 --(I, J_nilp)--> k^2) glued to i_2(N_1)!
    # Resolution of J_2 on Block 1: P(1,1)^2 --[[a1_1, c1], [0, a1_1]]--> P(1,0)^2!
    # Map J_2 -> i_2(N_1) via projection to second factor followed by alpha!
    minus_one = field.element(-1)
    t_b = {
        -2: qpa.MatrixModule.direct_sum([p_at(1, 1), p_at(1, 1)]),
        -1: qpa.MatrixModule.direct_sum([p_at(2, 1), p_at(1, 0), p_at(1, 0)]),
        0: qpa.MatrixModule.direct_sum([p_at(3, 1), p_at(2, 0)]),
        1: p_at(3, 0),
    }
    d_b = {
        -2: block_map(
            t_b[-2],
            t_b[-1],
            {
                (1, 0): arr("a1_1").scale(minus_one),
                (2, 0): arr("c1").scale(minus_one),
                (2, 1): arr("a1_1").scale(minus_one),
                (0, 0): arr("s_1").scale(minus_one).add(arr("r_1")),
            },
        ),
        -1: block_map(
            t_b[-1],
            t_b[0],
            {
                (0, 0): arr("u_1"),
                (1, 0): arr("a2_1"),
                (1, 1): arr("s_0").add(arr("r_0")),
            },
        ),
        0: block_map(t_b[0], t_b[1], {(0, 0): arr("a3_1").scale(minus_one), (0, 1): arr("u_0")}),
    }
    record("jordan2_cone_on_B1", t_b, d_b)

    # Variant C: Shifted degree-1 extension cone(i_1(N_1)[-1] --Ext^1(Mix)--> i_2(N_1))
    # Using s_1 : P(1, 1) (at deg 0 of i_1(N_1)[-1]) -> P(2, 0) (at deg 0 of i_2(N_1))?
    # Better: chain map i_1(N_1)[-1] (in degs 0, 1) -> i_2(N_1) (in degs -1, 0, 1) via
    # P(1, 0) (deg 1 of i_1[-1]) -> P(3, 0) (deg 1 of i_2) is zero, and P(1, 0) (deg 0 of cone = deg 1 of i_1[-1][1]):
    # Namely cone of beta in H^1(Mix): P(1, 0) (at deg 0) -> P(2, 0) via s_0 - r_0, hitting u_0*(s_0-r_0) = 2*ed_0 != 0,
    # OR beta_top : i_1(N_1)[-1] -> i_2(N_1) represented at deg 0 by P(1, 1) -> P(2, 1) (s_1 + r_1) and P(1, 0) -> 0?
    # Check: d_{i2} o (s_1 + r_1) = (u_1*(s_1+r_1), a2_1*(s_1+r_1)) = (0, (-s_0 + r_0)*a1_1), whereas on i_1[-1] P(1,1)->P(1,0) is a1_1,
    # so mapping P(1, 0) -> P(2, 0) by (-s_0 + r_0) has u_0*(-s_0 + r_0) = -2 ed_0 = -2 a3_1 * ad_1, killed by homotopy P(1, 0) -> P(3, 1)? No, ad_1 : b3_1 -> b1_0 goes P(1,0) -> P(3,1)!!
    # Check that!! ad_1 : b3_1 -> b1_0 induces arr("ad_1") : P(1, 0) -> P(3, 1), and -a3_1 o ad_1 = -ed_0!!
    # So h = -2 * arr("ad_1") : P(1, 0) -> P(3, 1) satisfies (-a3_1) o (-2 ad_1) + u_0 o (-s_0 + r_0) = 2 ed_0 - 2 ed_0 = 0!!
    # That is an EXPLICIT NON-TRIVIAL EXT^1 CONE in K^b(proj B_1)!
    two = field.element(2)
    t_c = {
        -1: qpa.MatrixModule.direct_sum([p_at(2, 1), p_at(1, 1)]),
        0: qpa.MatrixModule.direct_sum([p_at(3, 1), p_at(2, 0), p_at(1, 0)]),
        1: p_at(3, 0),
    }
    d_c = {
        -1: block_map(
            t_c[-1],
            t_c[0],
            {
                (0, 0): arr("u_1"),
                (1, 0): arr("a2_1"),
                (2, 1): arr("a1_1").scale(minus_one),
                (0, 1): arr("a1_1").compose(arr("ad_1")).scale(two),  # wait: k=1 -> P(2,1) at deg -1? No, i_1[-1][1] = i_1[0]!
            },
        ),
    }
    # Wait: i_1[-1] is in degrees 0, +1 (P(1,1) in deg 0, P(1,0) in deg +1), so cone(i_1[-1] -> i_2)
    # has i_1[-1][1] = i_1 in degrees -1, 0! Let's check d^2 = 0 for beta_ext1 : i_1[-1] -> i_2!
    # In i_1[-1] (P(1,1) at deg 0 --a1_1--> P(1,0) at deg +1), a chain map to i_2 (P(2,1) at -1, P(3,1)+P(2,0) at 0, P(3,0) at +1):
    # At deg 0: f_0 : P(1,1) -> P(3,1) + P(2,0). Take f_0 = (0, 0) or P(1,1) -> P(3,1)? Wait: Hom(P(1,1), P(2,0)) = e_{2,0} B e_{1,1} = {s_0*a1_1, r_0*a1_1}!
    # Even simpler: take f_0 : P(1,1) -> P(3,1) = 0, f_0 : P(1,1) -> P(2,0) = a1_1 o s_0, and f_1 : P(1,0) -> P(3,0) = ed_0!
    # Check d_{i2, 0} o f_0 = u_0 o (a1_1 o s_0) = a1_1 o (u_0 o s_0) = a1_1 o ed_0 = f_1 o a1_1!! YES!!
    t_c = {
        -1: qpa.MatrixModule.direct_sum([p_at(2, 1), p_at(1, 1)]),
        0: qpa.MatrixModule.direct_sum([p_at(3, 1), p_at(2, 0), p_at(1, 0)]),
        1: p_at(3, 0),
    }
    d_c = {
        -1: block_map(
            t_c[-1],
            t_c[0],
            {
                (0, 0): arr("u_1"),
                (1, 0): arr("a2_1"),
                (2, 1): arr("a1_1").scale(minus_one),
                (1, 1): arr("a1_1").compose(arr("s_0")),
            },
        ),
        0: block_map(
            t_c[0],
            t_c[1],
            {
                (0, 0): arr("a3_1").scale(minus_one),
                (0, 1): arr("u_0"),
                (0, 2): arr("s_0").compose(arr("u_0")),
            },
        ),
    }
    record("ext1_shifted_cone_on_B1", t_c, d_c)

    # Variant D: Mixed two-degree cone(i_1(N_1) + i_1(N_1)[-1] --(alpha, beta)--> i_2(N_1))
    t_d = {
        -2: p_at(1, 1),
        -1: qpa.MatrixModule.direct_sum([p_at(2, 1), p_at(1, 0), p_at(1, 1)]),
        0: qpa.MatrixModule.direct_sum([p_at(3, 1), p_at(2, 0), p_at(1, 0)]),
        1: p_at(3, 0),
    }
    d_d = {
        -2: block_map(
            t_d[-2],
            t_d[-1],
            {
                (1, 0): arr("a1_1").scale(minus_one),
                (0, 0): arr("s_1").scale(minus_one).add(arr("r_1")),
            },
        ),
        -1: block_map(
            t_d[-1],
            t_d[0],
            {
                (0, 0): arr("u_1"),
                (1, 0): arr("a2_1"),
                (1, 1): arr("s_0").add(arr("r_0")),
                (2, 2): arr("a1_1").scale(minus_one),
                (1, 2): arr("a1_1").compose(arr("s_0")),
            },
        ),
        0: block_map(
            t_d[0],
            t_d[1],
            {
                (0, 0): arr("a3_1").scale(minus_one),
                (0, 1): arr("u_0"),
                (0, 2): arr("s_0").compose(arr("u_0")),
            },
        ),
    }
    record("mixed_two_degree_cone_on_B1", t_d, d_d)

    return out


def main() -> None:
    fq = qpa.Field.rational()
    f3 = qpa.Field.prime(3)
    f4 = qpa.Field.extension(2, 2)
    f2 = qpa.Field.prime(2)

    results: dict[str, object] = {
        "family1_reflection_cones": {},
        "family2_mix_and_spherelike": {},
        "family3_gf2_wedge_reflection": {},
        "family4_circle_nogo_variants_B1": {},
    }

    # Family 1: B_q for q = 1..4 over Q, GF(3), GF(4)
    for fname, fld, lam in (
        ("Q", fq, fq.element(-1)),
        ("GF3", f3, f3.element(2)),
        ("GF4", f4, f4.primitive_element()),
    ):
        f_res = {}
        for q in (1, 2, 3, 4):
            alg, _, _, (eq_t, eq_d), _, _ = build_i1_i2_and_eq(fld, q, lam)
            coh = hom_complex_cohomology_qpa(fld, eq_t, eq_d, eq_t, eq_d, range(-3, 4))
            f_res[f"q{q}"] = {
                "algebra_dimension": int(alg.dimension()),
                "num_vertices": 3 * (q + 1),
                "rhom_Eq_Eq": coh,
            }
        results["family1_reflection_cones"][fname] = f_res

    # Family 2: Mix(N_q, N_q) splitting over Q for q = 1..4, plus properly spherelike C'_q (q = 1, 3) over Q and GF(2)
    for q in (1, 2, 3, 4):
        c_alg, nq = build_cq_and_spherelike(fq, q, extra_sink=False)
        reg_c = qpa.MatrixModule.direct_sum(c_alg.indecomposable_projectives())
        alg, (i1_t, i1_d), (i2_t, i2_d), _, _, _ = build_i1_i2_and_eq(fq, q, fq.element(-1))
        mix_coh = hom_complex_cohomology_qpa(fq, i1_t, i1_d, i2_t, i2_d, range(-4, 6))
        results["family2_mix_and_spherelike"][f"Cq_q{q}"] = {
            "dim_Cq": int(c_alg.dimension()),
            "ext_Nq_Nq": ext_dimensions(nq, nq, q + 1),
            "ext_Nq_Cq": ext_dimensions(nq, reg_c, q + 1),
            "mix_Nq_Nq": mix_coh,
        }

    for q in (1, 3):
        cp_alg, nqp = build_cq_and_spherelike(f2, q, extra_sink=True)
        projs_cp = cp_alg.indecomposable_projectives()
        p_sink = projs_cp[q + 1]
        # Verify N_q is properly q-spherelike over GF(2): RHom(P_{q+1}, N_q) = 0 while Ext^{q+1}(N_q, P_{q+1}) = 1!
        alg_p, (i1p_t, i1p_d), (i2p_t, i2p_d), (eqp_t, eqp_d), _, _ = build_i1_i2_and_eq(
            fq, q, fq.element(-1), extra_sink=True
        )
        results["family2_mix_and_spherelike"][f"properly_spherelike_Cprime_q{q}"] = {
            "dim_Cprime_GF2": int(cp_alg.dimension()),
            "ext_Nq_Nq_GF2": ext_dimensions(nqp, nqp, q + 1),
            "hom_Psink_Nq_GF2": p_sink.hom_dimension_to(nqp),
            "ext_Nq_Psink_GF2": ext_dimensions(nqp, p_sink, q + 1),
            "dim_Bprime_Q": int(alg_p.dimension()),
            "mix_Nq_Nq_Bprime_Q": hom_complex_cohomology_qpa(fq, i1p_t, i1p_d, i2p_t, i2p_d, range(-4, 6)),
            "rhom_Eq_Eq_Bprime_Q": hom_complex_cohomology_qpa(fq, eqp_t, eqp_d, eqp_t, eqp_d, range(-3, 4)),
        }

    # Family 3: Prime-field GF(2) reflection on S^q v S^q for q = 1, 2, 3
    for q in (1, 2, 3):
        dim_b, coh_b = build_gf2_wedge_reflection(q)
        results["family3_gf2_wedge_reflection"][f"q{q}"] = {
            "algebra_dimension": dim_b,
            "rhom_Eq_Eq_GF2": coh_b,
        }

    # Family 4: Circle no-go variants on B_1 (q = 1) over Q
    results["family4_circle_nogo_variants_B1"] = check_circle_nogo_variants_q1(fq)

    # Assertions against theoretical predictions
    expected_eq = {
        "q1": {"0": 1, "1": 1},
        "q2": {"0": 2},
        "q3": {"-1": 1, "0": 1},
        "q4": {"-2": 1, "0": 1},
    }
    expected_mix = {
        "Cq_q1": {"0": 2, "1": 2},
        "Cq_q2": {"-1": 1, "0": 1, "2": 2},
        "Cq_q3": {"-2": 1, "0": 1, "3": 2},
        "Cq_q4": {"-3": 1, "0": 1, "4": 2},
    }
    expected_gf2 = {
        "q1": {"0": 1, "1": 2},
        "q2": {"0": 3},
        "q3": {"-1": 2, "0": 1},
    }

    mismatches = []
    for fname in ("Q", "GF3", "GF4"):
        for q_key, exp_coh in expected_eq.items():
            got = results["family1_reflection_cones"][fname][q_key]["rhom_Eq_Eq"]
            if got != exp_coh:
                mismatches.append({"family": f"family1_{fname}_{q_key}", "expected": exp_coh, "computed": got})

    for c_key, exp_m in expected_mix.items():
        got = results["family2_mix_and_spherelike"][c_key]["mix_Nq_Nq"]
        if got != exp_m:
            mismatches.append({"family": f"family2_{c_key}", "expected": exp_m, "computed": got})

    for q in (1, 3):
        ps_entry = results["family2_mix_and_spherelike"][f"properly_spherelike_Cprime_q{q}"]
        exp_ext_nq = [1] + [0] * (q - 1) + [1, 0]
        if (
            ps_entry["ext_Nq_Nq_GF2"] != exp_ext_nq
            or ps_entry["hom_Psink_Nq_GF2"] != 0
            or ps_entry["ext_Nq_Psink_GF2"][q + 1] != 1
        ):
            mismatches.append({"family": f"properly_spherelike_q{q}_asymmetry", "computed": ps_entry})
        if ps_entry["mix_Nq_Nq_Bprime_Q"] != expected_mix[f"Cq_q{q}"]:
            mismatches.append({"family": f"properly_spherelike_q{q}_mix", "computed": ps_entry["mix_Nq_Nq_Bprime_Q"]})
        if ps_entry["rhom_Eq_Eq_Bprime_Q"] != expected_eq[f"q{q}"]:
            mismatches.append({"family": f"properly_spherelike_q{q}_eq", "computed": ps_entry["rhom_Eq_Eq_Bprime_Q"]})

    for q_key, exp_g2 in expected_gf2.items():
        got = results["family3_gf2_wedge_reflection"][q_key]["rhom_Eq_Eq_GF2"]
        if got != exp_g2:
            mismatches.append({"family": f"family3_GF2_{q_key}", "expected": exp_g2, "computed": got})

    for v_name, v_data in results["family4_circle_nogo_variants_B1"].items():
        if v_data["chi_ge_1"] < 1 or not v_data["has_positive_ext"]:
            mismatches.append({"family": f"family4_{v_name}", "computed": v_data})

    payload = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "qpa_rust_version": importlib.metadata.version("qpa-rust"),
        "python": sys.version.split()[0],
        "platform": platform.platform(),
        "fields": ["Q", "GF(2)", "GF(3)", "GF(4)"],
        "results": results,
        "mismatches": mismatches,
        "all_predictions_confirmed": not mismatches,
    }
    out_path = (
        Path(__file__).resolve().parents[2]
        / "data"
        / "auslander-reiten-counterexample"
        / "degree-reflection-q05.json"
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(payload, indent=2) + "\n"
    out_path.write_text(text, encoding="utf-8")
    print(text)
    print("sha256", hashlib.sha256(text.encode("utf-8")).hexdigest(), len(text))
    if mismatches:
        raise SystemExit(f"prediction mismatch: {mismatches}")


if __name__ == "__main__":
    main()
