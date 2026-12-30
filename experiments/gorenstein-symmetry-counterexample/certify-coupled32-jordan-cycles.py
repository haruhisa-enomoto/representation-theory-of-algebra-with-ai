"""Certify two-step injective syzygy cycles in two coupled 32-dimensional algebras.

Exact GF(5), right modules, traversal-order products. The two parameters are
lambda=1,2; each algebra and its opposite has a nonprojective fourth injective
syzygy isomorphic to its second syzygy. Verification reads the displayed maps.
"""
import argparse
from datetime import datetime, timezone
import hashlib
import importlib.metadata
import json
from pathlib import Path
import qpa


def algebra(lam):
    assert lam in (1,2)
    field=qpa.Field.prime(5)
    names=('a0','a1','b','c0','c1','d','g','tau','x','p','v')
    arrows=[('e0','e1','a0'),('e0','e1','a1'),('e1','e0','b'),
            ('f0','f1','c0'),('f0','f1','c1'),('f1','f0','d'),
            ('e0','f0','g'),('e1','f1','tau'),('f0','e0','x'),
            ('f0','e0','p'),('f1','e0','v')]
    path=qpa.PathAlgebra(field,qpa.Quiver(['e0','e1','f0','f1'],arrows))
    a0,a1,b,c0,c1,d,g,tau,x,p,v=[path.generator(name) for name in names]
    scalar=field.element(lam)
    relations=[b*a0,b*a1,d*c0,d*c1,g*c0-a0*tau,g*c1-a1*tau,
               tau*d-b*g,g*x-a1*b,x*g-c1*d,d*x,x*a0,
               g*p,p*g,tau*v,v*g,c1*d*p,c1*v-c0*d*p,
               p*a0*b,v*a0*b,
               v*a1-(v*a0).scale_left(scalar)-d*p*a0,
               p*a1-(p*a0).scale_left(scalar)-c0*v*a0,
               x*a1-c0*v*a0]
    A=path.quotient(relations)
    assert int(A.dimension())==32
    return A


def integers(matrices):
    return [[[x.representative for x in row] for row in matrix] for matrix in matrices]


def fingerprint(module):
    payload=[list(module.dimension_vector),integers(module.arrow_matrices)]
    return hashlib.sha256(json.dumps(payload,separators=(',',':')).encode()).hexdigest()


def checked_kernel(module):
    cover=module.projective_cover()
    assert cover.is_surjective
    assert cover.source.projective_dimension(0)==0
    assert cover.source.top().dimension_vector==module.top().dimension_vector
    inclusion=cover.kernel_inclusion()
    assert inclusion.is_injective and inclusion.compose(cover).is_zero
    assert inclusion.source.dimension+module.dimension==cover.source.dimension
    kernel=inclusion.source
    record=dict(projective_vector=list(cover.source.dimension_vector),
                projective_top=list(cover.source.top().dimension_vector),
                kernel_vector=list(kernel.dimension_vector),kernel_hash=fingerprint(kernel))
    return kernel,record


def certify_side(A,side,index,saved=None):
    module=A.indecomposable_injectives()[index]
    records=[]
    fourth=None
    for degree in range(1,7):
        module,record=checked_kernel(module)
        records.append(record)
        if degree==4:
            fourth=module
    assert fourth is not None and not fourth.is_zero
    assert fourth.projective_dimension(0) is None
    sixth=module
    assert fourth.dimension_vector==sixth.dimension_vector
    if saved is None:
        isomorphism=fourth.isomorphism_to(sixth)
        assert isomorphism is not None and isomorphism.is_isomorphism
        inverse=isomorphism.inverse()
        maps=dict(isomorphism=integers(isomorphism.vertex_matrices),
                  inverse=integers(inverse.vertex_matrices))
    else:
        assert saved['side']==side and saved['injective_index']==index
        assert saved['steps']==records
        maps=saved['maps']
        isomorphism=fourth.homomorphism_to(sixth,maps['isomorphism'])
        inverse=sixth.homomorphism_to(fourth,maps['inverse'])
    assert isomorphism.compose(inverse)==fourth.identity()
    assert inverse.compose(isomorphism)==sixth.identity()
    return dict(side=side,injective_index=index,steps=records,
                cycle_start=4,period=2,cycle_vector=list(fourth.dimension_vector),maps=maps)


def run(certificate=None):
    if certificate is not None:
        assert certificate['schema']=='gsc-coupled32-jordan-cycles-v1'
        assert certificate['field']=='GF(5)'
        assert len(certificate['cases'])==2
    cases=[]
    for index,lam in enumerate((1,2)):
        A=algebra(lam)
        saved=None if certificate is None else certificate['cases'][index]
        if saved is not None:
            assert saved['lambda']==lam and saved['dimension']==32
            assert len(saved['cycles'])==2
        cycles=[]
        for j,(side,B,injective_index) in enumerate((('right',A,1),('opposite',A.opposite(),3))):
            result=certify_side(B,side,injective_index,None if saved is None else saved['cycles'][j])
            expected=[7,5,7,5] if side=='right' else [7,3,7,3]
            assert result['cycle_vector']==expected
            cycles.append(result)
        cases.append(dict(**{'lambda':lam},dimension=32,cycles=cycles))
    return dict(schema='gsc-coupled32-jordan-cycles-v1',field='GF(5)',
                backend='qpa-rust',version=importlib.metadata.version('qpa-rust'),
                generated_at=datetime.now(timezone.utc).isoformat(),cases=cases)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    mode=parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--generate',type=Path)
    mode.add_argument('--verify',type=Path)
    args=parser.parse_args()
    if args.generate is not None:
        result=run()
        args.generate.parent.mkdir(parents=True,exist_ok=True)
        args.generate.write_text(json.dumps(result,indent=2)+'\n')
        print(json.dumps(dict(status='generated',path=str(args.generate),cases=2,cycles=4,version=result['version'])))
    else:
        result=run(json.loads(args.verify.read_text()))
        print(json.dumps(dict(status='verified',path=str(args.verify),cases=2,cycles=4,version=result['version'])))


if __name__=='__main__':
    main()
