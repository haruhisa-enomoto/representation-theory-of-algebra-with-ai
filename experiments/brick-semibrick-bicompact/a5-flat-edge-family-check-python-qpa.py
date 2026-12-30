"""Flat-edge family over A_5: Y(c) = (J5; b(u1)=e1, b(u2)=e2+c*e4).
Expect: bricks, pairwise Hom-orthogonal, all orthogonal to X1 both ways.
"""
import qpa
F = qpa.Field.prime(7)
quiver = qpa.Quiver(["v1", "v2"], [("v1", "v2", "b"), ("v2", "v2", "a")])
parent = qpa.PathAlgebra(F, quiver)
ag = parent.generator("a")
A = parent.quotient([ag * ag * ag * ag * ag])
aY = [[0,1,0,0,0],[0,0,1,0,0],[0,0,0,1,0],[0,0,0,0,1],[0,0,0,0,0]]
def Y(c):
    return A.module_from_integer_matrices(
        [2,5], [("b", [[1,0,0,0,0],[0,1,0,c,0]]), ("a", aY)])
X1 = A.module_from_integer_matrices(
    [1,3], [("b", [[1,0,0]]), ("a", [[0,1,0],[0,0,1],[0,0,0]])])
def hd(X, Z):
    return len(X.hom_basis_to(Z))
Ys = {c: Y(c) for c in [0,1,2,3]}
for c, M in Ys.items():
    print(f"End(Y({c})) = {hd(M,M)}, Hom(X1,Y({c})) = {hd(X1,M)}, "
          f"Hom(Y({c}),X1) = {hd(M,X1)}")
for c in Ys:
    for d in Ys:
        if c != d:
            print(f"Hom(Y({c}),Y({d})) = {hd(Ys[c],Ys[d])}", end="  ")
print()
