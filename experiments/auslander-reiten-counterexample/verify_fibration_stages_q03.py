"""Exact QPA verification suite for ARC-Q03 (and interface with ARC-Q09).

Verifies four finite test families across Q, F_2, F_3, F_5, F_7, and F_13 using
the pinned `qpa-rust` Python binding (`import qpa`):

  Family 1 (Theorem 1 — Change-of-rings transgression & 64-dim one-vertex
    ordinary realization L_eta of twisted degree-3 stages):
    (a) One-way triangular invariance RHom_L(X, X) =~ RHom_A(X, X) on the 8-dim
        lower-triangular extension L = [[A, 0], [M, k]] ->> A of the 5-dim S^2
        algebra A = k(0 -a-> 1 -b-> 0)/(a*b) across Q, F_2, and F_3.
    (b) 64-dimensional one-vertex ordinary realization L_eta (dim = (7 + 1)^2)
        of the twisted degree-3 stage Gamma_eta = A (+) A_sigma[1] on the 7-dim
        gldim-3 oriented 3-cycle S^3 algebra A = k(0->1->2->0)/(a*b, b*c) with
        sigma(c) = nu * c over F_5 (nu in {1, 2}) and F_7 (nu in {1, 2, 3}):
        verifies exact twisted q-integer periodicity (degree-6 return at F_7,
        nu = 2 where ord_7(2) = 3 vs vanishing through degree 6 when ord >= 4),
        exact 2-term projective resolution of D_k(q L_eta)
        (Ext^{0..4}(S_omega, q L_eta) = [0, 6, 0, 0, 0], 6 = dim A - 1, and
        Ext^{>0}(S_i, q L_eta) = 0 on all inflated A-simples), and bounded
        shifted regular dual Ext^{0..6}_{L_eta}(S_0, L_eta) = [8, 0, 1, 0, 0, 0, 0].

  Family 2 (Theorem 2 — Characteristic-free twisted join 2-cocycle for S^2 and
    134-dim simultaneous mixed-dimension S^2 v S^3 twisted stage):
    (a) Explicit 26-dim 8-vertex join T = K_2 * (k x k) (S^1 * S^0 = S^2, X of
        dim 8) and its 52-dim swap-twisted square-zero stage L = T |x_eta T_sigma
        with characteristic-free projection beta = e_+ (giving sigma(c_2) = -c_2
        in every characteristic) across Q, F_2, F_3, and F_5:
        Ext^{0..6}_T(X, X) = [1, 0, 1, 0, 0, 0, 0], whereas Ext^{0..6}_L(X, X)
        contracts to [1, 0, 0, 0, 0, 0, 0] over Q (r = inf) and equals
        k[u^p] (x) Lambda(c u^{p-1}) at r = p over F_2 ([1, 0, 1, 1, 1, 1, 1]),
        F_3 ([1, 0, 0, 1, 1, 0, 1]), and F_5 ([1, 0, 0, 0, 0, 1, 1]).
    (b) 134-dimensional one-vertex simultaneous mixed-dimension stage
        L(S^2 v S^3; nu) on the 13-dim S^2 v S^3 bouquet algebra (compressed via
        the 10-dim projective faithful module F = A e_1 (+) A e_2 (+) A e_3)
        over F_13 at nu = 1 (central) and nu = 2 (ord_13(+-2) = 12):
        verifies the central super-PBW Fibonacci survivor sequence
        Ext^{0..7}_L(S_0, S_0) = [1, 0, 1, 2, 3, 5, 8, 13] at nu = 1 against
        complete contraction [1, 0, 0, 0, 0, 0, 0, 0] at nu = 2, plus exact
        super-word operator corank checks against the closed-form super-PBW
        series for (2, 3) and (2, 3, 4).

  Family 3 (Theorem 3 — Standalone loop-space realizations Omega(CP^2),
    Omega(S^4), and Omega(S^3 v S^3) regular-dual dichotomy):
    (a) 32-dim tensor product A_Omega = K_2 (x)_k (k C_4 / J^2) with 2-dim
        non-simple mark X_Omega = Z (x) S_0 across Q, F_2, and F_3: realizes
        Ext^{0..8}(X_Omega, X_Omega) = [1, 1, 0, 0, 1, 1, 0, 0, 1]
        (= Lambda(u_1) (x) k[v_4] = H*(Omega CP^2), impossible for any simple
        module by the quotient-to-free-algebra Ext^{1,2} obstruction) with
        bounded regular dual Ext^{0..5}(X_Omega, A_Omega) = [0, 2, 0, 0, 0, 0].
    (b) Self-injective 6-dim B(4) = k C_3 / J^2 (Omega S^4:
        Ext^{0..6}(S_0, S_0) = [1, 0, 0, 1, 0, 0, 1], Ext^{>0}(S_0, B(4)) = 0)
        versus 7-dim 3-vertex radical-square-zero bouquet B(3, 3)
        (Omega(S^3 v S^3): Ext^{0..6}(S_0, S_0) = [1, 0, 2, 0, 4, 0, 8],
        exponential regular-dual growth Ext^{0..6}(S_0, B(3, 3)) =
        [2, 1, 2, 2, 4, 4, 8]) across Q, F_2, and F_3.

  Family 4 (Theorem 4 — Rank-one q = 0 contraction over F_2 with dual blowup,
    module-local End_k(S) Koszul reciprocity, and Claim 69 swap-twisted HH^2_tau):
    (a) 7-dim rank-one q = 0 stage Gamma_7 = k(0 -a-> 1 -b-> 0)/(a*b*a)
        (N = S_0 (x)_k e_0 A on 5-dim A = k(a, b)/(b*a)) across Q, F_2, and F_3:
        contracts Ext^{0..6}_{Gamma_7}(S_0, S_0) = [1, 0, 0, 0, 0, 0, 0] even
        over F_2 with pdim(S_0) = inf, while regular dual blows up in every
        degree j >= 2: Ext^{0..6}_{Gamma_7}(S_0, Gamma_7) = [2, 0, 1, 1, 1, 1, 1].
    (b) Module-local End_k(S_0) stage contrast on k[c_2]: on self-injective
        4-dim B_4 = k C_2 / J^2 (where Hom_{B_4}(S_0, B_4) != 0),
        B_4 |x_{c_2} End_k(S_0) = k(a, b)/(b*a) (dim 5, gldim 2) makes S_0
        perfect; on the 10-dim Claim 69 seed A_1 = Gamma_{-1} over Q, QPA
        certifies U_1 = S_1 self-orthogonal with Ext*(S_1, A_1) = [0, 0, 1, 0...]
        and M_1 = Omega^3(S_1) (dim [1, 2]), and exact bimodule cohomology
        confirms HH^{0,1,2}(A_1 (x) A_1, (A_1 (x) A_1)_tau) = (2, 1, 1) with
        identically zero evaluation on M_1 (x) M_1 in Ext^2(M_1 (x) M_1, M_1 (x) M_1).
"""

from __future__ import annotations

from datetime import datetime, timezone
from fractions import Fraction
import hashlib
import importlib.metadata
from itertools import permutations
import json
from pathlib import Path
import platform
import sys
import time

import qpa
import sympy as sp


ALL_FIELDS: list[tuple[str, qpa.Field]] = [
    ("Q", qpa.Field.rational()),
    ("F2", qpa.Field.prime(2)),
    ("F3", qpa.Field.prime(3)),
]


def _qa_dim(qa: qpa.QuotientAlgebra) -> int:
    return int(qa.dimension())


def _ext_vec(m1: qpa.MatrixModule, m2: qpa.MatrixModule, max_deg: int = 6) -> list[int]:
    dims = [m1.hom_dimension_to(m2)]
    cur = m1
    for deg in range(1, max_deg + 1):
        if deg > 1:
            cur = cur.first_syzygy()
        dims.append(cur.ext1_dimension(m2))
    return dims


def _reg_ext_vec(m: qpa.MatrixModule, projs: list[qpa.MatrixModule], max_deg: int = 6) -> list[int]:
    totals = [sum(m.hom_dimension_to(p) for p in projs)]
    cur = m
    for deg in range(1, max_deg + 1):
        if deg > 1:
            cur = cur.first_syzygy()
        totals.append(sum(cur.ext1_dimension(p) for p in projs))
    return totals


def _kron(field: qpa.Field, mat_a: list[list[int]], mat_b: list[list[int]]) -> list[list[qpa.Scalar]]:
    ra, ca = len(mat_a), len(mat_a[0])
    rb, cb = len(mat_b), len(mat_b[0])
    out: list[list[qpa.Scalar]] = []
    for i in range(ra):
        for k in range(rb):
            row: list[qpa.Scalar] = []
            for j in range(ca):
                for m in range(cb):
                    row.append(field.element(mat_a[i][j] * mat_b[k][m]))
            out.append(row)
    return out


# ---------------------------------------------------------------------------
# Family 1: One-way triangular invariance and 64-dim one-vertex realization
# L_eta of twisted degree-3 stages.
# ---------------------------------------------------------------------------


def _build_64_dim_twisted_deg3_stage(field: qpa.Field, nu_val: int) -> tuple[qpa.StructureConstantsAlgebra, qpa.QuiverAlgebra]:
    src = [0, 1, 2, 0, 1, 2, 2]
    tgt = [0, 1, 2, 1, 2, 0, 1]
    z0 = field.element(0)
    one = field.element(1)
    nu = field.element(nu_val)
    sig_scale = [one, one, one, one, one, nu, nu]

    mult_a = [[{} for _ in range(7)] for _ in range(7)]
    for i in range(3):
        for j in range(7):
            if src[j] == i:
                mult_a[i][j][j] = one
            if tgt[j] == i:
                mult_a[j][i][j] = one
    mult_a[5][3][6] = one  # c * a = ca

    eta = {
        (3, 4, 5): {0: one},
        (6, 4, 5): {5: one},
        (3, 4, 6): {3: one},
        (6, 4, 6): {6: one},
    }
    beta: dict[tuple[int, int], dict[int, dict[int, qpa.Scalar]]] = {}
    for (x, y, z), d_out in eta.items():
        beta.setdefault((x, y), {})[z] = d_out

    wj_list = []
    for i in range(7):
        for j in range(1, 7):
            op = {j: {i: one}}
            if j in (1, 2):
                op[0] = {i: -one}
            wj_list.append(op)

    iota_cache = []
    for b_i in range(7):
        iop: dict[int, dict[int, qpa.Scalar]] = {}
        for z in range(7):
            d = {}
            for out_i, cz in mult_a[b_i][z].items():
                d[out_i] = sig_scale[z] * cz
            if d:
                iop[z] = d
        iota_cache.append(iop)

    def op_to_wj(op_dict: dict[int, dict[int, qpa.Scalar]]) -> dict[int, qpa.Scalar]:
        b_vec: dict[int, qpa.Scalar] = {}
        for e_idx in (0, 1, 2):
            for i, c_val in op_dict.get(e_idx, {}).items():
                b_vec[i] = b_vec.get(i, z0) + c_val
        rem = {z: dict(d) for z, d in op_dict.items()}
        for b_i, cb in b_vec.items():
            if cb == z0:
                continue
            for z, d in iota_cache[b_i].items():
                dz = rem.setdefault(z, {})
                for out_i, cz in d.items():
                    dz[out_i] = dz.get(out_i, z0) - cb * cz
        coords = {}
        for j in range(1, 7):
            for i, val in rem.get(j, {}).items():
                if val != z0:
                    coords[i * 6 + (j - 1)] = val
        return coords

    table = [[[z0] * 64 for _ in range(64)] for _ in range(64)]

    def add_e(i: int, j: int, k: int, val: qpa.Scalar) -> None:
        if val != z0:
            table[i][j][k] = table[i][j][k] + val

    for x in range(7):
        for y in range(7):
            for z, cz in mult_a[x][y].items():
                add_e(x, y, z, cz)
            if (x, y) in beta:
                neg_b = {z: {k: -v for k, v in d.items()} for z, d in beta[(x, y)].items()}
                for w_idx, cw in op_to_wj(neg_b).items():
                    add_e(x, y, 7 + w_idx, cw)

    for a_idx in range(7):
        for w_idx, op in enumerate(wj_list):
            lop: dict[int, dict[int, qpa.Scalar]] = {}
            for z, d in op.items():
                for out_i, c1 in d.items():
                    for r_i, c2 in mult_a[a_idx][out_i].items():
                        dz = lop.setdefault(z, {})
                        dz[r_i] = dz.get(r_i, z0) + c1 * c2
            for k_w, cw in op_to_wj(lop).items():
                add_e(a_idx, 7 + w_idx, 7 + k_w, cw)
            rop: dict[int, dict[int, qpa.Scalar]] = {}
            for z in range(7):
                for az, c1 in mult_a[a_idx][z].items():
                    for out_i, c2 in op.get(az, {}).items():
                        dz = rop.setdefault(z, {})
                        dz[out_i] = dz.get(out_i, z0) + c1 * c2
            for k_w, cw in op_to_wj(rop).items():
                add_e(7 + w_idx, a_idx, 7 + k_w, cw)

    for a_idx in range(7):
        for u_idx in range(7):
            for z, cz in mult_a[a_idx][u_idx].items():
                add_e(a_idx, 49 + u_idx, 49 + z, cz)
        add_e(49 + a_idx, 63, 49 + a_idx, one)

    for v_idx in range(7):
        add_e(63, 56 + v_idx, 56 + v_idx, one)
        for a_idx in range(7):
            for z in range(7):
                c_val = mult_a[a_idx][z].get(v_idx, z0)
                if c_val != z0:
                    add_e(56 + v_idx, a_idx, 56 + z, c_val)

    for u_idx in range(7):
        for v_idx in range(7):
            for k_w, cw in op_to_wj({v_idx: {u_idx: one}}).items():
                add_e(49 + u_idx, 56 + v_idx, 7 + k_w, cw)

    add_e(63, 63, 63, one)
    sca = qpa.StructureConstantsAlgebra(field, table)
    return sca, sca.as_quiver_algebra().algebra


def run_family1() -> dict:
    one_way: dict[str, dict] = {}
    for fname, field in ALL_FIELDS:
        q_a = qpa.Quiver(["0", "1"], [("0", "1", "a"), ("1", "0", "b")])
        pa_a = qpa.PathAlgebra(field, q_a)
        qa_a = pa_a.quotient([pa_a.generator("a") * pa_a.generator("b")])
        alg_a = qa_a.as_quiver_algebra()
        assert _qa_dim(qa_a) == 5
        s0_a = alg_a.simple_modules()[0]

        q_l = qpa.Quiver(["0", "1", "2"], [("0", "1", "a"), ("1", "0", "b"), ("0", "2", "m")])
        pa_l = qpa.PathAlgebra(field, q_l)
        qa_l = pa_l.quotient([pa_l.generator("a") * pa_l.generator("b")])
        alg_l = qa_l.as_quiver_algebra()
        assert _qa_dim(qa_l) == 8
        s0_l = alg_l.simple_modules()[0]

        ev_a = _ext_vec(s0_a, s0_a, 5)
        ev_l = _ext_vec(s0_l, s0_l, 5)
        assert ev_a == [1, 0, 1, 0, 0, 0]
        assert ev_l == ev_a
        one_way[fname] = {"dim_A": 5, "dim_L": 8, "ext_S0_A": ev_a, "ext_S0_L": ev_l}

    deg3_cases: list[dict] = []
    for fname, p_val, nu_list in [("F5", 5, [1, 2]), ("F7", 7, [1, 2, 3])]:
        fld = qpa.Field.prime(p_val)
        for nu_v in nu_list:
            sca, alg_l = _build_64_dim_twisted_deg3_stage(fld, nu_v)
            assert sca.dimension == 64
            simples = alg_l.simple_modules()
            projs = alg_l.indecomposable_projectives()
            # Locate q L_eta (unique projective of total dimension 8) and S_omega (its simple top)
            q_idx = next(i for i, p in enumerate(projs) if sum(p.dimension_vector) == 8)
            p_omega = projs[q_idx]
            s_omega = simples[q_idx]
            # Locate S_0 (unique inflated simple with Ext^2(S, S) == 0)
            s0_idx = next(
                i for i, s in enumerate(simples)
                if i != q_idx and _ext_vec(s, s, 2)[2] == 0
            )
            s0_mod = simples[s0_idx]

            ev_s0 = _ext_vec(s0_mod, s0_mod, 6)
            reg_s0 = _reg_ext_vec(s0_mod, projs, 6)
            ext_somega_q = _ext_vec(s_omega, p_omega, 4)

            expected_s0 = [1, 0, 0, 0, 0, 0, 1] if (p_val == 7 and nu_v == 2) else [1, 0, 0, 0, 0, 0, 0]
            assert ev_s0 == expected_s0
            assert reg_s0 == [8, 0, 1, 0, 0, 0, 0]
            assert ext_somega_q == [0, 6, 0, 0, 0]  # 6 = dim A - 1 exact 2-term resolution
            for i, s_inf in enumerate(simples):
                if i != q_idx:
                    assert _ext_vec(s_inf, p_omega, 4)[1:] == [0, 0, 0, 0]

            deg3_cases.append(
                {
                    "field": fname,
                    "nu": nu_v,
                    "dim_L": 64,
                    "ext_S0_S0_0_to_6": ev_s0,
                    "ext_S0_L_0_to_6": reg_s0,
                    "ext_Somega_qL_0_to_4": ext_somega_q,
                }
            )

    return {"one_way_triangular_invariance": one_way, "twisted_degree3_64dim_stages": deg3_cases}


# ---------------------------------------------------------------------------
# Family 2: Characteristic-free 52-dim twisted join S^2 stage and 134-dim
# mixed-dimension S^2 v S^3 twisted stage + super-PBW corank checks.
# ---------------------------------------------------------------------------


def _super_word_corank(dims: tuple[int, ...], content: tuple[int, ...], q_val: Fraction) -> int:
    letters: list[int] = []
    for a_idx, mult_c in enumerate(content):
        letters.extend([a_idx] * mult_c)
    words = sorted(set(permutations(letters)))
    w_idx = {w: i for i, w in enumerate(words)}
    n_w = len(words)
    mat = sp.zeros(n_w, n_w)
    r = len(letters)
    parities = [(n_a - 1) % 2 for n_a in dims]
    for col, w in enumerate(words):
        for j in range(r):
            a_j = w[j]
            p_j = parities[a_j]
            pref_p = sum(parities[w[s]] for s in range(j))
            sgn = -1 if (p_j * pref_p) % 2 == 1 else 1
            moved = (a_j,) + w[:j] + w[j + 1 :]
            row = w_idx[moved]
            coeff = sp.Rational(q_val.numerator, q_val.denominator) ** j
            mat[row, col] += sgn * coeff
    return n_w - mat.rank()


def _build_s2_s3_134(field: qpa.Field, nu_val: int) -> tuple[qpa.StructureConstantsAlgebra, qpa.QuiverAlgebra]:
    z0 = field.element(0)
    one = field.element(1)
    nu = field.element(nu_val)

    src = [0, 1, 2, 3, 0, 0, 1, 1, 1, 2, 3, 3, 3]
    tgt = [0, 1, 2, 3, 1, 2, 0, 1, 2, 3, 0, 1, 2]
    sig = [one, one, one, one, one, one, nu, nu, nu, one, nu, nu, nu]
    da = 13
    mult_a = [[{} for _ in range(da)] for _ in range(da)]
    for v in range(4):
        for j in range(da):
            if src[j] == v:
                mult_a[v][j][j] = one
            if tgt[j] == v:
                mult_a[j][v][j] = one
    mult_a[6][4][7] = one
    mult_a[6][5][8] = one
    mult_a[10][4][11] = one
    mult_a[10][5][12] = one

    ends_a1 = [(4, 0), (7, 6), (11, 10)]
    starts_b1 = [(6, 0), (7, 4), (8, 5)]
    eta1 = {(p_i, q_i): dict(mult_a[pr][su]) for p_i, pr in ends_a1 for q_i, su in starts_b1}

    ends_a2 = [(5, 0), (8, 6), (12, 10)]
    starts_c2 = [(10, 0), (11, 4), (12, 5)]
    eta2 = {(p_i, 9, r_i): dict(mult_a[pr][su]) for p_i, pr in ends_a2 for r_i, su in starts_c2}

    f_idx = [i for i in range(da) if tgt[i] in (1, 2, 3)]
    f_pos = {a_i: pos for pos, a_i in enumerate(f_idx)}

    def iota_op(b_idx: int) -> dict[int, dict[int, qpa.Scalar]]:
        op: dict[int, dict[int, qpa.Scalar]] = {}
        for fp, f_a in enumerate(f_idx):
            d = {f_pos[z]: cz * sig[f_a] for z, cz in mult_a[b_idx][f_a].items()}
            if d:
                op[fp] = d
        return op

    iota_ops = [iota_op(b_i) for b_i in range(da)]

    def extract_b(op: dict[int, dict[int, qpa.Scalar]]) -> dict[int, qpa.Scalar]:
        b_out: dict[int, qpa.Scalar] = {}
        for v_id, a_id in [(1, 1), (2, 2), (3, 3)]:
            fp_e = f_pos[a_id]
            for out_fp, cv in op.get(fp_e, {}).items():
                if cv != z0 and tgt[f_idx[out_fp]] == v_id:
                    b_out[f_idx[out_fp]] = cv
        d_a1 = op.get(f_pos[4], {})
        if d_a1.get(f_pos[4], z0) != z0:
            b_out[0] = d_a1[f_pos[4]]
        if d_a1.get(f_pos[7], z0) != z0:
            b_out[6] = d_a1[f_pos[7]]
        if d_a1.get(f_pos[11], z0) != z0:
            b_out[10] = d_a1[f_pos[11]]
        return b_out

    piv_pairs = set()
    for v_id, a_id in [(1, 1), (2, 2), (3, 3)]:
        fp_e = f_pos[a_id]
        for b_f in f_idx:
            if tgt[b_f] == v_id:
                piv_pairs.add((f_pos[b_f], fp_e))
    piv_pairs.update({(f_pos[4], f_pos[4]), (f_pos[7], f_pos[4]), (f_pos[11], f_pos[4])})
    non_pivs = [(o, i) for o in range(10) for i in range(10) if (o, i) not in piv_pairs]
    non_piv_idx = {pair: k for k, pair in enumerate(non_pivs)}

    def op_to_wj(op: dict[int, dict[int, qpa.Scalar]]) -> dict[int, qpa.Scalar]:
        b_vec = extract_b(op)
        rem = {in_fp: dict(d) for in_fp, d in op.items()}
        for b_i, cb in b_vec.items():
            for in_fp, d in iota_ops[b_i].items():
                dz = rem.setdefault(in_fp, {})
                for out_fp, cv in d.items():
                    dz[out_fp] = dz.get(out_fp, z0) - cb * cv
        return {
            non_piv_idx[(out_fp, in_fp)]: cv
            for in_fp, d in rem.items()
            for out_fp, cv in d.items()
            if cv != z0
        }

    beta: dict[tuple[int, int], dict[int, dict[int, qpa.Scalar]]] = {}
    for (x, y, z), d_out in eta2.items():
        if z in f_pos:
            beta.setdefault((x, y), {})[f_pos[z]] = {f_pos[k]: v for k, v in d_out.items()}

    dim_l = 134
    table = [[[z0] * dim_l for _ in range(dim_l)] for _ in range(dim_l)]

    def add_e(i: int, j: int, k: int, val: qpa.Scalar) -> None:
        if val != z0:
            table[i][j][k] = table[i][j][k] + val

    for x in range(da):
        for y in range(da):
            for z, cz in mult_a[x][y].items():
                add_e(x, y, z, cz)
            for z, cz in eta1.get((x, y), {}).items():
                add_e(x, y, 13 + z, cz)
            if (x, y) in beta:
                neg_b = {in_fp: {o: -v for o, v in d.items()} for in_fp, d in beta[(x, y)].items()}
                for w_i, cw in op_to_wj(neg_b).items():
                    add_e(x, y, 26 + w_i, cw)

    for a_i in range(da):
        for n_i in range(da):
            for z, cz in mult_a[a_i][n_i].items():
                add_e(a_i, 13 + n_i, 13 + z, cz)
            for z, cz in mult_a[n_i][a_i].items():
                add_e(13 + n_i, a_i, 13 + z, cz * sig[a_i])

    f_lmult = [[{f_pos[z]: cz for z, cz in mult_a[a_i][f_a].items()} for f_a in f_idx] for a_i in range(da)]
    for w_i, (out_fp, in_fp) in enumerate(non_pivs):
        for a_i in range(da):
            if f_lmult[a_i][out_fp]:
                for kw, cw in op_to_wj({in_fp: dict(f_lmult[a_i][out_fp])}).items():
                    add_e(a_i, 26 + w_i, 26 + kw, cw)
            rop = {
                z_fp: {out_fp: f_lmult[a_i][z_fp][in_fp]}
                for z_fp in range(10)
                if in_fp in f_lmult[a_i][z_fp]
            }
            if rop:
                for kw, cw in op_to_wj(rop).items():
                    add_e(26 + w_i, a_i, 26 + kw, cw)

    for fp in range(10):
        add_e(113 + fp, 133, 113 + fp, one)
        for a_i in range(da):
            for out_fp, cz in f_lmult[a_i][fp].items():
                add_e(a_i, 113 + fp, 113 + out_fp, cz)

    for vp in range(10):
        add_e(133, 123 + vp, 123 + vp, one)
        for a_i in range(da):
            for z_fp in range(10):
                cz = f_lmult[a_i][z_fp].get(vp, z0)
                if cz != z0:
                    add_e(123 + vp, a_i, 123 + z_fp, cz)

    for up in range(10):
        for vp in range(10):
            for kw, cw in op_to_wj({vp: {up: one}}).items():
                add_e(113 + up, 123 + vp, 26 + kw, cw)

    add_e(133, 133, 133, one)
    sca = qpa.StructureConstantsAlgebra(field, table)
    return sca, sca.as_quiver_algebra().algebra


def run_family2() -> dict:
    join_s2: dict[str, dict] = {}
    vnames = ["c0", "c1", "cp", "cm", "d0p", "d1p", "d0m", "d1m"]
    arrows = [
        ("c0", "c1", "pC"), ("c0", "c1", "qC"),
        ("d0p", "d1p", "pP"), ("d0p", "d1p", "qP"),
        ("d0m", "d1m", "pM"), ("d0m", "d1m", "qM"),
        ("c0", "d0p", "s0P"), ("c1", "d1p", "s1P"),
        ("c0", "d0m", "s0M"), ("c1", "d1m", "s1M"),
        ("cp", "d0p", "tP"), ("cm", "d0m", "tM"),
        ("c0", "c0", "ec0"), ("c1", "c1", "ec1"),
        ("cp", "cm", "ecp"), ("cm", "cp", "ecm"),
        ("d0p", "d0m", "ed0p"), ("d0m", "d0p", "ed0m"),
        ("d1p", "d1m", "ed1p"), ("d1m", "d1p", "ed1m"),
    ]
    sig_arrow = {
        "pC": "pC", "qC": "qC",
        "pP": "pM", "qP": "qM", "pM": "pP", "qM": "qP",
        "s0P": "s0M", "s1P": "s1M", "s0M": "s0P", "s1M": "s1P",
        "tP": "tM", "tM": "tP",
    }
    eps_of = {
        "c0": "ec0", "c1": "ec1", "cp": "ecp", "cm": "ecm",
        "d0p": "ed0p", "d1p": "ed1p", "d0m": "ed0m", "d1m": "ed1m",
    }
    sig_v = {"c0": "c0", "c1": "c1", "cp": "cm", "cm": "cp", "d0p": "d0m", "d0m": "d0p", "d1p": "d1m", "d1m": "d1p"}
    expected_join_l = {
        "Q": [1, 0, 0, 0, 0, 0, 0],
        "F2": [1, 0, 1, 1, 1, 1, 1],
        "F3": [1, 0, 0, 1, 1, 0, 1],
        "F5": [1, 0, 0, 0, 0, 1, 1],
    }

    for fname, field in ALL_FIELDS + [("F5", qpa.Field.prime(5))]:
        q_t = qpa.Quiver(vnames, arrows[:12])
        pa_t = qpa.PathAlgebra(field, q_t)
        gt = {a[2]: pa_t.generator(a[2]) for a in arrows[:12]}
        qa_t = pa_t.quotient([
            gt["pC"] * gt["s1P"] - gt["s0P"] * gt["pP"],
            gt["qC"] * gt["s1P"] - gt["s0P"] * gt["qP"],
            gt["pC"] * gt["s1M"] - gt["s0M"] * gt["pM"],
            gt["qC"] * gt["s1M"] - gt["s0M"] * gt["qM"],
            gt["tP"] * gt["pP"] - gt["tP"] * gt["qP"],
            gt["tM"] * gt["pM"] - gt["tM"] * gt["qM"],
        ])
        assert _qa_dim(qa_t) == 26

        q_l = qpa.Quiver(vnames, arrows)
        pa_l = qpa.PathAlgebra(field, q_l)
        gl = {a[2]: pa_l.generator(a[2]) for a in arrows}
        rels_l = [gl[aname] * gl[eps_of[v]] - gl[eps_of[u]] * gl[sig_arrow[aname]] for u, v, aname in arrows[:12]]
        rels_l.extend(gl[eps_of[u]] * gl[eps_of[sig_v[u]]] for u in vnames)
        rels_l.extend([
            gl["pC"] * gl["s1P"] - gl["s0P"] * gl["pP"],
            gl["pC"] * gl["s1M"] - gl["s0M"] * gl["pM"],
            gl["qC"] * gl["s1P"] - gl["s0P"] * gl["qP"] - gl["qC"] * gl["s1M"] * gl["ed1m"],
            gl["qC"] * gl["s1M"] - gl["s0M"] * gl["qM"],
            gl["tP"] * gl["pP"] - gl["tP"] * gl["qP"],
            gl["tM"] * gl["pM"] - gl["tM"] * gl["qM"],
        ])
        qa_l = pa_l.quotient(rels_l)
        assert _qa_dim(qa_l) == 52

        one, z0 = field.element(1), field.element(0)
        dims = [1] * 8
        xt = qa_t.as_quiver_algebra().right_module_over_path_algebra_with_dimensions(
            dims, [(arrows[i][2], [[one]]) for i in range(12)]
        )
        xl = qa_l.as_quiver_algebra().right_module_over_path_algebra_with_dimensions(
            dims, [(arrows[i][2], [[one]] if i < 12 else [[z0]]) for i in range(20)]
        )
        ev_t = _ext_vec(xt, xt, 6)
        ev_l = _ext_vec(xl, xl, 6)
        assert ev_t == [1, 0, 1, 0, 0, 0, 0]
        assert ev_l == expected_join_l[fname]
        join_s2[fname] = {"dim_T": 26, "dim_L": 52, "ext_T": ev_t, "ext_L": ev_l}

    # Mixed-dimension S^2 v S^3 QPA check over F_13 at nu = 1 (central) and nu = 2 (twisted)
    fld13 = qpa.Field.prime(13)
    s2_s3_qpa: dict[str, dict] = {}
    for nu_v, exp_vec in [
        (1, [1, 0, 1, 2, 3, 5, 8, 13]),
        (2, [1, 0, 0, 0, 0, 0, 0, 0]),
    ]:
        sca134, alg134 = _build_s2_s3_134(fld13, nu_v)
        assert sca134.dimension == 134
        simples134 = alg134.simple_modules()
        # Locate S_0: unique simple with Ext^1 == 0 and Hom(S, S) == 1 and Ext^2 in {0, 1}
        s0_134 = next(
            s for s in simples134
            if _ext_vec(s, s, 2)[1] == 0 and _ext_vec(s, s, 2)[2] <= 1
        )
        ev134 = _ext_vec(s0_134, s0_134, 7)
        assert ev134 == exp_vec
        s2_s3_qpa[f"F13_nu{nu_v}"] = {"dim_L": 134, "ext_S0_S0_0_to_7": ev134}

    # Exact super-PBW formula check vs super-word operator coranks on (2, 3) and (2, 3, 4)
    t_sym = sp.Symbol("t")
    super_pbw_checks: dict[str, dict] = {}
    for dims_tup, max_d in [((2, 3), 5), ((2, 3, 4), 4)]:
        num = sp.Integer(1)
        den_even = sp.Integer(1)
        sum_u = sp.Integer(0)
        for n_a in dims_tup:
            sum_u += t_sym ** (n_a - 1)
            if n_a % 2 == 1:
                num *= 1 - t_sym ** (n_a - 1)
            else:
                den_even *= 1 + t_sym ** (n_a - 1)
        series_pbw = sp.series(num / ((1 - sum_u) * den_even), t_sym, 0, max_d + 1).removeO()
        pbw_coeffs = [int(series_pbw.coeff(t_sym, d)) for d in range(1, max_d + 1)]

        # Enumerate all contents m with sum m_a (n_a - 1) == d
        op_coeffs_q1 = [0] * max_d
        op_coeffs_q2 = [0] * max_d

        def enum_contents(idx: int, rem_d: int, cur_c: list[int]) -> None:
            if idx == len(dims_tup):
                if rem_d == 0 and any(cur_c):
                    ct = tuple(cur_c)
                    d_tot = sum(cur_c[i] * (dims_tup[i] - 1) for i in range(len(dims_tup)))
                    op_coeffs_q1[d_tot - 1] += _super_word_corank(dims_tup, ct, Fraction(1))
                    op_coeffs_q2[d_tot - 1] += _super_word_corank(dims_tup, ct, Fraction(2))
                return
            step = dims_tup[idx] - 1
            for c_val in range(rem_d // step + 1):
                enum_contents(idx + 1, rem_d - c_val * step, cur_c + [c_val])

        for d_goal in range(1, max_d + 1):
            enum_contents(0, d_goal, [])

        assert op_coeffs_q1 == pbw_coeffs
        assert op_coeffs_q2 == [0] * max_d
        super_pbw_checks[str(dims_tup)] = {
            "max_loop_deg": max_d,
            "central_coranks_q1": op_coeffs_q1,
            "super_pbw_coeffs": pbw_coeffs,
            "twisted_coranks_q2": op_coeffs_q2,
        }

    return {
        "characteristic_free_twisted_join_s2": join_s2,
        "mixed_s2_wedge_s3_134dim_qpa": s2_s3_qpa,
        "super_pbw_vs_operator_coranks": super_pbw_checks,
    }


# ---------------------------------------------------------------------------
# Family 3: Standalone loop spaces Omega(CP^2), Omega(S^4), and Omega(S^3 v S^3).
# ---------------------------------------------------------------------------


def run_family3() -> dict:
    per_field: dict[str, dict] = {}

    for fname, field in ALL_FIELDS:
        # (a) 32-dim A_Omega = K_2 (x)_k (k C_4 / J^2) with 2-dim non-simple mark Z (x) S_0
        # Vertices: (u, j) and (v, j) for j in 0..3
        v32 = [f"u{j}" for j in range(4)] + [f"v{j}" for j in range(4)]
        arr32 = []
        for j in range(4):
            arr32.append((f"u{j}", f"v{j}", f"p{j}"))
            arr32.append((f"u{j}", f"v{j}", f"q{j}"))
            jn = (j + 1) % 4
            arr32.append((f"u{j}", f"u{jn}", f"cu{j}"))
            arr32.append((f"v{j}", f"v{jn}", f"cv{j}"))
        q32 = qpa.Quiver(v32, arr32)
        pa32 = qpa.PathAlgebra(field, q32)
        g32 = {a[2]: pa32.generator(a[2]) for a in arr32}
        rels32 = []
        for j in range(4):
            jn = (j + 1) % 4
            # C_4 / J^2 relations
            rels32.append(g32[f"cu{j}"] * g32[f"cu{jn}"])
            rels32.append(g32[f"cv{j}"] * g32[f"cv{jn}"])
            # Tensor commutation p, q with C_4
            rels32.append(g32[f"p{j}"] * g32[f"cv{j}"] - g32[f"cu{j}"] * g32[f"p{jn}"])
            rels32.append(g32[f"q{j}"] * g32[f"cv{j}"] - g32[f"cu{j}"] * g32[f"q{jn}"])
        qa32 = pa32.quotient(rels32)
        alg32 = qa32.as_quiver_algebra()
        assert _qa_dim(qa32) == 32

        one, z0 = field.element(1), field.element(0)
        # Z (x) S_0 has dim 1 at u0 and v0, 0 elsewhere; p0 = [[1]], q0 = [[1]], others 0
        dims32 = [1, 0, 0, 0, 1, 0, 0, 0]
        acts32 = [("p0", [[one]]), ("q0", [[one]])]
        x_cp2 = alg32.right_module_over_path_algebra_with_dimensions(dims32, acts32)
        ev_cp2 = _ext_vec(x_cp2, x_cp2, 8)
        reg_cp2 = _reg_ext_vec(x_cp2, alg32.indecomposable_projectives(), 5)
        assert ev_cp2 == [1, 1, 0, 0, 1, 1, 0, 0, 1]  # Lambda(u_1) (x) k[v_4] = H*(Omega CP^2)
        assert reg_cp2 == [0, 2, 0, 0, 0, 0]           # bounded regular dual (d = 1)

        # (b1) 6-dim self-injective B(4) = k C_3 / J^2 (Omega S^4)
        qb4 = qpa.Quiver(["0", "1", "2"], [("0", "1", "a0"), ("1", "2", "a1"), ("2", "0", "a2")])
        pab4 = qpa.PathAlgebra(field, qb4)
        gb4 = [pab4.generator(f"a{j}") for j in range(3)]
        qab4 = pab4.quotient([gb4[0] * gb4[1], gb4[1] * gb4[2], gb4[2] * gb4[0]])
        algb4 = qab4.as_quiver_algebra()
        assert _qa_dim(qab4) == 6
        s0_b4 = algb4.simple_modules()[0]
        ev_b4 = _ext_vec(s0_b4, s0_b4, 6)
        reg_b4 = _reg_ext_vec(s0_b4, algb4.indecomposable_projectives(), 6)
        assert ev_b4 == [1, 0, 0, 1, 0, 0, 1]
        assert reg_b4 == [1, 0, 0, 0, 0, 0, 0]

        # (b2) 7-dim 3-vertex radical-square-zero bouquet B(3, 3) (Omega(S^3 v S^3))
        qb33 = qpa.Quiver(
            ["0", "1", "2"],
            [("0", "1", "a1"), ("1", "0", "b1"), ("0", "2", "a2"), ("2", "0", "b2")],
        )
        pab33 = qpa.PathAlgebra(field, qb33)
        a1, b1, a2, b2 = [pab33.generator(n) for n in ("a1", "b1", "a2", "b2")]
        qab33 = pab33.quotient([a1 * b1, a2 * b2, b1 * a1, b1 * a2, b2 * a1, b2 * a2])
        algb33 = qab33.as_quiver_algebra()
        assert _qa_dim(qab33) == 7
        s0_b33 = algb33.simple_modules()[0]
        ev_b33 = _ext_vec(s0_b33, s0_b33, 6)
        reg_b33 = _reg_ext_vec(s0_b33, algb33.indecomposable_projectives(), 6)
        assert ev_b33 == [1, 0, 2, 0, 4, 0, 8]
        assert reg_b33 == [2, 1, 2, 2, 4, 4, 8]

        per_field[fname] = {
            "omega_cp2_32dim": {"dim": 32, "ext_0_to_8": ev_cp2, "reg_ext_0_to_5": reg_cp2},
            "omega_s4_6dim": {"dim": 6, "ext_0_to_6": ev_b4, "reg_ext_0_to_6": reg_b4},
            "omega_s3_wedge_s3_7dim": {"dim": 7, "ext_0_to_6": ev_b33, "reg_ext_0_to_6": reg_b33},
        }
    return per_field


# ---------------------------------------------------------------------------
# Family 4: Rank-one q = 0 stage over F_2 with dual blowup, module-local
# End_k(S) stage on k[c_2], and Claim 69 swap-twisted HH^2_tau evaluation.
# ---------------------------------------------------------------------------


def _verify_claim69_swap_hh2_zero() -> dict:
    # Verify QPA data on 10-dim A_1 = Gamma_{-1} over Q
    fq = qpa.Field.rational()
    q1 = qpa.Quiver(["1", "2"], [("1", "2", "a"), ("2", "1", "b"), ("2", "2", "c")])
    pa1 = qpa.PathAlgebra(fq, q1)
    a, b, c = pa1.generator("a"), pa1.generator("b"), pa1.generator("c")
    qa1 = pa1.quotient([a * b * a * b, c * c, a * b * a - a * c, b * a * b + c * b])
    alg1 = qa1.as_quiver_algebra()
    assert _qa_dim(qa1) == 10
    s1 = alg1.simple_modules()[0]
    projs1 = alg1.indecomposable_projectives()
    m1 = s1.first_syzygy().first_syzygy().first_syzygy()
    ev_s1 = _ext_vec(s1, s1, 5)
    reg_s1 = _reg_ext_vec(s1, projs1, 5)
    ev_m1 = _ext_vec(m1, m1, 5)
    reg_m1 = _reg_ext_vec(m1, projs1, 5)
    assert ev_s1 == [1, 0, 0, 0, 0, 0]
    assert reg_s1 == [0, 0, 1, 0, 0, 0]
    assert m1.dimension_vector == [1, 2]
    assert ev_m1 == [2, 1, 0, 0, 0, 0]
    assert reg_m1 == [3, 0, 0, 0, 0, 0]

    # Exact minimal A_1^e-resolution computation of HH^{0,1,2}(A_1 (x) A_1, (A_1 (x) A_1)_tau)
    # and its characteristic evaluation on M_1 (x) M_1:
    src = [0, 1, 0, 1, 0, 1, 1, 0, 1, 1]
    tgt = [0, 1, 1, 0, 0, 1, 1, 1, 0, 1]
    deg = [0, 0, 1, 1, 2, 2, 2, 3, 3, 4]
    words = ["", "", "a", "b", "ab", "ba", "c", "ac", "cb", "cba"]

    def reduce_w(s: int, w: str) -> tuple[int, int] | None:
        cur = s
        for ch in w:
            if ch == "a":
                if cur != 0:
                    return None
                cur = 1
            elif ch == "b":
                if cur != 1:
                    return None
                cur = 0
            elif ch == "c":
                if cur != 1:
                    return None
                cur = 1
        sgn = 1
        changed = True
        while changed:
            changed = False
            if "cc" in w or "abab" in w or "acb" in w:
                return None
            if "aba" in w:
                w = w.replace("aba", "ac", 1)
                changed = True
            elif "bab" in w:
                w = w.replace("bab", "cb", 1)
                sgn = -sgn
                changed = True
            elif "bac" in w:
                w = w.replace("bac", "cba", 1)
                sgn = -sgn
                changed = True
        if "cbac" in w or "cbab" in w or "cc" in w:
            return None
        wmap = {"": 0 if s == 0 else 1, "a": 2, "b": 3, "ab": 4, "ba": 5, "c": 6, "ac": 7, "cb": 8, "cba": 9}
        return sgn, wmap[w]

    mult = [[{} for _ in range(10)] for _ in range(10)]
    for i in range(10):
        for j in range(10):
            if tgt[i] == src[j]:
                r = reduce_w(src[i], words[i] + words[j])
                if r is not None:
                    mult[i][j][r[1]] = r[0]

    def cell_b(s: int, t: int) -> list[tuple[int, int]]:
        return [(x, y) for x in range(10) if tgt[x] == s for y in range(10) if src[y] == t]

    q0_c = [(0, 0), (1, 1)]
    q1_c = [(0, 1), (1, 0), (1, 1)]
    q2_c = [(0, 0), (1, 1), (0, 1), (1, 0)]
    b0 = [(ci, x, y) for ci, (s, t) in enumerate(q0_c) for x, y in cell_b(s, t)]
    b1 = [(ci, x, y) for ci, (s, t) in enumerate(q1_c) for x, y in cell_b(s, t)]
    b2 = [(ci, x, y) for ci, (s, t) in enumerate(q2_c) for x, y in cell_b(s, t)]
    idx0 = {b: i for i, b in enumerate(b0)}
    idx1 = {b: i for i, b in enumerate(b1)}
    idx2 = {b: i for i, b in enumerate(b2)}

    gen_idx = [2, 3, 6]
    d1 = sp.zeros(len(b0), len(b1))
    for col, (ci, x, y) in enumerate(b1):
        g = gen_idx[ci]
        s, t = src[g], tgt[g]
        for xg, cf in mult[x][g].items():
            d1[idx0[(t, xg, y)], col] += cf
        for gy, cf in mult[g][y].items():
            d1[idx0[(s, x, gy)], col] -= cf

    rel_paths = [
        [(1, [0, 1, 0, 1])],
        [(1, [2, 2])],
        [(1, [0, 1, 0]), (-1, [0, 2])],
        [(1, [1, 0, 1]), (1, [2, 1])],
    ]

    def prod_g(s: int, gs: list[int]) -> dict[int, int]:
        cur = {0 if s == 0 else 1: 1}
        for gq in gs:
            g = gen_idx[gq]
            nxt: dict[int, int] = {}
            for u, c1 in cur.items():
                for v, c2 in mult[u][g].items():
                    nxt[v] = nxt.get(v, 0) + c1 * c2
            cur = nxt
        return cur

    d2 = sp.zeros(len(b1), len(b2))
    for col, (ri, x, y) in enumerate(b2):
        sr, _ = q2_c[ri]
        for cr_c, seq in rel_paths[ri]:
            for pos, gq in enumerate(seq):
                tg = tgt[gen_idx[gq]]
                ld = prod_g(sr, seq[:pos])
                rd = prod_g(tg, seq[pos + 1 :])
                for le, cl in ld.items():
                    for xl, cxl in mult[x][le].items():
                        for re, cr in rd.items():
                            for ry, cry in mult[re][y].items():
                                d2[idx1[(gq, xl, ry)], col] += cr_c * cl * cxl * cr * cry

    q2_deg = [4, 4, 3, 3]
    q3_gens = []
    span_cols: list[sp.Matrix] = []
    for dt in range(4, 9):
        for s in (0, 1):
            for t in (0, 1):
                rows_st = [
                    i for i, (ri, x, y) in enumerate(b2)
                    if q2_deg[ri] + deg[x] + deg[y] == dt and src[x] == s and tgt[y] == t
                ]
                if not rows_st:
                    continue
                for vs in d2[:, rows_st].nullspace():
                    vf = sp.zeros(len(b2), 1)
                    for li, gi in enumerate(rows_st):
                        vf[gi, 0] = vs[li, 0]
                    cur_m = sp.Matrix.hstack(*span_cols) if span_cols else None
                    rk0 = cur_m.rank() if cur_m is not None else 0
                    rk1 = sp.Matrix.hstack(cur_m, vf).rank() if cur_m is not None else (1 if any(vf) else 0)
                    if rk1 > rk0:
                        q3_gens.append((s, t, vf))
                        for xl, yr in cell_b(s, t):
                            w = sp.zeros(len(b2), 1)
                            for row_i, (ri, x0, y0) in enumerate(b2):
                                val = vf[row_i, 0]
                                if val == 0:
                                    continue
                                for xn, cx in mult[xl][x0].items():
                                    for yn, cy in mult[y0][yr].items():
                                        w[idx2[(ri, xn, yn)], 0] += val * cx * cy
                            if any(w):
                                span_cols.append(w)
                        ms = sp.Matrix.hstack(*span_cols)
                        _, pivs = ms.rref()
                        span_cols = [ms[:, p] for p in pivs]

    q3_c = [(s, t) for s, t, _ in q3_gens]
    b3 = [(ci, x, y) for ci, (s, t) in enumerate(q3_c) for x, y in cell_b(s, t)]
    idx3 = {b: i for i, b in enumerate(b3)}
    d3 = sp.zeros(len(b2), len(b3))
    for col, (gi, x, y) in enumerate(b3):
        _, _, vg = q3_gens[gi]
        for row_i, (ri, x0, y0) in enumerate(b2):
            val = vg[row_i, 0]
            if val == 0:
                continue
            for xn, cx in mult[x][x0].items():
                for yn, cy in mult[y0][y].items():
                    d3[idx2[(ri, xn, yn)], col] += val * cx * cy

    all_q = [q0_c, q1_c, q2_c, q3_c]
    all_b = [b0, b1, b2, b3]
    all_idx = [idx0, idx1, idx2, idx3]
    all_d = [None, d1, d2, d3]
    diff_terms: list[list[list[tuple[int, int, int, sp.Expr]]] | None] = [None]
    for kd in (1, 2, 3):
        tk = []
        for ci, (s, t) in enumerate(all_q[kd]):
            col = all_idx[kd][(ci, 0 if s == 0 else 1, 0 if t == 0 else 1)]
            tk.append([
                ( all_b[kd - 1][r][0], all_b[kd - 1][r][1], all_b[kd - 1][r][2], all_d[kd][r, col] )
                for r in range(len(all_b[kd - 1]))
                if all_d[kd][r, col] != 0
            ])
        diff_terms.append(tk)

    co_b = []
    co_i = []
    for n in range(4):
        cb = [
            (p, n - p, c1, c2, m1_i, m2_i)
            for p in range(n + 1)
            if p <= 3 and (n - p) <= 3
            for c1, (s1_v, t1_v) in enumerate(all_q[p])
            for c2, (s2_v, t2_v) in enumerate(all_q[n - p])
            for m1_i in range(10)
            if src[m1_i] == s1_v and tgt[m1_i] == t2_v
            for m2_i in range(10)
            if src[m2_i] == s2_v and tgt[m2_i] == t1_v
        ]
        co_b.append(cb)
        co_i.append({it: k for k, it in enumerate(cb)})

    cob = []
    for n in range(3):
        mat = sp.zeros(len(co_b[n + 1]), len(co_b[n]))
        for p in range(n + 2):
            q = n + 1 - p
            if p > 3 or q > 3:
                continue
            for c1, (s1_v, t1_v) in enumerate(all_q[p]):
                for c2, (s2_v, t2_v) in enumerate(all_q[q]):
                    if p >= 1:
                        for ct1, xl, yr, cf in diff_terms[p][c1]:
                            s_ct1, t_ct1 = all_q[p - 1][ct1]
                            for n1 in range(10):
                                if src[n1] == s_ct1 and tgt[n1] == t2_v:
                                    for n2 in range(10):
                                        if src[n2] == s2_v and tgt[n2] == t_ct1:
                                            col = co_i[n][(p - 1, q, ct1, c2, n1, n2)]
                                            for l1, cl1 in mult[xl][n1].items():
                                                for r2, cr2 in mult[n2][yr].items():
                                                    mat[co_i[n + 1][(p, q, c1, c2, l1, r2)], col] += cf * cl1 * cr2
                    if q >= 1:
                        sgn_p = -1 if p % 2 == 1 else 1
                        for ct2, xl, yr, cf in diff_terms[q][c2]:
                            s_ct2, t_ct2 = all_q[q - 1][ct2]
                            for n1 in range(10):
                                if src[n1] == s1_v and tgt[n1] == t_ct2:
                                    for n2 in range(10):
                                        if src[n2] == s_ct2 and tgt[n2] == t1_v:
                                            col = co_i[n][(p, q - 1, c1, ct2, n1, n2)]
                                            for l2, cl2 in mult[xl][n2].items():
                                                for r1, cr1 in mult[n1][yr].items():
                                                    mat[co_i[n + 1][(p, q, c1, c2, r1, l2)], col] += sgn_p * cf * cl2 * cr1
        cob.append(mat)

    r0, r1, r2 = cob[0].rank(), cob[1].rank(), cob[2].rank()
    hh_tau = [len(co_b[0]) - r0, len(co_b[1]) - r1 - r0, len(co_b[2]) - r2 - r1]
    assert hh_tau == [2, 1, 1]

    m1_vec = [{8: Fraction(1)}, {5: Fraction(1), 6: Fraction(-2)}, {9: Fraction(1)}]
    m1_vtx = [0, 1, 1]

    def m1_act(ui: int, ai: int) -> dict[int, Fraction]:
        pr: dict[int, Fraction] = {}
        for bi, cf in m1_vec[ui].items():
            for z, cz in mult[bi][ai].items():
                pr[z] = pr.get(z, Fraction(0)) + cf * cz
        c0, c1_v, c2_v = pr.get(8, Fraction(0)), pr.get(5, Fraction(0)), pr.get(9, Fraction(0))
        out: dict[int, Fraction] = {}
        if c0:
            out[0] = c0
        if c1_v:
            out[1] = c1_v
        if c2_v:
            out[2] = c2_v
        return out

    ext_b = []
    ext_i = []
    for n in range(4):
        eb = [
            (p, n - p, c1, c2, u1, u2, w1, w2)
            for p in range(n + 1)
            if p <= 3 and (n - p) <= 3
            for c1, (s1_v, t1_v) in enumerate(all_q[p])
            for c2, (s2_v, t2_v) in enumerate(all_q[n - p])
            for u1 in range(3) if m1_vtx[u1] == s1_v
            for u2 in range(3) if m1_vtx[u2] == s2_v
            for w1 in range(3) if m1_vtx[w1] == t1_v
            for w2 in range(3) if m1_vtx[w2] == t2_v
        ]
        ext_b.append(eb)
        ext_i.append({it: k for k, it in enumerate(eb)})

    ecob1 = sp.zeros(len(ext_b[2]), len(ext_b[1]))
    for p in range(3):
        q = 2 - p
        for c1, (s1_v, t1_v) in enumerate(all_q[p]):
            for c2, (s2_v, t2_v) in enumerate(all_q[q]):
                if p >= 1:
                    for ct1, xl, yr, cf in diff_terms[p][c1]:
                        _, t_ct1 = all_q[p - 1][ct1]
                        for u1 in range(3):
                            if m1_vtx[u1] != s1_v:
                                continue
                            ux1 = m1_act(u1, xl)
                            for u2 in range(3):
                                if m1_vtx[u2] != s2_v:
                                    continue
                                for v1, cu1 in ux1.items():
                                    for z1 in range(3):
                                        if m1_vtx[z1] != t_ct1:
                                            continue
                                        for w2 in range(3):
                                            if m1_vtx[w2] != t2_v:
                                                continue
                                            col = ext_i[1][(p - 1, q, ct1, c2, v1, u2, z1, w2)]
                                            for w1, cw1 in m1_act(z1, yr).items():
                                                ecob1[ext_i[2][(p, q, c1, c2, u1, u2, w1, w2)], col] += cf * cu1 * cw1
                if q >= 1:
                    sgn_p = -1 if p % 2 == 1 else 1
                    for ct2, xl, yr, cf in diff_terms[q][c2]:
                        _, t_ct2 = all_q[q - 1][ct2]
                        for u2 in range(3):
                            if m1_vtx[u2] != s2_v:
                                continue
                            ux2 = m1_act(u2, xl)
                            for u1 in range(3):
                                if m1_vtx[u1] != s1_v:
                                    continue
                                for v2, cu2 in ux2.items():
                                    for z2 in range(3):
                                        if m1_vtx[z2] != t_ct2:
                                            continue
                                        for w1 in range(3):
                                            if m1_vtx[w1] != t1_v:
                                                continue
                                            col = ext_i[1][(p, q - 1, c1, ct2, u1, v2, w1, z2)]
                                            for w2, cw2 in m1_act(z2, yr).items():
                                                ecob1[ext_i[2][(p, q, c1, c2, u1, u2, w1, w2)], col] += sgn_p * cf * cu2 * cw2

    eval_mat = sp.zeros(len(ext_b[2]), len(co_b[2]))
    for col, (p, q, c1, c2, m1_i, m2_i) in enumerate(co_b[2]):
        s1_v, _ = all_q[p][c1]
        s2_v, _ = all_q[q][c2]
        for u1 in range(3):
            if m1_vtx[u1] != s1_v:
                continue
            um1 = m1_act(u1, m1_i)
            for u2 in range(3):
                if m1_vtx[u2] != s2_v:
                    continue
                for w1, cw1 in m1_act(u2, m2_i).items():
                    for w2, cw2 in um1.items():
                        eval_mat[ext_i[2][(p, q, c1, c2, u1, u2, w1, w2)], col] += cw1 * cw2

    # Pick a generator of HH^2_tau (any vector in ker(cob[2]) not in im(cob[1]))!
    z2_ns = cob[2].nullspace()
    im_cob1 = cob[1]
    rk_cob1 = im_cob1.rank()
    gen_z2 = next(v for v in z2_ns if sp.Matrix.hstack(im_cob1, v).rank() > rk_cob1)
    ev_gen = eval_mat * gen_z2
    rk_ecob1 = ecob1.rank()
    assert sp.Matrix.hstack(ecob1, ev_gen).rank() == rk_ecob1  # evaluates to ZERO in Ext^2!

    return {
        "dim_A1": 10,
        "ext_S1_S1": ev_s1,
        "ext_S1_A1": reg_s1,
        "dim_vec_M1": [1, 2],
        "ext_M1_M1": ev_m1,
        "ext_M1_A1": reg_m1,
        "hh_0_1_2_swap_twisted": hh_tau,
        "unique_hh2_tau_class_evaluates_to_zero_on_M1_box_M1": True,
    }


def run_family4() -> dict:
    rank_one_q0: dict[str, dict] = {}
    endk_reciprocity: dict[str, dict] = {}

    for fname, field in ALL_FIELDS:
        # (a) 7-dim rank-one q = 0 stage Gamma_7 = k(0 -a-> 1 -b-> 0)/(a*b*a)
        q7 = qpa.Quiver(["0", "1"], [("0", "1", "a"), ("1", "0", "b")])
        pa7 = qpa.PathAlgebra(field, q7)
        a7, b7 = pa7.generator("a"), pa7.generator("b")
        qa7 = pa7.quotient([a7 * b7 * a7])
        alg7 = qa7.as_quiver_algebra()
        assert _qa_dim(qa7) == 7
        # Wait: in traversal order (right modules), a : 0->1, b : 1->0, relation a*b*a = 0:
        # Check which simple (S_0 or S_1) has Ext^{>0}(S, S) = 0 and pdim = inf!
        # e_0 Gamma_7 = span(e_0, a, a*b) [since a*b*a = 0]; rad = span(a, a*b) = a * (e_1 Gamma_7 / ?):
        # e_1 Gamma_7 = span(e_1, b, b*a, b*a*b) [dim 4; 3+4=7!].
        # For S_1 (at 1): e_1 -> rad = span(b, b*a, b*a*b) (dim 3), covered by e_0 (dim 3) via b*e_0=b, b*a=ba, b*ab=bab (ker = 0? No, pdim(S_1) = 1? Wait: b*(a*b*a) = 0 -> dim e_0 = 3 -> pdim(S_1) = 1!).
        # For S_0 (at 0): e_0 (dim 3) -> rad = span(a, a*b) (dim 2), covered by e_1 (dim 4) via a*e_1=a, a*b=ab, kernel = span(b*a, b*a*b) (dim 2, generated at 1!) -> covered by e_1 (dim 4) PERIODICALLY forever!
        # YES!! S_0 has resolution ... -> P_1 -> P_1 -> P_0 -> S_0 -> 0 (pdim = inf, Ext^{>0}(S_0, S_0) = 0, Ext^{\ge 2}(S_0, Gamma_7) = k)!
        s0_7 = alg7.simple_modules()[0]
        ev_s0_7 = _ext_vec(s0_7, s0_7, 6)
        reg_s0_7 = _reg_ext_vec(s0_7, alg7.indecomposable_projectives(), 6)
        assert not s0_7.first_syzygy().first_syzygy().is_projective
        assert ev_s0_7 == [1, 0, 0, 0, 0, 0, 0]
        assert reg_s0_7[2:] == [1, 1, 1, 1, 1]
        rank_one_q0[fname] = {
            "dim_Gamma7": 7,
            "ext_S0_S0_0_to_6": ev_s0_7,
            "ext_S0_Gamma7_0_to_6": reg_s0_7,
        }

        # (b) Module-local End_k(S_0) stage on B_4 = k C_2 / J^2 (dim 4, Hom(S_0, B_4) != 0)
        # gives B_4 |x_{c_2} End_k(S_0) = k(0 -a-> 1 -b-> 0)/(b*a) (dim 5, gldim 2, S_0 perfect)!
        qb4 = qpa.Quiver(["0", "1"], [("0", "1", "a"), ("1", "0", "b")])
        pab4 = qpa.PathAlgebra(field, qb4)
        ab4, bb4 = pab4.generator("a"), pab4.generator("b")
        qab4 = pab4.quotient([ab4 * bb4, bb4 * ab4])
        algb4 = qab4.as_quiver_algebra()
        assert _qa_dim(qab4) == 4
        s0_b4 = algb4.simple_modules()[0]
        assert _ext_vec(s0_b4, s0_b4, 6) == [1, 0, 1, 0, 1, 0, 1]

        qal5 = pab4.quotient([bb4 * ab4])
        algl5 = qal5.as_quiver_algebra()
        assert _qa_dim(qal5) == 5
        s0_l5 = algl5.simple_modules()[0]
        assert s0_l5.first_syzygy().is_projective
        assert _ext_vec(s0_l5, s0_l5, 5) == [1, 0, 0, 0, 0, 0]
        assert _reg_ext_vec(s0_l5, algl5.indecomposable_projectives(), 5) == [2, 1, 0, 0, 0, 0]
        endk_reciprocity[fname] = {
            "dim_B4": 4,
            "ext_B4_S0": [1, 0, 1, 0, 1, 0, 1],
            "dim_stage_L5": 5,
            "pdim_L5_S0": 1,
            "ext_L5_S0": [1, 0, 0, 0, 0, 0],
            "reg_ext_L5_S0": [2, 1, 0, 0, 0, 0],
        }

    claim69_swap = _verify_claim69_swap_hh2_zero()
    return {
        "rank_one_q0_7dim_stage": rank_one_q0,
        "module_local_k_c2_selfinjective_contrast": endk_reciprocity,
        "claim69_swap_twisted_hh2_vanishing": claim69_swap,
    }


def main() -> None:
    t0 = time.perf_counter()
    qpa_ver = importlib.metadata.version("qpa-rust")
    f1 = run_family1()
    f2 = run_family2()
    f3 = run_family3()
    f4 = run_family4()
    elapsed = round(time.perf_counter() - t0, 3)

    repo_root = Path(__file__).resolve().parents[2]
    out_dir = repo_root / "data" / "auslander-reiten-counterexample"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "fibration-stages-q03.json"

    payload = {
        "question": "ARC-Q03 (Items 1, 2, 3, 4, 5) and ARC-Q09 Lefschetz/stage interface",
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "agent": "Antigravity",
        "engine": {"package": "qpa-rust", "version": qpa_ver},
        "python_version": sys.version.split()[0],
        "platform": platform.platform(),
        "conventions": (
            "QPA path multiplication is traversal order (p * q means p followed by q); "
            "QPA MatrixModule objects are right modules over the algebra."
        ),
        "elapsed_seconds": elapsed,
        "family1_fibration_and_64dim_twisted_deg3": f1,
        "family2_twisted_join_s2_and_mixed_s2_s3": f2,
        "family3_standalone_loop_spaces": f3,
        "family4_q0_stage_and_claim69_swap": f4,
    }
    raw = json.dumps(payload, indent=2, sort_keys=True).encode("utf-8")
    out_path.write_bytes(raw)
    sha = hashlib.sha256(raw).hexdigest()
    print(f"[OK] ARC-Q03 QPA verification passed in {elapsed}s (qpa-rust {qpa_ver})")
    print(f"[OK] Wrote {out_path} ({len(raw)} bytes, sha256={sha})")


if __name__ == "__main__":
    main()
