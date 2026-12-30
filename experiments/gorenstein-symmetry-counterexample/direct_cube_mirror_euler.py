"""Certify complete regular seeds of the full direct-cube mirrors.

The algebra/module Hom inputs are proved in the accompanying construction
notes. Without disks the program records a six-dimensional integer
certificate; with disks it retains all255 seed columns and certifies
stable numerical orbits modulo101. No algebra/module operations occur here.
"""
from pathlib import Path
from itertools import product
import sympy as S
import json,time,argparse
from importlib.metadata import version
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--output',type=Path,required=True)
parser.add_argument('--coefficient',choices=['injective','projective'],default='injective')
parser.add_argument('--disks',action='store_true',help='Include all twelve disk summands and certify stable orbits modulo101')
args=parser.parse_args()
out=args.output
start=time.monotonic()
def log(x):print(x,flush=True)
def tensor4(a):
 z=S.SparseMatrix([[1]])
 for i in range(4):z=S.SparseMatrix(S.kronecker_product(z,a))
 return z
ca=S.SparseMatrix([[1,0,0],[4,1,0],[13,5,1]])
cc=S.SparseMatrix([[1,0,0],[1,1,0],[1,1,1]])
h=S.SparseMatrix([[1,1,1],[0,1,0],[0,0,1]])
grid=list(product(range(3),repeat=4));words=list(product(range(3),repeat=4))[1:]
wvec=[(0,1,1),(1,1,1),(0,1,0)]
rs=[S.Matrix(x) for x in [ [[0,0,0],[0,0,0],[35,7,1]], [[0,0,0],[70,14,2],[15,3,0]], [[35,7,1],[15,3,0],[12,0,0]], [[5,1,0],[10,0,0],[0,0,0]], [[3,0,0],[0,0,0],[0,0,0]] ]]
cg=S.SparseMatrix(S.kronecker_product(tensor4(cc),ca))
cginv=S.SparseMatrix(S.kronecker_product(tensor4(cc.inv()),ca.inv()))
g=S.MutableSparseMatrix(243,243,{})
for iv,v in enumerate(grid):
 bits=tuple(int(x==2) for x in v)
 for i in range(5):
  if bits==(1,)*i+(0,)*(4-i):
   block=ca*rs[i]
   for j in range(3):
    for a in range(3):g[3*iv+a,j]=block[a,j]
 for iw,w in enumerate(words):
  mult=S.prod(wvec[w[l]][v[l]] for l in range(4))
  if mult:
   for j in range(3):
    for a in range(3):g[3*iv+a,3+3*iw+j]=(ca.T if args.coefficient=='injective' else ca)[a,j]
g=S.SparseMatrix(g)
em=S.SparseMatrix([[7556,1511,206],[355,71,10],[35,7,1]])
h4=tensor4(h);hi4=tensor4(h.inv())
k=S.SparseMatrix(S.kronecker_product(h4[1:,1:],ca));ki=S.SparseMatrix(S.kronecker_product(hi4[1:,1:],ca.inv()))
b=S.MutableSparseMatrix(3,240,{})
cross=S.MutableSparseMatrix(240,3,{})
for iw,w in enumerate(words):
 if args.coefficient=='projective':
  if 2 not in w and w[3]==1:b[0,3*iw]=3
  if w[0]!=2:
   for j,value in enumerate((35,7,1)):cross[3*iw+2,j]=value
  continue
 if 2 in w:continue
 last=max(i for i,x in enumerate(w,1) if x==1)
 row=(3,2,1) if last<=3 else (3,12,39)
 for j in range(3):b[0,3*iw+j]=row[j]
b=S.SparseMatrix(b)
cross=S.SparseMatrix(cross)
assert b*ki*cross==S.zeros(3), 'Cross blocks do not have the stated zero Schur correction'
emi=em.inv()
e=S.SparseMatrix(S.BlockMatrix([[em,b],[cross,k]]))
ei=S.SparseMatrix(S.BlockMatrix([[emi,-emi*b*ki],[-ki*cross*emi,ki+ki*cross*emi*b*ki]]))
log({'stage':'inputs','M_dimensions':[sum(g[:,j]) for j in range(3)],'module_dim':sum(g),'ordinary_end_dim':sum(e),'elapsed':time.monotonic()-start})
if args.disks:
 import numpy as np
 gd=S.MutableSparseMatrix(243,12,{})
 for iv,vv in enumerate(grid):
  for i in range(4):
   scalar=S.prod(((0,0,1) if l<i else (1,1,1) if l==i else (1,1,0))[vv[l]] for l in range(4))
   for j in range(3):
    for a in range(3):gd[3*iv+a,3*i+j]=scalar*ca[a,j]
 gg=S.SparseMatrix(S.BlockMatrix([[g[:,:3],gd,g[:,3:]]]))
 ee=S.MutableSparseMatrix(255,255,{})
 oldcols=list(range(3))+list(range(15,255))
 for (i,j),value in e.todok().items():ee[oldcols[i],oldcols[j]]=value
 for i in range(4):
  ee[3+3*i:6+3*i,:3]=ca*rs[i]
  ee[:3,3+3*i:6+3*i]=rs[i+1].T*ca
  for j in range(4):
   if j in (i,i-1):ee[3+3*i:6+3*i,3+3*j:6+3*j]=ca
 for iw,word in enumerate(words):
  if args.coefficient=='projective' and word[0]!=2:ee[15+3*iw:18+3*iw,3:6]=ca
  if 2 not in word and word[3]==1:ee[12:15,15+3*iw:18+3*iw]=ca if args.coefficient=='projective' else ca.T
 prime=101
 def mod(a):return np.array(a.tolist(),dtype=np.int64)%prime
 def mm(*matrices):
  result=matrices[0]
  for matrix in matrices[1:]:result=result@matrix%prime
  return result
 def inverse(a):
  a=a.copy();n=len(a);ans=np.eye(n,dtype=np.int64)
  for j in range(n):
   nz=np.flatnonzero(a[j:,j]);assert len(nz),'singular ordinary Cartan reduction'
   row=j+int(nz[0]);a[[j,row]]=a[[row,j]];ans[[j,row]]=ans[[row,j]]
   scale=pow(int(a[j,j]),-1,prime);a[j]=a[j]*scale%prime;ans[j]=ans[j]*scale%prime
   coeff=a[:,j].copy();coeff[j]=0
   a=(a-coeff[:,None]*a[j])%prime;ans=(ans-coeff[:,None]*ans[j])%prime
  return ans
 def orbit_certificate(q,seed):
  rr=q.copy();piv=[];rank=0
  for j in range(q.shape[1]):
   nz=np.flatnonzero(rr[rank:,j])
   if not len(nz):continue
   row=rank+int(nz[0]);rr[[rank,row]]=rr[[row,rank]]
   rr[rank]=rr[rank]*pow(int(rr[rank,j]),-1,prime)%prime
   coeff=rr[:,j].copy();coeff[rank]=0
   rr=(rr-coeff[:,None]*rr[rank])%prime;piv.append(j);rank+=1
   if rank==q.shape[0]:break
  u=q[:,piv];v=rr[:rank];n=mm(v,u);s=seed[:,0:1];probe=mm(v,s)
  assert np.array_equal(mm(u,v),q)
  for _ in range(rank):probe=mm(n,probe)
  assert np.any(probe),'First complete seed is not certified to survive'
  return {'Q':q.tolist(),'U':u.tolist(),'V':v.tolist(),'N':n.tolist(),'seed':s.tolist(),'stable_probe':probe.tolist(),'rank':rank,'seed_column':0}
 C=mod(cg);Ci=mod(cginv);G=mod(gg);E=mod(ee);Ei=inverse(E)
 T=mm(C.T,Ci);Ti=mm(C,Ci.T);D=mm(G.T,Ci.T,G)
 Q=(T-mm(G,Ei,G.T,Ci))%prime
 W=(mm(Q,G)+mm(G,Ei,E.T))%prime
 Z=(-mm(Ti,G,Ei.T,E)-mm(G,Ei.T,E-D,Ei.T,E))%prime
 QR=mm(C.T,Q.T,Ci.T)
 result={'mode':'modular_disk','prime':prime,'field':'Q with numerical reduction modulo101','coefficient':args.coefficient,'engine':'SymPy and NumPy','sympy_version':version('sympy'),'numpy_version':version('numpy'),'H_dim':int(sum(gg)),'E_dim':int(sum(ee)),'mirror_dim':int(2*32400+2*sum(gg)+sum(ee)),'seed_columns':255,'forward':orbit_certificate(Q,W),'reverse':orbit_certificate(QR,Z)}
 out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(result,indent=2)+'\n')
 log({'certificate':str(out),'mirror_dim':result['mirror_dim'],'H_dim':result['H_dim'],'E_dim':result['E_dim'],'forward_rank':result['forward']['rank'],'reverse_rank':result['reverse']['rank'],'elapsed':time.monotonic()-start})
 raise SystemExit(0)
d=S.SparseMatrix(g.T*cginv.T*g)
assert d[:3,:3]==em, 'M has unexpected positive Ext Euler'
assert d[3:,3:]==k,'K has unexpected positive Ext Euler'
u=S.SparseMatrix(S.BlockMatrix([[S.eye(3),S.zeros(3,3)],[S.zeros(240,3),d[3:,:3]-cross]]))
v=S.SparseMatrix(S.BlockMatrix([[S.zeros(3,3),d[:3,3:]-b],[S.eye(3),S.zeros(3,240)]]))
assert d==e+u*v
small=S.eye(6)+v*ei*u
log({'stage':'woodbury','small_det':small.det(),'elapsed':time.monotonic()-start})
di=S.SparseMatrix(ei-ei*u*small.inv()*v*ei)
uq=S.SparseMatrix(-di*u);vq=S.SparseMatrix(v*ei*d.T);q=S.SparseMatrix(uq*vq)
w=S.SparseMatrix(q+ei*e.T)
si=S.SparseMatrix(di.T*d)
z=S.SparseMatrix(-si*ei.T*e-ei.T*(e-d)*ei.T*e)
ur=S.SparseMatrix(di*vq.T);vr=S.SparseMatrix(uq.T*d)
n=S.Matrix(vq*uq);nr=S.Matrix(vr*ur)
fw=S.SparseMatrix(uq*n*(vq*w));rz=S.SparseMatrix(ur*nr*(vr*z))
def witness(left,inner,right,seed):
 projected=right*seed
 for j in range(seed.cols):
  for i in range(left.rows):
   value=(left[i,:]*inner*projected[:,j])[0]
   if value:
    return {'row':i,'column':j,'u':[int(v) for v in left[i,:]],'v':[int(v) for v in projected[:,j]],'value':int(value)}
 return None
result={'engine':'SymPy','engine_version':version('sympy'),'field':'Q','scope':'Exact integer Euler arithmetic from constructing-agent matrices; no module engine computation.', 'M_dimensions':[int(sum(g[:,j])) for j in range(3)],'H_dim':int(sum(g)),'E_dim':int(sum(e)),'mirror_dim':int(2*32400+2*sum(g)+sum(e)),'small_det':int(small.det()),'Q_rank':int(q.rank()),'N':[[int(x) for x in n.row(i)] for i in range(6)],'N_right':[[int(x) for x in nr.row(i)] for i in range(6)],'polynomial_coefficients':[int(x) for x in n.charpoly().all_coeffs()], 'right_polynomial_coefficients':[int(x) for x in nr.charpoly().all_coeffs()], 'forward_Q2_seed_witness':witness(uq,n,vq,w),'reverse_Q2_seed_witness':witness(ur,nr,vr,z)}
result['coefficient']=args.coefficient
out.parent.mkdir(parents=True,exist_ok=True)
out.write_text(json.dumps(result,indent=2)+'\n')
log({'certificate':str(out),'M_dimensions':result['M_dimensions'],'H_dim':result['H_dim'],'E_dim':result['E_dim'],'mirror_dim':result['mirror_dim'],'rank':result['Q_rank'],'polynomial':result['polynomial_coefficients'],'forward_witness':result['forward_Q2_seed_witness'],'reverse_witness':result['reverse_Q2_seed_witness'],'elapsed':time.monotonic()-start})
