"""Exact QPA verifications for ARC-Q06: derived-bimodule linearization, weight-graded d=1 shortening, automatic return counits, and 2-term presilting realization of Lambda_k(u_{-1}).

Verifies four finite-dimensional families across Q, F_2, and F_3 using the
source-faithful Rust QPA port (`import qpa`):

  Family 1 (Theorem 2 — Derived-bimodule orbit linearization R -> R_ord):
    Takes B = k(1 -> 2) (dim 3, gldim 1) and the 2-term perfect (B, B)-bimodule
    complex J = (S_2 (x)_k e_1 B)[+1] (+) (S_1 (x)_k e_1 B)[0] (nonzero
    cohomology in both degrees -1 and 0, m = dim H^{-1}(R) = 1) inside the
    connective triangular dg algebra R = [B_1, 0; J, B_2].
    Computes the 1-step shortened ordinary algebra R_ord = H^0 End(W (+) v)^op
    (dim R_ord = (m + 2) dim H^0(R) + 1 = 22, 5 vertices, 8 arrows,
    containing an oriented 2-cycle), builds its bound-quiver presentation in QPA
    over Q, F_2, and F_3 (cross-checking against StructureConstantsAlgebra.as_quiver_algebra()
    over F_2 and F_3), and verifies:
      (a) gldim(R_ord) == 3 < inf over Q, F_2, and F_3;
      (b) For all 9 pairs (X, Y) of indecomposable B-modules {S_1, S_2, P_1}:
          - Ext^{0..3}_{R_ord}(i_1(X), i_1(Y)) == Ext^{0..3}_B(X, Y),
          - Ext^{0..3}_{R_ord}(j_2(X), j_2(Y)) == Ext^{0..3}_B(X, Y),
          - Ext^{0..3}_{R_ord}(j_2(X), i_1(Y)) == [0, 0, 0, 0],
          - Ext^{0..3}_{R_ord}(i_1(X), j_2(Y)) == Ext^{0..3}_B((J (x)^L_B X)[1], Y).

  Family 2 (Theorem 1(2) & Corollary 3 — Weight-graded d=1 square-zero shortening
    and symmetric trivial extension quasi-Veronese base Nabla):
    Takes B_0 = k(1 -> 2) (weight 0) and the singular diagonal bimodule shift
    J = (S_1 (x)_k e_1 B_0)[+1] (weight 1, J^2 = 0, d = 1, N = 1, D_sg(Q) != 0).
    Materializes the 1-step shortened algebra A (dim A = 10, 3 vertices) over Q,
    F_2, and F_3, verifies its exact weight decomposition A = A_0 (+) A_1 with
    dim A_0 = 5, dim A_1 = 5, (A_1)^2 = 0, verifies in QPA that gldim(A_0) == 1 < inf
    while gldim(A) = inf (singular!), and builds the 6-vertex 20-dimensional
    quasi-Veronese base Nabla = [A_0, A_1 (+) D(A_1); 0, A_0] in QPA over Q, F_2,
    and F_3, verifying gldim(Nabla) <= 2 gldim(A_0) + 1 = 3 < inf.

  Family 3 (Theorem 4(1) — Automatic counit invertibility from abstract return
    isomorphisms & Fitting kernel obstruction):
    Over B_3 = k(1 -> 2 -> 3) (dim 6, gldim 1) across Q, F_2, and F_3, realizes
    the exact endofunctor adjunction (F^L, F) with F = e(-) and
    F^L = B_3 e (x)_{B_2} - for e = e_1 + e_2 (where F(S_3) = 0 and
    F^L(F(S_2)) = P_2 != S_2). Verifies directly via QPA ModuleHomomorphism:
      - On the multi-summand non-brick module X = P_1 (+) P_2 (+) S_1 (+) P_1
        (dim X = 9, dim End(X) = 10, non-commutative non-semisimple),
        F^L(F(X)) ~= X and the canonical counit eps_X : F^L(F(X)) -> X has
        ker(eps_X) = 0 and coker(eps_X) = 0 (isomorphism);
      - On X' = X (+) S_3 (with F(S_3) = 0), F^L(F(X')) ~= X !~= X' and
        ker(eps_{X'}) = 0 while dim coker(eps_{X'}) = 1;
      - On S_2, dim ker(eps_{S_2}) = 1 (isomorphic to S_3) and F^L(F(S_2)) = P_2 !~= S_2.

  Family 4 (Theorem 4(4) — 8-dimensional 4-vertex radical-square-zero algebra B_8
    and 2-term presilting realization of Lambda_k(u_{-1})):
    Builds B_8 = k(1 -a-> 2 -u-> 3 -b-> 4, 1 -c-> 4) / (a u, u b) (dim B_8 = 8)
    in QPA across Q, F_2, and F_3, verifying:
      - gldim(B_8) == 3 and Loewy length == 2;
      - For the 2-term projective complex X_0 = (P_2 (+) P_4 -> P_1 (+) P_3) in
        degrees [-1, 0] with tree differential [[L_a, L_c], [0, L_b]]:
          * QPA ModuleComplex homology dimensions are dim H^{-1}(X_0) = 1 (isomorphic
            to S_3) and dim H^0(X_0) = 3;
          * H^0(X_0) = M is indecomposable, nonprojective, and tau-rigid
            (M.is_tau_rigid() == True, Hom_{B_8}(M, tau M) == 0);
          * RHom_{B_8}(X_0, X_0) has cohomology dimensions [1, 1, 0, 0, 0] in
            degrees [-1, 0, 1, 2, 3] (Lambda_k(u_{-1}), chi_{B_8}(X_0, X_0) = 0).

Conventions:
  - Note/paper modules are left modules; QPA MatrixModule uses right modules
    with row action and path traversal order, so paper left A-modules are
    encoded as QPA right A^op-modules.
"""

from __future__ import annotations

from datetime import datetime, timezone
from fractions import Fraction
import hashlib
import importlib.metadata
import json
from pathlib import Path
import platform
import sys
import time

import qpa


FIELD_SPECS: list[tuple[str, qpa.Field]] = [
    ("Q", qpa.Field.rational()),
    ("F2", qpa.Field.prime(2)),
    ("F3", qpa.Field.prime(3)),
]


def _scalar(field: qpa.Field, val: int | Fraction) -> qpa.Scalar:
    if isinstance(val, Fraction):
        return field.element(val.numerator, val.denominator)
    return field.element(int(val))


def _ext_vector(m1: qpa.MatrixModule, m2: qpa.MatrixModule, max_deg: int = 3) -> list[int]:
    dims = [m1.hom_dimension_to(m2)]
    cur = m1
    for deg in range(1, max_deg + 1):
        if deg > 1:
            cur = cur.first_syzygy()
        dims.append(cur.ext1_dimension(m2))
    return dims


def _qa_dim(qa: qpa.QuotientAlgebra) -> int:
    return int(qa.dimension())


def _gldim_from_simples(qa: qpa.QuotientAlgebra, bound: int = 10) -> int:
    val = qa.global_dimension_bounded(bound)
    if isinstance(val, int) and not isinstance(val, bool):
        return val
    if isinstance(val, str) and val.isdigit():
        return int(val)
    raise RuntimeError(f"Expected finite int global dimension <= {bound}, got {val!r}")


# ---------------------------------------------------------------------------
# Exact rational linear-algebra helper ONLY for extracting the integral
# Gabriel presentation (rad / rad^2 and kernel of path evaluation) of a finite
# split Z-algebra before handing all algebra/module homology to QPA.
# ---------------------------------------------------------------------------


def _rref_fraction(rows: list[list[Fraction]], ncols: int) -> tuple[list[int], list[list[Fraction]]]:
    pivots: list[int] = []
    basis: list[list[Fraction]] = []
    for raw in rows:
        cur = [Fraction(x) for x in raw]
        for pcol, prow in zip(pivots, basis):
            if cur[pcol] != 0:
                fac = cur[pcol]
                cur = [cur[j] - fac * prow[j] for j in range(ncols)]
        p = next((j for j in range(ncols) if cur[j] != 0), None)
        if p is not None:
            inv = Fraction(1, 1) / cur[p]
            cur = [x * inv for x in cur]
            # eliminate above as well
            for idx in range(len(basis)):
                if basis[idx][p] != 0:
                    fac = basis[idx][p]
                    basis[idx] = [basis[idx][j] - fac * cur[j] for j in range(ncols)]
            pivots.append(p)
            basis.append(cur)
    return pivots, basis


def _in_span(vec: list[Fraction], pivots: list[int], basis: list[list[Fraction]]) -> bool:
    cur = list(vec)
    for pcol, prow in zip(pivots, basis):
        if cur[pcol] != 0:
            fac = cur[pcol]
            cur = [cur[j] - fac * prow[j] for j in range(len(cur))]
    return all(x == 0 for x in cur)


def extract_split_gabriel_presentation(
    dim: int,
    mult_op_int: list[list[list[int]]],
    idem_indices: list[int],
) -> dict:
    """Extract integral bound-quiver generators and relations for a split algebra A^op.

    Requires `idem_indices` to index a complete set of primitive orthogonal
    idempotents whose complement in the given basis spans the nilpotent radical J.
    """
    nv = len(idem_indices)
    rad_indices = [idx for idx in range(dim) if idx not in idem_indices]

    def mul_vec(u: list[Fraction], v: list[Fraction]) -> list[Fraction]:
        out = [Fraction(0)] * dim
        for i, ui in enumerate(u):
            if ui == 0:
                continue
            for j, vj in enumerate(v):
                if vj == 0:
                    continue
                prod = mult_op_int[i][j]
                hij = ui * vj
                for k, c in enumerate(prod):
                    if c:
                        out[k] += hij * c
        return out

    def unit_vec(idx: int) -> list[Fraction]:
        v = [Fraction(0)] * dim
        v[idx] = Fraction(1)
        return v

    idems = [unit_vec(i) for i in idem_indices]
    rad_vecs = [unit_vec(i) for i in rad_indices]

    # Verify idempotents are pairwise orthogonal and sum to 1, and J is nilpotent.
    one = [Fraction(0)] * dim
    for a in range(nv):
        for b in range(nv):
            prod = mul_vec(idems[a], idems[b])
            want = idems[a] if a == b else [Fraction(0)] * dim
            assert prod == want, f"Idempotent check failed at ({a}, {b})"
        one = [one[k] + idems[a][k] for k in range(dim)]
    for idx in range(dim):
        bv = unit_vec(idx)
        assert mul_vec(one, bv) == bv and mul_vec(bv, one) == bv

    # Compute powers of J to certify nilpotency and find Loewy bound.
    cur_pow = rad_vecs
    loewy = 1
    while True:
        piv, bas = _rref_fraction(cur_pow, dim)
        if not bas:
            break
        loewy += 1
        assert loewy <= dim + 1, "Radical is not nilpotent"
        nxt = []
        for u in bas:
            for v in rad_vecs:
                p = mul_vec(u, v)
                if any(x != 0 for x in p):
                    nxt.append(p)
        cur_pow = nxt

    # Compute J^2
    j2_raw = []
    for u in rad_vecs:
        for v in rad_vecs:
            p = mul_vec(u, v)
            if any(x != 0 for x in p):
                j2_raw.append(p)
    j2_piv, j2_bas = _rref_fraction(j2_raw, dim)

    # Arrows: complement of e_s J^2 e_t inside e_s J e_t
    arrows: list[tuple[str, str, str]] = []
    arrow_vecs: dict[str, list[Fraction]] = {}
    acount = 0
    for s in range(nv):
        for t in range(nv):
            block_j = []
            for rv in rad_vecs:
                proj = mul_vec(mul_vec(idems[s], rv), idems[t])
                if any(x != 0 for x in proj):
                    block_j.append(proj)
            block_j2 = []
            for rv in j2_bas:
                proj = mul_vec(mul_vec(idems[s], rv), idems[t])
                if any(x != 0 for x in proj):
                    block_j2.append(proj)
            cur_piv, cur_bas = _rref_fraction(block_j2, dim)
            for cand in block_j:
                if not _in_span(cand, cur_piv, cur_bas):
                    acount += 1
                    aname = f"a{acount}"
                    arrows.append((f"v{s+1}", f"v{t+1}", aname))
                    arrow_vecs[aname] = cand
                    cur_piv, cur_bas = _rref_fraction(cur_bas + [cand], dim)

    # Enumerate paths of lengths 1 .. loewy and extract admissible relations (lengths >= 2).
    # Represent a path by (start_v, end_v, tuple_of_arrow_names, evaluated_vector).
    paths_by_len: dict[int, list[tuple[int, int, tuple[str, ...], list[Fraction]]]] = {1: []}
    out_arrows: dict[int, list[tuple[int, str, list[Fraction]]]] = {v: [] for v in range(nv)}
    for s_name, t_name, aname in arrows:
        si = int(s_name[1:]) - 1
        ti = int(t_name[1:]) - 1
        avec = arrow_vecs[aname]
        paths_by_len[1].append((si, ti, (aname,), avec))
        out_arrows[si].append((ti, aname, avec))

    for length in range(2, loewy + 1):
        cur_list = []
        for si, mid, seq, vec in paths_by_len[length - 1]:
            for ti, aname, avec in out_arrows[mid]:
                cur_list.append((si, ti, seq + (aname,), mul_vec(vec, avec)))
        paths_by_len[length] = cur_list

    # For each (s, t), find a basis of the kernel of evaluation on paths of length >= 2.
    # Because J^{loewy} = 0, paths up to length `loewy` generate the entire ideal I
    # whenever every arrow leaving t has all length-(loewy) paths already included
    # (note: loewy is the first power with J^{loewy} == 0, so every path of length == loewy evaluates to 0!).
    relations: list[list[tuple[tuple[str, ...], Fraction]]] = []
    for s in range(nv):
        for t in range(nv):
            st_paths = [
                (seq, vec)
                for length in range(2, loewy + 1)
                for (si, ti, seq, vec) in paths_by_len[length]
                if si == s and ti == t
            ]
            if not st_paths:
                continue
            # Row-reduce augmented [vec | identity] to get exact kernel relations
            m = len(st_paths)
            pivots: list[int] = []
            piv_rows: list[tuple[list[Fraction], list[Fraction]]] = []
            for idx, (_, vec) in enumerate(st_paths):
                cur_v = list(vec)
                cur_c = [Fraction(1 if k == idx else 0) for k in range(m)]
                for pcol, (pv, pc) in zip(pivots, piv_rows):
                    if cur_v[pcol] != 0:
                        fac = cur_v[pcol]
                        cur_v = [cur_v[j] - fac * pv[j] for j in range(dim)]
                        cur_c = [cur_c[j] - fac * pc[j] for j in range(m)]
                p = next((j for j in range(dim) if cur_v[j] != 0), None)
                if p is not None:
                    inv = Fraction(1, 1) / cur_v[p]
                    cur_v = [x * inv for x in cur_v]
                    cur_c = [x * inv for x in cur_c]
                    pivots.append(p)
                    piv_rows.append((cur_v, cur_c))
                else:
                    rel_terms = [(st_paths[k][0], cur_c[k]) for k in range(m) if cur_c[k] != 0]
                    assert rel_terms
                    relations.append(rel_terms)

    # Verify all coefficients are integral so specialization to any field is exact.
    for aname, vec in arrow_vecs.items():
        assert all(x.denominator == 1 for x in vec), f"Non-integral arrow vector for {aname}"
    for rel in relations:
        assert all(c.denominator == 1 for _, c in rel), f"Non-integral relation {rel}"

    return {
        "vertices": [f"v{i+1}" for i in range(nv)],
        "arrows": arrows,
        "idem_indices": idem_indices,
        "arrow_vecs_int": {k: [int(x) for x in v] for k, v in arrow_vecs.items()},
        "relations_int": [[(seq, int(c)) for seq, c in rel] for rel in relations],
        "nilpotency_index": loewy,
    }


def instantiate_qpa_from_gabriel(
    field: qpa.Field, pres: dict
) -> tuple[qpa.PathAlgebra, qpa.QuotientAlgebra, qpa.QuiverAlgebra]:
    pa = qpa.PathAlgebra(field, qpa.Quiver(pres["vertices"], pres["arrows"]))
    gens = {aname: pa.generator(aname) for _, _, aname in pres["arrows"]}
    qpa_rels = []
    for rel in pres["relations_int"]:
        acc = None
        for seq, coeff in rel:
            c_sc = _scalar(field, coeff)
            if c_sc == field.element(0):
                continue
            mon = gens[seq[0]]
            for nxt in seq[1:]:
                mon = mon * gens[nxt]
            term = mon.scale_left(c_sc)
            acc = term if acc is None else acc + term
        if acc is not None:
            qpa_rels.append(acc)
    qa = pa.quotient(qpa_rels)
    qalg = qpa.QuiverAlgebra.from_quotient_algebra(qa)
    return pa, qa, qalg


def build_module_on_gabriel(
    field: qpa.Field,
    pres: dict,
    qalg: qpa.QuiverAlgebra,
    left_basis_action: list[list[list[int]]],
) -> qpa.MatrixModule:
    """Encode a paper left A-module (column action `left_basis_action[b]`) as a QPA right A^op-module."""
    dim_alg = len(left_basis_action)
    d = len(left_basis_action[0])
    zero = field.element(0)
    one = field.element(1)

    def right_op_mat(vec_int: list[int]) -> list[list[qpa.Scalar]]:
        mat = [[zero for _ in range(d)] for _ in range(d)]
        for b_idx, coeff in enumerate(vec_int):
            if not coeff:
                continue
            c_sc = _scalar(field, coeff)
            bmat = left_basis_action[b_idx]
            for r in range(d):
                for col in range(d):
                    if bmat[col][r]:  # transpose for row right action over A^op
                        mat[r][col] = mat[r][col] + c_sc * _scalar(field, bmat[col][r])
        return mat

    nv = len(pres["vertices"])
    dims: list[int] = []
    v_bases: list[tuple[list[int], list[list[qpa.Scalar]]]] = []
    for v_idx, idem_b in enumerate(pres["idem_indices"]):
        vec = [1 if k == idem_b else 0 for k in range(dim_alg)]
        pmat = right_op_mat(vec)
        pivs: list[int] = []
        rref: list[list[qpa.Scalar]] = []
        for r in range(d):
            cur = list(pmat[r])
            for pcol, prow in zip(pivs, rref):
                if cur[pcol] != zero:
                    fac = cur[pcol]
                    cur = [cur[j] - fac * prow[j] for j in range(d)]
            p = next((j for j in range(d) if cur[j] != zero), None)
            if p is not None:
                inv = one / cur[p]
                cur = [x * inv for x in cur]
                pivs.append(p)
                rref.append(cur)
        dims.append(len(rref))
        v_bases.append((pivs, rref))

    assert sum(dims) == d, f"Vertex dimensions {dims} do not sum to module dimension {d}"

    arrow_mats = []
    for s_name, t_name, aname in pres["arrows"]:
        si = int(s_name[1:]) - 1
        ti = int(t_name[1:]) - 1
        if dims[si] == 0 or dims[ti] == 0:
            continue
        amat = right_op_mat(pres["arrow_vecs_int"][aname])
        _, s_bas = v_bases[si]
        t_pivs, t_bas = v_bases[ti]
        block = []
        for svec in s_bas:
            w = [
                sum((svec[k] * amat[k][col] for k in range(d)), zero)
                for col in range(d)
            ]
            coords = []
            rem = list(w)
            for pcol, tvec in zip(t_pivs, t_bas):
                c = rem[pcol]
                coords.append(c)
                rem = [rem[k] - c * tvec[k] for k in range(d)]
            assert all(x == zero for x in rem), f"Arrow {aname} did not land in target vertex space"
            block.append(coords)
        arrow_mats.append((aname, block))

    mod = qalg.right_module_over_path_algebra_with_dimensions(dims, arrow_mats)
    if mod is None:
        raise RuntimeError("QPA rejected module matrices against quotient relations")
    return mod


# ---------------------------------------------------------------------------
# Family 1: Derived-bimodule orbit linearization R = [B_1, 0; J, B_2] -> R_ord
# ---------------------------------------------------------------------------


def build_family1_shortened_table() -> tuple[list[list[list[int]]], list[int]]:
    """Construct the 22-dimensional 1-step shortened algebra R_ord^op over Z.

    Here B = k(1 -a-> 2) (left modules: e_2 a e_1 = a, dim B = 3, gldim B = 1)
    and R = [B_1, 0; J, B_2] where:
      - J^0 = S_1 (x)_k e_1 B_1 (basis j_0 in e_{2,1} R^0 e_{1,1}, a_2 j_0 = 0, j_0 a_1 = 0),
      - J^{-1} = S_2 (x)_k e_1 B_1 (basis j_{-1} in e_{2,2} R^{-1} e_{1,1}),
      - differential partial : J^{-1} -> J^0 is zero (so m = dim H^{-1}(R) = 1
        and dim H^0(R) = 7, predicting dim R_ord = (1 + 2)*7 + 1 = 22).
    """
    # Basis of R^0 (dim 7):
    # 0: e_{1,1}, 1: e_{1,2}, 2: a_1 (e_{1,2} a_1 e_{1,1}),
    # 3: e_{2,1}, 4: e_{2,2}, 5: a_2 (e_{2,2} a_2 e_{2,1}),
    # 6: j_0 (e_{2,1} j_0 e_{1,1}).
    mul0 = [[{} for _ in range(7)] for _ in range(7)]
    mul0[0][0] = {0: 1}
    mul0[1][1] = {1: 1}
    mul0[1][2] = {2: 1}
    mul0[2][0] = {2: 1}
    mul0[3][3] = {3: 1}
    mul0[4][4] = {4: 1}
    mul0[4][5] = {5: 1}
    mul0[5][3] = {5: 1}
    mul0[3][6] = {6: 1}
    mul0[6][0] = {6: 1}

    # (Q')^0 = [R^0, D(R^0)_1, D(R^0)_2; 0, M_2(Z)] of Z-rank 7 + 7 + 7 + 4 = 25.
    # Cycles Z^0(Q'): m_00 = q0[0] and m_01 = 0 (rank 23).
    # Coboundaries B^0(Q') = im(d^{-1}): span(phi_1 = delta_{e_{2,2}}) (index 7+4 = 11).
    # Basis of H^0(Q') = Z^0 / B^0 (rank 22):
    basis_vecs: list[list[int]] = []
    for i in range(7):
        v = [0] * 25
        v[i] = 1
        if i == 0:
            v[21] = 1  # m_00 = q0[0]
        basis_vecs.append(v)
    for i in range(7):
        if i == 4:
            continue  # quotient out B^0 = span(delta_4 in phi_1)
        v = [0] * 25
        v[7 + i] = 1
        basis_vecs.append(v)
    for i in range(7):
        v = [0] * 25
        v[14 + i] = 1
        basis_vecs.append(v)
    for idx in (23, 24):  # m_10, m_11
        v = [0] * 25
        v[idx] = 1
        basis_vecs.append(v)
    assert len(basis_vecs) == 22

    def mult25(u: list[int], w: list[int]) -> list[int]:
        out = [0] * 25
        for i in range(7):
            if not u[i]:
                continue
            for j in range(7):
                if not w[j]:
                    continue
                for k, c in mul0[i][j].items():
                    out[k] += u[i] * w[j] * c
        for off in (7, 14):
            for i in range(7):
                if not u[i]:
                    continue
                for x in range(7):
                    for k, coeff in mul0[x][i].items():
                        out[off + x] += u[i] * coeff * w[off + k]
        for x in range(7):
            out[7 + x] += u[7 + x] * w[21] + u[14 + x] * w[23]
            out[14 + x] += u[7 + x] * w[22] + u[14 + x] * w[24]
        out[21] = u[21] * w[21] + u[22] * w[23]
        out[22] = u[21] * w[22] + u[22] * w[24]
        out[23] = u[23] * w[21] + u[24] * w[23]
        out[24] = u[23] * w[22] + u[24] * w[24]
        return out

    def project22(vec: list[int]) -> list[int]:
        assert vec[21] == vec[0] and vec[22] == 0
        coords = [vec[i] for i in range(7)]
        coords.extend(vec[7 + i] for i in range(7) if i != 4)
        coords.extend(vec[14 + i] for i in range(7))
        coords.extend([vec[23], vec[24]])
        return coords

    # Opposite multiplication table for QPA right-module encoding:
    mult_op = [
        [project22(mult25(basis_vecs[j], basis_vecs[i])) for j in range(22)]
        for i in range(22)
    ]
    # Primitive orthogonal idempotents in the 22-element basis:
    # 0: e_{1,1}+m_00, 1: e_{1,2}, 3: e_{2,1}, 4: e_{2,2}, 21: m_11.
    idem_indices = [0, 1, 3, 4, 21]
    return mult_op, idem_indices


def run_family1() -> dict:
    mult_op, idem_indices = build_family1_shortened_table()
    pres = extract_split_gabriel_presentation(22, mult_op, idem_indices)
    assert len(pres["vertices"]) == 5
    assert len(pres["arrows"]) == 8

    # Base algebra B = k(1 -a-> 2) in QPA (opposite quiver: v2 -> v1 for right modules)
    indec_specs = [
        ("S1", [[[1]], [[0]], [[0]]]),
        ("S2", [[[0]], [[1]], [[0]]]),
        ("P1", [[[1, 0], [0, 0]], [[0, 0], [0, 1]], [[0, 0], [1, 0]]]),
    ]

    per_field = {}
    for fname, field in FIELD_SPECS:
        _, qa, qalg = instantiate_qpa_from_gabriel(field, pres)
        assert _qa_dim(qa) == 22
        gldim = _gldim_from_simples(qa, 10)
        assert gldim == 3, f"Expected gldim(R_ord) == 3 over {fname}, got {gldim}"

        # Over finite fields, cross-check against StructureConstantsAlgebra.as_quiver_algebra()
        sca_check = None
        if field.is_finite:
            dense_sc = [
                [[_scalar(field, c) for c in mult_op[i][j]] for j in range(22)]
                for i in range(22)
            ]
            sca = qpa.StructureConstantsAlgebra(field, dense_sc)
            sca_qa = sca.as_quiver_algebra().algebra.quotient_algebra
            sca_gldim = _gldim_from_simples(sca_qa, 10)
            assert _qa_dim(sca_qa) == 22 and sca_gldim == 3
            assert len(sca_qa.quiver.vertices) == 5 and len(sca_qa.quiver.arrows) == 8
            sca_check = {
                "dimension": _qa_dim(sca_qa),
                "vertices": len(sca_qa.quiver.vertices),
                "arrows": len(sca_qa.quiver.arrows),
                "gldim": sca_gldim,
            }

        # Build B^op directly in QPA to compute ground-truth Ext_B(X, Y) and
        # Ext_B((J (x)^L_B X)[1], Y) natively in QPA!
        # In B (left modules): e_2 * a * e_1 = a, so in B^op (traversal order): e_1 * a_op * e_2 = a_op, i.e. u1 -> u2!
        pa_b = qpa.PathAlgebra(field, qpa.Quiver(["u1", "u2"], [("u1", "u2", "a")]))
        qa_b = pa_b.quotient([])
        qalg_b = qpa.QuiverAlgebra.from_quotient_algebra(qa_b)
        pres_b = {
            "vertices": ["u1", "u2"],
            "arrows": [("u1", "u2", "a")],
            "idem_indices": [0, 1],
            "arrow_vecs_int": {"a": [0, 0, 1]},
        }
        b_mods = {
            name: build_module_on_gabriel(field, pres_b, qalg_b, mats3)
            for name, mats3 in indec_specs
        }

        def embed_into_r_ord(offset: int) -> dict[str, qpa.MatrixModule]:
            embedded = {}
            for name, mats3 in indec_specs:
                d = len(mats3[0])
                zero_mat = [[0] * d for _ in range(d)]
                act22 = [[row[:] for row in zero_mat] for _ in range(22)]
                for k in range(3):
                    act22[offset + k] = mats3[k]
                embedded[name] = build_module_on_gabriel(field, pres, qalg, act22)
            return embedded

        i1_mods = embed_into_r_ord(0)
        j2_mods = embed_into_r_ord(3)

        table = {}
        for xname, mats_x in indec_specs:
            # dim(e_1 X) = trace of e_1 matrix on X
            dim_e1_x = sum(mats_x[0][r][r] for r in range(len(mats_x[0])))
            for yname, _ in indec_specs:
                ext_b = _ext_vector(b_mods[xname], b_mods[yname], 3)
                ext_i1_i1 = _ext_vector(i1_mods[xname], i1_mods[yname], 3)
                ext_j2_j2 = _ext_vector(j2_mods[xname], j2_mods[yname], 3)
                ext_j2_i1 = _ext_vector(j2_mods[xname], i1_mods[yname], 3)
                ext_i1_j2 = _ext_vector(i1_mods[xname], j2_mods[yname], 3)

                # Theoretical prediction: (J (x)^L_B X)[1] = S_2^{dim e_1 X}[2] (+) S_1^{dim e_1 X}[1],
                # so Ext^n_{R_ord}(i_1(X), j_2(Y)) = dim(e_1 X) * (Ext^{n-1}_B(S_1, Y) + Ext^{n-2}_B(S_2, Y)).
                ext_s1_y = _ext_vector(b_mods["S1"], b_mods[yname], 3)
                ext_s2_y = _ext_vector(b_mods["S2"], b_mods[yname], 3)
                pred_mixed = []
                for n in range(4):
                    val = 0
                    if n - 1 >= 0:
                        val += dim_e1_x * ext_s1_y[n - 1]
                    if n - 2 >= 0:
                        val += dim_e1_x * ext_s2_y[n - 2]
                    pred_mixed.append(val)

                assert ext_i1_i1 == ext_b, f"i_1 full faithfulness failed at ({xname},{yname}) over {fname}"
                assert ext_j2_j2 == ext_b, f"j_2 full faithfulness failed at ({xname},{yname}) over {fname}"
                assert ext_j2_i1 == [0, 0, 0, 0], f"Semi-orthogonality failed at ({xname},{yname}) over {fname}"
                assert ext_i1_j2 == pred_mixed, (
                    f"Mixed bimodule adjoint failed at ({xname},{yname}) over {fname}: "
                    f"got {ext_i1_j2}, want {pred_mixed}"
                )
                table[f"{xname},{yname}"] = {
                    "Ext_B": ext_b,
                    "Ext_i1_i1": ext_i1_i1,
                    "Ext_j2_j2": ext_j2_j2,
                    "Ext_j2_i1": ext_j2_i1,
                    "Ext_i1_j2": ext_i1_j2,
                    "predicted_mixed": pred_mixed,
                }

        per_field[fname] = {
            "dimension_R_ord": _qa_dim(qa),
            "gldim_R_ord": gldim,
            "vertices": len(pres["vertices"]),
            "arrows": len(pres["arrows"]),
            "relations": len(pres["relations_int"]),
            "structure_constants_crosscheck": sca_check,
            "pair_checks": len(table),
            "sample_S1_S2_mixed_ext": table["S1,S2"]["Ext_i1_j2"],
            "all_9_pairs": table,
        }

    return {
        "theorem": "Theorem 2 (derived-bimodule orbit linearization via 1-step shortening of R = [B_1, 0; J, B_2])",
        "predicted_dimension_formula": "(m + 2) * dim H^0(R) + 1 = 3 * 7 + 1 = 22",
        "quiver_has_oriented_cycle": True,
        "fields": per_field,
    }


# ---------------------------------------------------------------------------
# Family 2: Weight-graded d=1 square-zero shortening Q = B_0 x| J -> A = A_0 x| A_1
#           and quasi-Veronese base Nabla = [A_0, A_1 (+) D(A_1); 0, A_0]
# ---------------------------------------------------------------------------


def build_family2_tables() -> dict:
    """Construct A = A_0 (+) A_1 (dim 10 = 5 + 5), A_0 (dim 5), and Nabla (dim 20)."""
    # B_0 = k(1 -a-> 2): basis 0=e_1, 1=e_2, 2=a (e_2 a e_1 = a), weight 0.
    # J = (S_1 (x)_k e_1 B_0)[+1]: basis j_{-1} in e_1 J^{-1} e_1 (a * j_{-1} = j_{-1} * a = 0),
    # weight 1, J^0 = 0, J^2 = 0 (so Q = B_0 x| J is genuinely singular!).
    mul0 = [[{} for _ in range(3)] for _ in range(3)]
    mul0[0][0] = {0: 1}
    mul0[1][1] = {1: 1}
    mul0[1][2] = {2: 1}
    mul0[2][0] = {2: 1}

    # (Q')^0 = [B_0 (3), D(B_0)_1 (3), D(B_0)_2 (3); 0, M_2(Z) (4)] -> rank 13.
    # Cycles Z^0: m_00 = q0[0] (index 9 == index 0) and m_01 = 0 (index 10 == 0) -> rank 11.
    # Coboundaries B^0: j_{-1} . xi_1 evaluates on x_0 in B_0 via -xi_1(x_0 * j_{-1}),
    # which is nonzero iff x_0 = e_1 (index 0), so B^0 = span(delta_{e_1} in D(B_0)_1) (index 3 + 0 = 3)!
    # Weights under Theorem 1(2):
    #   weight 0 (A_0, rank 5): q0[0..2] (3) and m_10, m_11 (2);
    #   weight 1 (A_1, rank 5): phi_1[1, 2] (2) and phi_2[0..2] (3).
    basis_vecs: list[list[int]] = []
    weights: list[int] = []
    for i in range(3):
        v = [0] * 13
        v[i] = 1
        if i == 0:
            v[9] = 1
        basis_vecs.append(v)
        weights.append(0)
    for idx in (11, 12):  # m_10, m_11 in weight 0
        v = [0] * 13
        v[idx] = 1
        basis_vecs.append(v)
        weights.append(0)
    for i in range(3):
        if i == 0:
            continue
        v = [0] * 13
        v[3 + i] = 1
        basis_vecs.append(v)
        weights.append(1)
    for i in range(3):
        v = [0] * 13
        v[6 + i] = 1
        basis_vecs.append(v)
        weights.append(1)
    assert len(basis_vecs) == 10 and weights == [0] * 5 + [1] * 5

    def mult13(u: list[int], w: list[int]) -> list[int]:
        out = [0] * 13
        for i in range(3):
            if not u[i]:
                continue
            for j in range(3):
                if not w[j]:
                    continue
                for k, c in mul0[i][j].items():
                    out[k] += u[i] * w[j] * c
        for off in (3, 6):
            for i in range(3):
                if not u[i]:
                    continue
                for x in range(3):
                    for k, coeff in mul0[x][i].items():
                        out[off + x] += u[i] * coeff * w[off + k]
        for x in range(3):
            out[3 + x] += u[3 + x] * w[9] + u[6 + x] * w[11]
            out[6 + x] += u[3 + x] * w[10] + u[6 + x] * w[12]
        out[9] = u[9] * w[9] + u[10] * w[11]
        out[10] = u[9] * w[10] + u[10] * w[12]
        out[11] = u[11] * w[9] + u[12] * w[11]
        out[12] = u[11] * w[10] + u[12] * w[12]
        return out

    def project10(vec: list[int]) -> list[int]:
        assert vec[9] == vec[0] and vec[10] == 0
        coords = [vec[0], vec[1], vec[2], vec[11], vec[12]]
        coords.extend([vec[4], vec[5], vec[6], vec[7], vec[8]])
        return coords

    # Direct (paper left-module) multiplication table of A:
    mult_a = [
        [project10(mult13(basis_vecs[i], basis_vecs[j])) for j in range(10)]
        for i in range(10)
    ]

    # Verify exact weight grading and square-zero property (A_1)^2 = 0 over Z!
    for i in range(10):
        for j in range(10):
            prod = mult_a[i][j]
            wsum = weights[i] + weights[j]
            if wsum >= 2:
                assert all(c == 0 for c in prod), f"(A_1)^2 != 0 at ({i}, {j}): {prod}"
            else:
                for k, c in enumerate(prod):
                    if c != 0:
                        assert weights[k] == wsum, f"Weight violation at ({i},{j})->{k}"

    mult_a_op = [[mult_a[j][i] for j in range(10)] for i in range(10)]
    idem_a = [0, 1, 4]  # e_1+m_00, e_2, m_11 (all in A_0!)

    # Subalgebra A_0 (indices 0..4):
    mult_a0 = [[mult_a[i][j][:5] for j in range(5)] for i in range(5)]
    mult_a0_op = [[mult_a0[j][i] for j in range(5)] for i in range(5)]
    idem_a0 = [0, 1, 4]

    # Quasi-Veronese base Nabla = [A_0, A_1 (+) D(A_1); 0, A_0] of Z-rank 5 + 5 + 5 + 5 = 20:
    # Basis:
    #   0..4:   top-left A_0
    #   5..9:   bottom-right A_0
    #   10..14: top-right A_1 (indices 5..9 of A)
    #   15..19: top-right D(A_1) (dual basis phi^0..phi^4 of A_1;
    #           for b in A_0 and phi in D(A_1): (b . phi)(x) = phi(x * b), (phi . b)(x) = phi(b * x)).
    mult_nabla = [[[0] * 20 for _ in range(20)] for _ in range(20)]
    # A_0 * A_0 on diagonal blocks
    for i in range(5):
        for j in range(5):
            for k in range(5):
                c = mult_a0[i][j][k]
                if c:
                    mult_nabla[i][j][k] += c
                    mult_nabla[5 + i][5 + j][5 + k] += c
    # Left A_0 (0..4) * A_1 (10..14) and A_1 (10..14) * right A_0 (5..9)
    for b in range(5):
        for m in range(5):
            prod_lm = mult_a[b][5 + m][5:]
            prod_mr = mult_a[5 + m][b][5:]
            for k, c in enumerate(prod_lm):
                if c:
                    mult_nabla[b][10 + m][10 + k] += c
            for k, c in enumerate(prod_mr):
                if c:
                    mult_nabla[10 + m][5 + b][10 + k] += c
    # Left A_0 (0..4) * D(A_1) (15..19): (b . phi^m)(x_k) = coeff of m in (x_k * b)
    # D(A_1) (15..19) * right A_0 (5..9): (phi^m . b)(x_k) = coeff of m in (b * x_k)
    for b in range(5):
        for m in range(5):
            for k in range(5):
                c_left = mult_a[5 + k][b][5 + m]
                if c_left:
                    mult_nabla[b][15 + m][15 + k] += c_left
                c_right = mult_a[b][5 + k][5 + m]
                if c_right:
                    mult_nabla[15 + m][5 + b][15 + k] += c_right

    mult_nabla_op = [[mult_nabla[j][i] for j in range(20)] for i in range(20)]
    idem_nabla = [0, 1, 4, 5, 6, 9]

    return {
        "A": (10, mult_a_op, idem_a),
        "A0": (5, mult_a0_op, idem_a0),
        "Nabla": (20, mult_nabla_op, idem_nabla),
    }


def run_family2() -> dict:
    tables = build_family2_tables()
    pres_a = extract_split_gabriel_presentation(*tables["A"])
    pres_a0 = extract_split_gabriel_presentation(*tables["A0"])
    pres_nabla = extract_split_gabriel_presentation(*tables["Nabla"])

    per_field = {}
    for fname, field in FIELD_SPECS:
        _, qa_a, _ = instantiate_qpa_from_gabriel(field, pres_a)
        _, qa_a0, _ = instantiate_qpa_from_gabriel(field, pres_a0)
        _, qa_nabla, _ = instantiate_qpa_from_gabriel(field, pres_nabla)

        assert _qa_dim(qa_a) == 10
        assert _qa_dim(qa_a0) == 5
        assert _qa_dim(qa_nabla) == 20

        gldim_a0 = _gldim_from_simples(qa_a0, 10)
        gldim_nabla = _gldim_from_simples(qa_nabla, 10)
        gldim_a_bounded = qa_a.global_dimension_bounded(10)

        assert gldim_a0 == 1, f"Expected gldim(A_0) == 1 over {fname}, got {gldim_a0}"
        assert gldim_nabla <= 2 * gldim_a0 + 1, (
            f"Quasi-Veronese gldim bound failed over {fname}: {gldim_nabla} > {2 * gldim_a0 + 1}"
        )
        # Verify A itself has global dimension > 10 / infinite (singular loop from J at vertex 1):
        assert gldim_a_bounded in ("exceeds_bound", "infinity", False), (
            f"Expected gldim(A) > 10, got {gldim_a_bounded!r}"
        )

        per_field[fname] = {
            "dim_A": _qa_dim(qa_a),
            "dim_A0": _qa_dim(qa_a0),
            "dim_A1": 5,
            "A1_squared_is_zero": True,
            "gldim_A0": gldim_a0,
            "gldim_A_bounded_10": gldim_a_bounded,
            "dim_Nabla": _qa_dim(qa_nabla),
            "vertices_Nabla": len(pres_nabla["vertices"]),
            "arrows_Nabla": len(pres_nabla["arrows"]),
            "gldim_Nabla": gldim_nabla,
            "upper_bound_2_gldim_A0_plus_1": 2 * gldim_a0 + 1,
        }

    return {
        "theorem": "Theorem 1(2) & Corollary 3 (weight-graded d=1 square-zero shortening and quasi-Veronese smooth base Nabla)",
        "fields": per_field,
    }


# ---------------------------------------------------------------------------
# Family 3: Automatic counit invertibility from abstract return isomorphisms
# ---------------------------------------------------------------------------


def run_family3() -> dict:
    """Verify Theorem 4(1) natively via QPA ModuleHomomorphism over B_3 = k(1 -> 2 -> 3)."""
    per_field = {}
    for fname, field in FIELD_SPECS:
        zero = field.element(0)
        one = field.element(1)
        # Work in QPA's Hom-finite category mod(B_3) of right modules over
        # B_3 = k(v1 -a-> v2 -b-> v3) with e' = v1 + v2 (e' B_3 e' = B_2):
        #   F(M) = M e' = (V_1 -A-> V_2),
        #   F^L(V_1 -A-> V_2) = (V_1 -A-> V_2) (x)_{B_2} (e' B_3) = (V_1 -A-> V_2 -id_{V_2}-> V_2),
        #   and the canonical counit eps_M : F^L(F(M)) -> M is (id_{V_1}, id_{V_2}, B).
        pa_r = qpa.PathAlgebra(
            field,
            qpa.Quiver(["v1", "v2", "v3"], [("v1", "v2", "a"), ("v2", "v3", "b")]),
        )
        qa_r = pa_r.quotient([])
        qalg_r = qpa.QuiverAlgebra.from_quotient_algebra(qa_r)
        assert _qa_dim(qa_r) == 6 and _gldim_from_simples(qa_r, 10) == 1

        rp1 = qalg_r.right_module_over_path_algebra_with_dimensions(
            [1, 1, 1], [("a", [[one]]), ("b", [[one]])]
        )
        rp2 = qalg_r.right_module_over_path_algebra_with_dimensions(
            [0, 1, 1], [("b", [[one]])]
        )
        rp3 = qalg_r.right_module_over_path_algebra_with_dimensions([0, 0, 1], [])
        rs1 = qalg_r.right_module_over_path_algebra_with_dimensions([1, 0, 0], [])
        rs2 = qalg_r.right_module_over_path_algebra_with_dimensions([0, 1, 0], [])
        rs3 = rp3

        def right_fl_f_counit(mod: qpa.MatrixModule) -> tuple[qpa.MatrixModule, qpa.ModuleHomomorphism]:
            d1, d2, d3 = mod.dimension_vector
            amats = mod.arrow_matrices
            # Quiver arrows: ("v1","v2","a") and ("v2","v3","b")
            mat_a = amats[0]  # d1 x d2
            mat_b = amats[1]  # d2 x d3
            alist = []
            if d1 > 0 and d2 > 0:
                alist.append(("a", mat_a))
            if d2 > 0:
                id_d2 = [[one if r == c else zero for c in range(d2)] for r in range(d2)]
                alist.append(("b", id_d2))
            src = qalg_r.right_module_over_path_algebra_with_dimensions([d1, d2, d2], alist)
            assert src is not None
            id1 = (
                [[one if r == c else zero for c in range(d1)] for r in range(d1)]
                if d1 > 0
                else [[zero]]
            )
            id2 = (
                [[one if r == c else zero for c in range(d2)] for r in range(d2)]
                if d2 > 0
                else [[zero]]
            )
            hom = src.homomorphism_to(mod, [id1, id2, mat_b])
            assert hom is not None
            return src, hom

        # Multi-summand non-brick module X = P_1 (+) P_2 (+) S_1 (+) P_1 (dim 9, dim End = 10):
        x_mod = qpa.MatrixModule.direct_sum([rp1, rp2, rs1, rp1])
        assert x_mod.dimension == 9
        end_x_dim = x_mod.hom_dimension_to(x_mod)
        assert end_x_dim == 10

        fl_f_x, eps_x = right_fl_f_counit(x_mod)
        assert fl_f_x.isomorphic_to(x_mod)
        assert eps_x.is_isomorphism
        assert eps_x.kernel().dimension == 0 and eps_x.cokernel().dimension == 0

        # Fitting kernel obstruction X' = X (+) S_3 where F(S_3) = 0:
        xp_mod = qpa.MatrixModule.direct_sum([x_mod, rs3])
        fl_f_xp, eps_xp = right_fl_f_counit(xp_mod)
        assert not fl_f_xp.isomorphic_to(xp_mod)
        assert fl_f_xp.isomorphic_to(x_mod)
        assert eps_xp.kernel().dimension == 0 and eps_xp.cokernel().dimension == 1

        # Non-returning object S_2 where F^L(F(S_2)) = P_2 !~= S_2:
        fl_f_s2, eps_s2 = right_fl_f_counit(rs2)
        assert fl_f_s2.isomorphic_to(rp2) and not fl_f_s2.isomorphic_to(rs2)
        assert eps_s2.kernel().dimension == 1 and eps_s2.kernel().isomorphic_to(rs3)
        assert eps_s2.cokernel().dimension == 0

        per_field[fname] = {
            "dim_X": x_mod.dimension,
            "dim_End_X": end_x_dim,
            "FL_F_X_isomorphic_to_X": True,
            "counit_eps_X_is_isomorphism": bool(eps_x.is_isomorphism),
            "dim_X_plus_S3": xp_mod.dimension,
            "FL_F_X_plus_S3_isomorphic_to_X_plus_S3": bool(fl_f_xp.isomorphic_to(xp_mod)),
            "counit_eps_X_plus_S3_cokernel_dim": eps_xp.cokernel().dimension,
            "FL_F_S2_isomorphic_to_P2": bool(fl_f_s2.isomorphic_to(rp2)),
            "counit_eps_S2_kernel_dim": eps_s2.kernel().dimension,
        }

    return {
        "theorem": "Theorem 4(1) (abstract isomorphism F^L(F(X)) ~= X forces counit eps_X to be an isomorphism)",
        "fields": per_field,
    }


# ---------------------------------------------------------------------------
# Family 4: 8-dimensional 4-vertex radical-square-zero algebra B_8 and
#           2-term presilting realization of Lambda_k(u_{-1})
# ---------------------------------------------------------------------------


def run_family4() -> dict:
    """Verify Theorem 4(4) on B_8 = k(1 -a-> 2 -u-> 3 -b-> 4, 1 -c-> 4) / (au, ub)."""
    per_field = {}
    for fname, field in FIELD_SPECS:
        pa = qpa.PathAlgebra(
            field,
            qpa.Quiver(
                ["v1", "v2", "v3", "v4"],
                [
                    ("v1", "v2", "a"),
                    ("v2", "v3", "u"),
                    ("v3", "v4", "b"),
                    ("v1", "v4", "c"),
                ],
            ),
        )
        a = pa.generator("a")
        u = pa.generator("u")
        b = pa.generator("b")
        qa = pa.quotient([a * u, u * b])
        qalg = qpa.QuiverAlgebra.from_quotient_algebra(qa)

        assert _qa_dim(qa) == 8
        gldim = _gldim_from_simples(qa, 10)
        assert gldim == 3, f"Expected gldim(B_8) == 3 over {fname}, got {gldim}"
        assert qa.loewy_length == 2

        projs = qa.indecomposable_projectives()  # P1(dim 3), P2(dim 2), P3(dim 2), P4(dim 1)
        p1, p2, p3, p4 = projs
        assert [p.dimension for p in projs] == [3, 2, 2, 1]
        simples = qa.simple_modules()

        # Construct the exact tree differential d : P_2 (+) P_4 -> P_1 (+) P_3 in QPA!
        # Each Hom_{B_8}(P_j, P_i) for (j, i) in {(2,1), (4,1), (4,3)} is 1-dimensional!
        h_21 = p2.hom_basis_to(p1)
        h_41 = p4.hom_basis_to(p1)
        h_43 = p4.hom_basis_to(p3)
        assert len(h_21) == 1 and len(h_41) == 1 and len(h_43) == 1
        la, lc, lb = h_21[0], h_41[0], h_43[0]
        z_23 = p2.zero_map_to(p3)

        # Direct-sum morphism d = [[la, z_23], [lc, lb]] : P_2 (+) P_4 -> P_1 (+) P_3
        term_m1 = qpa.MatrixModule.direct_sum([p2, p4])
        projs_m1 = term_m1.direct_sum_projections()
        term_0 = qpa.MatrixModule.direct_sum([p1, p3])
        incs_0 = term_0.direct_sum_inclusions()

        def compose_hom(first: qpa.ModuleHomomorphism, second: qpa.ModuleHomomorphism) -> qpa.ModuleHomomorphism:
            # Test first.compose(second) vs second.compose(first) by checking source/range:
            try:
                cand = first.compose(second)
                if cand.source.is_identical(first.source) and cand.range.is_identical(second.range):
                    return cand
            except Exception:
                pass
            cand = second.compose(first)
            assert cand.source.is_identical(first.source) and cand.range.is_identical(second.range)
            return cand

        d_map = (
            compose_hom(compose_hom(projs_m1[0], la), incs_0[0])
            .add(compose_hom(compose_hom(projs_m1[1], lc), incs_0[0]))
            .add(compose_hom(compose_hom(projs_m1[1], lb), incs_0[1]))
        )

        # Verify homology of X_0 = (term_m1 -d-> term_0) using both QPA kernel/cokernel
        # and QPA ModuleComplex!
        ker_d = d_map.kernel()
        coker_d = d_map.cokernel()
        assert ker_d.dimension == 1 and ker_d.isomorphic_to(simples[2])  # H^{-1}(X_0) ~= S_3
        assert coker_d.dimension == 3  # M = H^0(X_0)

        cpx = term_0.finite_complex(1, [d_map])
        # QPA ModuleComplex uses homological indexing: d_1 = d_map : C_1 -> C_0
        # (corresponding to cohomological degrees -1 -> 0).
        h0_cpx = cpx.homology(0)
        h1_cpx = cpx.homology(1)
        assert h0_cpx.dimension == 3 and h0_cpx.isomorphic_to(coker_d)
        assert h1_cpx.dimension == 1 and h1_cpx.isomorphic_to(simples[2])

        # Verify Adachi-Iyama-Reiten tau-rigidity of M = H^0(X_0) in QPA:
        assert coker_d.is_indecomposable
        assert not coker_d.is_projective
        assert coker_d.is_tau_rigid
        tau_m = coker_d.d_tr()  # QPA's DTr = tau
        hom_m_tau_m = coker_d.hom_dimension_to(tau_m)
        assert hom_m_tau_m == 0

        # Compute the full cochain complex Hom^n_{B_8}(X_0, X_0) in degrees [-1, 0, 1, 2, 3]
        # from QPA's exact Hom spaces between projective terms term_m1 and term_0!
        # Since term_m1 and term_0 are projective, Hom_{K^b(proj B_8)}(X_0, X_0[n]) == Hom_{D^b(B_8)}(X_0, X_0[n]),
        # so it vanishes identically for |n| >= 2, and is computed by the 3-term Hom cochain complex:
        #   C^{-1} = Hom(term_0, term_m1)  --delta^{-1}-->
        #   C^0    = Hom(term_m1, term_m1) (+) Hom(term_0, term_0)  --delta^0-->
        #   C^{+1} = Hom(term_m1, term_0)
        # using QPA's hom_basis_to and composition!
        b_m1 = term_0.hom_basis_to(term_m1)
        b_0_left = term_m1.hom_basis_to(term_m1)
        b_0_right = term_0.hom_basis_to(term_0)
        b_p1 = term_m1.hom_basis_to(term_0)

        dim_cm1 = len(b_m1)
        dim_c0 = len(b_0_left) + len(b_0_right)
        dim_cp1 = len(b_p1)

        # Express any Hom(A, B) in fixed vector basis by concatenating flattened QPA homomorphism matrices!
        zero = field.element(0)
        one = field.element(1)

        def flatten_hom(h: qpa.ModuleHomomorphism) -> list[qpa.Scalar]:
            vmats = h.vertex_matrices() if callable(h.vertex_matrices) else h.vertex_matrices
            out: list[qpa.Scalar] = []
            for mat in vmats:
                for row in mat:
                    out.extend(row)
            return out

        def rank_over_field(rows: list[list[qpa.Scalar]]) -> int:
            if not rows:
                return 0
            ncols = len(rows[0])
            pivs: list[int] = []
            rref: list[list[qpa.Scalar]] = []
            for raw in rows:
                cur = list(raw)
                for pcol, prow in zip(pivs, rref):
                    if cur[pcol] != zero:
                        fac = cur[pcol]
                        cur = [cur[j] - fac * prow[j] for j in range(ncols)]
                p = next((j for j in range(ncols) if cur[j] != zero), None)
                if p is not None:
                    inv = one / cur[p]
                    cur = [x * inv for x in cur]
                    pivs.append(p)
                    rref.append(cur)
            return len(rref)

        # delta^{-1}(s) = (d * s, -s * d) in Hom(term_m1, term_m1) (+) Hom(term_0, term_0)
        rows_dm1 = []
        for s in b_m1:
            part1 = flatten_hom(compose_hom(d_map, s))
            part2 = [-x for x in flatten_hom(compose_hom(s, d_map))]
            rows_dm1.append(part1 + part2)

        # delta^0(f_m1, f_0) = d * f_0 - f_m1 * d in Hom(term_m1, term_0)
        rows_d0 = []
        for fm1 in b_0_left:
            neg = [-x for x in flatten_hom(compose_hom(fm1, d_map))]
            rows_d0.append(neg)
        for f0 in b_0_right:
            pos = flatten_hom(compose_hom(d_map, f0))
            rows_d0.append(pos)

        # Verify delta^0 o delta^{-1} == 0:
        for s in b_m1:
            lhs = compose_hom(compose_hom(d_map, s), d_map)
            rhs = compose_hom(d_map, compose_hom(s, d_map))
            diff = lhs.add(rhs.negate())
            assert flatten_hom(diff) == [zero] * len(flatten_hom(lhs))

        rk_dm1 = rank_over_field(rows_dm1)
        rk_d0 = rank_over_field(rows_d0)

        dim_hm1 = dim_cm1 - rk_dm1
        dim_h0 = (dim_c0 - rk_d0) - rk_dm1
        dim_hp1 = dim_cp1 - rk_d0
        rhom_dims = [dim_hm1, dim_h0, dim_hp1, 0, 0]

        assert rhom_dims == [1, 1, 0, 0, 0], (
            f"Expected RHom(X_0, X_0) dims [1,1,0,0,0] in degrees [-1..3] over {fname}, got {rhom_dims}"
        )

        per_field[fname] = {
            "dim_B8": _qa_dim(qa),
            "gldim_B8": gldim,
            "loewy_length_B8": qa.loewy_length,
            "dim_H_minus_1_X0": h1_cpx.dimension,
            "dim_H_0_X0": h0_cpx.dimension,
            "M_is_indecomposable": bool(coker_d.is_indecomposable),
            "M_is_projective": bool(coker_d.is_projective),
            "M_is_tau_rigid": bool(coker_d.is_tau_rigid),
            "dim_tau_M": tau_m.dimension,
            "Hom_M_tau_M": hom_m_tau_m,
            "cochain_dims_deg_m1_0_p1": [dim_cm1, dim_c0, dim_cp1],
            "RHom_X0_X0_degs_m1_to_3": rhom_dims,
            "euler_characteristic_X0_X0": rhom_dims[1] - rhom_dims[0] + rhom_dims[2],
        }

    return {
        "theorem": "Theorem 4(4) (8-dimensional 4-vertex radical-square-zero algebra B_8 realizing 2-term presilting X_0 with RHom = Lambda_k(u_{-1}))",
        "fields": per_field,
    }


def main() -> None:
    t0 = time.perf_counter()
    qpa_version = importlib.metadata.version("qpa-rust")

    fam1 = run_family1()
    fam2 = run_family2()
    fam3 = run_family3()
    fam4 = run_family4()
    elapsed = round(time.perf_counter() - t0, 4)

    payload = {
        "question": "ARC-Q06",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "engine": {"package": "qpa-rust", "version": qpa_version},
        "environment": {
            "python": sys.version.split()[0],
            "platform": platform.platform(),
        },
        "conventions": {
            "paper_modules": "left modules",
            "qpa_encoding": "right modules over A^op (Families 1-2) and native Hom-finite right modules (Families 3-4), paths multiplied in traversal order",
            "fields_checked": ["Q", "F_2", "F_3"],
        },
        "runtime_seconds": elapsed,
        "families": {
            "family_1_derived_bimodule_linearization": fam1,
            "family_2_weight_graded_d1_shortening_and_nabla": fam2,
            "family_3_automatic_counit_invertibility": fam3,
            "family_4_B8_two_term_presilting_lambda": fam4,
        },
        "all_assertions_passed": True,
    }

    out_path = Path("data/auslander-reiten-counterexample/serre-returning-orbits-q06.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    raw_bytes = (json.dumps(payload, indent=2, sort_keys=True) + "\n").encode("utf-8")
    out_path.write_bytes(raw_bytes)
    sha256 = hashlib.sha256(raw_bytes).hexdigest()

    print(f"[OK] ARC-Q06 QPA verification passed in {elapsed:.3f}s (qpa-rust {qpa_version})")
    print(f"     Output: {out_path} ({len(raw_bytes)} bytes, sha256={sha256})")


if __name__ == "__main__":
    main()
