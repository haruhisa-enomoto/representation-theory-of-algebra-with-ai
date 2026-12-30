"""Check the finite corner Hom data used in the exact transfer dimension proof.

No final ARC algebra or all-degree Ext assertion is certified by this program.
"""
import argparse
from datetime import datetime
from importlib.metadata import version
import platform
import time
import json
from fractions import Fraction
from pathlib import Path
import qpa
parser=argparse.ArgumentParser(description=__doc__)
mode=parser.add_mutually_exclusive_group(required=True)
mode.add_argument('--output',type=Path)
mode.add_argument('--verify',type=Path)
args=parser.parse_args()
start=time.monotonic()
saved=json.loads(args.verify.read_text()) if args.verify else None
k=qpa.Field.rational()
def sc(x):
 x=Fraction(x); return k.element(x.numerator,x.denominator)
def make(rec):
 p=qpa.PathAlgebra(k,qpa.Quiver(rec['vertices'],[tuple(x) for x in rec['arrows']]))
 rel=[]
 for terms in rec['relations']:
  z=p.zero()
  for names,c in terms:
   w=p.generator(names[0])
   for n in names[1:]:w*=p.generator(n)
   z+=w.scale_left(sc(c))
  rel.append(z)
 return p.quotient(rel)
base=Path('data/auslander-reiten-counterexample')
rr=saved['corner'] if saved else json.loads((base/'factor-swap-core-corner.json').read_text()); ar=saved['full_basic'] if saved else json.loads((base/'factor-swap-full-basic.json').read_text())
r0=make(rr);a0=make(ar);r=r0.opposite();a=a0.opposite()
ps=r.indecomposable_projectives();x=r.simple_modules()[3];inc=ps[3].socle_inclusion();q=inc.cokernel()
print('R',r.dimension(),'P',[p.dimension_vector for p in ps], 'Q',q.dimension_vector,flush=True)
matching=[next(n for n,im in enumerate(ar['arrow_images']) if im==im0) for im0 in rr['arrow_images']]
images={name+'_op':a0.generator(f'a{n}').opposite() for (_,_,name),n in zip(rr['arrows'],matching,strict=True)}
pq=a.indecomposable_projectives()[4];acts=[]
for s,t,name in r.quiver.arrows:
 i,j=r.quiver.vertices.index(s),r.quiver.vertices.index(t)
 vs=[v for v in pq.basis_elements() if v.support_vertices==[i+1]]
 acts.append((name,[v.act_by_quotient_element(images[name]).external_representation[j] for v in vs]))
j=qpa.QuiverAlgebra.from_quotient_algebra(r).right_module_over_path_algebra_with_dimensions(pq.dimension_vector[:4],acts)
print('J',j.dimension_vector,'soc',j.socle().dimension_vector,flush=True)
checks={
 'core_dimension':int(r.dimension()),
 'cartan':[p.dimension_vector for p in ps],
 'Q_vector':q.dimension_vector,
 'J_left_vector':j.dimension_vector,
 'J_left_socle':j.socle().dimension_vector,
 'Hom_Q_projectives':[len(q.hom_basis_to(p)) for p in ps],
 'Hom_Q_J':len(q.hom_basis_to(j)),
 'Hom_X_J':len(x.hom_basis_to(j)),
 'Ext1_Q_J':q.ext1(j).dimension,
}
assert checks['core_dimension']==190
assert checks['Q_vector']==[6,2,8,5]
assert checks['J_left_vector']==[2,6,8,2]
assert checks['J_left_socle']==[0,0,1,0]
assert checks['Hom_Q_projectives']==[6,2,8,5]
assert checks['Hom_Q_J']==2 and checks['Hom_X_J']==0 and checks['Ext1_Q_J']==0
print('Native Hom checks',checks,flush=True)
aij=[[2,2,2,0],[2,2,2,2],[14,10,24,12],[20,28,32,8]]
bj=[14,10,16,6]
cartan=checks['cartan']
corner=[[sum(cartan[i][l]*aij[l][col] for l in range(4))+checks['J_left_vector'][i]*bj[col] for col in range(4)] for i in range(4)]
assert corner==[[436,412,672,276],[412,340,608,284],[672,608,1024,432],[276,284,432,160]]
hqf=[sum(checks['Hom_Q_projectives'][i]*aij[i][col] for i in range(4))+checks['Hom_Q_J']*bj[col] for col in range(4)]
assert hqf==[256,256,400,152]
checks['quotient_corner_from_recorded_decomposition']=corner
checks['Hom_Q_F_columns']=hqf
# These are arithmetic consequences of the proof, NOT direct computations
# of the final algebra or witness matrices.
arc=2*checks['core_dimension']+sum(map(sum,corner))
zdim=110
endz=1+13-1  # scalar endomorphisms plus kernel of rank-one p-socle action
regular_hom=sum(hqf)+1+sum(checks['Hom_Q_projectives'])
mdim=zdim+regular_hom
endm=endz+(endz-1+1)  # complete self-Ext dimensions at 0 and -1
hdim=arc+zdim+regular_hom+endz
gamma=2*arc+2*mdim+endm
consequences={
 'arc_algebra':arc,'arc_module':zdim,'End_arc_module':endz,
 'Hom_arc_module_regular':regular_hom,'wtc_algebra':hdim,
 'wtc_right_module':arc+zdim,'snc_gnc_module':1,
 'symmetric_algebra':2*arc,'symmetric_module':mdim,
 'End_symmetric_module':endm,'tachikawa_I_algebra':gamma,
 'tachikawa_I_dual_regular_module':gamma,
 'tau_tilting_algebra':hdim+4,'tau_tilting_module':hdim+3,
 'IG_wtc_symmetric_module':2*arc+mdim,
 'idempotent_context_algebra':4*arc+2*mdim+endz,
 'idempotent_context_quotient':1,
}
assert (arc,regular_hom,hdim,mdim,endm,gamma)==(7708,1086,8917,1196,26,17834)
print('Proof-dependent exact dimensions',consequences,flush=True)
if saved:
 assert checks==saved['finite_checks']
 assert consequences==saved['proof_dependent_dimensions']
 print('PASS saved finite checks and proof-dependent arithmetic',flush=True)
else:
 payload={'date':datetime.now().astimezone().isoformat(),'agent':'/root',
 'backend':'Python QPA','qpa_version':version('qpa-rust'),'python_version':platform.python_version(),
 'field':'Q','conventions':'Mathematical left modules encoded as right modules over opposite algebras.',
 'scope':'Core projectives, socle quotient, deleted left module and small Hom/Ext1 spaces; other values depend on the separately recorded proof.',
 'final_algebras_materialized':False,'corner':rr,'full_basic':ar,
 'finite_checks':checks,'proof_dependent_dimensions':consequences,
 'elapsed_seconds':time.monotonic()-start}
 args.output.parent.mkdir(parents=True,exist_ok=True)
 args.output.write_text(json.dumps(payload,indent=2)+'\n')
 print('Saved',args.output,flush=True)
