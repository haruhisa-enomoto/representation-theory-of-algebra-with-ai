"""Check pairwise completion on the previously certified finite gentle catalog.

This is a new computation on 268 saved presentations, not a new enumeration
of their module categories. QPA supplies all new Hom calculations.
"""
import argparse
from collections import Counter, defaultdict
from datetime import datetime
from importlib.metadata import version
from itertools import combinations
import json
from pathlib import Path
import platform
import time

import qpa

SOURCE=Path('data/g-fan-classification/rank-four-finite-gentle-gf5.json')
VERIFIED=SOURCE.with_name(SOURCE.stem+'-verification.json')
OUT=Path('data/brick-conjectures/gentle-rank-four-completion.json')


def bits(mask):
    while mask:
        bit=mask&-mask
        yield bit.bit_length()-1
        mask-=bit


def check(row):
    path=qpa.PathAlgebra(qpa.Field.prime(5),qpa.Quiver(
        [str(i) for i in range(4)],[(str(i),str(j),f'a{i}{j}') for i,j in row['arrows']]))
    A=path.quotient([path.generator(f'a{i}{j}')*path.generator(f'a{j}{k}')
                     for i,j,k in row['relations']])
    modules=[A.module_from_integer_matrices(m['dimension_vector'],
             [(name,matrix) for name,matrix in m['arrow_matrices']]) for m in row['modules']]
    N=len(modules)
    H=[[len(M.hom_basis_to(L)) for L in modules] for M in modules]
    # A nonzero module over F5 is a brick here exactly when dim End=1:
    # indecomposable finite string modules are absolutely indecomposable.
    bricks={i for i in range(N) if H[i][i]==1}
    gv={tuple(row['module_g_vectors'][i]):i for i in row['rigid_module_indices']}
    negative={tuple(-int(i==j) for j in range(4)):i for i in range(4)}
    rays=[tuple(v) for v in row['rays']]
    classes=[]
    for cone in row['maximal_cones']:
        selected=[gv[rays[i]] for i in cone if rays[i] in gv]
        omitted=[negative[rays[i]] for i in cone if rays[i] in negative]
        assert len(selected)+len(omitted)==4
        # Fac T = {M: Hom(M,tau T)=0=Hom(P,M)}.
        classes.append(sum(1<<j for j,m in enumerate(modules)
                           if all(row['tau_hom_dimensions'][j][i]==0 for i in selected)
                           and all(m.dimension_vector[i]==0 for i in omitted)))
    assert len(set(classes))==len(classes)
    walls=defaultdict(list)
    for k,cone in enumerate(row['maximal_cones']):
        for wall in combinations(cone,3):walls[tuple(wall)].append(k)
    facets=[set() for _ in classes]
    covers=[]
    for adjacent in walls.values():
        assert len(adjacent)==2
        a,b=adjacent
        if classes[b]&classes[a]==classes[b]:a,b=b,a
        low,high=classes[a],classes[b]
        assert low&high==low and low!=high
        labels=[i for i in bits(high^low) if i in bricks
                and all(H[j][i]==0 for j in bits(low))]
        assert len(labels)==1,(row['index'],a,b,labels)
        label=labels[0]
        facets[a].add(label+N);facets[b].add(label)
        covers.append([a,b,label])
    assert all(len(F)==4 for F in facets)
    assert set().union(*facets)==bricks|{i+N for i in bricks}
    containing={i:set() for i in bricks|{i+N for i in bricks}}
    adjacency={i:set() for i in containing}
    for k,F in enumerate(facets):
        for i in F:
            containing[i].add(k);adjacency[i].update(F-{i})
    def nonface(clique,candidates,possible):
        for i in sorted(candidates):
            remaining=possible&containing[i]
            extended=clique+[i]
            if not remaining:return extended
            found=nonface(extended,{j for j in candidates&adjacency[i] if j>i},remaining)
            if found:return found
        return None
    failure=nonface([],set(containing),set(range(len(facets))))
    if failure:
        assert len(failure)>=3
        assert all(any(set(pair)<=F for F in facets) for pair in combinations(failure,2))
        assert not any(set(failure)<=F for F in facets)
    return {'index':row['index'],'arrows':row['arrows'],'relations':row['relations'],
            'block_sizes':row['block_sizes'],'module_count':N,'brick_count':len(bricks),
            'bricks':sorted(bricks),'hom':H,'torsion_classes':classes,'covers':covers,
            'facets':[sorted(F) for F in facets],'pairwise_completion':failure is None,
            'failure':failure}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--case',type=int,help='Recheck one complete presentation only')
    args=parser.parse_args()
    source=json.loads(SOURCE.read_text());verified=json.loads(VERIFIED.read_text())
    assert source['status']=='complete' and verified['status']=='verified-computationally'
    assert source['field']=='GF(5)' and source['side']=='right'
    assert len(source['cases'])==268
    if args.case is not None:
        row=check(source['cases'][args.case])
        if OUT.exists():
            saved=json.loads(OUT.read_text())
            assert row==saved['cases'][args.case], 'Saved case failed verification'
        print(json.dumps({k:v for k,v in row.items() if k not in ['hom','facets','covers','torsion_classes']},indent=2))
        return
    output={'date':datetime.now().astimezone().isoformat(),'agent':'/root',
            'engine':'qpa-rust','engine_version':version('qpa-rust'),
            'python':platform.python_version(),'field':'GF(5)','side':'right',
            'source':str(SOURCE),'source_verification':str(VERIFIED),
            'scope':'All 268 rank-four representation-finite gentle presentation orbits under vertex permutation and opposite',
            'cases':[],'status':'running'}
    if OUT.exists():
        saved=json.loads(OUT.read_text())
        assert saved['source']==str(SOURCE) and saved['scope']==output['scope']
        output=saved;output['status']='running';output.pop('error',None)
    OUT.parent.mkdir(parents=True,exist_ok=True)
    def checkpoint():
        tmp=OUT.with_suffix('.tmp');tmp.write_text(json.dumps(output,indent=2)+'\n');tmp.replace(OUT)
    started=time.monotonic()
    try:
        for row in source['cases'][len(output['cases']):]:
            result=check(row);output['cases'].append(result);checkpoint()
            print(row['index'],result['module_count'],result['pairwise_completion'],flush=True)
        output['status']='complete'
        output['summary']=dict(Counter('pairwise' if r['pairwise_completion'] else 'failure' for r in output['cases']))
        output['connected_summary']=dict(Counter('pairwise' if r['pairwise_completion'] else 'failure'
                                                for r in output['cases'] if r['block_sizes']==[4]))
        known_scope=0
        for row in output['cases']:
            arrows=set(map(tuple,row['arrows']))
            if all(i!=j and (j,i) not in arrows for i,j in arrows):
                degree=Counter(i for edge in arrows for i in edge)
                assert row['pairwise_completion']==(max(degree.values(),default=0)<=2)
                known_scope+=1
            if max(row['block_sizes'])<=3:
                assert row['pairwise_completion']
        output['sanity_checks']={'published_loopless_no_two_cycle_cases':known_scope,
                                 'smaller_rank_components_pass':True}
        output['run_seconds']=output.get('run_seconds',0)+time.monotonic()-started;checkpoint()
        print(output['summary'],output['connected_summary'],flush=True)
    except Exception as error:
        output.update(status='failed',error=repr(error));checkpoint();raise


if __name__=='__main__':main()
