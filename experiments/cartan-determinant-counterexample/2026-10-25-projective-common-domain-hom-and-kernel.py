"""Exact GF(7) QPA certificate for the projective common-domain source.

The fixed source is assembled literally. QPA owns quotient algebras, module
construction, Hom spaces, a full right approximation and its kernel, and
four specified direct-summand tests. No minimality or global dimension is
claimed. All declared input tables and action definitions are in this file.
"""
import argparse
import json
import time
from pathlib import Path
from importlib.metadata import version
import qpa

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--output', type=Path, required=True,
                    help='Exact JSON result, including maps and summand tests')
args = parser.parse_args()

START=time.monotonic()
def log(event, **kw):
    print(json.dumps(dict(event=event,seconds=round(time.monotonic()-START,3),**kw)),flush=True)

F=qpa.Field.prime(7)
Q=qpa.Quiver(['e','f','g','j','k'],[('e','f','alpha'),('g','f','zeta'),('f','j','chi'),('f','k','eta')])
P=qpa.PathAlgebra(F,Q)
T=P.quotient([P.generator('zeta')*P.generator('chi'),P.generator('zeta')*P.generator('eta')])
TB=T.canonical_basis(); TC=T.canonical_basis_object()
def cv(v): return [int(a.representative) for a in TC.coefficients(v)]
def elt(name): return T.generator(name)
def add(*vs):
    ans=T.zero()
    for v in vs: ans=ans+v
    return ans
ONE=add(*[elt(v) for v in ['e','f','g','j','k']])
X=add(*[elt(v).scale_left(F.element(n)) for v,n in [('e',2),('j',3),('k',4),('g',5)]])
Y=add(*[elt(v) for v in ['e','j','k','alpha','zeta','chi','eta']])
TF=elt('f'); TH=elt('eta'); TZ=TF*Y
fi=cv(TF).index(1)
ti={name:cv(elt(name)).index(1) for name in ['e','f','g','j','k','alpha','zeta','chi','eta']}
IB=[i for i in range(len(TB)) if i!=fi]
log('coefficient',dimension=T.dimension(),basis=[repr(t) for t in TB])

# The directed quotient has twelve basis paths, with bc and bd replaced by
# the two specified coefficient-ideal values in the nonsplit extension.
OB=[('e0',0,0,()),('e1',1,1,()),('e2',2,2,()),
    ('a',0,1,('a',)),('b',0,1,('b',)),('ap',1,2,('ap',)),
    ('c',1,2,('c',)),('d',1,2,('d',)),
    ('aap',0,2,('a','ap')),('ac',0,2,('a','c')),
    ('ad',0,2,('a','d')),('bap',0,2,('b','ap'))]
RB=[('o',name,i,j,path) for name,i,j,path in OB]
RB += [('j',i,j,t) for i in range(3) for j in range(3) for t in (IB if (i,j)==(2,0) else range(11))]
RI={b:k for k,b in enumerate(RB)}; ON={b[1]:k for k,b in enumerate(RB) if b[0]=='o'}
J={(b[1],b[2],b[3]):k for k,b in enumerate(RB) if b[0]=='j'}
NR=len(RB)
L={'a':ONE,'b':X,'ap':ONE,'c':TF,'d':TH,'aap':ONE,'ac':TF,'ad':TH,'bap':X}
R={'a':ONE,'b':T.zero(),'ap':ONE,'c':X,'d':Y,'aap':ONE,'ac':X,'ad':Y,'bap':T.zero()}
LP={(name,t):cv(v*TB[t]) for name,v in L.items() for t in range(11)}
RP={(t,name):cv(TB[t]*v) for name,v in R.items() for t in range(11)}
OP={(b[2],b[3],b[4]):k for k,b in enumerate(RB) if b[0]=='o'}
def jvec(i,j,cs):
    return {J[i,j,t]:v for t,v in enumerate(cs) if v}
def prod_r(a,b):
    if a[0]=='o' and b[0]=='o':
        _,name,i,j,path=a; _,name2,k,l,path2=b
        if j!=k:return {}
        if not path:return {RI[b]:1}
        if not path2:return {RI[a]:1}
        both=path+path2
        if both==('b','c'):return jvec(0,2,cv(ONE))
        if both==('b','d'):return jvec(0,2,cv(Y))
        return {OP[i,l,both]:1}
    if a[0]=='o' and b[0]=='j':
        _,name,i,j,path=a; _,k,l,t=b
        if j!=k:return {}
        if not path:return {RI[b]:1}
        return jvec(i,l,LP[name,t])
    if a[0]=='j' and b[0]=='o':
        _,i,j,t=a; _,name,k,l,path=b
        if j!=k:return {}
        if not path:return {RI[a]:1}
        return jvec(i,l,RP[t,name])
    return {}
RT=[[prod_r(a,b) for b in RB] for a in RB]
assert NR==110


# The second domain is the right regular R module in its fixed basis RB.
DB = list(RB)
DA = [[RT[k][r] for k in range(NR)] for r in range(NR)]
def rb_end(b):
    return b[3] if b[0] == 'o' else b[2]
BB = RB + [('m', rb_end(b), k) for k, b in enumerate(DB)]
NB = len(BB)
BT = [[{} for _ in range(NB)] for _ in range(NB)]
for r in range(NR):
    for t in range(NR):
        BT[r][t] = RT[r][t]
    for m in range(NR):
        BT[r][NR+m] = {NR+k: DA[r][k][m] for k in range(NR) if m in DA[r][k]}
        if r == ON['e2']:
            BT[NR+m][r] = {NR+m: 1}
scalars = [F.element(i) for i in range(7)]
assert NB == 220

def ends(b):
    if b[0] == 'o':
        return b[2], b[3]
    if b[0] == 'j':
        return b[1], b[2]
    return b[1], 2
vertices = ['v0', 'v1', 'v2']
arrows = [(vertices[ends(b)[0]], vertices[ends(b)[1]], f'r{k}')
          for k, b in enumerate(BB) if k >= 3]
QB = qpa.Quiver(vertices, arrows)
PB = qpa.PathAlgebra(F, QB)
pg = [PB.generator(vertices[k]) if k < 3 else PB.generator(f'r{k}')
      for k in range(NB)]
relations = []
for i in range(3, NB):
    for j in range(3, NB):
        if ends(BB[i])[1] != ends(BB[j])[0]:
            continue
        rel = pg[i] * pg[j]
        for k, coefficient in BT[i][j].items():
            rel = rel - pg[k].scale_left(scalars[coefficient])
        relations.append(rel)
log('projective_domain_presentation', B_dimension=NB,
    arrows=len(arrows), relations=len(relations))
BQ = PB.quotient(relations)
assert int(BQ.dimension()) == NB
B = BQ.as_quiver_algebra()
GEN = [[int(i == j) for j in range(NB)] for i in range(NB)]


def _clean(v):
    return {j: a % 7 for j, a in v.items() if a % 7}


def _accumulate(dst, src, scalar=1):
    for j, a in src.items():
        dst[j] = (dst.get(j, 0) + scalar * a) % 7


def _right_vertex(b):
    return b[3] if b[0] == 'o' else b[2]


def _left_vertex(b):
    return b[2] if b[0] == 'o' else b[1]


def _selected_r_actions(indices):
    """Inflated action on an explicitly named basis closed under right R."""
    position = {b: j for j, b in enumerate(indices)}
    actions = []
    for r in range(NB):
        rows = []
        for b in indices:
            out = RT[b][r] if r < NR else {}
            assert all(k in position for k in out), (b, r, out)
            rows.append({position[k]: c for k, c in out.items()})
        actions.append(rows)
    return actions


def _radical_extension(remove_a=False, add_t=False):
    """B_b or ambient V, with the stated c/d cocycle additions."""
    old = [b for b, rb in enumerate(RB)
           if _left_vertex(rb) == 0 and b != ON['e0']
           and not (remove_a and b == ON['a'])]
    labels = old + ['s'] + (['t'] if add_t else [])
    pos = {b: j for j, b in enumerate(labels)}
    actions = []
    for r in range(NB):
        rows = []
        for b in labels:
            if isinstance(b, str):
                rows.append({pos[b]: 1} if r == ON['e2'] else {})
                continue
            out = RT[b][r] if r < NR else {}
            assert all(k in pos for k in out), (b, r, out)
            row = {pos[k]: c for k, c in out.items()}
            if b == ON['b'] and r == ON['d']:
                row[pos['s']] = (row.get(pos['s'], 0) + 1) % 7
            if add_t and b == ON['b'] and r == ON['c']:
                row[pos['t']] = (row.get(pos['t'], 0) + 1) % 7
            rows.append(row)
        actions.append(rows)
    return labels, pos, actions


def _literal_graph_actions(ambient, embeddings, leading):
    """Read coordinates in the specified graph basis, not a computed kernel.

    Every graph vector has coefficient 1 on its own distinct leading
    coordinate and 0 on all other leading coordinates. Reconstruction is
    checked for every basis action, so an ineligible graph fails explicitly.
    """
    for i, v in enumerate(embeddings):
        assert [v.get(p, 0) % 7 for p in leading] == [int(i == j) for j in range(len(leading))]
    result = []
    for r, amb_rows in enumerate(ambient):
        rows = []
        for i, v in enumerate(embeddings):
            image = {}
            for k, a in v.items():
                _accumulate(image, amb_rows[k], a)
            image = _clean(image)
            coord = {j: image.get(p, 0) for j, p in enumerate(leading) if image.get(p, 0)}
            rebuilt = {}
            for j, a in coord.items():
                _accumulate(rebuilt, embeddings[j], a)
            assert _clean(rebuilt) == image, ('graph_not_stable', r, i, image, rebuilt)
            rows.append(coord)
        result.append(rows)
    return result


def _evaluator(first_actions, first_s):
    nf = len(first_actions[0])
    actions = []
    for r in range(NB):
        rows = [dict(row) for row in first_actions[r]] + [{} for _ in DB]
        if r < NR:
            for j, out in enumerate(DA[r]):
                rows[nf + j] = {nf + k: a for k, a in out.items()}
        else:
            rows[nf + (r - NR)] = {first_s: 1}
        actions.append(rows)
    return actions


def _qpa_module(name, actions):
    dimension = len(actions[0])
    assert len(actions) == NB
    nvertices = B.quiver.number_of_vertices
    assert len(GEN) == nvertices + B.quiver.number_of_arrows
    matrices = []
    for generator in GEN:
        dense = [[0] * dimension for _ in range(dimension)]
        for r, coefficient in enumerate(generator):
            if coefficient:
                for i, row in enumerate(actions[r]):
                    for j, value in row.items():
                        dense[i][j] = (dense[i][j] + coefficient * value) % 7
        matrices.append([[scalars[a] for a in row] for row in dense])
    based = qpa.BasedRightAlgebraModule.from_actions(
        B, dimension, matrices[:nvertices], matrices[nvertices:])
    module = based.to_path_algebra_matrix_module()
    assert module.dimension == dimension
    log('module_constructed', name=name, dimension=dimension,
        dimension_vector=module.dimension_vector)
    return module


# The original P_i are inflated R-projectives, not the induced B-projectives.
RAW = {}
for i in range(3):
    indices = [b for b, rb in enumerate(RB) if _left_vertex(rb) == i]
    RAW['P' + str(i)] = _selected_r_actions(indices)

# Z has only a' as a nonzero radical action. S2 has only its vertex action.
RAW['Z'] = [[{}, {}] for _ in range(NB)]
RAW['Z'][ON['e1']][0] = {0: 1}
RAW['Z'][ON['e2']][1] = {1: 1}
RAW['Z'][ON['ap']][0] = {1: 1}
RAW['S2'] = [[{}] for _ in range(NB)]
RAW['S2'][ON['e2']][0] = {0: 1}

# A is the literal P1 submodule J_f + kc + kd, with fT=(f,chi,eta).
FT_INDICES = [ti['f'], ti['chi'], ti['eta']]
A_indices = [J[1, v, t] for v in range(3) for t in FT_INDICES] + [ON['c'], ON['d']]
RAW['A'] = _selected_r_actions(A_indices)

Bb_labels, Bb_pos, Bb_actions = _radical_extension()
V_labels, V_pos, V_actions = _radical_extension(remove_a=True, add_t=True)
assert len(Bb_labels) == 40 and len(V_labels) == 40

# Actual V' graph coordinates in the ambient V; all leading coordinates
# are explicit, so no nullspace or module-kernel computation is hidden here.
REST_INDICES = [t for t in range(11) if t not in FT_INDICES]
Vprime_vectors = [{V_pos[J[0, v, t]]: 1} for v in range(3) for t in REST_INDICES]
Vprime_leading = [V_pos[J[0, v, t]] for v in range(3) for t in REST_INDICES]
graph_pairs = [
    ({V_pos[ON['b']]: 1, V_pos[J[0, 1, fi]]: -1}, V_pos[ON['b']]),
    ({V_pos[ON['bap']]: 1, V_pos[J[0, 2, fi]]: -1}, V_pos[ON['bap']]),
    ({V_pos[ON['aap']]: 1, V_pos[ON['ac']]: -1}, V_pos[ON['aap']]),
    ({V_pos['t']: 1, V_pos[J[0, 2, fi]]: 1}, V_pos['t']),
    ({V_pos['s']: 1}, V_pos['s']),
]
for vector, pivot in graph_pairs:
    Vprime_vectors.append(_clean(vector))
    Vprime_leading.append(pivot)
Vprime_actions = _literal_graph_actions(V_actions, Vprime_vectors, Vprime_leading)
assert len(Vprime_vectors) == 29
Vprime_s = Vprime_leading.index(V_pos['s'])
RAW['E1'] = _evaluator(Bb_actions, Bb_pos['s'])
RAW['E2prime'] = _evaluator(Vprime_actions, Vprime_s)

# Match the order of the constructing source's displayed basic Cartan matrix.
module_names = ['P0', 'P1', 'P2', 'Z', 'S2', 'E1', 'E2prime', 'A']

modules = [_qpa_module(name, RAW[name]) for name in module_names]
assert [module.dimension for module in modules] == [40,37,33,2,1,150,139,11]
hom_matrix = []
for i, source in enumerate(modules):
    row = [source.hom_dimension_to(target) for target in modules]
    assert all(value is not None for value in row)
    hom_matrix.append(row)
    log('projective_domain_hom_row', source=module_names[i], row=row)
expected_hom = [
    [12,11,10,0,0,11,8,3],
    [13,12,11,1,0,13,9,3],
    [15,14,12,1,1,16,12,5],
    [1,1,1,1,0,1,1,0],
    [11,11,11,1,1,12,10,3],
    [53,49,45,4,1,53,38,14],
    [55,51,47,4,2,56,42,15],
    [23,23,22,2,2,25,20,7],
]
record = {
    'engine': 'qpa-rust', 'version': version('qpa-rust'), 'field': 'GF(7)',
    'module_convention': 'right modules, row action',
    'status': 'source_hom_complete', 'B_dimension': NB,
    'domain': 'right regular R', 'domain_dimension': NR,
    'module_names': module_names,
    'module_dimensions': [module.dimension for module in modules],
    'module_dimension_vectors': [module.dimension_vector for module in modules],
    'hom_matrix': hom_matrix, 'endomorphism_dimension': sum(map(sum, hom_matrix)),
    'matches_constructed_matrix': hom_matrix == expected_hom,
}
OUT = args.output
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps(record, indent=2) + '\n')
log('projective_domain_hom_complete', dimension=record['endomorphism_dimension'],
    matches=record['matches_constructed_matrix'])
assert hom_matrix == expected_hom

# fX is the explicitly specified coefficient submodule of P2.
fX_indices = [J[2,0,t] for t in [ti['chi'],ti['eta']]]
fX_indices += [J[2,v,t] for v in [1,2] for t in FT_INDICES]
fX = _qpa_module('fX', _selected_r_actions(fX_indices))
record['fX'] = {'dimension_vector': fX.dimension_vector,
                'incoming_hom': [module.hom_dimension_to(fX) for module in modules]}
record['status'] = 'fX_approximation_started'
OUT.write_text(json.dumps(record, indent=2) + '\n')
log('fX_approximation_started', incoming_hom=record['fX']['incoming_hom'])

# QPA's list approximation selects maps modulo earlier factorizations and
# source radicals. Select ordinary vertex-zero and terminal lifts first;
# then evaluator maps can retain only the new first-quotient classes.
# The earlier evaluator-first run is separately preserved as a full,
# nonminimal approximation rather than treated as a minimal resolution.
approx_order = [0,4,7,2,3,5,6,1]
cover = qpa.MatrixModule.right_approximation_by_add_list(
    [modules[i] for i in approx_order], fX)
log('fX_approximation_constructed', source_dimension=cover.source.dimension,
    source_dimension_vector=cover.source.dimension_vector,
    is_surjective=cover.is_surjective)
record['fX']['approximation'] = {
    'source_order': [module_names[i] for i in approx_order],
    'minimality': 'not asserted',
    'source_dimension': cover.source.dimension,
    'source_dimension_vector': cover.source.dimension_vector,
    'is_surjective': cover.is_surjective,
    'vertex_matrices': [[[int(a.representative) for a in row] for row in matrix]
                        for matrix in cover.vertex_matrices],
}
record['status'] = 'fX_kernel_started'
OUT.write_text(json.dumps(record, indent=2) + '\n')
inclusion = cover.kernel_inclusion()
kernel = inclusion.source
record['fX']['kernel'] = {
    'dimension': kernel.dimension, 'dimension_vector': kernel.dimension_vector,
    'inclusion_vertex_matrices':
        [[[int(a.representative) for a in row] for row in matrix]
         for matrix in inclusion.vertex_matrices],
}
record['status'] = 'fX_full_approximation_and_kernel_complete'
OUT.write_text(json.dumps(record, indent=2) + '\n')
log('fX_kernel_complete', dimension=kernel.dimension,
    dimension_vector=kernel.dimension_vector)

Vprime = _qpa_module('Vprime_inflated', Vprime_actions)
Bb = _qpa_module('Bb_inflated', Bb_actions)
je_coefficients = [ti['e'], ti['alpha'],
                   cv(elt('alpha')*elt('chi')).index(1),
                   cv(elt('alpha')*elt('eta')).index(1)]
Je = _qpa_module('Je', _selected_r_actions(
    [J[0,v,t] for v in range(3) for t in je_coefficients]))

probe = {
    'engine': 'qpa-rust', 'version': version('qpa-rust'), 'field': 'GF(7)',
    'scope': 'direct B-module summands of the actual 364-dimensional full fX kernel',
    'kernel_dimension_vector': kernel.dimension_vector,
    'approximation_source_dimension_vector': cover.source.dimension_vector,
    'approximation_minimality': 'not asserted',
    'tests': [],
}
record['direct_summand_tests'] = probe
for name, candidate in [('fX',fX), ('Vprime_inflated',Vprime),
                         ('Bb_inflated',Bb), ('Je',Je)]:
    log('summand_test_started', candidate=name, dimension=candidate.dimension)
    value = candidate.is_direct_summand_of(kernel)
    item = {'candidate': name, 'dimension_vector': candidate.dimension_vector,
            'is_direct_summand': value}
    probe['tests'].append(item)
    OUT.write_text(json.dumps(record,indent=2)+'\n')
    log('summand_test_complete', **item)
    if value and name in ('fX','Bb_inflated','Je'):
        # These requested candidates are indecomposable. A split composite
        # is found using only QPA's Hom basis, composition and inverse APIs.
        found = False
        for forward in candidate.hom_basis_to(kernel):
            for backward in kernel.hom_basis_to(candidate):
                composite = forward.compose(backward)
                if composite.is_isomorphism:
                    retraction = backward.compose(composite.inverse())
                    assert forward.compose(retraction) == candidate.identity()
                    item['section_vertex_matrices'] = [
                        [[int(a.representative) for a in row] for row in matrix]
                        for matrix in forward.vertex_matrices]
                    item['retraction_vertex_matrices'] = [
                        [[int(a.representative) for a in row] for row in matrix]
                        for matrix in retraction.vertex_matrices]
                    found = True
                    break
            if found:
                break
        item['explicit_splitting_found'] = found
        OUT.write_text(json.dumps(record,indent=2)+'\n')
        log('summand_splitting_extracted', candidate=name, found=found)
probe['status'] = 'complete'
OUT.write_text(json.dumps(record,indent=2)+'\n')

record['status'] = 'complete'
record['elapsed_seconds'] = round(time.monotonic() - START, 3)
record['scope'] = ('GF(7) source Hom matrix, full fX approximation and literal '
                   'kernel, four exact B-module direct-summand tests; '
                   'minimality and global dimension not asserted')
OUT.write_text(json.dumps(record, indent=2) + '\n')
log('certificate_complete', output=str(OUT), seconds_total=record['elapsed_seconds'])
