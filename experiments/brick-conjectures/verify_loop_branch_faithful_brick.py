"""Generate/replay a census containing a brick with nonsimple top and socle.

This fixed dimension-nine example has 57 indecomposables over F5 and its
algebraic closure. Generation uses QPA AR knitting. Replay verifies the
saved modules, split End residues, pairwise nonisomorphism, all AR neighbors,
the faithful brick and a nonbrick indecomposable projective. No scratch
input or saved discovery output is needed.
"""
import argparse
from datetime import datetime
import importlib.metadata
import json
from pathlib import Path
import platform
import sys
import qpa

for repository_root in [Path.cwd(),*Path(__file__).resolve().parents]:
    if (repository_root/'lib/ar_knitting_qpa.py').is_file():
        sys.path.insert(0,str(repository_root))
        break
else:
    raise RuntimeError('Run inside the research repository containing lib/ar_knitting_qpa.py')
from lib.ar_knitting_qpa import (
    _knitting_neighbors, isomorphism_class_index, knit_indecomposables,
)

INPUT={
    'vertices':['0','1','2','3'],
    'arrows':[['0','0','x'],['1','0','u'],['2','0','v'],['1','3','w']],
    'relations':[['x','x'],['v','x']],
    'candidate':{'dimension_vector':[2,1,1,1],
        'arrow_matrices':[[[0,1],[0,0]],[[1,0]],[[0,1]],[[1]]]},
    'nonbrick_projective':{'dimension_vector':[2,0,0,0],
        'arrow_matrices':[[[0,1],[0,0]],[[0]],[[0]],[[0]]]},
}

def algebra():
    P=qpa.PathAlgebra(qpa.Field.prime(5),qpa.Quiver(INPUT['vertices'],[tuple(a) for a in INPUT['arrows']]))
    x,v=P.generator('x'),P.generator('v')
    return P.quotient([x*x,v*x])

def module(A,row):
    support={v for v,d in zip(INPUT['vertices'],row['dimension_vector']) if d}
    return A.module_from_integer_matrices(row['dimension_vector'],
        [(name,matrix) for (u,v,name),matrix in zip(INPUT['arrows'],row['arrow_matrices']) if u in support and v in support])

def encoded(M):
    end=M.endomorphism_algebra()
    return {'dimension_vector':M.dimension_vector,
        'arrow_matrices':[[[x.representative for x in row] for row in matrix] for matrix in M.arrow_matrices],
        'endomorphism_dimension':end.dimension,
        'radical_endomorphism_dimension':len(end.radical_basis_matrices)}

def verify(certificate,*,generate=False):
    assert certificate['schema']=='loop-branch-faithful-brick-v1'
    assert certificate['input']==INPUT
    assert certificate['field']=='F5'
    A=algebra();assert A.dimension()=='9'
    modules=[module(A,m) for m in certificate['modules']]
    assert len(modules)==57
    for i,(M,row) in enumerate(zip(modules,certificate['modules'])):
        assert not M.is_zero
        end=M.endomorphism_algebra();rad=len(end.radical_basis_matrices)
        assert end.dimension==row['endomorphism_dimension'],('End dimension',i)
        assert rad==row['radical_endomorphism_dimension'],('radical dimension',i)
        assert end.dimension-rad==1,('nonsplit residue',i)
        assert isomorphism_class_index(modules[:i],M) is None,('duplicate',i)
    seeds=[]
    for family in [A.indecomposable_projectives(),A.indecomposable_injectives(),A.simple_modules()]:
        indices=[]
        for M in family:
            index=isomorphism_class_index(modules,M)
            assert index is not None,('missing seed',M.dimension_vector)
            indices.append(index)
        seeds.append(indices)
    neighbors=[]
    for i,M in enumerate(modules):
        found=[]
        for N in _knitting_neighbors(M):
            index=isomorphism_class_index(modules,N)
            assert index is not None,('missing AR neighbor',i,N.dimension_vector)
            found.append(index)
        neighbors.append(sorted(set(found)))
    M=module(A,INPUT['candidate']);P=module(A,INPUT['nonbrick_projective'])
    candidate={'census_index':isomorphism_class_index(modules,M),
        'endomorphism_dimension':len(M.hom_basis_to(M)),
        'annihilator_dimension':len(M.annihilator()),
        'top_dimension_vector':M.top().dimension_vector,
        'socle_dimension_vector':M.socle().dimension_vector}
    assert candidate['census_index'] is not None
    assert {k:v for k,v in candidate.items() if k!='census_index'}=={
        'endomorphism_dimension':1,'annihilator_dimension':0,
        'top_dimension_vector':[0,1,1,0],'socle_dimension_vector':[1,0,0,1]}
    end=P.endomorphism_algebra()
    nonbrick={'census_index':isomorphism_class_index(modules,P),
        'endomorphism_dimension':end.dimension,
        'radical_endomorphism_dimension':len(end.radical_basis_matrices),
        'is_P0':P.isomorphic_to(A.indecomposable_projectives()[0])}
    assert nonbrick['census_index'] is not None
    assert {k:v for k,v in nonbrick.items() if k!='census_index'}=={
        'endomorphism_dimension':2,'radical_endomorphism_dimension':1,'is_P0':True}
    bricks=[i for i,m in enumerate(certificate['modules']) if m['endomorphism_dimension']==1]
    assert len(bricks)==17
    checks={'algebra_dimension':9,'module_count':57,'brick_count':17,
        'brick_dimensions':sorted({modules[i].dimension for i in bricks}),
        'seed_indices':seeds,'ar_neighbor_indices':neighbors,
        'candidate':candidate,'nonbrick_projective':nonbrick,
        'all_endomorphism_residues_are_F5':True,'AR_neighbor_closed':True}
    if generate:certificate['checks']=checks
    else:assert certificate['checks']==checks
    return checks

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    mode=parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--generate',action='store_true')
    mode.add_argument('--verify',type=Path)
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    if args.generate:
        if args.output is None:parser.error('--generate requires --output')
        A=algebra();census=knit_indecomposables(A,expected_count=57)
        assert census.complete
        certificate={'schema':'loop-branch-faithful-brick-v1',
            'date':datetime.now().astimezone().isoformat(),
            'agent':'/root and /root/brick_nogap_sources constructed the candidate; /root/brick_nogap_search constructed the census certificate',
            'engine':'qpa-rust Python binding','engine_version':importlib.metadata.version('qpa-rust'),
            'python':platform.python_version(),'field':'F5','module_side':'right',
            'path_product':'traversal order; row-vector action',
            'scope':'Fixed complete 57-module census over F5; split-residue descent preserves the census over the algebraic closure of F5',
            'input':INPUT,'modules':[encoded(M) for M in census.modules]}
        checks=verify(certificate,generate=True)
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(json.dumps(certificate,indent=2)+'\n')
    else:
        certificate=json.loads(args.verify.read_text());checks=verify(certificate)
    print(json.dumps({k:v for k,v in checks.items() if k not in ['ar_neighbor_indices','seed_indices']},indent=2))
if __name__=='__main__':main()
