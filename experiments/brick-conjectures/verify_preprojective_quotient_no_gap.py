"""Replay no-gap certificates for ALL quotients of finite-Dynkin preprojectives.

This does not rebuild layer ideals or trust their words/Weyl indices. It checks
the stored objects directly with source-faithful QPA and certifies their number
using a separate exhaustive finite Weyl-group enumeration. Mathematical input:
IRRT's bijection between bricks and join-irreducibles in finite weak order.
See results/brick-conjectures/preprojective-quotient-no-gap.md for exact scope.

Usage (from this repository, with its declared qpa dependency):
  uv run python experiments/brick-conjectures/verify_preprojective_quotient_no_gap.py certificates... --output out.json
Add --require-thin-full-support to require a thin_full_support_witness index
in every brick entry. Any such indices present are checked even without the flag.
The only inputs are the named certificate files; no other scratch code is imported.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
import hashlib
import importlib.metadata
import json
from math import factorial
from pathlib import Path
import time

import qpa


def diagram(kind: str, rank: int) -> tuple[list[tuple[int, int]], int]:
    if kind == 'A' and rank >= 1:
        return [(i, i + 1) for i in range(rank - 1)], factorial(rank + 1)
    if kind == 'D' and rank >= 4:
        return [(0, 2), (1, 2)] + [(i, i + 1) for i in range(2, rank - 1)], 2 ** (rank - 1) * factorial(rank)
    if kind == 'E' and rank in (6, 7, 8):
        return [(i, i + 1) for i in range(rank - 2)] + [(2, rank - 1)], {6: 51840, 7: 2903040, 8: 696729600}[rank]
    raise ValueError(f'Unsupported finite simply-laced diagram {kind}{rank}')


def count_join_irreducibles(kind: str, rank: int) -> dict:
    """Close the integer simple-reflection group by left multiplication.

    A matrix is row-major. Left reflection s_i replaces row i with minus
    itself plus the adjacent rows. Right descents are its negative columns.
    Thus this traversal differs from the producer's increasing right weak
    order traversal; no producer indices or words enter the count.
    """
    edges, expected = diagram(kind, rank)
    if expected > 100000:
        raise ValueError('This bounded replay supports Weyl groups of order at most 100000')
    adjacent = [[] for _ in range(rank)]
    for i, j in edges:
        adjacent[i].append(j)
        adjacent[j].append(i)
    identity = tuple(int(i == j) for i in range(rank) for j in range(rank))
    queue = [identity]
    seen = {identity}
    descent_histogram = [0] * (rank + 1)
    for matrix in queue:
        descents = 0
        for j in range(rank):
            column = matrix[j::rank]
            positive = all(x >= 0 for x in column)
            negative = all(x <= 0 for x in column)
            assert positive != negative, ('Non-root column', kind, rank, matrix, j)
            descents += negative
        descent_histogram[descents] += 1
        for i in range(rank):
            start = i * rank
            row = tuple(-matrix[start + j] + sum(matrix[h * rank + j] for h in adjacent[i]) for j in range(rank))
            product = matrix[:start] + row + matrix[start + rank:]
            if product not in seen:
                seen.add(product)
                queue.append(product)
                assert len(queue) <= expected, ('Exceeded known Weyl-group order', kind, rank)
    assert len(queue) == expected, (kind, rank, len(queue), expected)
    assert descent_histogram[0] == descent_histogram[-1] == 1
    return {'order': len(queue), 'known_order': expected,
            'join_irreducibles': descent_histogram[1], 'descent_histogram': descent_histogram}


def algebra(kind: str, rank: int, characteristic: int):
    edges, _ = diagram(kind, rank)
    arrows = []
    for h, (i, j) in enumerate(edges):
        arrows.extend([(str(i), str(j), f'a{h}'), (str(j), str(i), f'b{h}')])
    path_algebra = qpa.PathAlgebra(qpa.Field.prime(characteristic), qpa.Quiver([str(i) for i in range(rank)], arrows))
    relations = [path_algebra.zero() for _ in range(rank)]
    for h, (i, j) in enumerate(edges):
        forward, backward = path_algebra.generator(f'a{h}'), path_algebra.generator(f'b{h}')
        relations[i] = relations[i] + forward * backward
        relations[j] = relations[j] - backward * forward
    return path_algebra.quotient(relations), arrows


def replay(path: Path, *, require_thin_full_support: bool = False) -> dict:
    started = time.monotonic()
    raw = path.read_bytes()
    data = json.loads(raw)
    kind, rank, characteristic = data['kind'], data['rank'], data['field']
    assert characteristic == 5, 'This replay is scoped to the recorded characteristic-five search'
    entries = data['bricks']
    if require_thin_full_support:
        assert all('thin_full_support_witness' in entry for entry in entries), 'Missing required thin full-support witness'
    weyl = count_join_irreducibles(kind, rank)
    weyl_seconds = time.monotonic() - started
    assert data['weyl_count'] == weyl['order']
    assert data['join_irreducible_count'] == weyl['join_irreducibles']
    assert len(entries) == weyl['join_irreducibles']
    A, arrows = algebra(kind, rank, characteristic)
    assert int(A.dimension()) == data['algebra_dimension']
    assert [list(arrow) for arrow in arrows] == data['arrows']
    print(f'{kind}{rank}: Weyl count {weyl["order"]}, required bricks {len(entries)}; reconstructing', flush=True)
    modules = []
    groups = defaultdict(list)
    pair_count = 0
    for index, entry in enumerate(entries):
        dims = entry['dimension_vector']
        assert len(dims) == rank and all(type(d) is int and d >= 0 for d in dims)
        assert entry['dimension'] == sum(dims) > 0
        assert len(entry['arrow_matrices']) == len(arrows)
        matrices = [(name, matrix) for (source, target, name), matrix in zip(arrows, entry['arrow_matrices'])
                    if dims[int(source)] and dims[int(target)]]
        M = A.module_from_integer_matrices(dims, matrices)
        assert list(M.dimension_vector) == dims
        end_dimension = len(M.hom_basis_to(M))
        assert end_dimension == entry['endomorphism_dimension'] == 1, ('Non-brick', index, end_dimension)
        group = groups[tuple(dims)]
        for previous in group:
            assert not M.isomorphic_to(modules[previous]), ('Duplicate bricks', index, previous)
            pair_count += 1
        group.append(index)
        modules.append(M)
    module_seconds = time.monotonic() - started - weyl_seconds
    witnesses = []
    thin_witnesses = []
    for index, (M, entry) in enumerate(zip(modules, entries)):
        nonsimple = sum(entry['dimension_vector']) > 1
        has_thin_witness = 'thin_full_support_witness' in entry
        if not nonsimple and not has_thin_witness:
            continue
        annihilator = M.annihilator()
        if nonsimple:
            predecessor = entry.get('predecessor_in_faithful_quotient')
            assert type(predecessor) is int and 0 <= predecessor < len(modules), ('Missing predecessor', index)
            N = modules[predecessor]
            assert N.dimension == M.dimension - 1, ('Wrong predecessor dimension', index, predecessor)
            basis = N.basis_elements()
            for generator in annihilator:
                action = generator.quotient_element
                assert all(vector.act_by_quotient_element(action).is_zero for vector in basis), ('Annihilator containment failed', index, predecessor)
            witnesses.append({'brick': index, 'predecessor': predecessor,
                              'dimension': M.dimension, 'annihilator_dimension': len(annihilator)})
        if has_thin_witness:
            thin_index = entry['thin_full_support_witness']
            assert type(thin_index) is int and 0 <= thin_index < len(modules), ('Invalid thin full-support witness', index)
            N = modules[thin_index]
            expected_dims = [int(d > 0) for d in entry['dimension_vector']]
            assert list(N.dimension_vector) == expected_dims, ('Wrong thin full-support dimension vector', index, thin_index)
            basis = N.basis_elements()
            for generator in annihilator:
                action = generator.quotient_element
                assert all(vector.act_by_quotient_element(action).is_zero for vector in basis), ('Thin full-support annihilator containment failed', index, thin_index)
            thin_witnesses.append({'brick': index, 'thin_full_support_witness': thin_index,
                                   'support_indicator': expected_dims})
    assert data.get('quotient_gaps') == []
    total_seconds = time.monotonic() - started
    result = {'certificate': str(path.resolve()), 'sha256': hashlib.sha256(raw).hexdigest(),
              'kind': kind, 'rank': rank, 'field': characteristic,
              'algebra_dimension': int(A.dimension()), 'weyl': weyl,
              'brick_count': len(modules), 'dimension_vector_groups': len(groups),
              'nonisomorphism_pairs_checked': pair_count,
              'nonsimple_predecessors_verified': len(witnesses),
              'thin_full_support_witnesses_verified': len(thin_witnesses),
              'all_bricks_have_thin_full_support_witnesses': len(thin_witnesses) == len(modules),
              'brick_dimensions': sorted({M.dimension for M in modules}),
              'absolute_bricks': True, 'exhaustive_by_IRRT_cardinality': True,
              'all_quotients_no_gap_over_F5bar': True,
              'weyl_seconds': weyl_seconds, 'module_seconds': module_seconds,
              'annihilator_seconds': total_seconds - weyl_seconds - module_seconds,
              'seconds': total_seconds, 'witnesses': witnesses, 'thin_full_support_witnesses': thin_witnesses}
    print(f'{kind}{rank}: PASS {len(modules)} absolute bricks, {pair_count} nonisomorphism pairs, {len(witnesses)} predecessors, {len(thin_witnesses)} thin full-support witnesses, {total_seconds:.3f}s', flush=True)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('certificates', nargs='+', type=Path)
    parser.add_argument('--output', required=True, type=Path)
    parser.add_argument('--require-thin-full-support', action='store_true',
                        help='require and verify a thin_full_support_witness index for every stored brick')
    args = parser.parse_args()
    started = time.monotonic()
    report = {'verifier': str(Path(__file__).resolve()),
              'verifier_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'engine': 'qpa-rust', 'engine_version': importlib.metadata.version('qpa-rust'),
              'conventions': 'right modules, row matrices, traversal-order products',
              'mathematical_input': 'IRRT brick/join-irreducible bijection for Dynkin preprojective algebras, valid over every field',
              'require_thin_full_support': args.require_thin_full_support,
              'limitations': ['Characteristic five and its algebraic closure only',
                              'No representation-finiteness assertion for preprojective algebras or their quotients',
                              'Does not check producer layer-ideal construction, reduced words or Weyl indices',
                              'No assertion of codimension-one submodule/quotient accessibility'],
              'cases': []}
    for path in args.certificates:
        report['cases'].append(replay(path, require_thin_full_support=args.require_thin_full_support))
        args.output.write_text(json.dumps(report, indent=2) + '\n')
    report['seconds'] = time.monotonic() - started
    args.output.write_text(json.dumps(report, indent=2) + '\n')


if __name__ == '__main__':
    main()
