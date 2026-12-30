"""Verify finite presentations accompanying the four-arrow trace bound.

The all-field and inhomogeneous assertions are proved in the linked note.
This checks all 802 complementary quadratic pairs over F2, modulo 72
arrow/vertex changes, and the sharp monomial witness over Q.
"""

import argparse
import importlib.metadata
import json
import platform
from datetime import datetime
from functools import reduce
from operator import add, mul
from pathlib import Path

import qpa

from itertools import combinations,product
from collections import Counter

def span(vs):
 s={0}
 for v in vs:s|={x^v for x in s}
 return tuple(sorted(s))

spaces={0:{(0,)}}
for d in range(1,5):spaces[d]={span(vs) for vs in combinations(range(1,16),d) if len(span(vs))==2**d}
gl=[(a,b) for a in range(1,4) for b in range(1,4) if a!=b]
def tensor(a,b):
 out=0
 for i,j in product(range(2),repeat=2):
  if (a>>i)&1 and (b>>j)&1:out^=1<<(2*i+j)
 return out
maps=[tuple(tensor(u[i],v[j]) for i,j in product(range(2),repeat=2)) for u,v in product(gl,repeat=2)]
def linear(x,t):
 y=0
 for i in range(4):
  if x>>i&1:y^=t[i]
 return y
trans=(1,4,2,8)
def canon(U,V):
 candidates=[]
 for t in maps:
  u=tuple(sorted(linear(x,t) for x in U));v=tuple(sorted(linear(x,t) for x in V))
  candidates.append((u,v))
  candidates.append((tuple(sorted(linear(x,trans) for x in v)),tuple(sorted(linear(x,trans) for x in u))))
 return min(candidates)
classes=Counter()
for d in range(5):
 for U,V in product(spaces[d],spaces[4-d]):
  if set(U)&set(V)!={0}:continue
  classes[canon(U,V)]+=1


def word(algebra, letters):
    return reduce(mul, (algebra.generator(x) for x in letters))


def quadratic_case(key, index, count):
    quiver = qpa.Quiver(['0','1'], [('0','1','a'), ('0','1','b'),
                                  ('1','0','c'), ('1','0','d')])
    p = qpa.PathAlgebra(qpa.Field.prime(2), quiver)
    relations, names = [], []
    for space, words in zip(key, [['ac','ad','bc','bd'], ['ca','da','cb','db']]):
        basis = []
        for v in space:
            if v in span(basis):
                continue
            basis.append(v)
            summands = [w for j,w in enumerate(words) if v>>j & 1]
            names.append('+'.join(summands))
            relations.append(reduce(add, (word(p, w) for w in summands)))
    # Homogeneity makes every component below degree eight independent of
    # this truncation. Vanishing in degree six therefore proves B_6=0.
    for start in [0,1]:
        for w in product(*['ab' if (j+start)%2==0 else 'cd' for j in range(8)]):
            relations.append(word(p, w))
    algebra = p.quotient(relations)
    basis = algebra.canonical_basis()
    lengths = Counter(v.representative.terms[0][0].length for v in basis)
    if index in (15,19):
        assert lengths == {0:2, **{j:4 for j in range(1,8)}}
    else:
        assert max(lengths) <= 5 and len(basis) <= 16
    return {'class': index, 'multiplicity': count, 'quadratic_relations': names,
            'dimension_after_J8': len(basis), 'graded_dimensions': dict(sorted(lengths.items()))}


def sharp_case(binomial):
    quiver = qpa.Quiver(['0','1'], [('0','1','a'), ('0','1','b'),
                                  ('1','0','c'), ('1','0','d')])
    p = qpa.PathAlgebra(qpa.Field.rational(), quiver)
    relations = [word(p,w) for w in ['ac','bd','da','cb']]
    extra = word(p,'adbc')
    if binomial:
        extra = extra + word(p,'bcad')
    algebra = p.quotient(relations+[extra])
    basis = algebra.canonical_basis()
    lengths = Counter(v.representative.terms[0][0].length for v in basis)
    expected = {0:2, 1:4, 2:4, 3:4, 4:3}
    if not binomial:
        expected.update({5:2, 6:1})
    assert lengths == expected
    if not binomial:
        # Check every surviving positive closed path has a zero rotation.
        for v in basis:
            path,_ = v.representative.terms[0]
            if path.length and path.source == path.target:
                # QPA prints these one-letter arrow names in traversal order.
                w = str(path).replace('*','')
                assert len(w) == path.length and set(w) <= set('abcd')
                assert any(word(algebra,w[j:]+w[:j]).is_zero for j in range(len(w)))
    return {'field':'Q', 'extra_relation': 'adbc+bcad' if binomial else 'adbc',
            'dimension':len(basis), 'loewy_length':max(lengths)+1,
            'graded_dimensions':dict(sorted(lengths.items()))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,required=True)
    args = parser.parse_args()
    assert len(classes)==20 and sum(classes.values())==802
    output = {'date':datetime.now().astimezone().isoformat(), 'agent':'/root',
              'engine':'QPA Rust port through Python bindings',
              'engine_version':importlib.metadata.version('qpa-rust'),
              'python_version':platform.python_version(),
              'module_side':'right', 'multiplication':'traversal order',
              'quadratic_field':'F2', 'labelled_pairs':802,
              'quadratic_classes':[quadratic_case(key,i,count)
                                    for i,(key,count) in enumerate(sorted(classes.items()))],
              'fourth_degree_relations':[sharp_case(False),sharp_case(True)]}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps({'labelled_pairs':802,'classes':20,
                      'fourth_degree_relations':output['fourth_degree_relations']},indent=2))


if __name__=='__main__':
    main()
