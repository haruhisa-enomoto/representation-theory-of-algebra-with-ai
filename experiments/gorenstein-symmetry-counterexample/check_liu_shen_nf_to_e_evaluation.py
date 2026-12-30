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


if __name__ == '__main__':
    import argparse,hashlib,importlib.metadata,json,time
    from pathlib import Path
    from zipfile import ZipFile
    root=Path(__file__).resolve().parents[2]
    parser=argparse.ArgumentParser()
    parser.add_argument('--bundle',type=Path,default=root/'data/gorenstein-symmetry-counterexample/liu_shen_higher_serre.zip')
    parser.add_argument('--output',type=Path,default=root/'.research-scratch/gorenstein-symmetry-counterexample/changed-projectors-replay/nf_to_e_evaluation.json')
    args=parser.parse_args();start=time.monotonic()
    wrapper,original=build();E=original[0];field=qpa.Field.rational()
    if args.bundle.suffix == '.zip':
        with ZipFile(args.bundle) as archive:
            raw=archive.read('higher_serre_modules.json')
    else:
        raw=args.bundle.read_bytes()
    bundle=json.loads(raw);record=bundle['negative']['F']
    names=[f'a{i}' for i in range(1,5)]+[f'b{i}' for i in range(1,6)]
    matrices=[[[field.element(int(n),int(d)) for n,d in row] for row in matrix] for matrix in record['matrices']]
    NF=wrapper.right_module_over_path_algebra_with_dimensions(record['dimension_vector'],list(zip(names,matrices,strict=True)))
    hom=NF.hom_basis_to(E);assert hom is not None
    total=qpa.MatrixModule.direct_sum([NF]*len(hom));assert total is not None
    evaluation=total.zero_map_to(E)
    for projection,f in zip(total.direct_sum_projections(),hom,strict=True):
        evaluation=evaluation.add(projection.compose(f))
    image=evaluation.image_module()
    assert len(hom)==5 and image.dimension_vector==[3,2,1]
    assert evaluation.is_surjective
    def serial(ms):return [[[str(x) for x in row] for row in matrix] for matrix in ms]
    out={'field':'Q','engine':'qpa-rust','version':importlib.metadata.version('qpa-rust'),'bundle_sha256':hashlib.sha256(raw).hexdigest(),'NF_dimension_vector':NF.dimension_vector,'E_dimension_vector':E.dimension_vector,'hom_dimension':len(hom),'evaluation_image_dimension_vector':image.dimension_vector,'is_surjective':evaluation.is_surjective,'hom_basis_vertex_matrices':[serial(f.vertex_matrices) for f in hom],'evaluation_vertex_matrices':serial(evaluation.vertex_matrices),'elapsed_seconds':time.monotonic()-start}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if not k.endswith('matrices')}),flush=True)
