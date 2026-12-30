"""New scalar-ideal generator invariant of U31; all algebra uses native QPA."""
from pathlib import Path
import argparse
import hashlib
import importlib.metadata
import json
import time
import qpa

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--input',type=Path,default=Path('data/commutative-auslander-reiten/quartic-seed-width.json'))
parser.add_argument('--verify',type=Path,help='Source-independent replay of this invariant certificate.')
parser.add_argument('--output',type=Path,required=True)
args=parser.parse_args()
start=time.monotonic()
def report(stage,**values):
    print(json.dumps(dict(stage=stage,seconds=round(time.monotonic()-start,3),**values)),flush=True)
input_path=args.verify if args.verify else args.input
payload=json.loads(input_path.read_text())
expected=payload if args.verify else None
if expected is not None:
    assert expected['schema']=='commutative-arc-u31-scalar-ideal-v1'
inp=payload['input']
supports=inp['quadratic_supports']
columns=inp['module_supports']
assert len(supports)==91 and set(columns)=={'a1','a2','a3','b1','b2','b3'}
k=qpa.Field.prime(2)
names=[f'x{i}' for i in range(1,15)]
P=qpa.PathAlgebra(k,qpa.Quiver(['v'],[('v','v',n) for n in names]))
x=[P.generator(n) for n in names]
relations=[x[j]*x[i]-x[i]*x[j] for i in range(13) for j in range(i+1,14)]
for (i,j),support in zip([(i,j) for i in range(1,14) for j in range(i,14)],supports,strict=True):
    ell=P.zero()
    for a in support: ell=ell+x[a-1]
    relations.append(x[i]*x[j]+x[0]*ell)
A=P.quotient(relations)
regular=A.indecomposable_projectives()[0]
free=qpa.MatrixModule.direct_sum([regular,regular])
g=regular.minimal_generating_set()[0]
gens=[inc.image(g) for inc in free.direct_sum_inclusions()]
def lin(indices):
    a=A.zero()
    for i in indices: a=a+A.generator(f'x{i}')
    return a
relvec=[gens[0].act_by(lin(columns[f'a{i}']))+gens[1].act_by(lin(columns[f'b{i}'])) for i in range(1,4)]
U=free.subrepresentation_inclusion(relvec).cokernel()
report('input_constructed',algebra_dimension=A.dimension(),module_dimension=U.dimension)

quot=U.stable_endomorphism_quotient()
ordinary=quot.source
stable=quot.range
report('stable_end_constructed',ordinary_dimension=ordinary.dimension,stable_dimension=stable.dimension)
rad=ordinary.radical_basis_matrices
basis=ordinary.basis_matrices
report('radical_constructed',radical_dimension=len(rad),residue_dimension=ordinary.dimension-len(rad))
assert ordinary.dimension-len(rad)==1, 'Dimension difference computes generators over the prime residue field only.'

scalar_matrices=[[[c for c in z.act_by(A.generator(n)).basis_coefficients] for z in U.basis_elements()] for n in names]
scalar_coords=[quot.image(matrix).coordinates for matrix in scalar_matrices]
Irows=[quot.image(ordinary.multiply(matrix,b)).coordinates for matrix in scalar_matrices for b in basis]
JIrows=[quot.image(ordinary.multiply(matrix,b)).coordinates for matrix in scalar_matrices for b in rad]

# A vector-space rank is computed as a native QPA image dimension.
V=qpa.PathAlgebra(k,qpa.Quiver(['k'],[]))
target=V.module_from_matrices([stable.dimension],[])
def span_rank(rows):
    if not rows: return 0
    source=V.module_from_matrices([len(rows)],[])
    return source.homomorphism_to(target,[rows]).image_module().dimension
idim=span_rank(Irows)
jidim=span_rank(JIrows)
scalar_rank=span_rank(scalar_coords)
q=idim-jidim
report('scalar_ideal',dimension_I=idim,dimension_radical_I=jidim,minimal_generators=q)
def plain(rows):
    return [[a.representative for a in row] for row in rows]
out={
 'schema':'commutative-arc-u31-scalar-ideal-v1',
 'engine':{'name':'qpa-rust','version':importlib.metadata.version('qpa-rust')},
 'field':'GF(2)',
 'input':inp,
 'input_certificate':str(input_path),
 'input_certificate_sha256':hashlib.sha256(input_path.read_bytes()).hexdigest(),
 'conventions':'One-vertex commutative quotient; QPA right modules and row-action matrices; scalar ideal in stable End.',
 'results':{'algebra_dimension':int(A.dimension()),'module_dimension':U.dimension,
   'ordinary_end_dimension':ordinary.dimension,'stable_end_dimension':stable.dimension,
   'ordinary_end_radical_dimension':len(rad),'residue_dimension':ordinary.dimension-len(rad),
   'linear_scalar_image_rank':scalar_rank,
   'scalar_ideal_dimension':idim,'radical_times_scalar_ideal_dimension':jidim,
   'scalar_ideal_minimal_generators':q},
 'linear_data':{'scalar_coordinates':plain(scalar_coords),'ideal_spanning_rows':plain(Irows),'radical_ideal_spanning_rows':plain(JIrows)},
 'seconds':round(time.monotonic()-start,3),
}
if expected is not None:
    assert out['results']==expected['results'], (out['results'],expected['results'])
    assert out['linear_data']==expected['linear_data'], 'Native quotient-coordinate replay differs.'
    report('verified',certificate=str(args.verify))
args.output.write_text(json.dumps(out,indent=2)+'\n')
report('complete',output=str(args.output))
