"""Reload the exact projective mutation complex; optional QPA homology replay."""
import argparse
import gzip
import json
import resource
from pathlib import Path

import qpa

parser = argparse.ArgumentParser()
parser.add_argument('--certificate', type=Path,
    default=Path(__file__).resolve().parents[2] / 'data/gorenstein-symmetry-counterexample/liu_shen_mutated_ny.json.gz')
parser.add_argument('--homology', action='store_true')
args = parser.parse_args()
resource.setrlimit(resource.RLIMIT_AS, (3*2**30,3*2**30))
resource.setrlimit(resource.RLIMIT_CPU, (180,185))
raw = args.certificate.read_bytes()
data = json.loads(gzip.decompress(raw) if args.certificate.suffix=='.gz' else raw)
field = qpa.Field.rational()
names = [f'a{i}' for i in range(1,5)]+[f'b{i}' for i in range(1,6)]
quiver = qpa.Quiver(['1','2','3'],
    [('1','2',x) for x in names[:4]]+[('2','3',x) for x in names[4:]])
path = qpa.PathAlgebra(field,quiver)
relations = []
for row in data['relations']:
    terms = [(path.generator(f'a{i}')*path.generator(f'b{j}')).scale_left(field.element(c))
             for c,j,i in row]
    value = terms[0]
    for term in terms[1:]:
        value = value+term
    relations.append(value)
algebra = path.quotient(relations)
assert int(algebra.dimension())==25
wrapper = qpa.QuiverAlgebra.from_quotient_algebra(algebra)

def decode(matrices):
    return [[[field.element(int(n),int(d)) for n,d in row] for row in matrix]
            for matrix in matrices]

terms = {}
for degree in (-1,0,1,2):
    record = data['cone']['terms'][str(degree)]
    dims=record['dimension_vector']
    actions=[(name,matrix) for index,(name,matrix) in
             enumerate(zip(names,decode(record['matrices']),strict=True))
             if dims[0 if index<4 else 1] and dims[1 if index<4 else 2]]
    module = wrapper.right_module_over_path_algebra_with_dimensions(
        dims,actions)
    assert module is not None
    terms[degree]=module
maps = [terms[i].homomorphism_to(terms[i-1],
            decode(data['cone']['differentials'][str(i)])) for i in (0,1,2)]
assert maps[2].compose(maps[1]).is_zero
assert maps[1].compose(maps[0]).is_zero
complex = terms[0].finite_complex(0,maps)
assert sum(complex.object(i).dimension for i in (-1,0,1,2))==1169
print(json.dumps({'status':'exact_projective_complex_reloaded',
    'field':'Q','qpa_term_degrees':[-1,0,1,2],
    'cochain_term_degrees':[1,0,-1,-2],
    'dimension_vectors':{str(i):terms[i].dimension_vector for i in terms},
    'total_dimension':1169}),flush=True)
if args.homology:
    for degree in (2,1,0,-1):
        actual=complex.homology(degree).dimension_vector
        assert actual==data['cone']['homology_dimension_vectors'][str(degree)]
        print(json.dumps({'qpa_degree':degree,'cochain_degree':-degree,
                          'homology_dimension_vector':actual}),flush=True)
