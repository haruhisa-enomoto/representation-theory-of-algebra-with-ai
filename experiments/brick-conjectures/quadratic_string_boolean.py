"""Generate or verify the additional rank-four quadratic-string certificates.

The existing 268 gentle cases are kept in their original certificate package.
QPA checks modules and Hom spaces; the Boolean verifier invokes no solver.
"""
import argparse
from collections import defaultdict, Counter
from datetime import datetime, timezone
import importlib.metadata
import json
from pathlib import Path
import platform
import time

import qpa

from lib.finite_boolean_decomposition import (
    check_decomposition, complete_rank_four_boolean,
)
from lib.finite_gentle_presentations import finite_string_count
from lib.finite_semibrick_completion import finite_completion_from_hom
from lib.finite_wide_lattice import wide_lattice_from_torsion

BASE = Path('data/brick-conjectures/quadratic-string-rank-four-boolean')
INPUT = Path('data/g-fan-classification')


def key(row):
    return tuple(map(tuple, row['arrows'])), tuple(map(tuple, row['relations']))


def cases():
    gentle = json.loads((INPUT / 'rank-four-finite-gentle-gf5.json').read_text())['cases']
    known = {key(c) for c in gentle}
    assert len(known) == 268
    seen = set()
    rows = []
    for path in sorted(INPUT.glob('rank-four-quadratic-string-*-gf5.json')):
        for row in json.loads(path.read_text())['cases']:
            k = key(row)
            assert k not in seen
            seen.add(k)
            if k not in known:
                rows.append((path.name, row))
    assert len(seen) == 2971 and known <= seen and len(rows) == 2703
    return rows


def wide_lattice(row):
    path = qpa.PathAlgebra(qpa.Field.prime(5), qpa.Quiver(
        [str(i) for i in range(4)],
        [(str(i), str(j), f'a{i}{j}') for i, j in row['arrows']]))
    relations = []
    for rel in row['relations']:
        term = path.generator(f'a{rel[0]}{rel[1]}')
        for i, j in zip(rel[1:], rel[2:]):
            term = term * path.generator(f'a{i}{j}')
        relations.append(term)
    algebra = path.quotient(relations)
    modules = [algebra.module_from_integer_matrices(
        m['dimension_vector'], [(a, b) for a, b in m['arrow_matrices']])
        for m in row['modules']]
    assert len(modules) == row['expected_modules'] == finite_string_count(
        4, row['arrows'], row['relations'])
    # The exact string count, indecomposability and pairwise nonisomorphism
    # certify completeness without trusting the saved AR enumeration.
    by_dimension = defaultdict(list)
    for module in modules:
        assert module.is_indecomposable
        group = by_dimension[tuple(module.dimension_vector)]
        assert all(not module.isomorphic_to(other) for other in group)
        group.append(module)
    hom = [[len(m.hom_basis_to(p)) for p in modules] for m in modules]
    torsion = finite_completion_from_hom(
        hom, [i for i in range(len(hom)) if hom[i][i] == 1], 4)
    ts = torsion['torsion_classes']
    indices = {m: i for i, m in enumerate(ts)}
    wide = wide_lattice_from_torsion(hom, ts, [
        (indices[a], indices[b], label)
        for a, covers in torsion['covers'].items() for b, label in covers])
    by_mask = {w['mask']: i for i, w in enumerate(wide)}
    skeleton = []
    for support in range(16):
        mask = sum(1 << i for i, m in enumerate(modules) if all(
            not d or support >> j & 1 for j, d in enumerate(m.dimension_vector)))
        skeleton.append(by_mask[mask])
    return wide, skeleton


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--generate', action='store_true')
    args = parser.parse_args()
    engine_version = importlib.metadata.version('qpa-rust')
    path = BASE.with_suffix('.certificate.json')
    rows = json.loads(path.read_text()) if path.exists() else []
    source = cases()
    if not args.generate:
        assert len(rows) == len(source)
    blocks = Counter()
    start = time.monotonic()
    for index, (filename, case) in enumerate(source):
        wide, skeleton = wide_lattice(case)
        if index < len(rows):
            row = rows[index]
            assert (row['file'], row['index']) == (filename, case['index'])
            assert row['wide_count'] == len(wide)
        else:
            assert args.generate
            decomposition = complete_rank_four_boolean(wide, skeleton)
            if decomposition is None:
                raise RuntimeError(f'Canonical Boolean block does not extend: {filename}, {case["index"]}')
            row = {'file': filename, 'index': case['index'],
                   'wide_count': len(wide), 'decomposition': decomposition}
            rows.append(row)
            path.write_text(json.dumps(rows) + '\n')
        check_decomposition(wide, row['decomposition'], 4)
        blocks.update(len(b).bit_length() - 1 for b in row['decomposition'])
        if index % 100 == 0:
            print(index, round(time.monotonic() - start, 2), flush=True)
    result = {'date': datetime.now(timezone.utc).isoformat(), 'agent': '/root',
              'status': 'verified', 'cases': len(rows), 'field': 'F5',
              'rank': 4, 'python': platform.python_version(),
              'engine': 'qpa-rust', 'engine_version': engine_version,
              'block_counts_by_dimension': dict(blocks),
              'seconds': time.monotonic() - start}
    BASE.with_suffix('.verification.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result), flush=True)


if __name__ == '__main__':
    main()
