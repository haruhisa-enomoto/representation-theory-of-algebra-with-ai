# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "python-flint==0.9.0",
#     "qpa-rust==0.2.1",
# ]
# ///
"""Integral skeletons and primitive extensions for two dimension-19 cores.

Run with uv run --script. QPA owns all algebra/module operations; FLINT
computes integer Smith forms. A rank-one extension lemma supplies two rays.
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
from lib.two_term_complexes_qpa import (
    two_term_extension_differential,
    two_term_shifted_hom_dimension,
    two_term_shifted_hom_presentation,
)

OUTPUT = ROOT / 'data/brick-semibrick-bicompact/unit-nineteen-integral-fans.json'
RAYS = [(1,0),(0,1),(-1,0),(0,-1),(1,-3),(1,-2),(2,-3),(3,-4),
        (4,-5),(5,-6),(1,-1),(4,-3),(3,-2),(2,-1)]
# (source complex, target complex): (source summand, target summand, input basis index)
EXTENSIONS = {(7,8):(0,2,3), (12,13):(0,1,7)}


def integer(value):
    rational = Fraction(str(value))
    assert rational.denominator == 1, rational
    return int(rational)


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


class Core:
    def __init__(self, coefficient, prime=0):
        assert coefficient in [0,1]
        self.coefficient, self.prime = coefficient, prime
        self.field = qpa.Field.prime(prime) if prime else qpa.Field.rational()
        arrows = [('s','s','y'),('s','r','a'),('r','r','x'),('r','r','w'),('r','r','z')]
        if not coefficient:
            arrows.append(('s','s','k'))
        parent = qpa.PathAlgebra(self.field, qpa.Quiver(['s','r'], arrows))
        y,a,x,w,z = [parent.generator(name) for name in ['y','a','x','w','z']]
        relations = [u*v for u in [x,w,z] for v in [x,w,z]]
        if coefficient:
            k = y.pow(3)
            relations.append(y.pow(6))
        else:
            k = parent.generator('k')
            relations += [y.pow(3), k*k, y*k-k*y]
        relations += [y*a*x-a*w, y*a*w-a*z-k*a, y*a*z+y*k*a]
        self.algebra = parent.quotient(relations)
        self.projectives = self.algebra.indecomposable_projectives()
        self.zero = self.algebra.zero_module()
        assert int(self.algebra.dimension()) == 19
        assert [p.dimension_vector for p in self.projectives] == [[6,9],[0,4]]
        source_words = [(),('y',),('y','y')] + (
            [('y',)*3,('y',)*4,('y',)*5] if coefficient
            else [('k',),('y','k'),('y','y','k')])
        self.input_words = [word+('a',) for word in source_words]+[('a','x'),('a','w'),('a','z')]
        self.path_lists = [[(0,w) for w in source_words]+[(1,w) for w in self.input_words],
                           [(1,w) for w in [(),('x',),('w',),('z',)]]]
        self.base_hom = {}
        self.path_determinants = []
        for index,p in enumerate(self.projectives):
            top = p.top_projection()
            generator = next(v for v in p.basis_elements() if not top.image(v).is_zero)
            values, by_vertex = [], {0:[],1:[]}
            for endpoint,word in self.path_lists[index]:
                value = generator
                for letter in word:
                    value = value.act_by(self.algebra.generator(letter))
                values.append(value)
                by_vertex[endpoint].append(value)
            if not prime:
                for matrix in p.arrow_matrices:
                    for row in matrix:
                        for c in row:
                            integer(c)
                determinant = int(fmpz_mat([[integer(c) for c in v.basis_coefficients] for v in values]).det())
                assert abs(determinant) == 1
                self.path_determinants.append(determinant)
            for domain in range(2):
                maps = [v.hom_from_projective() for v in by_vertex[domain]]
                assert all(h is not None for h in maps)
                if not prime:
                    for h in maps:
                        for matrix in h.vertex_matrices:
                            for row in matrix:
                                for c in row:
                                    integer(c)
                self.base_hom[domain,index] = maps
        assert [len(self.base_hom[key]) for key in [(0,0),(1,0),(0,1),(1,1)]] == [6,9,0,4]

    def term(self, types):
        module = qpa.MatrixModule.direct_sum([self.projectives[t] for t in types]) if types else self.zero
        return Term(types, module, module.direct_sum_inclusions() if types else [],
                    module.direct_sum_projections() if types else [])

    def homs(self, source, target):
        return [source.projections[j].compose(h).compose(target.inclusions[i])
                for j,t in enumerate(source.types) for i,s in enumerate(target.types)
                for h in self.base_hom[t,s]]

    def complex(self, ray):
        u,negative_v = ray
        if ray in RAYS[:4]:
            if u > 0:
                minus,plus = self.term([]),self.term([0])
            elif negative_v > 0:
                minus,plus = self.term([]),self.term([1])
            elif u < 0:
                minus,plus = self.term([0]),self.term([])
            else:
                minus,plus = self.term([1]),self.term([])
            return Complex(minus,plus,minus.module.zero_map_to(plus.module),None)
        v = -negative_v
        minus,plus = self.term([1]*v),self.term([0]*u)
        coefficients = [[[int(i==j)]+[0]*8 for j in range(v)] for i in range(u)]
        if v == u+1:
            for i in range(u):
                coefficients[i][-1][i+1] = 1
        elif (u,v) == (1,3):
            coefficients[0][1][1] = coefficients[0][2][2] = 1
        elif u == v+1:
            for j in range(v):
                coefficients[-1][j][6+j] = 1
        else:
            assert (u,v) == (1,1)
        differential = minus.module.zero_map_to(plus.module)
        for i in range(u):
            for j in range(v):
                entry = self.projectives[1].zero_map_to(self.projectives[0])
                for h,c in zip(self.base_hom[1,0],coefficients[i][j]):
                    if c:
                        entry = entry+h.scale(self.field.element(c))
                differential = differential+minus.projections[j].compose(entry).compose(plus.inclusions[i])
        return Complex(minus,plus,differential,coefficients)

    def presentation(self, source, target):
        result = two_term_shifted_hom_presentation(
            source.differential,target.differential,
            hom_basis=self.homs(source.minus,target.plus),
            lower_basis=self.homs(source.minus,target.minus),
            upper_basis=self.homs(source.plus,target.plus),
        )
        return result.basis,[[integer(c) for c in row] for row in result.boundary_rows]

    def representative(self, source, target, specification):
        j,i,path = specification
        return source.minus.projections[j].compose(self.base_hom[1,0][path]).compose(target.plus.inclusions[i])


def smith_record(rows, n):
    pivots = []
    if n and rows:
        diagonal = fmpz_mat(rows).snf()
        pivots = [abs(int(diagonal[i,i])) for i in range(min(len(rows),n))]
    return {'target_rank':n,'parameter_rank':len(rows),
            'free_cokernel_rank':n-sum(v!=0 for v in pivots),
            'nonunit_smith_entries':[v for v in pivots if v>1],
            'matrix_sha256':hashlib.sha256(json.dumps(rows,separators=(',',':')).encode()).hexdigest()}


def pairs():
    result = [(i,i) for i in range(len(RAYS))]
    for i in range(len(RAYS)):
        j = (i+1)%len(RAYS)
        result += [(i,j),(j,i)]
    return result


def verify_core(coefficient):
    core = Core(coefficient)
    complexes = [core.complex(ray) for ray in RAYS]
    checks,extensions = [],[]
    for i,j in pairs():
        basis,rows = core.presentation(complexes[i],complexes[j])
        record = smith_record(rows,len(basis))
        assert record['nonunit_smith_entries'] == [], (coefficient,i,j,record)
        assert record['free_cokernel_rank'] == int((i,j) in EXTENSIONS), (coefficient,i,j,record)
        checks.append({'source':i,'target':j,**record})
        if (i,j) in EXTENSIONS:
            source_slot,target_slot,path = EXTENSIONS[i,j]
            coordinate = (source_slot*len(complexes[j].plus.types)+target_slot)*9+path
            unit = [int(k==coordinate) for k in range(len(basis))]
            augmented = smith_record(rows+[unit],len(basis))
            assert augmented['free_cokernel_rank'] == 0
            assert augmented['nonunit_smith_entries'] == []
            f = core.representative(complexes[i],complexes[j],EXTENSIONS[i,j])
            assert f.vertex_matrices == basis[coordinate].vertex_matrices
            extensions.append({'source':i,'target':j,'representative':EXTENSIONS[i,j],
                               'input_word':core.input_words[path],
                               'g_vector':[a+b for a,b in zip(RAYS[i],RAYS[j])],
                               'augmented_presentation':augmented})
    assert len(checks) == 42 and len(extensions) == 2
    sanity = []
    for prime in [2,3]:
        finite = Core(coefficient,prime)
        c = [finite.complex(ray) for ray in RAYS]
        tests = []
        for (i,j),specification in EXTENSIONS.items():
            f = finite.representative(c[i],c[j],specification)
            e = two_term_extension_differential(c[i].differential,c[j].differential,f)
            values = [two_term_shifted_hom_dimension(a,b) for a,b in [
                (e,e),(c[i].differential,e),(e,c[i].differential),
                (c[j].differential,e),(e,c[j].differential)]]
            assert values == [0]*5, (coefficient,prime,i,j,values)
            tests.append({'endpoints':[i,j],'self_and_compatibility_dimensions':values})
        sanity.append({'prime':prime,'extensions':tests})
    print(f'PASS core {coefficient}: 42 skeleton maps, 2 primitive augmentations, extension sanity checks',flush=True)
    return {'coefficient':coefficient,'path_bases':core.path_lists,
            'projective_path_basis_determinants':core.path_determinants,
            'projective_dimensions':[[6,9],[0,4]],
            'differential_coefficients':[c.coefficients for c in complexes],
            'skeleton_checks':checks,'extensions':extensions,'finite_field_sanity':sanity}


def main():
    completed = []
    for i,ray in enumerate(RAYS):
        completed.append(ray)
        if (i,i+1) in EXTENSIONS:
            completed.append(tuple(a+b for a,b in zip(ray,RAYS[i+1])))
    assert len(completed) == 16
    determinants = [u*y-v*x for (u,v),(x,y) in zip(completed,completed[1:]+completed[:1])]
    assert determinants == [1]*16
    assert [Fraction(u,-v) for u,v in completed[4:]] == sorted(Fraction(u,-v) for u,v in completed[4:])
    result = {'date':datetime.now().astimezone().isoformat(),
              'engine':'qpa-rust','qpa_version':importlib.metadata.version('qpa-rust'),
              'python_flint_version':importlib.metadata.version('python-flint'),
              'python':sys.version.split()[0],
              'conventions':'right modules over the opposite; row actions; traversal-order paths; degrees -1,0',
              'calculation_field':'QQ with universal integral projective bases',
              'skeleton_g_vectors':RAYS,'completed_g_vectors':completed,
              'adjacent_determinants':determinants,
              'cores':[verify_core(a) for a in [0,1]],
              'scope':'two graded cores; 84 skeleton matrices and four primitive augmentations',
              'all_checks_passed':True,
              'all_characteristic_cover_uses':'rank-one extension lemma and projective base change',
              'named_conjecture_resolved':False}
    OUTPUT.parent.mkdir(parents=True,exist_ok=True)
    OUTPUT.write_text(json.dumps(result,indent=2)+'\n')
    print(f'PASS wrote {OUTPUT.relative_to(ROOT)}',flush=True)


if __name__ == '__main__':
    main()
