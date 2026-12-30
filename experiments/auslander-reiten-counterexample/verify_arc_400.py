"""Exact quantum-cube overlap and uniform differential certificate for ARC 400."""
from argparse import ArgumentParser
from collections import defaultdict
from fractions import Fraction
from functools import cache
from itertools import product
import json
from pathlib import Path
import qpa

def accumulate(row, term, coeff):
    value=row.get(term,0)+coeff
    if value:row[term]=value
    elif term in row:del row[term]

def add(row, other, coeff=1):
    for term,c in other.items():accumulate(row,term,c*coeff)

def reduce(row, pivots):
    out=dict(row)
    for p in sorted(pivots):
        if p in out:add(out,pivots[p],-out[p])
    return out

def echelon(rows):
    pivots={}
    for row in rows:
        out=reduce(row,pivots)
        if out:
            p=min(out);s=out[p]
            pivots[p]={a:Fraction(c,s) for a,c in out.items()}
    return pivots

def compute():
    k=qpa.Field.rational()
    pa=qpa.PathAlgebra(k,qpa.Quiver(['e'],[('e','e','x'),('e','e','y')]))
    x,y=(pa.generator(s) for s in ('x','y'))
    ring=pa.quotient([x*x,y*y,y*x-(x*y).scale_left(k.element(2))])
    cb=ring.canonical_basis_object(); elements=cb.basis_vectors
    words=[''.join(p.name for p in v.representative.terms[0][0].walk_or_vertex()) for v in elements]
    factor={}
    for (i,u),(j,v) in product(enumerate(words),repeat=2):
        vals=cb.coefficients(elements[i]*elements[j])
        factor[u,v]={words[l]:Fraction(int(c.numerator),int(c.denominator)) for l,c in enumerate(vals) if not c.is_zero}
    def length(u):return 0 if u=='e' else len(u)
    def endpoint(p):
        v,ws=p
        return tuple((b+length(w))%2 for b,w in zip(v,ws))
    @cache
    def monomial_product(a,b):
        if endpoint(a)!=b[0]:return {}
        factors=[]
        for u,v in zip(a[1][:-1],b[1][:-1]):factors.append(list(factor[u,v].items()))
        u=a[1][-1];v=b[1][-1]
        if u=='z' and v=='z':return {}
        last='z' if 'z' in (u,v) else 'e'
        out={}
        for picked in product(*factors):
            wt=1
            for _,c in picked:wt*=c
            out[a[0],tuple(p for p,_ in picked)+(last,)]=wt
        return out
    def multiply(left,right):
        out={}
        for a,u in left.items():
            for b,v in right.items():add(out,monomial_product(a,b),u*v)
        return out
    tip={'r':(0,0),'s':(1,1),'p':(1,0),'q':(0,1)}
    def path(start,word):
        return (tip[start],('e','z') if word=='z' else (word,'e'))
    def combo(*terms):
        out={}
        for start,word,c in terms:accumulate(out,path(start,word),c)
        return out
    gg=[combo(('r','e',1)),combo(('s','e',1)),combo(('p','e',1),('q','e',1))]
    for v,ws in [('r','xyz'),('q','xy'),('p','zx'),('s','x')]:
        gg.extend(combo((v,w,1)) for w in ws)
    gg.extend([combo(('s','y',1),('s','z',-1)),combo(('p','y',1),('q','z',1))])
    tipspace=echelon(gg)
    while True:
        extended=echelon([*tipspace.values(),*(multiply(a,b) for a,b in product(tipspace.values(),gg))])
        if len(extended)==len(tipspace):break
        tipspace=extended
    assert len(tipspace)==28
    def gauge(v):return (-1)**(v[1]*v[2])
    def outer(mode,i,w,vec):
        out={}
        for (v,ws),c in vec.items():
            a=((i,*v),(w,*ws)) if mode=='23' else ((v[0],i,v[1]),(ws[0],w,ws[1]))
            accumulate(out,a,c if mode=='23' else c*gauge(a[0])*gauge(endpoint(a)))
        return out
    vertices=list(product(range(2),repeat=3))
    basis=[(v,(x,y,z)) for v in vertices for x,y,z in product(words,words,('e','z'))]
    pair={m:echelon(outer(m,i,w,r) for i,w,r in product(range(2),words,tipspace.values())) for m in ('23','13')}
    together=echelon([*pair['23'].values(),*pair['13'].values()])
    # Use the four explicit paths from the proof, independent of an echelon order.
    paths=[((1,1,0),('y','e','e')),((1,1,0),('y','y','e')),
           ((1,1,1),('y','y','e')),((1,1,1),('y','y','z'))]
    residual=[reduce({p:1},together) for p in paths]
    assert len(basis)==256 and [len(pair[m]) for m in ('23','13')]==[224,224]
    assert len(together)==252 and len(echelon(residual))==4
    # In a triple term each scalar in a pencil is arbitrary. Test the constants
    # and each independent coefficient, for each group of odd parities.
    templates=defaultdict(lambda:defaultdict(dict))
    for v in vertices:
        weight=sum(v)
        for i in range(3):
            target=weight+(1 if not v[i] else -1)
            # Odd exponents keep all half-indices fixed; even exponents
            # lower precisely the half-index of the direction i.
            destination=-1 if v[i] else i
            group=(weight,target,destination)
            sign=(-1)**sum(v[:i])
            ws=['e']*3; ws[i]='z' if i==2 else 'y'
            accumulate(templates[group]['constant'],(v,tuple(ws)),sign)
            if i<2:
                ws[i]='x'
                accumulate(templates[group][f'x{i+1}'],(v,tuple(ws)),-sign)
    table={}
    for (s,t,drop),by_coeff in templates.items():
        for label,vec in by_coeff.items():
            assert all(not reduce(vec,pair[m]) for m in ('23','13'))
            for side in ('left','right'):
                outcomes=[]
                for index,p in enumerate(paths):
                    pp={p:1}
                    result=reduce(multiply(vec,pp) if side=='left' else multiply(pp,vec),together)
                    hit=next((j for j,r in enumerate(residual) if r==result),None) if result else None
                    assert not result or hit is not None
                    if hit is not None:outcomes.append((index,hit))
                expected=[]
                if label=='constant' and (s,t,side)==(1,0,'right'):expected=[(0,1),(2,3)]
                if label=='constant' and (s,t,side)==(3,2,'left'):expected=[(0,2),(1,3)]
                assert outcomes==expected,((s,t,drop,label,side),outcomes,expected)
                if outcomes:table[f'{side}_{s}_to_{t}']=outcomes
    return {'field':'Q','scope':'Exact finite intersection, all symbolic coefficient templates and overlap actions. All-degree resolution and Ext transfer are proved separately.',
            'ambient_core_dimension':len(basis),'two_pair_subalgebra_dimensions':{m:len(z) for m,z in pair.items()},
            'sum_dimension':len(together),'intersection_dimension':sum(map(len,pair.values()))-len(together),
            'overlap_paths':paths,'number_of_symbolic_templates':sum(map(len,templates.values())),'overlap_actions_zero_based':table,
            'source_dimension':428,'new_saving':len(together)-len(pair['13']),'arc_dimension':428-(len(together)-len(pair['13']))}

if __name__=='__main__':
    parser=ArgumentParser(); parser.add_argument('--output',type=Path); args=parser.parse_args()
    rendered=json.dumps(compute(),indent=2)+'\n'
    if args.output:args.output.write_text(rendered)
    else:print(rendered,end='')
