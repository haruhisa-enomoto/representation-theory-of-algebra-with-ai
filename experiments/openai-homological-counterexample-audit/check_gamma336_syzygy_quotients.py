"""Verify quotient obstructions for the first syzygies of the Gamma336 family."""

import argparse
from collections import Counter
from datetime import datetime
from hashlib import sha256
from importlib.metadata import version
import json
from math import comb
from pathlib import Path

import qpa
import sympy as sp

def build_algebra(arrows, relations, gamma=False):
    if gamma:
        arrows = [a for a in arrows if a[2][0] not in 'uv']
        relations = relations[:45]
    field = qpa.Field.rational()
    quiver = qpa.Quiver([str(i) for i in range(5)], [tuple(a) for a in arrows])
    path_algebra = qpa.PathAlgebra(field, quiver)
    rels = []
    for terms in relations:
        r = path_algebra.zero()
        for coefficient, word in terms:
            r = r + path_algebra.element(quiver.path(word)).scale_left(field.element(coefficient))
        rels.append(r)
    return path_algebra.quotient(rels)


def wedge(a, b):
    """Exterior-basis encoding only, for the supplied module matrices."""
    if a & b:
        return 0, 0
    inversions = sum((b & ((1 << i) - 1)).bit_count() for i in range(4) if a >> i & 1)
    return a | b, (-1) ** inversions


def d0(mask):
    generators = [i for i in range(4) if mask >> i & 1]
    differentials = {0: [(-2, 4, 1)], 1: [(2, 4, 2)], 2: [(-1, 1, 2)], 3: []}
    result = Counter()
    for j, x in enumerate(generators):
        for c, a, b in differentials[x]:
            seq = [1 << y for y in generators[:j]] + [a, b] + [1 << y for y in generators[j + 1:]]
            target, coefficient = 0, c * (-1) ** j
            for factor in seq:
                target, sign = wedge(target, factor)
                coefficient *= sign
            result[target] += coefficient
    return {a: c for a, c in result.items() if c}


def module(algebra, m):
    bases = [[(mask, j) for mask in range(16) if mask.bit_count() == 4 - i
              for j in range(m + 1)] for i in range(5)]
    positions = [{v: n for n, v in enumerate(b)} for b in bases]
    actions = []
    for i in range(4):
        for x in 'EFHts':
            matrix = [[0] * len(bases[i]) for _ in bases[i + 1]]
            for row, (mask, j) in enumerate(bases[i + 1]):
                if x != 's':
                    target, c = wedge(1 << 'EFHt'.index(x), mask)
                    if c:
                        matrix[row][positions[i][target, j]] += c
                else:
                    for target, c in d0(mask).items():
                        matrix[row][positions[i][target, j]] += c
                    for a, v, c in [(0, j - 1, j), (1, j + 1, m - j),
                                    (2, j, m - 2 * j), (3, j, -m)]:
                        target, sign = wedge(1 << a, mask)
                        if c and sign:
                            matrix[row][positions[i][target, v]] += sign * c
            actions.append((f'{x}{i}', matrix))
    # The checked QPA constructor supplies zero return-arrow actions.
    return algebra.module_from_matrices([len(b) for b in bases], actions)


def matrices(values):
    return [[[str(x) for x in row] for row in component] for component in values]


def transfer(module, source_algebra, target_algebra):
    return target_algebra.module_from_matrices(module.dimension_vector,
        [(arrow[2], matrix) for arrow, matrix in
         zip(source_algebra.quiver.arrows, module.arrow_matrices)
         if module.dimension_vector[int(arrow[0])] and module.dimension_vector[int(arrow[1])]])


def graded_cartan(algebra, z):
    matrix = sp.zeros(5)
    for element in algebra.canonical_basis():
        path = element.leading_monomial
        matrix[int(path.source), int(path.target)] += z**path.length
    return matrix


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--presentation', type=Path, default=Path(
        'data/openai-homological-counterexample-audit/gamma336-verification.json'))
    parser.add_argument('--graded-evidence', type=Path, default=Path(
        'data/openai-homological-counterexample-audit/gamma336-graded-reductions.json'))
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    source = json.loads(args.presentation.read_text())
    evidence = json.loads(args.graded_evidence.read_text())
    assert evidence['presentation_sha256'] == sha256(args.presentation.read_bytes()).hexdigest()
    assert len(evidence['single_path_quotients']) == 256
    original = build_algebra(source['arrows'], source['relations'])
    z, t = sp.symbols('z t')
    full = graded_cartan(original, z)
    assert full == sp.Matrix([[sp.sympify(x) for x in row]
                             for row in evidence['base_graded_cartan']])
    hilbert = sp.Matrix([[comb(4, i)*z**(4-i) for i in range(5)]])
    first_hilbert = full[4, :] - hilbert
    shifted = sp.Matrix([[sp.expand(first_hilbert[j]*z**(j-4)).subs(z**2, t)
                          for j in range(5)]])
    candidate_rows, cache, screens = [], {}, []
    for row in evidence['single_path_quotients']:
        matrix = sp.Matrix([[sp.sympify(x) for x in r] for r in row['graded_cartan']])
        key = tuple(matrix)
        if key not in cache:
            reduced = sp.Matrix(5, 5, lambda i, j:
                sp.expand(matrix[i, j]*z**(j-i)).subs(z**2, t))
            assert not any(x.has(z) for x in reduced)
            euler = [sp.cancel(x) for x in shifted*reduced.inv(method='DM')]
            cache[key] = {'passes': all(sp.denom(x).is_constant() for x in euler),
                          'shifted_euler_coordinates': [str(x) for x in euler]}
        record = {'killed_path': row['killed_path'], 'dimension': row['dimension'], **cache[key]}
        screens.append(record)
        if record['passes']:
            candidate_rows.append(row)
    assert len(candidate_rows) == 62
    print('PASS: 256 first-syzygy Hilbert tests, 62 passing', flush=True)

    first = module(original, 1).first_syzygy()
    assert first.dimension_vector == [int(2*x.subs(z, 1)) for x in first_hilbert]
    original_common = original.as_quiver_algebra()
    certificates = []
    for row in sorted(candidate_rows, key=lambda r: -r['dimension']):
        word = row['killed_path']
        quotient = build_algebra(source['arrows'], source['relations'] + [[(1, word)]])
        assert int(quotient.dimension()) == row['dimension']
        assert graded_cartan(quotient, z) == sp.Matrix(
            [[sp.sympify(x) for x in r] for r in row['graded_cartan']])
        record = {'killed_path': word, 'dimension': row['dimension'],
                  'cartan': quotient.cartan_matrix()}
        try:
            target = transfer(first, original, quotient)
        except qpa.RelationNotSatisfiedError:
            assert word in [['u3'], ['v3']]
            record['eligible'] = False
            certificates.append(record)
            continue
        record['eligible'] = True
        inverse = sp.Matrix(quotient.cartan_matrix()).inv()
        if tuple(word) in FITTING_WITNESSES:
            index, exponent = FITTING_WITNESSES[tuple(word)]
            syzygy = target.nth_syzygy(3)
            endomorphism = syzygy.hom_basis_to(syzygy)[index]
            power = endomorphism
            for _ in range(exponent-1):
                power = power.compose(endomorphism)
            image = power.image_module()
            assert power.compose(power).image_module().dimension == image.dimension
            coordinates = sp.Matrix([image.dimension_vector])*inverse
            assert any(x.q != 1 for x in coordinates)
            record['witness'] = {
                'kind': 'stable image of an endomorphism', 'syzygy_degree': 3,
                'syzygy_dimension_vector': syzygy.dimension_vector,
                'endomorphism_basis_index': index, 'power': exponent,
                'power_vertex_matrices': matrices(power.vertex_matrices),
                'summand_dimension_vector': image.dimension_vector,
                'euler_coordinates': [str(x) for x in coordinates]}
        else:
            element = original.element(original.original_path_algebra.element(original.quiver.path(word)))
            ideal = original_common.element_as_indec_projective(
                qpa.QuiverAlgebraElement.from_quotient_element(element)).hom_from_projective().image_module()
            ideal = transfer(ideal, original, quotient)
            coordinates = sp.Matrix([ideal.dimension_vector])*inverse
            assert any(x.q != 1 for x in coordinates)
            syzygy = target.nth_syzygy(2)
            witness = None
            for gi, projection in enumerate(syzygy.hom_basis_to(ideal)):
                for hi, inclusion in enumerate(ideal.hom_basis_to(syzygy)):
                    if inclusion.compose(projection).is_isomorphism:
                        witness = {
                            'kind': 'split copy of the killed right ideal', 'syzygy_degree': 2,
                            'syzygy_dimension_vector': syzygy.dimension_vector,
                            'projection_basis_index': gi, 'inclusion_basis_index': hi,
                            'projection_vertex_matrices': matrices(projection.vertex_matrices),
                            'inclusion_vertex_matrices': matrices(inclusion.vertex_matrices),
                            'ideal_arrow_matrices': matrices(ideal.arrow_matrices),
                            'summand_dimension_vector': ideal.dimension_vector,
                            'euler_coordinates': [str(x) for x in coordinates]}
                        break
                if witness is not None:
                    break
            assert witness is not None, word
            record['witness'] = witness
        certificates.append(record)
        print(f"PASS: dimension {row['dimension']}, {word}", flush=True)

    assert sum(not r['eligible'] for r in certificates) == 2
    assert sum(r['eligible'] for r in certificates) == 60
    result = {'date': datetime.now().astimezone().isoformat(), 'agent': '/root',
              'backend': 'qpa-rust', 'version': version('qpa-rust'),
              'sympy_version': sp.__version__, 'field': 'Q',
              'convention': 'right modules; traversal products; inherited path grading',
              'script_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
              'presentation_sha256': sha256(args.presentation.read_bytes()).hexdigest(),
              'graded_evidence_sha256': sha256(args.graded_evidence.read_bytes()).hexdigest(),
              'first_syzygy_Hilbert_vector_for_m0': [str(x) for x in first_hilbert],
              'screen': screens, 'certificates': certificates,
              'scope': 'The first-syzygy family fails on all 256 single canonical '
                       'return-path quotients: 194 graded obstructions; two ineligible '
                       'at m=1; 60 infinite-pd m=1 witnesses. No finitistic-dimension bound.'}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print('PASS: first-syzygy family excluded in all 256 cases', flush=True)




# Frozen discovery indices; the replay checks the maps and their stable images.
FITTING_WITNESSES = {('E3', 'F2', 'H1', 't0', 'u0'): (235, 1),
 ('E3', 'F2', 'H1', 't0', 'v0'): (237, 1),
 ('E3', 'F2', 'H1', 'u1'): (296, 1),
 ('E3', 'F2', 'H1', 'v1'): (296, 1),
 ('E3', 'F2', 't1', 'u1'): (296, 1),
 ('E3', 'F2', 't1', 'v1'): (296, 1),
 ('E3', 'H2', 's1', 'v1'): (451, 1),
 ('E3', 'H2', 't1', 'v1'): (295, 1),
 ('E3', 'H2', 'v2'): (250, 1),
 ('E3', 's2', 'v2'): (316, 1),
 ('E3', 't2', 's1', 'v1'): (451, 1),
 ('E3', 't2', 'v2'): (250, 1),
 ('F3', 'H2', 's1', 'u1'): (451, 1),
 ('F3', 'H2', 't1', 'u1'): (295, 1),
 ('F3', 'H2', 'u2'): (250, 1),
 ('F3', 's2', 'u2'): (316, 1),
 ('F3', 't2', 's1', 'u1'): (451, 1),
 ('F3', 't2', 'u2'): (250, 1)}


if __name__ == '__main__':
    main()
