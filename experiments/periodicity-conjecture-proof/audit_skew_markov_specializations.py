"""Audit (2026-09-08): Rust QPA cross-checks of the skew Markov algebra at further
specializations: Q with q=3,-1,1/2,1 and GF(3),GF(5),GF(7),GF(8),GF(9).
Exact scope only; the all-field statements are proved symbolically elsewhere."""
import qpa, sys
from fractions import Fraction
ARROWS=[("v1","v2","a"),("v1","v2","A"),("v2","v3","b"),("v2","v3","B"),("v3","v1","c"),("v3","v1","C")]
F=dict(zip("abcABC","bcaBCA")); BAR=dict(zip("abcABC","ABCabc")); G={a:BAR[F[a]] for a in F}
def gword(s,n):
    w=[s]
    while len(w)<n: w.append(G[w[-1]])
    return ''.join(w)
def word(alg,letters):
    v=alg.one()
    for l in letters: v=v*alg.generator(l)
    return v
def build(field, coeff):   # coeff: dict arrow -> field element
    parent=qpa.PathAlgebra(field, qpa.Quiver(["v1","v2","v3"],ARROWS))
    rels=[]
    for a in F:
        rels.append(word(parent,a+F[a]) - word(parent,gword(BAR[a],5)).scale_left(coeff[BAR[a]]))
        rels.append(word(parent,a+F[a]+G[F[a]]))
    return parent.quotient(rels)
def U(alg,lam_int): return alg.module_from_integer_matrices([1,1,0],[("a",[[lam_int]]),("A",[[1]])])
def run(label, field, qelem, qinv, orbit=None):
    coeff={a: field.element(1) if hasattr(field,'element') else None for a in F}
    coeff['a']=qelem; coeff['A']=qinv
    alg=build(field,coeff)
    dim=int(alg.dimension()); adm=alg.is_admissible; ll=alg.loewy_length
    periods=[]
    for s in alg.simple_modules():
        cur=s; dims=[]
        per=None
        for d in range(1,9):
            cur=cur.first_syzygy(); dims.append(cur.dimension)
            if per is None and cur.isomorphic_to(s): per=d
        periods.append((per,dims[:4]))
    print(f"{label}: dim={dim} admissible={adm} loewy={ll} simple periods={[p for p,_ in periods]} syzygy dims={[d for _,d in periods]}")
    if orbit:
        cur=U(alg,1); seen=[(1,cur)]
        for d in range(1,2*len(orbit)+1):
            cur=cur.first_syzygy()
            if d%2: continue
            lam=orbit[d//2-1]; tgt=U(alg,lam)
            iso=cur.isomorphic_to(tgt); back=[l for l,m in seen if cur.isomorphic_to(m)]
            print(f"   Omega^{d} U_1 iso U_{lam}: {iso}; iso to earlier {back}; dim {cur.dimension}")
            seen.append((lam,tgt))
        h=U(alg,1).hom_basis_to(U(alg,orbit[0]))
        print("   dim Hom(U_1,U_%d) ="%orbit[0], len(h))
    return alg
Q=qpa.Field.rational()
e=lambda n,d=1: Q.element(n,d)
run("Q q=3", Q, e(3), e(1,3), orbit=[3,9,27])
run("Q q=-1", Q, e(-1), e(-1))
run("Q q=1/2", Q, e(1,2), e(2), orbit=[])
run("Q q=1", Q, e(1), e(1))
for p,k in ((3,2),(5,2),(7,3)):
    Fp=qpa.Field.prime(p)
    run(f"GF({p}) q={k} (order {[o for o in range(1,p) if pow(k,o,p)==1][0]})", Fp, Fp.element(k), Fp.element(pow(k,-1,p)))
# GF(8): Conway x^3+x+1, g^-1 = g^6 = 1+g^2 ; GF(9): Conway x^2+2x+2, g^-1 = g^7 = 2+g
for (p,d,inv) in ((2,3,[1,0,1]),(3,2,[2,1])):
    Fq=qpa.Field.extension(p,d); g=Fq.primitive_element(); gi=Fq.element_from_coefficients(inv)
    # sanity: check g*gi = 1 inside the path algebra
    pa=qpa.PathAlgebra(Fq, qpa.Quiver(["v"],[])); one=pa.one()
    assert (one.scale_left(g).scale_left(gi) - one).is_zero, "inverse wrong"
    run(f"GF({p}^{d}) q=primitive (order {p**d-1})", Fq, g, gi)
