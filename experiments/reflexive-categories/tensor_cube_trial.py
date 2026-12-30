"""Bounded QPA corroboration; canonical reflexivity is proved in the note."""
import json
import platform
import qpa

def check(p, d):
    vertices=[str(i) for i in range(1 << d)]
    arrows=[(str(s),str(s | (1 << i)),f"a{s}_{i}")
            for s in range(1 << d) for i in range(d) if not s & (1 << i)]
    path=qpa.PathAlgebra(qpa.Field.prime(p), qpa.Quiver(vertices,arrows))
    relations=[]
    for s in range(1 << d):
        for i in range(d):
            for j in range(i+1,d):
                if not s & ((1 << i)|(1 << j)):
                    relations.append(path.generator(f"a{s}_{i}")*path.generator(f"a{s | (1 << i)}_{j}")-
                                     path.generator(f"a{s}_{j}")*path.generator(f"a{s | (1 << j)}_{i}"))
    algebra=path.quotient(relations) if relations else path
    simple=algebra.simple_modules()[0]
    omega1=simple.first_syzygy()
    omega2=omega1.first_syzygy()
    projectives=algebra.indecomposable_projectives()
    ext1=[simple.ext1(P).dimension for P in projectives]
    ext2=[omega1.ext1(P).dimension for P in projectives]
    pd=simple.projective_dimension(d+1)
    syzpd=omega2.projective_dimension(d+1)
    assert pd==d
    assert sum(P.dimension for P in projectives)==3**d
    assert omega2.dimension==((d-2)*2**(d-1)+1)
    assert syzpd==max(0,d-2)
    if d>=3:
        assert not any(ext1) and not any(ext2)
    return dict(p=p,d=d,algebra_dimension=sum(P.dimension for P in projectives),
                simple_pd=pd,omega2_pd=syzpd,omega2_dimension=omega2.dimension,
                omega2_dimension_vector=omega2.dimension_vector,
                ext1_simple_to_projectives=ext1,ext2_simple_to_projectives=ext2)

if __name__=='__main__':
    output=dict(python=platform.python_version(),backend='qpa-rust 0.1.0',
                scope='d=2,3 and p=2,3; Ext2 computed by dimension shifting',
                cases=[check(p,d) for p in (2,3) for d in (2,3)])
    print(json.dumps(output,indent=2))
