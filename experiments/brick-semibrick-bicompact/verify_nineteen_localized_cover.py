# /// script
# requires-python = ">=3.12"
# dependencies = ["qpa-rust==0.2.1", "sympy==1.14.0"]
# ///
"""Actual presilting cover over Z[h,1/(h(h-1)(h^2-h+1))].

QPA supplies projective Hom bases and all basic composition coordinates.
The universal path-basis proof bounds these coordinates by degree one in h;
two exact QQ evaluations therefore reconstruct them, not merely sample ranks.
The host assembles direct-sum matrices and performs unit-only row operations.
"""
from __future__ import annotations
from collections import Counter
from dataclasses import dataclass
from datetime import datetime
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import gcd
from pathlib import Path
import hashlib
import importlib.metadata
import json
import sys

import qpa
from sympy import Matrix
from sympy.polys.domains import QQ
from sympy.polys.fields import field

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT))
from lib.module_linear_algebra_qpa import module_span_rank
from lib.two_term_complexes_qpa import two_term_shifted_hom_presentation

OUTPUT = ROOT / 'data/brick-semibrick-bicompact/nineteen-localized-cover.json'
K,h = field('h',QQ)
UNIT_POLYNOMIALS = [h.numer,(h-1).numer,(h*h-h+1).numer]
HDEG = {(0,0):list(range(6)), (1,0):list(range(6))+[2,3,4],
        (0,1):[], (1,1):[0,2,3,4]}
WORDS = {(0,0):[('y',)*j for j in range(6)],
         (1,0):[('y',)*j+('a',) for j in range(6)]+[('a','x'),('a','w'),('a','z')],
         (0,1):[], (1,1):[(),('x',),('w',),('z',)]}
RAYS = [(1,0),(0,1),(-1,0),(0,-1),(1,-3),(1,-2),(2,-3),(3,-4),
        (4,-5),(5,-6),(1,-1),(4,-3),(3,-2),(2,-1)]
GAPS = {5:[(1,1,3,1),(1,1,4,2)], 6:[(2,2,4,1),(2,1,4,2)],
        7:[(3,3,5,1)], 12:[(1,1,8,1)]}
MIDDLE = {5:[(3,4,3,-3),(3,4,4,-2),(3,2,4,-1)],
          6:[(9,7,2,-3),(9,7,3,-2),(9,7,4,-1)]}


def integer(value):
    rational = Fraction(str(value))
    assert rational.denominator == 1, rational
    return int(rational)


def evaluate(value, parameter):
    generator = K.ring.gens[0]
    return value.numer.evaluate(generator,parameter) / value.denom.evaluate(generator,parameter)


class QPAModel:
    def __init__(self, value):
        self.value = value
        self.field = qpa.Field.rational()
        parent = qpa.PathAlgebra(self.field,qpa.Quiver(['s','r'],[
            ('s','s','y'),('s','r','a'),('r','r','x'),('r','r','w'),('r','r','z')]))
        y,a,x,w,z = [parent.generator(n) for n in ['y','a','x','w','z']]
        rel = [y.pow(6)]+[u*v for u in [x,w,z] for v in [x,w,z]]
        rel += [y*a*x-a*w-y.pow(3)*a,
                y*a*w-a*z-(y.pow(4)*a).scale_left(self.field.element(value-1)),
                y*a*z+(y.pow(5)*a).scale_left(self.field.element(value))]
        self.algebra = parent.quotient(rel)
        self.projectives = self.algebra.indecomposable_projectives()
        assert int(self.algebra.dimension()) == 19
        assert [p.dimension_vector for p in self.projectives] == [[6,9],[0,4]]
        self.bases, self.path_determinants = {},[]
        for i,p in enumerate(self.projectives):
            top = p.top_projection()
            generator = next(v for v in p.basis_elements() if not top.image(v).is_zero)
            paths = []
            for j in range(2):
                maps = []
                for word in WORDS[j,i]:
                    v = generator
                    for name in word:
                        v = v.act_by(self.algebra.generator(name))
                    paths.append(v)
                    maps.append(v.hom_from_projective())
                assert all(f is not None for f in maps)
                assert len(maps) == self.projectives[j].hom_dimension_to(p)
                self.bases[j,i] = maps
            determinant = Fraction(str(Matrix([
                [Fraction(str(c)) for c in v.basis_coefficients] for v in paths]).det()))
            assert determinant != 0
            self.path_determinants.append(str(determinant))

    def tensor(self):
        scalar = qpa.PathAlgebra(self.field,qpa.Quiver(['scalar'],[]))
        data = {}
        for i,j,k in product(range(2),repeat=3):
            if not self.bases[i,j] or not self.bases[j,k]:
                continue
            standard = self.projectives[i].hom_basis_with_coefficients_to(self.projectives[k])
            space = scalar.module_from_integer_matrices([standard.dimension],[])
            vectors = [space.element([standard.coefficients(f)]) for f in self.bases[i,k]]
            assert module_span_rank(space,vectors) == standard.dimension
            coordinates = space.element_space(vectors).basis_from_vectors(vectors)
            assert coordinates is not None
            for a,f in enumerate(self.bases[i,j]):
                for b,g in enumerate(self.bases[j,k]):
                    row = coordinates.coefficients(space.element([standard.coefficients(f.compose(g))]))
                    assert row is not None
                    data[i,j,k,a,b] = [integer(c) for c in row]
        assert len(data) == 142
        return data

    def term(self, specification):
        modules = [self.projectives[t] for t,shift in specification]
        module = qpa.MatrixModule.direct_sum(modules) if modules else self.algebra.zero_module()
        return (module, module.direct_sum_projections() if modules else [],
                module.direct_sum_inclusions() if modules else [])

    def complex(self, c):
        lo,hi = self.term(c.minus),self.term(c.plus)
        differential = lo[0].zero_map_to(hi[0])
        for (j,i,b),value in c.d.items():
            f = self.bases[c.minus[j][0],c.plus[i][0]][b]
            coefficient = self.field.element(integer(evaluate(value,self.value)))
            differential = differential + lo[1][j].compose(f.scale(coefficient)).compose(hi[2][i])
        return lo,hi,differential

    def homs(self, source, target, lo, hi):
        return [lo[1][j].compose(f).compose(hi[2][i])
                for j,(t,_) in enumerate(source) for i,(s,_) in enumerate(target)
                for f in self.bases[t,s]]


@dataclass
class Complex:
    minus: list[tuple[int,int]]
    plus: list[tuple[int,int]]
    d: dict
    name: str

    def ray(self):
        return tuple(sum(t==i for t,s in self.plus)-sum(t==i for t,s in self.minus) for i in range(2))

    def record(self):
        return {'name':self.name,'g_vector':self.ray(),'minus_types_and_shifts':self.minus,
                'plus_types_and_shifts':self.plus,
                'differential':[[*key,str(value)] for key,value in sorted(self.d.items())]}


def hom_basis(source,target):
    return [(j,i,b,HDEG[t,s][b]+si-sj)
            for j,(t,sj) in enumerate(source) for i,(s,si) in enumerate(target)
            for b in range(len(HDEG[t,s]))]


def check_grading(c):
    for (j,i,b),value in c.d.items():
        t,sj = c.minus[j]
        s,si = c.plus[i]
        assert HDEG[t,s][b]+si-sj == 0, (c.name,j,i,b)


def canonical(ray):
    u,nv = ray
    if ray in RAYS[:4]:
        t,negative = (0 if u else 1),(u<0 or nv<0)
        return Complex([(t,0)] if negative else [],[] if negative else [(t,0)],{},str(ray))
    v = -nv
    coefficients = {(j,j,0):K.one for j in range(min(u,v))}
    if v == u+1:
        pm = [-i-1 for i in range(u)]
        qm = pm+[0]
        coefficients.update({(v-1,i,i+1):K.one for i in range(u)})
    elif (u,v) == (1,3):
        pm,qm = [0],[0,1,2]
        coefficients.update({(1,0,1):K.one,(2,0,2):K.one})
    elif u == v+1:
        qm = [j+2 for j in range(v)]
        pm = qm+[0]
        coefficients.update({(j,u-1,6+j):K.one for j in range(v)})
    else:
        assert (u,v) == (1,1)
        pm,qm = [0],[0]
    c = Complex([(1,s) for s in qm],[(0,s) for s in pm],coefficients,str(ray))
    check_grading(c)
    return c


def presentation(c,d,tensor):
    """Assemble direct-sum blocks using only QPA's basic compositions."""
    target = hom_basis(c.minus,d.plus)
    lookup = {(j,i,b):pos for pos,(j,i,b,degree) in enumerate(target)}
    blocks = {}
    for pos,(_,_,_,degree) in enumerate(target):
        blocks.setdefault(degree,{'columns':[],'rows':[]})['columns'].append(pos)

    def add_row(entries,degree):
        row = {i:x for i,x in entries.items() if x}
        assert all(target[i][3] == degree for i in row)
        if row:
            blocks[degree]['rows'].append(row)

    for j,k,a,degree in hom_basis(c.minus,d.minus):
        row = {}
        it,jt = c.minus[j][0],d.minus[k][0]
        for (kk,i,b),coefficient in d.d.items():
            if kk != k:
                continue
            kt = d.plus[i][0]
            for z,x in enumerate(tensor[it,jt,kt,a,b]):
                if x:
                    pos = lookup[j,i,z]
                    row[pos] = row.get(pos,K.zero)+coefficient*x
        add_row(row,degree)
    for k,i,b,degree in hom_basis(c.plus,d.plus):
        row = {}
        jt,kt = c.plus[k][0],d.plus[i][0]
        for (j,kk,a),coefficient in c.d.items():
            if kk != k:
                continue
            it = c.minus[j][0]
            for z,x in enumerate(tensor[it,jt,kt,a,b]):
                if x:
                    pos = lookup[j,i,z]
                    row[pos] = row.get(pos,K.zero)+coefficient*x
        add_row(row,degree)
    return target,blocks


@lru_cache(maxsize=None)
def is_localized_unit(f):
    """Exactly +/- products of h, h-1, h^2-h+1 with integral exponents."""
    if not f:
        return False
    n,d = f.numer,f.denom
    for p in UNIT_POLYNOMIALS:
        for side in [0,1]:
            a = n if side == 0 else d
            while a:
                quotient,remainder = a.div(p)
                if remainder:
                    break
                a = quotient
            if side == 0:
                n = a
            else:
                d = a
    return n.is_ground and d.is_ground and (n == d or n == -d)


def reduce_rows(rows,columns):
    pending = [dict(row) for row in rows]
    pivots,units = [],[]
    while pending:
        again,progress = [],False
        for row in pending:
            for col,pivot in pivots:
                factor = row.pop(col,K.zero)
                if factor:
                    for j,v in pivot.items():
                        if j == col:
                            continue
                        value = row.get(j,K.zero)-factor*v
                        if value:
                            row[j] = value
                        else:
                            row.pop(j,None)
            if not row:
                continue
            choices = [j for j in sorted(row) if row[j] in (K.one,-K.one)]
            if not choices:
                choices = [j for j in sorted(row) if is_localized_unit(row[j])]
            if not choices:
                again.append(row)
                continue
            col = choices[0]
            factor = row[col]
            assert is_localized_unit(factor)
            pivots.append((col,{j:v/factor for j,v in row.items()}))
            units.append(str(factor))
            progress = True
        if again and not progress:
            raise RuntimeError('Nonzero residual without a certified localized-unit pivot')
        pending = again
    pivot_columns = {col for col,row in pivots}
    return {'rank':len(pivots),'free_columns':[j for j in columns if j not in pivot_columns],
            'pivot_units':dict(sorted(Counter(units).items()))}


class Verifier:
    def __init__(self,tensor):
        self.tensor,self.records,self.free,self.signatures = tensor,{}, {},{}

    def check(self,c,d):
        key = (c.name,d.name)
        signature = (c.record(),d.record())
        if key in self.records:
            assert self.signatures[key] == signature
            return self.free[key]
        target,blocks = presentation(c,d,self.tensor)
        free,records = [],[]
        for degree,block in sorted(blocks.items()):
            reduced = reduce_rows(block['rows'],block['columns'])
            free.extend(reduced['free_columns'])
            payload = [block['columns'],[[[j,str(v)] for j,v in sorted(row.items())] for row in block['rows']]]
            records.append({'degree':degree,'target_rank':len(block['columns']),
                            'retained_boundary_rows':len(block['rows']),
                            'matrix_sha256':hashlib.sha256(json.dumps(payload,separators=(',',':')).encode()).hexdigest(),
                            **reduced})
        representatives = [target[j] for j in free]
        self.records[key] = {'source':c.name,'target':d.name,'target_rank':len(target),
                             'free_cokernel_rank':len(free),'representatives':representatives,
                             'graded_blocks':records}
        self.free[key],self.signatures[key] = representatives,signature
        print(f'PASS {c.name} -> {d.name}: free cokernel rank {len(free)}',flush=True)
        return representatives


def shifted(c,degree):
    return Complex([(t,s+degree) for t,s in c.minus],[(t,s+degree) for t,s in c.plus],dict(c.d),c.name)


def direct_sum(cs,name):
    lo,hi,coefficients = [],[],{}
    for c in cs:
        coefficients.update({(j+len(lo),i+len(hi),b):v for (j,i,b),v in c.d.items()})
        lo.extend(c.minus)
        hi.extend(c.plus)
    return Complex(lo,hi,coefficients,name)


def extension(c,d,entries,name):
    degrees = {HDEG[c.minus[j][0],d.plus[i][0]][b]+d.plus[i][1]-c.minus[j][1] for j,i,b in entries}
    assert len(degrees) == 1
    c = shifted(c,next(iter(degrees)))
    e = direct_sum([c,d],name)
    for j,i,b in entries:
        assert (j,i+len(c.plus),b) not in e.d
        e.d[j,i+len(c.plus),b] = K.one
    check_grading(e)
    return e


def universal(c,d,representatives,index):
    cc = direct_sum([shifted(c,t[3]) for t in representatives],'Csum')
    dd = direct_sum([shifted(d,-t[3]) for t in representatives],'Dsum')
    U = extension(cc,d,[(j+n*len(c.minus),i,b) for n,(j,i,b,degree) in enumerate(representatives)],f'U{index}')
    V = extension(c,dd,[(j,i+n*len(d.plus),b) for n,(j,i,b,degree) in enumerate(representatives)],f'V{index}')
    return U,V


def qpa_matrix_sanity(model,c,d,tensor):
    clo,chi,cd = model.complex(c)
    dlo,dhi,dd = model.complex(d)
    result = two_term_shifted_hom_presentation(
        cd,dd,hom_basis=model.homs(c.minus,d.plus,clo,dhi),
        lower_basis=model.homs(c.minus,d.minus,clo,dlo),
        upper_basis=model.homs(c.plus,d.plus,chi,dhi))
    actual_rows = [tuple(integer(x) for x in row) for row in result.boundary_rows]
    actual = Counter(row for row in actual_rows if any(row))
    target,blocks = presentation(c,d,tensor)
    expected = []
    for block in blocks.values():
        for row in block['rows']:
            values = tuple(integer(evaluate(row.get(j,K.zero),model.value)) for j in range(len(target)))
            if any(values):
                expected.append(values)
    assert len(result.basis) == len(target)
    assert actual == Counter(expected), (c.name,d.name)
    return {'source':c.name,'target':d.name,'parameter':model.value,
            'target_rank':len(target),'nonzero_boundary_rows':sum(actual.values()),
            'all_entries_match':True}


def main():
    assert is_localized_unit(h/(h-1))
    assert is_localized_unit(-(h*h-h+1)**2/h**3)
    assert all(not is_localized_unit(x) for x in [K.zero,K(2),K.one/2,h-2,2*h/(h-1)])
    assert reduce_rows([{0:K(2)},{0:K.one}],[0])['free_columns'] == []
    assert reduce_rows([{}],[0])['free_columns'] == [0]
    models = [QPAModel(value) for value in [0,1,2]]
    t0,t1,t2 = [model.tensor() for model in models]
    tensor = {key:[K(a)+(b-a)*h for a,b in zip(t0[key],t1[key])] for key in t0}
    for key,values in tensor.items():
        assert [integer(evaluate(v,2)) for v in values] == t2[key]
        i,j,k,a,b = key
        assert all(not v or HDEG[i,j][a]+HDEG[j,k][b] == HDEG[i,k][z] for z,v in enumerate(values))
    verifier = Verifier(tensor)
    cs = [canonical(ray) for ray in RAYS]
    for c in cs:
        assert verifier.check(c,c) == []
    for i,c in enumerate(cs):
        d = cs[(i+1)%len(cs)]
        assert verifier.check(c,d) == GAPS.get(i,[])
        assert verifier.check(d,c) == []
    insertions,construction = {},[]
    for index in [5,6]:
        c,d = cs[index:index+2]
        U,V = universal(c,d,GAPS[index],index)
        assert verifier.check(U,V) == MIDDLE[index]
        E = extension(U,V,[MIDDLE[index][0][:3]],f'E{index}')
        insertions[index] = [U,E,V]
        construction.append({'skeleton_gap':index,'basis':GAPS[index],
                             'middle_basis':MIDDLE[index],'selected_middle':MIDDLE[index][0]})
    for index in [7,12]:
        c,d = cs[index:index+2]
        insertions[index] = [extension(c,d,[GAPS[index][0][:3]],f'S{index}')]
    cover = []
    for i,c in enumerate(cs):
        cover.extend([c]+insertions.get(i,[]))
    assert len(cover) == 22
    primitive = []
    for c in cover:
        u,v = c.ray()
        divisor = gcd(abs(u),abs(v))
        primitive.append((u//divisor,v//divisor))
    for i,(u,v) in enumerate(primitive):
        x,y = primitive[(i+1)%len(primitive)]
        assert u*y-v*x == 1
    mixed = primitive[4:]
    assert all(u>0 and v<0 for u,v in mixed)
    assert all(Fraction(u,-v)<Fraction(x,-y) for (u,v),(x,y) in zip(mixed,mixed[1:]))
    cover_checks = []
    for i,c in enumerate(cover):
        d = cover[(i+1)%len(cover)]
        for source,target in [(c,c),(c,d),(d,c)]:
            assert verifier.check(source,target) == []
            cover_checks.append([source.name,target.name])
    assert len(cover_checks) == 66 and len(verifier.records) == 76
    sanity = [qpa_matrix_sanity(models[2],cs[5],cs[6],tensor),
              qpa_matrix_sanity(models[2],insertions[5][0],insertions[5][2],tensor)]
    result = {'date':datetime.now().astimezone().isoformat(),
              'qpa_version':importlib.metadata.version('qpa-rust'),
              'sympy_version':importlib.metadata.version('sympy'),'python':sys.version.split()[0],
              'coefficient_ring':'Z[h,1/(h(h-1)(h^2-h+1))]',
              'conventions':'right modules over opposite; row actions; traversal-order paths; cochain degrees -1,0',
              'scope':'66 zero cokernels covering 22 sectors; 76 distinct composition presentations including construction',
              'tensor_degree_bound':'at most one, proved from universal free path bases in the note',
              'tensor':[[*key,[str(v) for v in values]] for key,values in sorted(tensor.items())],
              'rational_path_basis_determinants':{str(m.value):m.path_determinants for m in models},
              'words':{str(key):value for key,value in WORDS.items()},
              'complexes':[c.record() for c in cover],'primitive_rays':primitive,
              'construction':construction,'presentations':list(verifier.records.values()),
              'full_cover_checks':cover_checks,'qpa_matrix_sanity':sanity,
              'all_checks_passed':True,'named_conjecture_resolved':False}
    OUTPUT.parent.mkdir(parents=True,exist_ok=True)
    OUTPUT.write_text(json.dumps(result,indent=2)+'\n')
    print(f'PASS wrote {OUTPUT.relative_to(ROOT)}',flush=True)


if __name__ == '__main__':
    main()
