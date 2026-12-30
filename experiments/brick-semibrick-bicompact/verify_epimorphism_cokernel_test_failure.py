"""Verify finite cokernel conditions without bicompactness over Q."""

import argparse
from importlib.metadata import version
import json
from pathlib import Path
import platform

import qpa


DEFAULT = Path('data/brick-semibrick-bicompact/epimorphism-cokernel-test-failure.json')


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def regular_quotient(labels, field):
    """Restriction of the regular product of full matrix blocks, modulo A."""
    copies, unit = [], [[], []]
    for module in labels:
        for j in range(module.dimension):
            copies.append(module)
            for v, d in enumerate(module.dimension_vector):
                offset = sum(module.dimension_vector[:v])
                unit[v].extend(field.element(int(j == offset+i)) for i in range(d))
    regular = qpa.MatrixModule.direct_sum(copies)
    inclusion = regular.subrepresentation_inclusion([regular.element(unit)])
    return regular, inclusion.source, inclusion.cokernel()


def torsion_membership(generator, module):
    """Remove successive traces of the generator using QPA approximations."""
    dimensions = [module.dimension_vector]
    while not module.is_zero and generator.hom_dimension_to(module):
        approximation = qpa.MatrixModule.right_approximation_by_add_list([generator], module)
        module = approximation.cokernel()
        dimensions.append(module.dimension_vector)
    return module.is_zero, dimensions


def compute():
    field = qpa.Field.rational()
    A = qpa.PathAlgebra(field, qpa.Quiver(['0', '1'], [('0', '1', a) for a in ['p', 'q', 'r']]))
    D = A.module_from_integer_matrices([1, 2],
        [('p', [[1, 0]]), ('q', [[0, 1]]), ('r', [[0, 0]])])
    U = A.module_from_integer_matrices([1, 1],
        [('p', [[0]]), ('q', [[0]]), ('r', [[1]])])
    P, I, S = (A.indecomposable_projectives(), A.indecomposable_injectives(), A.simple_modules())
    labels = [D, U]
    hom = [[x.hom_dimension_to(y) for y in labels] for x in labels]
    ext = [[x.ext1_dimension(y) for y in labels] for x in labels]
    require(hom == [[1, 0], [0, 1]], 'The controllers are not the stated semibrick')
    require(ext == [[2, 0], [3, 2]], 'Controller Ext matrix differs')
    require(not qpa.MatrixModule.direct_sum(labels).annihilator(), 'Controllers are not jointly faithful')
    E, image, C = regular_quotient(labels, field)
    _, opposite_image, left_C = regular_quotient([x.dual() for x in labels], field)
    dual_left_C = left_C.dual()
    require(image.isomorphic_to(qpa.MatrixModule.direct_sum(P)), 'The action image is not A')
    require(image.dimension == opposite_image.dimension == 5, 'The action is not injective on both sides')
    require(E.dimension == 13 and C.dimension == 8, 'Algebra or cokernel dimension differs')
    Z = A.module_from_integer_matrices([3, 4], [
        ('p', [[1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 0]]),
        ('q', [[0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 0, 0]]),
        ('r', [[0, 0, 0, 0], [0, 0, 0, 0], [-1, 0, 0, -1]])])
    require(C.isomorphic_to(qpa.MatrixModule.direct_sum([S[0], Z])), 'C is not S0 + Z')
    require(dual_left_C.isomorphic_to(qpa.MatrixModule.direct_sum([P[0]]+[S[1]]*4)),
            'The dual left cokernel is not P0 + S1^4')
    in_t, t_steps = torsion_membership(D, C)
    in_f, f_steps = torsion_membership(U.dual(), left_C)
    require(in_t and in_f, 'A proposed cokernel membership failed')
    require(all(torsion_membership(D, i)[0] for i in I), 'DA is not in T(D)')
    require(all(torsion_membership(U.dual(), p.dual())[0] for p in P), 'A is not in F(U)')
    family = [A.module_from_integer_matrices([1, 1],
              [('p', [[a]]), ('q', [[b]]), ('r', [[1]])]) for a, b in [(1, 0), (0, 1)]]
    for x in family:
        require(D.hom_dimension_to(x) == 0 and x.hom_dimension_to(U) == 0,
                'A displayed common-orthogonal witness failed')
    family_hom = [[x.hom_dimension_to(y) for y in family] for x in family]
    require(family_hom == [[1, 0], [0, 1]], 'The two witnesses are not distinct orthogonal bricks')
    require(all(D.hom_dimension_to(s) or s.hom_dimension_to(U) for s in S),
            'There is a dimension-one witness')
    require(C.hom_dimension_to(dual_left_C) == 0, 'The tensor square is nonzero')
    require(C.ext1_dimension(dual_left_C) == 52, 'Tor1(C,C) has wrong dimension')
    require(E.ext1_dimension(E) == 44, 'Tor1(E,E) has wrong dimension')
    return {
        'field': 'Q', 'module_side': 'right; row actions',
        'quiver': {'vertices': ['0', '1'], 'arrows': ['p:0->1', 'q:0->1', 'r:0->1']},
        'controller_dimensions': [[1, 2], [1, 1]], 'controller_Hom': hom, 'controller_Ext1': ext,
        'jointly_faithful': True, 'dimensions_A_E_C': [5, 13, 8],
        'C_dimension_vector': C.dimension_vector, 'dual_left_C_dimension_vector': dual_left_C.dimension_vector,
        'C_in_T_trace_quotients': t_steps, 'dual_left_C_in_F_dual_trace_quotients': f_steps,
        'A_in_F_U': True, 'DA_in_T_D': True,
        'sample_parameters': [[1, 0], [0, 1]], 'sample_Hom': family_hom,
        'minimum_common_orthogonal_dimension': 2,
        'Tor1_E_E_dimension': 44, 'Tor1_C_C_dimension': 52,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    parser.add_argument('--certificate', type=Path, default=DEFAULT)
    args = parser.parse_args()
    witness = json.loads(json.dumps(compute()))
    if args.write:
        args.certificate.parent.mkdir(parents=True, exist_ok=True)
        args.certificate.write_text(json.dumps({'backend': 'qpa-rust', 'backend_version': version('qpa-rust'),
            'python_version': platform.python_version(), 'witness': witness}, indent=2)+'\n')
    else:
        require(json.loads(args.certificate.read_text())['witness'] == witness, 'Certificate differs')
    print(json.dumps({'verified': True, 'field': 'Q', 'minimum_witness_dimension': 2,
                      'certificate': str(args.certificate)}))


if __name__ == '__main__':
    main()
