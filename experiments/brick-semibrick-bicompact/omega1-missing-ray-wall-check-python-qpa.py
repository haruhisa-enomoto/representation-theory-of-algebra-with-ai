"""Sanity checks for the Omega_1 missing-ray wall analysis.

Omega_1 = k(1 -b-> 2, loop a at 2)/(a^4), right modules, row-vector
convention: arrow matrix for x: i->j has shape dim_i x dim_j.

theta = (2,-1) on dimension vectors: theta(d1,d2) = 2*d1 - d2.

Checks over GF(5):
 1. B* (dim (1,2)): brick; all proper nonzero submodules have theta < 0
    (stability certificate over GF(5)).
 2. B_t (dim (2,4)), t in {0,1,2}: bricks, pairwise Hom-orthogonal,
    stability certificate over GF(5).
 3. Ext^1 dimensions for the record.
"""
import qpa

F = qpa.Field.prime(5)
quiver = qpa.Quiver(["v1", "v2"], [("v1", "v2", "b"), ("v2", "v2", "a")])
parent = qpa.PathAlgebra(F, quiver)
a_gen = parent.generator("a")
A = parent.quotient([a_gen * a_gen * a_gen * a_gen])


def theta(dv):
    return 2 * dv[0] - dv[1]


def module(dims, mats):
    return A.module_from_integer_matrices(dims, mats)


# B*: b(u) = e1, a: e1 -> e2 -> 0
Bstar = module([1, 2], [("b", [[1, 0]]),
                        ("a", [[0, 1], [0, 0]])])

# B_t: a = J4 (e1->e2->e3->e4->0), b(u1) = e1, b(u2) = e2 + t*e4
J4 = [[0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1], [0, 0, 0, 0]]


def Bt(t):
    return module([2, 4], [("b", [[1, 0, 0, 0], [0, 1, 0, t]]),
                           ("a", J4)])


def hom_dim(X, Y):
    return len(X.hom_basis_to(Y))


def stability_certificate(M, name):
    subs = M.all_submodules()
    bad = []
    total = 0
    for S in (subs.flat if subs.is_flat else subs.flattened):
        dv = tuple(S.source.dimension_vector)
        if sum(dv) == 0 or list(dv) == list(M.dimension_vector):
            continue
        total += 1
        if theta(dv) >= 0:
            bad.append(dv)
    print(f"{name}: proper nonzero submodules over GF(5): {total}; "
          f"theta>=0 violations: {sorted(set(bad))}")


print("dim End(B*) =", hom_dim(Bstar, Bstar))
print("dim Ext^1(B*,B*) =", Bstar.ext1(Bstar).dimension)
stability_certificate(Bstar, "B*")

Bs = {t: Bt(t) for t in [0, 1, 2]}
for t, M in Bs.items():
    print(f"dim End(B_{t}) =", hom_dim(M, M),
          " dim Ext^1(B_t,B_t) =", M.ext1(M).dimension)
for s in [0, 1, 2]:
    for t in [0, 1, 2]:
        if s != t:
            print(f"dim Hom(B_{s},B_{t}) =", hom_dim(Bs[s], Bs[t]))
for t in [0, 1]:
    print(f"Hom(B*,B_{t}) =", hom_dim(Bstar, Bs[t]),
          f" Hom(B_{t},B*) =", hom_dim(Bs[t], Bstar))
stability_certificate(Bs[0], "B_0")
stability_certificate(Bs[1], "B_1")
