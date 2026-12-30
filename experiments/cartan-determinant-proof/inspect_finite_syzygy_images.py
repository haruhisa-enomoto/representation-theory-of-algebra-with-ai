"""Inspect omitted images of radical endomorphisms in the fixed GF(2) witness."""
import argparse
import json
from pathlib import Path
import qpa
parser=argparse.ArgumentParser()
parser.add_argument('--output-dir',type=Path,default=Path('data/cartan-determinant-proof/finite-syzygy-graded-corner'))
args=parser.parse_args()
args.output_dir.mkdir(parents=True,exist_ok=True)
f=qpa.Field.prime(2);q=qpa.Quiver(['v'],[('v','v','x'),('v','v','y')]);p=qpa.PathAlgebra(f,q);x=p.generator('x');y=p.generator('y');A=p.quotient([x*x,y*y*y,y*x-x*y*y]).adr_algebra().algebra
P=A.indecomposable_projectives();S=A.simple_modules();K=[s.first_syzygy() for s in S]
mods=[*P,S[0],S[1],K[1],S[2],K[2],S[3],K[3]];M=qpa.MatrixModule.direct_sum(mods)
result=[]
for i in [2,3]:
 E=K[i].endomorphism_algebra()
 for j,mat in enumerate(E.radical_basis_matrices):
  h=K[i].endomorphism_from_matrix(mat);image=h.image_module()
  pieces=image.decompose()
  result.append({'module':f'K{i}','radical_basis_index':j,'image_dimension_vector':image.dimension_vector,'image_summands':[a.dimension_vector for a in pieces],'image_in_add_M':image.is_in_additive_closure_of(M),'map_vertex_matrices':[[[int(x.representative) for x in row]for row in matrix] for matrix in h.vertex_matrices]})
print(json.dumps(result,indent=2))
(args.output_dir/'image-obstruction.json').write_text(json.dumps(result,indent=2)+'\n')
