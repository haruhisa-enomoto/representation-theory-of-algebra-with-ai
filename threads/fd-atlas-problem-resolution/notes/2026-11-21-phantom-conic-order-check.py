"""Exact elementary-transform endomorphisms for four horizontal sections."""
import sympy as sp
from itertools import combinations

x, y, z, s, t, normal = sp.symbols("x y z s t normal")
linear = (s, t, s-t, s+t)
b = sp.symbols("b0:4")
d = sp.symbols("d0:4")
params = b + d
conic = x*z-y*y


def chord(i, j):
    poly = sp.Poly(linear[i]*linear[j], s, t)
    return sum(poly.coeff_monomial(mon)*v for mon,v in zip((s*s,s*t,t*t),(x,y,z)))


pencil = chord(0,1)*chord(2,3)
def entry(i,j):
    if i == j:
        return d[i]*conic + b[i]*pencil
    others = [k for k in range(4) if k not in (i,j)]
    return b[i]*chord(j, others[0])*chord(j, others[1])


numerator = sp.Matrix(4,4,entry)
row = sp.Matrix([[f.subs({s:1,t:y}) for f in linear]])
kernel = sp.Matrix.vstack(-row[:,1:], sp.eye(3))
local = numerator.subs({x:1,z:y*y+normal})
equations = [sum(b)]
for coefficient in row*local.diff(normal).subs(normal,0)*kernel:
    equations.extend(sp.Poly(coefficient,y).all_coeffs())
solutions = sp.linear_eq_to_matrix(equations,params)[0].nullspace()
assert len(solutions) == 4
point = {x:1,y:0,z:2}
basis = [(numerator.subs(dict(zip(params,sol))).subs(point)/conic.subs(point)) for sol in solutions]
assert sp.Matrix.hstack(*(m.reshape(16,1) for m in basis)).rank()==4
gram = sp.Matrix([[(a*c).trace() for c in basis] for a in basis])
some_noncommute = any(a*c!=c*a for a,c in combinations(basis,2))
print("parameter basis", [list(v) for v in solutions])
print("trace Gram",gram.tolist(),"det",gram.det(),"noncommutative",some_noncommute)
assert gram.det() and some_noncommute
