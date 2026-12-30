"""Second ternary-output certification: masks, interpolation, polynomial gcd, and trace."""
from collections import Counter
from itertools import combinations_with_replacement, permutations
from math import lcm
import sympy as sp


pairs = list(combinations_with_replacement(range(4), 2))
point = sp.symbols("X Y Z")
full = (1 << 10)-1


def submasks(m):
    k=m
    while k:
        yield k
        k=(k-1)&m


def permutation_actions():
    actions=[]
    for p in permutations(range(4)):
        bit=[1 << pairs.index(tuple(sorted((p[i],p[j])))) for i,j in pairs]
        actions.append([sum(b for i,b in enumerate(bit) if s & (1<<i)) for s in range(1024)])
    return actions


def bareiss(matrix):
    a=[row[:] for row in matrix]
    divisor, sign=1,1
    for k in range(3):
        if not a[k][k]:
            i=next((i for i in range(k+1,4) if a[i][k]),None)
            if i is None:
                return 0
            a[i],a[k]=a[k],a[i]
            sign=-sign
        pivot=a[k][k]
        for i in range(k+1,4):
            for j in range(k+1,4):
                a[i][j]=(pivot*a[i][j]-a[i][k]*a[k][j])//divisor
        divisor=pivot
    return sign*a[3][3]


exponents=[(a,b) for a in range(5) for b in range(5-a)]
interpolation=sp.Matrix([[x**a*y**b for a,b in exponents] for x,y in exponents]).inv()
denom=lcm(*(int(v.q) for v in interpolation))
weights=[[int(denom*v) for v in row] for row in interpolation.tolist()]


def signature(masks):
    labels=[next((j+1 for j,bits in enumerate(masks) if bits & (1<<i)),0)
            for i in range(10)]
    samples=[]
    for x,y in exponents:
        v=(0,x,y,1)
        mat=[[0]*4 for _ in range(4)]
        for (i,j),c in zip(pairs,labels):
            mat[i][j]=mat[j][i]=v[c]
        samples.append(bareiss(mat))
    coefficients=[sum(a*b for a,b in zip(row,samples)) for row in weights]
    coeff={(a,b,4-a-b):c for (a,b),c in zip(exponents,coefficients) if c}
    grad=[]
    for i in range(4):
        for j in range(4-i):
            d=(i,j,3-i-j)
            grad.append([ (d[h]+1)*coeff.get(tuple(d[u]+int(u==h) for u in range(3)),0)
                         for h in range(3)])
    # The three columns span precisely two dimensions over Q.
    if sp.Matrix(grad).rank()!=2:
        return None
    poly=sp.Poly.from_dict(coeff,point,domain=sp.ZZ)
    g=sp.gcd(sp.gcd(poly.diff(0),poly.diff(1)),poly.diff(2))
    if g.total_degree()!=1:
        return None
    l=sp.Matrix([g.coeff_monomial(z) for z in point])
    mats=[sp.zeros(4) for _ in range(3)]
    for (i,j),label in zip(pairs,labels):
        if label:
            mats[label-1][i,j]=mats[label-1][j,i]=1
    return l,mats


def trace_invariant(l,mats):
    cut=l.T.nullspace()
    pencil=[sum((coeff[i]*mats[i] for i in range(3)),sp.zeros(4)) for coeff in cut]
    kv=sp.Matrix.vstack(*pencil).nullspace()
    if len(kv)!=1:
        return None
    v=kv[0]
    def mu(a,b):
        return sp.Matrix([(a.T*M*b)[0] for M in mats])
    e4=sp.eye(4)
    reduce_v=sp.Matrix.vstack(*(v.T*m for m in mats))
    if reduce_v.rank()!=1 or mu(v,v)!=sp.zeros(3,1):
        return None
    keep=sp.Matrix.hstack(v,*reduce_v.nullspace()).columnspace()
    e,f=keep[1:]
    x=next(e4[:,i] for i in range(4) if reduce_v*e4[:,i]!=sp.zeros(3,1))
    d=mu(x,v)
    product=sp.Matrix.hstack(mu(e,e),mu(e,f),mu(f,f))
    if product.rank()!=2 or product.row_join(d).rank()!=2:
        return None
    quotient=product.T.nullspace()[0]
    cross=sp.Matrix.hstack(mu(x,e),mu(x,f))
    vanish=(quotient.T*cross).nullspace()
    if len(vanish)!=1:
        return None
    h=vanish[0][0]*e+vanish[0][1]*f
    hh=mu(h,h)
    if sp.Matrix.hstack(d,hh).rank()!=2:
        return None
    def scalar_form(value):
        for func in value.T.nullspace():
            row=func.T*product
            if row!=sp.zeros(1,3):
                return sp.Matrix([[row[0],row[1]],[row[1],row[2]]])
        return None
    P,Q=scalar_form(d),scalar_form(hh)
    if P is None or Q is None or not P.det() or not Q.det():
        return None
    end=P.inv()*Q
    if end.trace()**2==4*end.det():
        return None
    return sp.cancel(end.trace()**2/end.det())


def check_presented_quotients():
    # Input order x,v,u,w. Output order m,n,z. Marked direction h=u+bw.
    for b in (sp.Integer(2), sp.Integer(3), sp.I):
        forms=[sp.zeros(4) for _ in range(3)]
        for M in forms[:2]:
            M[0,1]=M[1,0]=1
        forms[0][2,2]=forms[1][3,3]=1
        forms[2][0,2]=forms[2][2,0]=-b
        forms[2][0,3]=forms[2][3,0]=1
        value=trace_invariant(sp.Matrix([1,1,0]),forms)
        assert sp.simplify(value-(1+b*b)**2/(b*b))==0


def main():
    check_presented_quotients()
    actions=permutation_actions()
    seen=set()
    counts=Counter()
    values=Counter()
    for a in range(1,1024):
        for b in submasks(full^a):
            if b<=a:continue
            for c in submasks(full^a^b):
                if c<=b:continue
                masks=(a,b,c)
                counts["color triples"]+=1
                if masks in seen:continue
                seen.update(tuple(sorted((act[a],act[b],act[c]))) for act in actions)
                counts["orbits"]+=1
                sig=signature(masks)
                if sig is None:continue
                counts["binary quartics, unique double factor"]+=1
                invariant=trace_invariant(*sig)
                if invariant is not None:
                    values[invariant]+=1
    print(dict(counts), "trace-ratio multiplicities:", dict(values))
    assert list(counts.values())==[145750,6720,130]
    assert values=={0:16}


if __name__=="__main__":
    main()
