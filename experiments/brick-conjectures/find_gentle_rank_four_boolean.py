"""Find Boolean decompositions for the fixed 268-case finite gentle catalog.

The separate verifier checks every emitted witness without Z3.
"""
import json,time,itertools
from pathlib import Path
import z3
from lib.finite_wide_lattice import wide_lattice_from_torsion
base=Path('data/brick-conjectures')
old=json.load(open('data/g-fan-classification/rank-four-finite-gentle-gf5.json'))['cases'];cases=json.load(open('data/brick-conjectures/gentle-rank-four-completion.json'))['cases'];results=[]

def decompose(wide,skeleton):
 left=[i for i,x in enumerate(wide) if x['rank']==1 and i not in skeleton];right=[i for i,x in enumerate(wide) if x['rank']==3 and i not in skeleton];middle=[i for i,x in enumerate(wide) if x['rank']==2 and i not in skeleton]
 assert len(left)==len(right)
 le=lambda i,j:wide[i]['mask']&wide[j]['mask']==wide[i]['mask']
 sol=z3.Solver();edges={};inc_left={i:[] for i in left};inc_right={i:[] for i in right};inc_mid={i:[] for i in middle};choices={}
 for i in left:
  for j in right:
   interval=[m for m in middle if le(i,m) and le(m,j)]
   if len(interval)<2:continue
   e=z3.Bool(f'e{i}_{j}');edges[i,j]=e;inc_left[i].append(e);inc_right[j].append(e)
   local=[]
   for m in interval:
    q=z3.Bool(f'q{i}_{j}_{m}');choices[i,j,m]=q;local.append(q);inc_mid[m].append(q)
   sol.add(z3.Sum([z3.If(q,1,0) for q in local])==2*z3.If(e,1,0))
 for ls in list(inc_left.values())+list(inc_right.values()):
  if not ls:return None
  sol.add(z3.PbEq([(q,1) for q in ls],1))
 for ls in inc_mid.values():
  if ls:sol.add(z3.PbLe([(q,1) for q in ls],1))
 if sol.check()!=z3.sat:return None
 model=sol.model();blocks=[list(skeleton)];used=set(skeleton)
 for (i,j),e in edges.items():
  if z3.is_true(model.eval(e)):
   ms=[m for m in middle if (i,j,m) in choices and z3.is_true(model.eval(choices[i,j,m]))];assert len(ms)==2
   block=[i,*ms,j];blocks.append(block);used.update(block)
 blocks.extend([[m] for m in middle if m not in used]);assert sorted(sum(blocks,[]))==list(range(len(wide)))
 return blocks

for c,orig in zip(cases,old):
 t=time.monotonic();wide=wide_lattice_from_torsion(c['hom'],c['torsion_classes'],c['covers']);by_mask={x['mask']:i for i,x in enumerate(wide)};atoms=[i for i,x in enumerate(wide) if x['rank']==1];cache={}
 def join(ids):
  mask=0
  for i in ids:mask|=wide[i]['mask']
  if mask not in cache:
   found=[x['mask'] for x in wide if x['mask']&mask==mask];result=found[0]
   for x in found[1:]:result&=x
   cache[mask]=by_mask[result]
  return cache[mask]
 def boolean_block(a):
  nodes=[join([a[i] for i in range(4) if mask>>i&1]) for mask in range(16)]
  return nodes if all(wide[x]['rank']==mask.bit_count() for mask,x in enumerate(nodes)) and len(set(nodes))==16 else None
 simples=[i for i in atoms if sum(orig['modules'][wide[i]['simples'][0]]['dimension_vector'])==1];assert len(simples)==4
 block=boolean_block(simples);assert block
 decomposition=decompose(wide,block);tested=1
 if decomposition is None:
  for a in itertools.combinations(atoms,4):
   if set(a)==set(simples):continue
   block=boolean_block(a)
   if block is None:continue
   tested+=1;decomposition=decompose(wide,block)
   if decomposition is not None:break
 row={'index':c['index'],'wide_count':len(wide),'boolean_blocks_tested':tested,'decomposition':decomposition,'seconds':time.monotonic()-t};results.append(row);(base/'gentle-rank-four-boolean.certificate.json').write_text(json.dumps({'z3':z3.get_version_string(),'cases':results},indent=2)+'\n');print(c['index'],len(wide),tested,'PASS' if decomposition else 'FAIL',round(row['seconds'],2),flush=True)
 if decomposition is None:break
