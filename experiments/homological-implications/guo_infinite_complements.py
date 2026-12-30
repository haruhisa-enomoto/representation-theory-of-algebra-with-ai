"""Verify the finite algebra in the counterexample to Guo's Conjecture 7.10.

Rust QPA performs all algebra, module, resolution and Ext computations.
The accompanying proof establishes the completed dg and categorical claims;
this certificate concerns only the displayed finite-dimensional algebra.
"""

import argparse
from datetime import datetime
import importlib.metadata
import json
from pathlib import Path
import sys

import qpa


CERT = Path('data/homological-implications/guo-infinite-complements.json')
OUT = Path('data/homological-implications/guo-infinite-complements-verification.json')


def certificate():
    return {
        'field': 'Q',
        'side': 'right',
        'matrix_convention': 'row action',
        'path_convention': 'traversal order: ab traverses a then b',
        'vertices': ['1', '2', '3'],
        'arrows': [['1', '2', 'a'], ['2', '3', 'b'], ['3', '1', 'c']],
        'zero_relations': ['ab'],
        'basis_words': ['1', '2', '3', 'a', 'b', 'c', 'bc', 'ca', 'bca'],
        'tilting_summands': ['S3', 'P2', 'P3'],
        'module_dimension_vector': [1, 0, 1],
        'module_nonzero_arrow_matrices': {'c': [[1]]},
        'expected': {
            'algebra_dimension': 9,
            'simple_projective_dimensions': [2, 1, 1],
            'tilting_projective_dimensions': [1, 0, 0],
            'tilting_ext1': [[0, 0, 0], [0, 0, 0], [0, 0, 0]],
            'tilting_hom_to_module': [0, 0, 1],
            'tilting_ext1_to_module': [0, 0, 0],
            'module_self_ext_degrees_0_to_3': [1, 0, 1, 0],
            'module_resolution_terms': ['P3', 'P2', 'P3', '0'],
            'diagonal_projective_dimension': 2,
            'hochschild_cohomology_degrees_0_to_3': [2, 1, 0, 0],
            'hochschild_homology_degrees_0_to_3': [3, 0, 0, 0],
        },
    }


def word_element(algebra, word):
    result = algebra.generator(word[0])
    for name in word[1:]:
        result = result * algebra.generator(name)
    return result


def ext_dimensions(source, target, last=3):
    dims = [len(source.hom_basis_to(target))]
    current = source
    for _ in range(last):
        dims.append(int(current.ext1(target).dimension))
        current = current.first_syzygy()
    return dims


def verify(saved):
    assert saved == certificate(), 'certificate differs from the stated witness'
    field = qpa.Field.rational()
    quiver = qpa.Quiver(saved['vertices'], [tuple(a) for a in saved['arrows']])
    path_algebra = qpa.PathAlgebra(field, quiver)
    algebra = path_algebra.quotient([
        word_element(path_algebra, word) for word in saved['zero_relations']
    ])
    basis = [word_element(algebra, word) for word in saved['basis_words']]
    assert basis == algebra.canonical_basis(), 'unexpected basis'
    simples = algebra.simple_modules()
    projectives = algebra.indecomposable_projectives()
    tilting = [simples[2], projectives[1], projectives[2]]
    module = algebra.module_from_integer_matrices(
        saved['module_dimension_vector'],
        list(saved['module_nonzero_arrow_matrices'].items()),
    )

    # Check the mutation's exact sequence and approximation. The nonzero
    # composite spans Hom(P1,P2), since that Hom space is one-dimensional.
    to_p3 = projectives[0].hom_basis_to(projectives[2])
    to_p2 = projectives[0].hom_basis_to(projectives[1])
    p3_to_p2 = projectives[2].hom_basis_to(projectives[1])
    assert len(to_p3) == len(to_p2) == len(p3_to_p2) == 1
    inclusion = to_p3[0]
    assert inclusion.is_injective
    assert inclusion.cokernel().isomorphic_to(simples[2])
    assert not inclusion.compose(p3_to_p2[0]).is_zero
    assert len(projectives[2].hom_basis_to(projectives[2])) == 1

    resolution = module.projective_resolution()
    for degree, index in enumerate([2, 1, 2]):
        assert resolution.object(degree).isomorphic_to(projectives[index])
    assert sum(resolution.object(3).dimension_vector) == 0
    assert module.projective_dimension(3) == 2

    # D Tor^{A^e}(A,A) = Ext_{A^e}(A,DA). Use QPA's cached common
    # enveloping algebra for both the diagonal and its vector-space dual.
    wrapper = qpa.QuiverAlgebra.from_quotient_algebra(algebra)
    diagonal = wrapper.algebra_as_module_over_enveloping_algebra()
    dual_diagonal = wrapper.dual_of_algebra_as_module_over_enveloping_algebra()
    assert dual_diagonal is not None
    diagonal_pd = diagonal.projective_dimension(3)
    assert sum(diagonal.projective_resolution().object(3).dimension_vector) == 0

    actual = {
        'algebra_dimension': int(algebra.dimension()),
        'simple_projective_dimensions': [s.projective_dimension(3) for s in simples],
        'tilting_projective_dimensions': [t.projective_dimension(2) for t in tilting],
        'tilting_ext1': [[int(x.ext1(y).dimension) for y in tilting] for x in tilting],
        'tilting_hom_to_module': [len(t.hom_basis_to(module)) for t in tilting],
        'tilting_ext1_to_module': [int(t.ext1(module).dimension) for t in tilting],
        'module_self_ext_degrees_0_to_3': ext_dimensions(module, module),
        'module_resolution_terms': ['P3', 'P2', 'P3', '0'],
        'diagonal_projective_dimension': diagonal_pd,
        'hochschild_cohomology_degrees_0_to_3': ext_dimensions(diagonal, diagonal),
        'hochschild_homology_degrees_0_to_3': ext_dimensions(diagonal, dual_diagonal),
    }
    assert actual == saved['expected'], {'expected': saved['expected'], 'actual': actual}
    return {
        'verified': True,
        'timestamp': datetime.now().astimezone().isoformat(),
        'engine': 'Rust QPA through Python',
        'package': 'qpa-rust',
        'version': importlib.metadata.version('qpa-rust'),
        'python_version': sys.version,
        'field': saved['field'],
        'side': saved['side'],
        'matrix_convention': saved['matrix_convention'],
        'path_convention': saved['path_convention'],
        'command': 'uv run python ' + ' '.join(sys.argv),
        'scope': 'The single rational finite algebra and displayed modules; terminal resolutions certify the stated vanishing tails. No dg category is computed.',
        'values': actual,
        'mutation_exact_sequence_and_approximation': True,
        'module_resolution_dimension_vectors': [resolution.object(i).dimension_vector for i in range(4)],
        'terminal_diagonal_resolution': True,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write-certificate', action='store_true')
    parser.add_argument('--certificate', type=Path, default=CERT)
    parser.add_argument('--output', type=Path, default=OUT)
    args = parser.parse_args()
    if args.write_certificate:
        args.certificate.parent.mkdir(parents=True, exist_ok=True)
        args.certificate.write_text(json.dumps(certificate(), indent=2) + '\n')
    saved = json.loads(args.certificate.read_text())
    result = verify(saved)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
