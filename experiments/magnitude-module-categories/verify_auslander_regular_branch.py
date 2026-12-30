"""Verify the five-vertex thin counterexample with QPA over Q and GF(2)."""
from datetime import datetime
from importlib.metadata import version
import json
from pathlib import Path
import qpa
import sympy as sp

EXPECTED = [[1,0,1,1,0],[0,1,1,0,1],[0,0,1,1,1],
            [0,0,0,1,0],[0,0,0,0,1]]


def verify(field, label):
    parent = qpa.PathAlgebra(field, qpa.Quiver(
        ["a","b","c","d","e"],
        [("a","c","x"),("b","c","y"),("c","d","u"),("c","e","v")]))
    A = parent.quotient([parent.generator("x")*parent.generator("v"),
                         parent.generator("y")*parent.generator("u")])
    projectives = A.indecomposable_projectives()
    simples = A.simple_modules()
    dimensions = [list(p.dimension_vector) for p in projectives]
    assert dimensions == EXPECTED
    H = sp.Matrix([[len(x.hom_basis_to(y) or []) for y in projectives]
                   for x in projectives])
    assert H == sp.Matrix(EXPECTED).T
    assert sum(H.inv()) == 3 and max(H) == 1
    pds = [s.projective_dimension(3) for s in simples]
    assert pds == [2,2,1,0,0]
    projinj = [p.is_injective for p in projectives]
    assert projinj == [True,True,False,False,False]
    coresolutions = []
    for p in projectives:
        res = p.injective_resolution()
        # QPA's injective complex has M in degree 0, I^j in degree -j-1.
        terms = [res.object(-j-1) for j in range(4)]
        assert all(m.is_injective for m in terms)
        pd = [m.projective_dimension(3) for m in terms]
        assert all(pd[j] <= j for j in range(3)) and terms[3].is_zero
        coresolutions.append({"dimensions": [list(m.dimension_vector) for m in terms],
                              "projective_dimensions": pd})
    return {"field": label, "simple_projective_dimensions": pds,
            "hom_matrix": [[int(v) for v in row] for row in H.tolist()],
            "projective_injective_flags": projinj, "magnitude": 3,
            "injective_coresolutions": coresolutions}


if __name__ == "__main__":
    result = {"date": datetime.now().astimezone().isoformat(),
              "command": "uv run python experiments/magnitude-module-categories/verify_auslander_regular_branch.py",
              "engine": "qpa-rust", "version": version("qpa-rust"),
              "conventions": "Right modules; products in traversal order.",
              "arrows": [["a","c","x"],["b","c","y"],["c","d","u"],["c","e","v"]],
              "relations": [["x","v"],["y","u"]],
              "checks": [verify(qpa.Field.rational(), "Q"), verify(qpa.Field.prime(2), "GF(2)")]}
    path = Path("data/magnitude-module-categories/auslander-regular-branch-certificate.json")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(result, indent=2) + "\n")
    print("Verified over Q and GF(2): gldim=2, Auslander regular, p=2, chi=3, all projective Hom dimensions <=1.")
