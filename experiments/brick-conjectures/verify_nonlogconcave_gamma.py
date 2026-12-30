"""Exact QPA certificate for the twelve-vertex non-log-concave gamma-vector.

This does not refute h-log-concavity or gamma nonnegativity.
Run with PYTHONPATH=. and --generate, then without --generate to verify.
"""
import argparse
import importlib.metadata
from datetime import datetime
import json,time
from functools import lru_cache
from pathlib import Path
import qpa
EDGES=[(1,0),(1,2),(1,4),(0,5),(8,0),(0,10),(0,11),(3,2),(5,6),(7,6),(8,9)]
N=12


def generate(path):
    start=time.monotonic()
    remaining=set(range(len(EDGES)));pieces=[]
    while remaining:
        todo=[remaining.pop()]
        for i in todo:
            a,b=EDGES[i]
            for j in list(remaining):
                c,d=EDGES[j]
                if a==c or b==d:remaining.remove(j);todo.append(j)
        pieces.append(todo)
    field=qpa.Field.rational()
    arrows=[(str(a),str(b),f'a{i}') for i,(a,b) in enumerate(EDGES)]
    A=qpa.QuotientAlgebra.truncated(field,qpa.Quiver(list(map(str,range(N))),arrows),2)
    desc=[{'dimensions':m.dimension_vector,'actions':[]} for m in A.simple_modules()]
    piece_records=[]
    for piece in pieces:
        vs=sorted({v for i in piece for v in EDGES[i]});aa=[arrows[i] for i in piece]
        B=qpa.PathAlgebra(field,qpa.Quiver(list(map(str,vs)),aa));seen=set()
        for p in B.indecomposable_projectives():
            m=p
            while not m.is_zero:
                dims=tuple(m.dimension_vector);assert dims not in seen;seen.add(dims)
                if sum(dims)>1:
                    full=[0]*N
                    for v,d in zip(vs,dims):full[v]=d
                    actions=[]
                    for (a,b,name),mat in zip(aa,m.arrow_matrices):
                        if full[int(a)] and full[int(b)]:
                            assert all(int(x.denominator)==1 for row in mat for x in row)
                            actions.append((name,[[int(x.numerator) for x in row] for row in mat]))
                    desc.append({'dimensions':full,'actions':actions})
                m=m.tr_d()
        piece_records.append({'vertices':vs,'arrows':piece,'positive_roots':len(seen)})
    print('pieces',piece_records,'modules',len(desc),flush=True)
    assert len(desc)==79 and len({tuple(d['dimensions']) for d in desc})==79
    mods=[A.module_from_integer_matrices(d['dimensions'],d['actions']) for d in desc]
    H=[[len(a.hom_basis_to(b)) for b in mods] for a in mods]
    assert all(H[i][i]==1 for i in range(79))
    adj=[sum(1<<j for j in range(79) if i!=j and not H[i][j] and not H[j][i]) for i in range(79)]
    @lru_cache(None)
    def poly(mask):
        if not mask:return (1,)
        v=(mask&-mask).bit_length()-1;rest=mask^(1<<v)
        a=poly(rest);b=poly(rest&adj[v]);out=list(a)+[0]*max(0,len(b)+1-len(a))
        for i,c in enumerate(b):out[i+1]+=c
        return tuple(out)
    h=poly((1<<79)-1)
    assert h==(1,79,1221,8168,29011,60177,76386,60177,29011,8168,1221,79,1)
    data={'date':datetime.now().astimezone().isoformat(),'agent':'/root','engine':'qpa Python bindings','qpa_version':importlib.metadata.version('qpa-rust'),'field':'Q','module_side':'right, row-vector arrow actions','relations':'all length-two paths zero','dimension':int(A.dimension()),'arrows':arrows,'pieces':piece_records,'modules':desc,'hom':H,'h':h,'seconds':time.monotonic()-start}
    path.write_text(json.dumps(data))
    print('QPA Hom-table count',h,'seconds',data['seconds'],flush=True)


def verify(path):
    from math import comb
    from lib.finite_cliques import graph_cliques
    data=json.loads(path.read_text())
    expected=[1,79,1221,8168,29011,60177,76386,60177,29011,8168,1221,79,1]
    gam=[1,67,485,1053,578,48,4]
    arrows=[(str(a),str(b),f'a{i}') for i,(a,b) in enumerate(EDGES)]
    assert data['arrows']==[list(a) for a in arrows]
    assert data['field']=='Q' and data['relations']=='all length-two paths zero'
    assert [p['positive_roots'] for p in data['pieces']]==[63,12,6]
    algebra=qpa.QuotientAlgebra.truncated(qpa.Field.rational(),qpa.Quiver(list(map(str,range(N))),arrows),2)
    assert int(algebra.dimension())==data['dimension']==23
    modules=[algebra.module_from_integer_matrices(d['dimensions'],[(name,matrix) for name,matrix in d['actions']]) for d in data['modules']]
    assert len(modules)==79 and len({tuple(m.dimension_vector) for m in modules})==79
    hom=[[len(a.hom_basis_to(b)) for b in modules] for a in modules]
    assert hom==data['hom'] and all(hom[i][i]==1 for i in range(79))
    edges={(i,j) for i in range(79) for j in range(i+1,79) if not hom[i][j] and not hom[j][i]}
    counts=[1]+[0]*N
    for clique in graph_cliques(range(79),edges,1,N):counts[len(clique)]+=1
    assert counts==data['h']==expected
    expanded=[0]*(N+1)
    for i,c in enumerate(gam):
        for j in range(N-2*i+1):expanded[i+j]+=c*comb(N-2*i,j)
    assert expanded==expected
    assert gam[5]**2-gam[4]*gam[6]==-8
    assert all(expected[i]**2>expected[i-1]*expected[i+1] for i in range(1,N))
    result={'date':datetime.now().astimezone().isoformat(),'agent':'/root','qpa_version':importlib.metadata.version('qpa-rust'),'field':'Q','dimension':23,'bricks':79,'hom_entries':79**2,'h':expected,'gamma':gam,'gamma_log_concavity_margin_at_5':-8,'h_strictly_log_concave':True,'completeness':'Dynkin E7, D4 and A3 zero-node decomposition, proved in the note'}
    path.with_name(path.stem+'.verification.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--generate',action='store_true')
    parser.add_argument('--certificate',type=Path,default=Path('data/brick-conjectures/nonlogconcave-gamma.json'))
    args=parser.parse_args()
    args.certificate.parent.mkdir(parents=True,exist_ok=True)
    if args.generate:generate(args.certificate)
    else:verify(args.certificate)
