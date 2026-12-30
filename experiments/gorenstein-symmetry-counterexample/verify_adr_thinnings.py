"""Classify all marked radical-layer generators for the rational five-vertex algebra."""

import argparse
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from importlib.metadata import version
import json
from pathlib import Path
import platform

import qpa


SOURCE = Path('data/openai-homological-counterexample-audit/gamma336-verification.json')


def presentation(source):
    quiver = qpa.Quiver([str(i) for i in source['vertices']], [tuple(a) for a in source['arrows']])
    path = qpa.PathAlgebra(qpa.Field.rational(), quiver)
    relations = []
    for terms in source['relations']:
        relation = path.zero()
        for coefficient, word in terms:
            relation += path.element(quiver.path(word)).scale_left(path.field.element(coefficient))
        relations.append(relation)
    return path.quotient(relations)


def radical_quotients(algebra):
    projectives = algebra.indecomposable_projectives()
    lengths = [len(p.radical_series()) for p in projectives]
    assert lengths == [3, 4, 5, 6, 7]
    socles = [p.socle().dimension_vector for p in projectives]
    assert socles == [[a, 0, 0, 0, 0] for a in [2, 10, 20, 20, 8]]
    modules = {}
    for i, projective in enumerate(projectives):
        inclusion = projective.radical_inclusion()
        for level in range(1, lengths[i] + 1):
            modules[i, level] = inclusion.cokernel()
            if level < lengths[i]:
                inclusion = inclusion.source.radical_inclusion().compose(inclusion)
    labels = sorted(modules, key=lambda label: (label[1], label[0]))
    return labels, modules, lengths, socles


def cartan_data(labels, modules, lengths):
    """A cyclic generator can be sent to any same-vertex element killed by its radical power."""
    n = len(labels)
    evaluated = [[0] * n for _ in labels]
    hilbert_columns = []
    edges = {r: {} for r in range(1, max(lengths))}
    for col, (j, level) in enumerate(labels):
        radical = modules[j, level]
        filtered = []
        for degree in range(level):
            original_dimensions = radical.dimension_vector
            quotient = radical
            by_socle_power = [[0] * len(lengths)]
            for power in range(1, max(lengths) + 1):
                if not quotient.is_zero:
                    quotient = quotient.socle_inclusion().cokernel()
                by_socle_power.append([a-b for a, b in zip(original_dimensions, quotient.dimension_vector)])
            filtered.append([by_socle_power[t][i] for i, t in labels])
            if degree == 1:
                r = level - 1
                eligible = [i for i, h in enumerate(lengths) if h > r]
                edges[r][j] = [original_dimensions[i] - by_socle_power[r-1][i] for i in eligible]
            radical = radical.radical()
        filtered.append([0] * n)
        column = []
        for row, (i, _) in enumerate(labels):
            coefficients = [filtered[d][row] - filtered[d+1][row] for d in range(level)]
            for d, coefficient in enumerate(coefficients):
                assert coefficient >= 0
                if d != j-i:
                    assert coefficient % 2 == 0
                if d not in (j-i, j-i+2):
                    assert coefficient == 0
            column.append(coefficients)
            evaluated[row][col] = sum(a * 3**d for d, a in enumerate(coefficients))
        hilbert_columns.append(column)
    matrices = []
    for r, data in edges.items():
        eligible = [i for i, h in enumerate(lengths) if h > r]
        rows = [list(row) for row in zip(*(data[j] for j in eligible), strict=True)]
        assert rows == [[5 * int(j == i+1) + 2 * int(j == i-1) for j in eligible] for i in eligible]
        matrices.append({'level': r, 'vertices': eligible, 'edge_matrix': rows})
    return evaluated, hilbert_columns, matrices


def full_inverse(labels, cartan):
    """After subtracting the preceding length's row, the full Cartan matrix is unitriangular."""
    n = len(labels)
    differences = [[int(i == j) for j in range(n)] for i in range(n)]
    upper = [row.copy() for row in cartan]
    for i, (v, length) in enumerate(labels):
        if length == 1:
            continue
        j = labels.index((v, length-1))
        differences[i][j] = -1
        upper[i] = [a-b for a, b in zip(cartan[i], cartan[j])]
    assert all(upper[i][j] == int(i == j) for i in range(n) for j in range(i+1))
    inverse = [row.copy() for row in differences]
    for i in reversed(range(n)):
        for j in range(i+1, n):
            if upper[i][j]:
                inverse[i] = [a-upper[i][j]*b for a, b in zip(inverse[i], inverse[j])]
    assert all(sum(cartan[i][k]*inverse[k][j] for k in range(n)) == int(i == j)
               for i in range(n) for j in range(n))
    return inverse


def classify_minors(labels, lengths, inverse):
    indices = [i for i, (v, l) in enumerate(labels) if l < lengths[v]]
    markers = [labels[i] for i in indices]
    conflicts = [sum(1 << j for j, (v, l) in enumerate(markers) if abs(i-v) + abs(t-l) == 1)
                 for i, t in markers]
    outside = sum(1 << j for j, (v, l) in enumerate(markers) if l > v)
    counts = Counter()
    survivors = []
    n = len(markers)

    def visit(matrix, determinant, omitted, conflict, index):
        if index == n:
            if not conflict:
                assert determinant == 1
                counts['finite_global_dimension'] += 1
            elif determinant != 1:
                counts['excluded_by_graded_cartan'] += 1
            else:
                # Every surviving proper marked summand is supported away from vertex zero.
                assert omitted & outside == outside
                counts['triangular'] += 1
                survivors.append(omitted)
            return
        # Jacobi turns deletion into taking a principal minor of the full inverse.
        # First omit this index from the minor, then pivot on it to include it.
        lower = [row[1:] for row in matrix[1:]]
        visit(lower, determinant, omitted, conflict, index+1)
        pivot_row = matrix[0]
        pivot = pivot_row[0]
        assert pivot % 3 == 1
        reduced = []
        for row in matrix[1:]:
            numerators = [pivot*x-row[0]*y for x, y in zip(row[1:], pivot_row[1:])]
            assert all(x % determinant == 0 for x in numerators)
            reduced.append([x // determinant for x in numerators])
        visit(reduced, pivot, omitted | 1 << index, conflict or bool(omitted & conflicts[index]), index+1)

    visit([[inverse[i][j] for j in indices] for i in indices], 1, 0, False, 0)
    assert sum(counts.values()) == 2**20
    assert dict(counts) == {'finite_global_dimension': 8980, 'excluded_by_graded_cartan': 1039036,
                            'triangular': 560}
    return markers, dict(counts), survivors


def row_basis(rows):
    """Echelon basis of a small exact rational space of generator images."""
    pivots = {}
    for values in rows:
        vector = list(values)
        for index, pivot in sorted(pivots.items()):
            if vector[index]:
                factor = vector[index]
                vector = [a-factor*b for a, b in zip(vector, pivot)]
        index = next((i for i, a in enumerate(vector) if a), None)
        if index is not None:
            factor = vector[index]
            pivots[index] = tuple(Fraction(a, factor) for a in vector)
    return tuple(v for _, v in sorted(pivots.items()))


def heredity_orders(modules, markers, survivors):
    labels = [(i, a) for i in range(1, 5) for a in range(1, i+1)]
    objects = [modules[key] for key in labels]
    n = len(labels)
    generators = []
    for (i, _), obj in zip(labels, objects):
        projection = obj.top_projection().vertex_matrices[i]
        generators.append(next(r for r, row in enumerate(projection) if any(int(c.numerator) for c in row)))
        assert obj.dimension_vector[0] == 0
    maps = [[a.hom_basis_to(b) for b in objects] for a in objects]
    hom = [[len(basis) for basis in row] for row in maps]
    factors = {}
    for i, (v, _) in enumerate(labels):
        for j in range(n):
            for x in range(n):
                rows = []
                for g in maps[i][x]:
                    for f in maps[x][j]:
                        matrix = g.compose(f).vertex_matrices[v]
                        rows.append([Fraction(int(c.numerator), int(c.denominator)) for c in matrix[generators[i]]])
                factors[i, x, j] = row_basis(rows)

    @lru_cache(None)
    def through(i, removed, j):
        if not removed:
            return ()
        bit = removed & -removed
        x = bit.bit_length()-1
        previous = through(i, removed ^ bit, j)
        added = factors[i, x, j]
        if not added or len(previous) == hom[i][j]:
            return previous
        if not previous or len(added) == hom[i][j]:
            return added
        return row_basis((*previous, *added))

    def quotient_hom(i, removed, j):
        return hom[i][j]-len(through(i, removed, j))

    @lru_cache(None)
    def find_order(marked, removed):
        if marked == removed:
            return ()
        remaining = [i for i in range(n) if marked >> i & 1 and not removed >> i & 1]
        for x in sorted(remaining, key=lambda i: (labels[i][1], labels[i][0])):
            if quotient_hom(x, removed, x) != 1:
                continue
            new = removed | 1 << x
            if any(quotient_hom(i, removed, j)-quotient_hom(i, new, j)
                   != quotient_hom(i, removed, x)*quotient_hom(x, removed, j)
                   for i in remaining for j in remaining):
                continue
            rest = find_order(marked, new)
            if rest is not None:
                return (x, *rest)
        return None

    orders = []
    for mask in sorted(survivors):
        retained = {label for i, label in enumerate(markers) if not mask >> i & 1}
        marked = sum(1 << j for j, label in enumerate(labels) if label in retained)
        assert {labels[i] for i in range(n) if marked >> i & 1} == retained
        order = find_order(marked, 0)
        assert order is not None
        orders.append({'omission_mask': mask, 'retained_staircase_mask': marked, 'heredity_order': list(order)})
    return labels, orders


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path, default=SOURCE)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--output', type=Path)
    mode.add_argument('--verify', type=Path)
    args = parser.parse_args()
    algebra = presentation(json.loads(args.source.read_text()))
    assert int(algebra.dimension()) == 336
    labels, modules, lengths, socles = radical_quotients(algebra)
    cartan, coefficients, edges = cartan_data(labels, modules, lengths)
    inverse = full_inverse(labels, cartan)
    markers, counts, survivors = classify_minors(labels, lengths, inverse)
    staircase_labels, orders = heredity_orders(modules, markers, survivors)
    result = {'convention': 'Right modules for the travel-order presentation R^op encode left R-modules.',
              'algebra_dimension': 336, 'full_module_labels': [list(x) for x in labels],
              'projective_loewy_lengths': lengths, 'old_projective_socle_vectors': socles,
              'graded_cartan_columns': coefficients, 'radical_layer_edges': edges,
              'omission_mask_labels': [list(x) for x in markers], 'counts': counts,
              'staircase_labels': [list(x) for x in staircase_labels], 'triangular_certificates': orders}
    if args.verify:
        assert result == json.loads(args.verify.read_text())['result']
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        payload = {'field': 'Q', 'backend': 'qpa-rust', 'version': version('qpa-rust'),
                   'python': platform.python_version(), 'result': result}
        args.output.write_text(json.dumps(payload, separators=(',', ':'))+'\n')
    print(json.dumps(counts, sort_keys=True))


if __name__ == '__main__':
    main()
