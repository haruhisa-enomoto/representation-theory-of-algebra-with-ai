"""Explicit hereditary Hom-cycle sources and exact tensor-word decisions."""
import argparse
import importlib.metadata
import itertools
import json
import platform
import subprocess
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import qpa
from lib.graded_tensor_words import highest_degrees, shifted_words_compatible
from lib.presilting_window_qpa import module_data


def build(source):
    if source == 'a31':
        rank = 4
        arrows = [('v0','v1','f'),('v1','v2','t'),('v2','v3','h'),('v0','v3','g')]
    else:
        rank = 6
        arrows = [('v2','v0','a'),('v3','v0','b'),('v0','v1','c'),('v1','v4','d'),('v1','v5','e')]
    algebra = qpa.PathAlgebra(qpa.Field.prime(2), qpa.Quiver([f'v{i}' for i in range(rank)], arrows)).quotient([])
    modules, names = [], []
    if source == 'a31':
        thin_dims = [[0,1,0,0],[0,0,1,0],[1,0,0,1],[0,1,1,0],[1,0,1,1],[1,1,0,1]]
        thin_names = ['S1','S2','X','Y12','Y2X','YX1']
    else:
        thin_dims, thin_names = [], []
        for mask in range(1, 64):
            dims = [(mask >> i) & 1 for i in range(6)]
            edge_count = sum(dims[int(s[1:])] and dims[int(t[1:])] for s,t,a in arrows)
            if edge_count == sum(dims)-1:
                thin_dims.append(dims); thin_names.append(f'T{mask}')
    for dims, name in zip(thin_dims, thin_names):
        matrices = [(a, [[1]]) for s,t,a in arrows if dims[int(s[1:])] and dims[int(t[1:])]]
        modules.append(algebra.module_from_integer_matrices(dims, matrices)); names.append(name)
    if source == 'a31':
        for prefix, others in [('P', algebra.indecomposable_projectives()), ('I', algebra.indecomposable_injectives())]:
            for i, module in enumerate(others):
                if not any(module.isomorphic_to(other) for other in modules):
                    modules.append(module); names.append(f'{prefix}{i}')
    else:
        for name, dims, matrices in [
            ('Y1R',[1,2,1,1,1,1],[('a',[[1]]),('b',[[1]]),('c',[[1,0]]),('d',[[1],[0]]),('e',[[1],[1]])]),
            ('YR0',[2,1,1,1,1,1],[('a',[[1,0]]),('b',[[1,1]]),('c',[[1],[0]]),('d',[[1]]),('e',[[1]])]),
        ]:
            modules.append(algebra.module_from_integer_matrices(dims, matrices)); names.append(name)
    hom = [[len(m.hom_basis_to(n) or []) for n in modules] for m in modules]
    ext = [[m.ext1(n).dimension for n in modules] for m in modules]
    assert all(hom[i][i] == 1 and ext[i][i] == 0 for i in range(len(modules)))
    specs = []
    for module in modules:
        dims, matrices = module_data(module)
        specs.append({'dims': dims, 'matrices': [(a[2], mat) for a,mat in zip(arrows,matrices) if mat and mat[0]]})
    return {'source': source, 'rank': rank, 'algebra_dimension': int(algebra.dimension()),
            'arrows': arrows, 'names': names, 'specs': specs, 'hom': hom, 'ext1': ext,
            'profiles': [[[0,hom[i][j],ext[i][j]] for j in range(len(modules))] for i in range(len(modules))]}


def provenance():
    return {'date': datetime.now().astimezone().isoformat(), 'agent': '/root',
            'command': 'uv run python '+' '.join(sys.argv), 'engine': 'qpa-rust',
            'engine_version': importlib.metadata.version('qpa-rust'), 'python_version': platform.python_version(),
            'field': 'GF(2)', 'conventions': 'Right modules; row action; paths traversed left to right; profiles in degrees -1,0,1'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', choices=['a31','d5'])
    parser.add_argument('--profiles-only', action='store_true')
    parser.add_argument('--tensor-length', type=int, default=2)
    parser.add_argument('--max-shift', type=int, default=0)
    parser.add_argument('--regular-only', action='store_true')
    parser.add_argument('--target', type=int)
    parser.add_argument('--clique-solver', type=Path)
    parser.add_argument('--data-dir', type=Path, default=Path('data/boundedness-counterexample/hereditary-hom-cycles'))
    args = parser.parse_args()
    if args.tensor_length < 1 or args.max_shift < 0:
        parser.error('tensor length must be positive and max shift nonnegative')
    args.data_dir.mkdir(parents=True, exist_ok=True)
    profiles_path = args.data_dir / f'{args.source}-profiles.json'
    if profiles_path.exists():
        data = json.loads(profiles_path.read_text())
    else:
        data = build(args.source); data['provenance'] = provenance()
        profiles_path.write_text(json.dumps(data, indent=2)+'\n')
    if args.profiles_only:
        print(json.dumps({'profiles': str(profiles_path), 'objects': len(data['profiles'])}), flush=True)
        return
    if args.clique_solver is None:
        parser.error('--clique-solver is required for a graph decision')
    profiles = data['profiles']
    if args.regular_only:
        indices = (list(range(6)) if args.source == 'a31'
                   else [data['names'].index(name) for name in ['T1','T2','T63','T3','Y1R','YR0']])
        profiles = [[profiles[i][j] for j in indices] for i in indices]
    top = highest_degrees(profiles)
    vertices = [(w,s) for w in itertools.product(range(len(top)), repeat=args.tensor_length)
                for s in range(args.max_shift+1)]
    edges = [(i,j) for i in range(len(vertices)) for j in range(i)
             if shifted_words_compatible(top, vertices[i][0], vertices[i][1], vertices[j][0], vertices[j][1])]
    target = args.target or data['rank']**args.tensor_length+1
    stem = f'{args.source}-t{args.tensor_length}-s{args.max_shift}' + ('-regular' if args.regular_only else '')
    graph = args.data_dir / f'{stem}.clq'
    with graph.open('w') as stream:
        stream.write(f'p edge {len(vertices)} {len(edges)}\n')
        for i,j in edges:
            stream.write(f'e {i+1} {j+1}\n')
    command = [str(args.clique_solver), str(graph), str(target), '4', '2']
    print(json.dumps({'vertices':len(vertices),'edges':len(edges),'target':target,'command':command}), flush=True)
    # Stream progress directly; save the solver's stdout decision separately.
    process = subprocess.run(command, stdout=subprocess.PIPE, text=True, check=True)
    result = {'provenance': provenance(), 'stdout': process.stdout, 'vertices': len(vertices),
              'edges': len(edges), 'target': target, 'solver_command': command}
    if not process.stdout.startswith(('found=true ', 'found=false ')):
        raise RuntimeError(f'Unrecognized solver output: {process.stdout}')
    result['status'] = 'sat' if process.stdout.startswith('found=true ') else 'unsat'
    output = args.data_dir / f'{stem}.json'
    output.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result), flush=True)


if __name__ == '__main__':
    main()
