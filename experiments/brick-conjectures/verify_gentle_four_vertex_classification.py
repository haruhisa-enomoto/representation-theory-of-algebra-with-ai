"""Verify finite inputs to the all-rank gentle completion classification.

Reuses the complete saved QPA module and Hom data. No new algebra computations.
"""
from datetime import datetime, timezone
import platform
import json
from pathlib import Path
from lib.finite_semibrick_completion import finite_completion_from_hom
source=json.load(open('data/brick-conjectures/gentle-rank-four-completion.json'))
R=source['cases']
assert source['status']=='complete' and [r['index'] for r in R]==list(range(268))
M=json.load(open('data/g-fan-classification/rank-four-finite-gentle-gf5.json'))['cases']
records=[]
for row,m in zip(R,M):
 assert row['index']==m['index']
 arrows=set(map(tuple,row['arrows']));relations=set(map(tuple,row['relations']));N=len(m['modules'])
 for v in range(4):
  if (v,v) in arrows:continue
  incoming={f'a{a}{b}' for a,b in arrows if b==v};outgoing={f'a{a}{b}' for a,b in arrows if a==v}
  if not incoming or not outgoing:continue
  if any((a,v,b) not in relations for a,w in arrows for z,b in arrows if w==z==v):continue
  simple=next(i for i,x in enumerate(m['modules']) if x['dimension_vector']==[int(j==v) for j in range(4)])
  pieces=[];predicted=set();brick_union=set()
  for kill,present in ((incoming,True),(outgoing,False)):
   ids=[i for i,x in enumerate(m['modules']) if all(not any(y for line in matrix for y in line) for arrow,matrix in x['arrow_matrices'] if arrow in kill)]
   H=[[row['hom'][i][j] for j in ids] for i in ids]
   bricks=[i for i,j in enumerate(ids) if j in row['bricks']]
   brick_union.update(ids[i] for i in bricks)
   result=finite_completion_from_hom(H,bricks,4)
   facet_at={t:tuple(sorted(ids[i%len(ids)]+(N if i>=len(ids) else 0) for i in f)) for t,f in zip(result['torsion_classes'],result['facets'])}
   for t,f in zip(row['torsion_classes'],row['facets']):
    if bool(t>>simple&1)==present:
     restricted=sum(1<<i for i,j in enumerate(ids) if t>>j&1)
     assert tuple(f)==facet_at[restricted],(row['index'],v,'facet at torsion class')
   selected=[]
   for t,f in zip(result['torsion_classes'],result['facets']):
    if bool(t>>ids.index(simple)&1)!=present:continue
    selected.append(tuple(sorted(ids[i%len(ids)]+(N if i>=len(ids) else 0) for i in f)))
   predicted.update(selected);pieces.append({'kill':sorted(kill),'pairwise_completion':result['failure'] is None,'facets':len(selected)})
  assert brick_union==set(row['bricks']),(row['index'],v,'bricks')
  assert predicted=={tuple(f) for f in row['facets']},(row['index'],v,'facets',predicted^{tuple(f) for f in row['facets']})
  assert row['pairwise_completion']==all(x['pairwise_completion'] for x in pieces),(row['index'],v,'completion')
  records.append({'case':row['index'],'vertex':v,'pieces':pieces})
internal=[];endpoint=[]
for row in R:
 if row['block_sizes']!=[4]:continue
 a=set(map(tuple,row['arrows']));rels=set(map(tuple,row['relations']));neighbours=[set() for _ in range(4)]
 for u,v in a:
  if u!=v:neighbours[u].add(v);neighbours[v].add(u)
 if max(map(len,neighbours))>2:continue
 def zero(v):
  ins=[u for u,w in a if w==v];outs=[w for u,w in a if u==v]
  return (v,v) not in a and bool(ins) and bool(outs) and all((u,v,w) in rels for u in ins for w in outs)
 for u,v in sorted(a):
  if u>=v or (v,u) not in a:continue
  if len(neighbours[u])==len(neighbours[v])==2:
   assert not row['pairwise_completion']
   internal.append({'case':row['index'],'edge':[u,v]})
  for p,q in ((u,v),(v,u)):
   if len(neighbours[p])!=1 or zero(p):continue
   r=next(iter(neighbours[q]-{p}))
   if row['pairwise_completion']:assert zero(r),(row['index'],p,q,r)
   endpoint.append({'case':row['index'],'leaf':p,'neighbour':q,'next':r,
                    'next_is_zero_node':zero(r),'pairwise_completion':row['pairwise_completion']})
forbidden=[]
for row in R:
 if row['pairwise_completion']:continue
 assert row['block_sizes']==[4]
 forbidden.append({k:row[k] for k in ('index','arrows','relations')})
assert len(forbidden)==129
result={'date':datetime.now(timezone.utc).isoformat(),'agent':'/root',
 'status':'verified-computationally','field':source['field'],'side':source['side'],
 'python':platform.python_version(),'source_engine':source['engine'],
 'source_engine_version':source['engine_version'],
 'source':'data/brick-conjectures/gentle-rank-four-completion.json',
 'module_source':'data/g-fan-classification/rank-four-finite-gentle-gf5.json',
 'zero_node_checks':records,'internal_doubled_edges':internal,
 'non_node_endpoint_doubled_edges':endpoint,'forbidden_four_vertex_presentations':forbidden}
Path('data/brick-conjectures/gentle-four-vertex-classification.verification.json').write_text(json.dumps(result,indent=2)+'\n')
print('zero-node checks',len(records))
print('internal doubled edges',len(internal),'in cases',len({r['case'] for r in internal}))
print('non-node endpoint cases',len(endpoint),'passing',sum(r['pairwise_completion'] for r in endpoint))
print('forbidden presentations',len(forbidden))
