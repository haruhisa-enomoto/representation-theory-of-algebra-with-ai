"""Verify the finite-field Liu–Shen exceptional triple and its inverse Serre comparisons.
Source: arXiv:2609.27191v1, draft5.tex lines167--298.
Matrices are paper-left columns; construction transposes to QPA right rows.
"""
import qpa


def build(field_number=0):
    field = qpa.Field.prime(field_number) if field_number else qpa.Field.rational()
    quiver = qpa.Quiver(['1','2','3'],
        [('1','2',f'a{i}') for i in range(1,5)] +
        [('2','3',f'b{j}') for j in range(1,6)])
    path = qpa.PathAlgebra(field, quiver)
    relations = []
    for terms in RELATIONS:
        row = [(path.generator(f'a{i}') * path.generator(f'b{j}')).scale_left(field.element(c))
               for c,j,i in terms]
        relation = row[0]
        for term in row[1:]:
            relation = relation + term
        relations.append(relation)
    algebra = path.quotient(relations)
    modules = []
    for name,raw in RAW.items():
        matrices = [(f'{prefix}{i+1}', [list(row) for row in zip(*matrix)])
                    for prefix in ('a','b') for i,matrix in enumerate(raw[prefix])]
        modules.append(algebra.module_from_integer_matrices(list(map(len,raw['degrees'])),matrices))
    return qpa.QuiverAlgebra.from_quotient_algebra(algebra), modules

RELATIONS = [[(-1, 1, 1), (2, 1, 2), (1, 2, 1), (-2, 2, 2), (2, 3, 3), (2, 4, 3)],
 [(2, 1, 2), (1, 2, 1), (-3, 2, 2), (-2, 3, 3)],
 [(-1, 1, 3), (2, 2, 3)],
 [(-2, 1, 4), (-2, 3, 1), (1, 3, 2), (1, 4, 2), (-2, 5, 3)],
 [(1, 1, 4), (-1, 2, 4), (-2, 3, 1), (1, 3, 2), (-2, 5, 3)],
 [(1, 1, 4), (-2, 3, 1), (-2, 4, 1), (1, 4, 2)],
 [(2, 3, 4), (-1, 4, 4), (1, 5, 1), (1, 5, 2)]]

RAW = {'E': {'degrees': [[1, 0, 2], [0, 1], [0]],
       'a': [[[0, 1, 0], [-1, 0, 0]],
             [[0, 1, 0], [-2, 0, 0]],
             [[0, 0, 0], [0, 0, 0]],
             [[-2, 0, 0], [0, 0, 2]]],
       'b': [[[-1, 0]], [[-1, 0]], [[0, -1]], [[0, -2]], [[0, 0]]]},
 'F': {'degrees': [[0], [0], [0]],
       'a': [[[-2]], [[-1]], [[0]], [[0]]],
       'b': [[[-1]], [[-2]], [[0]], [[0]], [[0]]]},
 'G': {'degrees': [[0], [0, 1], [1, 0, 0, -1]],
       'a': [[[-2], [0]], [[0], [0]], [[0], [-1]], [[0], [0]]],
       'b': [[[0, 2], [1, 0], [0, 0], [0, 0]],
             [[0, 1], [1, 0], [1, 0], [0, 0]],
             [[0, 0], [0, 1], [0, 1], [1, 0]],
             [[0, 0], [0, -1], [0, -2], [-1, 0]],
             [[0, 0], [0, 0], [0, 0], [0, -2]]]}}



if __name__ == '__main__':
    import json
    import time
    import importlib.metadata
    start = time.monotonic()
    import sys
    prime = int(sys.argv[1]) if len(sys.argv) > 1 else 11
    wrapper, modules = build(prime)
    algebra = wrapper.quotient_algebra
    print('QPA', importlib.metadata.version('qpa-rust'), flush=True)
    pds = [x.projective_dimension(3) for x in algebra.simple_modules()]
    print('algebra dimension', algebra.dimension(), 'simple pds', pds, flush=True)
    assert int(algebra.dimension()) == 25 and pds == [2,1,0]
    p = [[3,10,12],[1,3,3],[1,2,1]]
    for s, m in enumerate(modules):
        res = m.projective_resolution()
        actual = [res.object(i).dimension_vector for i in range(4)]
        p0,p1,p2 = p[s]
        assert actual==[[p0,4*p0,13*p0],[0,p1,5*p1],[0,0,p2],[0,0,0]]
    def ext(source,index,target):
        a,b,c = p[index]
        x,y,z = target.dimension_vector
        h = len(source.hom_basis_to(target) or [])
        e1 = int(source.ext1(target).dimension)
        return [h,e1,a*x-b*y+c*z-h+e1]
    pairs = [[ext(m,i,n) for n in modules] for i,m in enumerate(modules)]
    print('exceptional triples', pairs, flush=True)
    expected = [[[1,0,0],[0,0,5],[0,0,31]],[[0,0,0],[1,0,0],[0,0,7]],[[0,0,0],[0,0,0],[1,0,0]]]
    assert pairs == expected
    E = modules[0]
    ij = algebra.indecomposable_injectives()
    inv = [[len(v.hom_basis_to(E) or []),int(v.ext1(E).dimension),int(v.first_syzygy().ext1(E).dimension)] for v in ij]
    print('inverse Serre E rows', inv, flush=True)
    assert [t[:2] for t in inv] == [[0,0]]*3
    ir = E.injective_resolution()
    assert ir.object(-4).is_zero
    nE = ir.differential(-2).opposite_nakayama().cokernel()
    assert nE.dimension_vector == [t[2] for t in inv]
    trg = [ext(m,i,nE) for i,m in enumerate(modules)]
    print('to inverse Serre E shifted', trg, flush=True)
    assert trg == [[0,0,100],[0,0,23],[0,0,4]]
    print('verified in', time.monotonic()-start, 'seconds', flush=True)
