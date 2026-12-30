"""Audit (2026-09-08), novelty check: the smallest weakly symmetric special
biserial socle deformations of Erdmann, arXiv:1601.07480, which carry
non-periodic band modules, do not have periodic simple modules.  Exact scope:
the three algebras below over Q with the displayed parameters, simple syzygies
to degree eight.  Rust QPA through its Python binding."""
import qpa
Q = qpa.Field.rational(); e = lambda n, d=1: Q.element(n, d)
def w(pa, s):
    v = pa.one()
    for l in s: v = v * pa.generator(l)
    return v
def syz(alg, label, n=8):
    for i, s in enumerate(alg.simple_modules()):
        cur = s; dims = []; per = None
        for d in range(1, n+1):
            cur = cur.first_syzygy(); dims.append(cur.dimension)
            if per is None and cur.isomorphic_to(s): per = d
        print(f"  {label} S{i+1}: syzygy dimensions {dims}; period within 8: {per}")
# (i) Schulz algebra k<x,y>/(x^2, y^2, xy - q yx), q=2: socle deformation of the Klein four group algebra
pa = qpa.PathAlgebra(Q, qpa.Quiver(["v"], [("v","v","x"), ("v","v","y")]))
alg = pa.quotient([w(pa,"xx"), w(pa,"yy"), w(pa,"xy") - w(pa,"yx").scale_left(e(2))])
print("Schulz algebra, dim", alg.dimension()); syz(alg, "Schulz q=2")
# (ii) socle deformation of the Brauer graph algebra of a 2-cycle: two vertices e1,e2, cycles (a,b) and (c,d)
pa = qpa.PathAlgebra(Q, qpa.Quiver(["e1","e2"], [("e1","e2","a"), ("e2","e1","b"), ("e1","e2","c"), ("e2","e1","d")]))
alg = pa.quotient([w(pa,"ad"), w(pa,"cb"), w(pa,"bc"), w(pa,"da"),
                   w(pa,"ab") - w(pa,"cd").scale_left(e(2)), w(pa,"ba") - w(pa,"dc"),
                   w(pa,"aba"), w(pa,"bab"), w(pa,"cdc"), w(pa,"dcd")])
print("2-cycle deformation, dim", alg.dimension(), "special biserial", alg.is_special_biserial); syz(alg, "2-cycle q=(2,1)")
M = alg.module_from_integer_matrices([1,1], [("a",[[1]]), ("c",[[1]])]); cur = M
for d in range(1, 7):
    cur = cur.first_syzygy()
    if d % 2 == 0: print(f"  band module: Omega^{d} has dimension {cur.dimension}, isomorphic to the module: {cur.isomorphic_to(M)}")
# (iii) socle deformation of the dihedral group algebra of order 8: k<x,y>/(x^2, y^2, (xy)^2 - q (yx)^2)
pa = qpa.PathAlgebra(Q, qpa.Quiver(["v"], [("v","v","x"), ("v","v","y")]))
alg = pa.quotient([w(pa,"xx"), w(pa,"yy"), w(pa,"xyxy") - w(pa,"yxyx").scale_left(e(2)), w(pa,"xyxyx"), w(pa,"yxyxy")])
print("D8 deformation, dim", alg.dimension()); syz(alg, "D8 q=2")
