"""Exact fixed-algebra ADR comparison and heredity-ideal dimensions over GF(2)."""
from pathlib import Path
from importlib.metadata import version
import argparse,json,resource,time
import qpa

def build_corner(field,singular=False):
 q=qpa.Quiver(['v1','v2','v3','v4'],[('v1','v2','a1'),('v1','v2','a2'),('v2','v1','a3'),('v2','v3','a4'),('v2','v4','a5'),('v3','v2','a6'),('v3','v4','a7'),('v4','v3','a8')])
 p=qpa.PathAlgebra(field,q)
 def w(indices):
  z=p.generator('a'+str(indices[0]))
  for i in indices[1:]:z=z*p.generator('a'+str(i))
  return z
 relations=[w(v)for v in [[1,3],[2,3],[2,4],[2,5],[4,6],[4,7],[7,8]]]
 if singular:relations +=[w(v)for v in [[3,1],[1,5,8,6],[5,8,6,3],[5,8,6,5,8,6]]]
 else:relations +=[w([3,1])+w([5,8,6])]
 return qpa.QuiverAlgebra.from_quotient_algebra(p.quotient(relations))

def dimension(A):
 return sum(map(sum,A.cartan_matrix()))

def first_ideal(A,index=0):
 C=A.cartan_matrix();d=dimension(A)
 row=sum(C[index]);col=sum(r[index]for r in C)
 if len(C)==1: quotient=None;qd=0
 else:quotient=A.quiver_algebra_of_a_mod_aea([index+1]);qd=dimension(quotient)
 return {'algebra_dimension':d,'Cartan':C,'removed_vertex_position':index+1,'primitive_corner_dimension':C[index][index],
  'right_projective_dimension':row,'left_projective_dimension':col,
  'multiplication_source_dimension':row*col,'ideal_dimension':d-qd,
  'quotient_dimension':qd,'heredity_dimension_criterion':C[index][index]==1 and row*col==d-qd},quotient

def heredity_chain(A,last=False):
 chain=[]
 while A is not None:
  item,A=first_ideal(A,len(A.cartan_matrix())-1 if last else 0)
  chain.append(item)
 return chain

def main():
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument('--output-dir',type=Path,default=Path('.research-scratch/cartan-determinant-proof/repair-heredity'))
 parser.add_argument('--certificate',type=Path)
 args=parser.parse_args()
 started=time.monotonic();limit=1536*1024*1024;resource.setrlimit(resource.RLIMIT_AS,(limit,limit))
 out=args.output_dir;out.mkdir(parents=True,exist_ok=True);f=qpa.Field.prime(2)
 p=qpa.PathAlgebra(f,qpa.Quiver(['v'],[('v','v','x'),('v','v','y')]))
 x,y=p.generator('x'),p.generator('y');R=p.quotient([x*x,y*y*y,y*x-x*y*y])
 G=qpa.QuiverAlgebra.from_quotient_algebra(R).associated_graded_algebra();A0=G.quotient_algebra.adr_algebra().algebra
 A=R.adr_algebra().algebra
 D=build_corner(f);D14=build_corner(f,True);AG=A0.associated_graded_algebra()
 product_D=D.generator('a4')*D.generator('a6')
 product_A=AG.generator('a5')*AG.generator('a3')
 assert product_D==D.zero() and product_A!=AG.zero()
 assert [m.dimension for m in D.indecomposable_projectives()]==[7,12,14,15]
 assert [m.dimension for m in A0.indecomposable_projectives()]==[15,14,12,7]
 assert D.cartan_matrix()==[list(reversed(row))for row in reversed(A0.cartan_matrix())]
 chain=heredity_chain(D)
 assert [x['ideal_dimension']for x in chain]==[28,15,4,1]
 assert all(x['heredity_dimension_criterion']for x in chain)
 source_chain=heredity_chain(A,last=True);graded_ADR_chain=heredity_chain(A0,last=True)
 for other in [source_chain,graded_ADR_chain]:
  assert [x['ideal_dimension']for x in other]==[28,15,4,1]
  assert all(x['heredity_dimension_criterion']for x in other)
 old,oldquot=first_ideal(D14)
 assert old['multiplication_source_dimension']==28 and old['ideal_dimension']==13
 assert old['quotient_dimension']==35 and not old['heredity_dimension_criterion']
 result={'field':'GF(2)','date':'2026-10-24','qpa_rust_version':version('qpa-rust'),
  'source_D14_note':'threads/cartan-determinant-proof/notes/2026-10-24-042529-a-fibonacci-syzygy-system-and-its-missing-source-image.md',
  'source_D15_note':'threads/cartan-determinant-proof/notes/2026-10-24-042812-one-projective-map-image-repairs-the-graded-corner.md',
  'D14_presentation':D14.qpa_text(),'ADR_R_presentation':A.qpa_text(),
  'grR_presentation':G.qpa_text(),'ADR_grR_presentation':A0.qpa_text(),
  'ADR_grR_Cartan':A0.cartan_matrix(),'D15_presentation':D.qpa_text(),
  'ADR_grR_radical_graded_presentation':AG.qpa_text(),
  'quadratic_comparison':{'D15_path':'a4*a6','D15_product_zero':True,'ADR_grR_path':'a5*a3','ADR_grR_radical_degree2_nonzero':True},
  'D15_heredity_chain':chain,'ADR_R_heredity_chain':source_chain,
  'ADR_grR_heredity_chain':graded_ADR_chain,'D14_first_ideal':old,
  'weighted_degenerations':{'sources':['ADR(R)','ADR(gr R)'],'target':'D15',
   'source_arrow_weights':[1,2,2,2,2,2,5,3],
   'source_to_target_arrow_indices':[8,7,6,5,4,3,2,1],
   'source_vertex_order_reversed':True,
   'dimension_equality':[dimension(A),dimension(A0),dimension(D)],
   'proof_status':'agent initial-form containment plus equal-dimension argument; exact witnesses are in the accompanying repair-heredity research note'},
  'D14_quotient_presentation':oldquot.qpa_text(),
  'status':'verified-computationally over GF(2); constructing-agent evidence, no independent proof audit',
  'scope':'Fixed D14/D15 presentations and ADR(R), ADR(gr R); no image-closure or module enumeration',
  'source_operations':['QPA AssociatedGradedAlgebra','QPA ADRAlgebraOfAlgebra','QPA QuiverAlgebraOfAmodAeA','QPA CartanMatrix'],
  'runtime_seconds':time.monotonic()-started,'peak_rss_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
 destination=args.certificate or out/'certificate-GF2.json';destination.parent.mkdir(parents=True,exist_ok=True)
 destination.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({'chain':chain,'old_first_ideal':old,'runtime_seconds':result['runtime_seconds']}),flush=True)
if __name__=='__main__':main()
