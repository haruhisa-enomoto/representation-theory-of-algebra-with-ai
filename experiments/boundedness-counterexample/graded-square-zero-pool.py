"""Verify graded Hom data for an all-power tensor-word obstruction."""
import importlib.metadata
import json
import platform
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import qpa
from lib.presilting_window_qpa import TensorWindow


def build_pool(r):
    field=qpa.Field.prime(2)
    arrows=[("v0","v1","f"),("v2","v3","h"),("v0","v3","g")]
    arrows += [("v1","v2",f"t{i}") for i in range(r)]
    parent=qpa.PathAlgebra(field,qpa.Quiver([f"v{i}" for i in range(4)],arrows))
    relations=[]
    for i in range(r):
        relations += [parent.generator("f")*parent.generator(f"t{i}"),
                      parent.generator(f"t{i}")*parent.generator("h")]
    algebra=parent.quotient(relations)
    window=TensorWindow(algebra,3,field=field)
    pool=[{"name":f"P{i}","shape":[[i]],"masks":[]} for i in range(4)]
    for name,shape,mask in [
        ("f",[[1],[0]],[1]), ("g",[[3],[0]],[1]), ("h",[[3],[2]],[1]),
        ("fg",[[1,3],[0]],[1,1]), ("gh",[[3],[0,2]],[1,1]),
        ("fgh",[[1,3],[0,2]],[1,0,1,1])]:
        pool.append({"name":name,"shape":shape,"masks":[mask]})
    placed=[]
    for entry in pool:
        shape=entry["shape"]
        diffs=[window.differential_matrices(shape[0],shape[1],entry["masks"][0])] if len(shape)==2 else []
        placed.append([window.tensor_module(shape,diffs,pos) for pos in range(3)])
    # Ext^1 over the window algebra realizes Hom_K(X,Y[d]) by placing Y
    # in degree 1-d. Two-term source objects have no Hom outside -1,0,1.
    profiles=[[[placed[i][0].ext1(placed[j][1-degree]).dimension for degree in (-1,0,1)]
               for j in range(10)] for i in range(10)]
    for i in range(10):
        assert profiles[i][i][1:]==[1,0]
    return {"r":r,"dimension":int(algebra.dimension()),"simple_pd":window.simple_pd,
            "pool":pool,"profiles":profiles}


def main():
    rows=[build_pool(r) for r in (0,2)]
    potential=[0,1,0,1,4,3,2,2,4,3]
    base=rows[0]["profiles"]
    extended=rows[1]["profiles"]
    for i in range(10):
        assert base[i][i]==[0,1,0]
        for j in range(10):
            for degree in (-1,0,1):
                assert extended[i][j][degree+1]>=base[i][j][degree+1]
            support=[degree for degree in (-1,0,1) if base[i][j][degree+1]]
            if i!=j and support:
                assert 5*max(support)>potential[j]-potential[i]
    assert rows[0]["dimension"]==7 and rows[1]["dimension"]==9
    assert rows[1]["simple_pd"]==[3,2,1,0]
    assert extended[-1][-1]==[2,1,0]
    output={"date":datetime.now().astimezone().isoformat(),"agent":"/root",
            "status":"verified-computationally",
            "scope":"r=0 and r=2 over GF(2), ten specified complexes, all 100 ordered pairs and all Hom degrees",
            "command":"uv run python experiments/boundedness-counterexample/graded-square-zero-pool.py",
            "engine":"qpa-rust","engine_version":importlib.metadata.version("qpa-rust"),
            "python_version":platform.python_version(),
            "conventions":"Right modules; paths left to right; cohomological two-term complexes in degrees 0,1",
            "profile_degrees":[-1,0,1],"potential_numerators":potential,"potential_denominator":5,
            "algebras":rows,"certificate_checks_passed":True}
    path=Path("data/boundedness-counterexample/graded-square-zero-pool.json")
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(output,indent=2)+"\n")
    print(json.dumps({"output":str(path),"verified":True,"negative_self_hom_r2":extended[-1][-1],
                      "potential_numerators":potential}),flush=True)


if __name__=="__main__":
    main()
