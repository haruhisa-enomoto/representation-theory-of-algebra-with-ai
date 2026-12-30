"""Exact Liu--Shen input copied from the durable verifier, not imported.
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



# The build function above is embedded from the cotilting strand's exact source
# presentation. This standalone reproducer does not import experiment modules.

def scalar(x):
    return [int(x.numerator), int(x.denominator)]


def sparse_matrix(matrix, rows, columns):
    return {'rows': rows, 'columns': columns,
        'entries': [[i,j,*scalar(matrix[i][j])]
                    for i in range(rows) for j in range(columns)
                    if int(matrix[i][j].numerator)]}


def module_data(module):
    dims=module.dimension_vector
    pairs=[(0,1)]*4+[(1,2)]*5
    return {'dimension_vector':dims,
        'arrow_matrices':[sparse_matrix(matrix,dims[i],dims[j])
            for matrix,(i,j) in zip(module.arrow_matrices,pairs,strict=True)]}


def map_data(f):
    return {'source_dimension_vector':f.source.dimension_vector,
        'target_dimension_vector':f.range.dimension_vector,
        'vertex_matrices':[sparse_matrix(matrix,s,t) for matrix,s,t in
            zip(f.vertex_matrices,f.source.dimension_vector,f.range.dimension_vector,strict=True)]}


def main():
    import argparse, hashlib, importlib.metadata, json
    from pathlib import Path
    parser=argparse.ArgumentParser(description='Exact finite matrix inputs for the three-mutation phantom dg model')
    parser.add_argument('--output',type=Path,default=Path('data/gorenstein-symmetry-counterexample/liu_shen_phantom_seed_maps.json'))
    args=parser.parse_args()
    wrapper, modules=build()
    algebra=wrapper.quotient_algebra
    assert int(algebra.dimension())==25
    output={'field':'Q','engine':'qpa-rust','version':importlib.metadata.version('qpa-rust'),
        'convention':'QPA right-row matrices; transpose gives paper left-column matrices',
        'source':'Liu-Shen arXiv2609.27191v1 ordinary m=0 algebra; cotilting strand module transcription',
        'scope':'actual projective resolutions and their Nakayama images, not expanded phantom endomorphism algebra',
        'relations':RELATIONS,'modules':RAW,
        'input_sha256':hashlib.sha256(json.dumps({'relations':RELATIONS,'modules':RAW},sort_keys=True).encode()).hexdigest(),
        'projectives':[module_data(m) for m in algebra.indecomposable_projectives()],
        'injectives':[module_data(m) for m in algebra.indecomposable_injectives()],
        'targets':{}}
    ranks={'E':[3,10,12],'F':[1,3,3],'G':[1,2,1]}
    for name,module in zip(RAW,modules,strict=True):
        resolution=module.projective_resolution()
        assert resolution.object(3).is_zero
        d1,d2=resolution.differential(1),resolution.differential(2)
        assert d2.compose(d1).is_zero
        n1,n2=d1.nakayama(),d2.nakayama()
        assert n2.compose(n1).is_zero
        assert module_data(n2.range)==module_data(n1.source)
        p0,p1,p2=ranks[name]
        assert [resolution.object(i).dimension_vector for i in range(3)]==[
            [p0,4*p0,13*p0],[0,p1,5*p1],[0,0,p2]]
        output['targets'][name]={
            'projective_terms':{str(-i):module_data(resolution.object(i)) for i in range(3)},
            'projective_differentials':{'-2':map_data(d2),'-1':map_data(d1)},
            'augmentation':map_data(resolution.differential(0)),
            'serre_injective_terms':{'-2':module_data(n2.source),'-1':module_data(n2.range),'0':module_data(n1.range)},
            'serre_injective_differentials':{'-2':map_data(n2),'-1':map_data(n1)}}
        print(json.dumps({'target':name,'projective_dimensions':[resolution.object(i).dimension for i in range(3)],
            'serre_dimensions':[n2.source.dimension,n2.range.dimension,n1.range.dimension]}),flush=True)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(output,separators=(',',':'))+'\n')
    print(json.dumps({'output':str(args.output),'bytes':args.output.stat().st_size,'status':'complete'}),flush=True)


if __name__=='__main__':
    main()
