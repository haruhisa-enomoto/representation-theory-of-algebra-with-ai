"""Codim-1 LL<=2 tower test (claim-21 follow-up).

Over b = 1 hosts the combined Euler filter (claim 21) confines rigid
LL<=2 modules to direct sums of the UNIQUE indecomposable 3-Kronecker
representations at the real Schur roots (8,3), (21,8), (55,21), ...
(and their duals (3,8), ... over the op-host).  For a root rep Q with
dim vector (T, r) the Tits form gives T^2 - (3T - r)r = 1 exactly, so

    rigid over the host  <=>  U_Q socle-tight (dim U_Q*V = bT = T)
                              AND  S(Omega Q, Q) = 0,

where U_Q = ker(V^T -> rad Q) and S(X, Y) is the compatible-pair
space {(f0: top X -> top Y, f1: rad X -> rad Y): f1 L^X_g = L^Y_g f0}.

This script (1) builds the root reps by BGP reflection functors
(tau = S1+ S2+, dims checked against the Coxeter matrix [[8,-3],[3,-1]]
and brick condition dim S(Q,Q) = 1), (2) for each of the 7 open
codim-1 hosts and each op-host runs the two criteria and the exact
prediction ext1 = u'r + dim S(Omega Q, Q) + dim S(Q, Q) - T^2, and
(3) cross-checks ext1 against qpa.  Any host with ext1 = 0 is a
LOUD alarm (potential counterexample route).
"""

import importlib.util
import json
import time
from pathlib import Path

import qpa

_here = Path(__file__).parent
_spec = importlib.util.spec_from_file_location(
    "hunt", _here / "three-loop-subspace-local-hunt-python-qpa.py")
_hunt = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_hunt)

CODIM1_OPEN = [0x001, 0x002, 0x00a, 0x00b, 0x00c, 0x013, 0x014]
GENS = ["x", "y", "z"]


# ---------- GF(2) matrix helpers (lists of lists of 0/1) ----------

def kernel_basis(A, width):
    """Basis of ker(A) for A over GF(2) with `width` columns."""
    if not A:
        return [[1 if i == j else 0 for i in range(width)]
                for j in range(width)]
    return _hunt.kernel_basis_gf2([row[:] for row in A], width)


def rank(A, width):
    return width - len(kernel_basis(A, width))


# ---------- BGP reflections for the 3-Kronecker quiver ----------

def reflect(maps_in, s):
    """One sink reflection: input = rep given by 3 maps
    L_g: source k^s -> sink k^t (matrices t x s, possibly t = 0).
    Output: the 3 maps of the reflected rep: K -> k^s with
    K = ker(ev: (k^s)^3 -> k^t), map g = projection onto the
    g-block.  Returns (new_maps, dim K)."""
    t = len(maps_in[0])
    ev = [[0] * (3 * s) for _ in range(t)]
    for g, L in enumerate(maps_in):
        for i in range(t):
            for j in range(s):
                ev[i][g * s + j] = L[i][j]
    ker = kernel_basis(ev, 3 * s)   # vectors of length 3s
    q = len(ker)
    new_maps = []
    for g in range(3):
        # map K -> k^s: v |-> g-block of v; matrix s x q,
        # columns = images of kernel basis vectors
        L = [[ker[c][g * s + i] for c in range(q)] for i in range(s)]
        new_maps.append(L)
    return new_maps, q


def tau_step(T, r, maps):
    """One Coxeter step tau: (T, r) -> (3T - r, T); maps r x T in,
    (new r) x (new T) out."""
    maps2, q2 = reflect(maps, T)
    assert q2 == 3 * T - r, (T, r, q2)
    maps3, q3 = reflect(maps2, q2)
    assert q3 == 3 * q2 - T, (T, r, q3)
    return q3, q2, maps3


def tau_tower():
    """The root reps (8,3) = tau(1,0) and (21,8) = tau(3,1), each
    with maps L_g of shape r x T."""
    out = []
    out.append(tau_step(1, 0, [[], [], []]))
    covec = [[[1 if j == g else 0 for j in range(3)]]
             for g in range(3)]
    out.append(tau_step(3, 1, covec))
    return out


def s_space_dim(topX, radX, LX, topY, radY, LY):
    """dim of S = {(f0, f1): f1 LX_g = LY_g f0 for all g}.
    LX_g: radX x topX; LY_g: radY x topY;
    f0: topY x topX; f1: radY x radX (unknowns)."""
    nf0 = topY * topX
    nf1 = radY * radX
    rows = []
    for g in range(3):
        for i in range(radY):
            for j in range(topX):
                row = [0] * (nf0 + nf1)
                # (f1 LX_g)[i][j] = sum_k f1[i][k] LX_g[k][j]
                for k in range(radX):
                    if LX[g][k][j]:
                        row[nf0 + i * radX + k] ^= 1
                # (LY_g f0)[i][j] = sum_k LY_g[i][k] f0[k][j]
                for k in range(topY):
                    if LY[g][i][k]:
                        row[k * topX + j] ^= 1
                rows.append(row)
    return len(kernel_basis(rows, nf0 + nf1))


def host_test(label, forms, T, r, maps, QA, field):
    """Run the slot test for root rep (T, r, maps) over one host."""
    # U = ker(Phi: V^T -> k^r), Phi(e_j tensor e_g) = maps[g][:,j]
    Phi = [[0] * (3 * T) for _ in range(r)]
    for g in range(3):
        for i in range(r):
            for j in range(T):
                Phi[i][3 * j + g] = maps[g][i][j]
    U = kernel_basis(Phi, 3 * T)    # length-3T vectors
    u = len(U)
    assert u == 3 * T - r, (label, T, r, u)
    # w = dim U*V under the host form; b = 1 so W = k per copy:
    # row for (x in U, g): T bits, i-th = mu(v_i, e_g)
    form = [[(forms[0] >> (8 - 3 * i - j)) & 1 for j in range(3)]
            for i in range(3)]
    uv_rows = []
    for x in U:
        for g in range(3):
            row = []
            for i in range(T):
                v = x[3 * i: 3 * i + 3]
                row.append(sum(v[p] & form[p][g] for p in range(3)) & 1)
            uv_rows.append(row)
    w = rank(uv_rows, T)
    socle_tight = (w == T)
    u_prime = u + T - w
    # S(Omega, M): top Omega dim u', rad Omega dim w.
    # L^Omega_g on U-part: x |-> row(x, g) in U*V; on the W-complement
    # part of top Omega: zero.  Coordinates: pick basis of U*V from
    # uv_rows (first independent ones); express rows in it.
    basis_rows = []
    for row in uv_rows:
        if rank(basis_rows + [row], T) > len(basis_rows):
            basis_rows.append(row)
    assert len(basis_rows) == w

    # express each uv_row in that basis (solve small system)
    def coords(row):
        # find c with sum_k c_k basis_rows[k] = row
        A = [[basis_rows[k][i] for k in range(len(basis_rows))]
             for i in range(T)]
        aug = [A[i] + [row[i]] for i in range(T)]
        # eliminate
        piv = []
        rr = 0
        for c in range(len(basis_rows)):
            p = next((i for i in range(rr, T) if aug[i][c]), None)
            if p is None:
                piv.append(None)
                continue
            aug[rr], aug[p] = aug[p], aug[rr]
            for i in range(T):
                if i != rr and aug[i][c]:
                    aug[i] = [a ^ bb for a, bb in
                              zip(aug[i], aug[rr])]
            piv.append(rr)
            rr += 1
        sol = [0] * len(basis_rows)
        for c, p in enumerate(piv):
            if p is not None:
                sol[c] = aug[p][-1]
        return sol
    # top Omega basis: U-part (u vectors) then W-complement (u'-u)
    LOm = [[[0] * u_prime for _ in range(w)] for _ in range(3)]
    for xi in range(u):
        for g in range(3):
            cvec = coords(uv_rows[3 * xi + g])
            for k in range(w):
                LOm[g][k][xi] = cvec[k]
    s_om = s_space_dim(u_prime, w, LOm, T, r, maps)
    s_end = s_space_dim(T, r, maps, T, r, maps)
    ext1_pred = u_prime * r + s_om + s_end - T * T
    # qpa cross-check
    dim = T + r
    zero, one = field.element(0), field.element(1)
    acts = []
    for g in range(3):
        Mg = [[zero] * dim for _ in range(dim)]
        for j in range(T):
            for i in range(r):
                if maps[g][i][j]:
                    Mg[j][T + i] = one
        acts.append((GENS[g], Mg))
    m = QA.right_module_over_path_algebra_with_dimensions([dim], acts)
    assert m is not None, (label, T, r)
    e1 = int(m.ext1(m).dimension)
    status = "RIGID <<< ALARM" if e1 == 0 else "ext1-reject"
    print(f"{label} root ({T},{r}): socle_tight={socle_tight} "
          f"w={w} u'={u_prime} S_om={s_om} S_end={s_end} "
          f"ext1_pred={ext1_pred} ext1_qpa={e1} {status}",
          flush=True)
    assert e1 == ext1_pred, (label, T, r, e1, ext1_pred)
    return {"host": label, "T": T, "r": r, "socle_tight": socle_tight,
            "w": w, "u_prime": u_prime, "S_omega": s_om,
            "S_end": s_end, "ext1": e1}


def main():
    started = time.perf_counter()
    towers = tau_tower()            # (8,3) and (21,8)
    for T, r, maps in towers:
        s_end = s_space_dim(T, r, maps, T, r, maps)
        jk = len(kernel_basis(
            [maps[g][i] for g in range(3) for i in range(r)], T))
        im = rank([[maps[g][i][j] for g in range(3)
                    for j in range(T)] for i in range(r)], 3 * T)
        print(f"root ({T},{r}): brick dim {s_end}, joint kernel "
              f"{jk}, joint image rank {im}", flush=True)
        assert s_end == 1 and jk == 0 and im == r, (T, r)
    results = []
    for v in CODIM1_OPEN:
        vt = 0
        for i in range(3):
            for j in range(3):
                if (v >> (8 - 3 * i - j)) & 1:
                    vt |= 1 << (8 - 3 * j - i)
        for tag, form in (("", v), ("op", vt)):
            label = f"codim1-{v:03x}{tag}"
            field, alg = _hunt.build_host([form])
            QA = qpa.QuiverAlgebra.from_quotient_algebra(alg)
            for T, r, maps in towers:
                results.append(host_test(label, [form], T, r, maps,
                                         QA, field))
    n_rigid = sum(1 for e in results if e["ext1"] == 0)
    print(f"TOWER TOTALS: {len(results)} tests, {n_rigid} rigid "
          f"[{round(time.perf_counter() - started, 1)}s]",
          flush=True)
    out = Path("data/boundedness-counterexample-claude/"
               "three-loop-kronecker-tower.json")
    out.write_text(json.dumps({
        "scan": "codim-1 Kronecker tower slots (8,3), (21,8) + op",
        "results": results,
        "seconds": round(time.perf_counter() - started, 1)},
        indent=1))
    print(f"wrote {out}", flush=True)


if __name__ == "__main__":
    main()
