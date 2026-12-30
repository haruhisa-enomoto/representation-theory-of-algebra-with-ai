"""Exact finite F_2 test of simultaneous projective mutations.

Scope: all subsets of sizes two and three on the five ordered states
listed in results/homological-implications/tomonaga-weighted-multimutation.md.
Algebra/module operations use QPA; Python only constructs presentations
and enumerates subsets. No claim about arbitrary silting objects is made.
"""

import json
from itertools import combinations
import qpa
from lib.two_term_complexes_qpa import projective_left_mutation_map


def weighted():
    field=qpa.Field.prime(2)
    arrows=[(str(i+1),str(i),f'{v}{i}') for i in range(3) for v in ['x','y']]
    arrows += [(str(i+2),str(i),f'z{i}') for i in range(2)]
    pa=qpa.PathAlgebra(field,qpa.Quiver([str(i) for i in range(4)],arrows))
    g=pa.generator
    relations=[g(f'x{i+1}')*g(f'y{i}')-g(f'y{i+1}')*g(f'x{i}') for i in range(2)]
    relations += [g('z1')*g('x0')-g('x2')*g('z0'),g('z1')*g('y0')-g('y2')*g('z0')]
    return pa.quotient(relations)


def mutate_single(a,i):
    f=projective_left_mutation_map(a,i)
    assert f.kernel().is_zero
    ps=a.indecomposable_projectives()
    ps[i]=f.cokernel()
    e=qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(ps)
    assert not e.relations_may_be_incomplete
    b=e.quotient_algebra if e.is_quotient else e.path_algebra
    return b.opposite()


def report(a,label):
    ss=a.simple_modules(); ps=a.indecomposable_projectives(); v=len(ss)
    pd=[s.projective_dimension(3) for s in ss]
    assert max(pd)<=2,pd
    table=[[s.first_syzygy().ext1(p).dimension for p in ps] for s in ss]
    print(json.dumps({'host':label,'dimension':a.dimension(),'pd':pd,'ext2proj':table,'arrows':a.quiver.arrows}),flush=True)
    for size in range(2,v):
        for subset in combinations(range(v),size):
            outside=[j for j in range(v) if j not in subset]
            if any(table[i][j] for i in subset for j in outside): continue
            if all(pd[i]<2 for i in subset):
                print(json.dumps({'host':label,'subset':subset,'source_criterion_proved':True}),flush=True)
                continue
            p=qpa.MatrixModule.direct_sum([ps[i] for i in subset]); q=qpa.MatrixModule.direct_sum([ps[j] for j in outside])
            f=p.minimal_left_add_approximation(q)
            assert f is not None
            k=f.kernel(); c=f.cokernel()
            h1=q.hom_basis_to(k); h2=c.hom_basis_to(k)
            assert h1 is not None and h2 is not None
            row={'host':label,'subset':subset,'source_criterion_proved':False,'kernel':k.dimension_vector,'cokernel':c.dimension_vector,'negative_hom':len(h1)+len(h2)}
            print(json.dumps(row),flush=True)
            if row['negative_hom']: raise RuntimeError('CANDIDATE: negative Hom survives')
    return pd,table

if __name__=='__main__':
    import importlib.metadata
    print(json.dumps({'engine':'qpa-rust Python binding','version':importlib.metadata.version('qpa-rust'),'field':'F_2','module_side':'right'}),flush=True)
    a=weighted(); assert a.dimension()=='24'
    report(a,'weighted_112')
    b=mutate_single(a,0)
    pd,table=report(b,'weighted_112_mut0')
    for i in range(4):
        if not any(table[i][j] for j in range(4) if j!=i):
            report(mutate_single(b,i),f'weighted_112_mut0_{i}')
    print(json.dumps({'completed':True,'ordered_hosts':5,'subset_size_range':[2,3]}),flush=True)
