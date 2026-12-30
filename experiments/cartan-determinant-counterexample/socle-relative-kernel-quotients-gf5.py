#!/usr/bin/env python3
"""A guarded selection of socle removals from the actual relative kernel."""
from __future__ import annotations
import argparse
import importlib.metadata
import itertools
from fractions import Fraction
import json
from pathlib import Path
import resource
import time
import qpa

resource.setrlimit(resource.RLIMIT_AS, (2 * 1024**3, 2 * 1024**3))

def log(stage, **kw):
    print(json.dumps({"stage": stage, **kw}), flush=True)

def det(a):
    a = [list(row) for row in a]
    sign, previous = 1, 1
    for i in range(len(a)-1):
        p = next((j for j in range(i, len(a)) if a[j][i]), None)
        if p is None: return 0
        if p != i:
            a[p], a[i] = a[i], a[p]
            sign = -sign
        pivot = a[i][i]
        for j in range(i+1, len(a)):
            for k in range(i+1, len(a)):
                a[j][k] = (a[j][k]*pivot-a[j][i]*a[i][k])//previous
        previous = pivot
    return sign*a[-1][-1]

def inverse(a):
    size=len(a)
    a=[list(map(Fraction,row))+[Fraction(i==j) for j in range(size)]
       for i,row in enumerate(a)]
    for i in range(size):
        j=next(j for j in range(i,size) if a[j][i])
        a[i],a[j]=a[j],a[i]
        pivot=a[i][i]
        a[i]=[entry/pivot for entry in a[i]]
        for j in range(size):
            if j!=i:
                coefficient=a[j][i]
                a[j]=[entry-coefficient*pivot_entry for entry,pivot_entry in zip(a[j],a[i])]
    return [row[size:] for row in a]

def host_and_modules():
    # The presentation and selected modules are those of Claim 68.
    field=qpa.Field.prime(5)
    arrows=[item for i in range(3) for item in [("v1","v2",f"a{i}"),("v2","v1",f"c{i}")]]
    path=qpa.PathAlgebra(field,qpa.Quiver(["v1","v2"],arrows))
    aa=[path.generator(f"a{i}") for i in range(3)]
    cc=[path.generator(f"c{i}") for i in range(3)]
    relations=[r for i in range(3) for j in range(3) if i!=j for r in [aa[i]*cc[j],cc[i]*aa[j]]]
    relations += [r for i in (1,2) for r in [aa[i]*cc[i]-aa[0]*cc[0],cc[i]*aa[i]-cc[0]*aa[0]]]
    algebra=path.quotient(relations)
    i1=algebra.module_from_integer_matrices([1,0],[])
    i2=algebra.module_from_integer_matrices([3,1],[(f"a{i}",[[int(j==i)] for j in range(3)]) for i in range(3)])
    x=algebra.module_from_integer_matrices([1,1],[("a0",[[1]])])
    modules=[*algebra.indecomposable_projectives(),i2,x,i1.first_syzygy(),x.first_syzygy()]
    return field,algebra,arrows,modules

def encode(module):
    return {"dimensions":module.dimension_vector,"actions":[[[str(x) for x in row] for row in mat] for mat in module.arrow_matrices]}

def encode_map(mapping):
    return [[[str(x) for x in row] for row in mat] for mat in mapping.vertex_matrices]

def pool(algebra,arrows,modules,output):
    basic=list(modules)
    cases=[]
    filenames=[f"line-{line}.json" for line in ["0","1","2","3","4","inf"]]
    filenames += [f"socle-{removal}.json" for removal in ["simple-first","simple-second","simple-diagonal","two-simples-first","socle-first","socle-both"]]
    for filename in filenames:
        payload=json.loads(Path(output).with_name(filename).read_text())
        indices=[]
        for encoded in payload["basic_modules"][6:]:
            actions=[(arrow[2],[[int(x.split()[0]) for x in row] for row in matrix])
                     for arrow,matrix in zip(arrows,encoded["actions"])]
            module=algebra.module_from_integer_matrices(encoded["dimensions"],actions)
            index=next((i for i,m in enumerate(basic) if module.isomorphism_to(m) is not None),None)
            if index is None:
                index=len(basic)
                basic.append(module)
            indices.append(index)
        cases.append({"input":filename,"indices":indices})
    matrix=[[int(a.hom_dimension_to(b)) for b in basic] for a in basic]
    subset_results=[]
    for size in range(1,len(basic)-5):
        for subset in itertools.combinations(range(6,len(basic)),size):
            selected=list(range(6))+list(subset)
            minor=[[matrix[i][j] for j in selected] for i in selected]
            subset_results.append({"indices":subset,"determinant":det(minor)})
    result={"engine":importlib.metadata.version("qpa-rust"),"field":"GF(5)",
            "module_side":"right","cases":cases,"hom_matrix":matrix,
            "basic_modules":[encode(m) for m in basic],"subsets":subset_results}
    host_inverse=inverse([row[:6] for row in matrix[:6]])
    correction=[[sum(matrix[i][a]*host_inverse[a][b]*matrix[b][j]
                     for a in range(6) for b in range(6))
                 for j in range(6,len(basic))] for i in range(6,len(basic))]
    assert all(x.denominator==1 for row in host_inverse+correction for x in row)
    result["host_inverse"]=[[int(x) for x in row] for row in host_inverse]
    result["schur_correction"]=[[int(x) for x in row] for row in correction]
    result["schur_matrix"]=[[matrix[i+6][j+6]-int(correction[i][j])
                             for j in range(len(basic)-6)] for i in range(len(basic)-6)]
    Path(output).write_text(json.dumps(result,indent=2)+"\n")
    log("pool",count=len(basic)-6,cases=cases,subsets=subset_results)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--line",default="0")
    parser.add_argument("--removal",default="simple-first",choices=["simple-first","simple-second","simple-diagonal","two-simples-first","socle-first","socle-both"])
    parser.add_argument("--pool",action="store_true")
    parser.add_argument("--structure",action="store_true")
    parser.add_argument("--output",required=True)
    args=parser.parse_args()
    started=time.monotonic()
    field,algebra,arrows,modules=host_and_modules()
    log("host",dims=[m.dimension_vector for m in modules])
    if args.pool:
        pool(algebra,arrows,modules,args.output)
        return
    u=qpa.MatrixModule.projective_resolution_of_simple_module_over_endo(modules,4,3).syzygies[0]
    v=qpa.MatrixModule.projective_resolution_of_simple_module_over_endo(modules,6,3).syzygies[0]
    end_v_dimension=int(v.hom_dimension_to(v))
    log("kernels",u=u.dimension_vector,v=v.dimension_vector,end_v_dimension=end_v_dimension)
    cover=qpa.MatrixModule.right_approximation_by_add_list(modules,u)
    log("list_approximation",source=cover.source.dimension_vector)
    cover=cover.right_minimal_version()[0]
    minimal=cover.is_right_minimal
    if not minimal: raise RuntimeError("Approximation is not right minimal.")
    log("minimal_approximation",source=cover.source.dimension_vector,right_minimal=minimal)
    kernel_inclusion=cover.kernel_inclusion()
    kernel=kernel_inclusion.source
    log("cover",source=cover.source.dimension_vector,kernel=kernel.dimension_vector,onto=cover.is_surjective)
    if args.structure:
        model=qpa.MatrixModule.direct_sum([modules[5]]+[modules[1]]*6)
        model_iso=model.isomorphism_to(cover.source)
        if model_iso is None: raise RuntimeError("Expected cover decomposition failed.")
        p2_socle=modules[1].socle_inclusion()
        y_projection=p2_socle.cokernel_projection()
        payload={"engine":importlib.metadata.version("qpa-rust"),"field":"GF(5)",
                 "module_side":"right","arrows":arrows,
                 "cover_source":encode(cover.source),"cover":encode_map(cover),
                 "cover_model":encode(model),"model_to_cover_isomorphism":encode_map(model_iso),
                 "kernel":encode(kernel),"kernel_inclusion":encode_map(kernel_inclusion),
                 "kernel_socle_dimensions":kernel.socle().dimension_vector,
                 "omega_x":encode(modules[5]),"omega_x_socle_dimensions":modules[5].socle().dimension_vector,
                 "p2":encode(modules[1]),"p2_socle_dimensions":p2_socle.source.dimension_vector,
                 "y":encode(y_projection.range),"p2_to_y":encode_map(y_projection)}
        Path(args.output).write_text(json.dumps(payload,indent=2)+"\n")
        log("structure",kernel_socle=payload["kernel_socle_dimensions"],omega_x_socle=payload["omega_x_socle_dimensions"],p2_socle=payload["p2_socle_dimensions"])
        return
    vv=qpa.MatrixModule.direct_sum([v,v])
    iso=vv.isomorphism_to(kernel)
    if iso is None:
        raise RuntimeError("The actual relative kernel is not V plus V; revise the construction.")
    incl=vv.direct_sum_inclusions()
    socle=v.socle_inclusion()
    simples=socle.source.decompose_with_inclusions()
    simple_maps=[f.compose(socle) for f in simples]
    log("socle",dimensions=socle.source.dimension_vector,simple_dimensions=[f.source.dimension_vector for f in simple_maps])
    if args.removal=="simple-first":
        line=simple_maps[0].compose(incl[0])
    elif args.removal=="simple-second":
        line=simple_maps[0].compose(incl[1])
    elif args.removal=="simple-diagonal":
        line=simple_maps[0].compose(incl[0])+simple_maps[0].compose(incl[1])
    elif args.removal=="two-simples-first":
        source=qpa.MatrixModule.direct_sum([f.source for f in simple_maps[:2]])
        projections=source.direct_sum_projections()
        line=projections[0].compose(simple_maps[0]).compose(incl[0])+projections[1].compose(simple_maps[1]).compose(incl[0])
    elif args.removal=="socle-first":
        line=socle.compose(incl[0])
    else:
        line=vv.socle_inclusion()
    embedding=line.compose(iso).compose(kernel_inclusion)
    projection=embedding.cokernel_projection()
    z=projection.range
    log("quotient",dims=z.dimension_vector,embedding_monic=embedding.is_injective)
    zero=embedding.source.zero_map_to(u)
    induced=embedding.morphism_on_cokernel(zero,embedding.source.identity(),cover)
    if induced is None or not induced.is_surjective:
        raise RuntimeError("Induced quotient map failed.")
    # Identify the quotient of U by the zero map with U using QPA.
    target_iso=induced.range.isomorphism_to(u)
    if target_iso is None: raise RuntimeError("Zero-map cokernel has wrong target.")
    quotient_map=induced.compose(target_iso)
    log("induced",kernel=quotient_map.kernel().dimension_vector)
    decomposition=z.decompose_with_inclusions()
    basic=list(modules)
    summands=[]
    for inclusion in decomposition:
        summand=inclusion.source
        index=next((i for i,m in enumerate(basic) if summand.isomorphism_to(m) is not None),None)
        if index is None:
            index=len(basic)
            basic.append(summand)
        summands.append({"basic_index":index,"dimensions":summand.dimension_vector,
                         "inclusion":encode_map(inclusion)})
    log("basic",count=len(basic),dims=[m.dimension_vector for m in basic])
    matrix=[[int(a.hom_dimension_to(b)) for b in basic] for a in basic]
    value=det(matrix)
    log("determinant",value=value,endomorphism_dimension=sum(map(sum,matrix)))
    payload={
        "engine":importlib.metadata.version("qpa-rust"),"field":"GF(5)","module_side":"right",
        "removal":args.removal,"removed_module":encode(embedding.source),
        "arrows":arrows,"u":encode(u),"v":encode(v),
        "end_v_dimension":end_v_dimension,"right_minimal":minimal,
        "approximation_source":encode(cover.source),"approximation":encode_map(cover),
        "full_kernel":encode(kernel),"full_kernel_inclusion":encode_map(kernel_inclusion),
        "v_squared_to_full_kernel_isomorphism":encode_map(iso),
        "kernel_embedding":encode_map(embedding),"quotient_projection":encode_map(projection),
        "z":encode(z),"z_to_u":encode_map(quotient_map),
        "z_decomposition":summands,
        "basic_modules":[encode(m) for m in basic],"hom_matrix":matrix,"hom_determinant":value,
        "endomorphism_dimension":sum(map(sum,matrix)),"elapsed_seconds":time.monotonic()-started,
        "nonfactoring_map_reason":"A nonzero kernel quotient of a minimal right approximation cannot factor back through add(N).",
    }
    Path(args.output).write_text(json.dumps(payload,indent=2)+"\n")
    log("complete",elapsed_seconds=payload["elapsed_seconds"])

if __name__=="__main__": main()
