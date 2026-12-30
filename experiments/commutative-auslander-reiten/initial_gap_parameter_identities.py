"""Check the scalar identities for the positive initial Betti-gap construction.

This experiment uses exact rational functions in SymPy. It does not perform
algebra or module operations, and a passing run is not an all-degree module
certificate. The all-degree argument is in the accompanying research note.
"""
import sympy as s
q,P,L=s.symbols('q P L')
def simp(x):return s.factor(x)
class J:
 def __init__(self,e,a,b=0):self.e=e;self.a=simp(a);self.b=simp(b)
 def __mul__(self,o):
  if not isinstance(o,J):o=J(0,o)
  return J(self.e+o.e,self.a*o.a,self.a*o.b+self.b*o.a)
 __rmul__=__mul__
 def __truediv__(self,o):
  if not isinstance(o,J):o=J(0,o)
  return J(self.e-o.e,self.a/o.a,(self.b*o.a-self.a*o.b)/o.a**2)
 def __add__(self,o):
  if not isinstance(o,J):o=J(0,o)
  if self.e>o.e:return o+self
  if self.e==o.e:
   a=simp(self.a+o.a)
   if a==0:raise RuntimeError('leading cancellation')
   return J(self.e,a,self.b+o.b)
  return J(self.e,self.a,self.b+(o.a if o.e==self.e+1 else 0))
 __radd__=__add__
 def __neg__(self):return J(self.e,-self.a,-self.b)
 def __sub__(self,o):return self+-o
 def __rsub__(self,o):return -self+o
 def __repr__(self):return str((self.e,self.a,self.b))
def step(p,q,r,l,z):
 u=[1-a/s.Integer(2) for a in z];v=[1-a for a in z];w=[1+a/s.Integer(2) for a in z];hh=[1+a for a in z]
 dd=[u[2]*v[1]+q,u[0]*v[2]+r,u[1]*v[0]+p]
 aa=[(-w[0]*v[1]-hh[0]*p*q/l)/dd[0],(-w[1]*v[2]-hh[1]*q*r/l)/dd[1],(-w[2]*v[0]-hh[2]*p*r/l)/dd[2]]
 bb=[(w[0]*l/p-u[2]*hh[0])/dd[0],(w[1]*l/q-u[0]*hh[1])/dd[1],(w[2]*l/r-u[1]*hh[2])/dd[2]]
 return p*aa[1]*bb[0],q*aa[2]*bb[1],r*aa[0]*bb[2],l*aa[0]*aa[1]*aa[2]
a=step(J(0,2,P),J(0,q),J(-1,1),J(0,s.Rational(12,7)*q,L),[0,3,5])
b=step(*a,[0,-3,-5])

# Exact rational identities for the first two Laurent coefficients.
qp=(2*q-14)/(1-3*q)
scale=-80/(19*(3*q-1))
pp=4*(490*L-420*P*q+3312*q*q+7251*q)/(361*q*(3*q-1))
lp=s.Rational(4,49)*qp*pp
checks={
 'even_p_leading':b[0].a-2,
 'even_q_leading':b[1].a-qp,
 'even_r_scale':b[2].a-scale,
 'even_l_leading':b[3].a-s.Rational(12,7)*qp,
 'P_recurrence':scale*b[0].b-pp,
 'L_recurrence':scale*(b[3].b-s.Rational(12,7)*b[1].b)-lp,
 'P_reduction':pp.subs(L,s.Rational(4,49)*q*P)-(-1520*P+13248*q+29004)/(361*(3*q-1)),
 'odd_p_leading':a[0].a+(4*q+7)/(q+3),
 'odd_q_leading':a[1].a+s.Rational(4,3),
 'odd_r_scale':a[2].a-5/(3*(q+3)),
 'odd_l_scale':a[3].a-140/(9*(q+3)),
}
for name,value in checks.items():
 assert s.cancel(value)==0,name
rho=s.Rational(80,19);AA=s.Rational(159,38);BB=s.Rational(22200,133)
assert AA*(8-rho)==s.Rational(5724,361)
assert BB*(-5-rho)==-s.Rational(555000,361)
assert AA+BB==s.Rational(45513,266)
assert 45513%19==8 and 80%19==4
# A changed inhomogeneous coefficient must fail the identity.
assert s.cancel(scale*b[0].b-(pp+1))!=0
import json
print(json.dumps({'status':'pass','field':'Q(q,P,L)','sympy_version':s.__version__,
 'verified_identities':list(checks),'closed_form_checks':4,
 'negative_control':'P recurrence shifted by 1 rejected',
 'scope':'scalar rational identities and first-order Laurent expansion; no native module computation'},indent=2))
