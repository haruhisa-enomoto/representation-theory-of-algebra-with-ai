#!/usr/bin/env python3
"""Compute complete finite ADR-derived-quotient homology via source QPA Ext.

The Tor/Ext duality used here is proved in the mathematical note linked by
results/cartan-determinant-proof/adr-derived-homology.md.
QPA owns all module operations; SymPy only performs exact integer/polynomial
matrix arithmetic. No experiment is imported as a library.
"""
import argparse
from datetime import datetime, timezone
import importlib.metadata
import json
from pathlib import Path
import platform
import resource
import signal
import time

import qpa
import sympy as sp


def ints(matrix):
    return [list(map(int, row)) for row in matrix]


def maps(matrices):
    return [[[x.representative for x in row] for row in matrix] for matrix in matrices]


def source_resolution(S, expected):
    steps=[]
    for degree in range(expected+1):
        cover=S.projective_cover()
        assert cover.source.is_projective and cover.is_surjective
        assert cover.top().is_isomorphism
        inc=cover.kernel_inclusion(); K=inc.source
        step={'degree':degree,'module':S.dimension_vector,
              'projective':cover.source.dimension_vector,'kernel':K.dimension_vector,
              'cover_matrices':maps(cover.vertex_matrices),
              'kernel_inclusion_matrices':maps(inc.vertex_matrices)}
        if K.is_zero:
            assert degree==expected and cover.is_isomorphism
            exact=S.finite_complex(0,[cover])
            assert exact.homology(-1).is_zero and exact.homology(0).is_zero
            step['terminal_isomorphism_and_exact_two_term_complex']=True
            steps.append(step)
            return {'projective_dimension':degree,'steps':steps}
        assert inc.short_exact_sequence_with(cover).is_short_exact_sequence
        step['nonzero_kernel_short_exact']=True
        steps.append(step); S=K
    raise AssertionError('source resolution did not terminate')


def source(case):
    if case=='happel':
        p=2; vertices=['0','1']
        arrows=[('0','1','a'),('0','1','b'),('1','0','v')]
        P=qpa.PathAlgebra(qpa.Field.prime(p),qpa.Quiver(vertices,arrows))
        a,b,v=[P.generator(x) for x in ['a','b','v']]
        R=P.quotient([a*v,v*b]).as_quiver_algebra()
        rels=['a*v','v*b']; pds=[3,2]; dimensions=[8,51,14]; determinant='1'
    elif case=='tor_pair':
        p=3; vertices=['f','0','1']
        arrows=[('0','1','a'),('0','1','b'),('1','0','v'),('f','0','m'),('1','f','n')]
        P=qpa.PathAlgebra(qpa.Field.prime(p),qpa.Quiver(vertices,arrows))
        a,b,v,m,n=[P.generator(x) for x in ['a','b','v','m','n']]
        R=P.quotient([a*v,v*b,m*b-m*a,b*n-a*n-a*n,n*m]).as_quiver_algebra()
        rels=['a*v','v*b','m*b-m*a','b*n-2*a*n','n*m']
        pds=[2,4,3]; dimensions=[13,77,19]; determinant='t'
    else:raise ValueError(case)
    assert R.quotient_algebra.dimension()==str(dimensions[0])
    return R,{'field':f'GF({p})','vertices':vertices,'arrows':arrows,
              'relations':rels,'simple_projective_dimensions':pds,
              'global_dimension':max(pds),'expected_dimensions':dimensions,
              'expected_homological_determinant':determinant}


def adr_list(R):
    Ps=R.indecomposable_projectives()
    active=[(i,P.identity()) for i,P in enumerate(Ps)]; proper=[]
    for depth in range(1,R.loewy_length+1):
        nxt=[]
        for index,inc in active:
            radical=inc.source.radical_inclusion()
            if radical.source.is_zero:continue
            composite=radical.compose(inc)
            proper.append((composite.cokernel(),{'projective_index':index,'quotient_depth':depth}))
            nxt.append((index,composite))
        active=nxt
    modules=list(Ps)+[M for M,_ in reversed(proper)]
    labels=[{'projective_index':i,'original_projective':True} for i in range(len(Ps))]
    labels += [label for _,label in reversed(proper)]
    for i,(M,label) in enumerate(zip(modules,labels),1):
        label.update(vertex_position=i,dimension_vector=M.dimension_vector,loewy_length=M.loewy_length)
    return modules,labels,len(Ps)


def run_case(case):
    started=time.monotonic()
    R,description=source(case); d=description['global_dimension']
    resolutions=[source_resolution(S,pd) for S,pd in zip(R.simple_modules(),description['simple_projective_dimensions'])]
    modules,labels,n=adr_list(R); Xs=modules[n:]; size=len(Xs)
    B=R.quotient_algebra.adr_algebra().algebra
    C=B.quiver_algebra_of_a_mod_aea(list(range(1,n+1)))
    assert B.quotient_algebra.dimension()==str(description['expected_dimensions'][1])
    assert C.quotient_algebra.dimension()==str(description['expected_dimensions'][2])
    homs=[[X.hom_dimension_to(Y) for Y in modules] for X in modules]
    assert B.cartan_matrix()==homs
    BC=sp.Matrix(homs); DC=BC[:n,:n]
    assert DC==sp.Matrix(R.cartan_matrix()).T
    CC=sp.Matrix(C.cartan_matrix())
    assert [P.dimension_vector for P in C.indecomposable_projectives()]==CC.tolist()
    euler_schur=BC[n:,n:]-BC[n:,:n]*DC.inv()*BC[:n,n:]
    H=[ints(CC.tolist())]+[[[0]*size for _ in range(size)] for _ in range(d+1)]
    tensor0=[[0]*size for _ in range(size)]
    nakayama=[]
    syzygies=[[Y.nth_syzygy(r) for r in range(d)] for Y in Xs]
    for i,X in enumerate(Xs):
        NX=X.nakayama()
        assert NX.right_acting_algebra.is_identical(R)
        nakayama.append(NX.dimension_vector)
        for j,Y in enumerate(Xs):
            tensor0[i][j]=Y.hom_dimension_to(NX)
            H[1][i][j]=tensor0[i][j]-homs[n+i][n+j]+H[0][i][j]
            assert H[1][i][j]>=0
            for r in range(1,d+1):
                H[r+1][i][j]=syzygies[j][r-1].ext1_dimension(NX)
    euler=sum(((-1)**r*sp.Matrix(h) for r,h in enumerate(H)),sp.zeros(size))
    assert euler==euler_schur
    t=sp.Symbol('t')
    signed=sum(((-t)**r*sp.Matrix(h) for r,h in enumerate(H)),sp.zeros(size))
    polynomial=sp.Poly(signed.det(),t,domain=sp.ZZ)
    assert polynomial.as_expr()==sp.sympify(description['expected_homological_determinant'])
    result={'case':case,'source':description,'source_cartan':R.cartan_matrix(),
            'source_resolutions':resolutions,'adr_modules':labels,
            'adr_cartan':homs,'quotient_cartan':ints(CC.tolist()),
            'tensor_zero_dimensions':tensor0,
            'nakayama_dimension_vectors':nakayama,
            'syzygy_dimension_vectors':[[M.dimension_vector for M in row] for row in syzygies],
            'homology_dimension_matrices':H,
            'euler_matrix':ints(euler.tolist()),
            'homological_determinant':str(polynomial.as_expr()),
            'homological_determinant_coefficients_descending':list(map(int,polynomial.all_coeffs())),
            'largest_nonzero_homological_degree':max(r for r,h in enumerate(H) if any(any(row) for row in h)),
            'checks':{'source_projective_covers':sum(len(r['steps']) for r in resolutions),
                      'source_nonzero_kernel_short_exact_sequences':sum(len(r['steps'])-1 for r in resolutions),
                      'terminal_isomorphisms_and_exact_two_term_complexes':n,
                      'adr_hom_dimensions':len(modules)**2,
                      'source_nakayama_modules':size,
                      'tensor_zero_hom_dimensions':size**2,
                      'higher_ext_dimensions':size**2*d,
                      'finite_euler_schur_identity':True},
            'metrics':{'elapsed_seconds':time.monotonic()-started,
                       'peak_rss_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}}
    if case=='happel':
        X,Y=Xs[2],Xs[4]
        q=X.top_projection(); iso=q.range.isomorphism_to(Y)
        assert iso is not None and iso.is_isomorphism
        kernel=q.kernel_inclusion().source
        assert kernel.is_semisimple and kernel.dimension_vector==[0,2]
        assert H[0][2][4]==1
        cone=sp.Matrix([0,0,1,0,-1])
        cone_euler=int((cone.T*euler*cone)[0])
        assert cone_euler==-1
        result['loewy_cone']={'source_object_index':2,'target_object_index':4,
                             'source_quotient_map':maps(q.vertex_matrices),
                             'source_kernel_dimension_vector':kernel.dimension_vector,
                             'class_vector_up_to_global_sign':list(cone),
                             'self_euler':cone_euler,
                             'hypothetical_semisimple_kernel_self_euler':int(4*euler[3,3])}
        result['loewy_cone']['class_vector_up_to_global_sign']=list(map(int,cone))
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate',type=Path,
        default=Path('data/cartan-determinant-proof/adr-derived-homology.json'))
    args=parser.parse_args()
    resource.setrlimit(resource.RLIMIT_AS,(1536*1024**2,1536*1024**2))
    def stop(*_):raise TimeoutError('180-second wall-time guard exceeded')
    signal.signal(signal.SIGALRM,stop);signal.alarm(180)
    started=time.monotonic()
    cases=[run_case(case) for case in ['happel','tor_pair']]
    out={'schema':'adr-derived-homology-v1','date_utc':datetime.now(timezone.utc).isoformat(),
         'backend':{'qpa_rust':importlib.metadata.version('qpa-rust'),
                    'sympy':sp.__version__,'python':platform.python_version()},
         'conventions':{'source_modules':'right R-modules','paths':'traversal order',
                        'adr':'B=End_R(G)^op in ordinary function-composition notation',
                        'corner':'eBe=R^op; left-module source A=R^op',
                        'matrix':'source-row Peirce dimensions',
                        'homology':'nonnegative homological degree; signed matrix sum_r (-t)^r dim H_r(Q)'},
         'formula':'H1 dimensions=dim Hom_R(Y,nu X)-dim Hom_R(X,Y)+stableHom(X,Y); H_(r+1)^*=Ext_R^r(Y,nu X), r>=1',
         'source_locators':{'nakayama':'QPA lib/functors.gi:579-593; qpa-rust crates/qpa-gbnp/src/module/stable_and_functors.rs:1161',
                            'adr_ordering':'qpa-rust crates/qpa-gbnp/src/algebra_conversion.rs:470-550',
                            'ext':'qpa.MatrixModule.ext1_dimension and nth_syzygy, documented dimension shifting'},
         'cases':cases,
         'scope':'Complete finite homology dimension matrices at the two specified fields. No dg multiplication or derived tensor powers computed; no universal determinant positivity inferred.',
         'metrics':{'elapsed_seconds':time.monotonic()-started,
                    'peak_rss_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                    'wall_guard_seconds':180,'memory_guard_bytes':1536*1024**2}}
    args.certificate.parent.mkdir(parents=True,exist_ok=True)
    args.certificate.write_text(json.dumps(out,indent=2)+'\n')
    signal.alarm(0)
    print(json.dumps({'certificate':str(args.certificate),'determinants':{c['case']:c['homological_determinant'] for c in cases},'metrics':out['metrics']},indent=2))


if __name__=='__main__':main()
