"""Verify a six-module old corner and matching hereditary framing Ext data."""
import importlib.metadata
import json
import platform
from datetime import datetime
from pathlib import Path

import qpa


def main():
    field = qpa.Field.prime(7)
    coefficients = [[1,1,0,5,4,4,0,0,0], [5,2,0,2,1,0,4,0,0],
                    [6,3,6,0,6,0,0,4,0], [1,0,4,1,0,0,0,0,4]]
    points = [([0,1,3],[1,0,4]), ([1,0,1],[1,6,6]),
              ([1,4,3],[1,4,1]), ([1,4,5],[1,5,3]),
              ([1,5,4],[0,1,0]), ([1,5,5],[1,5,5])]
    arrows = [('v0','v1',f'a{i}') for i in range(3)] + [('v1','v2',f'b{i}') for i in range(3)]
    parent = qpa.PathAlgebra(field, qpa.Quiver(['v0','v1','v2'], arrows))
    paths = [parent.generator(f'a{i}')*parent.generator(f'b{j}') for i in range(3) for j in range(3)]
    relations = [sum((path.scale_left(field.element(c)) for path,c in zip(paths,row)), parent.zero())
                 for row in coefficients]
    algebra = parent.quotient(relations)
    assert int(algebra.dimension()) == 14
    old = [algebra.module_from_integer_matrices([1,1,1],
           [(f'a{i}',[[a[i]]]) for i in range(3)]+[(f'b{i}',[[b[i]]]) for i in range(3)]) for a,b in points]
    old_hom = [[len(m.hom_basis_to(n) or []) for n in old] for m in old]
    old_ext1 = [[m.ext1(n).dimension for n in old] for m in old]
    syzygies = [m.first_syzygy() for m in old]
    old_ext2 = [[m.ext1(n).dimension for n in old] for m in syzygies]
    assert old_hom == [[int(i==j) for j in range(6)] for i in range(6)]
    assert old_ext1 == [[0]*6 for _ in range(6)]
    assert old_ext2 == [[int(i!=j) for j in range(6)] for i in range(6)]
    assert [s.projective_dimension(3) for s in algebra.simple_modules()] == [2,1,0]
    old_relations = [paths[2]-paths[3], paths[2]-paths[5], paths[1]-paths[6], paths[1]-paths[7]]
    old_algebra = parent.quotient(old_relations)
    old_bits = [(1,1),(2,2),(3,5),(5,3),(4,4),(7,7)]
    special_modules = [old_algebra.module_from_integer_matrices([1,1,1],
                       [(f'a{i}',[[(a>>i)&1]]) for i in range(3)] +
                       [(f'b{i}',[[(b>>i)&1]]) for i in range(3)]) for a,b in old_bits]
    special_ext1 = [[m.ext1(n).dimension for n in special_modules] for m in special_modules]
    special_syzygies = [m.first_syzygy() for m in special_modules]
    special_ext2 = [[m.ext1(n).dimension for n in special_modules] for m in special_syzygies]
    assert special_ext1 == [[int(i+j==5) for j in range(6)] for i in range(6)]
    assert special_ext2 == [[1-int(i==j)+int(i+j==5) for j in range(6)] for i in range(6)]
    C = qpa.PathAlgebra(field, qpa.Quiver(['c0','c1'], [('c0','c1',a) for a in ('x','y','z')])).quotient([])
    identity = [[int(a==b) for b in range(6)] for a in range(6)]
    diagonal = [[a*int(a==b) for b in range(6)] for a in range(6)]
    V = [C.module_from_integer_matrices([6,6], [('x',identity), ('y',diagonal),
         ('z',[[int(a==i and b!=i) for b in range(6)] for a in range(6)])]) for i in range(6)]
    R = [C.module_from_integer_matrices([1,1], [('x',[[1]]), ('y',[[j]])]) for j in range(6)]
    Z, specs = [], []
    for j in range(6):
        x = [[1,0],[0,1],[0,0],[0,0],[0,0]] + [[0,0] for _ in range(4)]
        y = [[j,0],[0,j],[0,0],[1,0],[0,1]] + [[0,0] for _ in range(4)]
        z = [[0,0],[0,0],[1,0],[0,1],[0,0]] + [[0,0] for _ in range(4)]
        Z.append(C.module_from_integer_matrices([9,2], [('x',x),('y',y),('z',z)]))
        specs.append({'x':x,'y':y,'z':z})
    r_hom = [[len(v.hom_basis_to(r) or []) for r in R] for v in V]
    r_ext = [[v.ext1(r).dimension for r in R] for v in V]
    z_hom = [[len(v.hom_basis_to(z) or []) for z in Z] for v in V]
    z_ext = [[v.ext1(z).dimension for z in Z] for v in V]
    assert r_hom == old_hom
    assert r_ext == [[6+int(i==j) for j in range(6)] for i in range(6)]
    assert z_hom == [[31-int(i==j) for j in range(6)] for i in range(6)]
    assert z_ext == old_ext2
    assert [[z_hom[i][j]+r_ext[i][j] for j in range(6)] for i in range(6)] == [[37]*6 for _ in range(6)]
    head_x = [0,1,0,2,3,3,3,6,4]
    head_y = [0,0,5,1,4,1,1,0,4]
    head_values = [[sum(c*x*y for c,(x,y) in zip(row,[(x,y) for x in a for y in b])) % 7
                    for a,b in points] for row in (head_x,head_y)]
    assert all(head_values[0])
    assert all(head_values[1][j] == j*head_values[0][j] % 7 for j in range(6))
    result = {'date':datetime.now().astimezone().isoformat(), 'agent':'/root',
              'command':'uv run python experiments/boundedness-counterexample/wild-framing-compatible-ext-data.py',
              'engine':'qpa-rust', 'engine_version':importlib.metadata.version('qpa-rust'),
              'python_version':platform.python_version(), 'field':'GF(7)',
              'conventions':'Right modules; row action; relation coordinates a_i*b_j in lexicographic order',
              'old_relation_coefficients':coefficients, 'old_points':points,
              'old_algebra_dimension':14, 'old_algebra_rank':3, 'old_global_dimension':2,
              'old_hom':old_hom, 'old_ext1':old_ext1, 'old_ext2':old_ext2,
              'previous_special_source_ext1':special_ext1, 'previous_special_source_ext2':special_ext2,
              'frame_parameters':list(range(6)), 'target_Z_dimension':[9,2], 'target_Z_matrices':specs,
              'frame_to_R_hom':r_hom, 'frame_to_R_ext1':r_ext,
              'frame_to_Z_hom':z_hom, 'frame_to_Z_ext1':z_ext,
              'projective_head_x_coefficients':head_x, 'projective_head_y_coefficients':head_y,
              'projective_head_evaluations':head_values,
              'matching_triangle_dimensions':True, 'connecting_bimodule_constructed':False,
              'realization_audit':{'status':'excluded', 'evidence_status':'proved/agent',
                  'reason':'Natural first-Ext gate gives self-Ext1 dimension at least 37-7=30',
                  'note':'threads/boundedness-counterexample/notes/2026-09-13-183406-natural-first-ext-gates-and-hereditary-framing-exclusion.md'},
              'boundedness_counterexample':False, 'all_checks_passed':True}
    output = Path('data/boundedness-counterexample/wild-framing-compatible-ext-data.json')
    output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'output':str(output),'all_checks_passed':True,
                      'connecting_bimodule_constructed':False}),flush=True)


if __name__ == '__main__':
    main()
