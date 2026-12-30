"""Certify a six-module wild framing and audit its simplest bimodule lift."""
import importlib.metadata
import json
import platform
from datetime import datetime
from pathlib import Path

import qpa


def main():
    field = qpa.Field.prime(7)
    count = 6
    points = [(1, 1), (2, 2), (3, 5), (5, 3), (4, 4), (7, 7)]
    identity = [[int(i == j) for j in range(count)] for i in range(count)]
    diagonal = [[i * int(i == j) for j in range(count)] for i in range(count)]
    frame_arrows = [('c0', 'c1', name) for name in ('x', 'y', 'z')]
    frame = qpa.PathAlgebra(field, qpa.Quiver(['c0', 'c1'], frame_arrows)).quotient([])
    frame_modules, radicals = [], []
    for i in range(count):
        third = [[int(a == i and b != i) for b in range(count)] for a in range(count)]
        frame_modules.append(frame.module_from_integer_matrices(
            [count, count], [('x', identity), ('y', diagonal), ('z', third)]))
        labels = [j for j in range(count) if j != i]
        radical_identity = [[int(a == b) for b in range(count - 1)] for a in range(count - 1)]
        radical_diagonal = [[labels[a] * int(a == b) for b in range(count - 1)] for a in range(count - 1)]
        radicals.append(frame.module_from_integer_matrices(
            [count - 1, count - 1], [('x', radical_identity), ('y', radical_diagonal)]))
    frame_hom = [[len(v.hom_basis_to(w) or []) for w in frame_modules] for v in frame_modules]
    frame_ext = [[v.ext1(w).dimension for w in frame_modules] for v in frame_modules]
    kernel_hom = [[len(v.hom_basis_to(w) or []) for w in radicals] for v in frame_modules]
    assert frame_hom == [[1] * count for _ in range(count)]
    assert frame_ext == [[37] * count for _ in range(count)]
    assert kernel_hom == [[int(i != j) for j in range(count)] for i in range(count)]
    print('Verified wild framing Hom kernels: I+K=J_6.', flush=True)

    arrows = frame_arrows + [('c1', 'h0', f'd{i}') for i in range(count)]
    arrows += [('h0', 'h1', f'a{i}') for i in range(3)]
    arrows += [('h1', 'h2', f'b{i}') for i in range(3)]
    parent = qpa.PathAlgebra(field, qpa.Quiver(['c0', 'c1', 'h0', 'h1', 'h2'], arrows))
    a = [parent.generator(f'a{i}') for i in range(3)]
    b = [parent.generator(f'b{i}') for i in range(3)]
    x, y, z = [parent.generator(name) for name in ('x', 'y', 'z')]
    relations = [a[0]*b[2] - a[1]*b[0], a[0]*b[2] - a[1]*b[2],
                 a[0]*b[1] - a[2]*b[0], a[0]*b[1] - a[2]*b[1]]
    for i, (left, right) in enumerate(points):
        d = parent.generator(f'd{i}')
        alpha, beta = [(left >> s) & 1 for s in range(3)], [(right >> s) & 1 for s in range(3)]
        p, q = alpha.index(1), beta.index(1)
        relations += [y*d - (x*d).scale_left(field.element(i)), z*d]
        relations += [d*a[s] - (d*a[p]).scale_left(field.element(alpha[s])) for s in range(3) if s != p]
        relations += [d*a[p]*b[s] - (d*a[p]*b[q]).scale_left(field.element(beta[s])) for s in range(3) if s != q]
    algebra = parent.quotient(relations)
    assert int(algebra.dimension()) == 55
    lifts = []
    for i, (left, right) in enumerate(points):
        third = [[int(a == i and b != i) for b in range(count)] for a in range(count)]
        matrices = [('x', identity), ('y', diagonal), ('z', third)]
        matrices += [(f'd{j}', [[int(j == i and row == i)] for row in range(count)]) for j in range(count)]
        matrices += [(f'a{s}', [[(left >> s) & 1]]) for s in range(3)]
        matrices += [(f'b{s}', [[(right >> s) & 1]]) for s in range(3)]
        lifts.append(algebra.module_from_integer_matrices([count, count, 1, 1, 1], matrices))
    hom = [[len(v.hom_basis_to(w) or []) for w in lifts] for v in lifts]
    assert hom == [[1] * count for _ in range(count)]
    chains = [[v] for v in lifts]
    for chain in chains:
        for _ in range(3):
            chain.append(chain[-1].first_syzygy())
    ext = [[[chains[i][degree - 1].ext1(lifts[j]).dimension for j in range(count)]
            for i in range(count)] for degree in range(1, 5)]
    for i in range(count):
        for j in range(count):
            expected = [31 - int(i == j), 0, 6 + int(i + j == 5),
                        37 - int(i == j) + int(i + j == 5)]
            assert [ext[p][i][j] for p in range(4)] == expected, (i, j, expected)
    result = {'date': datetime.now().astimezone().isoformat(), 'agent': '/root',
              'command': 'uv run python experiments/boundedness-counterexample/wild-regular-framing.py',
              'engine': 'qpa-rust', 'engine_version': importlib.metadata.version('qpa-rust'),
              'python_version': platform.python_version(), 'field': 'GF(7)',
              'conventions': 'Right modules; row action; paths traversed left to right',
              'frame_dimension_vectors': [[6, 6]] * 6, 'parameters': list(range(6)),
              'frame_hom': frame_hom, 'frame_ext1': frame_ext, 'frame_to_radical_hom': kernel_hom,
              'algebra_dimension': 55, 'algebra_rank': 5, 'arrows': arrows,
              'old_module_arrow_bits': points, 'lift_dimension_vectors': [[6, 6, 1, 1, 1]] * 6,
              'lift_hom': hom, 'lift_ext1_through_ext4': ext,
              'self_orthogonal': False, 'boundedness_counterexample': False,
              'all_checks_passed': True}
    output = Path('data/boundedness-counterexample/wild-regular-framing.json')
    output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'output': str(output), 'all_checks_passed': True,
                      'self_ext1': ext[0][0][0], 'self_ext4': ext[3][0][0]}), flush=True)


if __name__ == '__main__':
    main()
