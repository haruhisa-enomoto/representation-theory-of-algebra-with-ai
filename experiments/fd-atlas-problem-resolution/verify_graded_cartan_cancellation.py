"""Check the finite base of the graded-Cartan cancellation obstruction."""

import argparse
import importlib.metadata
import json
import platform
from datetime import datetime
from pathlib import Path

import qpa
import sympy as sp


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', required=True, type=Path)
    args = parser.parse_args()
    vertices = ['s', 'a', 'b', 'c', 'd', 'e', 'f', 't']
    edges = [
        ('s', 'a', 'x1'), ('a', 'b', 'x2'), ('b', 'c', 'x3'), ('c', 't', 'x4'),
        ('s', 'd', 'y1'), ('d', 'e', 'y2'), ('e', 'f', 'y3'), ('f', 't', 'y4'),
    ]
    words = [['x1', 'x2'], ['x2', 'x3'], ['x3', 'x4'],
             ['y1', 'y2', 'y3'], ['y3', 'y4']]
    path_algebra = qpa.PathAlgebra(qpa.Field.rational(), qpa.Quiver(vertices, edges))
    arrows = {name: path_algebra.generator(name) for _, _, name in edges}
    relations = []
    for word in words:
        relation = arrows[word[0]]
        for name in word[1:]:
            relation = relation * arrows[name]
        relations.append(relation)
    algebra = path_algebra.quotient(relations)
    basis = algebra.canonical_basis()
    assert int(algebra.dimension()) == len(basis) == 18

    variable = sp.Symbol('z')
    cartan = sp.zeros(8)
    basis_data = []
    for element in basis:
        terms = element.representative.terms
        assert len(terms) == 1
        path, coefficient = terms[0]
        assert str(coefficient) == '1'
        cartan[vertices.index(path.source), vertices.index(path.target)] += variable ** path.length
        basis_data.append({'path': path.print_obj(), 'source': path.source,
                           'target': path.target, 'length': path.length})
    inverse = cartan.inv()
    assert cartan * inverse == sp.eye(8)
    assert max(sp.degree(entry, variable) for entry in inverse if entry != 0) == 3
    assert inverse[0, 7] == 0
    pds = [simple.projective_dimension(4) for simple in algebra.simple_modules()]
    assert pds == [4, 3, 2, 1, 1, 2, 1, 0]

    output = {
        'date': datetime.now().astimezone().isoformat(), 'agent': '/root',
        'python': platform.python_version(),
        'engine': 'qpa-rust', 'engine_version': importlib.metadata.version('qpa-rust'),
        'sympy_version': sp.__version__, 'field': 'Q', 'module_side': 'right',
        'path_multiplication': 'traversal order', 'vertices': vertices,
        'arrows': edges, 'zero_relations': words, 'normal_basis': basis_data,
        'dimension': 18, 'simple_projective_dimensions': pds,
        'graded_cartan': [[str(entry) for entry in row] for row in cartan.tolist()],
        'graded_cartan_inverse': [[str(entry) for entry in row] for row in inverse.tolist()],
        'inverse_degree': 3,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2) + '\n')
    print(f'Checked dimension 18, global dimension 4, inverse degree 3; output: {args.output}')


if __name__ == '__main__':
    main()
