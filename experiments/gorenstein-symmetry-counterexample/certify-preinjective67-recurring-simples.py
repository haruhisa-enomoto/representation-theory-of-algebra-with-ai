"""Certify recurring simple summands in two 67-dimensional contexts.

Right modules, traversal-order paths, exact GF(5). Generate a certificate
or verify its displayed splitting maps against the first three exact QPA
projective kernels. No resolution-depth nontermination inference is used.
"""
import json
import argparse
import hashlib
import importlib.metadata
from datetime import datetime, timezone
from pathlib import Path
import qpa


def context(alpha=(0,1,1),
            lift0=((1,0,0,0),(0,0,1,0)),
            lift1=((0,1,0,1),(1,0,0,1)), prime=5):
    assert len(alpha)==3
    assert len(lift0)==len(lift1)==2
    assert all(len(row)==4 for row in lift0+lift1)
    assert lift1[0][3]==alpha[1] and lift1[1][3]==alpha[2]
    field=qpa.Field.prime(prime)
    names=('a0','a1','b','c0','c1','d','g','tau','x')
    arrows=[('e0','e1','a0'),('e0','e1','a1'),('e1','e0','b'),
            ('f0','f1','c0'),('f0','f1','c1'),('f1','f0','d'),
            ('e0','f0','g'),('e1','f1','tau'),('f0','e0','x')]
    arrows += [('f1','e0',f'v{i}_{j}') for i in range(3) for j in range(4)
               if (i,j)!=(0,3)]
    path=qpa.PathAlgebra(field,qpa.Quiver(['e0','e1','f0','f1'],arrows))
    a0,a1,b,c0,c1,d,g,tau,x=[path.generator(name) for name in names]
    v=[[None if (i,j)==(0,3) else path.generator(f'v{i}_{j}')
        for j in range(4)] for i in range(3)]
    def scale(el,c):
        return el.scale_left(field.element(c))
    v[0][3]=d*x
    for i,c in enumerate(alpha):
        v[0][3]=v[0][3]-scale(v[i][2]*a0*b,c)
    relations=[b*a0,b*a1,d*c0,d*c1,g*c0-a0*tau,g*c1-a1*tau,
               tau*d-b*g,g*x-a1*b,x*g-c1*d]
    for j in range(4):
        relations += [c0*v[2][j],c1*v[0][j],
                      c1*v[1][j]-c0*v[0][j],
                      c1*v[2][j]-c0*v[1][j]]
    for row in v:
        relations += [row[0]*a0+row[1]*a1,row[1]*a0+row[2]*a1,
                      row[3]*a0,row[3]*a1]
        relations += [row[j]*a1*b for j in range(3)]
        for gen in row:
            relations += [tau*gen,gen*g]
    for arrow,lift in [(a0,lift0),(a1,lift1)]:
        relation=x*arrow
        for i,row in enumerate(lift):
            ys=[v[i][j]*a1 for j in range(3)]+[v[i][2]*a0]
            for y,c in zip(ys,row):
                relation=relation-scale(c0*y,c)
        relations.append(relation)
    algebra=path.quotient(relations)
    assert int(algebra.dimension())==67
    return algebra


CASES = [
    dict(alpha=(0,1,1),lift0=((1,0,0,0),(0,0,1,0)),
         lift1=((0,1,0,1),(1,0,0,1))),
    dict(alpha=(0,0,0),lift0=((0,0,0,0),(0,0,0,0)),
         lift1=((1,0,0,0),(0,1,0,0))),
]


def integers(matrices):
    return [[[value.representative for value in row] for row in matrix]
            for matrix in matrices]


def fingerprint(module):
    payload = [list(module.dimension_vector), integers(module.arrow_matrices)]
    return hashlib.sha256(json.dumps(payload, separators=(',', ':')).encode()).hexdigest()


def third_kernel(module):
    records=[]
    for _ in range(3):
        cover=module.projective_cover()
        assert cover.source.projective_dimension(0)==0
        assert cover.is_surjective
        inclusion=cover.kernel_inclusion()
        assert inclusion.is_injective and inclusion.compose(cover).is_zero
        assert inclusion.source.dimension+module.dimension==cover.source.dimension
        module=inclusion.source
        records.append(dict(projective_vector=list(cover.source.dimension_vector),
                            projective_top=list(cover.source.top().dimension_vector),
                            kernel_vector=list(module.dimension_vector),
                            kernel_hash=fingerprint(module)))
    return module, records


def find_simple_splitting(simple, module):
    inclusions=simple.hom_basis_to(module)
    projections=module.hom_basis_to(simple)
    assert inclusions is not None and projections is not None
    # Preselect a nonzero scalar pairing using ordinary finite-field arithmetic.
    # QPA then checks the actual module-map composition and normalization.
    for section in inclusions:
        row=integers(section.vertex_matrices)[0][0]
        for retraction in projections:
            column=[v[0] for v in integers(retraction.vertex_matrices)[0]]
            scalar=sum(x*y for x,y in zip(row,column))%5
            if scalar:
                retraction=retraction.scale(qpa.Field.prime(5).element(pow(scalar,-1,5)))
                assert section.compose(retraction)==simple.identity()
                return dict(section=integers(section.vertex_matrices),
                            retraction=integers(retraction.vertex_matrices))
    raise AssertionError('The required simple splitting is absent')


def run(certificate=None):
    rows=[]
    if certificate is not None:
        assert certificate['field']=='GF(5)' and len(certificate['cases'])==len(CASES)
    for index,parameters in enumerate(CASES):
        A=context(**parameters)
        S=A.simple_modules()[0]
        assert S.projective_dimension(0) is None
        entry=dict(parameters=parameters,dimension=int(A.dimension()),splittings={})
        for label,initial in [('S0',S),('I1',A.indecomposable_injectives()[1])]:
            kernel, steps=third_kernel(initial)
            if certificate is None:
                maps=find_simple_splitting(S,kernel)
            else:
                saved=certificate['cases'][index]
                assert saved['parameters']==json.loads(json.dumps(parameters))
                assert saved['dimension']==67
                row=saved['splittings'][label]
                assert row['steps']==steps
                maps=row['maps']
                section=S.homomorphism_to(kernel,maps['section'])
                retraction=kernel.homomorphism_to(S,maps['retraction'])
                assert section.compose(retraction)==S.identity()
            entry['splittings'][label]=dict(steps=steps,maps=maps)
        rows.append(entry)
    return dict(schema='gsc-67-recurring-simple-v1',field='GF(5)',
                backend='qpa-rust',version=importlib.metadata.version('qpa-rust'),
                generated_at=datetime.now(timezone.utc).isoformat(),cases=rows)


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
        print(json.dumps(dict(status='generated',path=str(args.generate),cases=2,
                              splittings=4,version=result['version'])))
    else:
        result=run(json.loads(args.verify.read_text()))
        print(json.dumps(dict(status='verified',path=str(args.verify),cases=2,
                              splittings=4,version=result['version'])))


if __name__=='__main__':
    main()
