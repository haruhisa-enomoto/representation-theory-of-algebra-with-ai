"""Finite QPA check of the dual-number tensor candidate, before exclusion."""
from pathlib import Path
import argparse
import json
import time
import qpa


def build():
    field=qpa.Field.rational()
    paths=qpa.PathAlgebra(field,qpa.Quiver(['v'],[('v','v',a) for a in 'xyzt']))
    x,y,z,t=[paths.generator(a) for a in 'xyzt']
    two=field.element(2)
    relations=[x*x,y*y,z*z,x*y+(y*x).scale_left(two),
               y*z+(z*y).scale_left(two),z*x+(x*z).scale_left(two),t*t]
    relations.extend([v*t-t*v for v in [x,y,z]])
    source=paths.quotient(relations)
    # M=A/(x+y)A in the basis 1,y,z,yz/2, inflated with t acting by zero.
    matrices={a:[[0]*4 for _ in range(4)] for a in 'xyzt'}
    matrices['x'][0][1]=-1;matrices['x'][2][3]=4
    matrices['y'][0][1]=1;matrices['y'][2][3]=-1
    matrices['z'][0][2]=1;matrices['z'][1][3]=2
    module=source.module_from_integer_matrices([4],list(matrices.items()))
    return source,module


parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--output',type=Path,default=Path('data/gorenstein-symmetry-counterexample/liu_schulz_tensor_d2.json'))
args=parser.parse_args()

start=time.monotonic()
s,u=build()
syzygies=[u]
for _ in range(4):syzygies.append(syzygies[-1].first_syzygy())
l=syzygies[2]
mods=[s.indecomposable_projectives()[0],u,l]
cartan=[[len(source.hom_basis_to(target) or []) for source in mods] for target in mods]
row={'field':'Q','parameter_q':2,'source_dimension':int(s.dimension()),
     'syzygy_dimensions':[m.dimension for m in syzygies],
     'EndU_dimension':len(u.hom_basis_to(u) or []),
     'Ext1UU':u.ext1(u).dimension,'Ext2UU':syzygies[1].ext1(u).dimension,
     'Cartan_rows_targets':cartan,'End_dimension':sum(map(sum,cartan)),
     'elapsed_seconds':time.monotonic()-start}
print(json.dumps(row),flush=True)
assert row['source_dimension']==16
assert row['syzygy_dimensions']==[4,12,20,28,36]
assert row['EndU_dimension']==3
assert row['Ext1UU']==row['Ext2UU']==4
assert cartan==[[16,4,20],[4,3,7],[20,7,27]]
args.output.parent.mkdir(parents=True,exist_ok=True)
args.output.write_text(json.dumps(row,indent=2)+'\n')
