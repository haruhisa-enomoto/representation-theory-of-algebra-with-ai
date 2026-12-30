"""Check the cyclic Nakayama cokernel-lifting counterexample with QPA.

The all-field exclusion of every projective presentation is proved in the
linked note. This verifies the finite module data and separating functional.
"""

import argparse
from datetime import datetime, timezone
from importlib.metadata import version
import json
from pathlib import Path
import platform

import qpa

BASE = Path("data/brick-conjectures/rice-cokernel-counterexample")


def encode(module):
    return {"dimension_vector": module.dimension_vector,
            "arrow_matrices": [[[str(x) for x in row] for row in matrix]
                               for matrix in module.arrow_matrices]}


def check(field_name):
    field = qpa.Field.rational() if field_name == "Q" else qpa.Field.prime(int(field_name[1:]))
    path = qpa.PathAlgebra(field, qpa.Quiver(
        ["1", "2", "3"], [("1", "2", "a"), ("2", "3", "b"), ("3", "1", "c")]))
    a, b, c = [path.generator(name) for name in "abc"]
    algebra = path.quotient([a*b*c*a*b, b*c*a*b*c, c*a*b*c*a])
    assert int(algebra.dimension()) == 15
    projectives = algebra.indecomposable_projectives()
    simples = algebra.simple_modules()
    assert [p.dimension_vector for p in projectives] == [[2, 2, 1], [1, 2, 2], [2, 1, 2]]
    p1, s2 = projectives[0], simples[1]
    maps = s2.hom_basis_to(p1)
    assert len(maps) == 1
    inclusion = maps[0]
    assert inclusion.kernel().is_zero
    target = inclusion.cokernel()
    assert target.dimension_vector == [2, 1, 1]
    generator = qpa.MatrixModule.direct_sum([p1, s2])
    tau = generator.d_tr()
    assert tau.isomorphic_to(simples[2])
    assert len(generator.hom_basis_to(tau)) == 0
    assert all(len(p.hom_basis_to(generator)) > 0 for p in projectives)
    # Q=0 in the source's augmented presentation; M is sincere.
    g_vectors = {}
    expected_terms = {"P1": (0, None), "S2": (1, 2), "X": (0, 1)}
    for name, module in [("P1", p1), ("S2", s2), ("X", target)]:
        resolution = module.projective_resolution()
        terms = [resolution.object(0), resolution.object(1)]
        indices = expected_terms[name]
        for term, index in zip(terms, indices):
            assert term.is_zero if index is None else term.isomorphic_to(projectives[index])
        g_vectors[name] = [int(indices[0] == i) - int(indices[1] == i) for i in range(3)]
    functional = [0, 1, 1]
    pairing = lambda g: sum(a*b for a, b in zip(functional, g))
    assert pairing(g_vectors["P1"]) == pairing(g_vectors["S2"]) == 0
    assert pairing(g_vectors["X"]) == -1
    assert all(a >= 0 for a in functional)
    return {"field": field_name, "algebra_dimension": 15,
            "projectives": [encode(p) for p in projectives],
            "P1": encode(p1), "S2": encode(s2), "X": encode(target),
            "inclusion": [[[str(x) for x in row] for row in matrix]
                          for matrix in inclusion.vertex_matrices],
            "tau_M_dimension_vector": tau.dimension_vector,
            "hom_M_tau_M": 0, "omitted_projectives": [],
            "g_vectors": g_vectors, "functional": functional,
            "functional_on_X": -1}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--generate", action="store_true")
    args = parser.parse_args()
    rows = [check(name) for name in ["Q", "F2", "F5"]]
    metadata = {"date": datetime.now(timezone.utc).isoformat(), "agent": "/root",
                "engine": "qpa-rust", "engine_version": version("qpa-rust"),
                "python": platform.python_version(), "module_side": "right",
                "path_product": "traversal order", "status": "verified",
                "scope": "One fixed presentation over Q, F2 and F5"}
    certificate = BASE.with_suffix(".certificate.json")
    if args.generate:
        certificate.write_text(json.dumps({"metadata": metadata, "cases": rows}, indent=2) + "\n")
    else:
        assert json.loads(certificate.read_text())["cases"] == rows
    BASE.with_suffix(".verification.json").write_text(json.dumps(metadata, indent=2) + "\n")
    print("Verified the cokernel-lifting witness over Q, F2 and F5.")


if __name__ == "__main__":
    main()
