"""Assemble the two normalized branch extensions by exact twisted derivations."""
import argparse,json,re,time,resource
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
from datetime import datetime
from importlib.metadata import version
from hashlib import sha256
import qpa
ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--output',type=Path,required=True);ap.add_argument('--kernel',type=Path,default=Path('data/auslander-reiten-counterexample/arc-equivariant-relative-kernel.json'));ap.add_argument('--branch2',type=Path,default=Path('data/auslander-reiten-counterexample/arc-branch-cocycle-h2.json'));ap.add_argument('--branch4',type=Path,default=Path('data/auslander-reiten-counterexample/arc-branch-cocycle-h4.json'));ap.add_argument('--normalization',type=Path,default=Path('data/auslander-reiten-counterexample/arc-branch-normalization.json'));args=ap.parse_args()
resource.setrlimit(resource.RLIMIT_AS,(8*1024**3,8*1024**3));resource.setrlimit(resource.RLIMIT_CORE,(0,0))
start=time.monotonic()
def log(*a):print(round(time.monotonic()-start,2),*a,flush=True)
f=qpa.Field.rational();zero=f.element(0)
def sc(x):
 x=Fraction(x);return f.element(x.numerator,x.denominator)
def sval(x):return x.numerator if x.denominator=='1' else x.numerator+'/'+x.denominator
root=Path('data/auslander-reiten-counterexample')
vp=args.kernel;v=json.loads(vp.read_text());core=json.loads((root/'tensor-first-core.json').read_text());normal=json.loads(args.normalization.read_text())
for path in [args.kernel,args.branch2,args.branch4]:
 assert any(rec['sha256']==sha256(path.read_bytes()).hexdigest() for rec in normal['source_inputs'])
pa=qpa.PathAlgebra(f,qpa.Quiver(core['vertices'],[tuple(a) for a in core['arrows']]))
rels=[]
for expression in core['relations']:
 terms=[]
 for c,w in re.findall(r'\((-?\d+)\)\*([A-Za-z0-9_*^]+)',expression):
  names=[]
  for tok in w.split('*'):
   name,_,power=tok.partition('^');names += [name]*int(power or 1)
  terms.append((int(c),names))
 rels.append(terms)
def poly(terms):
 z=pa.zero()
 for c,names in terms:
  x=pa.generator(names[0])
  for name in names[1:]:x=x*pa.generator(name)
  z+=x.scale_left(sc(c))
 return z
e=pa.quotient([poly(r) for r in rels]);assert e.dimension()=='200'
assert e.opposite().quiver.arrows==[(t+'_op',s+'_op',n+'_op') for s,t,n in core['arrows']]
arrows=[(core['vertices'].index(s),core['vertices'].index(t),n) for s,t,n in core['arrows']];aindex={n:i for i,(_,_,n) in enumerate(arrows)}
def grade(word):
 g=[0,0,0]
 for n in word:
  if n=='w':g=[g[0]+1,g[1]+1,g[2]+1]
  elif n[0] in 'xut':g[int(n[1])-1]+=2 if n[0]=='x' else 1
 return tuple(g)
# Reconstruct the input kernel over its finite grading support.
vnodes=v['graded_vertices'];vd=v['graded_dimension_vector'];ve=v['arrows'];va=v['cokernel_actions']
vpath=qpa.PathAlgebra(f,qpa.Quiver([f'v{i}' for i in range(len(vnodes))],[(f'v{s}',f'v{t}',f'a{i}') for i,(s,t,_,_) in enumerate(ve)]))
vacts=[]
for i,((s,t,_,_),entries) in enumerate(zip(ve,va,strict=True)):
 if not entries:continue
 mat=[[zero]*vd[t] for _ in range(vd[s])]
 for r,c,x in entries:mat[r][c]=sc(x)
 vacts.append((f'a{i}',mat))
V=vpath.module_from_matrices(vd,vacts);assert V.dimension==10496
lifts={(s,side,a):(t,i) for i,(s,t,side,a) in enumerate(ve)}
def vact(value,word,side):
 for name in (reversed(word) if side==0 else word):
  if name not in aindex:continue
  support=value.support_vertices
  if not support:return value
  assert len(support)==1
  edge=lifts.get((support[0]-1,side,aindex[name]))
  if edge is None:return V.zero_element()
  value=value.act_by(vpath.generator(f'a{edge[1]}'))
 return value
phis={};normalized=[]
for H in [2,4]:
 rec=json.loads((args.branch2 if H==2 else args.branch4).read_text());assert rec['kernel_input_sha256']==sha256(vp.read_bytes()).hexdigest() and rec['H']==H
 if 'factor_swap_matrices' in v:assert rec['factor_swap_invariant']
 scale=sc(next(r['scale_to_unit'] for r in normal['branches'] if r['H']==H));parts=[];saved=[]
 for entries in rec['phi']:
  grouped=defaultdict(list)
  for n,r,c in entries:grouped[n].append((r,sc(c)*scale))
  vs=[];ss=[]
  for n,row in grouped.items():
   coords=[[zero]*d for d in vd]
   for r,c in row:coords[n][r]=c;ss.append([n,r,sval(c)])
   vs.append(V.element(coords))
  parts.append(vs);saved.append(ss)
 phis[H]=parts;normalized.append({'H':H,'scale_to_unit':sval(scale),'phi':saved})
 # Replay the chosen cocycle rather than trusting the saved cohomology rank.
 for relation in rels:
  z=V.zero_element()
  for c,word in relation:
   for pos,name in enumerate(word):
    for value in parts[aindex[name]]:
     value=vact(vact(value,word[:pos],0),word[pos+1:],1)
     z+=value.scale_right(sc(Fraction(c,H**word[pos+1:].count('w'))))
  assert z.is_zero
 log('normalized cocycle checked',H)
# Coarsen the two dual degrees to their sum, then append the two E summands.
fd=defaultdict(int);voff={};vkey={}
for n,(l,r,a,b,c,d) in enumerate(vnodes):
 if not vd[n]:continue
 key=(l,r,a,b,c+d);vkey[n]=key;voff[n]=fd[key];fd[key]+=vd[n]
basis=e.canonical_basis_object();ev=basis.basis_vectors;words=[];uv={};urows=defaultdict(list)
for b in ev:
 assert len(b.representative.terms)==1
 path,c=b.representative.terms[0];assert c==f.element(1)
 words.append([g.name for g in path.walk_or_vertex()])
for H in [2,4]:
 for i,b in enumerate(ev):
  path=b.representative.terms[0][0];a,bb,c=grade(words[i]);key=(core['vertices'].index(path.source),core['vertices'].index(path.target),a+5,bb+5,c+1)
  uv[H,i]=(key,fd[key]);urows[key].append(fd[key]);fd[key]+=1
nodes=sorted(fd);index={k:i for i,k in enumerate(nodes)}
def endpoint(key,side,ai):
 l,r,a,b,c=key;s,t,name=arrows[ai];g=grade([name])
 assert (l==t if side==0 else r==s)
 return (s,r,a+g[0],b+g[1],c+g[2]) if side==0 else (l,t,a+g[0],b+g[1],c+g[2])
facts=defaultdict(dict)
def add(key,side,ai,row,col,c):
 if c.is_zero:return
 target=endpoint(key,side,ai);assert target in fd
 d=facts[key,side,ai];d[row,col]=d.get((row,col),zero)+c
for (s,t,side,ai),entries in zip(ve,va,strict=True):
 for r,c,x in entries:
  assert endpoint(vkey[s],side,ai)==vkey[t]
  add(vkey[s],side,ai,voff[s]+r,voff[t]+c,sc(x))
for H in [2,4]:
 for i,b in enumerate(ev):
  key,row=uv[H,i]
  for ai,(s,t,name) in enumerate(arrows):
   aa=e.generator(name)
   if key[0]==t:
    for j,c in enumerate(basis.coefficients(aa*b)):
     if not c.is_zero:
      target,col=uv[H,j];assert target==endpoint(key,0,ai);add(key,0,ai,row,col,c)
   if key[1]==s:
    factor=sc(H if name=='w' else 1)
    for j,c in enumerate(basis.coefficients(b*aa)):
     if not c.is_zero:
      target,col=uv[H,j];assert target==endpoint(key,1,ai);add(key,1,ai,row,col,c*factor)
    for value in phis[H][ai]:
     image=vact(value,words[i],0)
     if image.is_zero:continue
     assert len(image.support_vertices)==1
     n=image.support_vertices[0]-1;assert vkey[n]==endpoint(key,1,ai)
     for j,c in enumerate(image.external_representation[n]):
      if not c.is_zero:add(key,1,ai,row,voff[n]+j,-factor*c)
 log('assembled branch actions',H)
fedges=[];factions=[];sparse=[]
for key in nodes:
 for side in [0,1]:
  for ai,(s,t,name) in enumerate(arrows):
   if not (key[0]==t if side==0 else key[1]==s):continue
   target=endpoint(key,side,ai)
   if target not in fd:continue
   edge=len(fedges);fedges.append([index[key],index[target],side,ai])
   entries=[[r,c,sval(x)] for (r,c),x in sorted(facts[key,side,ai].items()) if not x.is_zero];sparse.append(entries)
   if entries:
    mat=[[zero]*fd[target] for _ in range(fd[key])]
    for r,c,x in entries:mat[r][c]=sc(x)
    factions.append((f'a{edge}',mat))
fp=qpa.PathAlgebra(f,qpa.Quiver([f'v{i}' for i in range(len(nodes))],[(f'v{s}',f'v{t}',f'a{i}') for i,(s,t,_,_) in enumerate(fedges)]))
F=fp.module_from_matrices([fd[k] for k in nodes],factions);assert F.dimension==10896
log('F materialized',F.dimension,'vertices',len(nodes),'nonzeros',sum(map(len,sparse)))
# Check every new block of the original relations and commuting actions using
# native QPA linear maps. The V blocks inherit the input certificate.
lin=qpa.PathAlgebra(f,qpa.Quiver(['v'],[]));spaces={};maps={}
def space(n):
 if n not in spaces:spaces[n]=lin.module_from_integer_matrices([n],[])
 return spaces[n]
def action_map(key,side,ai):
 if (key,side,ai) not in maps:
  target=endpoint(key,side,ai);nr,nc=fd.get(key,0),fd.get(target,0)
  mat=[[zero]*max(1,nc) for _ in range(max(1,nr))]
  for (r,c),x in facts.get((key,side,ai),{}).items():mat[r][c]=x
  maps[key,side,ai]=space(nr).homomorphism_to(space(nc),[mat])
 return maps[key,side,ai]
def follow(key,start_map,ops):
 out=start_map
 for side,ai in ops:
  out=out.compose(action_map(key,side,ai));key=endpoint(key,side,ai)
 return out
checks={'left_relations':0,'right_relations':0,'commuting_squares':0}
for key,rows in urows.items():
 mat=[[zero]*fd[key] for _ in rows]
 for i,j in enumerate(rows):mat[i][j]=f.element(1)
 embed=space(len(rows)).homomorphism_to(space(fd[key]),[mat])
 for side in [0,1]:
  for relation in rels:
   first=relation[0][1];ss=arrows[aindex[first[0]]][0];tt=arrows[aindex[first[-1]]][1]
   if not (key[0]==tt if side==0 else key[1]==ss):continue
   total=None
   for c,word in relation:
    seq=reversed(word) if side==0 else word
    image=follow(key,embed,[(side,aindex[n]) for n in seq]).scale(sc(c))
    total=image if total is None else total+image
   assert total.is_zero,(key,side,relation)
   checks['left_relations' if side==0 else 'right_relations']+=1
 for ai,(s,t,name) in enumerate(arrows):
  if key[0]!=t:continue
  for bi,(ss,tt,nn) in enumerate(arrows):
   if key[1]!=ss:continue
   assert follow(key,embed,[(0,ai),(1,bi)])==follow(key,embed,[(1,bi),(0,ai)])
   checks['commuting_squares']+=1
log('all new action blocks checked',checks)
corners=[[0]*4 for _ in range(4)]
for (l,r,*_),d in fd.items():corners[l][r]+=d
assert corners==[[1024,832,832,672],[832,672,672,528],[832,672,672,528],[672,528,528,400]]
swap_payload={}
if 'factor_swap_matrices' in v:
 sv=[0,2,1,3]
 def swap_name(n):
  if n in core['vertices']:return {'ee':'ee','ef':'fe','fe':'ef','ff':'ff'}[n]
  return 'w' if n=='w' else n[0]+('2' if n[1]=='1' else '1')+n[2:]
 def swap_key(k):
  l,r,a,b,c=k;return (sv[l],sv[r],b,a,c)
 sn=[index[swap_key(k)] for k in nodes]
 tau=[[[zero]*fd[swap_key(k)] for _ in range(fd[k])] for k in nodes]
 for n,entries in enumerate(v['factor_swap_matrices']):
  if not vd[n]:continue
  target=v['swap_vertex_permutation'][n]
  assert vkey[target]==swap_key(vkey[n])
  for r,c,x in entries:tau[index[vkey[n]]][voff[n]+r][voff[target]+c]=sc(x)
 for H in [2,4]:
  for i,word in enumerate(words):
   value=e.one()
   for name in word:value=value*e.generator(swap_name(name))
   key,row=uv[H,i]
   for j,c in enumerate(basis.coefficients(value)):
    if not c.is_zero:
     target,col=uv[H,j];assert target==swap_key(key);tau[index[key]][row][col]=c
 arrow_swap=[aindex[swap_name(name)] for _,_,name in arrows]
 elookup={(s,side,ai):i for i,(s,t,side,ai) in enumerate(fedges)}
 se=[elookup[sn[s],side,arrow_swap[ai]] for s,t,side,ai in fedges]
 fmats=F.arrow_matrices
 twist=fp.module_from_matrices([fd[nodes[i]] for i in sn],[(f'a{i}',fmats[j]) for i,j in enumerate(se)])
 morphism=F.homomorphism_to(twist,tau)
 inverse=twist.homomorphism_to(F,[tau[i] for i in sn])
 assert morphism.compose(inverse)==F.identity()
 traces=[[zero,zero],[zero,zero]]
 for n,(l,r,*_) in enumerate(nodes):
  if l in [0,3] and r in [0,3] and sn[n]==n:
   for i in range(fd[nodes[n]]):traces[l//3][r//3]+=tau[n][i][i]
 assert traces==[[sc(-32),sc(-32)],[sc(-32),sc(-24)]]
 types=[(0,1),(0,-1),(1,0),(3,1)];retained=[]
 for i,si in types:
  row=[]
  for j,sj in types:
   if si and sj:
    c=traces[i//3][j//3];assert c.denominator=='1'
    numerator=corners[i][j]+si*sj*int(c.numerator);assert numerator%2==0
    value=numerator//2
   elif not si and not sj:value=corners[1][1]+corners[1][2]
   else:value=corners[i][j]
   row.append(value)
  retained.append(row)
 assert sum(map(sum,retained))==9308
 log('factor interchange checked; retained corner dimension',sum(map(sum,retained)))
 swap_payload={'swap_vertex_permutation':sn,'factor_swap_matrices':[[[i,j,sval(c)] for i,row in enumerate(mat) for j,c in enumerate(row) if not c.is_zero] for mat in tau],'swap_corner_traces':[[sval(c) for c in row] for row in traces],'retained_corner_dimension_matrix':retained,'retained_corner_dimension':9308}
payload={'date':datetime.now().astimezone().isoformat(),'agent':'OpenAI coding agent','backend':'Python QPA','field':'Q','qpa_version':version('qpa-rust'),'scope':'The normalized 10896-dimensional E-bimodule F before equivariant corner and compatible quotient. Not the final ARC algebra.','final_arc_presentation_complete':False,'module_dimension':F.dimension,'corner_dimensions':corners,'graded_vertices':[list(k) for k in nodes],'graded_dimension_vector':[fd[k] for k in nodes],'arrows':fedges,'arrow_actions':sparse,'normalized_cocycles':normalized,'normalization':normal,'checks':checks,'kernel_input_sha256':sha256(vp.read_bytes()).hexdigest(),'elapsed_seconds':time.monotonic()-start,'maxrss_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
payload.update(swap_payload)
components=[[0]*fd[k] for k in nodes]
for (H,i),(key,row) in uv.items():components[index[key]][row]=H
payload['component_labels']=components
payload['component_label_meaning']={'0':'kernel V','2':'left-split regular summand U_2','4':'left-split regular summand U_4'}
payload['source_inputs']=[{'path':str(path),'sha256':sha256(path.read_bytes()).hexdigest()} for path in [args.kernel,args.branch2,args.branch4,args.normalization]]
args.output.write_text(json.dumps(payload,indent=2)+'\n');log('saved',args.output)
