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


if __name__ == "__main__":
    import argparse
    import hashlib
    import importlib.metadata
    import json
    import time
    from datetime import datetime
    from pathlib import Path
    from zoneinfo import ZoneInfo

    parser=argparse.ArgumentParser(description="Exact rational inverse-Serre discriminator for Liu--Shen's three modules")
    parser.add_argument('--output',type=Path,default=Path('data/gorenstein-symmetry-counterexample/liu_shen_inverse_serre.json'))
    parser.add_argument('--input-only',action='store_true',help='Check the algebra and projective multiplicities, without the larger Ext calculations')
    args=parser.parse_args()
    start=time.monotonic()
    wrapper, modules=build(0)
    algebra=wrapper.quotient_algebra
    assert int(algebra.dimension())==25
    pds=[m.projective_dimension(3) for m in algebra.simple_modules()]
    assert pds==[2,1,0]
    multiplicities={"E":[3,10,12],"F":[1,3,3],"G":[1,2,1]}
    input_resolutions={}
    for name,module in zip(RAW,modules,strict=True):
        p0,p1,p2=multiplicities[name]
        resolution=module.projective_resolution()
        actual=[resolution.object(i).dimension_vector for i in range(4)]
        expected=[[p0,4*p0,13*p0],[0,p1,5*p1],[0,0,p2],[0,0,0]]
        assert actual==expected,(name,actual,expected)
        input_resolutions[name]=actual
    print(json.dumps({"stage":"input_checked","dimension":25,"simple_projective_dimensions":pds,"projective_resolution_vectors":input_resolutions}),flush=True)
    if args.input_only:
        raise SystemExit(0)
    payload={"relations":RELATIONS,"modules":RAW}
    result={"schema_version":1,"date":datetime.now(ZoneInfo('Asia/Tokyo')).isoformat(timespec='seconds'),
        "field":"Q","engine":"qpa-rust","version":importlib.metadata.version("qpa-rust"),
        "source":"Yeqin Liu and Yu Shen, arXiv:2609.27191v1, draft5.tex lines167--298",
        "convention":"QPA right row representations of the opposite of the paper left algebra",
        "input_sha256":hashlib.sha256(json.dumps(payload,sort_keys=True).encode()).hexdigest(),
        "algebra_dimension":25,"simple_projective_dimensions":pds,
        "projective_resolution_vectors":input_resolutions,"projective_multiplicities":multiplicities,
        "scope":"Three inverse-Serre cohomology calculations and nine Ext triples over Q; no orbit calculation or GSC refutation",
        "modules":{}}
    injectives=algebra.indecomposable_injectives()
    syzygies=[m.first_syzygy() for m in injectives]
    result["injective_dimensions"]=[m.dimension_vector for m in injectives]
    for name,module in zip(RAW,modules,strict=True):
        values=[]
        for inj,syz in zip(injectives,syzygies,strict=True):
            values.append([len(inj.hom_basis_to(module) or []),int(inj.ext1(module).dimension),int(syz.ext1(module).dimension)])
        record={"input_dimension_vector":module.dimension_vector,
                "inverse_serre_cohomology_dimension_vectors":[[values[j][i] for j in range(3)] for i in range(3)]}
        assert record["inverse_serre_cohomology_dimension_vectors"][:2]==[[0,0,0],[0,0,0]]
        result["modules"][name]=record
        print(json.dumps({"stage":"inverse_serre_cohomology","module":name,**record}),flush=True)
    shifted={}
    for name,module in zip(RAW,modules,strict=True):
        resolution=module.injective_resolution()
        assert resolution.object(-4).is_zero
        final_map=resolution.differential(-2).opposite_nakayama()
        actual=final_map.cokernel()
        assert actual.dimension_vector==result["modules"][name]["inverse_serre_cohomology_dimension_vectors"][2]
        shifted[name]=actual
        print(json.dumps({"stage":"inverse_serre_module_built","name":name,"dimension":actual.dimension}),flush=True)
    result["all_inverse_serre_Ext_0_1_2"]={}
    expected=[[100,288,1647],[23,67,384],[4,13,76]]
    for i,(source_name,module) in enumerate(zip(RAW,modules,strict=True)):
        row={}
        for j,(target_name,target) in enumerate(shifted.items()):
            hom=len(module.hom_basis_to(target) or [])
            ext1=int(module.ext1(target).dimension)
            p0,p1,p2=multiplicities[source_name]
            n1,n2,n3=target.dimension_vector
            euler=p0*n1-p1*n2+p2*n3
            ext2=euler-hom+ext1
            assert [hom,ext1,ext2]==[0,0,expected[i][j]]
            row[target_name]=[hom,ext1,ext2]
            print(json.dumps({"stage":"pair","source":source_name,"target_inverse_serre":target_name,"Ext_0_1_2":row[target_name]}),flush=True)
        result["all_inverse_serre_Ext_0_1_2"][source_name]=row
    result["Ext2_method"]="Euler pairing from the checked finite projective resolutions, subtracting computed Hom and adding computed Ext1"
    result["elapsed_seconds"]=time.monotonic()-start
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"stage":"verified","output":str(args.output),"elapsed_seconds":result["elapsed_seconds"]}),flush=True)
