#!/usr/bin/env python3
"""P-41: Lambda-transport of the RHom-dead horn on the LT profile.

Setting: id(_A A) = 2, quiver LT (loop x at 1, arrows a b : 1 -> 2,
c : 2 -> 1), Loewy <= 4, Cartan [[5,3],[1,1]], soc(_A A) = S(1)^4,
m-matrix [[4,0],[1,9],[0,2]]. Derived in the note (Lemma II19), all
ungraded:

- dim e2 A = 2 (basis e2, c) and c J = 0, so the largest
  vertex-1-supported left submodule is N = J cap e1 A, dim 7 --
  the socle-count kill of the horn is impossible;
- vertex-1-supported modules are Lambda = k[x]/(x^r)-modules;
  soc_Lambda(N) = soc(_A A), so N has uniserial type a partition of
  7 into 4 parts, each <= 3: (3,2,1,1) or (2,2,2,1);
- J e2 = U2 + U1 (uniserial lengths 2, 1) is forced;
- any E in T is P(2)^{3s}/K with K in J e2^{3s} of dim 2s, and
  Hom(E,A) = Ext^1(E,A) = 0 force dim Hom(K, A) = 6s; by the type
  arithmetic this KILLS T outright at N-type (2,2,2,1) and forces
  K = U2^s at N-type (3,2,1,1);
- Ext^2(E, A) = Ext^1(K, A) = s dim Ext^1_A(U2, A) forces
  delta := dim Ext^1_A(U2, A) = 0;
- finally Hom(E,A) = 0 forces the evaluation pairing
  (e2 A)^{3s} -> Hom(K, A) to be injective.

This program computes, per LT anchor, symbolically (no engine):
dim N, the Lambda-type of N, the type of J e2, delta, and (s = 1)
the exhaustive scan of all U2-embeddings K in (J e2)^3 for the
pairing-injectivity — locating which forced condition fails on the
known id-2 locus (T = 0 is a priori there: both sides have id 2).

Scope: all 11 LT anchors (3 GF(2) rows of stratum2, 8 GF(3) rows of
stratum6). Cross-checks per anchor: dim A = 10, arithmetic Cartan =
[[5,3],[1,1]], socle = S(1)^4 supported on vertex-1 paths.

Output: data/gorenstein-symmetry-proof/lt-horn-lambda-transport.json
"""

from __future__ import annotations

import importlib.util
import itertools
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CX = ROOT / "data/gorenstein-symmetry-counterexample"
GP = ROOT / "data/gorenstein-symmetry-proof"
OUT_FILE = GP / "lt-horn-lambda-transport.json"

_spec = importlib.util.spec_from_file_location(
    "p38census",
    ROOT / "experiments/gorenstein-symmetry-proof/chi-integrality-certificates-census.py",
)
p38 = importlib.util.module_from_spec(_spec)
sys.modules["p38census"] = p38
_spec.loader.exec_module(p38)

M_MATRIX = [[4, 0], [1, 9], [0, 2]]
CARTAN = [[5, 3], [1, 1]]


def xor_basis(vectors):
    basis = {}
    for vector in vectors:
        while vector:
            leading = vector.bit_length() - 1
            if leading in basis:
                vector ^= basis[leading]
            else:
                basis[leading] = vector
                break
    return [basis[k] for k in sorted(basis, reverse=True)]


def sorted_paths(arrows, degree):
    comps = p38.paths_of_degree(arrows, degree)
    return sorted(p for paths in comps.values() for p in paths)


def rref(rows, p):
    rows = [list(r) for r in rows if any(x % p for x in r)]
    pivots = []
    r = 0
    ncols = len(rows[0]) if rows else 0
    for c in range(ncols):
        piv = next((i for i in range(r, len(rows)) if rows[i][c] % p), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv = pow(rows[r][c], p - 2, p) if p > 2 else 1
        rows[r] = [(x * inv) % p for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] % p:
                f = rows[i][c]
                rows[i] = [(x - f * y) % p for x, y in zip(rows[i], rows[r])]
        pivots.append(c)
        r += 1
    return rows[:r], pivots


def rank(rows, p):
    return len(rref(rows, p)[0])


class GradedQuotient:
    """A = kQ / I for a stored homogeneous ideal, Loewy 4."""

    def __init__(self, arrows, key, field_p):
        self.p = field_p
        self.arrows = arrows
        self.source = {n: s for n, s, t in arrows}
        self.target = {n: t for n, s, t in arrows}
        self.paths = {d: sorted_paths(arrows, d) for d in (1, 2, 3)}
        self.reduce_table = {}
        for part, degree in zip(key, (2, 3)):
            plist = self.paths[degree]
            index = {q: i for i, q in enumerate(plist)}
            vectors = []
            for comp, members in part:
                cpaths = sorted(p38.paths_of_degree(arrows, degree)[tuple(comp)])
                if field_p == 2:
                    rows = [
                        [mask >> i & 1 for i in range(len(cpaths))]
                        for mask in xor_basis(sorted(set(members) - {0}))
                    ]
                else:
                    rows = [list(r) for r in members]
                for row in rows:
                    vec = [0] * len(plist)
                    for i, c in enumerate(row):
                        vec[index[cpaths[i]]] = c % field_p
                    vectors.append(vec)
            rows, pivots = rref(vectors, field_p)
            table = {}
            nonpiv = [i for i in range(len(plist)) if i not in pivots]
            for q in plist:
                j = index[q]
                if j in pivots:
                    row = rows[pivots.index(j)]
                    table[q] = {
                        plist[i]: (-row[i]) % field_p
                        for i in nonpiv
                        if row[i] % field_p
                    }
                else:
                    table[q] = {q: 1}
            self.reduce_table[degree] = table
        self.basis = [("v", 1), ("v", 2)]
        self.basis += [("p", (n,)) for n, _, _ in sorted(arrows)]
        for d in (2, 3):
            self.basis += [
                ("p", q)
                for q in self.paths[d]
                if self.reduce_table[d][q] == {q: 1}
            ]
        self.dim = len(self.basis)
        self.bindex = {b: i for i, b in enumerate(self.basis)}

    def path_ends(self, b):
        if b[0] == "v":
            return b[1], b[1]
        q = b[1]
        return self.source[q[0]], self.target[q[-1]]

    def mult_basis(self, b1, b2):
        out = [0] * self.dim
        _, t1 = self.path_ends(b1)
        s2, _ = self.path_ends(b2)
        if t1 != s2:
            return out
        if b1[0] == "v":
            out[self.bindex[b2]] = 1
            return out
        if b2[0] == "v":
            out[self.bindex[b1]] = 1
            return out
        q = b1[1] + b2[1]
        if len(q) > 3:
            return out
        table = self.reduce_table[len(q)] if len(q) > 1 else {q: {q: 1}}
        for path, coeff in table[q].items():
            out[self.bindex[("p", path)]] = coeff
        return out

    def mult_vec_basis(self, vec, b2):
        """(vector) * (basis element) as a vector."""
        out = [0] * self.dim
        for i, c in enumerate(vec):
            if c % self.p:
                prod = self.mult_basis(self.basis[i], b2)
                out = [(o + c * q) % self.p for o, q in zip(out, prod)]
        return out

    def mult_basis_vec(self, b1, vec):
        out = [0] * self.dim
        for i, c in enumerate(vec):
            if c % self.p:
                prod = self.mult_basis(b1, self.basis[i])
                out = [(o + c * q) % self.p for o, q in zip(out, prod)]
        return out

    def kernel_basis_of_left_mult(self, elems):
        """Basis of {v in A : b * v = 0 for all b in elems (basis elts)}."""
        rows = []
        for x in elems:
            cols = [self.mult_basis(x, c) for c in self.basis]
            for out_i in range(self.dim):
                rows.append([cols[c][out_i] for c in range(self.dim)])
        rr, piv = rref(rows, self.p)
        free = [i for i in range(self.dim) if i not in piv]
        vecs = []
        for f in free:
            v = [0] * self.dim
            v[f] = 1
            for r, c in zip(rr, piv):
                v[c] = (-r[f]) % self.p
            vecs.append(v)
        return vecs


def lambda_type(A, space):
    """Uniserial type of a vertex-1-supported space under x-action."""
    x = ("p", ("x",))
    layers = []
    current = space
    while current:
        nxt_raw = [A.mult_basis_vec(x, v) for v in current]
        rr, piv = rref(nxt_raw, A.p)
        layers.append(len(rref(current, A.p)[0]) - len(rr))
        current = rr
    # layers[i] = number of summands of length > i; convert to partition
    parts = []
    for i, cnt in enumerate(layers):
        parts += [i + 1] * (cnt - (layers[i + 1] if i + 1 < len(layers) else 0))
    return sorted(parts, reverse=True)


def span_contains(rows, vec, p):
    return rank(rows, p) == rank(rows + [vec], p)


def analyse(field_p, arrows, key, label):
    A = GradedQuotient(arrows, key, field_p)
    assert A.dim == 10, (label, A.dim)
    C = p38.cartan_from_key(arrows, 2, 4, key, f"GF({field_p})")
    assert C == CARTAN, (label, C)
    p = field_p

    arrow_elems = [("p", (n,)) for n, _, _ in arrows]
    soc = A.kernel_basis_of_left_mult(arrow_elems)
    assert len(soc) == 4, (label, len(soc))
    for v in soc:
        for i, c in enumerate(v):
            if c % p:
                assert A.path_ends(A.basis[i])[0] == 1, (label, A.basis[i])

    e2A = [b for b in A.basis if A.path_ends(b)[0] == 2]
    N = A.kernel_basis_of_left_mult(e2A)
    assert len(N) == 7, (label, len(N))
    n_type = lambda_type(A, N)
    assert n_type in ([3, 2, 1, 1], [2, 2, 2, 1]), (label, n_type)

    # J e2 = radical of the left projective Ae2: vertex-1 paths ending at 2
    Je2 = []
    for i, b in enumerate(A.basis):
        if b[0] == "p" and A.path_ends(b) == (1, 2):
            v = [0] * A.dim
            v[i] = 1
            Je2.append(v)
    assert len(Je2) == 3, (label, len(Je2))
    je2_type = lambda_type(A, Je2)
    assert je2_type == [2, 1], (label, je2_type)

    # delta = dim Ext^1_A(U2, A), U2 = Ae1 / M, M = rad(Ae1) minus the
    # length-2 x-chain: M = span{c} + (J^2 cap e1 A e1 part) ... concretely
    # M = span of basis elements ending at 1 of degree >= 2, plus c.
    # Ae1 basis: e1, x, deg-2 (1,1) complement, deg-3 (1,1) complement, c.
    Ae1 = []
    for i, b in enumerate(A.basis):
        if b == ("v", 1) or (b[0] == "p" and A.path_ends(b)[1] == 1):
            v = [0] * A.dim
            v[i] = 1
            Ae1.append((b, v))
    assert len(Ae1) == 6, (label, len(Ae1))
    M = []
    for b, v in Ae1:
        if b == ("p", ("c",)) or (b[0] == "p" and len(b[1]) >= 2):
            M.append((b, v))
    assert len(M) == 4, (label, [b for b, _ in M])
    # check M is a submodule: arrow * m stays in span(M)
    Mrows = [v for _, v in M]
    for arr in arrow_elems:
        for _, v in M:
            w = A.mult_basis_vec(arr, v)
            if any(c % p for c in w):
                assert span_contains(Mrows, w, p), (label, "M not submodule")
    # Hom(M, A): a hom sends each generator of M to A compatibly. M's
    # generators: top M = M / JM. Compute JM, then generators.
    JM_raw = []
    for arr in arrow_elems:
        for _, v in M:
            JM_raw.append(A.mult_basis_vec(arr, v))
    JM, _ = rref(JM_raw, p)
    top_m = len(Mrows) - len(JM)
    # Hom_A(M, A) computed as linear maps f: M -> A with
    # f(arr * m) = arr * f(m); parametrize f by images of a basis of M
    # subject to the linear conditions. Basis of M: Mrows (4 elements).
    # Conditions: for every arrow g and every basis elt m of M:
    # f(g m) = g f(m). Represent f as 4 vectors in A (40 unknowns
    # over GF(p)); g m expands in the M-basis.
    Mrr, Mpiv = rref(Mrows, p)

    def coords_in_M(vec):
        # express vec in the rref basis Mrr (must lie in span)
        v = list(vec)
        coeffs = [0] * len(Mrr)
        for i, (r, c) in enumerate(zip(Mrr, Mpiv)):
            f = v[c] % p
            if f:
                coeffs[i] = f
                v = [(a - f * b) % p for a, b in zip(v, r)]
        assert not any(x % p for x in v), "vector outside M"
        return coeffs

    nM, dA = len(Mrr), A.dim
    conditions = []  # rows over unknowns f_ij (i < nM, j < dA)
    for arr in arrow_elems:
        for i, m in enumerate(Mrr):
            gm = A.mult_basis_vec(arr, m)
            co = coords_in_M(gm)  # g*m = sum co[k] * Mrr[k]
            # condition: sum_k co[k] f(Mrr[k]) - g * f(Mrr[i]) = 0 (vector eq)
            # g * f(Mrr[i]): unknown image vector u_i -> g*u_i is linear:
            # column action matrix of left mult by g
            gcols = [A.mult_basis(arr, c) for c in A.basis]
            for out_j in range(dA):
                row = [0] * (nM * dA)
                for k in range(nM):
                    row[k * dA + out_j] = (row[k * dA + out_j] + co[k]) % p
                for in_j in range(dA):
                    row[i * dA + in_j] = (row[i * dA + in_j] - gcols[in_j][out_j]) % p
                conditions.append(row)
    hom_m_a = nM * dA - rank(conditions, p)
    # Ext^1(U2, A) = dim Hom(M, A) - (dim Hom(Ae1, A) - dim Hom(U2, A))
    # Hom(Ae1, A) = e1 A (dim 8); Hom(U2, A) = Hom_Lambda(U2, N) =
    # sum_i min(2, j_i) over N-type.
    hom_u2_a = sum(min(2, j) for j in n_type)
    delta = hom_m_a - (8 - hom_u2_a)
    assert delta >= 0, (label, delta)

    # s = 1 scan: all U2-embeddings K = span{k, xk} <= (J e2)^3, testing
    # injectivity of the pairing (e2 A)^3 -> Hom(K, A) = right mult.
    # k = (k1, k2, k3), each ki in J e2 (3-dim); pairing images:
    # for each copy i: (lambda_i e2 + mu_i c) maps k -> ki * (e2 or c),
    # xk -> (x ki) * (e2 or c). Injective iff the 6 vectors
    # (ki, x ki) and (ki c, x ki c) in A + A are independent.
    x = ("p", ("x",))
    c_arrow = ("p", ("c",))
    je2_vecs = Je2  # basis vectors of J e2 inside A
    total = 0
    u2_embeddings = 0
    pairing_injective_count = 0
    coeff_range = range(p)
    for coeffs in itertools.product(coeff_range, repeat=9):
        if not any(coeffs):
            continue
        total += 1
        ks = []
        for i in range(3):
            v = [0] * A.dim
            for j in range(3):
                cf = coeffs[3 * i + j]
                if cf:
                    v = [(a + cf * b) % p for a, b in zip(v, je2_vecs[j])]
            ks.append(v)
        xks = [A.mult_basis_vec(x, v) for v in ks]
        if not any(cc % p for v in xks for cc in v):
            continue  # x k = 0: K is not U2
        u2_embeddings += 1
        vecs = []
        for i in range(3):
            for u in (("e2",), ("c",)):
                if u == ("e2",):
                    v1, v2 = ks[i], xks[i]
                else:
                    v1 = A.mult_vec_basis(ks[i], c_arrow)
                    v2 = A.mult_vec_basis(xks[i], c_arrow)
                vecs.append(v1 + v2)  # concatenated in A + A
        if rank(vecs, p) == 6:
            pairing_injective_count += 1

    return {
        "anchor": label,
        "field": f"GF({p})",
        "dim_A": A.dim,
        "cartan": C,
        "dim_socle": len(soc),
        "dim_N": len(N),
        "N_lambda_type": n_type,
        "Je2_lambda_type": je2_type,
        "top_M_dim": top_m,
        "dim_Hom_M_A": hom_m_a,
        "dim_Hom_U2_A": hom_u2_a,
        "delta_ext1_U2_A": delta,
        "s1_scan": {
            "nonzero_k_tuples": total,
            "u2_embeddings": u2_embeddings,
            "pairing_injective": pairing_injective_count,
        },
    }


def main() -> None:
    t0 = time.time()
    anchors = []
    d2 = json.loads((CX / "stratum2-quiver-LT-quadratic-loewy4-gf2.json").read_text())
    arrows2 = [tuple(a) for a in d2["arrows"]]
    for i, row in enumerate(d2["rows"]):
        if row["status"] == "gorenstein" and row["left_selfinjective_dimension"] == 2:
            anchors.append((2, arrows2, row["key"], f"gf2-row{i}"))
    d3 = json.loads((CX / "stratum6-quiver-LT-quadratic-loewy4-gf3.json").read_text())
    arrows3 = [tuple(a) for a in d3["arrows"]]
    for i, row in enumerate(d3["rows"]):
        if row["status"] == "gorenstein" and row["left_selfinjective_dimension"] == 2:
            anchors.append((3, arrows3, row["key"], f"gf3-row{i}"))
    assert len(anchors) == 11, len(anchors)

    chi2 = json.loads((GP / "euler-chi-vectors-id2-gf2-loewy4.json").read_text())
    lt2 = [r for r in chi2["results"] if r["class"] == "LT"]
    assert len(lt2) == 3
    for r in lt2:
        m = [[r["exts_B_side"][v][j] for v in range(2)] for j in range(3)]
        assert m == M_MATRIX, m
    chi3 = json.loads((GP / "euler-chi-vectors-id2-gf3-loewy4.json").read_text())
    lt3 = [r for r in chi3["results"] if r["class"] == "LT"]
    assert len(lt3) == 8
    for r in lt3:
        assert r["betti_DA_over_A"] == M_MATRIX, r["betti_DA_over_A"]
        assert r["left_socle_mults"] == [4, 0]

    results = [analyse(*a) for a in anchors]
    for r in results:
        print(r, flush=True)
    OUT_FILE.write_text(
        json.dumps(
            {
                "schema": "lt-horn-lambda-transport-v1",
                "scope": (
                    "all 11 LT-class Gorenstein id-2 anchors (3 GF(2), 8 GF(3)); "
                    "symbolic verification of the Lemma II19 Lambda-transport "
                    "data: N = J cap e1 A dim 7, its uniserial type, "
                    "J e2 = U2 + U1, delta = dim Ext^1_A(U2, A), and the "
                    "exhaustive s = 1 pairing scan over all U2-embeddings"
                ),
                "m_matrix": M_MATRIX,
                "cartan": CARTAN,
                "results": results,
                "total_seconds": round(time.time() - t0, 2),
            },
            indent=1,
        )
    )
    print("wrote", OUT_FILE)


if __name__ == "__main__":
    main()
