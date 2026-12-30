"""Verify 18 finite windows of a quadratic Cherednik shift presentation.

This is a failed candidate family, not a finitistic-dimension bound.
All quotient and module operations use QPA over Q; SymPy handles only
Cartan linear algebra. The script has no external data input.
"""
from datetime import datetime
from hashlib import sha256
from importlib.metadata import version
import qpa, json
from pathlib import Path
from fractions import Fraction
from collections import Counter
f = qpa.Field.rational()
verts = [side + v for side in 'LR' for v in 'pn']
flip = {'p': 'n', 'n': 'p'}
arrows = [(side + v, side + (flip[v] if x in 'xy' else v), side + x + v) for side in 'LR' for v in 'pn' for x in 'xych']
arrows += [('Rn', 'Lp', 'r'), ('Rn', 'Ln', 'u'), ('Rn', 'Ln', 'v'), ('Rp', 'Lp', 'a'), ('Rp', 'Lp', 'b')]
q = qpa.Quiver(verts, arrows)
p = qpa.PathAlgebra(f, q)
raw = []

def add(*terms):
    for c, w in terms:
        q.path(w)
    raw.append([(str(c), w) for c, w in terms])

def word(side, v, letters):
    out = []
    for x in letters:
        out.append(side + x + v)
        v = flip[v] if x in 'xy' else v
    return out
for side in 'LR':
    for v in 'pn':
        for x, y in [('x', 'c'), ('y', 'c'), ('x', 'h'), ('y', 'h'), ('c', 'h')]:
            add((1, word(side, v, x + y)), (-1, word(side, v, y + x)))
        add((1, word(side, v, 'xy')), (-1, word(side, v, 'yx')), (-1, word(side, v, 'hh')), (2 if v == 'p' else -2, word(side, v, 'ch')))
for start, end, name in arrows[-5:]:
    rv, lv = (start[-1], end[-1])
    add((1, [name, 'Lh' + lv]), (-1, ['Rh' + rv, name]))
    add((1, [name, 'Lc' + lv]), (-1, ['Rc' + rv, name]), (1, ['Rh' + rv, name]))
add((1, ['r', 'Lxp']), (-1, ['Rhn', 'u']))
add((1, ['r', 'Lyp']), (-1, ['Rhn', 'v']))
add((1, ['Rxp', 'r']), (-1, ['a', 'Lhp']))
add((1, ['Ryp', 'r']), (-1, ['b', 'Lhp']))
add((1, ['u', 'Lxn']), (-1, ['Rxn', 'a']))
add((1, ['v', 'Lyn']), (-1, ['Ryn', 'b']))
add((1, ['v', 'Lxn']), (-1, ['Ryn', 'a']), (-2, ['Rcn', 'r']), (1, ['Rhn', 'r']))
add((1, ['u', 'Lyn']), (-1, ['Rxn', 'b']), (2, ['Rcn', 'r']), (-1, ['Rhn', 'r']))
add((1, ['a', 'Lxp']), (-1, ['Rxp', 'u']))
add((1, ['b', 'Lxp']), (-1, ['Ryp', 'u']))
add((1, ['a', 'Lyp']), (-1, ['Rxp', 'v']))
add((1, ['b', 'Lyp']), (-1, ['Ryp', 'v']))
add((1, ['Rxn', 'b']), (-1, ['Ryn', 'a']), (-1, ['Rhn', 'r']), (-2, ['Rcn', 'r']))

def relation(path, terms):
    r = path.zero()
    for c, w in terms:
        c = Fraction(c)
        r += path.element(path.quiver.path(w)).scale_left(f.element(c.numerator, c.denominator))
    return r
rels = [relation(p, r) for r in raw]
dp, dr = p.quadratic_perpendicular_of_path_algebra_ideal(rels)
draw = [[(str(c), [str(a) for a in w.walk]) for w, c in r.terms] for r in dr]
assert len(raw) == 47 and len(draw) == 57
import sympy as sp
bridge = {n + '_op' for _, _, n in arrows[-5:]}

def collapse(name):
    return name if name in bridge else name[1:]

def parity(vertex):
    return vertex[1:]

def candidate(lev, jump):
    fold = {collapse(n): (parity(a), parity(b), jump if n in bridge else -1) for a, b, n in dp.quiver.arrows}
    farrows = [(str(i) + a, str(i + shift) + b, f'{name}_{i}') for name, (a, b, shift) in fold.items() for i in range(lev) if 0 <= i + shift < lev]
    vertices = [str(i) + v + '_op' for i in range(lev) for v in 'pn']
    fq = qpa.Quiver(vertices, farrows)
    fp = qpa.PathAlgebra(f, fq)
    fraw = []
    for terms in draw:
        for i in range(lev):
            out = []
            for c, ww in terms:
                current = i
                wordout = []
                for name in ww:
                    name = collapse(name)
                    delta = fold[name][2]
                    if not 0 <= current + delta < lev:
                        break
                    wordout.append(f'{name}_{current}')
                    current += delta
                else:
                    out.append((c, wordout))
            if out:
                fraw.append(out)
    ups = [a for a in farrows if a[2].rsplit('_', 1)[0] in bridge]
    downs = [a for a in farrows if a not in ups]
    names = {a[2] for a in downs}
    gq = qpa.Quiver(vertices, downs)
    gp = qpa.PathAlgebra(f, gq)
    gr = []
    for rr in fraw:
        r = [(c, w) for c, w in rr if all((x in names for x in w))]
        if r:
            gr.append(relation(gp, r))
    g = gp.quotient(gr)
    paths = [b.leading_monomial for b in g.canonical_basis()]
    for a, b, u in ups:
        for path in paths:
            if str(path.source) != b:
                continue
            for c, d, v in ups:
                if c == str(path.target):
                    fraw.append([('1', [u] + [str(x) for x in path.walk] + [v])])
    A = fp.quotient([relation(fp, r) for r in fraw])
    return (A, g, {'vertices': vertices, 'arrows': farrows, 'relations': fraw})

def family_module(algebra, m):
    field, path, quiver = (qpa.Field.rational(), algebra.original_path_algebra, algebra.quiver)
    projectives = algebra.indecomposable_projectives()
    indices = [6 + (1 - j % 2) for j in range(2 * m + 1)]
    summands = [projectives[i] for i in indices]
    target = qpa.MatrixModule.direct_sum(summands)
    generators = []
    for i, summand, inclusion in zip(indices, summands, target.direct_sum_inclusions()):
        coordinates = [[field.element(0)] * d for d in summand.dimension_vector]
        coordinates[i] = [field.element(1)]
        generators.append(inclusion.image(summand.element(coordinates)))
    maps = []
    for j in range(2 * m + 1):
        parity = 'n' if j % 2 == 0 else 'p'

        def action(k, x):
            arrow = path.element(quiver.path([f'{x}{parity}_op_3']))
            return generators[k].act_by(algebra.element(arrow))
        r = action(j, 'h') + action(j, 'c').scale_left(field.element(-2 * m - 1, 2))
        if j < 2 * m:
            r += action(j + 1, 'x')
        coefficient = j - (2 * m + 1) * (j % 2)
        if j and coefficient:
            r += action(j - 1, 'y').scale_left(field.element(coefficient))
        maps.append(r.hom_from_projective())
    source = qpa.MatrixModule.direct_sum([f.source for f in maps])
    matrices = []
    for v in range(8):
        rows = [row[:target.dimension_vector[v]] for f in maps for row in f.vertex_matrices[v][:f.source.dimension_vector[v]]]
        if source.dimension_vector[v] == 0 or target.dimension_vector[v] == 0:
            rows = [[0] * max(1, target.dimension_vector[v]) for _ in range(max(1, source.dimension_vector[v]))]
        matrices.append(rows)
    return source.homomorphism_to(target, matrices).cokernel()


def integer_rows(matrix):
    return [[int(x) for x in row] for row in matrix.tolist()]


def main():
    expected = {4: [257,155,77], 5: [424,320,187,109],
                6: [592,488,352,219,141], 7: [760,656,520,384,251,173]}
    records = []
    terminal = None
    for lev in range(4,8):
        for jump in range(1,lev):
            algebra, gamma, presentation = candidate(lev,jump)
            G = sp.Matrix(gamma.cartan_matrix())
            J = sp.Matrix(algebra.cartan_matrix()) - G
            assert int(algebra.dimension()) == expected[lev][jump-1]
            assert int(gamma.dimension()) == 32*lev-64
            positions = {v:i for i,v in enumerate(presentation['vertices'])}
            plain, returned = sp.zeros(2*lev), sp.zeros(2*lev)
            for b in algebra.canonical_basis():
                w = b.leading_monomial
                nreturn = sum(str(x).rsplit('_',1)[0] in bridge for x in w.walk)
                assert nreturn in (0,1)
                i,j = positions[w.source],positions[w.target]
                assert w.length == i//2-j//2+(jump+1)*nreturn
                (returned if nreturn else plain)[i,j] += 1
            assert plain == G and returned == J
            inverse = G.inv()
            transition = J*inverse
            plus = sp.Matrix([[0]*(2*lev-8)+[1,0,1,2,1,2,1,0]])
            minus = sp.Matrix([[0]*(2*lev-8)+[0,1,2,1,2,1,0,1]])
            plus_residue, minus_residue = plus*inverse, minus*inverse
            for _ in range(2*lev):
                plus_residue = plus_residue*transition
                minus_residue = minus_residue*transition
            assert any(x != 0 for x in plus_residue)
            assert all(x == 0 for x in minus_residue)
            records.append({'levels':lev,'jump':jump,
                            'dimension':int(algebra.dimension()),
                            'gamma_dimension':int(gamma.dimension()),
                            'cartan':algebra.cartan_matrix(),
                            'gamma_cartan':gamma.cartan_matrix(),
                            'nilpotence_exponent':2*lev,
                            'positive_base_residue':integer_rows(plus_residue)[0],
                            'negative_base_residue':integer_rows(minus_residue)[0]})
            if (lev,jump)==(4,1):
                m0 = family_module(gamma,0)
                assert m0.dimension_vector == [0,1,2,1,2,1,0,1]
                assert m0.projective_dimension(3) == 3
                dims = m0.dimension_vector
                actions = [(ar[2],matrix) for ar,matrix in zip(gamma.quiver.arrows,m0.arrow_matrices)
                           if dims[positions[ar[0]]] and dims[positions[ar[1]]]]
                inflated = algebra.module_from_matrices(dims,actions)
                assert inflated.projective_dimension(3) == 3
                terminal = {'dimension_vector':dims,'pd_gamma':3,'pd_candidate':3,
                            'arrow_matrices':[[[str(x) for x in row] for row in matrix]
                                              for matrix in inflated.arrow_matrices]}
            print(f'levels={lev}, jump={jump}, dim={algebra.dimension()}: positive residue nonzero, negative base residue zero',flush=True)
    assert len(records)==18 and terminal is not None
    assert sum(r['dimension']<336 for r in records)==10
    result = {'date':datetime.now().astimezone().isoformat(),'agent':'/root',
              'backend':'qpa-rust','version':version('qpa-rust'),'field':'Q',
              'convention':'right modules; QPA traversal products',
              'script_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),
              'triangular_source_vertices':verts,'triangular_source_arrows':arrows,
              'triangular_source_relations':raw,'quadratic_dual_relations':draw,
              'cases':records,'terminal_module_on_dimension257':terminal,
              'scope':'18 windows; the two residue tests imply the all-m exclusions stated in the proof note'}
    output=Path('data/openai-homological-counterexample-audit/cherednik-shift-windows.json')
    output.write_text(json.dumps(result,indent=2)+'\n')
    print(output)


if __name__=='__main__':
    main()
