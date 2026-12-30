"""Generate/replay the 17-module certificate for a faithful non-tau-rigid brick.

QPA checks the fixed saved census, split End residues, all AR neighbors,
accessibility witnesses, and the explicit homological obstruction. It does
not discover a census on replay. Run with PYTHONPATH=. from repository root.
"""
import argparse
from datetime import datetime
import importlib.metadata
from itertools import product
import json
from pathlib import Path
import platform
import qpa
from lib.ar_knitting_qpa import _knitting_neighbors, isomorphism_class_index, knit_indecomposables

INPUT={'vertices':['0','1','2'],
       'arrows':[['0','0','x'],['1','0','u'],['2','0','v']],
       'relations':[['x','x'],['v','x']],
       'candidate':{'dimension_vector':[2,1,1],
                    'arrow_matrices':[[[0,1],[0,0]],[[1,0]],[[0,1]]]}}

def integers(matrices):
    return [[[x.representative for x in row] for row in matrix] for matrix in matrices]

def algebra():
    p=qpa.PathAlgebra(qpa.Field.prime(5),qpa.Quiver(INPUT['vertices'],[tuple(x) for x in INPUT['arrows']]))
    x,v=p.generator('x'),p.generator('v')
    return p.quotient([x*x,v*x])

def module(A,row):
    support={v for v,d in zip(INPUT['vertices'],row['dimension_vector']) if d}
    return A.module_from_integer_matrices(row['dimension_vector'],
        [(name,matrix) for (u,v,name),matrix in zip(INPUT['arrows'],row['arrow_matrices']) if u in support and v in support])

def map_witness(modules,brick,field):
    M=modules[brick]
    for j,N in enumerate(modules):
        if N.dimension!=M.dimension-1 or len(N.hom_basis_to(N))!=1:continue
        if any(n>m for n,m in zip(N.dimension_vector,M.dimension_vector)):continue
        for source,target,attribute in [(j,brick,'is_injective'),(brick,j,'is_surjective')]:
            maps=modules[source].hom_basis_to(modules[target])
            for pivot in range(len(maps)):
                for tail in product(range(5),repeat=len(maps)-pivot-1):
                    f=maps[pivot]
                    for g,c in zip(maps[pivot+1:],tail):
                        if c:f=f+g.scale(field.element(c))
                    if getattr(f,attribute):
                        return {'brick':brick,'predecessor':j,'source':source,'target':target,
                                'property':attribute,'vertex_matrices':integers(f.vertex_matrices)}
    raise AssertionError(f'No accessibility map for brick {brick}')

def verify(certificate,*,generate=False):
    assert certificate['input']==INPUT
    A=algebra();assert A.dimension()=='7'
    modules=[module(A,m) for m in certificate['modules']]
    assert len(modules)==17
    for i,(M,row) in enumerate(zip(modules,certificate['modules'])):
        assert not M.is_zero
        end=M.endomorphism_algebra();rad=len(end.radical_basis_matrices)
        assert end.dimension==row['endomorphism_dimension']
        assert rad==row['radical_endomorphism_dimension']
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
    bricks=[i for i,m in enumerate(certificate['modules']) if m['endomorphism_dimension']==1]
    assert len(bricks)==8
    if generate:
        certificate['accessibility']=[map_witness(modules,i,A.field) for i in bricks if modules[i].dimension>1]
    assert {w['brick'] for w in certificate['accessibility']}=={i for i in bricks if modules[i].dimension>1}
    for w in certificate['accessibility']:
        i,j=w['brick'],w['predecessor']
        assert i in bricks and j in bricks and modules[j].dimension==modules[i].dimension-1
        assert (w['source'],w['target'])==((j,i) if w['property']=='is_injective' else (i,j))
        f=modules[w['source']].homomorphism_to(modules[w['target']],
            [[[A.field.element(x) for x in row] for row in matrix] for matrix in w['vertex_matrices']])
        assert getattr(f,w['property'])
    M=module(A,INPUT['candidate']);S0=A.simple_modules()[0]
    candidate={'census_index':isomorphism_class_index(modules,M),
               'endomorphism_dimension':len(M.hom_basis_to(M)),
               'annihilator_dimension':len(M.annihilator()),
               'self_ext1_dimension':M.ext1(M).dimension,
               'tau_hom_dimension':len(M.hom_basis_to(M.d_tr()) or []),
               'first_syzygy_is_S0':M.first_syzygy().isomorphic_to(S0),
               'S0_first_syzygy_is_S0':S0.first_syzygy().isomorphic_to(S0),
               'S0_nonprojective':not S0.is_projective,
               'injective_dimension':M.injective_dimension(1)}
    assert candidate['census_index'] is not None
    assert {k:v for k,v in candidate.items() if k!='census_index'}=={
        'endomorphism_dimension':1,'annihilator_dimension':0,'self_ext1_dimension':0,
        'tau_hom_dimension':1,'first_syzygy_is_S0':True,'S0_first_syzygy_is_S0':True,
        'S0_nonprojective':True,'injective_dimension':1}
    checks={'algebra_dimension':7,'module_count':17,'brick_count':8,
            'brick_dimensions':sorted({modules[i].dimension for i in bricks}),
            'seed_indices':seeds,'ar_neighbor_indices':neighbors,'candidate':candidate,
            'all_endomorphism_residues_are_F5':True,'AR_neighbor_closed':True}
    if generate:certificate['checks']=checks
    else:assert checks==certificate['checks']
    return checks

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    group=parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--generate-from',type=Path);group.add_argument('--verify',type=Path)
    group.add_argument('--generate',action='store_true',help='Regenerate the small complete census and certificate')
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    if args.generate_from or args.generate:
        assert args.output is not None
        if args.generate:
            census=knit_indecomposables(algebra())
            assert census.complete and census.module_count==17
            rows=[]
            for M in census.modules:
                end=M.endomorphism_algebra()
                rows.append({'dimension_vector':M.dimension_vector,
                    'endomorphism_dimension':end.dimension,
                    'radical_endomorphism_dimension':len(end.radical_basis_matrices),
                    'arrow_matrices':integers(M.arrow_matrices)})
            source={'complete':True,'modules':rows}
        else:
            source=json.loads(args.generate_from.read_text())
        assert source['complete']
        certificate={'schema':'loop-two-inputs-faithful-brick-v1','date':datetime.now().astimezone().isoformat(),
            'agent':'/root/brick_nogap_search; candidate constructed by /root',
            'engine':'qpa-rust Python binding','engine_version':importlib.metadata.version('qpa-rust'),
            'python':platform.python_version(),'field':'F5','module_side':'right',
            'path_product':'traversal order; row-vector action',
            'scope':'Fixed 17-module complete census over F5; split-residue descent gives algebraic closure of F5',
            'input':INPUT,'modules':source['modules']}
        checks=verify(certificate,generate=True)
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(json.dumps(certificate,indent=2)+'\n')
    else:
        certificate=json.loads(args.verify.read_text());checks=verify(certificate)
    print(json.dumps(checks,indent=2))
if __name__=='__main__':main()
