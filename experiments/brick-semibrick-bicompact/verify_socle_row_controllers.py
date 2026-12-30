"""Fixed QPA checks for socle-row controllers, including cyclic algebras."""
from __future__ import annotations

import argparse
import hashlib
import json
from importlib.metadata import version
from pathlib import Path

import qpa


def fixtures(field):
    def build(name, vertices, arrows, cube=False, extra=()):
        quiver = qpa.Quiver(vertices, arrows)
        path = qpa.PathAlgebra(field, quiver)
        relations = []
        if cube:
            for s, t, x in arrows:
                for u, v, y in arrows:
                    for w, z, h in arrows:
                        if t == u and v == w:
                            relations.append(path.generator(x)*path.generator(y)*path.generator(h))
        for terms in extra:
            r = path.zero()
            for coefficient, word in terms:
                term = path.generator(word[0])
                for x in word[1:]:
                    term = term*path.generator(x)
                r = r + term.scale_left(field.element(coefficient))
            relations.append(r)
        return name, path.quotient(relations)

    cycle3 = [('0','1','a'), ('1','2','b'), ('2','0','c')]
    loops = [('0','1','a'),('1','0','b'),('1','1','x'),('1','1','y')]
    return [
        build('two-cycle-one-return-zero', ['0','1'], [('0','1','a'),('1','0','b')], extra=[[(1,['a','b'])]]),
        build('three-cycle-cube-zero', ['0','1','2'], cycle3, cube=True),
        build('double-middle-cycle', ['0','1','2'], [('0','1','a'),('0','1','d'),('1','2','b'),('2','0','c')], cube=True),
        build('two-loop-cyclic', ['0','1'], loops, cube=True, extra=[[(1,['a','b'])]]),
        build('commuting-loop-cyclic', ['0','1'], loops, cube=True, extra=[[(1,['a','b'])],[(1,['x','y']),(-1,['y','x'])]]),
        build('commutative-diamond-cycle', ['0','1','2','3'], [('0','1','a'),('1','3','b'),('0','2','d'),('2','3','h'),('3','0','c')], cube=True, extra=[[(1,['a','b']),(-1,['d','h'])]]),
        build('two-socle-types-cycle', ['0','1','2','3'], [('0','1','a'),('1','2','b'),('1','3','d'),('2','0','c'),('3','0','h')], cube=True),
        build('three-arrow-Kronecker-control', ['0','1'], [('0','1',x) for x in ['a','b','c']]),
    ]


def direct_sum(modules):
    result = qpa.MatrixModule.direct_sum(modules)
    assert result is not None
    return result


def sum_maps(source, target, maps):
    result = source.zero_map_to(target)
    for f in maps:
        result = result.add(f)
    return result


def payload(module):
    return {'dimension_vector': module.dimension_vector,
            'arrow_matrices_in_quiver_order': [[[str(x) for x in row] for row in a]
                                              for a in module.arrow_matrices]}


def socle_data(algebra, projective):
    simples = algebra.simple_modules()
    bases = {j: s.hom_basis_to(projective) for j, s in enumerate(simples)}
    bases = {j: maps for j, maps in bases.items() if maps}
    keys = [(j, h) for j, maps in bases.items() for h in range(len(maps))]
    socle = direct_sum([simples[j] for j, h in keys])
    projections = socle.direct_sum_projections()
    inclusion = sum_maps(socle, projective,
                        [p.compose(bases[j][h]) for p, (j, h) in zip(projections, keys)])
    assert inclusion.is_injective
    assert socle.isomorphic_to(projective.socle())
    return simples, bases, keys, socle, projections, inclusion


def controllers(projective, simples, bases, multiplicities):
    result = []
    for j, p in multiplicities.items():
        total = direct_sum([projective]*p)
        inclusions = total.direct_sum_inclusions()
        row = sum_maps(simples[j], total,
                       [bases[j][h].compose(inclusions[h]) for h in range(p)])
        assert row.is_injective
        module = row.cokernel()
        assert module.hom_dimension_to(module) == 1
        assert module.first_syzygy().isomorphic_to(simples[j])
        result.append(module)
    assert [[x.hom_dimension_to(y) for y in result] for x in result] == [
        [int(i == j) for j in range(len(result))] for i in range(len(result))]
    return result


def extend_to_injective(inclusion, prescribed):
    # QPA returns H -> pushout first and P -> pushout second. Its right
    # inverse of the first arrow is the retraction, in row-composition order.
    injective_to_pushout, projective_to_pushout = inclusion.push_out_with(prescribed)
    assert injective_to_pushout.is_injective
    retraction = injective_to_pushout.right_inverse()
    assert retraction is not None
    assert injective_to_pushout.compose(retraction).add(prescribed.range.identity().negate()).is_zero
    extension = projective_to_pushout.compose(retraction)
    assert inclusion.compose(extension).add(prescribed.negate()).is_zero
    return extension


def upper_pencil(algebra, projective, data, multiplicities):
    simples, bases, keys, socle, projections, inclusion = data
    injectives = algebra.indecomposable_injectives()
    summand_keys = [(j,h) for j,p in multiplicities.items() for h in range(p)]
    target = direct_sum([injectives[j] for j,h in summand_keys])
    target_inclusions = target.direct_sum_inclusions()
    target_maps = {(j,h): simples[j].hom_basis_to(injectives[j])[0].compose(inc)
                   for (j,h),inc in zip(summand_keys,target_inclusions)}
    chosen = sum_maps(socle, target,
                     [proj.compose(target_maps[(j,h)])
                      for proj,(j,h) in zip(projections,keys) if (j,h) in target_maps])
    extra_j = next(j for j,p in multiplicities.items() if p < len(bases[j]))
    extra_key = (extra_j, multiplicities[extra_j])
    varying = projections[keys.index(extra_key)].compose(target_maps[(extra_j,0)])
    return (extend_to_injective(inclusion,chosen),
            extend_to_injective(inclusion,varying), extra_key)


def matrix_pencil_image(f0, f1, matrix, field):
    n = len(matrix)
    source = direct_sum([f0.source]*n)
    target = direct_sum([f0.range]*n)
    entries = [[f0.scale(field.element(int(i == j))).add(f1.scale(field.element(matrix[i][j])))
                for j in range(n)] for i in range(n)]
    pencil = qpa.ModuleHomomorphism.multiply_lists(source.direct_sum_projections(), entries,
                                                  target.direct_sum_inclusions())
    return pencil.image_module()


def run(algebra, name, field_name, field, multiplicities=None, socle_override=None):
    projectives = algebra.indecomposable_projectives()
    projective = projectives[0]
    assert projective.hom_dimension_to(projective) == 1
    data = socle_data(algebra, projective)
    simples, bases, keys, socle, projections, inclusion = data
    assert 0 not in bases
    if socle_override:
        # The optional explicit row pins the corner's chosen socle path a.
        bases = socle_override(algebra, projective, simples)
        keys = [(j,h) for j,maps in bases.items() for h in range(len(maps))]
        socle = direct_sum([simples[j] for j,h in keys])
        projections = socle.direct_sum_projections()
        inclusion = sum_maps(socle, projective,
            [p.compose(bases[j][h]) for p,(j,h) in zip(projections,keys)])
        assert inclusion.is_injective and socle.isomorphic_to(projective.socle())
        data = simples,bases,keys,socle,projections,inclusion
    multiplicities = multiplicities or {j: len(maps) for j,maps in bases.items()}
    blocks = controllers(projective, simples, bases, multiplicities)
    lower = direct_sum(blocks)
    right_generator = direct_sum([projective]+simples[1:])
    assert lower.hom_dimension_to(right_generator) == 0
    full = all(multiplicities[j] == len(bases[j]) for j in bases)
    result = {'case':name, 'algebra_dimension': int(algebra.dimension()),
              'socle_multiplicities':{str(j):len(b) for j,b in bases.items()},
              'chosen_multiplicities':multiplicities, 'full_socle':full,
              'projective':payload(projective), 'lower_bricks':[payload(x) for x in blocks],
              'lower_self_ext1':[x.ext1_dimension(x) for x in blocks],
              'finite_right_generator':payload(right_generator), 'Hom_M_N':0}
    if full:
        generators = []
        for pj in projectives[1:]:
            maps = pj.hom_basis_to(projective)
            if not maps:
                continue
            target = direct_sum([projective]*len(maps))
            evaluation = sum_maps(pj,target,
                [f.compose(i) for f,i in zip(maps,target.direct_sum_inclusions())])
            cokernel = evaluation.cokernel()
            if not cokernel.is_zero:
                assert cokernel.hom_dimension_to(right_generator) == 0
                generators.append(cokernel)
        finite_generator = direct_sum(generators)
        for x in blocks:
            assert finite_generator.right_approximation_by_add(x).is_surjective
        result['finite_quotient_generator'] = payload(finite_generator)
        result['generator_covers_each_lower_brick'] = True
    else:
        f0,f1,extra_key = upper_pencil(algebra,projective,data,multiplicities)
        linear = 0 if field_name == 'F3' else 1
        parameters = [[[0]], [[1]], [[0,1],[-1,-linear]]]
        uppers = [matrix_pencil_image(f0,f1,t,field) for t in parameters]
        hom = [[x.hom_dimension_to(y) for y in uppers] for x in uppers]
        assert hom == [[1,0,0],[0,1,0],[0,0,2]]
        for x in uppers:
            assert lower.hom_dimension_to(x) == lower.ext1_dimension(x) == 0
            assert x.hom_dimension_to(right_generator) == 0
            assert x.dimension_vector[0] in [1,2]
        result['varied_socle_coordinate'] = extra_key
        result['pencil_maps'] = [
            [[[str(x) for x in row] for row in matrix] for matrix in f.vertex_matrices]
            for f in [f0,f1]]
        result['upper_fixtures'] = [dict(parameter_matrix=t, **payload(x),
            self_ext1=x.ext1_dimension(x)) for t,x in zip(parameters,uppers)]
        result['upper_hom_matrix'] = hom
        result['Hom_M_U_Ext1_M_U_and_Hom_U_N_are_zero'] = True
    print(field_name,name,multiplicities,'full' if full else 'infinite-boundary',flush=True)
    return result


def omitted_vertex(field_name, field, cyclic):
    arrows=[('0','1','a'),('0','1','b'),('1','2','c')]
    if cyclic:
        arrows.append(('2','0','d'))
    path=qpa.PathAlgebra(field,qpa.Quiver(['0','1','2'],arrows))
    relations=[path.generator('a')*path.generator('c')]
    if cyclic:
        for s,t,x in arrows:
            for u,v,y in arrows:
                for w,z,h in arrows:
                    if t == u and v == w:
                        relations.append(path.generator(x)*path.generator(y)*path.generator(h))
    algebra=path.quotient(relations)
    projective=algebra.indecomposable_projectives()[0]
    simples=algebra.simple_modules()
    basis=simples[1].hom_basis_to(projective)
    assert len(basis) == 1
    lower=basis[0].cokernel()
    expected=algebra.module_from_integer_matrices([1,1,1],[('b',[[1]]),('c',[[1]])])
    assert lower.isomorphic_to(expected)
    assert lower.hom_dimension_to(simples[2]) == lower.ext1_dimension(simples[2]) == 0
    corner_arrows=[('0','1','a'),('0','1','b')]
    if cyclic:
        corner_arrows.append(('1','0','t'))  # t is the original path c d.
    corner=qpa.QuotientAlgebra.truncated(field,qpa.Quiver(['0','1'],corner_arrows),2)
    def chosen_rows(a,p,s):
        return {1:[s[1].homomorphism_to(p,[[[0]],p.arrow_matrices[i]]) for i in [0,1]]}
    label='omitted-vertex-cyclic' if cyclic else 'omitted-vertex-acyclic'
    result=run(corner,label+'-corner',field_name,field,{1:1},chosen_rows)
    result['original_algebra_dimension']=int(algebra.dimension())
    result['original_projective']=payload(projective)
    result['original_lower_brick']=payload(lower)
    result['original_selected_socle_multiplicity']=1
    result['corner_selected_socle_multiplicity']=2
    result['omitted_simple_is_an_upper_label_by_Hom_Ext_test']=True
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,required=True)
    parser.add_argument('--pilot',action='store_true')
    args=parser.parse_args()
    fields=[('Q',qpa.Field.rational()),('F2',qpa.Field.prime(2)),('F3',qpa.Field.prime(3))]
    if args.pilot:
        fields=fields[:1]
    output={'backend':'qpa-rust','version':version('qpa-rust'),
            'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'module_side':'right','path_order':'traversal','pilot':args.pilot,'fields':{}}
    for field_name,field in fields:
        cases=fixtures(field)
        if args.pilot:
            cases=cases[2:3]
        rows=[]
        for name,algebra in cases:
            rows.append(run(algebra,name,field_name,field))
            p=algebra.indecomposable_projectives()[0]
            sizes={j:s.hom_dimension_to(p) for j,s in enumerate(algebra.simple_modules())
                   if s.hom_dimension_to(p)}
            for j,d in sizes.items():
                for q in range(1,d):
                    selected=dict(sizes);selected[j]=q
                    rows.append(run(algebra,name,field_name,field,selected))
        if not args.pilot:
            rows += [omitted_vertex(field_name,field,cyclic) for cyclic in [False,True]]
        output['fields'][field_name]=rows
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(output,indent=2)+'\n')
    print('Wrote',args.output)


if __name__ == '__main__':
    main()
