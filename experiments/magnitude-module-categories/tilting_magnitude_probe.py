"""One D4 tilting chamber and one A3 control, using source-faithful QPA.

Run from the repository root with uv run python experiments/magnitude-module-categories/tilting_magnitude_probe.py.
Right modules, row actions, GF(5). Hom matrices of tilted hearts use the
standard hereditary derived equivalence; no endomorphism-algebra enumeration
or hand-written module operations are used.
"""
from __future__ import annotations
import itertools
import importlib.metadata
import json
import platform
import sys
from pathlib import Path
import qpa
import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib"))
from ar_knitting_qpa import knit_indecomposables


def magnitude(matrix):
    return sum(sp.Matrix(matrix).inv()) if matrix else sp.Integer(0)


def compute(vertices, arrows, expected, chosen=None):
    algebra = qpa.PathAlgebra(qpa.Field.prime(5), qpa.Quiver(vertices, arrows))
    result = knit_indecomposables(algebra, expected_count=expected)
    assert result.complete
    modules = list(result.modules)
    dims = [m.dimension_vector for m in modules]
    assert len({tuple(d) for d in dims}) == expected
    hom = [[len(x.hom_basis_to(y) or []) for y in modules] for x in modules]
    ext = [[x.ext1(y).dimension for y in modules] for x in modules]
    assert all(hom[i][i] == 1 for i in range(expected))
    candidates = (itertools.combinations(range(expected), len(vertices))
                  if chosen is None else [tuple(dims.index(d) for d in chosen)])
    rows = []
    for ids in candidates:
        if any(ext[i][j] for i in ids for j in ids):
            assert chosen is None, "Chosen control is not rigid"
            continue
        torsion = [j for j in range(expected) if all(ext[i][j] == 0 for i in ids)]
        free = [j for j in range(expected) if all(hom[i][j] == 0 for i in ids)]
        assert not set(torsion) & set(free)
        ht = [[hom[i][j] for j in torsion] for i in torsion]
        hf = [[hom[i][j] for j in free] for i in free]
        cross = [[ext[i][j] for j in free] for i in torsion]
        heart = [ht[k] + cross[k] for k in range(len(torsion))]
        heart += [[0] * len(torsion) + row for row in hf]
        chi = magnitude(heart)
        ct, cf = magnitude(ht), magnitude(hf)
        rows.append(dict(tilt=list(ids), torsion=torsion, torsion_free=free,
            omitted=[j for j in range(expected) if j not in torsion + free],
            magnitude=str(chi), chi_t=str(ct), chi_f=str(cf),
            cross_correction=str(ct + cf - chi), heart_hom_matrix=heart))
    return dict(vertices=vertices, arrows=arrows, field="GF(5)",
        ar_knitting_exhausted=result.complete, expected_indec_count=expected,
        dimensions=dims, hom=hom, ext1=ext,
        hereditary_magnitude=str(magnitude(hom)), rows=rows)


def main():
    d4 = compute(["0", "1", "2", "3"],
        [("0", str(i), "a" + str(i)) for i in (1, 2, 3)], 12)
    a3 = compute(["1", "2", "3"], [("1", "2", "a"), ("2", "3", "b")], 6,
        chosen=[[1, 1, 1], [0, 0, 1], [1, 0, 0]])
    assert len(d4["rows"]) == 20
    assert d4["hereditary_magnitude"] == "5"
    assert sum(x["magnitude"] == "5" for x in d4["rows"]) == 17
    assert sum(x["magnitude"] == "4" for x in d4["rows"]) == 3
    witness_dims = {(0, 1, 0, 0), (1, 1, 0, 0), (1, 1, 0, 1), (1, 1, 1, 0)}
    witness = next(x for x in d4["rows"] if
        {tuple(d4["dimensions"][i]) for i in x["tilt"]} == witness_dims)
    assert (witness["chi_t"], witness["chi_f"], witness["cross_correction"], witness["magnitude"]) == ("2", "1", "-1", "4")
    assert len(witness["omitted"]) == 1
    assert a3["hereditary_magnitude"] == a3["rows"][0]["magnitude"] == "3"
    assert len(a3["rows"][0]["omitted"]) == 1
    output = dict(python=platform.python_version(), qpa=importlib.metadata.version("qpa-rust"),
        sympy=sp.__version__, d4=d4, a3_control=a3)
    dest = ROOT / "data/magnitude-module-categories/tilting_magnitude_probe.json"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(dict(d4_tilts=20, d4_distribution={"4": 3, "5": 17},
        cross_witness=-1, a3_control=[3, 3], output=str(dest))))


if __name__ == "__main__":
    main()
