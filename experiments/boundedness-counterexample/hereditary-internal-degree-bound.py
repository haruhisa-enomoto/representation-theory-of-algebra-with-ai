"""Verify a strict internal-degree potential for the fourteen a31 modules."""
import importlib.metadata
import json
import platform
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import qpa
import z3
from lib.presilting_window_qpa import hom_data, module_data


def main():
    base = Path('data/boundedness-counterexample/hereditary-hom-cycles')
    source = json.loads((base / 'a31-profiles.json').read_text())
    arrows = [('v0', 'v1', 'f'), ('v1', 'v2', 't'), ('v2', 'v3', 'h'), ('v0', 'v3', 'g')]
    algebra = qpa.PathAlgebra(qpa.Field.prime(2), qpa.Quiver([f'v{i}' for i in range(4)], arrows)).quotient([])
    modules = [algebra.module_from_integer_matrices(d, [(a, [[1]]) for s, t, a in arrows
               if d[int(s[1:])] and d[int(t[1:])]]) for d in source['dims'][:6]]
    modules += list(algebra.indecomposable_projectives()) + list(algebra.indecomposable_injectives())
    assert [list(m.dimension_vector) for m in modules] == source['dims']
    specs, degrees = [], []
    for index, module in enumerate(modules):
        dims, mats = module_data(module)
        variables = [[z3.Int(f'g{index}_{v}_{a}') for a in range(n)] for v, n in enumerate(dims)]
        solver = z3.Solver()
        for (s, t, _), matrix in zip(arrows, mats):
            assert all(sum(row) <= 1 for row in matrix)
            assert all(sum(row[b] for row in matrix) <= 1 for b in range(len(matrix[0]) if matrix else 0))
            for a, row in enumerate(matrix):
                for b, entry in enumerate(row):
                    if entry:
                        solver.add(variables[int(t[1:])][b] == variables[int(s[1:])][a] + 1)
        assert solver.check() == z3.sat
        model = solver.model()
        grading = [[model.eval(v, model_completion=True).as_long() for v in row] for row in variables]
        degrees.append(grading)
        specs.append({'dims': dims, 'arrow_matrices': mats, 'basis_degrees': grading})
    hom_degrees = []
    for i, module in enumerate(modules):
        row = []
        for j, target in enumerate(modules):
            basis = module.hom_basis_to(target) or []
            assert len(basis) == source['hom'][i][j]
            result = []
            for mapping in basis:
                support = {degrees[j][v][b] - degrees[i][v][a]
                           for v, matrix in enumerate(hom_data(mapping))
                           for a, matrix_row in enumerate(matrix)
                           for b, entry in enumerate(matrix_row) if entry}
                assert len(support) == 1, (i, j, support)
                result.append(support.pop())
            row.append(result)
        hom_degrees.append(row)
    solver = z3.Solver()
    potentials = [z3.Int(f'p{i}') for i in range(len(modules))]
    solver.add(potentials[0] == 0)
    for i in range(len(modules)):
        for j in range(len(modules)):
            if i != j and hom_degrees[i][j] and not source['ext1'][i][j]:
                solver.add(3 * min(hom_degrees[i][j]) >= potentials[j] - potentials[i] + 1)
    assert solver.check() == z3.sat
    model = solver.model()
    values = [model.eval(v).as_long() for v in potentials]
    for i in range(len(modules)):
        for j in range(len(modules)):
            if i != j and hom_degrees[i][j] and not source['ext1'][i][j]:
                assert 3 * min(hom_degrees[i][j]) > values[j] - values[i]
    cycle = [0, 5, 2, 4, 1, 3]
    cycle_degrees = [hom_degrees[i][j][0] for i, j in zip(cycle, cycle[1:] + cycle[:1])]
    assert sum(cycle_degrees) == 2
    words = json.loads((base / 'eight-cycle-certificate.json').read_text())['words']
    tensor_edge_degrees = [sum(hom_degrees[a][b][0] for a, b in zip(u, v))
                           for u, v in zip(words, words[1:] + words[:1])]
    assert sum(tensor_edge_degrees) == 12
    result = {'date': datetime.now().astimezone().isoformat(), 'agent': '/root',
              'command': 'uv run python experiments/boundedness-counterexample/hereditary-internal-degree-bound.py',
              'engine': 'qpa-rust', 'engine_version': importlib.metadata.version('qpa-rust'),
              'python_version': platform.python_version(), 'z3_version': z3.get_version_string(),
              'field': 'GF(2)', 'conventions': 'Right modules; row action; all arrows degree one',
              'source_names': source['names'], 'arrows': arrows, 'modules': specs,
              'hom_basis_degrees': hom_degrees, 'hom_only_cycle_degrees': cycle_degrees,
              'eight_cycle_edge_degrees': tensor_edge_degrees,
              'eight_cycle_graded_determinant': '1-z^12',
              'potential_denominator': 3, 'potential_numerators': values,
              'all_arrow_matrices_partial_permutations': True, 'all_checks_passed': True}
    output = base / 'internal-degree-bound.json'
    output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'output': str(output), 'potential_numerators': values,
                      'cycle_degrees': cycle_degrees, 'all_checks_passed': True}), flush=True)


if __name__ == '__main__':
    main()
