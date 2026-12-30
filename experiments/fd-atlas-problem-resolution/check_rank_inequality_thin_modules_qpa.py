"""Check the coordinate-module/Hom translation with the selected QPA engine."""
import argparse
import importlib.metadata
import json
from pathlib import Path
import platform
import sys

import qpa

def coordinate_module(algebra,n,cols):
    dimension = [len(cols)] + [sum(bool(s&(1<<i)) for s in cols) for i in range(n)]
    matrices = []
    for i in range(n):
        if dimension[i+1]:
            rows = [[int(j==column) for j in range(len(cols))]
                    for column,s in enumerate(cols) if s&(1<<i)]
            matrices.append((f'a{i}',rows))
    return algebra.module_from_integer_matrices(dimension,matrices)

def main(root):
    algebras = {}
    rows = []
    for line in (root/'submodule-screen.jsonl').read_text().splitlines():
        record = json.loads(line)
        n = record['n']
        if n not in algebras:
            vertices = ['c'] + [f'l{i}' for i in range(n)]
            quiver = qpa.Quiver(vertices,[(f'l{i}','c',f'a{i}') for i in range(n)])
            algebra = qpa.PathAlgebra(qpa.Field.rational(),quiver)
            thin = [coordinate_module(algebra,n,[s]) for s in range(1<<n)]
            algebras[n] = algebra,thin
        algebra,thin = algebras[n]
        endpoints = [coordinate_module(algebra,n,record[side]) for side in ['left','right']]
        assert endpoints[0].dimension_vector == endpoints[1].dimension_vector == record['dimension_vector']
        observed = []
        for t,test in enumerate(thin):
            pair = []
            for side,endpoint in zip(['left','right'],endpoints):
                actual = len(test.hom_basis_to(endpoint) or [])
                expected = sum(t&s==t for s in record[side])
                assert actual == expected,(record['name'],t,side,actual,expected)
                pair.append(actual)
            assert pair[0] <= pair[1],(record['name'],t,pair)
            observed.append(pair)
        rows.append(dict(name=record['name'],dimension_vector=record['dimension_vector'],
                         thin_hom_dimensions=observed))
    result = dict(status='complete',argv=sys.argv,python=platform.python_version(),
                  engine='qpa-rust Python binding',engine_version=importlib.metadata.version('qpa-rust'),
                  field='Q',side='right modules over the inward star path algebra; '
                  'equivalently left modules over its opposite',
                  matrices='row vectors; coordinate inclusion matrices; center first',
                  pairs=len(rows),hom_checks=sum(2*len(r['thin_hom_dimensions']) for r in rows),
                  scope='All thin source tests for the 25 endpoint pairs; '
                  'this does not itself certify the universal Hom inequalities',rows=rows)
    (root/'qpa-check.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='rows'}))

if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data',type=Path,required=True)
    main(parser.parse_args().data)
