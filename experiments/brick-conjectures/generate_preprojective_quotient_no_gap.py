"""Generate quotient no-gap certificates from all Dynkin preprojective bricks.

All algebra, submodule, quotient, Hom and annihilator operations use QPA.
Finite Weyl groups and output handling are ordinary Python. See the companion
results/brick-conjectures/preprojective-quotient-no-gap.md manifest.
"""
import argparse
from collections import deque
from datetime import datetime
import importlib.metadata
import json
from pathlib import Path
import time
import qpa


def edges_for(kind,n):
    if kind=='A':return [(i,i+1) for i in range(n-1)]
    if kind=='D':return [(0,2),(1,2)]+[(i,i+1) for i in range(2,n-1)]
    if kind=='E':return [(i,i+1) for i in range(n-2)]+[(2,n-1)]
    raise ValueError(kind)

def coxeter(n,edges):
    adjacent=[set() for _ in range(n)]
    for i,j in edges:adjacent[i].add(j);adjacent[j].add(i)
    identity=tuple(tuple(int(i==j) for i in range(n)) for j in range(n))
    states=[identity];words=[[]];parents=[None];ids={identity:0};descents=[]
    for pos,w in enumerate(states):
        ds=[]
        for i in range(n):
            v=tuple(tuple(-x for x in col) if j==i else tuple(x+y for x,y in zip(col,w[i])) if j in adjacent[i] else col for j,col in enumerate(w))
            if all(x<=0 for x in w[i]):ds.append(i)
            elif v not in ids:
                ids[v]=len(states);states.append(v);words.append(words[pos]+[i]);parents.append((pos,i))
        descents.append(ds)
    joins=[i for i,ds in enumerate(descents) if len(ds)==1]
    return states,words,parents,joins

def main():
    pa=argparse.ArgumentParser();pa.add_argument('--kind',default='D');pa.add_argument('--rank',type=int,default=4);pa.add_argument('--field',type=int,default=5);pa.add_argument('--output',type=Path,required=True)
    args=pa.parse_args();n=args.rank;edges=edges_for(args.kind,n);start=time.monotonic()
    states,words,parents,joins=coxeter(n,edges)
    print('WEYL',args.kind,n,len(states),'join_irreducibles',len(joins),flush=True)
    arrows=[]
    for k,(i,j) in enumerate(edges):arrows.extend([(str(i),str(j),f'a{k}'),(str(j),str(i),f'b{k}')])
    field=qpa.Field.prime(args.field);p=qpa.PathAlgebra(field,qpa.Quiver([str(i) for i in range(n)],arrows))
    relations=[p.zero() for _ in range(n)]
    for k,(i,j) in enumerate(edges):
        a,b=p.generator(f'a{k}'),p.generator(f'b{k}');relations[i]=relations[i]+a*b;relations[j]=relations[j]-b*a
    a=p.quotient(relations);basis=a.canonical_basis();print('ALG',a.dimension(),flush=True)
    projectives=a.indecomposable_projectives();regular=qpa.MatrixModule.direct_sum(projectives)
    unit=regular.zero_element()
    for m,inc in zip(projectives,regular.direct_sum_inclusions()):unit=unit+inc.image(m.minimal_generating_set()[0])
    vecs=[unit.act_by_quotient_element(x) for x in basis]
    abasis=regular.element_space(vecs).basis_from_vectors(vecs)
    assert abasis is not None
    def vector(x):return unit.act_by_quotient_element(x)
    def element(v):
        ans=a.zero()
        for c,b in zip(abasis.coefficients(v),basis):
            if not c.is_zero:ans=ans+b.scale_left(c)
        return ans
    needed={0}
    for j in joins:
        while j not in needed:
            needed.add(j);j=parents[j][0]
    cache={0:(basis,vecs)};modules=[];entries=[]
    joinset=set(joins)
    for w in sorted(needed):
        if w==0:continue
        parent,i=parents[w];old_elements,old_vectors=cache[parent]
        left_generators=[a.one()-a.generator(str(i))]+[a.generator(name) for s,t,name in arrows if s==str(i)]
        products=[g*x for g in left_generators for x in old_elements]
        inc=regular.subrepresentation_inclusion([vector(x) for x in products if not x.is_zero])
        current_vectors=inc.images(inc.source.basis_elements())
        current_elements=[element(v) for v in current_vectors]
        cache[w]=(current_elements,current_vectors)
        if w in joinset:
            # A join irreducible has a unique lower cover, hence the BFS parent is it.
            assert len(words[w])==len(words[parent])+1
            assert inc.source.dimension==len(current_vectors),(w,words[w],len(old_vectors),len(current_vectors),inc.source.dimension,[x.print_obj() for x in current_elements])
            quotient=inc.cokernel_projection()
            layer=quotient.range.subrepresentation(quotient.images(old_vectors))
            end=len(layer.hom_basis_to(layer));assert end==1,(w,end)
            assert len(old_vectors)-len(current_vectors)==layer.dimension
            assert layer.dimension_vector==list(states[parent][i]),(w,layer.dimension_vector,states[parent][i])
            modules.append(layer)
            entries.append({'weyl_index':w,'word':words[w],'dimension_vector':layer.dimension_vector,'dimension':layer.dimension,'endomorphism_dimension':end,
                'arrow_matrices':[[[int(c.representative) for c in row] for row in mat] for mat in layer.arrow_matrices]})
        if w%500==0:print('IDEALS',w,'/',len(states),'bricks',len(modules),'seconds',round(time.monotonic()-start,2),flush=True)
    assert len(modules)==len(joins)
    output={'schema':'preprojective-quotient-no-gap-v1','date':datetime.now().astimezone().isoformat(),'kind':args.kind,'rank':n,'field':args.field,'engine':'qpa-rust','engine_version':importlib.metadata.version('qpa-rust'),
       'algebra_dimension':int(a.dimension()),'arrows':arrows,'weyl_count':len(states),'join_irreducible_count':len(joins),'ideal_states_computed':len(cache),'bricks':entries,'quotient_gaps':[]}
    path=args.output;path.parent.mkdir(parents=True,exist_ok=True);path.write_text(json.dumps(output,indent=2)+'\n')
    for k,m in enumerate(modules):
        ann=m.annihilator()
        thin=None
        support_vector=[int(x>0) for x in m.dimension_vector]
        for j,b in enumerate(modules):
            if list(b.dimension_vector)!=support_vector:continue
            if all(v.act_by_quotient_element(t.quotient_element).is_zero for t in ann for v in b.basis_elements()):thin=j;break
        entries[k]['thin_full_support_witness']=thin
        if m.dimension==1:continue
        witness=None
        for j,b in enumerate(modules):
            if b.dimension!=m.dimension-1:continue
            if all(v.act_by_quotient_element(t.quotient_element).is_zero for t in ann for v in b.basis_elements()):witness=j;break
        entries[k]['predecessor_in_faithful_quotient']=witness
        if witness is None:output['quotient_gaps'].append(k);print('GAP',k,entries[k]['dimension_vector'],flush=True)
    output['seconds']=time.monotonic()-start
    path.write_text(json.dumps(output,indent=2)+'\n')
    print('DONE',len(modules),'gaps',output['quotient_gaps'],'seconds',output['seconds'],flush=True)
if __name__=='__main__':main()
