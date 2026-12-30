"""Check the finite ingredients of the all-shifts tensor-length-three bound."""
import argparse
import itertools
import json
import subprocess
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import networkx as nx
import z3
from lib.graded_tensor_words import highest_degrees, shifted_words_compatible


def exclude_short_cycle(data, length):
    order = [0,5,2,4,1,3]
    top = highest_degrees(data['profiles'])
    columns = []
    for advances in itertools.combinations(range(length), 6):
        for parity in (0,1):
            state, column = parity, []
            for step in range(length):
                column.append(order[state % 6])
                state += int(step in advances)
            columns.append(tuple(column))
    solver = z3.Solver()
    selected = [z3.Bool(f's{i}') for i in range(len(columns))]
    solver.add(z3.PbLe([(b,1) for b in selected], 3))
    for a,b in itertools.combinations(range(length), 2):
        solver.add(z3.Or([selected[i] for i,c in enumerate(columns) if c[a] != c[b]]))
        for x,y in ((a,b),(b,a)):
            bad = [selected[i] for i,c in enumerate(columns) if data['ext1'][c[x]][c[y]]]
            zero = [selected[i] for i,c in enumerate(columns) if top[c[x]][c[y]] is None]
            solver.add(z3.Or(z3.Not(z3.Or(bad)), z3.Or(zero)))
    status = solver.check()
    assert status == z3.unsat, (length, status)
    return {'length': length, 'column_patterns': len(columns), 'factors_at_most': 3, 'status': str(status)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--clique-solver', type=Path, required=True)
    args = parser.parse_args()
    base = Path('data/boundedness-counterexample/hereditary-hom-cycles')
    rows = {name: json.loads((base/f'{name}-profiles.json').read_text()) for name in ('a31','d5')}
    regular = {key: [row[:6] for row in rows['a31'][key][:6]] for key in ('hom','ext1','profiles')}
    sccs = {}
    for name, data in rows.items():
        n = len(data['names'])
        graph = nx.DiGraph()
        graph.add_nodes_from(range(n))
        graph.add_edges_from((i,j) for i in range(n) for j in range(n)
                             if i != j and data['hom'][i][j] and not data['ext1'][i][j])
        components = [c for c in nx.strongly_connected_components(graph) if len(c)>1]
        indices = (list(range(6)) if name == 'a31'
                   else [data['names'].index(s) for s in ['T1','T2','T63','T3','Y1R','YR0']])
        assert components == [set(indices)]
        assert all(graph.subgraph(indices).in_degree(i)==1 and graph.subgraph(indices).out_degree(i)==1 for i in indices)
        for key in ('hom','ext1','profiles'):
            assert [[data[key][i][j] for j in indices] for i in indices] == regular[key]
        sccs[name] = {'regular_indices': indices, 'all_other_components_singletons': True}
    order = [0,5,2,4,1,3]
    tau = {order[i]: order[(i+2)%6] for i in range(6)}
    for key in ('hom','ext1'):
        assert all(regular[key][i][j] == regular[key][tau[i]][tau[j]] for i in range(6) for j in range(6))
    top = highest_degrees(regular['profiles'])
    decisions = []
    for length in (2,3):
        words = list(itertools.product(range(6), repeat=length))
        edges = [(i,j) for i in range(len(words)) for j in range(i)
                 if shifted_words_compatible(top, words[i], 0, words[j], 0)]
        path = base/f'cycle-bound-regular-t{length}.clq'
        with path.open('w') as stream:
            stream.write(f'p edge {len(words)} {len(edges)}\n')
            for i,j in edges:
                stream.write(f'e {i+1} {j+1}\n')
        command = [str(args.clique_solver), str(path), str(2**length+1), '4', '2']
        process = subprocess.run(command, capture_output=True, text=True, check=True)
        assert process.stdout.startswith('found=false '), process.stdout
        decisions.append({'length': length, 'vertices':len(words), 'edges':len(edges), 'command':command,
                          'stdout':process.stdout, 'stderr':process.stderr})
    short_cycles = [exclude_short_cycle(regular, length) for length in (6,7,8)]
    result = {'date':datetime.now().astimezone().isoformat(), 'agent':'/root',
              'command':'uv run python '+' '.join(sys.argv), 'z3_version':z3.get_version_string(),
              'networkx_version':nx.__version__, 'source_field':'GF(2)', 'sccs':sccs,
              'regular_tables':regular, 'clique_decisions':decisions, 'short_cycle_decisions':short_cycles,
              'all_checks_passed':True}
    output = base/'cycle-bound-certificate.json'
    output.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({'output':str(output), 'all_checks_passed':True, 'short_cycle_decisions':short_cycles}), flush=True)


if __name__ == '__main__':
    main()
