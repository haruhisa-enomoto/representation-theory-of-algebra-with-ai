# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "python-flint==0.9.0",
#     "qpa-rust==0.2.1",
# ]
# ///
"""Verify all-characteristic finite covers for the four dimension-17 models.

Dependencies are declared in script metadata. Run with uv run --script.
QPA supplies projectives, module Hom maps, compositions and coordinates.
FLINT supplies Smith normal forms of the resulting integer matrices.
No search, randomness, or scratch input is used by this verifier.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from fractions import Fraction
import hashlib
import importlib.metadata
import json
from pathlib import Path
import sys

import qpa
from flint import fmpz_mat

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from lib.two_term_complexes_qpa import two_term_shifted_hom_dimension

OUTPUT = ROOT / 'data/brick-semibrick-bicompact/seventeen-integral-fans.json'
RAYS = [(1,0),(0,1),(-1,0),(0,-1),(1,-3),(1,-2),(2,-3),(3,-4),
        (4,-5),(1,-1),(4,-3),(3,-2),(5,-3),(2,-1)]
MODELS = [('poly',0),('poly',1),('soc',0),('split',0)]
SPECIAL = 12
FIVE_RAY = [
    [[1,0,0,0,0,1,0,1],[0,1,0,1,1,0,0,0],[0,0,1,0,1,1,0,1]],
    [[0,1,0,1,1,1,0,1],[1,1,1,1,1,0,1,0],[0,1,1,0,0,0,0,1]],
    [[0,1,0,1,1,0,1,1],[0,1,1,1,0,1,1,0],[1,1,1,0,1,1,0,1]],
    [[0,0,0,1,0,0,1,1],[0,0,0,1,1,0,1,1],[0,1,1,0,0,1,1,1]],
    [[0,1,0,0,1,0,1,1],[0,0,0,1,0,1,0,1],[0,0,0,0,1,0,0,1]],
]


def integer(value):
    value = Fraction(str(value))
    assert value.denominator == 1, value
    return int(value)


def integer_matrices(matrices):
    return [[[integer(x) for x in row] for row in matrix] for matrix in matrices]


@dataclass
class Term:
    types: list[int]
    module: object
    inclusions: list
    projections: list


@dataclass
class Complex:
    minus: Term
    plus: Term
    differential: object
    coefficients: object


class Model:
    def __init__(self, mode, parameter, prime=0):
        self.mode, self.parameter, self.prime = mode, parameter, prime
        self.field = qpa.Field.rational() if not prime else qpa.Field.prime(prime)
        arrows = [('s','s','y'),('s','r','a'),('r','r','x'),('r','r','w'),('r','r','z')]
        if mode != 'poly':
            arrows.append(('s','s','k'))
        parent = qpa.PathAlgebra(self.field, qpa.Quiver(['s','r'], arrows))
        y,a,x,w,z = [parent.generator(name) for name in ['y','a','x','w','z']]
        relations = [u*v for u in [x,w,z] for v in [x,w,z]]
        if mode == 'poly':
            k = y.pow(3)-y.pow(4).scale_left(self.field.element(parameter))
            relations.append(y.pow(5))
        else:
            k = parent.generator('k')
            zero = (y*k).scale_left(self.field.element(0))
            relations += [y.pow(3)-(y*k if mode == 'soc' else zero),
                          y*y*k, k*k, y*k-k*y]
        relations += [y*a*x-a*w, y*a*w-a*z-k*a, y*a*z+y*k*a]
        self.algebra = parent.quotient(relations)
        assert int(self.algebra.dimension()) == 17
        self.projectives = self.algebra.indecomposable_projectives()
        assert [p.dimension_vector for p in self.projectives] == [[5,8],[0,4]]
        self.zero = self.algebra.zero_module()
        source_words = [(),('y',),('y','y')] + (
            [('y',)*3,('y',)*4] if mode == 'poly' else [('k',),('y','k')])
        self.input_words = [('a',),('y','a'),('y','y','a')] + (
            [('y',)*3+('a',),('y',)*4+('a',)] if mode == 'poly'
            else [('k','a'),('y','k','a')]) + [('a','x'),('a','w'),('a','z')]
        old_words = [(),('x',),('w',),('z',)]
        self.path_lists = [[(0,v) for v in source_words]+[(1,v) for v in self.input_words],
                           [(1,v) for v in old_words]]
        self.base_hom = {}
        self.projective_determinants = []
        for index, projective in enumerate(self.projectives):
            top = projective.top_projection()
            generator = next(v for v in projective.basis_elements() if not top.image(v).is_zero)
            values, by_vertex = [], {0:[],1:[]}
            for endpoint, word in self.path_lists[index]:
                value = generator
                for letter in word:
                    value = value.act_by(self.algebra.generator(letter))
                values.append(value)
                by_vertex[endpoint].append(value)
            if not prime:
                integer_matrices(projective.arrow_matrices)
                matrix = fmpz_mat([[integer(c) for c in v.basis_coefficients] for v in values])
                determinant = int(matrix.det())
                assert abs(determinant) == 1, (index, determinant)
                self.projective_determinants.append(determinant)
            for domain in range(2):
                maps = [v.hom_from_projective() for v in by_vertex[domain]]
                assert all(h is not None for h in maps)
                if not prime:
                    for h in maps:
                        integer_matrices(h.vertex_matrices)
                self.base_hom[domain,index] = maps
        assert [len(self.base_hom[key]) for key in [(0,0),(1,0),(0,1),(1,1)]] == [5,8,0,4]
        self.scalar_algebra = qpa.PathAlgebra(self.field, qpa.Quiver(['scalar'], []))

    def term(self, types):
        module = qpa.MatrixModule.direct_sum([self.projectives[t] for t in types]) if types else self.zero
        inc = module.direct_sum_inclusions() if types else []
        proj = module.direct_sum_projections() if types else []
        if not self.prime:
            for h in inc+proj:
                integer_matrices(h.vertex_matrices)
        return Term(types, module, inc, proj)

    def homs(self, source, target):
        return [source.projections[j].compose(h).compose(target.inclusions[i])
                for j,t in enumerate(source.types) for i,s in enumerate(target.types)
                for h in self.base_hom[t,s]]

    def complex(self, ray, alternate=False):
        u, negative_v = ray
        if ray in RAYS[:4]:
            if u > 0:
                minus, plus = self.term([]), self.term([0])
            elif negative_v > 0:
                minus, plus = self.term([]), self.term([1])
            elif u < 0:
                minus, plus = self.term([0]), self.term([])
            else:
                minus, plus = self.term([1]), self.term([])
            return Complex(minus, plus, minus.module.zero_map_to(plus.module), None)
        v = -negative_v
        minus, plus = self.term([1]*v), self.term([0]*u)
        coefficients = [[[int(i==j)]+[0]*7 for j in range(v)] for i in range(u)]
        if v == u+1:
            for i in range(u):
                coefficients[i][-1][i+1] = 1
                if self.mode == 'poly' and i == 2:
                    coefficients[i][-1][4] = -self.parameter
        elif (u,v) == (1,3):
            coefficients[0][1][1] = coefficients[0][2][2] = 1
        elif u == v+1:
            for j in range(v):
                coefficients[-1][j][5+j] = 1
        elif (u,v) == (5,3):
            coefficients = json.loads(json.dumps(FIVE_RAY))
            if alternate:
                coefficients[3][0][5] = 1
        else:
            assert (u,v) == (1,1)
        differential = minus.module.zero_map_to(plus.module)
        for i in range(u):
            for j in range(v):
                entry = self.projectives[1].zero_map_to(self.projectives[0])
                for h,c in zip(self.base_hom[1,0], coefficients[i][j]):
                    if c:
                        entry = entry+h.scale(self.field.element(c))
                differential = differential+minus.projections[j].compose(entry).compose(plus.inclusions[i])
        return Complex(minus, plus, differential, coefficients)

    def integral_obstruction(self, source, target):
        hom = source.minus.module.hom_basis_with_coefficients_to(target.plus.module)
        assert hom is not None
        n = hom.dimension
        if not n:
            return {'target_rank':0, 'parameter_rank':0, 'index':1, 'nonunit_smith_entries':[]}
        canonical = self.homs(source.minus, target.plus)
        assert len(canonical) == n
        space = self.scalar_algebra.module_from_integer_matrices([n], [])
        vectors = [space.element([hom.coefficients(h)]) for h in canonical]
        coordinate_basis = space.element_space(vectors).basis_from_vectors(vectors)
        assert coordinate_basis is not None
        maps = [h.compose(target.differential) for h in self.homs(source.minus, target.minus)]
        maps += [source.differential.compose(h) for h in self.homs(source.plus, target.plus)]
        rows = []
        for h in maps:
            vector = space.element([hom.coefficients(h)])
            coordinates = coordinate_basis.coefficients(vector)
            assert coordinates is not None
            rows.append([integer(c) for c in coordinates])
        assert rows
        diagonal = fmpz_mat(rows).snf()
        pivots = [abs(int(diagonal[i,i])) for i in range(min(len(rows),n))]
        assert len(pivots) == n and all(pivots), (n,pivots)
        index = 1
        for value in pivots:
            index *= value
        return {'target_rank':n, 'parameter_rank':len(rows), 'index':index,
                'nonunit_smith_entries':[v for v in pivots if v != 1],
                'composition_matrix_sha256':hashlib.sha256(json.dumps(rows,separators=(',',':')).encode()).hexdigest()}


def all_pairs():
    pairs = [(i,i) for i in range(len(RAYS))]
    for i in range(len(RAYS)):
        j = (i+1) % len(RAYS)
        pairs += [(i,j),(j,i)]
    return pairs


def verify_model(mode, parameter):
    model = Model(mode, parameter)
    complexes = [model.complex(ray) for ray in RAYS]
    for ray,c in zip(RAYS,complexes):
        observed = tuple(a-b for a,b in zip(c.plus.module.top().dimension_vector,
                                             c.minus.module.top().dimension_vector))
        assert observed == ray
    checks = []
    for i,j in all_pairs():
        result = model.integral_obstruction(complexes[i], complexes[j])
        expected = 3 if (i,j) in [(12,12),(11,12),(12,13)] else 1
        assert result['index'] == expected, (mode,parameter,i,j,result)
        checks.append({'source':i,'target':j,'profile':'base',**result})
    alternative = model.complex(RAYS[SPECIAL], alternate=True)
    for i,j in all_pairs():
        if SPECIAL not in (i,j):
            continue
        c = alternative if i == SPECIAL else complexes[i]
        d = alternative if j == SPECIAL else complexes[j]
        result = model.integral_obstruction(c,d)
        expected = 2 if (i,j) in [(12,12),(11,12),(12,13)] else 1
        assert result['index'] == expected, (mode,parameter,i,j,result)
        checks.append({'source':i,'target':j,'profile':'alternate',**result})
    assert len(checks) == 47
    # Targeted checks of reduction at precisely the two complementary primes.
    sanity = []
    for prime in [2,3]:
        finite = Model(mode, parameter, prime)
        c = [finite.complex(ray, alternate=(prime==3 and i==SPECIAL)) for i,ray in enumerate(RAYS)]
        values = [two_term_shifted_hom_dimension(c[i].differential,c[j].differential)
                  for i,j in all_pairs()]
        assert values == [0]*42, (mode,parameter,prime,values)
        sanity.append({'prime':prime,'profile':'alternate' if prime==3 else 'base',
                       'shifted_hom_dimensions':values})
    print(f'PASS {mode} {parameter}: 47 integral maps; characteristic 2/3 sanity covers', flush=True)
    return {'mode':mode,'parameter':parameter,'projective_dimensions':[[5,8],[0,4]],
            'projective_path_basis_determinants':model.projective_determinants,
            'path_bases':model.path_lists,'input_hom_words':model.input_words,
            'base_differential_coefficients':[c.coefficients for c in complexes],
            'alternate_special_coefficients':alternative.coefficients,
            'checks':checks,'finite_field_sanity':sanity,
            'all_characteristics_covered':True}


def main():
    determinants = [u*y-v*x for (u,v),(x,y) in zip(RAYS,RAYS[1:]+RAYS[:1])]
    assert determinants == [1]*14
    slopes = [Fraction(u,-v) for u,v in RAYS[4:]]
    assert slopes == sorted(slopes)
    models = [verify_model(mode, parameter) for mode,parameter in MODELS]
    result = {'date':datetime.now().astimezone().isoformat(), 'engine':'qpa-rust',
              'qpa_version':importlib.metadata.version('qpa-rust'),
              'python_flint_version':importlib.metadata.version('python-flint'),
              'python':sys.version.split()[0], 'calculation_field':'QQ',
              'conventions':'right modules over the opposite; row actions; traversal-order paths; degrees -1,0',
              'g_vectors':RAYS,'adjacent_determinants':determinants,'models':models,
              'scope':'four integral normal models, two complementary characteristic profiles; 188 integer composition maps',
              'all_checks_passed':True,'all_characteristics_covered':True,
              'named_conjecture_counterexample':False}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(result,indent=2)+'\n')
    print(f'PASS wrote {OUTPUT.relative_to(ROOT)}', flush=True)


if __name__ == '__main__':
    main()
