"""Exact finite certificate for class independence of regular eight-cycles.

Search cuts use small Gram matrices. Verification reconstructs each cut's
explicit tensor coefficient matrix and checks its rational rank independently.
The extension to arbitrary tensor length is proved in the linked thread note.
"""
import argparse
import itertools
import json
import platform
import sys
import time
from datetime import datetime
from pathlib import Path

import sympy as sp
import z3

VECTORS = [(1, 0, 0), (0, 1, 0), (0, 0, 1),
           (1, 1, 0), (0, 1, 1), (1, 0, 1)]
ORDER = [0, 5, 2, 4, 1, 3]
BASE = Path('data/boundedness-counterexample/hereditary-hom-cycles')


def problem():
    source = json.loads((BASE / 'eight-cycle-certificate.json').read_text())
    hom, ext = source['source_hom'], source['source_ext1']
    columns = []
    for advances in itertools.combinations(range(8), 6):
        for parity in (0, 1):
            state, column = parity, []
            for step in range(8):
                column.append(ORDER[state % 6])
                state += int(step in advances)
            columns.append(tuple(column))
    solver = z3.Solver()
    selected = [z3.Bool(f's{i}') for i in range(len(columns))]
    for a, b in itertools.combinations(range(8), 2):
        solver.add(z3.Or([selected[i] for i, c in enumerate(columns) if c[a] != c[b]]))
        for x, y in ((a, b), (b, a)):
            bad = [selected[i] for i, c in enumerate(columns) if ext[c[x]][c[y]]]
            zero = [selected[i] for i, c in enumerate(columns)
                    if not hom[c[x]][c[y]] and not ext[c[x]][c[y]]]
            solver.add(z3.Or(z3.Not(z3.Or(bad)), z3.Or(zero)))
    return columns, solver, selected


def search(columns, solver, selected):
    grams = [[[sum(x * y for x, y in zip(VECTORS[c[i]], VECTORS[c[j]]))
               for j in range(8)] for i in range(8)] for c in columns]
    cache = {}

    def rank(indices):
        key = tuple(indices)
        if key not in cache:
            matrix = sp.Matrix([[sp.prod(grams[c][i][j] for c in key)
                                 for j in range(8)] for i in range(8)])
            cache[key] = matrix.rank()
        return cache[key]

    cuts, started = [], time.monotonic()
    while True:
        status = solver.check()
        if status == z3.unsat:
            return {'status': 'unsat', 'cuts': cuts,
                    'seconds': time.monotonic() - started, 'rank_checks': len(cache)}
        if status != z3.sat:
            raise RuntimeError(f'Unfinished exact search: {status}')
        model = solver.model()
        chosen = [i for i, b in enumerate(selected) if z3.is_true(model.eval(b))]
        if rank(chosen) < 8:
            raise RuntimeError(f'Dependent candidate needs separate audit: {chosen}')
        core = chosen[:]
        for c in chosen:
            trial = [i for i in core if i != c]
            if rank(trial) == 8:
                core = trial
        solver.add(z3.Or([z3.Not(selected[i]) for i in core]))
        cuts.append(core)


def verify(certificate):
    columns, solver, selected = problem()
    assert certificate['status'] == 'unsat'
    for core in certificate['cuts']:
        assert core and len(set(core)) == len(core)
        assert all(0 <= c < len(columns) for c in core)
        coordinates = list(itertools.product(range(3), repeat=len(core)))
        matrix = sp.Matrix([[sp.prod(VECTORS[columns[c][row]][a]
                                     for c, a in zip(core, coord))
                             for coord in coordinates] for row in range(8)])
        assert matrix.rank() == 8, core
        solver.add(z3.Or([z3.Not(selected[i]) for i in core]))
    assert solver.check() == z3.unsat
    return {'all_cut_tensor_matrices_have_rank_eight': True,
            'boolean_remainder': 'unsat', 'cut_count': len(certificate['cuts']),
            'max_cut_size': max(map(len, certificate['cuts']))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', type=Path, help='Verify an existing search result instead of searching')
    args = parser.parse_args()
    if args.verify:
        result = json.loads(args.verify.read_text())
    else:
        result = search(*problem())
    verification = verify(result)
    output = BASE / 'eight-cycle-class-independence.json'
    result.update({'date': datetime.now().astimezone().isoformat(), 'agent': '/root',
                   'command': 'uv run python ' + ' '.join(sys.argv),
                   'python_version': platform.python_version(), 'sympy_version': sp.__version__,
                   'z3_version': z3.get_version_string(), 'coefficient_rank_field': 'QQ',
                   'source_certificate': str(BASE / 'eight-cycle-certificate.json'),
                   'verification': verification})
    output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'output': str(output), **verification}), flush=True)


if __name__ == '__main__':
    main()
