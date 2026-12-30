"""Build and reload finite QPA certificates for the quantum examples.

All algebra and module calculations use qpa. The Ext checks have the explicitly
bounded scope 1..12; the all-degree proof is in the linked research note.
"""
import argparse
import importlib.metadata
import json
from pathlib import Path

import qpa

CERT = Path('data/homological-implications/quantum-full-rank-counterexamples.json')
IG_CERT = Path('data/homological-implications/quantum-ig-self-orthogonality.json')

def scalar_json(a):
    return [int(a.numerator), int(a.denominator)]

def module_json(M):
    return {'dimensions': M.dimension_vector,
            'matrices': [[[scalar_json(a) for a in row] for row in mat]
                         for mat in M.arrow_matrices]}

def algebra_json(A):
    return {'vertices': [v.name for v in A.quiver.vertex_objects],
            'arrows': A.quiver.arrows,
            'relations': [[{'coefficient': scalar_json(c), 'path': p.external_representation}
                           for p, c in a.terms] for a in A.ideal.generators],
            'dimension': int(A.dimension())}

def build_base():
    field = qpa.Field.rational()
    quiver = qpa.Quiver(['v'], [('v', 'v', 'x'), ('v', 'v', 'y')])
    path = qpa.PathAlgebra(field, quiver)
    x, y = path.generator('x'), path.generator('y')
    # Paper-left S modules are encoded as right S^op modules.
    sop = path.quotient([x*x, y*y, y*x+(x*y).scale_left(field.element(2))])
    c = sop.module_from_integer_matrices([2], [
        ('x', [[0, 1], [0, 0]]), ('y', [[0, 1], [0, 0]])])
    end = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(
        [sop.indecomposable_projectives()[0], c])
    assert not end.relations_may_be_incomplete
    B = end.quotient_algebra
    projects, simples = B.indecomposable_projectives(), B.simple_modules()
    P, L = projects[0], simples[1]
    return field, B, projects, P, L

def build():
    field, B, projects, P, L = build_base()
    T = qpa.MatrixModule.direct_sum([P, L])
    regular = qpa.MatrixModule.direct_sum(projects)
    f = regular.minimal_left_add_approximation(T)
    assert f.kernel().is_zero
    U = f.cokernel()
    g = U.minimal_left_add_approximation(T)
    assert U.dimension == 3 and g.kernel().dimension == 1
    assert g.range.isomorphic_to(P)

    # The faithful regular representation of [[B,0],[U,k]] determines its
    # quotient of a truncated path algebra. QPA computes its annihilator.
    vertices = [v.name for v in B.quiver.vertex_objects]
    old_arrows = list(B.quiver.arrows)
    generators = U.minimal_generating_set()
    extra = []
    for i, v in enumerate(generators):
        assert len(v.support_vertices) == 1
        extra.append(('new', vertices[v.support_vertices[0]-1], f'b{i}'))
    quiver2 = qpa.Quiver(vertices+['new'], old_arrows+extra)
    W = qpa.MatrixModule.direct_sum([regular, U])
    trunc = qpa.QuotientAlgebra.truncated(field, quiver2, regular.loewy_length+1)
    mats = [(a[2], m) for a, m in zip(old_arrows, W.arrow_matrices)]
    for a, v in zip(extra, generators):
        j = vertices.index(a[1])
        mats.append((a[2], [[field.element(0)]*regular.dimension_vector[j]
                            + v.external_representation[j]]))
    V = qpa.QuiverAlgebra.from_quotient_algebra(trunc).right_module_over_path_algebra_with_dimensions(
        W.dimension_vector+[1], mats)
    annihilator = V.annihilator()
    Gamma = trunc.ideal.algebra.quotient(trunc.ideal.generators +
        [a.quotient_element.representative for a in annihilator])
    gamma = qpa.QuiverAlgebra.from_quotient_algebra(Gamma)
    def inflate(X):
        return gamma.right_module_over_path_algebra_with_dimensions(
            X.dimension_vector+[0], [(a[2], m) for a, m in zip(old_arrows, X.arrow_matrices)
                                    if X.dimension_vector[vertices.index(a[0])]
                                    and X.dimension_vector[vertices.index(a[1])]])
    mats = [(a[2], m) for a, m in zip(old_arrows, g.range.arrow_matrices)]
    for a, v in zip(extra, generators):
        j = vertices.index(a[1])
        mats.append((a[2], [g.image(v).external_representation[j]]))
    M = gamma.right_module_over_path_algebra_with_dimensions(g.range.dimension_vector+[1], mats)
    certificate = {
        'engine': 'qpa-rust', 'version': importlib.metadata.version('qpa-rust'),
        'field': 'Q', 'q': 2, 't': 1,
        'conventions': 'QPA right modules, row matrices, traversal-order paths; native endomorphism output. The one-orbit algebra is isomorphic to its opposite via the anti-duality x<->y at t=1.',
        'scope': 'finite-dimensional structure and self-Ext degrees 1 through 12; all-degree vanishing is proved symbolically in the research note',
        'B': algebra_json(B), 'B_summands': [module_json(P), module_json(L)],
        'Gamma': algebra_json(Gamma),
        'Gamma_summands': [module_json(inflate(P)), module_json(inflate(L)), module_json(M)],
        'approximation': {'U_dimensions': U.dimension_vector, 'U_matrices': module_json(U),
                          'target_dimensions': g.range.dimension_vector,
                          'map_matrices': [[[scalar_json(a) for a in row] for row in mat] for mat in g.vertex_matrices],
                          'kernel_dimensions': g.kernel().dimension_vector}}
    CERT.parent.mkdir(parents=True, exist_ok=True)
    CERT.write_text(json.dumps(certificate, indent=2)+'\n')
    return certificate

def load_algebra(d, field):
    Q = qpa.Quiver(d['vertices'], [tuple(a) for a in d['arrows']])
    A = qpa.PathAlgebra(field, Q)
    relations = []
    for terms in d['relations']:
        total = A.zero()
        for term in terms:
            p = Q.path_from_external_representation(term['path'])
            assert p is not None
            monomial = A.element(p)
            total = total + monomial.scale_left(field.element(*term['coefficient']))
        relations.append(total)
    B = A.quotient(relations)
    assert int(B.dimension()) == d['dimension']
    return B

def load_module(A, d, field):
    mats = []
    for (s, t, name), matrix in zip(A.quiver.arrows, d['matrices']):
        vertices = [v.name for v in A.quiver.vertex_objects]
        if not d['dimensions'][vertices.index(s)] or not d['dimensions'][vertices.index(t)]:
            continue
        mats.append((name, [[field.element(*a) for a in row] for row in matrix]))
    M = qpa.QuiverAlgebra.from_quotient_algebra(A).right_module_over_path_algebra_with_dimensions(d['dimensions'], mats)
    assert M is not None
    return M

def verify(d):
    field = qpa.Field.rational()
    result = {'engine': 'qpa-rust', 'version': importlib.metadata.version('qpa-rust'), 'field': 'Q', 'degrees': [1, 12]}
    for key, dim, rank, ann_dim in [('B', 10, 2, 0), ('Gamma', 14, 3, 1)]:
        A = load_algebra(d[key], field)
        assert int(A.dimension()) == dim
        summands = [load_module(A, m, field) for m in d[key+'_summands']]
        assert len(A.simple_modules()) == rank
        assert all(M.is_indecomposable is True for M in summands)
        for i, M in enumerate(summands):
            for N in summands[:i]:
                assert not M.isomorphic_to(N)
        T = qpa.MatrixModule.direct_sum(summands)
        assert T.dimension == (7 if key == 'B' else 14)
        annihilator = T.annihilator()
        assert len(annihilator) == ann_dim
        assert all((a*a).is_zero for a in annihilator)
        X, ext = T, []
        for degree in range(1, 13):
            ext.append(X.ext1(T).dimension)
            X = X.first_syzygy()
        assert ext == [0]*12
        if key == 'B':
            P, L = summands
            assert P.is_projective and P.is_injective and not P.annihilator()
            assert len(P.hom_basis_to(L)) == len(L.hom_basis_to(P)) == 0
        result[key] = {'algebra_dimension': dim, 'simple_count': rank,
                       'witness_dimension': T.dimension, 'indecomposable_summands': rank,
                       'annihilator_dimension': ann_dim,
                       'self_ext_dimensions_1_through_12': ext}
    return result

def build_ig():
    _, B, _, _, L = build_base()
    certificate = {
        'engine': 'qpa-rust', 'version': importlib.metadata.version('qpa-rust'),
        'field': 'Q', 'q': 2, 't': 1,
        'conventions': 'Right modules, row matrices, traversal-order paths. '
                       'Native endomorphism algebra of S^op right modules; '
                       'the symbolic anti-duality identifies either endomorphism convention.',
        'scope': 'Both regular injective dimensions exactly 2; '
                 'Ext degrees 1 through 12. Infinite projective dimension '
                 'and all-degree self-orthogonality require the symbolic proof.',
        'B': algebra_json(B), 'L': module_json(L),
        'expected': {'injective_projective_dimensions': [0, 2],
                     'L_self_ext_1_through_12': [0]*12,
                     'L_regular_ext_1_through_12': [0, 1]+[0]*10,
                     'X_self_ext_1_through_12': [1]+[0]*11,
                     'X_regular_ext_1_through_12': [0]*12}}
    IG_CERT.parent.mkdir(parents=True, exist_ok=True)
    IG_CERT.write_text(json.dumps(certificate, indent=2)+'\n')
    return certificate

def verify_ig(d):
    field = qpa.Field.rational()
    B = load_algebra(d['B'], field)
    L = load_module(B, d['L'], field)
    assert int(B.dimension()) == 10
    assert L.dimension_vector == [0, 1] and L.is_simple
    P, Q = B.indecomposable_projectives()
    assert P.dimension_vector == [4, 2] and Q.dimension_vector == [2, 2]
    assert P.is_injective and len(P.hom_basis_to(L)) == 0
    result = {'engine': 'qpa-rust', 'version': importlib.metadata.version('qpa-rust'),
              'field': 'Q', 'scope': d['scope'], 'algebra_dimension': 10,
              'injective_resolutions': {}}
    # The opposite is constructed by the engine; this checks both sides
    # without using the symbolic anti-isomorphism as a computational input.
    for side, A in [('B', B), ('B_opposite', B.opposite())]:
        records = []
        for I in A.indecomposable_injectives():
            pd = I.projective_dimension(3)
            assert pd in (0, 2)
            resolution = I.projective_resolution()
            maps = []
            for degree in range(pd+1):
                f = resolution.differential(degree)
                maps.append({'degree': degree,
                             'source': module_json(f.source),
                             'range': module_json(f.range),
                             'map_matrices': [[[scalar_json(a) for a in row]
                                               for row in mat]
                                              for mat in f.vertex_matrices],
                             'kernel_dimensions': f.kernel().dimension_vector})
            assert resolution.differential(pd).kernel().is_zero
            records.append({'injective': module_json(I),
                            'projective_dimension': pd, 'resolution_maps': maps})
        assert sorted(r['projective_dimension'] for r in records) == d['expected']['injective_projective_dimensions']
        result['injective_resolutions'][side] = records
    regular = qpa.MatrixModule.direct_sum([P, Q])
    X = L.first_syzygy().first_syzygy()
    assert X.dimension_vector == [2, 1] and not X.is_projective
    for name, M in [('L', L), ('X', X)]:
        source, self_ext, regular_ext, syzygies = M, [], [], []
        for degree in range(1, 13):
            self_ext.append(source.ext1(M).dimension)
            regular_ext.append(source.ext1(regular).dimension)
            source = source.first_syzygy()
            syzygies.append(source.dimension_vector)
            assert source.dimension_vector == [2, 1] and not source.is_projective
        assert self_ext == d['expected'][name+'_self_ext_1_through_12']
        assert regular_ext == d['expected'][name+'_regular_ext_1_through_12']
        result[name] = {'module': module_json(M),
                        'self_ext_1_through_12': self_ext,
                        'regular_ext_1_through_12': regular_ext,
                        'syzygy_dimensions_1_through_12': syzygies}
    return result

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--build', action='store_true')
    parser.add_argument('--ig', action='store_true', help='verify the Iwanaga--Gorenstein counterexample')
    args = parser.parse_args()
    if args.ig:
        data = build_ig() if args.build else json.loads(IG_CERT.read_text())
        result = verify_ig(data)
    else:
        data = build() if args.build else json.loads(CERT.read_text())
        result = verify(data)
    print(json.dumps(result, indent=2))
