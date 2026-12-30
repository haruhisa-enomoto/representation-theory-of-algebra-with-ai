"""Compare minimal simple Betti multiplicities of source ADR(R) and D15.

Reconstructs both algebras with supported QPA APIs. Uses no experiment imports.
The identification of D15 with the repaired graded corner is a cited input.
"""
from pathlib import Path
from importlib.metadata import version
import argparse
import json
import resource
import signal
import time
import qpa

ARROWS=[('v1','v2','a1'),('v1','v2','a2'),('v2','v1','a3'),('v2','v3','a4'),('v2','v4','a5'),('v3','v2','a6'),('v3','v4','a7'),('v4','v3','a8')]

def matrices(mats):
    return [[[int(c.representative) for c in row] for row in m] for m in mats]

def module(M):
    return {'dimension_vector':M.dimension_vector,'arrow_matrices':matrices(M.arrow_matrices)}

def source(field):
    p=qpa.PathAlgebra(field,qpa.Quiver(['v'],[('v','v','x'),('v','v','y')]))
    x,y=p.generator('x'),p.generator('y')
    R=p.quotient([x*x,y*y*y,y*x-x*y*y])
    assert R.dimension()=='6'
    return R.adr_algebra().algebra

def target(field):
    p=qpa.PathAlgebra(field,qpa.Quiver(['v1','v2','v3','v4'],ARROWS))
    def w(indices):
        z=p.generator('a'+str(indices[0]))
        for i in indices[1:]:z=z*p.generator('a'+str(i))
        return z
    relations=[w(z) for z in [[1,3],[2,3],[2,4],[2,5],[4,6],[4,7],[7,8]]]
    relations.append(w([3,1])+w([5,8,6]))
    return qpa.QuiverAlgebra.from_quotient_algebra(p.quotient(relations))

def resolve(A,order):
    simples=A.simple_modules(); results=[]
    for label,index in enumerate(order):
        X=simples[index]; rows=[]; steps=[]
        for degree in range(9):
            cover=X.projective_cover(); inclusion=cover.kernel_inclusion(); K=cover.kernel()
            assert cover.is_surjective and cover.source.is_projective
            assert inclusion.is_injective and inclusion.compose(cover).is_zero
            top=cover.source.top().dimension_vector
            assert top==X.top().dimension_vector
            if K.is_zero:
                assert cover.is_isomorphism
                c=X.finite_complex(0,[cover])
                assert c.homology(-1).is_zero and c.homology(0).is_zero
            else:
                assert inclusion.short_exact_sequence_with(cover).is_short_exact_sequence
            rows.append([top[j] for j in order])
            steps.append({'degree':degree,'syzygy':module(X),'projective':module(cover.source),
                'cover_matrices':matrices(cover.vertex_matrices),
                'kernel_inclusion_matrices':matrices(inclusion.vertex_matrices),
                'next_syzygy_dimension_vector':K.dimension_vector,
                'exactness':'terminal isomorphism and exact two-term complex' if K.is_zero else 'short exact kernel-cover sequence'})
            if K.is_zero:break
            X=K
        else:raise RuntimeError('depth8 guard exhausted')
        results.append({'simple':'S'+str(label),'presentation_vertex_index':index,
            'projective_dimension':degree,'Betti_multiplicities':rows,'steps':steps})
    return results

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--output-dir',type=Path,default=Path('.research-scratch/cartan-determinant-proof/source-repair-betti'))
    ap.add_argument('--certificate',type=Path)
    args=ap.parse_args(); started=time.monotonic()
    memory=1536*1024**2;resource.setrlimit(resource.RLIMIT_AS,(memory,memory))
    def expired(signum,frame):raise TimeoutError('180-second wall guard')
    signal.signal(signal.SIGALRM,expired);signal.setitimer(signal.ITIMER_REAL,180)
    field=qpa.Field.prime(2); A=source(field); B=target(field)
    assert A.quotient_algebra.dimension()=='48' and B.quotient_algebra.dimension()=='48'
    ao=list(range(4));bo=[3,2,1,0]
    source_cartan=A.cartan_matrix();target_cartan=B.cartan_matrix()
    assert source_cartan==[[target_cartan[i][j] for j in bo] for i in bo]
    sa,sb=resolve(A,ao),resolve(B,bo)
    assert [s['projective_dimension'] for s in sa]==[1,2,3,4]
    assert [s['projective_dimension'] for s in sb]==[1,2,3,4]
    expected=[[[1,0,0,0],[0,1,0,0]],
        [[0,1,0,0],[1,0,1,0],[0,1,0,0]],
        [[0,0,1,0],[1,1,0,1],[1,0,2,0],[0,1,0,0]],
        [[0,0,0,1],[0,0,2,0],[1,1,0,2],[1,0,2,0],[0,1,0,0]]]
    assert [r['Betti_multiplicities'] for r in sa]==expected
    assert [r['Betti_multiplicities'] for r in sb]==expected
    for i,rows in enumerate(expected):
        euler=[sum((-1)**n*row[j] for n,row in enumerate(rows)) for j in range(4)]
        assert [sum(euler[j]*source_cartan[j][k] for j in range(4)) for k in range(4)]==[int(i==k) for k in range(4)]
    cancellation=[]
    for a,b in zip(sa,sb):
        ba,bb=a['Betti_multiplicities'],b['Betti_multiplicities']
        last=max(len(ba),len(bb)); gamma=[[0]*4]
        for n in range(last+1):
            va=ba[n] if n<len(ba) else [0]*4
            vb=bb[n] if n<len(bb) else [0]*4
            nxt=[vb[j]-va[j]-gamma[n][j] for j in range(4)]
            assert min(nxt)>=0,'negative cancellation multiplicity'
            gamma.append(nxt)
        assert gamma[1]==[0]*4 and gamma[-1]==[0]*4
        assert not any(any(v) for v in gamma)
        cancellation.append({'simple':a['simple'],'gamma_n':gamma,
            'nonzero_disks':[{'upper_degree':n,'lower_degree':n-1,'projective_multiplicities':v}
                for n,v in enumerate(gamma) if any(v)]})
    cert={'field':'GF(2)','date':'2026-10-24','qpa_rust_version':version('qpa-rust'),
        'source':'QPA ADR of GF(2)<x,y>/(x^2,y^3,y*x-x*y^2)',
        'target':'D15=B15^op in the certified eight-arrow presentation',
        'convention':'QPA right modules; common projective/simple labels 0,1,2,3; D15 vertices reversed',
        'target_identification_input':'threads/cartan-determinant-proof/notes/2026-10-24-042812-one-projective-map-image-repairs-the-graded-corner.md',
        'source_presentation':A.qpa_text(),'target_presentation':B.qpa_text(),
        'Cartan_projective_rows':source_cartan,
        'source_simple_resolutions':sa,'target_simple_resolutions':sb,
        'source_and_target_Betti_equal':all(a['Betti_multiplicities']==b['Betti_multiplicities'] for a,b in zip(sa,sb)),
        'cancellation_convention':'beta_B(n)=beta_A(n)+gamma_n+gamma_(n+1); disk gamma_n occupies degrees n,n-1',
        'cancellation':cancellation,
        'API_locators':['qpa.QuotientAlgebra.adr_algebra','qpa.MatrixModule.projective_cover','kernel, kernel_inclusion, top, short_exact_sequence_with, finite_complex'],
        'status':'verified-computationally over GF(2); existing target identification used as supplied, no independent proof audit',
        'runtime_seconds':time.monotonic()-started,
        'peak_rss_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
    output=args.certificate or args.output_dir/'certificate-GF2.json'
    output.parent.mkdir(parents=True,exist_ok=True);output.write_text(json.dumps(cert,indent=2)+'\n')
    signal.setitimer(signal.ITIMER_REAL,0)
    print(json.dumps({k:cert[k] for k in ['source_and_target_Betti_equal','cancellation','runtime_seconds','peak_rss_kib']},indent=2),flush=True)
    print(json.dumps({'source':[r['Betti_multiplicities'] for r in sa],'target':[r['Betti_multiplicities'] for r in sb]},indent=2),flush=True)

if __name__=='__main__':main()
