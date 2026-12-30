"""QPA sanity checks for the all-Nakayama torsionfree magnitude proof."""
from __future__ import annotations

import argparse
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


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    rows = []
    for kupisch in ([2,3], [3,4,4], [3,3,4], [4,5,4,3]):
        construction = qpa.nakayama_algebra(qpa.Field.prime(2),kupisch)
        assert construction.is_valid
        algebra = construction.algebra.algebra.quotient_algebra
        catalog = knit_indecomposables(algebra,expected_count=sum(kupisch))
        assert catalog.exhausted
        modules = list(catalog.modules)
        dims = [list(m.dimension_vector) for m in modules]
        socles = [list(m.socle().dimension_vector) for m in modules]
        H = sp.Matrix([[len(x.hom_basis_to(y) or []) for y in modules] for x in modules])
        psoc = [list(p.socle().dimension_vector) for p in algebra.indecomposable_projectives()]
        allowed = [j for j in range(len(kupisch)) if all(d[j] == 0 for d in psoc)]
        classes = []
        for mask in range(1 << len(allowed)):
            excluded = [j for t,j in enumerate(allowed) if mask >> t & 1]
            ids = [i for i,d in enumerate(socles) if all(d[j] == 0 for j in excluded)]
            chi = sum(H.extract(ids,ids).inv())
            b = len(kupisch)-len(excluded)
            assert chi == b
            classes.append({"excluded_simples": excluded, "module_indices": ids,
                            "chi": int(chi), "ambient_simple_count": b})
        rows.append({"qpa_admissible_sequence": kupisch, "dimensions": dims,
                     "socles": socles, "hom_matrix": [[int(x) for x in row] for row in H.tolist()],
                     "classes": classes})
    result = {"date": datetime.now().astimezone().isoformat(),
              "command": shlex.join(["uv","run","python",*sys.argv]),
              "engine": "QPA Rust Python binding", "qpa_version": version("qpa-rust"),
              "field": "GF(2)", "module_side": "right",
              "conventions": "QPA admissible-sequence constructor; arrow matrices act on rows.",
              "scope": "Four displayed cyclic Nakayama algebras; all their faithful hereditary torsionfree classes.",
              "algebras": len(rows), "class_count": sum(len(r["classes"]) for r in rows),
              "cases": rows}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print({"algebras": result["algebras"], "classes": result["class_count"], "failures": 0})


if __name__ == "__main__":
    main()
