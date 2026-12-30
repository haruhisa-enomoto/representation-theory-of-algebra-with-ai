"""Certify BM A48's positive-degree socle gauge map over Q and F101.

Generation reads the versioned source. Verification uses only the JSON witness.
All algebra and exact rank operations use qpa-rust. This is a discovery-agent
certificate, not an independent mathematical audit.
"""
from pathlib import Path
import argparse
import hashlib
import importlib.metadata
import json
import re
import qpa

SOURCE=Path('references/items/arxiv/2608.09701v1/source/Mainfilenew_revised_1_.tex')
DEFAULT=Path('data/commutative-auslander-reiten/bm48-socle-gauge.json')
NAMES=[f'{letter}{i}' for i in range(1,10) for letter in ('x','y')]

def path_algebra(field):
    return qpa.PathAlgebra(field,qpa.Quiver(['v'],[('v','v',s) for s in NAMES]))

def encode(x):
    return [[list(p),int(c.numerator),int(c.denominator)] for p,c in x.external_representation]

def decode(P,field,terms):
    x=P.zero()
    for p,n,d in terms:
        word=P.one()
        if p!=[1]:
            for i in p: word=word*P.generator(NAMES[i-2])
        x=x+word.scale_left(field.element(n,d))
    return x

def source_relations():
    text=SOURCE.read_text()
    P=path_algebra(qpa.Field.rational())
    g={s:P.generator(s) for s in NAMES}; vals=list(g.values())
    rel=[vals[j]*vals[i]-vals[i]*vals[j] for i in range(17) for j in range(i+1,18)]
    block=re.search(r'rel := rel cat \[(.*?)\n\];',text,re.S).group(1)
    block=re.sub(r'//[^\n]*','',block)
    for piece in block.split(','):
        piece=piece.strip()
        if not piece: continue
        piece=re.sub(r'\b([A-Za-z]\w*)\^2\b',r'\1*\1',piece)
        piece=re.sub(r'\b2\*([A-Za-z]\w*)\*\1\b',r'(\1*\1+\1*\1)',piece)
        rel.append(eval(piece,{'__builtins__':{}},g))
    assert len(rel)==297
    return [encode(x) for x in rel]

def build(rel,field):
    P=path_algebra(field)
    A=P.quotient([decode(P,field,x) for x in rel])
    assert A.dimension()=='48'
    basis=A.canonical_basis()
    paths=[list(x.external_representation[0][0]) for x in basis]
    deg=[0 if p==[1] else len(p) for p in paths]
    assert [deg.count(d) for d in range(4)]==[1,18,27,2]
    reg=A.indecomposable_projectives()[0]
    assert reg.radical_series()==[[1],[18],[27],[2]]
    assert reg.socle().dimension==2
    return A,basis,paths,deg

def multiplication_table(basis,paths):
    index={tuple(p):i for i,p in enumerate(paths)}
    table=[]
    for i,x in enumerate(basis):
        for j,y in enumerate(basis):
            terms=[[index[tuple(p)],int(c.numerator),int(c.denominator)]
                   for p,c in (x*y).external_representation]
            if terms: table.append([i,j,terms])
    return table

def rational_gauge(table,deg):
    # All coefficients in this specific algebra are integers. Checking this
    # explicitly makes reduction at 101 and the nonzero-minor lift transparent.
    assert all(d==1 for _,_,terms in table for _,n,d in terms)
    prod={(i,j):{k:n for k,n,d in terms} for i,j,terms in table}
    ids=[[i for i,d in enumerate(deg) if d==j] for j in range(4)]
    V,W,S=ids[1:]
    pairs=[(i,j) for i in range(18) for j in range(i,18)]
    rows=[]; labels=[]
    for i in range(18):
        for w in W:
            row=[0]*342
            for p,(a,b) in enumerate(pairs):
                if a==i:
                    for c,s in enumerate(S): row[2*p+c]+=prod.get((V[b],w),{}).get(s,0)
                if b==i:
                    for c,s in enumerate(S): row[2*p+c]+=prod.get((V[a],w),{}).get(s,0)
            rows.append(row); labels.append(['u',V[i],w])
    for w in W:
        for c,s in enumerate(S):
            row=[0]*342
            for p,(a,b) in enumerate(pairs): row[2*p+c]-=prod.get((V[a],V[b]),{}).get(w,0)
            rows.append(row); labels.append(['v',w,s])
    assert len(rows)==540
    return rows,labels,[[V[i],V[j],s] for i,j in pairs for s in S]

def rank101(rows):
    field=qpa.Field.prime(101)
    K=qpa.PathAlgebra(field,qpa.Quiver(['k'],[]))
    domain=K.module_from_matrices([540],[])
    codomain=K.module_from_matrices([342],[])
    morphism=domain.homomorphism_to(codomain,[rows])
    return morphism.image_module().dimension

def sparse_rows(rows):
    return [[[j,n] for j,n in enumerate(row) if n] for row in rows]

def check_reduction(rel,paths,table):
    F,B,fp,deg=build(rel,qpa.Field.prime(101))
    assert fp==paths
    stored={(i,j):{k:n%101 for k,n,d in ts} for i,j,ts in table}
    idx={tuple(p):i for i,p in enumerate(paths)}
    for i,x in enumerate(B):
        for j,y in enumerate(B):
            actual={idx[tuple(p)]:c.representative for p,c in (x*y).external_representation}
            expected={k:v for k,v in stored.get((i,j),{}).items() if v}
            assert actual==expected,(i,j)

def verify(data):
    assert data['names']==NAMES
    A,B,paths,deg=build(data['relations'],qpa.Field.rational())
    assert paths==data['basis_paths']
    table=multiplication_table(B,paths)
    assert table==data['multiplication_table']
    check_reduction(data['relations'],paths,table)
    rows,labels,targets=rational_gauge(table,deg)
    assert sparse_rows(rows)==data['gauge_sparse_rows']
    assert labels==data['gauge_domain_labels']
    assert targets==data['gauge_target_labels']
    assert rank101(rows)==342
    return {'dimension':48,'hilbert_function':[1,18,27,2],'socle_dimension':2,
            'gauge_shape':[540,342],'rank_mod_101':342,'rank_over_Q':342,
            'all_multiplication_coefficients_integral':True,
            'full_multiplication_table_reduces_at_101':True}

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--verify',type=Path)
    parser.add_argument('--output',type=Path,default=DEFAULT)
    args=parser.parse_args()
    if args.verify:
        data=json.loads(args.verify.read_text())
        print(json.dumps(verify(data),sort_keys=True),flush=True)
        return
    rel=source_relations()
    A,B,paths,deg=build(rel,qpa.Field.rational())
    table=multiplication_table(B,paths)
    rows,labels,targets=rational_gauge(table,deg)
    data={'schema':'bm48-socle-gauge-v1','qpa_version':importlib.metadata.version('qpa-rust'),
          'source_path':str(SOURCE),'source_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
          'names':NAMES,'relations':rel,'basis_paths':paths,'multiplication_table':table,
          'gauge_domain_labels':labels,'gauge_target_labels':targets,
          'gauge_sparse_rows':sparse_rows(rows)}
    report=verify(data)
    data['verified_invariants']=report
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(data,sort_keys=True,separators=(',',':'))+'\n')
    print(json.dumps({'output':str(args.output),'sha256':hashlib.sha256(args.output.read_bytes()).hexdigest(),**report},sort_keys=True),flush=True)

if __name__=='__main__': main()
