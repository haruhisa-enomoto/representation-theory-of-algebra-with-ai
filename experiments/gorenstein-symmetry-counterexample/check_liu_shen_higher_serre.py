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
    import argparse
    import hashlib
    import importlib.metadata
    import json
    import time
    from pathlib import Path

    parser = argparse.ArgumentParser(description='Build six rational Serre modules and compute the two small rational pairs; other three pairs use the GAP specialization serializer')
    parser.add_argument('--output',type=Path,default=Path('.research-scratch/gorenstein-symmetry-counterexample/higher-serre-replay/higher_serre_five_pairs.json'))
    parser.add_argument('--build-only',action='store_true')
    parser.add_argument('--module-bundle',type=Path,default=Path('.research-scratch/gorenstein-symmetry-counterexample/higher-serre-replay/higher_serre_modules.json'))
    parser.add_argument('--load-modules',action='store_true')
    parser.add_argument('--prime',type=int,default=0)
    parser.add_argument('--pair',help='One pair, e.g. G,G or E,E')
    args = parser.parse_args()
    args.module_bundle.parent.mkdir(parents=True,exist_ok=True)
    start = time.monotonic()
    result = {'field':'Q','engine':'qpa-rust','version':importlib.metadata.version('qpa-rust'),
              'convention':'QPA right row modules over the opposite of the paper left algebra',
              'source':'Liu--Shen arXiv2609.27191v1 ordinary m=0 source',
              'scope':'Positive-Serre concentration and selected second-inverse-Serre pair tests; default pairs G,E and G,F',
              'input_sha256':hashlib.sha256(json.dumps({'relations':RELATIONS,'modules':RAW},sort_keys=True).encode()).hexdigest(),
              'positive_serre':{},'inverse_serre_modules':{},'pairs':{}}
    def save(stage, **fields):
        result['elapsed_seconds'] = time.monotonic()-start
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(json.dumps(result,indent=2)+'\n')
        print(json.dumps({'stage':stage,**fields,'elapsed_seconds':result['elapsed_seconds']}),flush=True)

    wrapper, modules = build(args.prime)
    algebra = wrapper.quotient_algebra
    assert int(algebra.dimension()) == 25
    projectives = algebra.indecomposable_projectives()
    assert [m.dimension_vector for m in projectives] == [[1,4,13],[0,1,5],[0,0,1]]
    expected_positive = {'E':[119,50,12],'F':[28,12,3],'G':[6,3,1]}
    expected_negative = {'E':[2,5,12],'F':[4,12,33],'G':[21,66,187]}
    multiplicities = {'E':[3,10,12],'F':[1,3,3],'G':[1,2,1]}
    positive = {}
    negative = {}
    bundle = {'positive':{},'negative':{},'relations':RELATIONS,'input_sha256':result['input_sha256']}
    if args.load_modules:
        bundle = json.loads(args.module_bundle.read_text())
        assert bundle['input_sha256'] == result['input_sha256']
        field = qpa.Field.prime(args.prime) if args.prime else qpa.Field.rational()
        names = [f'a{i}' for i in range(1,5)]+[f'b{i}' for i in range(1,6)]
        for kind, store in [('positive',positive),('negative',negative)]:
            for name, record in bundle[kind].items():
                def coefficient(pair):
                    n,d = map(int,pair)
                    if args.prime:
                        assert d % args.prime != 0
                        return field.element(n*pow(d,-1,args.prime)%args.prime)
                    return field.element(n,d)
                matrices = [[[coefficient(x) for x in row] for row in matrix] for matrix in record['matrices']]
                store[name] = wrapper.right_module_over_path_algebra_with_dimensions(record['dimension_vector'],list(zip(names,matrices,strict=True)))
                assert store[name] is not None
        result['field'] = f'F_{args.prime}' if args.prime else 'Q'
        result['specialization_of_rational_module_bundle'] = str(args.module_bundle)
        save('loaded_modules',field=result['field'])
    for name,module in ([] if args.load_modules else zip(RAW,modules,strict=True)):
        resolution = module.projective_resolution()
        p0,p1,p2 = multiplicities[name]
        actual = [resolution.object(i).dimension_vector for i in range(4)]
        expected = [[p0,4*p0,13*p0],[0,p1,5*p1],[0,0,p2],[0,0,0]]
        assert actual == expected
        triples = []
        for target in projectives:
            hom = len(module.hom_basis_to(target) or [])
            ext1 = int(module.ext1(target).dimension)
            n1,n2,n3 = target.dimension_vector
            ext2 = p0*n1-p1*n2+p2*n3-hom+ext1
            triples.append([hom,ext1,ext2])
        record = {'Ext_0_1_2_into_projectives':triples,
                  'H_minus2_dimension_vector':[row[2] for row in triples],
                  'H_minus1_dimension_vector':[row[1] for row in triples],
                  'H_0_dimension_vector':[row[0] for row in triples]}
        result['positive_serre'][name] = record
        save('positive_serre_cohomology',name=name,**record)
        if any(row[0] or row[1] for row in triples):
            result['status'] = 'positive_Serre_not_pure'
            save('stopped',name=name)
            raise SystemExit(0)
        pos = resolution.differential(2).nakayama().kernel()
        assert pos.dimension_vector == record['H_minus2_dimension_vector'] == expected_positive[name]
        positive[name] = pos
        ires = module.injective_resolution()
        neg = ires.differential(-2).opposite_nakayama().cokernel()
        assert neg.dimension_vector == expected_negative[name]
        negative[name] = neg
        for kind, actual_module in [('positive',pos),('negative',neg)]:
            bundle[kind][name] = {'dimension_vector':actual_module.dimension_vector,
                'matrices':[[[[entry.numerator,entry.denominator] for entry in row] for row in matrix] for matrix in actual_module.arrow_matrices]}
        args.module_bundle.write_text(json.dumps(bundle,separators=(',',':'))+'\n')
        result['inverse_serre_modules'][name] = neg.dimension_vector
        save('both_shifted_modules_built',name=name,positive=pos.dimension_vector,negative=neg.dimension_vector)

    if not args.load_modules:
        build_record = dict(result)
        build_record['status'] = 'actual_shifted_modules_saved'
        args.module_bundle.with_name('higher_serre_shifted_build.json').write_text(json.dumps(build_record,indent=2)+'\n')
    if args.build_only:
        result['status'] = 'actual_shifted_modules_saved'
        save('complete')
        raise SystemExit(0)
    pairs = [tuple(args.pair.split(','))] if args.pair else [('G','E'),('G','F')]
    for source_name,target_name in pairs:
        source,target = positive[source_name],negative[target_name]
        s1,s2,s3 = source.dimension_vector
        t1,t2,t3 = target.dimension_vector
        # Euler form of the directed quiver: three vertices,4 a-arrows,
        #5 b-arrows and7 independent relations from1 to3.
        euler = s1*t1+s2*t2+s3*t3-4*s1*t2-5*s2*t3+7*s1*t3
        hom = len(source.hom_basis_to(target) or [])
        save('pair_Hom',source=source_name,target=target_name,Hom=hom)
        ext1 = int(source.ext1(target).dimension)
        triple = [hom,ext1,euler-hom+ext1]
        result['pairs'][source_name+','+target_name] = triple
        save('pair_complete',source=source_name,target=target_name,Ext_0_1_2=triple)
        if hom or ext1:
            result['status'] = 'five_pair_purity_failed'
            save('stopped',source=source_name,target=target_name)
            raise SystemExit(0)
        assert triple[2] > 0
    result['status'] = 'selected_rational_pair_purity_verified'
    save('complete')
