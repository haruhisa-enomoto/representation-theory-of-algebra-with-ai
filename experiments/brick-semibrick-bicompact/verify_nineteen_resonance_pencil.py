"""Exact finite-field sanity checks for the symbolic dimension-(9,6) pencil.

This does not infer arbitrary-characteristic stability from samples.
The constructing note proves relations, Hom formula and stability uniformly.
"""
from datetime import datetime
import importlib.metadata
import json
from pathlib import Path
import sys

import qpa

ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / 'data/brick-semibrick-bicompact/nineteen-resonance-pencil.json'
CASES = [(3,2,0,0,0),(3,2,1,2,1),
         (7,3,0,0,0),(7,3,2,4,1),(7,5,0,0,0),(7,5,2,4,1)]


def zero(rows, columns):
    return [[0]*columns for _ in range(rows)]


def verify_case(prime,h,u,v,ell):
    field = qpa.Field.prime(prime)
    assert (h*h-h+1) % prime == 0
    parent = qpa.PathAlgebra(field, qpa.Quiver(['s','r'],[
        ('s','s','y'),('s','r','a'),('r','r','x'),('r','r','w'),('r','r','z')]))
    y,a,x,w,z = [parent.generator(name) for name in ['y','a','x','w','z']]
    def scale(element, coefficient):
        return element.scale_left(field.element(coefficient))
    relations = [y.pow(6)] + [r*s for r in [x,w,z] for s in [x,w,z]]
    relations += [y*a*x-a*w-y.pow(3)*a-scale(y.pow(4)*a,u)-scale(y.pow(5)*a,v),
                  y*a*w-a*z-scale(y.pow(4)*a,h-1)-scale(y.pow(5)*a,ell-u),
                  y*a*z+scale(y.pow(5)*a,h)]
    algebra = parent.quotient(relations)
    assert int(algebra.dimension()) == 19
    assert [p.dimension_vector for p in algebra.indecomposable_projectives()] == [[6,9],[0,4]]
    Y = zero(9,9)
    for i in range(5):
        Y[i][i+1] = 1
    Y[6][7] = Y[7][8] = 1
    X,W,Z = zero(6,6),zero(6,6),zero(6,6)
    X[0][2],X[0][3],X[0][4] = 1,u,v
    X[1][3],X[1][4],X[5][4] = h,ell,h
    W[0][3],W[0][4],W[1][4] = h-1,ell-u,-1
    Z[0][4] = -h
    A = ((1-h)*ell-u) % prime
    modules, arrows = [],[]
    for parameter in range(prime):
        F = zero(9,6)
        for i in range(1,6):
            F[i][i-1] = 1
        F[6][0],F[6][1] = -1,-A
        F[7][1],F[7][2],F[8][5] = -h,-parameter,1
        module = algebra.module_from_integer_matrices(
            [9,6],[('y',Y),('a',F),('x',X),('w',W),('z',Z)])
        assert module.dimension_vector == [9,6]
        modules.append(module)
        arrows.append(F)
    invariants = [(t*(t-A)*(t-A)) % prime for t in range(prime)]
    table = [[int(m.hom_dimension_to(n)) for n in modules] for m in modules]
    expected = [[int(a==b) for b in invariants] for a in invariants]
    assert table == expected, (prime,h,u,v,ell,table,expected)
    assert all(table[i][i] == 1 for i in range(prime))
    print(f'PASS F{prime}, h={h}, (u,v,ell)={u,v,ell}: Hom formula',flush=True)
    return {'prime':prime,'h':h,'higher_coefficients':[u,v,ell],
            'A':A,'parameters':list(range(prime)), 'cubic_invariants':invariants,
            'hom_dimensions':table, 'source_y':Y,'old_x':X,'old_w':W,'old_z':Z,
            'arrow_matrices':arrows}


def main():
    result = {'date':datetime.now().astimezone().isoformat(),'engine':'qpa-rust',
              'qpa_version':importlib.metadata.version('qpa-rust'),
              'python':sys.version.split()[0],
              'conventions':'right modules over the opposite; row actions; traversal-order paths',
              'scope':'six specified algebras over F3/F7; 34 modules and 214 ordered Hom spaces',
              'cases':[verify_case(*case) for case in CASES],
              'stability':'proved symbolically in the constructing note, not tested by field sampling',
              'all_checks_passed':True,'named_conjecture_counterexample':False}
    OUTPUT.parent.mkdir(parents=True,exist_ok=True)
    OUTPUT.write_text(json.dumps(result,indent=2)+'\n')
    print(f'PASS wrote {OUTPUT.relative_to(ROOT)}',flush=True)


if __name__ == '__main__':
    main()
