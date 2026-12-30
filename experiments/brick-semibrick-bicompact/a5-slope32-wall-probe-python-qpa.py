"""Slope-3/2 wall of A_5: is it finite-simple?

B3 = (J3, span(g, ag)): the unique (2,3)-stable (isolated by End-count).
Probe (4,6): Z = J5+J1, V = span(g, ag+s, a2g, a3g)? -- try several V's,
test brickness and stability (theta = 3*d1 - 2*d2; subs need theta < 0),
and Hom against B3 both ways.
"""
import qpa
F = qpa.Field.prime(7)
quiver = qpa.Quiver(["v1", "v2"], [("v1", "v2", "b"), ("v2", "v2", "a")])
parent = qpa.PathAlgebra(F, quiver)
ag = parent.generator("a")
A = parent.quotient([ag * ag * ag * ag * ag])

def stab(M, name):
    subs = M.all_submodules()
    bad = []
    for S in (subs.flat if subs.is_flat else subs.flattened):
        dv = tuple(S.source.dimension_vector)
        if sum(dv) == 0 or list(dv) == list(M.dimension_vector):
            continue
        if 3 * dv[0] - 2 * dv[1] >= 0:
            bad.append(dv)
    print(f"{name}: violations {sorted(set(bad))}", end="; ")

# B3: Z = J3 (h1..h3), V = span(h1, h2)
aJ3 = [[0,1,0],[0,0,1],[0,0,0]]
B3 = A.module_from_integer_matrices([2,3], [("b", [[1,0,0],[0,1,0]]), ("a", aJ3)])
print("End(B3) =", len(B3.hom_basis_to(B3)), "Ext1(B3,B3) =", B3.ext1(B3).dimension)
stab(B3, "B3"); print()

# (4,6): Z = J5 (e1..e5) + J1 (s); basis order e1..e5,s
aZ = [[0,1,0,0,0,0],[0,0,1,0,0,0],[0,0,0,1,0,0],[0,0,0,0,1,0],
      [0,0,0,0,0,0],[0,0,0,0,0,0]]
def M46(rows):
    return A.module_from_integer_matrices([4,6], [("b", rows), ("a", aZ)])

cands = {
 # V = span(e1, e2 + s, e3, e4)  (transverse to ker a = span(e5,s))
 "V_a": [[1,0,0,0,0,0],[0,1,0,0,0,1],[0,0,1,0,0,0],[0,0,0,1,0,0]],
 # V = span(e1, e2, e3 + s, e4)
 "V_b": [[1,0,0,0,0,0],[0,1,0,0,0,0],[0,0,1,0,0,1],[0,0,0,1,0,0]],
 # V = span(e1, e2 + s, e3 + 2s?, e4): extra parameter
 "V_c": [[1,0,0,0,0,0],[0,1,0,0,0,1],[0,0,1,0,0,2],[0,0,0,1,0,0]],
}
mods = {}
for nm, rows in cands.items():
    try:
        M = M46(rows)
        mods[nm] = M
        print(f"{nm}: End = {len(M.hom_basis_to(M))}", end="; ")
        stab(M, nm)
        print("Hom(B3,.) =", len(B3.hom_basis_to(M)),
              " Hom(.,B3) =", len(M.hom_basis_to(B3)))
    except Exception as e:
        print(nm, "invalid:", e)
for x in mods:
    for y in mods:
        if x < y:
            print(f"Hom({x},{y}) = {len(mods[x].hom_basis_to(mods[y]))}",
                  f"Hom({y},{x}) = {len(mods[y].hom_basis_to(mods[x]))}")
