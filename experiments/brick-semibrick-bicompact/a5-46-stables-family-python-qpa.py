"""(4,6)-stables at slope 3/2 over A_5: the family M_t and controls.

Z = J5 + J1, basis e1..e5 (a: e_i -> e_{i+1}, e5 -> 0), f (a f = 0).
M_t: V_t = span(e1, e2, e3 + t e5, e4 + f).  Claim: stable at theta = 3d1 - 2d2
for every t; pairwise non-isomorphic; brick; Hom-orthogonal to B3 both ways.
Control: V_bad = span(e1,e2,e3,e4) (q4 = 0) has a theta-trivial (2,3)-sub.
"""
import qpa

F = qpa.Field.prime(7)
quiver = qpa.Quiver(["v1", "v2"], [("v1", "v2", "b"), ("v2", "v2", "a")])
parent = qpa.PathAlgebra(F, quiver)
ag = parent.generator("a")
A = parent.quotient([ag * ag * ag * ag * ag])

aZ = [[0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0],
      [0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0]]


def M(t):
    bM = [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0],
          [0, 0, 1, 0, t, 0], [0, 0, 0, 1, 0, 1]]
    return A.module_from_integer_matrices([4, 6], [("b", bM), ("a", aZ)])


def Mbad():
    bM = [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0],
          [0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0]]
    return A.module_from_integer_matrices([4, 6], [("b", bM), ("a", aZ)])


aB3 = [[0, 1, 0], [0, 0, 1], [0, 0, 0]]
bB3 = [[1, 0, 0], [0, 1, 0]]
B3 = A.module_from_integer_matrices([2, 3], [("b", bB3), ("a", aB3)])


def hd(X, Y):
    return len(X.hom_basis_to(Y))


def violations(X):
    subs = X.all_submodules()
    bad = []
    for S in (subs.flat if subs.is_flat else subs.flattened):
        dv = tuple(S.source.dimension_vector)
        if sum(dv) == 0 or list(dv) == list(X.dimension_vector):
            continue
        if 3 * dv[0] - 2 * dv[1] >= 0:   # theta_{3/2} >= 0 on proper sub
            bad.append(dv)
    return sorted(set(bad))


ts = [0, 1, 2, 3]
mods = {t: M(t) for t in ts}
for t in ts:
    X = mods[t]
    print(f"M_{t}: End = {hd(X, X)}, viol = {violations(X)}, "
          f"Hom(B3,M) = {hd(B3, X)}, Hom(M,B3) = {hd(X, B3)}, "
          f"Ext1(M,M) = {X.ext1(X).dimension}")

for i in ts:
    for j in ts:
        if i < j:
            print(f"Hom(M_{i},M_{j}) = {hd(mods[i], mods[j])}, "
                  f"Hom(M_{j},M_{i}) = {hd(mods[j], mods[i])}")

Xb = Mbad()
print(f"control q4=0: End = {hd(Xb, Xb)}, viol = {violations(Xb)}, "
      f"Hom(B3,.) = {hd(B3, Xb)}, Hom(.,B3) = {hd(Xb, B3)}")
