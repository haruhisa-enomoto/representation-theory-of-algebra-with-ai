"""Check two reduction boundaries for the ordinary Cherednik fusion construction.

QPA supplies all algebra/module operations and ranks. Host polynomials encode
candidate coefficients and Cartan Euler pairings. No entire derived-class or
unrestricted rank-two classification is asserted.
"""
import qpa,json
from pathlib import Path
from fractions import Fraction
import sympy as sp
BIMODULE_INPUT=Path('data/openai-homological-counterexample-audit/cherednik-fusion-finite-bimodule.json');data=json.loads(BIMODULE_INPUT.read_text());f=qpa.Field.rational()
q=qpa.Quiver(data['vertices'],[tuple(a) for a in data['arrows']]);p=qpa.PathAlgebra(f,q)
def coeff(c):
 c=Fraction(c);return f.element(c.numerator,c.denominator)
def matrix(mat):return [[coeff(c) for c in row] for row in mat]
rels=[]
for terms in data['base_relations']:
 r=p.zero()
 for c,w in terms:r+=p.element(q.path(w)).scale_left(coeff(c))
 rels.append(r)
G=p.quotient(rels);vi={v:i for i,v in enumerate(data['vertices'])}
def module(r):return G.module_from_matrices(r['dimension_vector'],[(a[2],matrix(mat)) for a,mat in zip(data['arrows'],r['arrow_matrices']) if r['dimension_vector'][vi[a[0]]] and r['dimension_vector'][vi[a[1]]]])
J=[module(r) for r in data['Jrows']];left={name:J[vi[b]].homomorphism_to(J[vi[a]],[matrix(mat) for mat in data['left_maps'][name]]) for a,b,name in data['arrows']};zero=G.module_from_matrices([0]*8,[])


from itertools import combinations
from functools import lru_cache
zeroG=G.zero();basisG=[a for a in G.canonical_basis()];gpos={(str(a.leading_monomial.source),tuple(map(str,a.leading_monomial.walk))):i for i,a in enumerate(basisG)}
blocks={(i,j):[] for i in range(8) for j in range(8)}
for ix,g in enumerate(basisG):
 w=g.leading_monomial;blocks[vi[str(w.source)],vi[str(w.target)]].append(('g',ix))
for i in range(8):
 for j in range(8):
  for k in range(J[i].dimension_vector[j]):blocks[i,j].append(('j',k))
positions={key:{label:ix for ix,label in enumerate(bs)} for key,bs in blocks.items()}
@lru_cache(None)
def jelem(i,v,k):
 co=[[f.element(0)]*d for d in J[i].dimension_vector];co[v][k]=f.element(1);return J[i].element(co)
@lru_cache(None)
def leftpath(ix):
 w=basisG[ix].leading_monomial
 if not w.length:return J[vi[str(w.source)]].identity()
 hs=[left[str(a)] for a in reversed(w.walk)];h=hs[0]
 for g in hs[1:]:h=h.compose(g)
 return h
@lru_cache(None)
def multiply(i,k,j,a,b):
 lhs,rhs=blocks[i,k][a],blocks[k,j][b];co=[f.element(0)]*len(blocks[i,j]);pos=positions[i,j]
 if lhs[0]=='j' and rhs[0]=='j':return tuple(co)
 if lhs[0]=='g' and rhs[0]=='g':
  for w,c in (basisG[lhs[1]]*basisG[rhs[1]]).representative.terms:co[pos['g',gpos[str(w.source),tuple(map(str,w.walk))]]]+=c
 else:
  value=leftpath(lhs[1]).image(jelem(k,j,rhs[1])) if lhs[0]=='g' else jelem(i,k,lhs[1]).act_by(basisG[rhs[1]])
  for n,c in enumerate(value.external_representation[j]):co[pos['j',n]]=c
 return tuple(co)
K=qpa.PathAlgebra(f,qpa.Quiver(['k'],[]))
def rank(rows,width):
 if not rows or not width:return 0
 source=K.module_from_matrices([len(rows)],[]);target=K.module_from_matrices([width],[])
 return source.homomorphism_to(target,[rows]).image_module().dimension
def span(rows,width):
 if not rows or not width:return []
 source=K.module_from_matrices([len(rows)],[]);target=K.module_from_matrices([width],[])
 inc=source.homomorphism_to(target,[rows]).image_inclusion()
 return inc.vertex_matrices[0][:inc.source.dimension]
def radical(i,j,label):return i!=j or label[0]=='j' or basisG[label[1]].leading_monomial.length>0
spaces={}
for i in range(8):
 for j in range(8):
  if i==j:continue
  for k in range(8):
   lr=[];rr=[]
   for a,x in enumerate(blocks[i,k]):
    for b,y in enumerate(blocks[k,j]):
     row=multiply(i,k,j,a,b)
     if not any(str(c)!='0' for c in row):continue
     if radical(i,k,x):lr.append(list(row))
     if radical(k,j,y):rr.append(list(row))
   spaces[i,k,j,'left']=span(lr,len(blocks[i,j]));spaces[i,k,j,'right']=span(rr,len(blocks[i,j]))
 print('PRODUCT SPACES',i,flush=True)
C=sp.Matrix(8,8,lambda i,j:len(blocks[i,j]));records=[];passing=[]
for count in range(1,8):
 for subset in combinations(range(8),count):
  remain=[j for j in range(8) if j not in subset]
  for direction in ['left','right']:
   M=sp.eye(8)
   for i in subset:
    M[i,i]=-1
    for j in remain:
     src,dst=(j,i) if direction=='left' else (i,j)
     rr=[row for k in remain for row in spaces[src,k,dst,direction]]
     M[i,j]=len(blocks[src,dst])-rank(rr,len(blocks[src,dst]))
   cc=M*C*M.T;dim=int(sum(cc));nonnegative=all(x>=0 for x in cc)
   rec={'subset':list(subset),'direction':direction,'dimension':dim,'nonnegative':nonnegative,'classes':M.tolist(),'euler_cartan':cc.tolist()};records.append(rec)
   if nonnegative and dim<352:passing.append(rec);print('SMALLER',subset,direction,dim,flush=True)
 print('STRATUM',count,'done',len(records),flush=True)
print('RESULT',len(records),'smaller',len(passing),'min_nonnegative',min(r['dimension'] for r in records if r['nonnegative']),flush=True)
assert len(records)==508 and not passing
assert sum(not r['nonnegative'] for r in records)==110
assert sum(r['dimension']<336 for r in records)==16
assert min(r['dimension'] for r in records if r['nonnegative'])==352
mutation_records=records

import qpa,json,sympy as sp
from pathlib import Path
from fractions import Fraction
f=qpa.Field.rational();data=json.loads(Path('data/openai-homological-counterexample-audit/cherednik-base64.json').read_text())['presentation'];q=qpa.Quiver(['p_op','n_op'],[tuple(a) for a in data['dual_arrows']]);p=qpa.PathAlgebra(f,q)
def sc(e,c):
 c=Fraction(c);return e.scale_left(f.element(c.numerator,c.denominator))
rels=[]
for terms in data['dual_relations']:
 r=p.zero()
 for c,w in terms:r+=sc(p.element(q.path(w)),c)
 rels.append(r)
E=p.quotient(rels);zero=E.zero();one=E.one();X,Y,C,H=[E.element(sum((p.element(q.path([n])) for s,t,n in q.arrows if n[0]==a),p.zero())) for a in 'xych'];sigma=E.element(p.element(q.vertex_path('p_op'))-p.element(q.vertex_path('n_op')))
# Polynomial coefficients describe candidates; every E product is done by QPA.
def lin(*terms):return list(terms)
def prod(a,b):return [(sp.expand(c*d),e*g) for c,e in a for d,g in b]
def plus(a,b):return a+b
def scale(a,c):return [(sp.expand(c*d),e) for d,e in a]
def mm(a,b):return [[sum((prod(a[i][k],b[k][j]) for k in range(2)),[]) for j in range(2)] for i in range(2)]
def add(a,b):return [[a[i][j]+b[i][j] for j in range(2)] for i in range(2)]
def ms(a,c):return [[scale(e,c) for e in row] for row in a]
def equations(mat):
 out=[]
 for row in mat:
  for e in row:
   co={}
   for c,v in e:
    for w,d in v.representative.terms:
     key=(str(w.source),tuple(map(str,w.walk)));co[key]=co.get(key,0)+c*sp.Rational(str(d))
   out.extend(sp.factor(z) for z in co.values() if sp.expand(z)!=0)
 return out

a,b,c,d,e,g=sp.symbols('a b c d e g');Z=[]
PX=[[lin((1,X)),Z],[lin((a,sigma*C)),lin((-1,X))]]
PY=[[lin((1,Y)),lin((b,sigma*C))],[Z,lin((-1,Y))]]
PC=[[lin((1,C)),Z],[Z,lin((-1,C))]]
PH=[[lin((1,H),(c,sigma*C)),lin((d,X))],[lin((e,Y)),lin((1,H),(g,sigma*C))]]
PS=[[lin((1,sigma)),Z],[Z,lin((-1,sigma))]]
check=[mm(PX,PX),mm(PY,PY),mm(PC,PC),add(mm(PX,PY),mm(PY,PX)),add(mm(PX,PC),mm(PC,PX)),add(mm(PY,PC),mm(PC,PY)),add(mm(PX,PH),mm(PH,PX)),add(mm(PY,PH),mm(PH,PY)),add(add(mm(PC,PH),mm(PH,PC)),ms(mm(PS,mm(PY,PX)),2)),add(mm(PH,PH),ms(mm(PY,PX),-1))]
eqs=sorted(set(sum((equations(z) for z in check),[])),key=str)
print('EQUATIONS',eqs,flush=True)
print('GROEBNER',sp.groebner(eqs,a,b,c,d,e,g),flush=True)
assert list(sp.groebner(eqs,a,b,c,d,e,g))==[a,b,c,d,e,g]
# Classify all degree-minus-one derivations for the surviving diagonal action.
PX=[[lin((1,X)),Z],[Z,lin((-1,X))]];PY=[[lin((1,Y)),Z],[Z,lin((-1,Y))]];PC=[[lin((1,C)),Z],[Z,lin((-1,C))]];PH=[[lin((1,H)),Z],[Z,lin((1,H))]]
uv=sp.symbols('u0:16')
DX=[[Z,lin((uv[0],one),(uv[1],sigma))],[lin((uv[2],one),(uv[3],sigma)),Z]]
DY=[[Z,lin((uv[4],one),(uv[5],sigma))],[lin((uv[6],one),(uv[7],sigma)),Z]]
DC=[[lin((uv[8],one),(uv[9],sigma)),Z],[Z,lin((uv[10],one),(uv[11],sigma))]]
DH=[[lin((uv[12],one),(uv[13],sigma)),Z],[Z,lin((uv[14],one),(uv[15],sigma))]]
P={'x':PX,'y':PY,'c':PC,'h':PH};D={'x':DX,'y':DY,'c':DC,'h':DH}
# The ten global relations, with sigma on the YX term in CH+HC.
relations=[[(1,'xx')],[(1,'yy')],[(1,'cc')],[(1,'xy'),(1,'yx')],[(1,'xc'),(1,'cx')],[(1,'yc'),(1,'cy')],[(1,'xh'),(1,'hx')],[(1,'yh'),(1,'hy')],[(1,'ch'),(1,'hc'),(2,'syx')],[(1,'hh'),(-1,'yx')]]
dequations=[]
for terms in relations:
 mat=[[[],[]],[[],[]]]
 for co,w in terms:
  word=w[1:] if w[0]=='s' else w
  derivative=add(mm(D[word[0]],P[word[1]]),ms(mm(P[word[0]],D[word[1]]),-1))
  if w[0]=='s':derivative=mm(PS,derivative)
  mat=add(mat,ms(derivative,co))
 dequations+=equations(mat)
solution=sp.linsolve(dequations,uv);print('DERIVATIONS',solution,flush=True)
assert solution==sp.FiniteSet(tuple(uv[i] if i in [8,10,12,14] else 0 for i in range(16)))

from datetime import datetime
from hashlib import sha256
from importlib.metadata import version
BASE_INPUT=Path('data/openai-homological-counterexample-audit/cherednik-base64.json')
out=Path('data/openai-homological-counterexample-audit/cherednik-fusion-reduction-boundaries.json')
result={'date':datetime.now().astimezone().isoformat(),'agent':'/root','field':'Q',
 'backend':'qpa-rust','version':version('qpa-rust'),'sympy_version':sp.__version__,
 'inputs':{str(path):sha256(path.read_bytes()).hexdigest() for path in [BIMODULE_INPUT,BASE_INPUT]},
 'scope':'all 508 one-step simultaneous mutation Euler matrices of the 352-dimensional extension; the six-parameter triangular rank-two dual action and all its degree-minus-one derivations',
 'mutation_records':mutation_records,'rank_two_parameters':['a','b','c','d','e','g'],
 'rank_two_equations':[str(x) for x in eqs],
 'rank_two_groebner_basis':[str(x) for x in sp.groebner(eqs,a,b,c,d,e,g)],
 'derivation_parameters':[str(x) for x in uv],
 'derivation_equations':sorted(set(str(sp.factor(x)) for x in dequations)),
 'derivation_solution':[str(x) for x in next(iter(solution))]}
out.write_text(json.dumps(result,indent=2,default=int)+'\n');print(out,flush=True)
