#!/usr/bin/env python3
"""QPA check of periodic Serre formality for the incidence algebra of a lattice.

Convention: `up` is the lattice as up-masks (i <= j iff bit j of up[i]).
The QPA quiver has an arrow b -> a for every cover a < b, so that the
indecomposable projective right module P_i = e_i A has dimension vector the
indicator of the down-set {j <= i}; hence dim e_j A e_i = [i <= j], which is
the Coxeter convention omega used in lattice_sf.comb_serre_formal.

For a module M of projective dimension d, M is perfect iff Ext^i(M,A)=0 for
i != d, and then S(M) = tau_d(M)[d] with tau_d(M) = D Ext^d(M,A) = DTr(Omega^{d-1} M)
(tau_0 = nu).  An orbit I -> tau_{d_0}(I) -> ... is followed until a
projective module is reached; the algebra is periodic Serre formal iff every
orbit consists of perfect modules and ends in a projective (the induced
permutation is then automatically a bijection).
"""
from __future__ import annotations
import itertools, sys
from lattice_sf import _bits, comb_serre_formal, zeta_matrix

def covers(up):
    n = len(up)
    cov = []
    for a in range(n):
        for b in _bits(up[a]):
            if b == a: continue
            # a < b is a cover iff no c with a < c < b
            if not any((up[a] >> c) & 1 and (up[c] >> b) & 1 for c in _bits(up[a]) if c not in (a, b)):
                cov.append((a, b))
    return cov

def all_paths(out, src, dst):
    results = []
    def dfs(v, acc):
        if v == dst:
            results.append(list(acc)); return
        for idx, w in out.get(v, []):
            acc.append(idx); dfs(w, acc); acc.pop()
    dfs(src, [])
    return results

def build_algebra(up, p=2):
    import qpa
    n = len(up)
    cov = covers(up)
    # arrow b -> a for cover a < b
    vertices = [f"v{i}" for i in range(n)]
    arrows = [(f"v{b}", f"v{a}", f"e{i}") for i, (a, b) in enumerate(cov)]
    parent = qpa.PathAlgebra(qpa.Field.prime(p), qpa.Quiver(vertices, arrows))
    out = {}
    for i, (a, b) in enumerate(cov):
        out.setdefault(b, []).append((i, a))
    def word(indices):
        value = parent.generator(f"e{indices[0]}")
        for i in indices[1:]:
            value = value * parent.generator(f"e{i}")
        return value
    relations = []
    for src in range(n):
        for dst in range(n):
            paths = all_paths(out, src, dst)
            for left, right in itertools.combinations(paths, 2):
                relations.append(word(left) - word(right))
    return parent.quotient(relations)

def ext_dims(module, regular, bound):
    """dim Ext^i(M, A) for i = 0..bound (bound >= pd M)."""
    dims = []
    hom = module.hom_basis_to(regular)
    dims.append(len(hom) if hom is not None else None)
    for i in range(1, bound + 1):
        syz = module.nth_syzygy(i - 1)
        dims.append(syz.ext1(regular).dimension)
    return dims

def orbit(module, regular, gd, projectives, max_steps=200):
    """Follow M -> tau_d M while perfect.  Returns (status, steps) where
    steps is a list of (dimvec, pd, extdims) and status in
    {'projective', 'not perfect', 'too long'}; the final projective's index is returned too."""
    steps = []
    M = module
    for _ in range(max_steps):
        dv = tuple(M.dimension_vector)
        if M.is_projective:
            idx = next(i for i, P in enumerate(projectives) if M.isomorphic_to(P))
            return 'projective', steps, dv, idx
        d = M.projective_dimension(gd + 1)
        ed = ext_dims(M, regular, d)
        steps.append((dv, d, ed))
        if any(ed[i] for i in range(d)) or ed[d] == 0:
            return 'not perfect', steps, dv, None
        if d == 0:
            M = M.nakayama()  # should not happen: pd 0 means projective
        else:
            M = M.nth_syzygy(d - 1).d_tr() if d > 1 else M.d_tr()
    return 'too long', steps, None, None

def check(up, p=2, verbose=False):
    import qpa
    n = len(up)
    A = build_algebra(up, p)
    projectives = A.indecomposable_projectives()
    injectives = A.indecomposable_injectives()
    regular = qpa.MatrixModule.direct_sum(projectives)
    zeta = zeta_matrix(up)
    # convention check: [P_i] = column i of zeta
    for i, P in enumerate(projectives):
        assert tuple(P.dimension_vector) == tuple(zeta[r][i] for r in range(n)), (i, P.dimension_vector)
    for i, I in enumerate(injectives):
        assert tuple(I.dimension_vector) == tuple(zeta[i]), (i, I.dimension_vector)
    gd = max(S.projective_dimension(n) for S in A.simple_modules())
    result = {"n": n, "p": p, "gldim": gd, "orbits": [], "periodic": True}
    for i, I in enumerate(injectives):
        status, steps, final, idx = orbit(I, regular, gd, projectives)
        shift = sum(d for _, d, _ in steps)
        result["orbits"].append({"I": i, "status": status, "steps": steps, "P": idx, "shift": shift})
        if status != 'projective':
            result["periodic"] = False
        if verbose:
            print(f"I_{i}: {status}; steps={[(dv,d,ed) for dv,d,ed in steps]}; -> P_{idx}, total shift {shift}")
    # common (n,k): along each cycle of the Serre permutation, S^{c} I = I[s] with c = sum(n_i+1), s = sum(shift_i);
    # a single (n,k) for all injectives exists iff the slopes s/c agree across cycles.
    if result["periodic"]:
        from fractions import Fraction
        pi = {o["I"]: o["P"] for o in result["orbits"]}
        data = {o["I"]: (len(o["steps"]) + 1, o["shift"]) for o in result["orbits"]}
        seen = set(); slopes = set()
        for i in range(n):
            if i in seen: continue
            c = s_ = 0; j = i
            while j not in seen:
                seen.add(j); c += data[j][0]; s_ += data[j][1]; j = pi[j]
            slopes.add(Fraction(s_, c))
        result["slopes"] = sorted(slopes)
        if len(slopes) != 1:
            result["periodic"] = False
            result["reason"] = f"orbits close but cycle slopes differ: {sorted(slopes)}"
    return result

if __name__ == "__main__":
    from examples import poset_from_cover
    cov=[(1,2),(1,4),(1,3),(2,7),(4,7),(4,5),(3,5),(7,8),(5,6),(8,9),(6,9)]
    M=poset_from_cover(9,[(a-1,b-1) for a,b in cov])
    print("comb:", comb_serre_formal(M))
    r = check(M, 2, verbose=True)
    print("periodic:", r["periodic"], [(o["I"], o["P"], len(o["steps"]), o["shift"]) for o in r["orbits"]])
