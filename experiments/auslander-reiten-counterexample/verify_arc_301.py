"""Exact finite flag and dimension checks for the quantum-axis variant of ARC."""
from argparse import ArgumentParser
from itertools import product
import json
from pathlib import Path
import qpa

def calculate():
    k=qpa.Field.rational()
    q=qpa.Quiver(['g0','g1'],[(f'g{i}',f'g{1-i}',f'{r}{i}') for i in (0,1) for r in ('x','y')])
    p=qpa.PathAlgebra(k,q)
    x=[p.generator(f'x{i}') for i in (0,1)]
    y=[p.generator(f'y{i}') for i in (0,1)]
    relations=[]
    for i in (0,1):
        j=1-i
        relations.extend([x[i]*x[j],y[i]*y[j],y[i]*x[j]-(x[i]*y[j]).scale_left(k.element(2))])
    alg=p.quotient(relations);can=alg.canonical_basis_object()
    labels=[tuple(v.name for v in pth.representative.terms[0][0].walk_or_vertex()) for pth in can.basis_vectors]
    vv=dict(zip(labels,can.basis_vectors))
    for i in (0,1):
        j=1-i
        assert vv[(f'y{i}',)]*vv[(f'x{j}',)]==(vv[(f'x{i}',)]*vv[(f'y{j}',)]).scale_left(k.element(2))
    H=[l for l in labels if len(l)==1 and l[0][0] in ('g','x')]
    assert len(labels)==8 and len(H)==4
    costs={}
    for arms in (1,2):
        core=8*8; axis_foot=2*arms*8; all_arms=2*arms*8*2;T=core+axis_foot+all_arms
        C=T-arms*(8-4);additional=4*arms;dual=(4+16)*arms;end_p=4*arms
        F=T;G=C+dual;I=C+additional+dual+end_p
        raw=C+F+G+I
        one=(2+10-1)+12+4
        fold=(11 if arms==1 else 14)*4
        costs[arms]={'T':T,'C':C,'F':F,'G':G,'I':I,'ordinary_dimension':raw,'price_per_deleted_auxiliary_vertex':one,
                     'after_deletions':raw-arms*one,'first_fold_saving':fold,'folded_and_pruned':raw-arms*one-fold}
    assert costs[1]['after_deletions']==457 and costs[2]['folded_and_pruned']==602
    return {'field':'Q','scope':'Finite path, right flag, deletion and dimension counts. The arbitrary-degree Ext and orbit arguments are in the proof.','quantum_cover_basis':labels,'auxiliary_axis_basis':H,'axis_count_cases':costs,'basic_dimension':602//2}
if __name__=='__main__':
    ap=ArgumentParser();ap.add_argument('--output',type=Path);args=ap.parse_args()
    out=json.dumps(calculate(),indent=2)+'\n'
    if args.output:args.output.write_text(out)
    else:print(out,end='')
