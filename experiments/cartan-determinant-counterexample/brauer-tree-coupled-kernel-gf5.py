#!/usr/bin/env python3
"""One source-derived interacting square-zero layer, with external guards."""
from __future__ import annotations
import argparse
import importlib.metadata
import json
from pathlib import Path
import resource
import time
import qpa

resource.setrlimit(resource.RLIMIT_AS,(2*1024**3,2*1024**3))

def log(stage,**data):
    print(json.dumps({"stage":stage,**data}),flush=True)

def integer(x):
    return int(str(x).split()[0])%5

def matrices(module):
    return [[[integer(x) for x in row] for row in matrix] for matrix in module.arrow_matrices]

def encode(module):
    return {"dimensions":module.dimension_vector,"actions":matrices(module)}

def construct():
    field=qpa.Field.prime(5)
    old=[("v1","v1","x"),("v1","v2","a"),("v2","v1","b")]
    path=qpa.PathAlgebra(field,qpa.Quiver(["v1","v2"],old))
    x,a,b=[path.generator(name) for name in ["x","a","b"]]
    r=path.quotient([x*x*x-a*b,x*a,b*x])
    simples=[r.module_from_integer_matrices(d,[]) for d in [[1,0],[0,1]]]
    covers=[s.projective_cover() for s in simples]
    projs=[f.source for f in covers]
    log("old",dimension=int(r.dimension()),projectives=[p.dimension_vector for p in projs])
    arrows=old+[("v1","v1",f"u{j}") for j in range(2)]+[("v2","v1",f"v{j}") for j in range(2)]+[("v2","v2",f"w{j}") for j in range(2)]
    bp=qpa.PathAlgebra(field,qpa.Quiver(["v1","v2"],arrows))
    gens={name:bp.generator(name) for _,_,name in arrows}
    x,a,b=[gens[name] for name in ["x","a","b"]]
    us=[gens[f"u{j}"] for j in range(2)]
    vs=[gens[f"v{j}"] for j in range(2)]
    ws=[gens[f"w{j}"] for j in range(2)]
    relations=[x*x*x-a*b,x*a,b*x]
    for u in us:
        relations += [x*u,b*u,u*x]
    for v,w in zip(vs,ws):
        relations += [a*v,a*w,v*a,w*b-v*x*x]
    relations += [u*z for u in us for z in us]
    relations += [v*u for v in vs for u in us]
    relations += [w*v for w in ws for v in vs]
    relations += [w*z for w in ws for z in ws]
    host=bp.quotient(relations)
    log("host",dimension=int(host.dimension()))
    if int(host.dimension())!=20: raise RuntimeError("Host is not the predicted 20-dimensional square-zero extension.")
    inflated=[host.module_from_integer_matrices(p.dimension_vector,[(old[i][2],m) for i,m in enumerate(matrices(p))]) for p in projs]

    # Choose top lifts using the actual QPA projective-cover matrices.
    top=[]
    for vertex,cover in enumerate(covers):
        column=[integer(row[0]) for row in cover.vertex_matrices[vertex]]
        index=next(i for i,value in enumerate(column) if value)
        vector=[0]*len(column);vector[index]=pow(column[index],-1,5)
        top.append(vector)
    def action(vector,matrix):
        return [sum(vector[i]*matrix[i][j] for i in range(len(vector)))%5 for j in range(len(matrix[0]))]
    pm=[matrices(p) for p in projs]
    bvec=action(top[1],pm[1][2])
    xvec=action(top[0],pm[0][0])
    avec=action(top[0],pm[0][1])
    new=[]
    for number,(u,v) in enumerate([(projs[1],projs[0]),(projs[0],projs[1])]):
        base=qpa.MatrixModule.direct_sum([u,u,v])
        dims=base.dimension_vector
        actions=[(old[i][2],m) for i,m in enumerate(matrices(base))]
        source_vertex=number
        top_column=[integer(row[0]) for row in covers[number].vertex_matrices[source_vertex]]
        specs=[(f"u{j}",0,j,bvec) for j in range(2)] if number==0 else [(name,target,j,vec) for j in range(2) for name,target,vec in [(f"v{j}",0,xvec),(f"w{j}",1,avec)]]
        for name,target_vertex,copy,vector in specs:
            matrix=[[0]*dims[target_vertex] for _ in range(dims[source_vertex])]
            source_offset=2*u.dimension_vector[source_vertex]
            target_offset=copy*u.dimension_vector[target_vertex]
            for i,coefficient in enumerate(top_column):
                for j,value in enumerate(vector):
                    matrix[source_offset+i][target_offset+j]=(coefficient*value)%5
            actions.append((name,matrix))
        new.append(host.module_from_integer_matrices(dims,actions))
    modules=inflated+new
    decomposition_counts=[len(m.decompose()) for m in modules]
    log("basicity",decomposition_counts=decomposition_counts)
    if decomposition_counts != [1,1,1,1]:
        raise RuntimeError("The proposed four summands are not all indecomposable.")
    hom=[[int(m.hom_dimension_to(n)) for n in modules] for m in modules]
    expected=[[4,1,5,9],[1,2,5,3],[4,3,10,11],[3,2,7,8]]
    log("hom",dimensions=[m.dimension_vector for m in modules],matrix=hom)
    if hom!=expected: raise RuntimeError("The exact Hom matrix differs from the source formula.")
    return host,arrows,modules,hom

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--simple",type=int,default=0)
    parser.add_argument("--kernel",type=int,default=0)
    parser.add_argument("--length",type=int,default=6)
    parser.add_argument("--output",required=True)
    args=parser.parse_args();started=time.monotonic()
    host,arrows,modules,hom=construct()
    result={"engine":importlib.metadata.version("qpa-rust"),"field":"GF(5)","module_side":"right",
            "host_dimension":int(host.dimension()),"arrows":arrows,"modules":[encode(m) for m in modules],
            "hom_matrix":hom,"hom_determinant":-1,"endomorphism_dimension":sum(map(sum,hom))}
    if args.kernel:
        i=args.kernel-1;j=1-i
        k=modules[i].radical()
        approximation=qpa.MatrixModule.right_approximation_by_add_list(modules,k)
        log("kernel_list_approximation",source=approximation.source.dimension_vector,target=k.dimension_vector)
        approximation=approximation.right_minimal_version()[0]
        inclusion=approximation.kernel_inclusion()
        log("kernel_minimal_approximation",source=approximation.source.dimension_vector,kernel=inclusion.source.dimension_vector)
        q=[modules[0],modules[1]] if i==0 else [modules[0]]
        model=qpa.MatrixModule.direct_sum(q+[modules[2+j]]*2)
        comparison=model.isomorphism_to(approximation.source)
        if comparison is None: raise RuntimeError("Relative cover source is not Q_i plus E_j squared.")
        result["kernel_target_index"]=args.kernel
        result["k"]=encode(k);result["relative_cover_source"]=encode(approximation.source)
        result["relative_cover"]=[[[integer(x) for x in row] for row in matrix] for matrix in approximation.vertex_matrices]
        result["w"]=encode(inclusion.source)
        result["w_inclusion"]=[[[integer(x) for x in row] for row in matrix] for matrix in inclusion.vertex_matrices]
        result["model_to_cover"]=[[[integer(x) for x in row] for row in matrix] for matrix in comparison.vertex_matrices]
    if args.simple:
        log("resolution_start",simple=args.simple,length=args.length)
        resolution=qpa.MatrixModule.projective_resolution_of_simple_module_over_endo(modules,args.simple,args.length)
        result["simple"]=args.simple;result["length"]=args.length
        result["projective_dimension"]=resolution.projective_dimension
        result["relative_kernels"]=[encode(m) for m in resolution.syzygies]
        log("resolution",projective_dimension=resolution.projective_dimension,kernel_dimensions=[m.dimension_vector for m in resolution.syzygies])
    result["elapsed_seconds"]=time.monotonic()-started
    Path(args.output).write_text(json.dumps(result,indent=2)+"\n")
    log("complete",elapsed_seconds=result["elapsed_seconds"])

if __name__=="__main__": main()
