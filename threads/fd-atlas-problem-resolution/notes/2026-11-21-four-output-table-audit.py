"""Exact final orbit filter for the four-generator four-output theorem (characteristic 0)."""
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement, permutations
from math import gcd
from functools import reduce
import argparse
import sympy as sp

PAIRS = list(combinations_with_replacement(range(4), 2))
PERMS = [tuple(PAIRS.index(tuple(sorted((p[i], p[j])))) for i,j in PAIRS)
         for p in permutations(range(4))]
TERMS = Counter()
for p in permutations(range(4)):
    indices = tuple(sorted(PAIRS.index(tuple(sorted((i,j)))) for i,j in enumerate(p)))
    TERMS[indices] += (-1)**sum(p[i]>p[j] for i,j in combinations(range(4), 2))
TERMS = [(ind, n) for ind,n in TERMS.items() if n]
s,t = sp.symbols("s t")


def patterns(m, prefix=(), used=0):
    if len(prefix) == 10:
        if used == m:
            yield prefix
        return
    for k in range(min(m, used+1)+1):
        new_used = max(k, used)
        if new_used+9-len(prefix) >= m:
            yield from patterns(m, prefix+(k,), new_used)


def code(colors):
    digits, value = {}, 0
    for c in colors:
        if c and c not in digits:
            digits[c] = len(digits)+1
        value = (value << 3) + digits.get(c, 0)
    return value


def primitive(row):
    g = reduce(gcd, map(abs,row), 0)
    return tuple(i//g for i in row) if g else tuple(row)


def binary_gradient(colors, m):
    determinant = Counter()
    for slots, mult in TERMS:
        cols = [colors[i] for i in slots]
        if 0 not in cols:
            determinant[tuple(sorted(cols))] += mult
    gradient = defaultdict(lambda: [0]*m)
    for term, val in determinant.items():
        if val:
            for j,k in enumerate(term):
                gradient[term[:j]+term[j+1:]][k-1] += val
    echelon = []
    for row in gradient.values():
        row = tuple(row)
        for pivot, basis in echelon:
            if row[pivot]:
                row = primitive([x*basis[pivot]-y*row[pivot] for x,y in zip(row,basis)])
        pivot = next((i for i,v in enumerate(row) if v), None)
        if pivot is not None:
            echelon.append((pivot,row))
            if len(echelon)>2:
                return None
    if len(echelon)!=2:
        return None
    a,b = [r for _,r in echelon]
    i,j = next((i,j) for i,j in combinations(range(m),2) if a[i]*b[j]!=a[j]*b[i])
    coeff = [0]*5
    for term,v in determinant.items():
        if v and all(c in (i+1,j+1) for c in term):
            coeff[term.count(j+1)] += v
    return a,b,i,j,tuple(coeff)


from functools import lru_cache


@lru_cache(maxsize=None)
def repeated_factor(coeff):
    poly = sum(c*s**(4-h)*t**h for h,c in enumerate(coeff))
    g = sp.Poly(sp.gcd(sp.diff(poly,s),sp.diff(poly,t)),s,t)
    if g.total_degree()!=1:
        return None
    return int(g.coeff_monomial(s)), int(g.coeff_monomial(t))


def repeated_output(colors,m):
    result = binary_gradient(colors,m)
    if result is None:
        return None
    a,b,i,j,coeff = result
    g = repeated_factor(coeff)
    if g is None:
        return None
    p,q = g
    return sp.Matrix(primitive([(p*b[j]-q*b[i])*x+(q*a[i]-p*a[j])*y for x,y in zip(a,b)]))


def vector_columns(space):
    return sp.Matrix.hstack(*space)


def extend(columns, basis):
    cols=list(columns)
    rank=len(cols)
    for b in basis:
        if vector_columns(cols+[b]).rank()>rank:
            cols.append(b)
            rank+=1
    return cols


def invariant(colors, m, l):
    eye = sp.eye(4)
    vectors=[eye[:,i] for i in range(4)]
    M=[sp.zeros(4) for _ in range(m)]
    for (i,j),c in zip(PAIRS, colors):
        if c: M[c-1][i,j]=M[c-1][j,i]=1
    pivot=next(i for i,c in enumerate(l) if c)
    null=sp.Matrix.vstack(*(l[pivot]*M[j]-l[j]*M[pivot] for j in range(m) if j!=pivot)).nullspace()
    if len(null)!=1:
        return None
    v=null[0]
    def mul(x,y):
        return sp.Matrix([(x.T*a*y)[0] for a in M])
    mv=v.T*M[pivot]
    if mv==sp.zeros(1,4) or (mv*v)[0]:
        return None
    H=extend([v],mv.nullspace())
    e,f=H[1:]
    x=extend(H,vectors)[-1]
    d=mul(x,v)
    G=sp.Matrix.hstack(mul(e,e),mul(e,f),mul(f,f))
    if G.rank()!=2 or G.row_join(d).rank()!=2:
        return None
    D=G.columnspace()
    kd=vector_columns(D)
    # All W/D and W/kd coordinates below are computed by annihilating covectors.
    modD=vector_columns(kd.T.nullspace()).T
    modl=vector_columns(d.T.nullspace()).T
    xe,xf=mul(x,e),mul(x,f)
    cross=sp.Matrix.hstack(xe,xf)
    hspace=(modD*cross).nullspace()
    if len(hspace)!=1:
        return None
    h0=hspace[0]
    h=e*h0[0]+f*h0[1]
    hs=mul(h,h)
    e2,ef,f2=[kd.gauss_jordan_solve(G[:,i])[0] for i in range(3)]
    def minor(a,b):
        return a[0]*b[1]-a[1]*b[0]
    # Branch-value quadratic on D: discr of det(y, e^2*S^2+2ef*S*T+f^2*T^2).
    def disc(y):
        return minor(y,ef)**2-minor(y,e2)*minor(y,f2)
    dl=kd.gauss_jordan_solve(d)[0]
    hl=kd.gauss_jordan_solve(hs)[0]
    # Two distinct branch values and three genuinely distinct markings.
    b0,b1=sp.eye(2)[:,0],sp.eye(2)[:,1]
    if (disc(b0+b1)-disc(b0)-disc(b1))**2==4*disc(b0)*disc(b1):
        return None
    if not disc(dl) or not disc(hl) or not minor(dl,hl):
        return None
    polar=disc(dl+hl)-disc(dl)-disc(hl)
    j=sp.cancel(polar**2/(disc(dl)*disc(hl)))
    xx=mul(x,x)
    if m==4:
        if sp.Matrix.hstack(modD*cross,modD*xx).rank()!=2:
            return None
        return j,'original'
    # Choose x'=x+a e+b f by xx'=0 modulo D and x'h=0 modulo kd (the line kl).
    mat=(2*modD*cross).col_join(modl*sp.Matrix.hstack(mul(e,h),mul(f,h)))
    rhs=(-modD*xx).col_join(-modl*mul(x,h))
    if mat.rank()!=2 or mat.row_join(rhs).rank()!=2:
        raise AssertionError("nonspecial marked direction should normalize uniquely")
    sol=mat.gauss_jordan_solve(rhs)[0]
    xx0=x+sol[0]*e+sol[1]*f
    kind='zero' if modl*mul(xx0,xx0)==sp.zeros(m-1,1) else 'nonzero'
    return j,kind


def scan(m):
    seen=set()
    counts=Counter()
    hits={}
    for cols in patterns(m):
        counts['unlabelled_colors']+=1
        if code(cols) in seen:
            continue
        seen.update(code(cols[i] for i in perm) for perm in PERMS)
        counts['input_orbits']+=1
        l=repeated_output(cols,m)
        if l is None:
            continue
        counts['quartic_signature']+=1
        result=invariant(cols,m,l)
        if result is None:
            continue
        counts['classified']+=1
        hits.setdefault(result,cols)
    print("colors",m,dict(counts),flush=True)
    for (j,kind),cols in sorted(hits.items()):
        print(kind,j,''.join(map(str,cols)),flush=True)
    return hits


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument('sizes',nargs='*',type=int,default=[3,4])
    args=parser.parse_args()
    found={m:scan(m) for m in args.sizes}
    if 3 in found and 4 in found:
        zero={j for j,k in found[3] if k=='zero'}
        nonzero={j for j,k in found[3] if k=='nonzero'}
        originals={j for j,k in found[4]}
        print("minimal exceptional invariants:",sorted((zero & nonzero)-originals))
