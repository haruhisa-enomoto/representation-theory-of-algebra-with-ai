"""Check eight 94-dimensional parity-cover corners of the rational tensor seed.

QPA owns quotient products, exact spans, presentations and minimal resolutions.
Python enumerates cover paths and the eight stated corners. The calculation
excludes these distinguished simples from the existing selforthogonal-seed
recipe; it does not exclude other modules or other ARC constructions.
"""
import argparse
from datetime import datetime
from hashlib import sha256
from importlib.metadata import version
import itertools
import json
from pathlib import Path
import platform
import re
import sys
import time

import qpa

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lib.module_linear_algebra_qpa import module_span_basis

start=time.monotonic()
k=qpa.Field.rational()
QPA_VERSION=version('qpa-rust')
def report(*values):
    print(*values, 'seconds', round(time.monotonic()-start,2), flush=True)

def check_corner(parity, partials):
    r=json.loads(Path('data/auslander-reiten-counterexample/tensor-first-core.json').read_text())
    weights={n:(int(parity[int(n[1])-1]) if n[0] in 'xt' else 0) for s,t,n in r['arrows'][:-1]}
    vertices=[v+str(i) for v in r['vertices'] for i in range(2)]
    arrows=[(s+str(i),t+str(i^weights[n]),n+'c'+str(i)) for s,t,n in r['arrows'][:-1] for i in range(2)]
    p=qpa.PathAlgebra(k,qpa.Quiver(vertices,arrows));rels=[]
    for expression in r['relations'][:21]:
        terms=[]
        for coeff,word in re.findall(r'\((-?\d+)\)\*([A-Za-z0-9_*^]+)',expression):
            names=[]
            for part in word.split('*'):
                name,_,ex=part.partition('^');names.extend([name]*int(ex or '1'))
            terms.append((int(coeff),names))
        assert len({sum(weights[n] for n in names)%2 for _,names in terms})==1
        for c in range(2):
            value=p.zero()
            for coeff,names in terms:
                pos=c;word=None
                for n in names:
                    a=p.generator(n+'c'+str(pos));word=a if word is None else word*a;pos^=weights[n]
                value+=word.scale_left(k.element(coeff))
            rels.append(value)
    big=p.quotient(rels);assert int(big.dimension())==200
    retained=['ee0','ee1']+['ef'+x for x in partials.split(',')[0]]+['fe'+x for x in partials.split(',')[-1]]+['ff0']
    retained=list(dict.fromkeys(retained));retained.sort(key=vertices.index)
    ps=big.indecomposable_projectives()
    report('cover',parity,'retained',retained,'expected dimension',sum(sum(ps[vertices.index(v)].dimension_vector[vertices.index(w)] for w in retained) for v in retained))
    # QPA computes each product, span and preimage; Python enumerates candidate paths.
    cb=big.canonical_basis_object();basis=cb.basis_vectors
    ends=[(v.representative.terms[0][0].source,v.representative.terms[0][0].target) for v in basis]
    ids={v:next(i for i,z in enumerate(basis) if z==big.generator(v)) for v in retained}
    blocks={(i,j):[n for n,e in enumerate(ends) if e==(i,j)] for i in retained for j in retained}
    lin=qpa.PathAlgebra(k,qpa.Quiver(['scalar'],[]));spaces={}
    def space(n):
        if n not in spaces:spaces[n]=lin.module_from_integer_matrices([n],[])
        return spaces[n]
    def coords(value,i,j):return [cb.coefficients(value)[n] for n in blocks[i,j]]
    chosen=[]
    for i,j in blocks:
        ns=blocks[i,j];vspace=space(len(ns));products=[]
        for mid in retained:
            for left in blocks[i,mid]:
                if left in ids.values():continue
                for right in blocks[mid,j]:
                    if right in ids.values():continue
                    v=basis[left]*basis[right]
                    if not v.is_zero:products.append(vspace.element([coords(v,i,j)]))
        independent=module_span_basis(vspace,products)
        span=vspace.element_space(independent)
        for n in ns:
            if n in ids.values():continue
            v=vspace.element([coords(basis[n],i,j)])
            if not span.contains(v):
                chosen.append((i,j,n));independent.append(v);span=vspace.element_space(independent)
    report('minimal arrows chosen',len(chosen))
    vertices=retained
    arrows=[(i,j,'c'+str(a)) for a,(i,j,n) in enumerate(chosen)]
    path=qpa.PathAlgebra(k,qpa.Quiver(vertices,arrows));paths=[path.generator(i) for i in retained]
    values=[big.generator(i) for i in retained];endpoint=[(i,i) for i in retained]
    byblock={(i,j):([retained.index(i)] if i==j else []) for i,j in blocks};maps={}
    def update(i,j):
        inds=byblock[i,j]
        maps[i,j]=space(len(inds)).homomorphism_to(space(len(blocks[i,j])),[[coords(values[n],i,j) for n in inds]])
    for i in retained:update(i,i)
    relations=[];pos=0
    while pos<len(paths):
        i,mid=endpoint[pos]
        for a,(src,j,n) in enumerate(chosen):
            if src!=mid:continue
            candidate=paths[pos]*path.generator('c'+str(a));value=values[pos]*basis[n]
            if value.is_zero:
                relations.append(candidate);continue
            pre=maps[i,j].preimage_representative(space(len(blocks[i,j])).element([coords(value,i,j)])) if (i,j) in maps else None
            if pre is None:
                byblock[i,j].append(len(paths));paths.append(candidate);values.append(value);endpoint.append((i,j));update(i,j)
            else:
                rel=candidate
                for coefficient,index in zip(pre.basis_coefficients,byblock[i,j],strict=True):
                    if not coefficient.is_zero:rel-=paths[index].scale_left(coefficient)
                relations.append(rel)
        pos+=1
    assert len(paths)==sum(len(ns) for ns in blocks.values())
    b=path.quotient(relations);assert int(b.dimension())==len(paths)
    def encode(v):return [[str(c),[a.name for a in w.walk_or_vertex()]] for w,c in v.terms]
    projectives=b.indecomposable_projectives();s=b.simple_modules()[-1]
    betti=[]
    resolution=s.projective_resolution()
    for degree in range(3):
        top=resolution.object(degree).top().dimension_vector
        betti.append(top)
        if degree and top[-1]:break
    else:
        raise AssertionError('No self-extension appeared in the claimed two-degree window')
    assert int(b.dimension())==94
    record={'parity':parity, 'partial_characters':partials,
            'vertices':vertices, 'arrows':arrows,
            'relations':[encode(v) for v in relations],
            'corner_generator_paths':[[item.name for item in basis[n].representative.terms[0][0].walk_or_vertex()] for _,_,n in chosen],
            'dimension':94, 'cartan':[z.dimension_vector for z in projectives],
            'minimal_projective_tops':betti,
            'first_positive_self_extension':{'degree':degree,'dimension':top[-1]}}
    report('obstruction',parity,partials,record['first_positive_self_extension'])
    return record

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args=parser.parse_args()
    rows=[check_corner(parity, ','.join(chars))
          for parity in ('10','11')
          for chars in itertools.product('01',repeat=2)]
    expected=[(2,1),(1,1),(2,1),(1,1),(2,2),(2,2),(2,2),(2,2)]
    assert [(z['first_positive_self_extension']['degree'],
             z['first_positive_self_extension']['dimension']) for z in rows]==expected
    input_path=Path('data/auslander-reiten-counterexample/tensor-first-core.json')
    record={'date':datetime.now().astimezone().isoformat(), 'agent':'/root',
            'backend':'Python QPA', 'qpa_version':QPA_VERSION,
            'python':platform.python_version(), 'field':'Q', 'q':'2',
            'path_convention':'traversal order', 'modules':'right',
            'input':str(input_path), 'input_sha256':sha256(input_path.read_bytes()).hexdigest(),
            'scope':'The eight displayed corners, their dimensions and minimal projective resolutions through the first positive self-extension, in degree at most two.',
            'cases':rows, 'elapsed_seconds':time.monotonic()-start}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(record,indent=2)+'\n')
    report('saved',str(args.output))

if __name__=='__main__':
    main()
