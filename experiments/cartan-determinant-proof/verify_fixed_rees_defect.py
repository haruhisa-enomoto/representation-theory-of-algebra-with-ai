"""Check fixed corner weights and the fiber module of the first Rees defect.

Rees conclusions use the common-lift argument in the accompanying research note. No polynomial
module engine is implemented; QPA supplies path bases and module operations.
"""
from pathlib import Path
from importlib.metadata import version
import argparse,json,resource,time
import qpa

ARROWS=[('v1','v2','a1'),('v1','v2','a2'),('v2','v1','a3'),('v2','v3','a4'),('v2','v4','a5'),('v3','v2','a6'),('v3','v4','a7'),('v4','v3','a8')]
WEIGHTS14=[2,4,2,2,2,2,2,1]
WEIGHTS15=[3,5,2,2,2,2,2,1]

def build(field,singular):
 p=qpa.PathAlgebra(field,qpa.Quiver(['v1','v2','v3','v4'],ARROWS))
 def w(indices):
  x=p.generator('a'+str(indices[0]))
  for i in indices[1:]:x=x*p.generator('a'+str(i))
  return x
 relations=[w(x)for x in [[1,3],[2,3],[2,4],[2,5],[4,6],[4,7],[7,8]]]
 if singular:relations +=[w(x)for x in [[3,1],[1,5,8,6],[5,8,6,3],[5,8,6,5,8,6]]]
 else:relations.append(w([3,1])+w([5,8,6]))
 return qpa.QuiverAlgebra.from_quotient_algebra(p.quotient(relations))

def graded_blocks(D,weights):
 basis=D.basis_of_projectives()
 blocks=[[{}for _ in range(4)]for _ in range(4)]
 for i,row in enumerate(basis):
  for j,elements in enumerate(row):
   for element in elements:
    degrees=set()
    for path,scalar in element.terms:
     if scalar.representative==0:continue
     degree=0 if path.is_vertex else sum(weights[int(a.name[1:])-1]for a in path.walk)
     degrees.add(degree)
    assert len(degrees)==1
    degree=next(iter(degrees));blocks[i][j][degree]=blocks[i][j].get(degree,0)+1
 return blocks

def module_ideal(D,arrow):
 e=D.element_as_indec_projective(D.generator(arrow))
 return e.module.subrepresentation([e])

def ints(matrices):
 return [[ [int(c.representative)for c in row]for row in matrix]for matrix in matrices]

def main():
 ap=argparse.ArgumentParser(description=__doc__)
 ap.add_argument('--output-dir',type=Path,default=Path('.research-scratch/cartan-determinant-proof/fixed-rees-defect'))
 ap.add_argument('--certificate',type=Path);args=ap.parse_args();start=time.monotonic()
 limit=1536*1024*1024;resource.setrlimit(resource.RLIMIT_AS,(limit,limit))
 out=args.output_dir;out.mkdir(parents=True,exist_ok=True);f=qpa.Field.prime(2)
 old,new=build(f,True),build(f,False)
 blocks14,blocks15=graded_blocks(old,WEIGHTS14),graded_blocks(new,WEIGHTS15)
 assert sum(sum(sum(block.values())for block in row)for row in blocks14)==48
 assert sum(sum(sum(block.values())for block in row)for row in blocks15)==48
 assert old.cartan_matrix()==new.cartan_matrix()
 assert blocks14[0][1]=={2:1,4:1} and blocks15[0][1]=={3:1,5:1}
 for i,(source,target,_)in enumerate(ARROWS[2:],start=2):
  s,t=int(source[1:])-1,int(target[1:])-1
  assert min(blocks14[s][t])==min(blocks15[s][t])==WEIGHTS14[i]==WEIGHTS15[i]
  assert blocks14[s][t][WEIGHTS14[i]]==blocks15[s][t][WEIGHTS15[i]]==1
 S=new.simple_modules();P=new.indecomposable_projectives();cover=S[0].projective_cover();K=cover.kernel()
 U,V=module_ideal(new,'a1'),module_ideal(new,'a2')
 sumUV=qpa.MatrixModule.direct_sum([U,V]);iso=K.isomorphism_to(sumUV)
 assert iso is not None and iso.is_isomorphism and V.isomorphic_to(S[1])
 assert K.dimension_vector==[0,2,2,2] and U.dimension_vector==[0,1,2,2]
 assert U.projective_dimension(4)==1 and S[1].projective_dimension(4)==3
 Kcover=K.projective_cover();assert Kcover.source.isomorphic_to(qpa.MatrixModule.direct_sum([P[1],P[1]]))
 assert cover.kernel_inclusion().short_exact_sequence_with(cover).is_short_exact_sequence
 degrees={}
 for j,block in enumerate(blocks15[0]):
  for degree,count in block.items():
   if degree:degrees[degree]=degrees.get(degree,0)+count
 assert degrees=={3:1,5:3,6:1,8:1}
 result={'field':'GF(2)','date':'2026-10-24','qpa_rust_version':version('qpa-rust'),
  'old_corner_note':'threads/cartan-determinant-proof/notes/2026-10-24-042529-a-fibonacci-syzygy-system-and-its-missing-source-image.md',
  'new_corner_note':'threads/cartan-determinant-proof/notes/2026-10-24-042812-one-projective-map-image-repairs-the-graded-corner.md',
  'arrows':ARROWS,'weights14':WEIGHTS14,'weights15':WEIGHTS15,
  'graded_projective_row_blocks14':blocks14,'graded_projective_row_blocks15':blocks15,
  'defect_simple_label':'S3','defect_t_exponent':1,'defect_k_dimension':6,
  'defect_dimension_vector_presentation_order':K.dimension_vector,
  'defect_dimension_vector_original_order':list(reversed(K.dimension_vector)),
  'defect_graded_dimensions':degrees,'defect_module_arrow_matrices':ints(K.arrow_matrices),
  'defect_decomposition':['a1 D15 (dimension5, pd1)','S2 (dimension1, pd3)'],
  'defect_isomorphism_matrices':ints(iso.vertex_matrices),
  'new_first_syzygy_projective_cover_multiplicity_presentation_order':Kcover.source.top().dimension_vector,
  'Rees_conclusion_status':'proved/agent from nested categorical filtrations and checked common-lift conditions; the Rees module itself is not computed by QPA',
  'fiber_status':'verified-computationally over GF(2), no independent audit',
  'runtime_seconds':time.monotonic()-start,'peak_rss_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
 dest=args.certificate or out/'certificate-GF2.json';dest.parent.mkdir(parents=True,exist_ok=True)
 dest.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({'defect_simple':'S3','length':6,'Hilbert':degrees,'runtime_seconds':result['runtime_seconds']}),flush=True)
if __name__=='__main__':main()
