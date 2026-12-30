"""Certify strict coefficient lowering and a universal kernel obstruction.

All algebra quotients, kernels and intertwining maps use QPA over Q.
The homogeneous quotient by paths of length four preserves every identity
being checked (degree at most three). This does not construct an FDC algebra.
"""
import qpa
from fractions import Fraction
f=qpa.Field.rational();q=qpa.Quiver(['p','n'],[(v,('n' if v=='p' else 'p') if a in 'xy' else v,a+v) for v in 'pn' for a in 'xych']);p=qpa.PathAlgebra(f,q)
def word(v,s):
 w=[]
 for a in s:
  w.append(a+v)
  if a in 'xy':v='n' if v=='p' else 'p'
 return p.element(q.path(w))
r=[]
for v in 'pn':
 for a,b in [('x','c'),('y','c'),('x','h'),('y','h'),('c','h')]:r.append(word(v,a+b)-word(v,b+a))
 r.append(word(v,'yx')-word(v,'xy')-word(v,'hh')+word(v,'ch').scale_left(f.element(2 if v=='p' else -2)))
 from itertools import product
 for letters in product('xych',repeat=4):r.append(word(v,letters))
A=p.quotient(r);zero=A.zero();one=A.one();print('dim',A.dimension())
def elem(a):return A.element(word('p',a)+word('n',a))
x,y,c,h=[elem(a) for a in 'xych'];s=A.element(p.element(q.vertex_path('p'))-p.element(q.vertex_path('n')))
def scale(a,v):v=Fraction(v);return a.scale_left(f.element(v.numerator,v.denominator))
def mul(a,b):return [[sum((a[i][k]*b[k][j] for k in range(3)),zero) for j in range(3)] for i in range(3)]
def sub(a,b):return [[a[i][j]-b[i][j] for j in range(3)] for i in range(3)]
def diagonal(a):return [[a if i==j else zero for j in range(3)] for i in range(3)]
X=diagonal(zero);Y=diagonal(zero);C=diagonal(zero);S=diagonal(zero)
for j in range(3):
 sj=(-1)**j;X[j][j]=scale(x,sj);Y[j][j]=scale(y,sj);S[j][j]=scale(s,sj)
 C[j][j]=scale(s*h,Fraction(3-sj,2))+scale(c,sj)
 if j<2:X[j+1][j]=h;C[j+1][j]=y*s
 if j:Y[j-1][j]=scale(h,j-3*(j%2));C[j-1][j]=scale(x*s,-(j-3*(j%2)))
def vanish(a):return all(v==zero for row in a for v in row)
assert vanish(sub(mul(C,X),mul(X,C)))
assert vanish(sub(mul(C,Y),mul(Y,C)))
assert vanish(sub(mul(C,S),mul(S,C)))
assert vanish(sub(mul(S,S),diagonal(one)))
assert vanish(sub(mul(S,X),[[scale(z,-1) for z in row] for row in mul(X,S)]))
assert vanish(sub(mul(S,Y),[[scale(z,-1) for z in row] for row in mul(Y,S)]))
rhs=sub(diagonal(h*h),[[scale(z,2) for z in row] for row in mul(C,mul(diagonal(h),S))])
assert vanish(sub(sub(mul(Y,X),mul(X,Y)),rhs))
B=sub(C,diagonal(c-h));K=mul(sub(B,diagonal(scale(h,2))),sub(B,diagonal(h-scale(c,2))))
print('BKzero',vanish(mul(B,K)),'Knonzero',not vanish(K))
assert vanish(mul(B,K)) and not vanish(K)
for i,row in enumerate(K):
 for j,z in enumerate(row):
  if z!=zero:print('K',i,j,str(z));break
 else:continue
 break

# Finite coefficient checks use QPA vector-space modules and maps.  These
# computations verify the actual kernels and intertwiners, not just ranks
# predicted from a characteristic polynomial.
from datetime import datetime
from importlib.metadata import version
from hashlib import sha256
from pathlib import Path
import json
k=qpa.PathAlgebra(f,qpa.Quiver(['k'],[]))
def vector_space(n):return k.module_from_matrices([n],[])
def linear(source,target,rows):
 if not source.dimension or not target.dimension:
  rows=[[0]*max(1,target.dimension) for _ in range(max(1,source.dimension))]
 return source.homomorphism_to(target,[rows])
def coefficient_actions(m):
 n=2*m+1;dim=3*n
 # Rows encode images of basis vectors, as required by QPA right modules.
 mats={a:[[0]*dim for _ in range(dim)] for a in ['X','Y','C','S','B']}
 def entry(a,i,j,ii,jj,co):
  if 0<=ii<3 and 0<=jj<n:mats[a][i*n+j][ii*n+jj]+=co
 for i in range(3):
  for j in range(n):
   si=(-1)**i;eps=(-1)**j;aj=j-(2*m+1)*(j%2)
   entry('X',i,j,i,j+1,si);entry('X',i,j,i+1,j,1)
   entry('Y',i,j,i,j-1,si*aj);entry('Y',i,j,i-1,j,i-3*(i%2))
   entry('S',i,j,i,j,si*eps)
   entry('C',i,j,i,j,Fraction(3-si,2)*eps+Fraction(2*m+1,2)*si)
   entry('C',i,j,i-1,j+1,-(i-3*(i%2))*eps)
   entry('C',i,j,i+1,j-1,eps*aj)
 for i in range(dim):
  mats['B'][i]=mats['C'][i][:];mats['B'][i][i]+=Fraction(1-2*m,2)
 return mats
records=[]
for m in range(7):
 mats=coefficient_actions(m);space=vector_space(3*(2*m+1));maps={a:linear(space,space,r) for a,r in mats.items()};bm=maps['B'];kernel=bm.kernel_inclusion().source
 expected=max(0,2*m-1);assert kernel.dimension==expected
 if m==0:assert bm.is_isomorphism
 else:
  small=vector_space(2*m-1);rows=[]
  for n in range(2,2*m+1):
   row=[0]*space.dimension;row[n]=1
   row[(2*m+1)+n-1]=1 if n%2==0 else 0
   row[2*(2*m+1)+n-2]=Fraction(n-2*m-1-(n%2==0),2)
   rows.append(row)
  inclusion=linear(small,space,rows)
  assert inclusion.is_injective
  assert inclusion.compose(bm).is_zero
  for a in ['X','Y','S','C']:
   rr=[[0]*(2*m-1) for _ in range(2*m-1)]
   for j in range(2*m-1):
    if a=='X' and j+1<2*m-1:rr[j][j+1]=1
    if a=='Y' and j:rr[j][j-1]=j-(2*m-1)*(j%2)
    if a=='S':rr[j][j]=(-1)**j
    if a=='C':rr[j][j]=Fraction(2*m-1,2)
   action=linear(small,small,rr)
   assert inclusion.compose(maps[a])==action.compose(inclusion),(m,a)
 records.append({'m':m,'ambient_dimension':space.dimension,'kernel_dimension':kernel.dimension,
                 'cokernel_dimension':bm.cokernel().dimension,'explicit_intertwiner_checked':m>0})
 print('m',m,'kernel',kernel.dimension,flush=True)
output={'date':datetime.now().astimezone().isoformat(),'agent':'/root',
 'backend':'qpa-rust','version':version('qpa-rust'),'field':'Q',
 'script_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),
 'scope':'homogeneous identities through degree 3, plus coefficient modules m=0,...,6; no finite FDC algebra',
 'source_truncation_dimension':int(A.dimension()),'truncation_length':4,
 'central_action_identities':True,'universal_BK_zero':True,'universal_K_nonzero':True,
 'universal_K_entries':[[str(v) for v in row] for row in K], 'finite_checks':records}
out=Path('data/openai-homological-counterexample-audit/cherednik-fusion-lowering.json')
out.write_text(json.dumps(output,indent=2)+'\n');print(out)
