"""Finite hereditary torsionfree classes and their magnitude over GF(2).

QPA supplies modules, Hom spaces and socles; SymPy supplies exact matrix algebra.
Scope is every orientation of A4,D4,D5,D6,E6 and every faithful hereditary
torsion pair in each module category. This is not a census of all algebras.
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

TREES = {
    "A4": (4, [(0,1),(1,2),(2,3)], 10, 4),
    "D4": (4, [(0,1),(0,2),(0,3)], 12, 5),
    "D5": (5, [(0,2),(1,2),(2,3),(3,4)], 20, 7),
    "D6": (6, [(0,2),(1,2),(2,3),(3,4),(4,5)], 30, 9),
    "E6": (6, [(0,1),(1,2),(2,3),(3,4),(2,5)], 36, 11),
}


def run_case(kind, orientation):
    n, edges, expected, full_chi = TREES[kind]
    directed = [(v,u) if orientation >> j & 1 else (u,v)
                for j,(u,v) in enumerate(edges)]
    A = qpa.PathAlgebra(qpa.Field.prime(2), qpa.Quiver(
        [f"v{i}" for i in range(n)],
        [(f"v{u}",f"v{v}",f"a{j}") for j,(u,v) in enumerate(directed)]
    )).quotient([])
    catalog = knit_indecomposables(A, expected_count=expected)
    assert catalog.exhausted and len(catalog.modules) == expected
    modules = list(catalog.modules)
    dimensions = [list(m.dimension_vector) for m in modules]
    socles = [list(m.socle().dimension_vector) for m in modules]
    H = sp.Matrix([[len(x.hom_basis_to(y) or []) for y in modules] for x in modules])
    assert sum(H.inv()) == full_chi
    psoc = [list(p.socle().dimension_vector) for p in A.indecomposable_projectives()]
    allowed = [j for j in range(n) if all(d[j] == 0 for d in psoc)]
    classes = []
    for mask in range(1 << len(allowed)):
        excluded = [j for t,j in enumerate(allowed) if mask >> t & 1]
        keep = [i for i,soc in enumerate(socles) if all(soc[j] == 0 for j in excluded)]
        B = H.extract(keep, keep)
        inverse = B.inv()
        chi = sum(inverse)
        assert chi.q == 1
        b = n - len(excluded)
        thin = all(max(dimensions[i]) <= 1 for i in keep)
        boundary_thin = all(dimensions[i][j] <= 1 for i in keep for j in range(n)
                            if j not in excluded)
        classes.append({"excluded_simples": excluded, "module_indices": keep,
                        "chi": int(chi), "projective_injectives": b,
                        "excess": int(chi)-b, "all_modules_thin": thin,
                        "remaining_coordinates_thin": boundary_thin})
    return {"type": kind, "orientation": orientation, "arrows": directed,
            "dimensions": dimensions, "socles": socles,
            "hom_matrix": [[int(v) for v in row] for row in H.tolist()],
            "classes": classes}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    engine_version = version("qpa-rust")
    rows = []
    for kind, (_,edges,_,_) in TREES.items():
        for orientation in range(1 << len(edges)):
            rows.append(run_case(kind, orientation))
        print(kind, "complete", flush=True)
    classes = [(r,c) for r in rows for c in r["classes"]]
    summary = {
        "orientations": len(rows), "torsionfree_classes": len(classes),
        "bound_failures": [[r["type"],r["orientation"],c] for r,c in classes if c["excess"] < 0],
        "thin_equality_failures": [[r["type"],r["orientation"],c] for r,c in classes
                                   if (c["excess"] == 0) != c["all_modules_thin"]],
        "boundary_thin_equality_failures": sum((c["excess"] == 0) != c["remaining_coordinates_thin"]
                                                for r,c in classes),
        "by_type": {k: dict(Counter(c["excess"] for r,c in classes if r["type"] == k)) for k in TREES},
    }
    result = {"date": datetime.now().astimezone().isoformat(),
              "command": shlex.join(["uv","run","python",*sys.argv]),
              "engine": "QPA Rust Python binding", "qpa_version": engine_version,
              "field": "GF(2)", "module_side": "right",
              "conventions": "Arrow matrices act on rows; products in traversal order.",
              "scope": "All orientations and faithful hereditary torsion pairs for the five named Dynkin types.",
              "summary": summary, "cases": rows}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: len(v) if isinstance(v, list) else v
                      for k,v in summary.items()}, indent=2))


if __name__ == "__main__":
    main()
