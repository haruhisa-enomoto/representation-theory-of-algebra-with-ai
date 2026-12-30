"""Exact QPA realization of the structurally selected coefficient input.

Only the presentation and its action matrices are assembled here. QPA owns
the coefficient products, quotient algebra, module validity and Hom spaces.
"""
import json
import time
from pathlib import Path
import qpa

import argparse
from datetime import datetime

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--output', type=Path,
    default=Path('data/cartan-determinant-counterexample/2026-10-25-kernel-three-shared-hom.json'))
output_path = parser.parse_args().output


def determinant(matrix):
    """Fraction-free integer elimination on the computed scalar matrix."""
    a = [row[:] for row in matrix]
    previous, sign = 1, 1
    for i in range(len(a)-1):
        pivot = next((j for j in range(i,len(a)) if a[j][i]), None)
        if pivot is None:
            return 0
        if pivot != i:
            a[i], a[pivot] = a[pivot], a[i]
            sign = -sign
        for j in range(i+1,len(a)):
            for k in range(i+1,len(a)):
                numerator = a[i][i]*a[j][k]-a[j][i]*a[i][k]
                assert numerator % previous == 0
                a[j][k] = numerator // previous
        previous = a[i][i]
        for j in range(i+1,len(a)):
            a[j][i] = 0
    return sign*a[-1][-1]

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

# D=J_g has basis (g,zeta) at each of the three R vertices.
DB=[(v,t) for v in range(3) for t in [ti['g'],ti['zeta']]]
DI={b:k for k,b in enumerate(DB)}
def d_action(k,r):
    v,t=DB[k]; b=RB[r]
    if b[0]=='j':return {}
    _,name,i,j,path=b
    if v!=i:return {}
    if not path:return {k:1}
    return {DI[j,u]:c for u,c in enumerate(RP[t,name]) if c}
DA=[[d_action(k,r) for k in range(6)] for r in range(NR)]
BB=RB+[('m',v,t) for v,t in DB]; NB=len(BB)
BT=[[{} for _ in range(NB)] for _ in range(NB)]
for r in range(NR):
    for t in range(NR):BT[r][t]=RT[r][t]
    for m in range(6):
        BT[r][NR+m]={NR+k:DA[r][k][m] for k in range(6) if m in DA[r][k]}
        if r==ON['e2']:BT[NR+m][r]={NR+m:1}
scalars=[F.element(i) for i in range(7)]

# Exact multiplication-table quotient presentation.
def ends(b):
    if b[0]=='o':return b[2],b[3]
    if b[0]=='j':return b[1],b[2]
    return b[1],2

vertices=['v0','v1','v2']
arrows=[(vertices[ends(b)[0]],vertices[ends(b)[1]],f'r{k}') for k,b in enumerate(BB) if k>=3]
QB=qpa.Quiver(vertices,arrows)
PB=qpa.PathAlgebra(F,QB)
pg=[PB.generator(vertices[k]) if k<3 else PB.generator(f'r{k}') for k in range(NB)]
rels=[]
for i in range(3,NB):
    for j in range(3,NB):
        if ends(BB[i])[1]!=ends(BB[j])[0]:continue
        r=pg[i]*pg[j]
        for k,c in BT[i][j].items():r=r-pg[k].scale_left(scalars[c])
        rels.append(r)
log('direct_presentation',arrows=len(arrows),relations=len(rels))
BQ=PB.quotient(rels)
log('direct_quotient',dimension=BQ.dimension())
assert int(BQ.dimension())==NB
B=BQ.as_quiver_algebra()
GEN=[[int(i==j) for j in range(NB)] for i in range(NB)]

# Literal module actions and QPA Hom calculation.
from importlib.metadata import version as package_version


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
assert sum(module.dimension for module in modules) == 205
log('all_modules_constructed', names=module_names,
    dimensions=[module.dimension for module in modules],
    total_dimension=sum(module.dimension for module in modules))

hom_matrix = []
for i, source in enumerate(modules):
    row = []
    for j, target in enumerate(modules):
        answer = source.hom_dimension_to(target)
        assert answer is not None, (i, j)
        row.append(answer)
    hom_matrix.append(row)
    log('hom_row', source=module_names[i], row=row)

EXPECTED_HOM = [
    [12, 11, 10, 0, 0, 11, 8, 3],
    [13, 12, 11, 1, 0, 13, 9, 3],
    [15, 14, 12, 1, 1, 16, 12, 5],
    [1, 1, 1, 1, 0, 1, 1, 0],
    [11, 11, 11, 1, 1, 12, 10, 3],
    [14, 13, 13, 2, 0, 14, 10, 3],
    [16, 15, 15, 2, 1, 17, 14, 4],
    [23, 23, 22, 2, 2, 25, 20, 7],
]
module_certificate = {
    'engine': 'qpa-rust', 'version': package_version('qpa-rust'),
    'field': 'GF(7)', 'module_convention': 'right modules, row action',
    'names': module_names, 'dimensions': [m.dimension for m in modules],
    'dimension_vectors': [m.dimension_vector for m in modules],
    'hom_matrix': hom_matrix,
    'endomorphism_dimension': sum(map(sum, hom_matrix)),
    'matches_constructed_matrix': hom_matrix == EXPECTED_HOM,
}
module_result_path = output_path
module_result_path.parent.mkdir(parents=True, exist_ok=True)
module_certificate['cartan_determinant'] = determinant(hom_matrix)
module_certificate['base_dimension'] = NB
module_certificate['presentation_arrows'] = len(arrows)
module_certificate['presentation_relations'] = len(rels)
module_certificate['scope'] = 'Eight explicitly specified right modules and all 64 Hom dimensions over GF(7); no global-dimension computation.'
module_certificate['date'] = datetime.now().astimezone().isoformat(timespec='seconds')
module_result_path.write_text(json.dumps(module_certificate, indent=2) + '\n')
log('hom_matrix_complete', **module_certificate)
assert hom_matrix == EXPECTED_HOM, 'QPA Hom matrix differs: full actual matrix saved before stopping'

assert module_certificate['endomorphism_dimension'] == 536
assert module_certificate['cartan_determinant'] == -1
