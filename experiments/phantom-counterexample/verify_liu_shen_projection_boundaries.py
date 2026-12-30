"""Verify the finite inputs to the Liu--Shen projection obstruction note.

All algebra, module, Hom, and Ext operations use the source-faithful QPA
binding, over Q. Polynomial arithmetic only evaluates the proved graded
Euler and projection formulas. Run from the repository root with uv run.
"""
from __future__ import annotations

import argparse
from collections import Counter
from importlib.metadata import version
import json
from pathlib import Path

import qpa


# Liu--Shen, arXiv:2609.27191v1, source/draft5.tex, lines 167--298.
# A relation term (coefficient,j,i) denotes the paper's b_j a_i.
RELATIONS = [
    [(-1,1,1),(2,1,2),(1,2,1),(-2,2,2),(2,3,3),(2,4,3)],
    [(2,1,2),(1,2,1),(-3,2,2),(-2,3,3)],
    [(-1,1,3),(2,2,3)],
    [(-2,1,4),(-2,3,1),(1,3,2),(1,4,2),(-2,5,3)],
    [(1,1,4),(-1,2,4),(-2,3,1),(1,3,2),(-2,5,3)],
    [(1,1,4),(-2,3,1),(-2,4,1),(1,4,2)],
    [(2,3,4),(-1,4,4),(1,5,1),(1,5,2)],
]
RAW = {
    'E': {
        'degrees': [[1,0,2],[0,1],[0]],
        'a': [[[0,1,0],[-1,0,0]], [[0,1,0],[-2,0,0]],
              [[0,0,0],[0,0,0]], [[-2,0,0],[0,0,2]]],
        'b': [[[-1,0]],[[-1,0]],[[0,-1]],[[0,-2]],[[0,0]]],
    },
    'F': {
        'degrees': [[0],[0],[0]],
        'a': [[[-2]],[[-1]],[[0]],[[0]]],
        'b': [[[-1]],[[-2]],[[0]],[[0]],[[0]]],
    },
    'G': {
        'degrees': [[0],[0,1],[1,0,0,-1]],
        'a': [[[-2],[0]],[[0],[0]],[[0],[-1]],[[0],[0]]],
        'b': [[[0,2],[1,0],[0,0],[0,0]],
              [[0,1],[1,0],[1,0],[0,0]],
              [[0,0],[0,1],[0,1],[1,0]],
              [[0,0],[0,-1],[0,-2],[-1,0]],
              [[0,0],[0,0],[0,0],[0,-2]]],
    },
}
A_WEIGHTS = [0,0,1,-1]
B_WEIGHTS = [0,0,-1,-1,-2]
R_WEIGHTS = [0,0,1,-1,-1,-1,-2]


def build():
    field = qpa.Field.rational()
    quiver = qpa.Quiver(['1','2','3'],
        [('1','2',f'a{i}') for i in range(1,5)] +
        [('2','3',f'b{j}') for j in range(1,6)])
    path_algebra = qpa.PathAlgebra(field, quiver)
    relations = []
    for terms in RELATIONS:
        row = [(path_algebra.generator(f'a{i}') *
                path_algebra.generator(f'b{j}')).scale_left(field.element(c))
               for c,j,i in terms]
        relation = row[0]
        for term in row[1:]:
            relation = relation + term
        relations.append(relation)
    algebra = path_algebra.quotient(relations)
    modules = {}
    for name, raw in RAW.items():
        matrices = [(f'{prefix}{i+1}', [list(row) for row in zip(*matrix)])
                    for prefix in ('a','b')
                    for i,matrix in enumerate(raw[prefix])]
        modules[name] = algebra.module_from_integer_matrices(
            list(map(len, raw['degrees'])), matrices)
    modules['H'] = algebra.module_from_integer_matrices([1,1,1],
        [(f'a{i+1}',[[v]]) for i,v in enumerate([1,1,0,0])] +
        [(f'b{i+1}',[[v]]) for i,v in enumerate([1,1,0,0,0])])
    modules['C'] = algebra.module_from_integer_matrices([2,1,0],
        [('a1',[[1],[0]]),('a2',[[2],[0]]),
         ('a3',[[0],[0]]),('a4',[[0],[1]])])
    modules.update({f'S{i+1}': X for i,X in enumerate(algebra.simple_modules())})
    modules.update({f'P{i+1}': X for i,X in enumerate(algebra.indecomposable_projectives())})
    return algebra, modules


def polynomial_product(*polynomials):
    result = {0: 1}
    for polynomial in polynomials:
        next_result = Counter()
        for i,a in result.items():
            for j,b in polynomial.items():
                next_result[i+j] += a*b
        result = {i:a for i,a in next_result.items() if a}
    return result


def graded_euler(source, target):
    """Euler character from the paper's length-two bimodule resolution."""
    result = Counter()
    for v in range(3):
        for x in source[v]:
            for y in target[v]:
                result[y-x] += 1
    for s,t,weights,sign in [(0,1,A_WEIGHTS,-1), (1,2,B_WEIGHTS,-1),
                             (0,2,R_WEIGHTS,1)]:
        for w in weights:
            for x in source[s]:
                for y in target[t]:
                    result[y-x-w] += sign
    return {i:a for i,a in result.items() if a}


def verify():
    algebra, modules = build()
    assert int(algebra.dimension()) == 25
    table = {}
    syzygies = {}

    def ext(x, y):
        key = f'{x},{y}'
        if key not in table:
            X, Y = modules[x], modules[y]
            if x not in syzygies:
                syzygies[x] = X.first_syzygy()
            table[key] = [len(X.hom_basis_to(Y) or []), X.ext1(Y).dimension,
                          syzygies[x].ext1(Y).dimension]
        return table[key]

    simple_projective_dimensions = [modules[f'S{i}'].projective_dimension(3)
                                    for i in (1,2,3)]
    assert simple_projective_dimensions == [2,1,0]
    for x in ('E','F','G'):
        for y in ('E','F','G'):
            expected = ([1,0,0] if x == y else
                        [0,0,{('E','F'):5,('E','G'):31,('F','G'):7}.get((x,y),0)])
            assert ext(x,y) == expected, (x,y,ext(x,y))

    # Endpoint purity is the hypothesis of the projection calculation.
    simple_to_exceptional = [[2,4,21],[3,4,18],[1,1,4]]
    exceptional_to_simple = [[3,10,12],[1,3,3],[1,2,1]]
    exceptional_to_projective = [[119,50,12],[28,12,3],[6,3,1]]
    for i in range(3):
        for j,name in enumerate(('E','F','G')):
            expected = [0,0,0]
            expected[2-i] = simple_to_exceptional[i][j]
            assert ext(f'S{i+1}',name) == expected
            expected = [0,0,0]
            expected[i] = exceptional_to_simple[j][i]
            assert ext(name,f'S{i+1}') == expected
            assert ext(f'P{i+1}',name) == [len(RAW[name]['degrees'][i]),0,0]
            assert ext(name,f'P{i+1}') == [0,0,exceptional_to_projective[j][i]]

    h_to_e = modules['H'].hom_basis_to(modules['E'])[0]
    assert h_to_e.is_injective
    assert h_to_e.cokernel().isomorphic_to(modules['C'])
    assert ext('H','H') == [1,0,0]
    assert ext('C','C') == [1,4,0]
    expected_c = {
        'C,E':[0,0,1], 'C,F':[0,0,4], 'C,G':[0,0,24],
        'E,C':[1,5,0], 'F,C':[0,1,0], 'G,C':[0,0,0],
        'H,E':[1,1,0], 'E,H':[0,0,5],
        'H,F':[0,0,1], 'F,H':[0,0,1],
        'H,G':[0,0,7], 'G,H':[0,0,0],
    }
    for pair,expected in expected_c.items():
        assert ext(*pair.split(',')) == expected, pair

    # These are arithmetic evaluations of the degeneration proved in the note.
    profiles = {}
    for prefix in ('S','P'):
        for i in range(3):
            name = f'{prefix}{i+1}'
            left = [sum(ext(name,e)) for e in ('E','F','G')]
            right = [sum(ext(e,name)) for e in ('E','F','G')]
            profiles[name] = [1,
                sum(a*b for a,b in zip(left,right)),
                left[0]*5*right[1]+left[0]*31*right[2]+left[1]*7*right[2],
                left[0]*5*7*right[2]]
            h0,h1,h2,h3 = profiles[name]
            assert h0-h1+h2-h3 == 0
            assert 4*h2 < h1*h1
    assert profiles == {'S1':[1,31,100,70], 'S2':[1,78,287,210],
                        'S3':[1,19,53,35], 'P1':[1,391,1020,630],
                        'P2':[1,118,327,210], 'P3':[1,19,53,35]}
    profiles['C'] = [1, ext('C','C')[1]+ext('C','E')[2]*ext('E','C')[0],
                     ext('C','E')[2]*ext('E','C')[1]+ext('C','F')[2]*ext('F','C')[1],
                     ext('C','E')[2]*ext('E','F')[2]*ext('F','C')[1]]
    assert profiles['C'] == [1,5,9,5]
    profiles['H'] = profiles['C'][:]

    f_ef = graded_euler(RAW['E']['degrees'], RAW['F']['degrees'])
    f_fg = graded_euler(RAW['F']['degrees'], RAW['G']['degrees'])
    weight_zero_top = []
    top_characters = {}
    for i in range(3):
        simple_degrees = [[0] if j==i else [] for j in range(3)]
        left = {w:(-1)**(2-i)*n for w,n in
                graded_euler(simple_degrees,RAW['E']['degrees']).items()}
        right = {w:(-1)**i*n for w,n in
                 graded_euler(RAW['G']['degrees'],simple_degrees).items()}
        top = polynomial_product(left,f_ef,f_fg,right)
        assert all(n>0 for n in top.values())
        assert sum(top.values()) == profiles[f'S{i+1}'][3]
        top_characters[f'S{i+1}'] = dict(sorted(top.items()))
        weight_zero_top.append(top.get(0,0))
    assert weight_zero_top == [20,52,11]
    assert f_ef[0] == 2

    return {
        'schema':1, 'source':'arXiv:2609.27191v1',
        'backend':{'name':'qpa-rust Python binding','version':version('qpa-rust')},
        'field':'Q',
        'conventions':'Paper-left column modules encoded as QPA right row modules; traversal-order paths a_i*b_j; transpose arrow matrices.',
        'algebra_dimension':25, 'simple_projective_dimensions':simple_projective_dimensions,
        'ext_dimensions_0_1_2':table,
        'derived_projection_profiles_from_proved_formula':profiles,
        'projected_simple_ext3_characters':top_characters,
        'weight_zero_positive_self_hom_dimensions':{'degree3_simples':weight_zero_top,'degree1_H':2},
        'cokernel_H_to_E_is_C':True,
        'scope':'Exact rational finite module computations; extension to characteristic zero and conclusions about projections use the proofs in the linked note.',
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path,
                        default=Path('data/phantom-counterexample/liu-shen-projection-boundaries.json'))
    args = parser.parse_args()
    certificate = verify()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(certificate,indent=2,sort_keys=True)+'\n')
    print(json.dumps({'status':'passed','certificate':str(args.output),
                      'checked_ext_pairs':len(certificate['ext_dimensions_0_1_2']),
                      'projection_profiles':certificate['derived_projection_profiles_from_proved_formula']},indent=2))


if __name__ == '__main__':
    main()
