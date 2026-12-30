"""Test magnitude under Serre localization and ambient-simple deletion.

QPA computes modules, Hom, socles, and Ext. The fresh scope is every quadratic
monomial quotient of every orientation of D4 and D5. All are quotients of
representation-finite hereditary algebras, so exact AR knitting terminates.
An optional existing hereditary census is reanalysed by exact linear algebra.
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
sys.path.insert(0, str(ROOT))
import qpa
import sympy as sp
from lib.ar_knitting_qpa import knit_indecomposables

TREES = {"D4": (4, [(0,1),(0,2),(0,3)]),
         "D5": (5, [(0,2),(1,2),(2,3),(3,4)])}


def analyse(dimensions, socles, hom, allowed, simple_ext, *, all_deletions):
    H = sp.Matrix(hom)
    n = len(dimensions[0])
    classes = []
    for mask in range(1 << len(allowed)):
        excluded = [j for t,j in enumerate(allowed) if mask >> t & 1]
        keep = [i for i,soc in enumerate(socles)
                if all(soc[j] == 0 for j in excluded)]
        local = [i for i in keep if all(simple_ext[j][i] == 0 for j in excluded)]
        chi = sum(H.extract(keep,keep).inv())
        local_chi = sum(H.extract(local,local).inv())
        assert chi.q == local_chi.q == 1
        deletions = []
        if all_deletions:
            for j in range(n):
                if j in excluded:
                    continue
                remaining = [i for i in keep if dimensions[i][j] == 0]
                deleted_chi = sum(H.extract(remaining,remaining).inv()) if remaining else 0
                deletions.append({"simple": j, "module_indices": remaining,
                                  "chi": int(deleted_chi), "drop": int(chi-deleted_chi)})
        classes.append({"excluded_simples": excluded, "module_indices": keep,
                        "local_module_indices": local, "ambient_simple_count": n-len(excluded),
                        "chi": int(chi), "local_chi": int(local_chi),
                        "localization_difference": int(chi-local_chi),
                        "deletions": deletions})
    return classes


def fresh_case(kind, orientation, directed, zero_paths):
    n = TREES[kind][0]
    parent = qpa.PathAlgebra(qpa.Field.prime(2), qpa.Quiver(
        [f"v{i}" for i in range(n)],
        [(f"v{u}",f"v{v}",f"a{j}") for j,(u,v) in enumerate(directed)]))
    algebra = parent.quotient([parent.generator(f"a{i}")*parent.generator(f"a{j}")
                               for i,j in zero_paths])
    catalog = knit_indecomposables(algebra)
    assert catalog.exhausted
    modules = list(catalog.modules)
    dimensions = [list(m.dimension_vector) for m in modules]
    socles = [list(m.socle().dimension_vector) for m in modules]
    hom = [[len(x.hom_basis_to(y) or []) for y in modules] for x in modules]
    psoc = [list(p.socle().dimension_vector) for p in algebra.indecomposable_projectives()]
    allowed = [j for j in range(n) if all(d[j] == 0 for d in psoc)]
    simples = list(algebra.simple_modules())
    simple_by_vertex = {list(e.dimension_vector).index(1): e for e in simples}
    ext = {j: [int(simple_by_vertex[j].ext1(m).dimension) for m in modules] for j in allowed}
    classes = analyse(dimensions,socles,hom,allowed,ext,all_deletions=True)
    return {"type": kind, "orientation": orientation, "arrows": directed,
            "zero_paths": zero_paths, "dimensions": dimensions, "socles": socles,
            "hom_matrix": hom, "allowed_excluded_simples": allowed,
            "simple_ext1": ext, "classes": classes}


def summarize(rows):
    classes = [(i,c) for i,r in enumerate(rows) for c in r["classes"]]
    return {"algebras": len(rows), "classes": len(classes),
            "localization_differences": dict(Counter(c["localization_difference"] for _,c in classes)),
            "deletion_drops": dict(Counter(d["drop"] for _,c in classes for d in c["deletions"])),
            "bound_failures": [[i,c] for i,c in classes if c["chi"] < c["ambient_simple_count"]],
            "localization_failures": [[i,c] for i,c in classes if c["localization_difference"] < 0],
            "deletion_failures": [[i,c] for i,c in classes if any(d["drop"] < 1 for d in c["deletions"])]}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--hereditary-input", type=Path)
    args = parser.parse_args()
    rows = []
    for kind, (_,edges) in TREES.items():
        for orientation in range(1 << len(edges)):
            directed = [(v,u) if orientation >> j & 1 else (u,v)
                        for j,(u,v) in enumerate(edges)]
            paths = [(i,j) for i,(_,v) in enumerate(directed)
                     for j,(u,_) in enumerate(directed) if v == u]
            for mask in range(1 << len(paths)):
                zeros = [p for i,p in enumerate(paths) if mask >> i & 1]
                rows.append(fresh_case(kind,orientation,directed,zeros))
        print(kind, "complete", len(rows), flush=True)
    inherited = []
    if args.hereditary_input:
        source = json.loads(args.hereditary_input.read_text())
        for case in source["cases"]:
            dims, hom = case["dimensions"], case["hom_matrix"]
            n = len(dims[0])
            allowed = [j for j in range(n) if any(j in c["excluded_simples"] for c in case["classes"])]
            simples = {j: next(i for i,d in enumerate(dims) if d[j] == 1 and sum(d) == 1)
                       for j in allowed}
            ext = {j: [hom[simples[j]][i]-d[j]+sum(d[v] for u,v in case["arrows"] if u == j)
                       for i,d in enumerate(dims)] for j in allowed}
            classes = analyse(dims,case["socles"],hom,allowed,ext,all_deletions=True)
            assert [c["chi"] for c in classes] == [c["chi"] for c in case["classes"]]
            inherited.append({"type": case["type"], "orientation": case["orientation"], "classes": classes})
    result = {"date": datetime.now().astimezone().isoformat(),
              "command": shlex.join(["uv","run","python",*sys.argv]),
              "engine": "QPA Rust Python binding", "qpa_version": version("qpa-rust"),
              "field": "GF(2)", "module_side": "right",
              "conventions": "Arrow matrices act on rows; products in traversal order.",
              "scope": "Every quadratic monomial quotient of every orientation of D4,D5; optional exact reanalysis of the specified hereditary census.",
              "fresh_summary": summarize(rows), "fresh_cases": rows,
              "hereditary_input": str(args.hereditary_input) if args.hereditary_input else None,
              "hereditary_summary": summarize(inherited), "hereditary_cases": inherited}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"fresh": result["fresh_summary"], "hereditary": result["hereditary_summary"]},indent=2))


if __name__ == "__main__":
    main()
