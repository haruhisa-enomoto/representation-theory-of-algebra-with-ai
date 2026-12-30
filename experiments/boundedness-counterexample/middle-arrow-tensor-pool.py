"""Exact graded profiles and finite tensor-word decisions for fourteen complexes.

Examples (from the repository root):
  uv run python experiments/boundedness-counterexample/middle-arrow-tensor-pool.py profiles
  uv run python experiments/boundedness-counterexample/middle-arrow-tensor-pool.py source
  uv run python experiments/boundedness-counterexample/middle-arrow-tensor-pool.py unshifted --clique-solver PATH
  uv run python experiments/boundedness-counterexample/middle-arrow-tensor-pool.py all-shifts
"""
import argparse
import importlib.metadata
import itertools
import json
import platform
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import z3

from lib.graded_square_zero_qpa import (
    graded_profiles,
    kronecker_complex_specs,
    thin_complex_specs,
)
from lib.graded_tensor_words import (
    highest_degrees,
    shifted_words_compatible,
    tensor_highest_degree,
)


def metadata():
    return {
        'date': datetime.now().astimezone().isoformat(), 'agent': '/root',
        'command': 'uv run python ' + ' '.join(sys.argv),
        'engine': 'qpa-rust', 'engine_version': importlib.metadata.version('qpa-rust'),
        'python_version': platform.python_version(), 'z3_version': z3.get_version_string(),
        'field': 'GF(2)', 'module_side': 'right',
        'conventions': 'Paths left to right; complexes in cohomological degrees 0,1; profiles in degrees -1,0,1',
    }


def decide_shifts(top, tensor_length, target):
    """Decide existence with all integer shifts via complete normalization.

    Edge weights are at most tensor_length. Longest-path potentials on a
    feasible selected subgraph lie in [0, tensor_length*(target-1)]. A common
    virtual source of weight zero handles disconnected selected subgraphs.
    """
    words = list(itertools.product(range(len(top)), repeat=tensor_length))
    bound = tensor_length * (target - 1)
    solver = z3.Solver()
    selected = [z3.Bool(f's{i}') for i in range(len(words))]
    heights = [z3.Int(f'h{i}') for i in range(len(words))]
    solver.add(z3.PbEq([(b, 1) for b in selected], target))
    for b, h in zip(selected, heights):
        solver.add(h >= 0, h <= bound, z3.Implies(z3.Not(b), h == 0))
    for i, u in enumerate(words):
        for j, v in enumerate(words):
            degree = tensor_highest_degree(top, u, v)
            if i != j and degree is not None:
                solver.add(z3.Implies(z3.And(selected[i], selected[j]), heights[j]-heights[i] >= degree))
    started = time.monotonic()
    status = solver.check()
    result = {'status': str(status), 'seconds': time.monotonic()-started,
              'words': len(words), 'target': target, 'height_bound': bound,
              'scope': f'All integer shifts of length-{tensor_length} words in the fourteen-object pool'}
    if status == z3.sat:
        model = solver.model()
        witness = [(words[i], model.eval(heights[i]).as_long()) for i in range(len(words))
                   if z3.is_true(model.eval(selected[i]))]
        assert len(witness) == target
        assert all(shifted_words_compatible(top, u, s, v, t)
                   for (u, s), (v, t) in itertools.combinations(witness, 2))
        result['witness'] = witness
    elif status == z3.unknown:
        raise RuntimeError(f'Shift decision incomplete: {solver.reason_unknown()}')
    return result


def unshifted(top, solver, graph):
    words = list(itertools.product(range(len(top)), repeat=2))
    edges = [(i, j) for i in range(len(words)) for j in range(i)
             if shifted_words_compatible(top, words[i], 0, words[j], 0)]
    with graph.open('w') as stream:
        stream.write(f'p edge {len(words)} {len(edges)}\n')
        for i, j in edges:
            stream.write(f'e {i+1} {j+1}\n')
    command = [str(solver), str(graph), '17', '4', '2']
    process = subprocess.run(command, capture_output=True, text=True, check=True)
    if not process.stdout.startswith(('found=true ', 'found=false ')):
        raise RuntimeError(f'Unrecognized clique solver output: {process.stdout}')
    return {'status': 'sat' if process.stdout.startswith('found=true ') else 'unsat',
            'scope': 'All unshifted tensor-square words in the fourteen-object pool',
            'vertices': len(words), 'edges': len(edges), 'target': 17,
            'solver_command': command, 'stdout': process.stdout, 'stderr': process.stderr}


def near_projectives(top):
    words = list(itertools.product(range(len(top)), repeat=2))
    vertices = [(w, s) for w in words for s in (-1, 0, 1)]
    anchors = [((i, j), 0) for i in range(4) for j in range(4)]

    def compatible(x, y):
        return shifted_words_compatible(top, x[0], x[1], y[0], y[1])

    extra = [v for v in vertices if v not in anchors]
    conflict = [sum(1 << i for i, a in enumerate(anchors) if not compatible(v, a)) for v in extra]
    keep = [i for i, c in enumerate(conflict) if c.bit_count() <= 8]
    extra = [extra[i] for i in keep]
    conflict = [conflict[i] for i in keep]
    adjacency = [sum(1 << j for j, y in enumerate(extra) if i != j and compatible(x, y))
                 for i, x in enumerate(extra)]

    def find_clique(candidates, required):
        if required == 0:
            return []
        while candidates.bit_count() >= required:
            bit = candidates & -candidates
            v = bit.bit_length()-1
            candidates ^= bit
            tail = find_clique(candidates & adjacency[v], required-1)
            if tail is not None:
                return [v]+tail
        return None

    started = time.monotonic()
    checks = 0
    for k in range(9):
        for deleted in itertools.combinations(range(16), k):
            mask = sum(1 << i for i in deleted)
            candidates = sum(1 << i for i, c in enumerate(conflict) if c & ~mask == 0)
            checks += 1
            found = find_clique(candidates, k+1)
            if found is not None:
                witness = [x for i, x in enumerate(anchors) if not (mask >> i) & 1] + [extra[i] for i in found]
                assert len(witness) == 17
                assert all(compatible(x, y) for x, y in itertools.combinations(witness, 2))
                return {'status': 'sat', 'witness': witness, 'checks': checks}
    return {'status': 'unsat', 'scope': 'All tensor-square words with shifts -1,0,1 retaining at least eight projective tensor stalks',
            'checks': checks, 'filtered_extra_vertices': len(extra), 'seconds': time.monotonic()-started}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('stage', choices=['profiles', 'source', 'unshifted', 'all-shifts', 'near-projectives'])
    parser.add_argument('--data-dir', type=Path, default=Path('data/boundedness-counterexample/middle-arrow-tensor-pool'))
    parser.add_argument('--clique-solver', type=Path)
    args = parser.parse_args()
    args.data_dir.mkdir(parents=True, exist_ok=True)
    profiles_path = args.data_dir / 'profiles.json'
    if args.stage == 'profiles':
        result = graded_profiles(2, thin_complex_specs()+kronecker_complex_specs(2))
        assert all(result['profiles'][i][i][1:] == [1, 0] for i in range(14))
        output = profiles_path
    else:
        data = json.loads(profiles_path.read_text())
        top = highest_degrees(data['profiles'])
        if args.stage in ('source', 'all-shifts'):
            result = decide_shifts(top, 1 if args.stage == 'source' else 2,
                                   5 if args.stage == 'source' else 17)
        elif args.stage == 'unshifted':
            if args.clique_solver is None:
                parser.error('--clique-solver is required for unshifted')
            result = unshifted(top, args.clique_solver, args.data_dir / 'unshifted.clq')
        else:
            result = near_projectives(top)
        output = args.data_dir / f'{args.stage}.json'
    result['provenance'] = metadata()
    output.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({'output': str(output), 'status': result.get('status', 'profiles-computed')}), flush=True)


if __name__ == '__main__':
    main()
