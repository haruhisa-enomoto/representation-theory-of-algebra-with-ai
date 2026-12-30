"""Compute every homogeneous piece of Ext1(E_sigma,V) with native QPA maps."""
import json,re,time,resource,argparse
from pathlib import Path
from fractions import Fraction
from collections import defaultdict
import qpa
ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,required=True);args=ap.parse_args()
resource.setrlimit(resource.RLIMIT_AS,(8*1024**3,8*1024**3));resource.setrlimit(resource.RLIMIT_CORE,(0,0));start=time.monotonic()
def log(*a):print(round(time.monotonic()-start,2),*a,flush=True)
f=qpa.Field.rational();zero=f.element(0)
def sc(x):x=Fraction(x);return f.element(x.numerator,x.denominator)
root=Path('data/auslander-reiten-counterexample');v=json.loads((root/'arc-equivariant-relative-kernel.json').read_text());e=json.loads((root/'tensor-first-core.json').read_text())
arrows=[(e['vertices'].index(s),e['vertices'].index(t),name) for s,t,name in e['arrows']];ai={name:i for i,(_,_,name) in enumerate(arrows)}
def grade(word):
 g=[0,0,0]
 for n in word:
  if n=='w':g=[g[0]+1,g[1]+1,g[2]+1]
  else:g[int(n[1])-1]+=2 if n[0]=='x' else 1
 return tuple(g)
def plus(a,b):return tuple(x+y for x,y in zip(a,b,strict=True))
relations=[]
for expression in e['relations']:
 terms=[]
 for c,w in re.findall(r'\((-?\d+)\)\*([A-Za-z0-9_*^]+)',expression):
  names=[]
  for tok in w.split('*'):
   n,_,power=tok.partition('^');names += [n]*int(power or 1)
  terms.append((int(c),tuple(names)))
 relations.append(terms)
fd=defaultdict(int);keys={};off={}
for n,(l,r,a,b,c,d) in enumerate(v['graded_vertices']):
 key=(l,r,a,b,c+d);keys[n]=key;off[n]=fd[key];fd[key]+=v['graded_dimension_vector'][n]
sparse=defaultdict(dict)
for (s,t,side,ar),entries in zip(v['arrows'],v['cokernel_actions'],strict=True):
 for i,j,c in entries:sparse[keys[s],side,ar][off[s]+i,off[t]+j]=sc(c)
lin=qpa.PathAlgebra(f,qpa.Quiver(['v'],[]));spaces={};operators={}
def space(n):
 if n not in spaces:spaces[n]=lin.module_from_integer_matrices([n],[])
 return spaces[n]
def dense(n,m):return [[zero]*max(1,m) for _ in range(max(1,n))]
def matrix(n,m,rows):return space(n).homomorphism_to(space(m),[rows if n and m else dense(n,m)])
def endpoint(key,side,ar):
 l,r,*g=key;s,t,name=arrows[ar];gg=plus(g,grade([name]));assert (l==t if side==0 else r==s)
 return (s,r,*gg) if side==0 else (l,t,*gg)
def action(key,side,ar):
 ck=key,side,ar
 if ck not in operators:
  target=endpoint(key,side,ar);n,m=fd[key],fd[target];mat=dense(n,m)
  for (i,j),c in sparse[ck].items():mat[i][j]=c
  operators[ck]=matrix(n,m,mat)
 return operators[ck]
words={}
def act(key,prefix,suffix):
 ck=key,prefix,suffix
 if ck not in words:
  h=space(fd[key]).identity()
  for side,sequence in [(0,reversed(prefix)),(1,suffix)]:
   for name in sequence:
    ar=ai[name];h=h.compose(action(key,side,ar));key=endpoint(key,side,ar)
  words[ck]=key,h
 return words[ck]
shifts=sorted({tuple(x-y for x,y in zip(key[2:],grade([name]),strict=True)) for key,d in list(fd.items()) if d for s,t,name in arrows if key[:2]==(s,t)})
log('homogeneous shifts',len(shifts))
records=[];totals={2:0,4:0}
for shift in shifts:
 b0=[(i,i,*shift) for i in range(4)]
 b1=[(s,t,*plus(shift,grade([name]))) for s,t,name in arrows]
 b2=[(arrows[ai[terms[0][1][0]]][0],arrows[ai[terms[0][1][-1]]][1],*plus(shift,grade(terms[0][1]))) for terms in relations]
 sizes=[sum(fd[k] for k in b) for b in [b0,b1,b2]]
 offsets=[[sum(fd[k] for k in b[:i]) for i in range(len(b))] for b in [b0,b1,b2]]
 for H in [2,4]:
  d0=dense(sizes[0],sizes[1]);d1=dense(sizes[1],sizes[2])
  def put(mat,block,row,col,c):
   if not block.source.dimension or not block.range.dimension:return
   for i,rr in enumerate(block.vertex_matrices[0]):
    for j,x in enumerate(rr):
     if not x.is_zero:mat[row+i][col+j]+=c*x
  for ar,(s,t,name) in enumerate(arrows):
   put(d0,action(b0[t],0,ar),offsets[0][t],offsets[1][ar],sc(1))
   put(d0,action(b0[s],1,ar),offsets[0][s],offsets[1][ar],sc(-Fraction(1,H) if name=='w' else -1))
  for ri,terms in enumerate(relations):
   for c,word in terms:
    for pos,name in enumerate(word):
     ar=ai[name];target,h=act(b1[ar],word[:pos],word[pos+1:]);assert target==b2[ri]
     put(d1,h,offsets[1][ar],offsets[2][ri],sc(Fraction(c,H**word[pos+1:].count('w'))))
  first=matrix(sizes[0],sizes[1],d0);second=matrix(sizes[1],sizes[2],d1)
  assert first.compose(second).is_zero
  ranks=[first.image_module().dimension,second.image_module().dimension];ext=sizes[1]-sum(ranks);assert ext>=0
  totals[H]+=ext;records.append({'H':H,'shift':list(shift),'cochain_dimensions':sizes,'ranks':ranks,'Ext1_dimension':ext})
  if ext:log('nonzero',H,shift,ext)
log('TOTAL',totals)
assert totals=={2:9,4:9}
from datetime import datetime
from importlib.metadata import version
from hashlib import sha256
payload={'date':datetime.now().astimezone().isoformat(),'agent':'OpenAI coding agent','backend':'Python QPA','qpa_version':version('qpa-rust'),'scope':'All homogeneous pieces of bimodule Ext1(U_H,V), H=2,4. Normalization at X alone is not a uniqueness assertion for ungraded extensions.','field':'Q','total_Ext1_dimensions':totals,'pieces':records,'source_inputs':[{'path':str(path),'sha256':sha256(path.read_bytes()).hexdigest()} for path in [root/'arc-equivariant-relative-kernel.json',root/'tensor-first-core.json']],'elapsed_seconds':time.monotonic()-start}
args.output.write_text(json.dumps(payload,indent=2)+'\n')
