"""Decompose the Serre-localization magnitude defect and test splitting.

Reanalyse the 1,718 distinct previously specified presentation/class pairs,
then compute all orientations of a path on 2--5 vertices with a square-zero
loop at its first endpoint. QPA performs all fresh module calculations.
"""
from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime
from importlib.metadata import version
import json
from pathlib import Path
import shlex
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT))
import qpa
import sympy as sp
from lib.ar_knitting_qpa import knit_indecomposables


def defect(H, keep, local):
    A = H.extract(local,local)
    F = H.extract(keep,keep)
    R = H.extract(keep,local)*A.inv()
    assert all(x.q == 1 and x >= 0 for x in R)
    counts = [sum(R.row(i)) for i in range(len(keep))]
    assert min(counts) >= 1
    coweight = sp.ones(1,len(keep))*F.inv()
    contributions = [(1-counts[i])*coweight[i] for i in range(len(keep))]
    difference = sum(F.inv())-sum(A.inv())
    assert sum(contributions) == difference
    return {"summand_counts": list(map(int,counts)),
            "coweighting": list(map(int,coweight)),
            "contributions": list(map(int,contributions)),
            "difference": int(difference), "chi": int(sum(F.inv())),
            "local_chi": int(sum(A.inv())), "max_summand_count": int(max(counts)),
            "localization_multiplicities": [[int(x) for x in row] for row in R.tolist()]}


def loop_case(n, orientation):
    edges = [(i+1,i) if orientation >> i & 1 else (i,i+1) for i in range(n-1)]
    parent = qpa.PathAlgebra(qpa.Field.prime(2),qpa.Quiver(
        [f"v{i}" for i in range(n)],[("v0","v0","a")]+
        [(f"v{u}",f"v{v}",f"b{i}") for i,(u,v) in enumerate(edges)]))
    a = parent.generator("a")
    algebra = parent.quotient([a*a])
    expected = n*(3*n+1)//2
    catalog = knit_indecomposables(algebra,expected_count=expected)
    assert catalog.exhausted
    modules = list(catalog.modules)
    dims = [list(m.dimension_vector) for m in modules]
    soc = [list(m.socle().dimension_vector) for m in modules]
    H = sp.Matrix([[len(x.hom_basis_to(y) or []) for y in modules] for x in modules])
    assert sum(H.inv()) == n
    psoc = [list(p.socle().dimension_vector) for p in algebra.indecomposable_projectives()]
    allowed = [j for j in range(n) if all(d[j] == 0 for d in psoc)]
    simples = {list(e.dimension_vector).index(1): e for e in algebra.simple_modules()}
    ext = {j: [int(simples[j].ext1(m).dimension) for m in modules] for j in allowed}
    classes = []
    for mask in range(1 << len(allowed)):
        excluded = [j for t,j in enumerate(allowed) if mask >> t & 1]
        keep = [i for i,d in enumerate(soc) if all(d[j] == 0 for j in excluded)]
        local = [i for i in keep if all(ext[j][i] == 0 for j in excluded)]
        classes.append({"excluded_simples": excluded, "module_indices": keep,
                        "local_module_indices": local, "ambient_simple_count": n-len(excluded),
                        **defect(H,keep,local)})
    return {"vertices": n, "orientation": orientation, "path_arrows": edges,
            "loop": [0,0], "relation": "a*a=0", "expected_indecomposables": expected,
            "dimensions": dims, "socles": soc,
            "hom_matrix": [[int(x) for x in row] for row in H.tolist()],
            "simple_ext1": ext, "classes": classes}


def summary(rows):
    cs = [(i,j,c) for i,row in enumerate(rows) for j,c in enumerate(row["classes"])]
    return {"algebras": len(rows), "classes": len(cs),
            "object_occurrences": sum(len(c["module_indices"]) for _,_,c in cs),
            "difference_distribution": dict(Counter(c["difference"] for _,_,c in cs)),
            "contribution_distribution": dict(Counter(z for _,_,c in cs for z in c["contributions"])),
            "splitting_classes": sum(c["max_summand_count"] > 1 for _,_,c in cs),
            "monotonicity_failures": [[i,j] for i,j,c in cs if c["difference"] < 0],
            "equality_criterion_failures": [[i,j] for i,j,c in cs
                if (c["difference"] == 0) != (c["max_summand_count"] == 1)],
            "max_summand_bound_failures": [[i,j] for i,j,c in cs
                if c["difference"] < c["max_summand_count"]-1]}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input",type=Path,required=True)
    parser.add_argument("--output",type=Path,required=True)
    args = parser.parse_args()
    source = json.loads(args.input.read_text())
    hereditary = json.loads(Path(source["hereditary_input"]).read_text())
    previous = []
    indexed = [("hereditary_cases",i,c,orig) for i,(c,orig) in
               enumerate(zip(source["hereditary_cases"],hereditary["cases"]))]
    indexed += [("fresh_cases",i,c,c) for i,c in enumerate(source["fresh_cases"]) if c["zero_paths"]]
    for section,index,case,orig in indexed:
        H = sp.Matrix(orig["hom_matrix"])
        cs = []
        for c in case["classes"]:
            d = defect(H,c["module_indices"],c["local_module_indices"])
            assert d["difference"] == c["localization_difference"]
            cs.append({"excluded_simples": c["excluded_simples"],
                       "module_indices": c["module_indices"],
                       "local_module_indices": c["local_module_indices"], **d})
        previous.append({"source_section": section, "source_index": index,
                         "type": case["type"], "orientation": case["orientation"], "classes": cs})
    print("Reanalysis complete",summary(previous),flush=True)
    loops = []
    for n in range(2,6):
        for orientation in range(1 << (n-1)):
            loops.append(loop_case(n,orientation))
        print("Loop path",n,"complete",flush=True)
    result = {"date": datetime.now().astimezone().isoformat(),
              "command": shlex.join(["uv","run","python",*sys.argv]),
              "engine": "QPA Rust Python binding", "qpa_version": version("qpa-rust"),
              "sympy_version": sp.__version__, "field": "GF(2)", "module_side": "right",
              "conventions": "Arrow matrices act on rows; products in traversal order.",
              "input": str(args.input), "hereditary_input": source["hereditary_input"],
              "previous_summary": summary(previous), "previous_cases": previous,
              "loop_summary": summary(loops), "loop_cases": loops}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print("Loop summary",result["loop_summary"],flush=True)


if __name__ == "__main__":
    main()
