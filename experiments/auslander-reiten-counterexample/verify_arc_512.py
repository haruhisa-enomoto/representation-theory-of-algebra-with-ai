"""Replay the finite flag, sign and Morita counts for the cubic 512 construction."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from itertools import product
from importlib.metadata import version
import json
from pathlib import Path

import qpa

def calculate():
    k = qpa.Field.rational()
    path = qpa.PathAlgebra(k, qpa.Quiver(['e', 'p'], [('e','e','x'), ('e','e','y'), ('e','p','m')]))
    x, y, m = [path.generator(name) for name in ('x', 'y', 'm')]
    algebra = path.quotient([x*x, y*y, y*x - (x*y).scale_left(k.element(2)), y*m-x*m])
    canonical = algebra.canonical_basis_object()
    vectors = canonical.basis_vectors
    words = [''.join(s.name for s in v.representative.terms[0][0].walk_or_vertex()) for v in vectors]
    factors = {}
    for i, v in enumerate(vectors):
        for j, w in enumerate(vectors):
            coeffs = canonical.coefficients(v*w)
            factors[words[i],words[j]] = {words[l]:Fraction(int(q.numerator), int(q.denominator)) for l,q in enumerate(coeffs) if not q.is_zero}
    left = {w:('p' if w=='p' else 'e') for w in words}
    right = {w:('p' if w.endswith(('p','m')) else 'e') for w in words}
    vertices = ['ee','ep','pe']
    def ends(pair):
        u,v=pair
        return left[u]+left[v],right[u]+right[v]
    basis = [p for p in product(words, repeat=2) if all(v in vertices for v in ends(p))]
    flag = [p for p in basis if ends(p)[0]==ends(p)[1] or 'xm' in p]
    def support(u,v):
        return set(product(factors[u[0],v[0]],factors[u[1],v[1]]))
    assert all(support(u,v)<=set(flag) for u,v in product(flag, repeat=2))
    arms = [[p for p in basis if p not in flag and ends(p)[1]==v] for v in vertices[1:]]
    for comp in arms:
        assert all(support(u,v)<=set(comp) for u,v in product(comp,flag))
        target=ends(comp[0])[1]
        reg=[p for p in flag if ends(p)==(target,target)]
        generator=next(p for p in comp if p[0] in ('e','m') and p[1] in ('e','m'))
        assert set.union(*(support(generator,v) for v in reg))==set(comp)
    def cartan(elements):
        counts=Counter(map(ends,elements))
        return [[counts[u,v] for v in vertices] for u in vertices]
    C=cartan(flag)
    F=cartan(basis)
    # e_v F consists of these right C-projective summands in order ee,ep,pe.
    mult=[[1,1,1],[0,1,0],[0,0,1]]
    assert F==[[sum(mult[i][k]*C[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
    G=[[sum(C[i][k]*mult[j][k] for k in range(3)) for j in range(3)] for i in range(3)]
    I=[[sum(mult[i][k]*G[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
    blocks={'I':I,'F':F,'G':G,'C':C}
    dims={name:sum(map(sum,b)) for name,b in blocks.items()}
    fixed=sum(b[0][0] for b in blocks.values())
    moved=sum(b[i][j] for b in blocks.values() for i,j in product((1,2),repeat=2))
    total=sum(dims.values());mixed=total-fixed-moved
    result=2*(2*fixed+mixed+moved//2)
    assert (len(basis),len(flag),total,fixed,moved,result)==(40,32,184,88,32,512)
    return {'qpa_rust': version('qpa-rust'), 'field':'Q','scope':'Exact finite flag, projective decompositions and basic dimension; all-degree proof is in the construction note.',
            'vertices':vertices,'seed_basis':words,'punctured_square_dimension':len(basis),'flag_basis':flag,
            'complementary_right_projective_bases':arms,'right_projective_multiplicities':mult,
            'corner_cartan_blocks':blocks,'corner_dimensions':dims,'ungraded_dimension':total,
            'fixed_fixed':fixed,'fixed_moved_and_moved_fixed':mixed,'moved_moved':moved,
            'ordinary_self_classes':[{'degree':0,'loop_sign':1,'flip_sign':1},{'degree':1,'representative':'Ext(1,1)','loop_sign':1,'flip_sign':-1},{'degree':2,'representative':'Ext(1,2), Ext(2,1)','loop_sign':-1,'flip_swaps':True},{'degree':3,'representative':'Ext(2,2)','loop_sign':1,'flip_sign':1}],
            'basic_dimension':result}

if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    record = json.loads(json.dumps(calculate()))
    if args.check:
        saved = json.loads(args.output.read_text())
        saved.pop("qpa_rust")
        record.pop("qpa_rust")
        assert record == saved, "Finite flag certificate differs"
    else:
        args.output.write_text(json.dumps(record, indent=2) + "\n")
    print("Flag dimension", record["ungraded_dimension"], "and basic dimension", record["basic_dimension"])
