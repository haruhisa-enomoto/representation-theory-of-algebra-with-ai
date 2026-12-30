"""Construct the diamond42 mirror and compute both regular dimensions over F5."""

import argparse
from datetime import datetime
from importlib.metadata import version
import json
from pathlib import Path
import platform
import time

import qpa


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    started = time.monotonic()
    field = qpa.Field.prime(5)
    vertices = ['x', 'y', 'z', 't']
    arrows = [('x', 'y', 'a'), ('y', 't', 'b'), ('x', 'z', 'c'), ('z', 't', 'd')]
    quiver = qpa.Quiver(vertices, arrows)
    path = qpa.PathAlgebra(field, quiver)
    a, b, c, d = [path.generator(x) for x in ['a', 'b', 'c', 'd']]
    base = path.quotient([a*b-c*d])
    quotient = path.quotient([a*b, c*d])
    assert base.dimension() == '9' and quotient.dimension() == '8'
    projection = qpa.AlgebraHomomorphism.quotient_to_quotient(
        base, quotient,
        [quotient.generator(x) for x in vertices+['a', 'b', 'c', 'd']],
        generators_with_one=True,
    )
    wrapped = qpa.QuiverAlgebra.from_quotient_algebra(base)
    trivial = wrapped.trivial_extension()
    tau = wrapped.trivial_extension_projection()
    assert trivial is not None and tau is not None
    assert trivial.quotient_algebra.dimension() == '18'
    modules = trivial.quotient_algebra.indecomposable_projectives()+[
        injective.restrict_scalars(projection).restrict_scalars(tau)
        for injective in quotient.indecomposable_injectives()
    ]
    presentation = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(modules)
    assert not presentation.relations_may_be_incomplete
    mirror = presentation.quotient_algebra
    assert mirror.dimension() == '42'
    bound = 12
    left = [module.projective_dimension(bound) for module in mirror.indecomposable_injectives()]
    right = [module.projective_dimension(bound) for module in mirror.opposite().indecomposable_injectives()]
    assert left == right == [0, 0, 0, 0, 4, 4, 4, 3]
    record = {
        'date': datetime.now().astimezone().isoformat(), 'agent': '/root',
        'scope': 'Exact complete injective projective dimensions for diamond42 and its opposite',
        'field': 'F5', 'qpa_rust': version('qpa-rust'), 'python': platform.python_version(),
        'path_convention': 'traversal order; QPA right modules',
        'vertices': vertices, 'arrows': arrows,
        'base_relations': ['a*b-c*d'], 'quotient_relations': ['a*b', 'c*d'],
        'dimensions': {'C': 9, 'E': 8, 'T_C': 18, 'R': 42},
        'endomorphism_presentation_complete': True,
        'generator_dimension_vectors': [m.dimension_vector for m in modules],
        'injective_pd': left, 'opposite_injective_pd': right,
        'regular_injective_dimensions': [max(left), max(right)],
        'bound': bound, 'seconds': time.monotonic()-started,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(record, indent=2)+'\n')
    print(json.dumps({key: record[key] for key in
                      ['dimensions', 'injective_pd', 'opposite_injective_pd', 'seconds']}))


if __name__ == '__main__':
    main()
