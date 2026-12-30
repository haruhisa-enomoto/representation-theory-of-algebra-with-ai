"""Check the finite embedding certificate for the dimension-8536 ARC quotient.

The all-degree assertion and the lift from a row to a bimodule map are proved
in the linked mathematical note. This program checks the two small cores,
the deleted-projective restriction, and its extendable embedding in G_m.
It does not construct the full connecting bimodule or test infinitely many Exts.
"""
import argparse
from datetime import datetime
from fractions import Fraction
from hashlib import sha256
from importlib.metadata import version
import json
from pathlib import Path
import platform
import time

import qpa
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lib.module_linear_algebra_qpa import module_span_rank


def scalar(k, value):
    value = Fraction(value)
    return k.element(value.numerator, value.denominator)


def string(value):
    return str(Fraction(int(value.numerator), int(value.denominator)))


def word(algebra, names):
    result = algebra.generator(names[0])
    for name in names[1:]:
        result = result * algebra.generator(name)
    return result


def make_algebra(k, record):
    paths = qpa.PathAlgebra(k, qpa.Quiver(record['vertices'], [tuple(a) for a in record['arrows']]))
    relations = []
    for terms in record['relations']:
        value = paths.zero()
        for names, coefficient in terms:
            value += word(paths, names).scale_left(scalar(k, coefficient))
        relations.append(value)
    return paths.quotient(relations)


def check(full, corner):
    start = time.monotonic()
    k = qpa.Field.rational()
    a, b = make_algebra(k, full), make_algebra(k, corner)
    assert int(a.dimension()) == 232 and int(b.dimension()) == 190
    aps, bps = a.indecomposable_projectives(), b.indecomposable_projectives()
    assert [p.dimension_vector for p in aps] == full['cartan']
    assert [p.dimension_vector for p in bps] == corner['cartan']
    print('Checked rational core dimensions 232 and 190.', flush=True)

    # Match the two independently recorded path bases in the shared tensor
    # coordinates. QPA performs the coordinate solves.
    labels = sorted({tuple(key) for rec in full['path_basis_images'] + corner['arrow_images'] for key, _ in rec})
    linear = qpa.PathAlgebra(k, qpa.Quiver(['V'], []))
    ambient = linear.module_from_integer_matrices([len(labels)], [])

    def coordinates(record):
        values = {tuple(key): scalar(k, coefficient) for key, coefficient in record}
        return [values.get(key, k.element(0)) for key in labels]

    full_basis = [word(a, names) for names in full['path_basis']]
    f = linear.module_from_integer_matrices([len(full_basis)], []).homomorphism_to(
        ambient, [[coordinates(v) for v in full['path_basis_images']]])
    assert f.is_injective
    images = {}
    for (_, _, name), record in zip(corner['arrows'], corner['arrow_images'], strict=True):
        pre = f.preimage_representative(ambient.element([coordinates(record)]))
        assert pre is not None
        value = a.zero()
        for coefficient, basis in zip(pre.basis_coefficients, full_basis, strict=True):
            if not coefficient.is_zero:
                value += basis.scale_left(coefficient)
        images[name] = value
    for name in corner['vertices']:
        images[name] = a.generator(name)

    def evaluate(names):
        value = images[names[0]]
        for name in names[1:]:
            value = value * images[name]
        return value

    for terms in corner['relations']:
        value = a.zero()
        for names, coefficient in terms:
            value += evaluate(names).scale_left(scalar(k, coefficient))
        assert value.is_zero
    acb = a.canonical_basis_object()
    basis_map = linear.module_from_integer_matrices([190], []).homomorphism_to(
        linear.module_from_integer_matrices([232], []),
        [[acb.coefficients(evaluate(names)) for names in corner['path_basis']]])
    assert basis_map.is_injective

    pq = aps[4]
    jbasis = [[v for v in pq.basis_elements() if v.support_vertices == [i + 1]] for i in range(4)]
    bqa = qpa.QuiverAlgebra.from_quotient_algebra(b)

    def restrict(module):
        actions = []
        for source, target, name in corner['arrows']:
            i, j = corner['vertices'].index(source), corner['vertices'].index(target)
            vectors = [v for v in module.basis_elements() if v.support_vertices == [i + 1]]
            actions.append((name, [v.act_by_quotient_element(images[name]).external_representation[j] for v in vectors]))
        return bqa.right_module_over_path_algebra_with_dimensions(module.dimension_vector[:4], actions)

    jr = restrict(pq)
    assert jr.dimension_vector == [2, 6, 8, 2]
    assert jr.top().dimension_vector == jr.socle().dimension_vector == [0, 0, 1, 0]
    generator = pq.minimal_generating_set()[0].act_by_quotient_element(a.generator('a14'))
    generator = jr.element(generator.external_representation[:4])
    assert jr.subrepresentation_inclusion([generator]).source.dimension == 18
    socle = jr.socle_inclusion()
    socle_vector = socle.image(socle.source.basis_elements()[0])
    zeta_vector = pq.zero_element()
    for coefficient, vector in zip(socle_vector.external_representation[2], jbasis[2], strict=True):
        if not coefficient.is_zero:
            zeta_vector += vector.scale_right(coefficient)
    zeta_poly = zeta_vector.hom_from_projective().projective_matrix()[0][0]
    zeta_record = [[[v.name for v in path.walk_or_vertex()], string(c)] for path, c in zeta_poly.terms]
    zeta = a.zero()
    for names, coefficient in zeta_record:
        zeta += word(a, names).scale_left(scalar(k, coefficient))

    gm = qpa.QuiverAlgebra.from_quotient_algebra(a).right_module_over_path_algebra_with_dimensions(
        full['gm_dimension_vector'],
        [(name, [[scalar(k, c) for c in row] for row in matrix]) for name, matrix in full['gm_arrow_matrices']])
    assert gm.dimension_vector == [16, 16, 30, 14, 14]
    candidates = [v for v in gm.basis_elements() if v.support_vertices == [5]]
    values = [v.act_by_quotient_element(zeta) for v in candidates]
    rank = module_span_rank(gm, values)
    assert rank == 1
    index = next(i for i, value in enumerate(values) if not value.is_zero)
    extension = candidates[index].hom_from_projective()
    if extension.source != pq:
        extension = pq.homomorphism_to(gm, extension.vertex_matrices)
    assert extension.image(zeta_vector) == values[index]
    gm_corner = restrict(gm)
    matrices = [[extension.image(v).external_representation[i] for v in jbasis[i]] for i in range(4)]
    embedding = jr.homomorphism_to(gm_corner, matrices)
    assert embedding.is_injective and embedding.image_module().dimension == 18
    assert bps[2].dimension == 64 and bps[2].socle().dimension_vector == [0, 0, 1, 0]
    assert sum(p.dimension_vector[2] for p in bps) == 64
    removed = bps[2].dimension * jr.dimension
    assert removed == 1152 and 2 * int(b.dimension()) + 9308 - removed == 8536
    result = {
        'full_core_dimension': 232, 'corner_dimension': 190,
        'j_dimension_vector': jr.dimension_vector, 'j_top': jr.top().dimension_vector,
        'j_socle': jr.socle().dimension_vector, 'socle_element': zeta_record,
        'socle_action_rank': rank, 'chosen_q_basis_index': index,
        'nonzero_socle_image': [[string(c) for c in row] for row in values[index].external_representation],
        'row_embedding_matrices': [[[string(c) for c in row] for row in matrix] for matrix in embedding.vertex_matrices],
        'row_embedding_dimension': 18, 'left_projective_dimension': 64,
        'removed_bimodule_dimension': removed, 'quotient_connecting_dimension': 8156,
        'arc_dimension': 8536, 'witness_dimension': 110,
    }
    print(f'Checked extendable J embedding, socle rank {rank}, and quotient dimension 8536 in {time.monotonic()-start:.2f}s.', flush=True)
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--full-basic', type=Path, default=Path('data/auslander-reiten-counterexample/factor-swap-full-basic.json'))
    parser.add_argument('--corner', type=Path, default=Path('data/auslander-reiten-counterexample/factor-swap-core-corner.json'))
    parser.add_argument('--output', type=Path)
    parser.add_argument('--verify', type=Path)
    args = parser.parse_args()
    if args.verify:
        record = json.loads(args.verify.read_text())
        actual = check(record['full_basic'], record['corner'])
        assert actual == record['checks']
        print('Certificate verified. The all-degree ARC argument is separate.', flush=True)
        return
    if args.output is None:
        parser.error('specify --output or --verify')
    full, corner = json.loads(args.full_basic.read_text()), json.loads(args.corner.read_text())
    result = check(full, corner)
    record = {
        'date': datetime.now().astimezone().isoformat(), 'agent': '/root',
        'backend': 'Python QPA', 'qpa_version': version('qpa-rust'), 'python_version': platform.python_version(),
        'field': 'Q', 'conventions': 'Right modules and traversal-order paths; mathematical witness uses left modules.',
        'scope': 'The full and corner cores, the induced coefficient row, and an extendable 18-dimensional row embedding. The proof lifts this to a 1152-dimensional subbimodule.',
        'final_arc_pair_materialized': False,
        'inputs': [{'path': str(p), 'sha256': sha256(p.read_bytes()).hexdigest()} for p in [args.full_basic, args.corner]],
        'full_basic': full, 'corner': corner, 'checks': result,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(record, indent=2) + '\n')
    print(f'Wrote {args.output}', flush=True)


if __name__ == '__main__':
    main()
