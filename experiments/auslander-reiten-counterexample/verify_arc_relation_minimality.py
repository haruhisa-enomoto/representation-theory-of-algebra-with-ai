"""Check diagonal minimal-relation counts and inherit the checked mixed basis.

All new algebra/module calculations use native Python QPA over Q. The mixed
44-dimensional relation top is supplied by the existing presentation verifier,
not recomputed here. See the result record for the full irredundancy argument.
"""
import argparse
from collections import Counter
from datetime import datetime
from fractions import Fraction
from hashlib import sha256
from importlib.metadata import version
import json
from pathlib import Path
import platform
import time

import qpa


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    start = time.monotonic()
    root = Path('data/auslander-reiten-counterexample')
    paths = [root / name for name in [
        'arc-diagonal-core-compact.json',
        'arc-explicit-presentation.json',
        'arc-explicit-presentation-verification.json',
    ]]
    core, full, verification = [json.loads(path.read_text()) for path in paths]
    assert verification['verified']
    assert verification['presentation_sha256'] == sha256(paths[1].read_bytes()).hexdigest()
    assert full['field'] == verification['field'] == core['field'] == 'Q'
    expected_internal = [
        [[[prefix + name[1:] for name in word], c] for word, c in relation]
        for prefix in ['l', 'u'] for relation in core['relations']
    ]
    assert full['internal_relations'] == expected_internal
    assert full['connecting_relation_count'] == len(full['connecting_relations']) == 44
    assert full['checks']['expanded_relations_generate_kernel_modulo_radical']

    field = qpa.Field.rational()
    algebra = qpa.PathAlgebra(field, qpa.Quiver(
        core['vertices'], [tuple(a) for a in core['arrows']]))
    endpoints = {name: (core['vertices'].index(s), core['vertices'].index(t))
                 for s, t, name in core['arrows']}
    listed = [[0] * 4 for _ in range(4)]
    relations = []
    for record in core['relations']:
        relation = algebra.zero()
        corners = set()
        for names, coefficient in record:
            assert len(names) >= 2
            source, target = endpoints[names[0]]
            term = algebra.generator(names[0])
            for name in names[1:]:
                s, t = endpoints[name]
                assert target == s
                target = t
                term = term * algebra.generator(name)
            corners.add((source, target))
            c = Fraction(coefficient)
            relation += term.scale_left(field.element(c.numerator, c.denominator))
        assert len(corners) == 1
        s, t = corners.pop()
        listed[s][t] += 1
        relations.append(relation)
    R = algebra.quotient(relations)
    assert int(R.dimension()) == 190
    ext2 = []
    descriptions = []
    for i, simple in enumerate(R.simple_modules()):
        resolution = simple.projective_resolution()
        p2 = resolution.differential(2).source
        description = p2.projective_description()
        assert all(1 <= j <= 4 for j in description)
        counts = Counter(description)
        row = [counts[j + 1] for j in range(4)]
        ext2.append(row)
        descriptions.append(description)
        print('simple', i, 'Ext2 multiplicities', row, flush=True)
    assert ext2 == listed
    diagonal_count = sum(map(sum, ext2))
    assert diagonal_count == len(core['relations']) == 31
    total = 2 * diagonal_count + full['connecting_relation_count']
    assert total == len(full['internal_relations']) + len(full['connecting_relations']) == 106
    payload = {
        'date': datetime.now().astimezone().isoformat(),
        'agent': 'OpenAI coding agent', 'backend': 'Python QPA',
        'qpa_version': version('qpa-rust'), 'python_version': platform.python_version(),
        'field': 'Q',
        'scope': 'New calculation: Ext2 between the four right simples of the diagonal core. Mixed minimality inherits the saved, verified 44-dimensional kernel-top basis. No new all-degree ARC audit.',
        'conventions': 'Traversal-order paths; core vertices 0,1,2,3. Ext2 rows are source simples, columns target simples. Projective descriptions are one-based.',
        'core_dimension': 190,
        'core_ext2_dimension_matrix': ext2,
        'listed_core_relation_count_matrix': listed,
        'second_resolution_projective_descriptions': descriptions,
        'minimal_core_uniform_relation_count': diagonal_count,
        'inherited_mixed_relation_top_dimension': 44,
        'minimal_full_uniform_relation_count': total,
        'source_inputs': [{'path': str(path), 'sha256': sha256(path.read_bytes()).hexdigest()}
                          for path in paths],
        'elapsed_seconds': time.monotonic() - start,
    }
    args.output.write_text(json.dumps(payload, indent=2) + '\n')
    print('PASS: 31 + 31 + 44 = 106 irredundant uniform relations', flush=True)


if __name__ == '__main__':
    main()
