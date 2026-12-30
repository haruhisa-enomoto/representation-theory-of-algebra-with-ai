"""Verify five finite control tests over GF(3) using native QPA operations.

Run from the repository root with uv run. This is a fixed certificate
calculation, not an enumeration of bands or a claim that every test passes.
"""
import argparse
import json
from datetime import datetime
from importlib.metadata import version
from pathlib import Path
import qpa
from functools import reduce
from operator import mul
F=qpa.Field.prime(3)
arrows=[(0,0,'e'),(0,1,'a'),(1,1,'h'),(1,2,'b'),(2,2,'u'),(2,0,'c')]
ends={a:(s,t) for s,t,a in arrows}
Q=qpa.Quiver(['v0','v1','v2'],[(f'v{s}',f'v{t}',a) for s,t,a in arrows])
P=qpa.PathAlgebra(F,Q)
def path(w):return reduce(mul,(P.generator(a) for a in w))
pairs=[('ab','eahbu'),('ee','ahbuc'),('bc','hbuce'),('hh','bucea'),('ca','uceah'),('uu','ceahb')]
A=P.quotient([path(x) for pair in pairs for x in pair])

def vertices(v,w):
    vs=[v]
    for x in w:
        s,t=ends[x.lower()];vs.append(t if x.islower() else s)
    return vs

def make(vs,dims,edges):
    dv=[sum(d for v,d in zip(vs,dims) if v==j) for j in range(3)]
    off=[sum(dims[j] for j in range(i) if vs[j]==vs[i]) for i in range(len(vs))]
    mats={a:[[0]*dv[t] for _ in range(dv[s])] for s,t,a in arrows if dv[s] and dv[t]}
    for a,j,k,m in edges:
        if a in mats:
            for r,row in enumerate(m):
                for c,x in enumerate(row):mats[a][off[j]+r][off[k]+c]+=x
    M=A.module_from_integer_matrices(dv,[(a,m) for a,m in mats.items() if any(any(r) for r in m)])
    return M,off

def string(v,w):
    vs=vertices(v,w);es=[]
    for i,x in enumerate(w):
        j,k=(i,i+1) if x.islower() else (i+1,i)
        es.append((x.lower(),j,k,[[1]]))
    return make(vs,[1]*len(vs),es)[0]

def T(v,w,q,kind):
    vs=vertices(v,w)[:-1];b,c=(1,0) if kind=='I1' else (2,3)
    dims=[b]*len(w);dims[q]=c;es=[];incoming=0
    for i,x in enumerate(w):
        j,k=(i,(i+1)%len(w)) if x.islower() else ((i+1)%len(w),i)
        m=[[0]*dims[k] for _ in range(dims[j])]
        if k==q:
            if kind=='P1':
                for l in range(2):m[l][l+incoming]=1
            incoming+=1
        else:
            for l in range(b):m[l][l]=1
        es.append((x.lower(),j,k,m))
    assert incoming==2
    return make(vs,dims,es)

def rank(rows,d):
    rows=[r for r in rows if any(not x.is_zero for x in r)]
    return d-len(qpa.complement_in_full_row_space(rows,F)) if rows else 0

def encode_module(M):
    return {"dimension_vector": M.dimension_vector,
            "arrow_matrices": [[[x.representative for x in row] for row in mat]
                               for mat in M.arrow_matrices]}

def encode_rows(rows):
    return [[x.representative for x in row] for row in rows]

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=Path(
        'data/ringel-combinatorial-survey/band-syzygy-control.json'))
    args=parser.parse_args()
    assert A.dimension() == '27'
    results=[]
    for v,w in [(0,'CUce'),(0,'CUcE'),(1,'AeCuBh')]:
        assert vertices(v,w)[-1] == v
        assert all(w[i].swapcase()!=w[(i+1)%len(w)] for i in range(len(w)))
        assert all(w!=w[:d]*(len(w)//d) for d in range(1,len(w))
                   if len(w)%d==0)
        for pair in pairs:
            for relation in pair:
                inverse=''.join(x.upper() for x in reversed(relation))
                assert relation not in w*3 and inverse not in w*3
        vs=vertices(v,w)[:-1]
        for q in range(len(w)):
            if not (w[q].isupper() and w[q-1].islower()):continue
            N,on=T(v,w,q,'I1');M,om=T(v,w,q,'P1')
            en=N.endomorphism_algebra()
            assert en.dimension-len(en.radical_basis_matrices)==1
            C=[];short=0
            for length in range(1,len(w)):
                for start in range(len(w)):
                    U=string(vs[start],(w+w)[start:start+length-1])
                    if U.isomorphic_to(N) or any(U.isomorphic_to(V) for V in C):continue
                    C.append(U);short+=1
            for f in N.irreducible_morphisms_starting_in():
                U=f.range
                if not any(U.isomorphic_to(V) for V in C):C.append(U)
            B=M.hom_basis_with_coefficients_to(N)
            frows=[]
            for t in range(2):
                mats=[[[0]*max(1,dn) for _ in range(max(1,dm))] for dm,dn in zip(M.dimension_vector,N.dimension_vector)]
                for i,p in enumerate(vs):
                    if i!=q:mats[p][om[i]+t][on[i]]=1
                frows.append(B.coefficients(M.homomorphism_to(N,mats)))
            rows=[]
            for U in C:
                rows += [B.coefficients(g.compose(h)) for g in M.hom_basis_to(U) for h in U.hom_basis_to(N)]
            r=rank(rows,B.dimension);inter=r+rank(frows,B.dimension)-rank(rows+frows,B.dimension)
            expected=(4,2) if w=='CUce' else ((3,1) if w=='CUcE' else (6,4))
            assert (B.dimension,r)==expected, (w,q,B.dimension,r)
            assert rank(frows,B.dimension)==2
            assert inter==0, (w,q,inter)
            result={'word':w,'initial_vertex':v,'sink_position':q,
                    'short_control_count':short,'hom_dimension':B.dimension,
                    'factor_dimension':r,'intersection_dimension':inter,
                    'I1_endomorphism_dimension':en.dimension,
                    'I1_endomorphism_radical_dimension':len(en.radical_basis_matrices),
                    'P1_image':encode_module(M),'I1_image':encode_module(N),
                    'controls':[encode_module(x) for x in C],
                    'source_hom_coordinates':encode_rows(frows),
                    'factor_composite_coordinates':encode_rows(rows)}
            results.append(result)
            print(json.dumps({k:result[k] for k in
                ['word','sink_position','hom_dimension','factor_dimension',
                 'intersection_dimension']}),flush=True)
    assert len(results)==5
    certificate={'date':datetime.now().astimezone().isoformat(),
                 'backend':'qpa-rust','version':version('qpa-rust'),
                 'field':3,'conventions':'right modules; row actions; traversal-order paths',
                 'vertices':[0,1,2],'arrows':arrows,
                 'monomial_relations':[x for pair in pairs for x in pair],
                 'algebra_dimension':27,'results':results}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(certificate,indent=2)+'\n')
    print(f'Verified {len(results)} cases; wrote {args.output}')
