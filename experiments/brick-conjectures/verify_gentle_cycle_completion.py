"""Check the finite inputs to completion across two zero nodes.

Uses saved QPA Hom tables and modules, with no new algebra calculations.
The general proof is recorded separately; these checks retain their F5 scope.
"""
from datetime import datetime, timezone
from pathlib import Path
import platform
import json,itertools
from lib.finite_semibrick_completion import finite_completion_from_hom
rows=json.load(open('data/brick-conjectures/gentle-rank-four-completion.json'))['cases'];mods=json.load(open('data/g-fan-classification/rank-four-finite-gentle-gf5.json'))['cases'];nchecks=0;cut_records=[]
for row,m in zip(rows,mods):
 a=set(map(tuple,row['arrows']));rels=set(map(tuple,row['relations']));dims=[x['dimension_vector'] for x in m['modules']];N=len(dims)
 for shared in itertools.combinations(range(4),2):
  S=set(shared)
  if any(i in S and j in S for i,j in a):continue
  rest=sorted(set(range(4))-S); B=S|{rest[0]};C=S|{rest[1]}
  if any(not ({i,j}<=B or {i,j}<=C) for i,j in a):continue
  okay=True
  for v in shared:
   ins=[i for i,j in a if j==v];outs=[j for i,j in a if i==v]
   if len(ins)!=1 or len(outs)!=1 or (ins[0],v,outs[0]) not in rels or (ins[0] in B)==(outs[0] in B):okay=False
  if not okay:continue
  simples=[next(i for i,d in enumerate(dims) if d==[int(j==v) for j in range(4)]) for v in shared]
  symbols={s for s in simples}|{s+N for s in simples};sides=[]
  for V in (B,C):
   ids=[i for i,d in enumerate(dims) if all(not d[j] for j in range(4) if j not in V)]
   H=[[row['hom'][i][j] for j in ids] for i in ids]
   computed=finite_completion_from_hom(H,[i for i,j in enumerate(ids) if j in row['bricks']],len(V))
   mapped=[]
   for t,F in zip(computed['torsion_classes'],computed['facets']):
    phase=tuple(bool(t>>ids.index(s)&1) for s in simples)
    T=sum(1<<j for i,j in enumerate(ids) if t>>i&1)
    facet={ids[i%len(ids)]+(N if i>=len(ids) else 0) for i in F}
    mapped.append((phase,T,facet))
   sides.append(mapped)
  predicted=set();ts=set()
  for p,t,f in sides[0]:
   for q,u,g in sides[1]:
    if p!=q:continue
    facet=((f|g)-symbols)|(f&g&symbols)
    assert len(facet)==4
    predicted.add(tuple(sorted(facet)));ts.add(t|u)
  assert predicted=={tuple(f) for f in row['facets']},row['index']
  assert ts==set(row['torsion_classes']),row['index']
  nchecks+=1;cut_records.append({'case':row['index'],'shared':list(shared),'left':sorted(B),'right':sorted(C)})
print('cutchecks',nchecks)
count=0
for row,m in zip(rows,mods):
 if not row['pairwise_completion']:continue
 a=set(map(tuple,row['arrows']));dims=[x['dimension_vector'] for x in m['modules']];N=len(dims)
 nodes=[v for v in range(4) if not any(i==v for i,j in a) or not any(j==v for i,j in a)]
 for shared in itertools.combinations(nodes,2):
  if any(i in shared and j in shared for i,j in a):continue
  simples=[next(i for i,d in enumerate(dims) if d==[int(j==v) for j in range(4)]) for v in shared]
  domains={}
  for t,F in zip(row['torsion_classes'],row['facets']):
   phase=tuple(int(t>>s&1) for s in simples)
   for mask in range(1<<len(F)):
    face=tuple(F[j] for j in range(len(F)) if mask>>j&1)
    domains.setdefault(face,set()).add(phase)
  for face,D in domains.items():
   product=set(itertools.product(*[{d[i] for d in D} for i in range(2)]))
   assert D==product,(row['index'],shared,face,D)
   for coordinate in range(2):
    marg={d[coordinate] for d in D};inter={0,1}
    for x in face:inter&={d[coordinate] for d in domains[x,]}
    assert marg==inter,(row['index'],shared,face)
   count+=1
print('boundaryfacechecks',count)

deletions=0
for row,m in zip(rows,mods):
 dims=[x['dimension_vector'] for x in m['modules']]
 facet_at=dict(zip(row['torsion_classes'],map(set,row['facets'])))
 for v in range(4):
  if any(a==v for a,b in row['arrows']):continue
  simple=next(i for i,d in enumerate(dims) if d==[int(j==v) for j in range(4)])
  away=sum(1<<i for i,d in enumerate(dims) if not d[v])
  for t,facet in facet_at.items():
   if not t>>simple&1:continue
   assert facet-{simple}<=facet_at[t&away]
   deletions+=1
criterion=[]
for row in rows:
 arrows=set(map(tuple,row['arrows']));relations=set(map(tuple,row['relations']))
 if any(a!=b and (b,a) in arrows for a,b in arrows):continue
 neighbours=[set() for _ in range(4)]
 for a,b in arrows:
  if a!=b:neighbours[a].add(b);neighbours[b].add(a)
 okay=max(map(len,neighbours))<=2
 if row['block_sizes']==[4]:
  for v in range(4):
   if (v,v) not in arrows or len(neighbours[v])!=2:continue
   for u in neighbours[v]:
    if len(neighbours[u])!=2:continue
    incoming=[a for a,b in arrows if b==u];outgoing=[b for a,b in arrows if a==u]
    if (u,u) in arrows or len(incoming)!=1 or len(outgoing)!=1 or (incoming[0],u,outgoing[0]) not in relations:okay=False
 assert okay==row['pairwise_completion'],row['index']
 criterion.append({'case':row['index'],'arrows':row['arrows'],'relations':row['relations'],
                   'pairwise_completion':okay,'cycle':all(len(x)==2 for x in neighbours)})
source=json.load(open('data/brick-conjectures/gentle-rank-four-completion.json'))
assert source['status']=='complete' and [r['index'] for r in rows]==list(range(268))
result={'date':datetime.now(timezone.utc).isoformat(),'agent':'/root',
 'status':'verified-computationally','field':source['field'],'side':source['side'],
 'python':platform.python_version(),'source_engine':source['engine'],
 'source_engine_version':source['engine_version'],
 'source':'data/brick-conjectures/gentle-rank-four-completion.json',
 'module_source':'data/g-fan-classification/rank-four-finite-gentle-gf5.json',
 'two_node_cuts':cut_records,'boundary_face_checks':count,
 'exact_intersection_deletions':deletions,'criterion_cases':criterion}
Path('data/brick-conjectures/gentle-cycle-completion.verification.json').write_text(json.dumps(result,indent=2)+'\n')
print('exact intersection deletions',deletions)
print('no-two-cycle criterion cases',len(criterion),'passes',sum(r['pairwise_completion'] for r in criterion))
