"""Export the rank-four paper's finite verification inputs without private paths.

Run from the repository root. This exports existing evidence, not new module
computations or a new proof of the solver exclusions.
"""

import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lib.g_fan_source import read_numerical_table


def main():
    root = Path('data/g-fan-classification')
    catalog = json.loads((root / 'rank-four-classification.json').read_text())
    products = json.loads((root / 'rank-four-products.json').read_text())
    certificates = json.loads((root / 'rank-four-silting-certificates.json').read_text())
    data = read_numerical_table('references/items/arxiv/2508.18678v1/source')
    strings = {r['number']: r['strings'] for r in certificates['connected_string_witnesses']}
    rows = []
    for row in catalog['classes']:
        result = {key: row[key] for key in ('number', 'kind', 'rays', 'maximal_cones')}
        if row['kind'] == 'connected':
            example = catalog['examples'][row['algebra']['example']]
            result['realization'] = {
                'arrows': example['arrows'], 'zero_paths': example['zero_paths'],
                'rays': example['rays'], 'maximal_cones': example['maximal_cones'],
                'coordinate_map': row['algebra_to_representative'],
                'strings': [{key: w[key] for key in ('start', 'word', 'g_vector')}
                            for w in strings[row['number']]],
            }
        rows.append(result)
    output = {
        'format': 'rank-four-g-fans-1',
        'conventions': {
            'vertices_and_ray_indices': 'zero-based',
            'paths': 'vertex sequences, composed from left to right',
            'word': 'signed one-based indices in the ordered arrows list',
            'coordinate_map': 'w[i] = sign * v[permutation[i]]',
            'rank_three_datum': 'triples (l,r,h), ordered by (i,j), i != j, lexicographically',
            'module_field': 'GF(5)',
        },
        'rank_three_source': 'AHIKM III, arXiv:2508.18678v1, Table 5',
        'rank_three': [dict(number=r['source_table_number'], rays=r['rays'],
                            maximal_cones=r['maximal_cones'],
                            datum=[list(map(int, t)) for t in data[r['source_table_number']]])
                       for r in products['rank_three_fans']],
        'classes': rows,
    }
    destination = Path('paper/convex-g-fans-rank-four/computations/finite-data.json')
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(output, separators=(',', ':')) + '\n')
    print(f'{destination}: {destination.stat().st_size} bytes; 395 fans, 5786 strings')


if __name__ == '__main__':
    main()
