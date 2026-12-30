"""Materialize and verify the 110-dimensional rational ARC left module.

Module operations and exact linear algebra use Python QPA. Public matrices act
on columns, opposite to traversal-order arrows. Certificate maps use QPA row
coordinates. --check-list needs only the two tracked Markdown lists; --verify
also checks identification with the saved connecting bimodule and cone.
"""
import argparse
from collections import defaultdict
from datetime import datetime
from fractions import Fraction
from hashlib import sha256
from importlib.metadata import version
import json
from pathlib import Path
import platform
import re
import resource
import time

import qpa

ROOT = Path('data/auslander-reiten-counterexample')
DIMENSIONS = [26, 30, 40, 13, 0, 0, 0, 1]
FIELD = qpa.Field.rational()
ZERO, ONE = FIELD.element(0), FIELD.element(1)
START = time.monotonic()


def log(*items):
    print(round(time.monotonic() - START, 2), *items, flush=True)


def scalar(value):
    value = Fraction(value)
    return FIELD.element(value.numerator, value.denominator)


def text(value):
    return value.numerator if value.denominator == '1' else value.numerator + '/' + value.denominator


def dense(n, m):
    return [[ZERO] * max(1, m) for _ in range(max(1, n))]


def sparse(matrix):
    return [[r, c, text(x)] for r, row in enumerate(matrix)
            for c, x in enumerate(row) if not x.is_zero]


def restore(n, m, entries):
    matrix = dense(n, m)
    seen = set()
    for r, c, value in entries:
        assert 0 <= r < n and 0 <= c < m and (r, c) not in seen
        x = scalar(value)
        assert not x.is_zero
        seen.add((r, c))
        matrix[r][c] = x
    return matrix


def public_matrix(name, source, target, n, m, native):
    # Native rows are input coordinates, hence transpose for public columns.
    return {'name': name, 'quiver_source': source, 'quiver_target': target,
            'shape': [n, m],
            'entries': sorted([[c + 1, r + 1, text(x)]
                               for r, row in enumerate(native) for c, x in enumerate(row)
                               if not x.is_zero])}


def native_matrix(record):
    n, m = record['shape']
    return restore(m, n, [[c - 1, r - 1, x] for r, c, x in record['entries']])


def polynomial(algebra, relation, opposite=False):
    result = algebra.zero()
    for names, coefficient in relation:
        word = algebra.one()
        for name in (reversed(names) if opposite else names):
            word = word * algebra.generator(name + ('_op' if opposite else ''))
        result += word.scale_left(scalar(coefficient))
    return result


def metadata(scope):
    return {'date': datetime.now().astimezone().isoformat(), 'agent': 'OpenAI coding agent',
            'backend': 'Python QPA', 'qpa_version': version('qpa-rust'),
            'python_version': platform.python_version(), 'field': 'Q', 'scope': scope}


def source_records(paths):
    return [{'path': str(path), 'sha256': sha256(path.read_bytes()).hexdigest()} for path in paths]


def check_sources(records):
    for record in records:
        assert sha256(Path(record['path']).read_bytes()).hexdigest() == record['sha256'], record['path']


def parse_algebra_list(path):
    content = path.read_text()
    vertices = re.search(r'^Vertices: (.*)\.$', content, re.M).group(1).split(', ')
    blocks = re.findall(r'```text\n(.*?)\n```', content, re.S)
    assert len(blocks) == 2
    arrows = []
    for line in blocks[0].splitlines():
        match = re.fullmatch(r'(\w+): (\w+) -> (\w+)', line)
        assert match is not None
        name, s, t = match.groups()
        arrows.append([s, t, name])
    relations = []
    for line in blocks[1].splitlines():
        relation = []
        for term in line.replace(' - ', ' + -').split(' + '):
            sign = -1 if term.startswith('-') else 1
            parts = term.removeprefix('-').split('*')
            coefficient = sign * int(parts.pop(0)) if parts[0].isdigit() else sign
            relation.append([parts, str(coefficient)])
        relations.append(relation)
    assert len(vertices) == 8 and len(arrows) == 43 and len(relations) == 106
    return {'vertices': vertices, 'arrows': arrows, 'internal_relations': relations[:62],
            'connecting_relations': relations[62:]}


def check_actions(presentation, payload):
    """Native checked construction; no full-algebra Groebner computation."""
    assert payload['field'] == 'Q'
    assert payload['vertices'] == presentation['vertices']
    assert payload['dimension_vector'] == DIMENSIONS
    assert len(payload['arrow_matrices']) == len(presentation['arrows']) == 43
    vertices = presentation['vertices']
    for (s, t, name), record in zip(presentation['arrows'], payload['arrow_matrices'], strict=True):
        assert (record['quiver_source'], record['quiver_target'], record['name']) == (s, t, name)
        assert record['shape'] == [DIMENSIONS[vertices.index(s)], DIMENSIONS[vertices.index(t)]]
    path = qpa.PathAlgebra(FIELD, qpa.Quiver(vertices, [
        (t, s, name + '_op') for s, t, name in presentation['arrows']]))
    relations = presentation['internal_relations'] + presentation['connecting_relations']
    assert len(relations) == 106
    ideal = path.ideal([polynomial(path, relation, opposite=True) for relation in relations])
    opposite = ideal.quotient_without_groebner_basis()
    module = opposite.module_from_matrices(DIMENSIONS, [
        (r['name'] + '_op', native_matrix(r)) for r in payload['arrow_matrices'] if r['entries']])
    assert module.dimension == 110
    log('all 106 relations checked on the saved arrow matrices')
    return module


def render_list(payload):
    lines = ['# Expanded rational ARC witness', '', 'Field: Q.',
             'Vertices: ' + ', '.join(payload['vertices']) + '.',
             'Dimension vector: ' + ', '.join(map(str, payload['dimension_vector'])) + '.',
             'Total dimension: 110.', '', '## Bases and matrix convention', '',
             'At vertex v of dimension d, the ordered basis is e(v,1), ..., e(v,d).',
             'A zero-dimensional vertex has the empty basis. These are left-module',
             'matrices in the traversal-order convention of',
             '[the algebra presentation](arc-expanded-bound-quiver.md).', '',
             'For a quiver arrow a:s->t, A(a) maps Z_t to Z_s on column vectors.',
             'A listed entry `r c q` means that the coefficient of e(s,r) in',
             'a.e(t,c) is q. Indices start at one. All unlisted entries are zero.',
             'Thus A(a*b)=A(a)A(b). Idempotents act by the corresponding vertex',
             'projections. Every arrow, including each zero matrix, is listed.', '',
             '## All arrow matrices', '', '```text']
    for record in payload['arrow_matrices']:
        n, m = record['shape']
        lines.append(f"{record['name']}: {record['quiver_source']} -> {record['quiver_target']}; shape {n} x {m}")
        lines += [f'{r} {c} {value}' for r, c, value in record['entries']]
        lines.append('end')
    lines += ['```', '',
              'There are 439 nonzero entries in total. This is the complete action',
              'list, not an instruction to extract unspecified matrices.', '',
              'See [the construction and verification record](arc-explicit-witness.md)',
              'for identification with the cone witness, reproducibility, and the',
              'distinction between finite matrix checks and inherited all-degree',
              'Ext vanishing.', '']
    return '\n'.join(lines)


def parse_witness_list(path):
    content = path.read_text()
    assert 'Field: Q.' in content
    vertices = re.search(r'^Vertices: (.*)\.$', content, re.M).group(1).split(', ')
    dimensions = list(map(int, re.search(r'^Dimension vector: (.*)\.$', content, re.M).group(1).split(', ')))
    blocks = re.findall(r'```text\n(.*?)\n```', content, re.S)
    assert len(blocks) == 1
    matrices, current = [], None
    for line in blocks[0].splitlines():
        if current is None:
            match = re.fullmatch(r'(\w+): (\w+) -> (\w+); shape (\d+) x (\d+)', line)
            assert match is not None
            name, s, t, n, m = match.groups()
            current = {'name': name, 'quiver_source': s, 'quiver_target': t,
                       'shape': [int(n), int(m)], 'entries': []}
        elif line == 'end':
            matrices.append(current)
            current = None
        else:
            row, column, coefficient = line.split()
            current['entries'].append([int(row), int(column), str(Fraction(coefficient))])
    assert current is None
    return {'field': 'Q', 'vertices': vertices, 'dimension_vector': dimensions, 'arrow_matrices': matrices}


class Construction:
    def __init__(self, saved=None):
        names = ['arc-diagonal-core-compact', 'arc-connecting-quotient',
                 'arc-basic-connecting-bimodule', 'arc-explicit-presentation',
                 'arc-explicit-presentation-verification']
        self.paths = [ROOT / (name + '.json') for name in names]
        core, rec, basic, self.presentation, verification = [json.loads(p.read_text()) for p in self.paths]
        assert all(r['field'] == 'Q' for r in [core, rec, basic, self.presentation, verification])
        for r in [rec, basic, self.presentation]:
            check_sources(r['source_inputs'])
        assert verification['verified']
        assert verification['presentation_sha256'] == sha256(self.paths[3].read_bytes()).hexdigest()
        if saved:
            check_sources(saved['source_inputs'])
            assert saved['source_inputs'] == source_records(self.paths)
        p = qpa.PathAlgebra(FIELD, qpa.Quiver(core['vertices'], [tuple(a) for a in core['arrows']]))
        R = p.quotient([polynomial(p, relation) for relation in core['relations']])
        assert int(R.dimension()) == 190
        self.opposite = R.opposite()
        self.line = qpa.PathAlgebra(FIELD, qpa.Quiver(['v'], []))
        self.spaces = {}
        self.nodes = rec['graded_vertices']
        self.index = {tuple(k): n for n, k in enumerate(self.nodes)}
        self.dims = rec['graded_dimension_vector']
        edges, actions = rec['arrows'], rec['arrow_actions']

        def action(edge):
            s, t, _, _ = edges[edge]
            return self.linear(self.dims[s], self.dims[t], restore(self.dims[s], self.dims[t], actions[edge]))

        incoming = defaultdict(list)
        for edge, (s, t, side, _) in enumerate(edges):
            if side == 1 and self.nodes[t][1] == 3 and self.dims[s] and self.dims[t]:
                incoming[t].append(edge)
        self.projections, self.offsets = {}, {}
        self.tensor_records = []
        saved_pieces = {r['node_index']: r for r in saved['tensor_components']} if saved else {}
        if saved:
            assert len(saved_pieces) == len(saved['tensor_components'])
        dimensions = [0] * 4
        for n, key in enumerate(self.nodes):
            if key[1] != 3 or not self.dims[n]:
                continue
            rows = [row for e in incoming[n] for row in action(e).vertex_matrices[0]]
            rel = self.linear(len(rows), self.dims[n], rows or dense(0, self.dims[n]))
            projection = rel.cokernel_projection()
            d = projection.range.dimension
            if saved:
                r = saved_pieces[n]
                assert r['dimension'] == d and r['node'] == key
                projection = self.linear(self.dims[n], d, restore(self.dims[n], d, r['projection']))
                assert projection.is_surjective and rel.compose(projection).is_zero
                assert r['offset'] == dimensions[key[0]]
            self.offsets[n] = dimensions[key[0]]
            dimensions[key[0]] += d
            self.projections[n] = projection
            self.tensor_records.append({'node_index': n, 'node': key, 'dimension': d,
                                        'offset': self.offsets[n], 'projection': sparse(projection.vertex_matrices[0])})
        if saved:
            assert len(saved_pieces) == len(self.tensor_records)
        assert dimensions == [20, 28, 32, 8]
        matrices = []
        for ar, (s, t, name) in enumerate(self.opposite.quiver.arrows):
            si = self.opposite.quiver.vertices.index(s)
            ti = self.opposite.quiver.vertices.index(t)
            matrix = dense(dimensions[si], dimensions[ti])
            for edge, (ns, nt, side, a) in enumerate(edges):
                if side != 0 or a != ar or ns not in self.projections or nt not in self.projections:
                    continue
                ps, pt = self.projections[ns], self.projections[nt]
                if not ps.range.dimension or not pt.range.dimension:
                    continue
                h = self.descend(ps, action(edge).compose(pt))
                for r, row in enumerate(h.vertex_matrices[0]):
                    for c, x in enumerate(row):
                        matrix[self.offsets[ns] + r][self.offsets[nt] + c] = x
            matrices.append((name, matrix))
        self.V = self.opposite.module_from_matrices(dimensions, matrices)
        log('tensor module F tensor X', self.V.dimension_vector)

        # Recover the two common-normalization branch coordinates, not just
        # an arbitrary socle vector. Both labels come from the same corner rule.
        key = (3, 3, 10, 1)
        n = self.index[key]
        bn = basic['graded_vertices'].index(list(key))
        labels = basic['component_labels'][bn]
        assert labels.count(2) == labels.count(4) == 1
        quotient = self.linear(len(labels), self.dims[n],
                               restore(len(labels), self.dims[n], rec['quotient_projection'][n]))
        pp = quotient.compose(self.projections[n])
        matrix = dense(len(labels), 2)
        for row, label in enumerate(labels):
            if label in [2, 4]:
                matrix[row][[2, 4].index(label)] = ONE
        branch = self.descend(pp, self.linear(len(labels), 2, matrix))
        self.X = self.opposite.simple_modules()[3]
        XX = qpa.MatrixModule.direct_sum([self.X, self.X])
        matrix = [dense(d, 2 if i == 3 else 0) for i, d in enumerate(dimensions)]
        for row, values in enumerate(branch.vertex_matrices[0]):
            matrix[3][self.offsets[n] + row] = values
        self.branch = self.V.homomorphism_to(XX, matrix)
        assert self.branch.is_surjective
        homs = self.X.hom_basis_to(self.V)
        assert len(homs) == 1
        if saved:
            self.v = self.load_map(self.X, self.V, saved['v'])
        else:
            h = homs[0]
            image = h.compose(self.branch).vertex_matrices[3][0]
            assert not image[0].is_zero
            self.v = h.scale(ONE / image[0])
        assert self.v.is_injective
        assert self.v.compose(self.branch).vertex_matrices[3] == [[ONE, -ONE]]
        self.I = self.opposite.indecomposable_projectives()[3]
        assert self.I.dimension_vector == [6, 2, 8, 6]
        homs = self.X.hom_basis_to(self.I)
        assert len(homs) == 1
        self.j = self.load_map(self.X, self.I, saved['j']) if saved else homs[0]
        assert self.j.is_injective and not self.X.is_projective
        self.VI = qpa.MatrixModule.direct_sum([self.V, self.I])
        vin, iin = self.VI.direct_sum_inclusions()
        self.cone = self.v.compose(vin) + self.j.compose(iin).scale(-ONE)
        assert self.cone.is_injective
        if saved:
            arrow_matrices = saved['arrow_matrices'][:13]
            N = self.opposite.module_from_matrices(DIMENSIONS[:4], [
                (f'a{i}_op', native_matrix(r)) for i, r in enumerate(arrow_matrices)])
            self.projection = self.load_map(self.VI, N, saved['cone_projection'])
            assert self.projection.is_surjective and self.cone.compose(self.projection).is_zero
            assert self.projection.kernel().dimension == 1
        else:
            self.projection = self.cone.cokernel_projection()
        self.N = self.projection.range
        assert self.N.dimension_vector == DIMENSIONS[:4]
        self.inclusion = vin.compose(self.projection)
        assert self.inclusion.is_injective
        Q = self.inclusion.cokernel()
        assert Q.dimension_vector == [6, 2, 8, 5]
        self.hom_Q_N = Q.hom_dimension_to(self.N)
        assert self.hom_Q_N == 12
        log('cone quotient', self.N.dimension_vector, 'Hom(Q,N)', self.hom_Q_N)

    def space(self, n):
        if n not in self.spaces:
            self.spaces[n] = self.line.module_from_integer_matrices([n], [])
        return self.spaces[n]

    def linear(self, n, m, matrix):
        return self.space(n).homomorphism_to(self.space(m), [matrix])

    def descend(self, epimorphism, after):
        assert epimorphism.is_surjective
        kernel = epimorphism.kernel_inclusion()
        assert kernel.compose(after).is_zero
        zero = self.space(0)
        induced = kernel.morphism_on_cokernel(zero.zero_map_to(after.range),
                                              kernel.source.zero_map_to(zero), after)
        identification = kernel.morphism_on_cokernel(zero.zero_map_to(epimorphism.range),
                                                    kernel.source.zero_map_to(zero), epimorphism)
        assert induced is not None and identification is not None and identification.is_isomorphism
        return identification.inverse().compose(induced)

    @staticmethod
    def load_map(source, target, matrices):
        return source.homomorphism_to(target, [restore(n, m, entries)
            for n, m, entries in zip(source.dimension_vector, target.dimension_vector, matrices, strict=True)])

    def arrow_records(self):
        answer = []
        dimensions = self.N.dimension_vector + self.X.dimension_vector
        vertices = self.presentation['vertices']
        for s, t, name in self.presentation['arrows']:
            ns, nt = dimensions[vertices.index(s)], dimensions[vertices.index(t)]
            native = dense(nt, ns)
            if name.startswith('l'):
                native = self.N.arrow_matrices[int(name[1:])]
            elif name.startswith('b'):
                g = self.presentation['connecting_generators'][int(name[1:])]
                key = tuple(g['node'])
                if key[1] == 3:
                    n = self.index[key]
                    row = [ZERO] * self.dims[n]
                    for i, value in g['coordinates']:
                        row[i] = scalar(value)
                    result = self.projections[n].image(self.space(self.dims[n]).element([row]))
                    vector = [[ZERO] * d for d in self.V.dimension_vector]
                    for i, value in enumerate(result.external_representation[0]):
                        vector[key[0]][self.offsets[n] + i] = value
                    image = self.inclusion.image(self.V.element(vector))
                    native = [image.external_representation[key[0]]]
            answer.append(public_matrix(name, s, t, ns, nt, native))
        assert sum(len(r['entries']) for r in answer) == 439
        return answer


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument('--output', type=Path)
    modes.add_argument('--verify', type=Path)
    modes.add_argument('--check-list', type=Path)
    parser.add_argument('--markdown', type=Path)
    parser.add_argument('--algebra-list', type=Path,
                        default=Path('results/auslander-reiten-counterexample/arc-expanded-bound-quiver.md'))
    parser.add_argument('--verification-output', type=Path)
    args = parser.parse_args()
    resource.setrlimit(resource.RLIMIT_AS, (8 * 1024**3, 8 * 1024**3))
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    listed_algebra = parse_algebra_list(args.algebra_list)
    if args.check_list:
        payload = parse_witness_list(args.check_list)
        check_actions(listed_algebra, payload)
        log('PASS: tracked lists alone define a 110-dimensional rational module; identification/all-degree proof not checked in this mode')
        return
    saved = json.loads(args.verify.read_text()) if args.verify else None
    if saved:
        assert saved['dimension'] == 110 and saved['nonzero_entries'] == 439
        # First validate the saved module independently of cone reconstruction.
        check_actions(listed_algebra, saved)
    construction = Construction(saved)
    for key in ['vertices', 'arrows', 'internal_relations', 'connecting_relations']:
        assert listed_algebra[key] == construction.presentation[key]
    arrows = construction.arrow_records()
    checks = {'all_106_relations': True, 'tensor_dimension_vector': construction.V.dimension_vector,
              'Hom_X_V_dimension': 1, 'branch_coordinates_of_v': ['1', '-1'],
              'projective_I_dimension_vector': construction.I.dimension_vector,
              'cone_kernel_dimension': 1, 'V_to_N_injective': True,
              'Hom_Q_N_dimension': construction.hom_Q_N,
              'End_Z_dimension_by_triangular_formula': 1 + construction.hom_Q_N,
              'upper_simple_nonprojective_over_R': True,
              'connecting_maps_match_published_generators': True}
    if saved:
        assert saved['arrow_matrices'] == arrows
        assert saved['checks'] == checks
        payload = saved
    else:
        payload = metadata('Explicit 110-dimensional ARC left-module matrices and a finite cone-identification certificate. The all-degree ARC proof is inherited, not independently audited.')
        payload.update({'vertices': construction.presentation['vertices'], 'dimension_vector': DIMENSIONS,
                        'dimension': 110, 'public_matrix_convention': 'Column vectors, one-based entry indices. For a traversal-order arrow a:s->t, its matrix maps Z_t to Z_s.',
                        'certificate_map_convention': 'QPA row coordinates and zero-based sparse entry indices; I uses the native R-opposite indecomposable-projective basis.',
                        'arrow_matrices': arrows, 'nonzero_entries': 439,
                        'tensor_components': construction.tensor_records,
                        'v': [sparse(m) for m in construction.v.vertex_matrices],
                        'j': [sparse(m) for m in construction.j.vertex_matrices],
                        'cone_projection': [sparse(m) for m in construction.projection.vertex_matrices],
                        'checks': checks, 'source_inputs': source_records(construction.paths)})
        check_actions(listed_algebra, payload)
    if args.markdown:
        if not saved:
            args.markdown.write_text(render_list(payload))
        listed = parse_witness_list(args.markdown)
        for key in listed:
            assert listed[key] == payload[key]
    if saved:
        log('VERIFIED: saved matrices, tensor quotients, normalized cone, connecting-arrow identification')
        if args.verification_output:
            report = metadata('Saved rational witness matrices, all 106 relations, optional readable-list equality, and finite cone identification. Not an independent all-degree ARC audit.')
            report.update({'verified': True, 'dimension': 110, 'dimension_vector': DIMENSIONS,
                           'nonzero_entries': 439, 'checks': checks,
                           'witness_sha256': sha256(args.verify.read_bytes()).hexdigest(),
                           'markdown_sha256': sha256(args.markdown.read_bytes()).hexdigest() if args.markdown else None,
                           'algebra_markdown_sha256': sha256(args.algebra_list.read_bytes()).hexdigest(),
                           'elapsed_seconds': time.monotonic() - START,
                           'maxrss_kib': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss})
            args.verification_output.write_text(json.dumps(report, indent=2) + '\n')
    else:
        payload['elapsed_seconds'] = time.monotonic() - START
        payload['maxrss_kib'] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        args.output.write_text(json.dumps(payload, indent=2) + '\n')
        log('saved', args.output)


if __name__ == '__main__':
    main()
