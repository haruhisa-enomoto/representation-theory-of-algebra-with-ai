"""Check the revised paper's finite examples with QPA over GF(2) and GF(3).

QPA right row modules follow displayed arrows; these encode the paper's
right modules over the opposite of its composition-order path algebra.
"""
from __future__ import annotations
import json
from pathlib import Path
import qpa
from lib.ar_knitting_qpa import knit_indecomposables


def incoming(module):
    try:
        return module.irreducible_morphisms_ending_in()
    except qpa.InvalidInputError as exc:
        if 'decompose a zero map source' not in str(exc):
            raise
        return []


def census(algebra, expected):
    result = knit_indecomposables(algebra, expected_count=expected)
    assert result.complete
    modules = result.modules
    rows = []
    for m in modules:
        arrows = [f.source.dimension_vector for f in incoming(m)]
        rows.append({'dimension_vector': m.dimension_vector, 'incoming': arrows})
    arrows = sum(len(r['incoming']) for r in rows)
    n = len(algebra.simple_modules())
    return modules, {'N':len(modules), 'n':n, 'a':arrows,
        'sigma':2*(len(modules)-n)-arrows, 'modules':rows}


def star(field, leaves):
    vertices = ['0']+[str(i) for i in range(1,leaves+1)]
    return qpa.PathAlgebra(field,qpa.Quiver(vertices,[(str(i),'0',f'a{i}') for i in range(1,leaves+1)]))


def run(prime):
    field=qpa.Field.prime(prime)
    A=star(field,3)
    am, ac=census(A,12)
    B=star(field,2)
    bm, bc=census(B,6)
    assert (ac['a'],ac['sigma'],bc['a'],bc['sigma'])==(15,1,6,0)
    ad={tuple(m.dimension_vector):m for m in am}
    ambient_edges={(tuple(src),tuple(row['dimension_vector'])) for row in ac['modules'] for src in row['incoming']}
    inflate=lambda v:tuple(v)+(0,)
    b_edges={(inflate(src),inflate(row['dimension_vector'])) for row in bc['modules'] for src in row['incoming']}
    new_edges=b_edges-ambient_edges
    assert len(new_edges)==4
    new_meshes=[]
    for m in bm:
        if m.is_projective:
            continue
        f,_=m.almost_split_sequence()
        av=ad[inflate(m.dimension_vector)]
        af,_=av.almost_split_sequence()
        if inflate(f.source.dimension_vector)!=tuple(af.source.dimension_vector):
            new_meshes.append({'end':inflate(m.dimension_vector),
                'start_B':inflate(f.source.dimension_vector),
                'start_A':af.source.dimension_vector})
    assert len(new_meshes)==3
    E=A.simple_modules()[3]
    ext=[]
    for m in bm:
        av=ad[inflate(m.dimension_vector)]
        eta=E.ext1(av).dimension
        zeta=av.ext1(E).dimension
        assert eta==m.dimension_vector[0] and zeta==0
        ext.append({'module':av.dimension_vector,'eta':eta,'zeta':zeta})
    # Quotient tau-projectives: ambient projectives or killed translates.
    deletions=[]
    for e in (0,3):
        kept=[m for m in am if m.dimension_vector[e]]
        arrows=sum(src[e]!=0 for row in ac['modules'] if row['dimension_vector'][e] for src in row['incoming'])
        p=0
        for m in kept:
            if m.is_projective:
                p+=1
            else:
                f,_=m.almost_split_sequence()
                p+=f.source.dimension_vector[e]==0
        epsilon=2*len(kept)-arrows-p-1
        deletions.append({'vertex':e,'h':len(kept),'a_D':arrows,'p':p,'epsilon':epsilon})
    assert deletions==[{'vertex':0,'h':9,'a_D':12,'p':4,'epsilon':1},
        {'vertex':3,'h':6,'a_D':6,'p':5,'epsilon':0}]
    # Finite support quotient of the integer cover and its deletion at zero.
    vertices=[str(i) for i in range(-2,3)]
    Q=qpa.Quiver(vertices,[(str(i),str(i+1),f'a{i+2}') for i in range(-2,2)])
    K=qpa.QuotientAlgebra.truncated(field,Q,2)
    _,kc=census(K,9)
    Q0=qpa.Quiver(['-2','-1','1','2'],[('-2','-1','a'),('1','2','b')])
    K0=qpa.QuotientAlgebra.truncated(field,Q0,2)
    _,k0c=census(K0,6)
    assert (kc['a'],kc['sigma'],k0c['a'],k0c['sigma'])==(8,0,4,0)
    # Three displayed subspaces and factorization, checked as actual modules.
    Z=A.module_from_integer_matrices([2,1,1,1], [('a1',[[1,0]]),('a2',[[0,1]]),('a3',[[1,1]])])
    K1=ad[(1,1,0,0)]; K12=ad[(1,1,1,0)]
    assert A.hom(Z,Z).dimension==1
    assert A.hom(K1,Z).dimension==1 and A.hom(Z,K12).dimension==1
    f=K1.hom_basis_to(Z)[0]; g=Z.hom_basis_to(K12)[0]
    assert not f.compose(g).is_zero
    return {'field':f'GF({prime})','D4':ac,'leaf_quotient':bc,
        'new_arrows':sorted(new_edges),'new_meshes':new_meshes,'ext':ext,
        'deletions':deletions,'cover_finite_quotient':kc,'cover_deleted_quotient':k0c}


def main():
    output={'engine':'QPA Rust Python bindings', 'version':getattr(qpa,'__version__','0.1.0'),
        'conventions':__doc__, 'cases':[run(p) for p in (2,3)]}
    path=Path('data/magnitude-module-categories/paper-working-examples.json')
    path.write_text(json.dumps(output,indent=2)+'\n')
    print(f'Passed both fields; wrote {path}')

if __name__=='__main__':main()
