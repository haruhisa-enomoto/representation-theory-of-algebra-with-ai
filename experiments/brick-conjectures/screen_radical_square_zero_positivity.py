"""Finite positivity screens using the proved zero-node polynomial identity.

This is a combinatorial calculation, not a replacement module engine.
Use --mode weights for the finite Dynkin weight verification.
Tree enumeration needs: uv run --with networkx==3.6.1 python ...
All output scopes are explicitly finite; no general log-concavity claim follows.
"""
import argparse
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import product
import json
from math import comb
from pathlib import Path
import time

BASE=Path('data/brick-conjectures/radical-square-zero-positivity')
def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return tuple(c)
def add(a,b,scale=1):
    c=list(a)+[0]*max(0,len(b)-len(a))
    for i,x in enumerate(b):c[i]+=scale*x
    return tuple(c)
def gamma(h):
    n=len(h)-1;r=list(h);g=[]
    for i in range(n//2+1):
        g.append(r[i])
        for j in range(n-2*i+1):r[i+j]-=g[-1]*comb(n-2*i,j)
    assert not any(r),(h,r)
    return tuple(g)
@lru_cache(None)
def dynkin(kind,n):
    if kind=='A':return tuple(comb(n+1,k)*comb(n+1,k+1)//(n+1) for k in range(n+1))
    if kind=='D':return tuple(1 if k in (0,n) else comb(n,k)**2-n*comb(n-1,k-1)*comb(n-1,k)//(n-1) for k in range(n+1))
    return {6:(1,36,204,351,204,36,1),7:(1,63,546,1470,1470,546,63,1),8:(1,120,1540,6120,9518,6120,1540,120,1)}[n]

def graph_parts(n,edges):
    adj=[[] for _ in range(n)]
    for a,b in edges:adj[a].append(b);adj[b].append(a)
    unseen=set(range(n));parts=[]
    while unseen:
        v=next(iter(unseen));unseen.remove(v);todo=[v];vs=[v]
        for u in todo:
            for w in adj[u]:
                if w in unseen:unseen.remove(w);todo.append(w);vs.append(w)
        parts.append(vs)
    return adj,parts

def key(n,edges):
    adj,_=graph_parts(n,edges);arcs=set(edges)
    degree=list(map(len,adj));leaves=[i for i,d in enumerate(degree) if d<=1];left=n
    while left>2:
        left-=len(leaves);new=[]
        for v in leaves:
            for w in adj[v]:
                degree[w]-=1
                if degree[w]==1:new.append(w)
        leaves=new
    def rooted(v,p,op):
        return tuple(sorted(((int((v,w) in arcs)^op,rooted(w,v,op)) for w in adj[v] if w!=p)))
    return min(rooted(v,-1,op) for v in leaves for op in (0,1))

CACHE={}
def polynomial(n,edges):
    if not n:return (1,)
    adj,parts=graph_parts(n,edges)
    if len(parts)>1:
        h=(1,)
        for vs in parts:
            remap={v:i for i,v in enumerate(vs)}
            p=polynomial(len(vs),tuple((remap[a],remap[b]) for a,b in edges if a in remap))
            if p is None:return None
            h=mul(h,p)
        return h
    code=key(n,edges)
    if code in CACHE:return CACHE[code]
    ins=Counter(b for a,b in edges);outs=Counter(a for a,b in edges)
    mixed=[v for v in range(n) if ins[v] and outs[v]]
    if mixed:
        v=max(mixed,key=lambda v:ins[v]*outs[v])
        b=polynomial(n,tuple((a,b) for a,b in edges if b!=v))
        c=polynomial(n,tuple((a,b) for a,b in edges if a!=v)) if b is not None else None
        if b is None or c is None:h=None
        else:
            d=polynomial(n,tuple((a,b) for a,b in edges if a!=v and b!=v))
            assert d is not None
            h=add(add(b,c),d,-1)
    else:
        degrees=list(map(len,adj));branches=[v for v,d in enumerate(degrees) if d>2]
        if not branches:h=dynkin('A',n)
        elif len(branches)!=1 or degrees[branches[0]]!=3:h=None
        else:
            v=branches[0];arms=[]
            for u in adj[v]:
                last=v;length=1
                while len(adj[u])==2:
                    w=next(w for w in adj[u] if w!=last);last,u=u,w;length+=1
                arms.append(length)
            arms.sort()
            if arms[:2]==[1,1]:h=dynkin('D',n)
            elif arms in ([1,2,2],[1,2,3],[1,2,4]):h=dynkin('E',n)
            else:h=None
    CACHE[code]=h
    return h

def run(n):
    import networkx as nx
    start=time.monotonic();seen=set();polys={};finite=0;infinite=0;bad=[]
    nearest=None;near=None
    for tree in nx.nonisomorphic_trees(n):
        edges=list(tree.edges())
        for signs in product((0,1),repeat=n-2):
            arcs=tuple((b,a) if s else (a,b) for (a,b),s in zip(edges,(0,)+signs))
            code=key(n,arcs)
            if code in seen:continue
            seen.add(code);h=polynomial(n,arcs)
            if h is None:infinite+=1;continue
            finite+=1
            if h in polys:continue
            g=gamma(h)
            ratios=[Fraction(h[i]**2,h[i-1]*h[i+1]) for i in range(1,n)]
            r=min(ratios)
            row={'arrows':arcs,'h':h,'gamma':g,'ratio':str(r),'index':ratios.index(r)+1}
            polys[h]=row
            if nearest is None or r<nearest:nearest=r;near=row
            if r<1 or min(g)<0:bad.append(row);print('FAIL',n,row,flush=True)
    result={'n':n,'oriented_trees_up_to_isomorphism_and_opposite':len(seen),'finite':finite,'infinite':infinite,'distinct_polynomials':len(polys),'nearest':near,'bad':bad,'rows':list(polys.values()),'seconds':time.monotonic()-start}
    (BASE/f'trees-{n}.json').write_text(json.dumps(result))
    print({k:v for k,v in result.items() if k not in ('rows','bad')},flush=True)



def run_pairs():
    parts={};start=time.monotonic()
    for kind,n in [('A',i) for i in range(2,21)]+[('D',i) for i in range(4,21)]+[('E',i) for i in (6,7,8)]:
        edges=([(i,i+1) for i in range(n-1)] if kind=='A' else [(0,1),(0,2),(0,3)]+[(i,i+1) for i in range(3,n-1)] if kind=='D' else [(0,1),(0,2),(2,3),(0,4)]+[(i,i+1) for i in range(4,n-1)])
        colors={0:0}
        while len(colors)<n:
            for a,b in edges:
                if a in colors:colors[b]=1-colors[a]
                elif b in colors:colors[a]=1-colors[b]
        arcs=[(a,b) if colors[a]==0 else (b,a) for a,b in edges]
        h=dynkin(kind,n)
        for v in range(n):
            vs=[i for i in range(n) if i!=v];remap={v:i for i,v in enumerate(vs)}
            d=polynomial(n-1,tuple((remap[a],remap[b]) for a,b in arcs if a!=v and b!=v))
            parts.setdefault((h,d),(kind,n,v))
    rows=[];nearest=None;near=None;seen=set()
    for ((p,d),a),((q,e),b) in itertools.combinations_with_replacement(parts.items(),2):
        h=add(add(mul(p,e),mul(d,q)),mul((1,1),mul(d,e)),-1)
        if h in seen:continue
        seen.add(h);g=gamma(h)
        ratio,i=min((Fraction(h[i]**2,h[i-1]*h[i+1]),i) for i in range(1,len(h)-1))
        row={'first':a,'second':b,'h':h,'gamma':g,'ratio':str(ratio),'index':i}
        if nearest is None or ratio<nearest:nearest=ratio;near=row
        if min(g)<0 or ratio<1:print('FAIL',row,flush=True);rows.append(row)
    result={'rooted_polynomial_pairs':len(parts),'distinct_gluings':len(seen),'nearest':near,'bad':rows,'seconds':time.monotonic()-start}
    (BASE/'pair-gluing.json').write_text(json.dumps(result))
    print(result,flush=True)


def run_decorated():
    start=time.monotonic();gadgets={}
    for kind,n in [('A',i) for i in range(2,9)]+[('D',i) for i in range(4,9)]+[('E',i) for i in (6,7,8)]:
        edges=([(i,i+1) for i in range(n-1)] if kind=='A' else [(0,1),(0,2),(0,3)]+[(i,i+1) for i in range(3,n-1)] if kind=='D' else [(0,1),(0,2),(2,3),(0,4)]+[(i,i+1) for i in range(4,n-1)])
        color={0:0}
        while len(color)<n:
            for a,b in edges:
                if a in color:color[b]=1-color[a]
                elif b in color:color[a]=1-color[b]
        arcs=[(a,b) if color[a]==0 else (b,a) for a,b in edges]
        g=gamma(dynkin(kind,n))
        for v in range(n):
            vs=[i for i in range(n) if i!=v];remap={v:i for i,v in enumerate(vs)}
            d=gamma(polynomial(n-1,tuple((remap[a],remap[b]) for a,b in arcs if a!=v and b!=v)))
            gadgets.setdefault((n,g,d),(kind,n,v))
    bad=[];nearest=None;near=None;cases=0
    for (m,g,d),spec in gadgets.items():
        e=add(g,d,-1);G=[(1,)];powers=[(1,)];runs=[(1,)]
        for n in range(1,31):
            powers.append(mul(powers[-1],d));runs.append(mul(powers[-1],gamma(dynkin('A',n))))
            cur=add(mul(e,G[n-1]),runs[n])
            for k in range(1,n):cur=add(cur,mul(mul(runs[k],e),G[n-k-1]))
            G.append(cur);rank=n*m
            h=[0]*(rank+1)
            for i,c in enumerate(cur):
                if c:
                    assert 2*i<=rank
                    for j in range(rank-2*i+1):h[i+j]+=c*comb(rank-2*i,j)
            ratio,idx=min((Fraction(h[i]**2,h[i-1]*h[i+1]),i) for i in range(1,rank))
            cases+=1;row={'gadget':spec,'path_vertices':n,'rank':rank,'ratio':str(ratio),'index':idx,'h':h,'gamma':cur}
            if nearest is None or ratio<nearest:nearest=ratio;near=row
            if ratio<1 or min(cur)<0:bad.append(row);print('FAIL',row,flush=True)
    result={'gadgets':len(gadgets),'cases':cases,'max_path_vertices':30,'max_rank':240,'bad':bad,'nearest':near,'seconds':time.monotonic()-start}
    (BASE/'decorated-paths.json').write_text(json.dumps(result))
    print({k:v for k,v in result.items() if k!='nearest'},'nearest ratio',float(nearest),'gadget',near['gadget'],flush=True)


def run_weights():
    """Check the finite exceptional table and the formal D-series identity."""
    import sympy as sp
    z,m=sp.symbols('z m')
    P=1+m+z*m*m
    t=m/P
    R=P/(1-z*m*m)
    D=t/2+(1-t/2+(1-4*z)*t*t/2)*R
    B=(D-1-t-t*t)/(t**3*P)-1-z*(t+2)*P
    positive=z*(1+m)*(1+2*z*m)*P/(1-z*m*m)
    assert sp.cancel(B-positive)==0
    rows=[]
    expected_e={6:(0,7,33,10),7:(0,16,119,98),8:(0,44,472,731,103)}
    for kind,n in [('A',i) for i in range(2,11)]+[('D',i) for i in range(4,13)]+[('E',i) for i in (6,7,8)]:
        edges=([(i,i+1) for i in range(n-1)] if kind=='A' else [(0,1),(0,2),(0,3)]+[(i,i+1) for i in range(3,n-1)] if kind=='D' else [(0,1),(0,2),(2,3),(0,4)]+[(i,i+1) for i in range(4,n-1)])
        color={0:0}
        while len(color)<n:
            for a,b in edges:
                if a in color:color[b]=1-color[a]
                elif b in color:color[a]=1-color[b]
        arcs=[(a,b) if color[a]==0 else (b,a) for a,b in edges]
        total=(0,)
        for mask in range(1<<(n-1)):
            h=polynomial(n,tuple(e for i,e in enumerate(arcs) if mask>>i&1))
            total=add(total,gamma(h),(-1)**(n-1-mask.bit_count()))
        assert min(total)>=0
        if kind=='A':assert total==(0,)+gamma(dynkin('A',n-2))
        if kind=='E':assert total==expected_e[n]
        rows.append({'type':kind,'rank':n,'edge_subsets':1<<(n-1),'weight':total})
    result={'sympy_version':sp.__version__,'D_formal_rational_identity':True,'rows':rows}
    (BASE/'weights.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mode',choices=['trees','pairs','decorated','weights','summary'],default='trees')
    parser.add_argument('--ranks',nargs='+',type=int,default=list(range(2,13)))
    parser.add_argument('--output-dir',type=Path,default=BASE)
    args=parser.parse_args()
    BASE=args.output_dir
    BASE.mkdir(parents=True,exist_ok=True)
    assert polynomial(8,((0,1),(0,2),(0,3),(4,0),(4,5),(4,6),(7,6)))==(1,31,231,689,980,689,231,31,1)
    if args.mode=='trees':
        for rank in args.ranks:
            if rank<2:parser.error('Tree ranks must be at least two.')
            run(rank)
    elif args.mode=='pairs':run_pairs()
    elif args.mode=='decorated':run_decorated()
    elif args.mode=='weights':run_weights()
    else:
        import sys
        rows=[]
        for rank in args.ranks:
            data=json.loads((BASE/f'trees-{rank}.json').read_text())
            rows.append({k:data[k] for k in ('n','oriented_trees_up_to_isomorphism_and_opposite','finite','infinite','distinct_polynomials','nearest')})
        result={'python_version':sys.version,'tree_rows':rows,'finite_total':sum(r['finite'] for r in rows),'ranks':args.ranks,'scope':'all orientations of all simple undirected trees in the listed ranks, modulo directed isomorphism and opposite'}
        (BASE/'summary.json').write_text(json.dumps(result,indent=2)+'\n')
        print('Finite cases:',result['finite_total'])
