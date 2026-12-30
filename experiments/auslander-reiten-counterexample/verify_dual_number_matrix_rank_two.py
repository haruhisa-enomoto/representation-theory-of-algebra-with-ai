"""Compute the self-Ext of the reduced residue permutation module in rank two."""

from importlib.metadata import version
from itertools import product
import json
from pathlib import Path
import platform

import qpa
from sympy.polys.domains import GF
from sympy.polys.matrices import DomainMatrix


DESTINATION = Path('data/auslander-reiten-counterexample/dual-number-matrix-rank-two.json')


def entry(matrix, row, column):
    return (matrix >> (2 * row + column)) & 1


def binary_product(left, right):
    result = 0
    for row, column in product(range(2), repeat=2):
        value = sum(entry(left, row, i) * entry(right, i, column) for i in range(2)) % 2
        result |= value << (2 * row + column)
    return result


def binary_action(matrix, vector):
    result = 0
    for row in range(2):
        value = sum(entry(matrix, row, i) * ((vector >> i) & 1) for i in range(2)) % 2
        result |= value << row
    return result


def nilpotent_corner(characteristic):
    # Object representatives are zero and the nilpotent size-two Jordan block.
    field = qpa.Field.prime(characteristic)
    zero, one = field.element(0), field.element(1)
    matrices = range(16)
    times = [[binary_product(a, b) for b in matrices] for a in matrices]
    basis = [(u, s) for u, s in product(matrices, repeat=2)
             if times[u][s] in (0, 2) and times[s][u] in (0, 2)]
    index = {pair: i for i, pair in enumerate(basis)}
    table = []
    for u, s in basis:
        row = []
        for v, t in basis:
            coefficients = [zero] * len(basis)
            if times[u][s] == times[t][v]:
                for w in matrices:
                    if times[w][v] == s and times[u][w] == t:
                        coefficients[index[times[v][u], w]] = one
            row.append(coefficients)
        table.append(row)
    trace = [sum(binary_action(u, a) == a for a in range(1, 4)) if s == 0 else 0
             for u, s in basis]
    return field, qpa.StructureConstantsAlgebra(field, table), trace


def coordinates(element):
    return [int(coefficient.representative) for coefficient in element.coordinates]


def pairing(coefficients, values, characteristic):
    return sum(int(c.representative) * value
               for c, value in zip(coefficients, values, strict=True)) % characteristic


def basic_corner(field, algebra, trace):
    # Over F3 the simple under test occurs three times in the regular top.
    characteristic = 3
    primitive = algebra.idempotents_for_decomposition()
    hits = [i for i, idem in enumerate(primitive) if pairing(idem.coordinates, trace, characteristic)]
    assert len(hits) == 3
    kept = [idem for i, idem in enumerate(primitive) if i not in hits[1:]]
    total = [sum(column) for column in zip(*(coordinates(e) for e in kept), strict=True)]
    idem = algebra.element([field.element(c) for c in total])
    candidates = [idem.multiply(b).multiply(idem) for b in algebra.basis_elements]
    domain = GF(characteristic)
    rows = DomainMatrix.from_list([coordinates(b) for b in candidates], domain)
    independent = rows.transpose().rref()[1]
    basis = [candidates[i] for i in independent]
    size = len(basis)
    rows = DomainMatrix.from_list([coordinates(b) for b in basis], domain)
    pivots = list(rows.rref()[1])
    change = rows.extract(list(range(size)), pivots).inv()
    products = [coordinates(a.multiply(b)) for a in basis for b in basis]
    selected = DomainMatrix.from_list(products, domain).extract(list(range(size * size)), pivots)
    local_coordinates = (selected * change).to_list()
    scalars = [field.element(i) for i in range(characteristic)]
    table = [[[scalars[int(c)] for c in local_coordinates[i * size + j]]
              for j in range(size)] for i in range(size)]
    small = qpa.StructureConstantsAlgebra(field, table)
    assert small.is_basic and small.is_elementary
    return small, [pairing(b.coordinates, trace, characteristic) for b in basis]


def residue_extensions(field, algebra, trace):
    small, reduced_trace = basic_corner(field, algebra, trace)
    supported = []
    for block in small.blocks():
        values = [pairing(b, reduced_trace, 3) for b in block.basis]
        if any(values):
            supported.append((block, values))
    assert len(supported) == 1
    block, values = supported[0]
    presentation = block.algebra.as_quiver_algebra()
    simples = presentation.algebra.simple_modules()
    vertices = presentation.generator_images[:len(simples)]
    support = [pairing(v, values, 3) for v in vertices]
    assert support.count(1) == 1 and sum(support) == 1
    simple = simples[support.index(1)]
    current = simple
    syzygies, extensions = [], []
    for degree in range(1, 5):
        syzygies.append(current.dimension)
        extensions.append(current.ext1_dimension(simple))
        if degree < 4:
            current = current.first_syzygy()
    assert extensions == [0, 0, 0, 1]
    return {'basic_corner_dimension': len(reduced_trace), 'block_dimension': len(values),
            'block_simples': len(simples), 'block_loewy_length': presentation.loewy_length,
            'syzygy_dimensions_degrees_0_to_3': syzygies, 'self_ext_degrees_1_to_4': extensions}


def main():
    output = {'qpa_rust': version('qpa-rust'), 'sympy': version('sympy'),
              'python': platform.python_version(), 'rank': 2, 'residue_field_order': 2,
              'coefficient_fields': {}, 'source_ring': 'F2[e]/(e^2)'}
    for prime in (3, 5, 101):
        field, algebra, trace = nilpotent_corner(prime)
        record = {'nilpotent_corner_radical_powers': [len(power) for power in algebra.radical_series]}
        if prime == 3:
            record.update(residue_extensions(field, algebra, trace))
        output['coefficient_fields'][str(prime)] = record
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(json.dumps(output, indent=2) + '\n')
    print(DESTINATION.read_text(), end='')


if __name__ == '__main__':
    main()
