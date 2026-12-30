"""Verify the two-by-two-arrow finite-global-dimension monomial stratum."""

import argparse
import importlib.metadata
import itertools
import json
from datetime import datetime
from pathlib import Path

import qpa


def acyclic(edges):
    remaining = set('abcd')
    while remaining:
        sources = {v for v in remaining if not any(y == v and x in remaining for x, y in edges)}
        if not sources:
            return False
        remaining -= sources
    return True


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    symmetries = []
    for swap_vertices in [False, True]:
        for p in itertools.permutations('ab'):
            for q in itertools.permutations('cd'):
                images = p + q if not swap_vertices else q + p
                symmetries.append(dict(zip('abcd', images)))
    classes = {}
    labelled_count = 0
    pairs = list(itertools.product('ab', 'cd'))
    for bits in itertools.product([0, 1], repeat=4):
        zero = tuple(sorted(x+y if bit else y+x for (x,y), bit in zip(pairs,bits)))
        if not acyclic(zero):
            continue
        labelled_count += 1
        key = min(tuple(sorted(s[w[0]]+s[w[1]] for w in zero)) for s in symmetries)
        classes[key] = classes.get(key, 0)+1
    assert labelled_count == 14 and len(classes) == 3
    quiver = qpa.Quiver(['1','2'], [('1','2','a'),('1','2','b'),('2','1','c'),('2','1','d')])
    rows = []
    for zero, multiplicity in sorted(classes.items()):
        path_algebra = qpa.PathAlgebra(qpa.Field.rational(), quiver)
        arrows = {a:path_algebra.generator(a) for a in 'abcd'}
        algebra = path_algebra.quotient([arrows[w[0]]*arrows[w[1]] for w in zero])
        dimension = int(algebra.dimension())
        global_dimension = algebra.global_dimension_bounded(4)
        assert global_dimension in ['2','3','4']
        rows.append({'zero_paths': zero, 'labelled_multiplicity': multiplicity,
                     'dimension':dimension, 'global_dimension':int(global_dimension)})
    assert sorted((r['dimension'],r['global_dimension']) for r in rows) == [(10,2),(12,3),(13,4)]
    output = {'date':datetime.now().astimezone().isoformat(), 'agent':'/root',
              'engine':'qpa-rust', 'version':importlib.metadata.version('qpa-rust'),
              'field':'Q', 'module_side':'right', 'path_multiplication':'traversal order',
              'labelled_orientations':labelled_count, 'symmetry_classes':len(rows),
              'rows':rows,
              'scope':'Three representatives of acyclic orientations of K_2,2; exhaustiveness among finite-global-dimension monomial quotients uses the separate proof.'}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(output,indent=2))


if __name__ == '__main__':
    main()
