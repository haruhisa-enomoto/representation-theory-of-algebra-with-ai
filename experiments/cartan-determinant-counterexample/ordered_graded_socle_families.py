"""Flat graded quartic and sextic families of quotients of the ordered special fibers.

Coefficient (a,b) means t**a (1-t)**b. Nonoverlapping support plus an exponent
zero at each endpoint verifies subbundles simultaneously in all characteristics.
"""
from collections import Counter, defaultdict
from itertools import permutations
import json

def ordered_point():
    seed=[(2,1)]*2+[(0,2)]+[(1,0)]*2+[(2,1)]*2+[(0,2)]
    x=[(1,3)]*2+[(3,1)]+[(0,1)]*2+[(0,3)]*2+[(3,0)]
    z=[(3,0)]+[(2,0)]*4+[(2,3)]*4+[(3,1)]
    y=[(0,3)]*2+[(3,2)]+[(1,2)]*2+[(1,3)]*2
    arrows=[(3,0)]*2+[(3,1)]*2+seed+x+z+y+[(0,3),(1,3)]
    contractions={n:(37+i,2*(1-i)+c) for i in (0,1)
                  for c,n in enumerate(j for j,edge in enumerate(arrows) if edge==(i,1-i))}
    basis={(i,()):i for i in range(4)}
    for n,(u,v) in enumerate(arrows):
        for (s,word),j in list(basis.items()):
            if j==u:
                basis[s,word+contractions.get(n,(n,))]=v
    assert len(basis)==2503
    return arrows,{w for s,w in basis if w},set(contractions)


def symmetry(arrows,removed):
    g=list(range(39))
    for i,j in [(0,2),(1,3),(4,21),(5,23),(9,22),(10,24),(6,33),(11,34),
                (12,17),(13,18),(19,29),(20,14),(30,35),(31,36),(37,38)]:
        g[i],g[j]=j,i
    a=[1,0,2,3]
    for i,(s,t) in enumerate(arrows):
        if i not in removed:
            assert arrows[g[i]]==(a[s],a[t]) and g[g[i]]==i
    return lambda w:tuple(g[i] for i in w)


def tensors(g,extended):
    # U,V,W,T,S in the note. The outgoing fourth arrow is shared across all five.
    base={(6,9,12,19):(0,4),(37,2,12,19):(4,0),(6,21,17,19):(1,3),
          (18,20,17,19):(3,2),(18,3,12,19):(2,1)}
    if extended:
        base={(0,)+w+(30,):v for w,v in base.items()}
    return [base,{g(w):(b,a) for w,(a,b) in base.items()}]


def contractions(generator,n):
    length=len(next(iter(generator)))
    parts=defaultdict(dict)
    for w,ab in generator.items():
        for j in range(length-n+1):
            # A common prefix and suffix specify a two-sided coordinate contraction.
            out=parts[j,w[:j],w[j+n:]]
            assert w[j:j+n] not in out
            out[w[j:j+n]]=ab
    return list(parts.values())


def normalized(row):
    a=min(u for u,v in row.values())
    b=min(v for u,v in row.values())
    return tuple(sorted((word,(u-a,v-b)) for word,(u,v) in row.items()))


def verify(extended):
    arrows,normal,removed=ordered_point()
    g=symmetry(arrows,removed)
    generators=tensors(g,extended)
    N=6 if extended else 4
    profiles=[[[int(i==j) for j in range(4)] for i in range(4)],
              [[sum(n not in removed and e==(i,j) for n,e in enumerate(arrows))
                for j in range(4)] for i in range(4)]]
    all_rows={}
    endpoints={}
    for n in range(2,N+1):
        rows=set(normalized(row) for F in generators for row in contractions(F,n))
        used=set()
        profile=Counter()
        for row in rows:
            words={w for w,v in row}
            assert not words&used, (n,words&used)
            used|=words
            ep={(arrows[w[0]][0],arrows[w[-1]][1]) for w in words}
            assert len(ep)==1
            profile[next(iter(ep))]+=1
            for w,(a,b) in row:
                if a==0:assert w in normal,(n,'zero',w)
                if b==0:assert g(w) in normal,(n,'one',w)
            assert min(a for w,(a,b) in row)==min(b for w,(a,b) in row)==0
            assert tuple(sorted((g(w),(b,a)) for w,(a,b) in row)) in rows
        all_rows[n]=rows
        profiles.append([[profile[i,j] for j in range(4)] for i in range(4)])
        endpoints[n]=[dict(t0=[w for w,(a,b) in row if a==0],
                           t1=[w for w,(a,b) in row if b==0]) for row in sorted(rows)]
    # Contract a normalized row itself. Every resulting vector is a monomial
    # multiple of a lower normalized row, also at the two parameter endpoints.
    for n in range(3,N+1):
        for row in all_rows[n]:
            for part in contractions(dict(row),n-1):
                assert normalized(part) in all_rows[n-1]
    assert all(len(z['t0'])==len(z['t1'])==1 for rs in endpoints.values() for z in rs)
    sizes=[sum(map(sum,h)) for h in profiles]
    cartan=[[sum(h[i][j] for h in profiles) for j in range(4)] for i in range(4)]
    folded=[[cartan[i][0]+cartan[i][1],cartan[i][2],cartan[i][3]] for i in (0,2,3)]
    from math import prod
    def det(m):
        n=len(m)
        return sum((-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))*
                   prod(m[i][p[i]] for i in range(n)) for p in permutations(range(n)))
    determinants=[det(cartan),det(folded)]
    assert determinants==([-28,-14] if extended else [52,26])
    diagonal_one=[w for w in normal if len(w)==4 and arrows[w[0]][0]==arrows[w[-1]][1]==1]
    assert len(diagonal_one)==8 and max(map(len,normal))==7
    assert all(w[j:j+4] not in diagonal_one for w in normal if len(w)==7 for j in range(4))
    return dict(layer_dimensions=sizes,dimension=sum(sizes),Peirce_layers=profiles,
                cartan=cartan,ordinary_and_orbit_determinants=determinants,
                endpoint_coordinates=endpoints)


def row(terms):
    return normalized({tuple(w):v for w,v in terms})

def pure(*letters):
    return row([(letters,(0,0))])

def reflected(v,g):
    return row([(g(w),(b,a)) for w,(a,b) in v])

def unit_family(repair):
    from math import prod
    arrows,legal,removed=ordered_point()
    g=symmetry(arrows,removed)
    top=tensors(g,True)
    rows={n:set(normalized(r) for F in top for r in contractions(F,n)) for n in range(2,7)}
    def orbit(n,r):
        twin=reflected(r,g)
        assert r not in rows[n] and twin not in rows[n]
        rows[n].update([r,twin])
    orbit(2,pure(18,29))
    orbit(2,pure(37,3))
    orbit(2,row([((6,10),(0,1)),((18,14),(1,0))]))
    orbit(3,pure(0,18,29))
    orbit(3,pure(0,37,3))
    xs=set(range(25,29))
    b=32
    if repair:
        for a in xs:orbit(2,pure(a,b))
        orbit(2,pure(17,20))
        orbit(2,row([((37,2),(0,1)),((17,14),(1,0))]))
        orbit(3,pure(18,29,35))
        orbit(2,row([((21,37),(0,0)),((4,38),(0,0))]))
        orbit(2,row([((0,30),(0,0)),((2,35),(0,0))]))
    profiles=[[[int(i==j) for j in range(4)] for i in range(4)],
              [[sum(n not in removed and e==(i,j) for n,e in enumerate(arrows))
                for j in range(4)] for i in range(4)]]
    for n in range(2,7):
        family=rows[n]
        mat=Counter()
        # Each row has a coordinate disjoint from the others and nonzero on the
        # indicated stratum. These chosen columns give a diagonal maximal minor.
        for tag in ('open','zero','one'):
            def support(r):
                return {w for w,(a,b) in r if tag=='open' or (a if tag=='zero' else b)==0}
            mult=Counter(w for r in family for w in support(r))
            assert all(any(mult[w]==1 for w in support(r)) for r in family)
        for r in family:
            assert reflected(r,g) in family
            sides={(arrows[w[0]][0],arrows[w[-1]][1]) for w,v in r}
            assert len(sides)==1
            mat[next(iter(sides))]+=1
            for w,(a,bexp) in r:
                if a==0:assert w in legal
                if bexp==0:assert g(w) in legal
                if set(w)&(xs|{b}):
                    assert repair and n==2 and len(r)==1 and w[0] in xs and w[1]==b
            if n>=3:
                for v in contractions(dict(r),n-1):
                    assert normalized(v) in rows[n-1]
        profiles.append([[mat[i,j] for j in range(4)] for i in range(4)])
    H=[[sum(h[i][j] for h in profiles) for j in range(4)] for i in range(4)]
    F=[[H[i][0]+H[i][1],H[i][2],H[i][3]] for i in (0,2,3)]
    def det(m):
        n=len(m)
        return sum((-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))*
                   prod(m[i][p[i]] for i in range(n)) for p in permutations(range(n)))
    assert [det(H),det(F),H[0][0]-H[0][1]]==[1,-1,-1]
    for unused in (11,31,34,36):
        assert all(unused not in w for family in rows.values() for r in family for w,c in r)
    return dict(layer_sizes=[sum(map(sum,h)) for h in profiles],dimension=sum(map(sum,H)),
                H=H,fixed=F,full_fixed_anti=[det(H),det(F),H[0][0]-H[0][1]],
                selected_word_support=('four pure products a*32 only' if repair else 'empty'))
def tight_diagonals():
    from math import prod
    Q,normal,removed=ordered_point()
    g=symmetry(Q,removed)
    sextic=tensors(g,True)
    V=[[sum(r not in removed and a==(i,j) for r,a in enumerate(Q)) for j in range(4)] for i in range(4)]
    rows={n:set(normalized(r) for f in sextic for r in contractions(f,n)) for n in range(2,7)}
    old={n:set(v) for n,v in rows.items()}
    f=tensors(g,False)[0]
    cross={w[:-1]+(29,):val for w,val in f.items()}
    for F in [cross,{g(w):(b,a) for w,(a,b) in cross.items()}]:
        for n in (2,3,4):
            rows[n].update(normalized(r) for r in contractions(F,n))
    assert rows[2]==old[2], 'cross quartic must leave diagonal rows free to perturb'
    assert [len(rows[n]-old[n]) for n in (3,4)]==[6,2]
    def orbit(n,r):
        v={r,reflected(r,g)}
        assert v.isdisjoint(rows[n])
        rows[n].update(v)
        return v
    orbit(2,pure(18,29))
    orbit(2,pure(37,3))
    orbit(2,row([((6,10),(0,1)),((18,14),(1,0))]))
    orbit(2,row([((37,2),(0,1)),((17,14),(1,0))]))
    orbit(3,pure(0,18,29))
    orbit(3,pure(0,37,3))
    orbit(3,pure(18,29,35))
    diag=set()
    for r in [pure(17,20),pure(18,19),pure(25,32),pure(26,32),
              row([((0,30),(0,0)),((2,35),(0,0))]),
              row([((1,30),(0,0)),((3,35),(0,0))])]:
        diag.update(orbit(2,r))
    assert len(diag)==8
    profile=[[[int(i==j) for j in range(4)] for i in range(4)],V]
    for n,rs in rows.items():
        for h in ('open','zero','one'):
            def supp(v):
                return {w for w,(a,b) in v if h=='open' or (a if h=='zero' else b)==0}
            c=Counter(w for r in rs for w in supp(r))
            assert all(any(c[w]==1 for w in supp(r)) for r in rs)
        mat=Counter()
        for r in rs:
            assert reflected(r,g) in rs
            ends={(Q[w[0]][0],Q[w[-1]][1]) for w,ab in r}
            assert len(ends)==1
            mat[next(iter(ends))]+=1
            for w,(a,b) in r:
                if a==0:assert w in normal
                if b==0:assert g(w) in normal
            if n>=3:
                for v in contractions(dict(r),n-1):
                    r1=normalized(v)
                    assert r1 in rows[n-1]
                    if n==3:assert r1 not in diag
        profile.append([[mat[i,j] for j in range(4)] for i in range(4)])
    equations={}
    for i,j in [(0,2),(0,3),(2,3)]:
        cols=[]
        for r in sorted(old[2]):
            active=[w for w,v in r if (Q[w[0]][0],Q[w[0]][1],Q[w[-1]][1]) in [(i,j,i),(j,i,j)]]
            assert len(active)<=1
            cols.extend(active)
        equations[f'{i},{j}']=cols
    assert set(equations['0,3'])=={(0,17),(0,18),(0,37),(1,17),(20,17),(18,20),(17,19),(19,30)}
    assert equations['0,2']==[(6,21)] and equations['2,3']==[]
    H=[[sum(h[i][j] for h in profile) for j in range(4)] for i in range(4)]
    def fold(h):return [[h[i][0]+h[i][1],h[i][2],h[i][3]] for i in (0,2,3)]
    def det(h):
        n=len(h)
        return sum((-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))*
                   prod(h[i][p[i]] for i in range(n)) for p in permutations(range(n)))
    F=fold(H)
    assert [det(H),det(F),H[0][0]-H[0][1]]==[1,-1,-1]
    base=[[4,2,2,9],[2,4,2,9],[5,5,1,8],[9,9,3,19]]
    inc=[[H[i][j]-base[i][j] for j in range(4)] for i in range(4)]
    old2=Counter((Q[r[0][0][0]][0],Q[r[0][0][-1]][1]) for r in old[2])
    bip=[[V[i][j] if (i<2)!=(j<2) else 0 for j in range(4)] for i in range(4)]
    rel=[[old2[i,j]+inc[i][j] if (i<2)==(j<2) else 0 for j in range(4)] for i in range(4)]
    A,R=fold(bip),fold(rel)
    w=[5,8,5]
    m=[sum((16*int(i==j)-4*A[i][j]+R[i][j])*w[j] for j in range(3)) for i in range(3)]
    assert m==[-29,-6,-4]
    return dict(layer_sizes=[sum(map(sum,h)) for h in profile],H=H,fold=F,added_dimensions=inc,
                rank_one_base_equations=equations,determinants=[1,-1,-1],
                bipartite_generators=A,bipartite_relation_bound=R,GS_test=m)
if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tight-diagonals", action="store_true")
    if parser.parse_args().tight_diagonals:
        print(json.dumps(tight_diagonals(), indent=2))
        raise SystemExit
    record = {
        "quartic": verify(False),
        "sextic": verify(True),
        "first_unit": unit_family(False),
        "fixed_vertex_repair": unit_family(True),
    }
    print(json.dumps(record, indent=1, sort_keys=True))
