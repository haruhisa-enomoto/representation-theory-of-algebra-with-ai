"""Compute ARS P4 obstruction ideals and check extension matrices with QPA.

SymPy handles commutative polynomial equations and determinantal ideals.
QPA constructs all quotient algebras and all specialized modules. Paths in
the input are traversal-order tuples; formal module matrices act on columns.
Transposition supplies QPA right modules (left modules over the opposite).
The example ideal computations are over QQ, hence decide the property over C.
The separate complete matrix checks are over F_3 only.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from datetime import datetime
from importlib.metadata import version
from itertools import combinations, product
import json
from pathlib import Path

import qpa
import sympy as sp


@dataclass(frozen=True)
class Presentation:
    name: str
    vertices: tuple[str, ...]
    arrows: tuple[tuple[str, str, str], ...]
    relations: tuple[tuple[tuple[int, tuple[str, ...]], ...], ...]
    loewy: int
    expected: bool


def examples():
    loops = (("v", "v", "x"), ("v", "v", "y"))
    cubic = tuple(((1, tuple(p)),) for p in product(("x", "y"), repeat=3))
    return [
        Presentation("two_loop_truncation_3", ("v",), loops, cubic, 3, True),
        Presentation("exterior_two_generators", ("v",), loops,
                     (((1, ("x", "x")),), ((1, ("y", "y")),),
                      ((1, ("x", "y")), (1, ("y", "x")))), 3, False),
        Presentation("unequal_branches", ("0", "1", "2", "3"),
                     (("0", "1", "a"), ("1", "2", "b"), ("0", "3", "c")),
                     (), 3, False),
        Presentation("line_A3", ("0", "1", "2"),
                     (("0", "1", "a"), ("1", "2", "b")), (), 3, True),
        Presentation("semisimple_two_vertices", ("0", "1"), (), (), 1, True),
    ]


def paths(presentation, length):
    for start in presentation.vertices:
        def walk(vertices, names):
            if len(names) == length:
                yield tuple(vertices), tuple(names)
                return
            for source, target, name in presentation.arrows:
                if source == vertices[-1]:
                    yield from walk(vertices + [target], names + [name])
        yield from walk([start], [])


def relation_matrix(relation, matrices, dimension):
    value = sp.zeros(dimension)
    for coefficient, path in relation:
        term = sp.eye(dimension)
        for name in path:
            term = matrices[name] * term
        value += coefficient * term
    return value.applyfunc(sp.expand)


def chart(presentation, vertices, names):
    d = len(vertices)
    matrices, variables = {}, []
    for source, target, name in presentation.arrows:
        matrix = sp.zeros(d)
        for i in range(d):
            for j in range(i + 1, d):
                if vertices[i] != source or vertices[j] != target:
                    continue
                if j == i + 1 and names[i] == name:
                    matrix[j, i] = 1
                else:
                    variable = sp.Symbol(f"x_{name}_{j}_{i}")
                    variables.append(variable)
                    matrix[j, i] = variable
        matrices[name] = matrix
    equations = [entry for relation in presentation.relations
                 for entry in relation_matrix(relation, matrices, d) if entry != 0]
    return matrices, tuple(variables), equations


def extension_system(presentation, vertices, matrices, vertex, end):
    """Build the homogeneous relation matrix B and adjacent-entry selector D."""
    d = len(vertices)
    extended_vertices = vertices + (vertex,) if end == "bottom" else (vertex,) + vertices
    extended, variables, selected = {}, [], []
    for source, target, name in presentation.arrows:
        matrix = sp.zeros(d + 1)
        if end == "bottom":
            matrix[:d, :d] = matrices[name]
        else:
            matrix[1:, 1:] = matrices[name]
        for i in range(d):
            allowed = ((vertices[i] == source and vertex == target) if end == "bottom"
                       else (vertex == source and vertices[i] == target))
            if not allowed:
                continue
            variable = sp.Symbol(f"z_{name}_{i}")
            variables.append(variable)
            if end == "bottom":
                matrix[d, i] = variable
            else:
                matrix[i + 1, 0] = variable
            if i == (d - 1 if end == "bottom" else 0):
                selected.append(len(variables) - 1)
        extended[name] = matrix
    equations = []
    for relation in presentation.relations:
        value = relation_matrix(relation, extended, d + 1)
        border = value[d, :d] if end == "bottom" else value[1:, 0]
        equations.extend(entry for entry in border if entry != 0)
    if variables and equations:
        b, rhs = sp.linear_eq_to_matrix(equations, variables)
        assert rhs == sp.zeros(len(equations), 1)
    else:
        assert not equations
        b = sp.zeros(0, len(variables))
    selector = sp.zeros(len(selected), len(variables))
    for row, column in enumerate(selected):
        selector[row, column] = 1
    return b, selector, tuple(variables), extended, extended_vertices


def minors(matrix, size):
    """Distinct nonzero minors; a constant minor suffices in either use below."""
    if size == 0:
        return [sp.Integer(1)]
    values = set()
    for rows in combinations(range(matrix.rows), size):
        for columns in combinations(range(matrix.cols), size):
            value = sp.expand(matrix.extract(rows, columns).det())
            if value == 0:
                continue
            if not value.free_symbols:
                return [sp.Integer(1)]
            values.add(value)
    return sorted(values, key=str)


def ideal_basis(equations, variables, invert):
    t = sp.Symbol("inverse_minor_product")
    generators = list(equations) + [t * invert - 1]
    basis = sp.groebner(generators, *variables, t, order="grevlex", domain=sp.QQ)
    return [p.as_expr() for p in basis.polys]


def obstruction_ideals(equations, variables, systems):
    """Exhaust every rank stratum, pruning only certified empty strata."""
    records, pruned = [], 0

    def descend(index, conditions, invert, ranks):
        nonlocal pruned
        basis = ideal_basis(conditions, variables, invert)
        if basis == [1]:
            pruned += 1
            return
        if index == len(systems):
            records.append({"ranks": ranks, "invert": str(invert),
                            "equations": [str(x) for x in conditions],
                            "groebner_basis": [str(x) for x in basis]})
            return
        b, selector, *_ = systems[index]
        combined = b.col_join(selector)
        for rank in range(min(b.rows, b.cols) + 1):
            for minor in minors(b, rank):
                descend(index + 1, conditions + minors(combined, rank + 1),
                        sp.expand(invert * minor), ranks + [rank])

    descend(0, list(equations), sp.Integer(1), [])
    return records, pruned


def qpa_algebra(presentation, field):
    quiver = qpa.Quiver(list(presentation.vertices), list(presentation.arrows))
    path_algebra = qpa.PathAlgebra(field, quiver)
    relations = []
    for relation in presentation.relations:
        terms = [path_algebra.element(quiver.path(list(path))).scale_left(field.element(coefficient))
                 for coefficient, path in relation]
        value = terms[0]
        for term in terms[1:]:
            value += term
        relations.append(value)
    return path_algebra.quotient(relations)


def qpa_module(algebra, presentation, vertices, matrices):
    indices = {v: [i for i, w in enumerate(vertices) if w == v] for v in presentation.vertices}
    data = []
    for source, target, name in presentation.arrows:
        if indices[source] and indices[target]:
            data.append((name, [[int(matrices[name][j, i]) for j in indices[target]]
                                for i in indices[source]]))
    return algebra.module_from_integer_matrices([len(indices[v]) for v in presentation.vertices], data)


def verify_chart(presentation, algebra, vertices, matrices, variables, equations, systems):
    """All normalized chart points and all one-simple extensions over F_3."""
    points, assignments, valid, uniserial = 0, 0, 0, 0
    for values in product(range(3), repeat=len(variables)):
        point = dict(zip(variables, values))
        if any(int(f.subs(point)) % 3 for f in equations):
            continue
        base = {a: x.subs(point) for a, x in matrices.items()}
        module = qpa_module(algebra, presentation, vertices, base)
        assert module.loewy_length == len(vertices)
        assert all(sum(layer) == 1 for layer in module.radical_series())
        points += 1
        for b, selector, extension_variables, extended, extended_vertices in systems:
            for coefficients in product(range(3), repeat=len(extension_variables)):
                assignments += 1
                z = sp.Matrix(len(coefficients), 1, coefficients)
                satisfies = all(int(value) % 3 == 0 for value in b.subs(point) * z)
                detected = any(int(value) % 3 for value in selector * z)
                substitution = point | dict(zip(extension_variables, coefficients))
                specialized = {a: x.subs(substitution) for a, x in extended.items()}
                try:
                    extension = qpa_module(algebra, presentation, extended_vertices, specialized)
                except qpa.RelationNotSatisfiedError:
                    assert not satisfies
                    continue
                assert satisfies
                valid += 1
                actual = all(sum(layer) == 1 for layer in extension.radical_series())
                assert actual == bool(detected)
                uniserial += actual
    return {"chart_points": points, "extension_assignments": assignments,
            "valid_modules": valid, "uniserial_extensions": uniserial}


def run_example(presentation):
    rational = qpa_algebra(presentation, qpa.Field.rational())
    algebra = qpa_algebra(presentation, qpa.Field.prime(3))
    assert max(p.loewy_length for p in rational.indecomposable_projectives()) == presentation.loewy
    assert max(p.loewy_length for p in algebra.indecomposable_projectives()) == presentation.loewy
    rows = []
    for length in range(1, presentation.loewy):
        for vertices, names in paths(presentation, length - 1):
            matrices, variables, equations = chart(presentation, vertices, names)
            systems = [extension_system(presentation, vertices, matrices, v, end)
                       for v in presentation.vertices for end in ("bottom", "top")]
            obstructions, pruned = obstruction_ideals(equations, variables, systems)
            check = verify_chart(presentation, algebra, vertices, matrices, variables, equations, systems)
            rows.append({"vertices": vertices, "path": names,
                         "variables": [str(v) for v in variables],
                         "obstructions": obstructions, "empty_strata_pruned": pruned, **check})
    holds = not any(row["obstructions"] for row in rows)
    assert holds == presentation.expected, presentation.name
    return {"name": presentation.name, "dimension_Q": rational.dimension(),
            "loewy_length": presentation.loewy, "property_over_C": holds, "charts": rows}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    rows = [run_example(example) for example in examples()]
    counts = {key: sum(chart[key] for row in rows for chart in row["charts"])
              for key in ("chart_points", "extension_assignments", "valid_modules", "uniserial_extensions")}
    result = {"date": datetime.now().astimezone().isoformat(timespec="seconds"),
              "qpa_version": version("qpa-rust"), "sympy_version": sp.__version__,
              "ideal_field": "QQ; geometric conclusion over C",
              "module_field": "F_3; algebra Loewy lengths also checked over QQ",
              "module_side": "QPA right modules, equivalently left modules over the opposite",
              "path_convention": "traversal-order paths; formal column matrices transposed for QPA",
              **counts, "examples": rows}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: value for key, value in result.items() if key != "examples"}, indent=2))
    print(json.dumps([{key: value for key, value in row.items() if key != "charts"} for row in rows], indent=2))


if __name__ == "__main__":
    main()
