"""Exact certificate for quartic canonical extensions of the BM socle quotient.

QPA computes quotient products, ranks, kernels and module structure. Python
only generates monomials, parameter functionals and structured certificates.
"""
from pathlib import Path
import argparse
import ast
import hashlib
import importlib.metadata
import itertools
import json
import re
import qpa

SOURCE=Path('references/items/arxiv/2608.09701v1/source/Mainfilenew_revised_1_.tex')
DEFAULT=Path('data/commutative-auslander-reiten/quartic-canonical-extensions.json')
NAMES=[f'x{i}' for i in range(1,15)]
PAIRS=[(i,j) for i in range(1,14) for j in range(i,14)]

def parse_source():
    raw=SOURCE.read_text()
    block=re.search(r'supports := \[(.*?)\n\];',raw,re.S).group(1)
    return ast.literal_eval('['+block+']')

def rank_map(field,rows,columns=None):
    columns=len(rows[0]) if columns is None else columns
    K=qpa.PathAlgebra(field,qpa.Quiver(['k'],[]))
    dom=K.module_from_matrices([len(rows)],[])
    cod=K.module_from_matrices([columns],[])
    return dom.homomorphism_to(cod,[rows])

def calculate(supports,expected=None):
    assert len(supports)==91
    assert all(isinstance(i,int) and 1<=i<=14 for s in supports for i in s)
    field=qpa.Field.prime(2)
    P=qpa.PathAlgebra(field,qpa.Quiver(['v'],[('v','v',name) for name in NAMES]))
    x=[P.generator(name) for name in NAMES]
    comm=[x[j]*x[i]-x[i]*x[j] for i in range(13) for j in range(i+1,14)]
    rel=[]
    for (i,j),support in zip(PAIRS,supports,strict=True):
        ell=P.zero()
        for a in support: ell=ell+x[a-1]
        rel.append(x[i]*x[j]+x[0]*ell)
    A=P.quotient(comm+rel)
    assert A.dimension()=='30'
    regular=A.indecomposable_projectives()[0]
    assert regular.radical_series()==[[1],[14],[14],[1]]
    assert regular.socle().dimension==1
    abasis=A.canonical_basis()
    apaths=[list(b.external_representation[0][0]) for b in abasis]
    assert [sum((0 if p==[1] else len(p))==j for p in apaths) for j in range(4)]==[1,14,14,1]
    ax=[A.generator(name) for name in NAMES]
    cubic={}
    for indices in itertools.combinations_with_replacement(range(14),3):
        mon=A.one()
        for i in indices: mon=mon*ax[i]
        terms=mon.external_representation
        assert len(terms)<=1
        cubic[tuple(i+2 for i in indices)]=terms[0][1].representative if terms else 0
    Q=P.quotient(comm)
    qx=[Q.generator(name) for name in NAMES]
    quadrics=[]
    for (i,j),support in zip(PAIRS,supports,strict=True):
        ell=Q.zero()
        for a in support: ell=ell+qx[a-1]
        quadrics.append(qx[i]*qx[j]+qx[0]*ell)
    monomials={}
    for degree in (2,3,4):
        values=[]
        for indices in itertools.combinations_with_replacement(range(14),degree):
            mon=Q.one()
            for a in indices: mon=mon*qx[a]
            values.append(mon)
        monomials[degree]=values
    words=[list(mon.external_representation[0][0]) for mon in monomials[4]]
    index={tuple(w):i for i,w in enumerate(words)}
    assert len(index)==2380
    lambdas=[]
    for arrow in range(2,16):
        row=[]
        for word in words:
            count=word.count(arrow)
            rem=list(word)
            if count: rem.remove(arrow)
            row.append((count%2)*cubic.get(tuple(sorted(rem)),0))
        lambdas.append(row)
    sparse_lambda=[[[j,c] for j,c in enumerate(row) if c] for row in lambdas]
    sparse_cubic=[[list(w),v] for w,v in cubic.items() if v]
    partial={'basis_paths_A30':apaths,'quartic_monomials':words,
             'cubic_functional':sparse_cubic,'linear_cubic_functionals':sparse_lambda}
    if expected is not None:
        for key,value in partial.items():
            if expected[key]!=value: raise ValueError(f'Certificate mismatch: {key}')
    def coords(element):
        row=[0]*2380
        for path,c in element.external_representation:
            row[index[tuple(path)]]=c.representative
        return row
    product_rows=[coords(quadrics[i]*quadrics[j]) for i in range(91) for j in range(i,91)]
    matrix=rank_map(field,product_rows)
    product_rank=matrix.image_module().dimension
    assert product_rank==2366
    dual=matrix.dual()
    fourteen=dual.source.right_acting_algebra.module_from_matrices([14],[])
    annihilators=fourteen.homomorphism_to(dual.source,[lambdas])
    assert annihilators.compose(dual).is_zero
    assert annihilators.image_module().dimension==14
    # The first parameter is l=x1*: evaluate its middle polar maps.
    values=lambdas[0]
    def evaluate(element):
        return sum(c.representative*values[index[tuple(p)]] for p,c in element.external_representation)%2
    middle=[[evaluate(a*b) for b in monomials[2]] for a in monomials[2]]
    restricted=[[evaluate(a*b) for b in monomials[2]] for a in quadrics]
    first=[[evaluate(a*b) for b in monomials[3]] for a in qx]
    ranks={'middle':rank_map(field,middle).image_module().dimension,
           'restricted':rank_map(field,restricted).image_module().dimension,
           'first':rank_map(field,first).image_module().dimension}
    assert ranks=={'middle':26,'restricted':13,'first':14}
    report={'field':'GF(2)','base_dimension':30,'base_radical_layers':[1,14,14,1],
            'base_socle_dimension':1,'quadratic_relations':91,'quartic_monomials':2380,
            'product_rows':4186,'product_rank':product_rank,'quartic_parameter_dimension':14,
            'linear_cubic_span_dimension':14,'all_linear_cubic_functionals_annihilate_products':True,
            'first_parameter_polar_ranks':ranks}
    result={**partial,'verified_invariants':report}
    if expected is not None and expected['verified_invariants']!=report:
        raise ValueError('Certificate mismatch: verified_invariants')
    return result

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--verify',type=Path)
    parser.add_argument('--output',type=Path,default=DEFAULT)
    args=parser.parse_args()
    if args.verify:
        data=json.loads(args.verify.read_text())
        assert data['schema']=='bm29-quartic-canonical-extensions-v1'
        assert data['names']==NAMES
        result=calculate(data['source_supports'],data)
        print(json.dumps(result['verified_invariants'],sort_keys=True),flush=True)
        return
    supports=parse_source()
    result=calculate(supports)
    data={'schema':'bm29-quartic-canonical-extensions-v1',
          'qpa_version':importlib.metadata.version('qpa-rust'),
          'source_path':str(SOURCE),'source_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
          'names':NAMES,'source_supports':supports,**result}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(data,sort_keys=True,separators=(',',':'))+'\n')
    print(json.dumps({'output':str(args.output),'sha256':hashlib.sha256(args.output.read_bytes()).hexdigest(),**result['verified_invariants']},sort_keys=True),flush=True)

if __name__=='__main__': main()
