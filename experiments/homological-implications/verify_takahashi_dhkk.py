#!/usr/bin/env python3
"""Exact fixed algebra/module certificate; the all-degree argument is symbolic."""
import argparse
import importlib.metadata
import json
from pathlib import Path
import qpa

def require(ok, message):
    if not ok:
        raise AssertionError(message)

def calculate():
    P=qpa.PathAlgebra(qpa.Field.prime(2),qpa.Quiver.indexed(1,[(1,1,'x'),(1,1,'y')]))
    x,y=[P.generator(z) for z in ('x','y')]
    A=P.quotient([x*x,x*y,y*x,y*y])
    simples=A.simple_modules()
    require(len(simples)==1,'Algebra should have a unique simple')
    S=simples[0]
    syz=S.first_syzygy()
    require(int(A.dimension())==3,'Incorrect dimension')
    require(S.dimension_vector==[1],'Incorrect simple module')
    require(syz.dimension_vector==[2] and syz.is_semisimple,'Syzygy should be two simples')
    require(syz.isomorphic_to(qpa.MatrixModule.direct_sum([S,S])),'Omega(S) is not S^2')
    proj=A.indecomposable_projectives()
    require(len(proj)==1 and proj[0].dimension_vector==[3],'Incorrect regular projective')
    radical=proj[0].radical()
    require(radical.isomorphic_to(syz),'Radical differs from simple syzygy')
    require(radical.radical().is_zero,'Radical square is nonzero')
    # All products of the two loop generators are zero, so the presentation
    # is the commutative local algebra F_2[x,y]/(x,y)^2.
    return {
        'schema':1,
        'engine':{'name':'qpa-rust','version':importlib.metadata.version('qpa-rust')},
        'field':'F_2',
        'module_side':'right (the algebra is commutative)',
        'vertices':1,
        'arrows':[[1,1,'x'],[1,1,'y']],
        'zero_paths':['xx','xy','yx','yy'],
        'dimension':int(A.dimension()),
        'simple_dimension_vector':S.dimension_vector,
        'regular_projective_dimension_vector':proj[0].dimension_vector,
        'simple_syzygy_dimension_vector':syz.dimension_vector,
        'simple_syzygy_is_two_simples':True,
        'radical_square_zero':True,
        'certified_scope':'fixed finite algebra and first syzygy only; infinite rank and DHKK statements are proved symbolically',
    }

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',type=Path)
    parser.add_argument('certificate',type=Path,nargs='?')
    args=parser.parse_args()
    require(bool(args.write)!=bool(args.certificate),'Use --write PATH or CERTIFICATE')
    actual=calculate()
    if args.write:
        args.write.parent.mkdir(parents=True,exist_ok=True)
        args.write.write_text(json.dumps(actual,indent=2)+'\n')
        print(json.dumps({'status':'GENERATED','path':str(args.write),'dimension':3,'Omega_simple':'simple^2'}))
    else:
        expected=json.loads(args.certificate.read_text())
        require(actual==expected,'Certificate mismatch')
        print(json.dumps({'status':'PASS','dimension':3,'Omega_simple':'simple^2','field':'F_2','engine':actual['engine']}))

if __name__=='__main__':
    main()
