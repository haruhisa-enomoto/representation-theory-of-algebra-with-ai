"""Second crossing-seed candidate over A_5.

X1: dim (1,3): Z = J3 (h1..h3), b(u) = h1.          slope 3
Y1: dim (2,5): Z = J5 (e1..e5), b(u1) = e1, b(u2) = e2 = a e1.  slope 5/2

Claim: Hom(X1,Y1) = 0 (maps J3 -> J5 land in ker a^3, V avoids it),
Hom(Y1,X1) = 0, both bricks.  Also stability probes at their slopes.
"""
import qpa

F = qpa.Field.prime(5)
quiver = qpa.Quiver(["v1", "v2"], [("v1", "v2", "b"), ("v2", "v2", "a")])
parent = qpa.PathAlgebra(F, quiver)
ag = parent.generator("a")
A = parent.quotient([ag * ag * ag * ag * ag])

aY = [[0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0],
      [0, 0, 0, 0, 1], [0, 0, 0, 0, 0]]
bY = [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0]]
Y1 = A.module_from_integer_matrices([2, 5], [("b", bY), ("a", aY)])

aX = [[0, 1, 0], [0, 0, 1], [0, 0, 0]]
bX = [[1, 0, 0]]
X1 = A.module_from_integer_matrices([1, 3], [("b", bX), ("a", aX)])


def hd(X, Y):
    return len(X.hom_basis_to(Y))


print("dim End(X1) =", hd(X1, X1))
print("dim End(Y1) =", hd(Y1, Y1))
print("dim Hom(X1,Y1) =", hd(X1, Y1))
print("dim Hom(Y1,X1) =", hd(Y1, X1))
print("dim Ext1(X1,X1) =", X1.ext1(X1).dimension)
print("dim Ext1(Y1,Y1) =", Y1.ext1(Y1).dimension)
print("dim Ext1(X1,Y1) =", X1.ext1(Y1).dimension)
print("dim Ext1(Y1,X1) =", Y1.ext1(X1).dimension)

for name, M, num, den in [("X1", X1, 3, 1), ("Y1", Y1, 5, 2)]:
    subs = M.all_submodules()
    bad = []
    for S in (subs.flat if subs.is_flat else subs.flattened):
        dv = tuple(S.source.dimension_vector)
        if sum(dv) == 0 or list(dv) == list(M.dimension_vector):
            continue
        # theta = (num/den)*d1 - d2 >= 0 <=> num*d1 - den*d2 >= 0
        if num * dv[0] - den * dv[1] >= 0:
            bad.append(dv)
    print(f"{name}: stability violations at slope {num}/{den}:",
          sorted(set(bad)))
