"""Certificate and targeted verifier for failure of labelled d-determination.

Over GF(5), compare the diamond algebras with ab=0 and cd=0. Verification
reconstructs the saved modules, checks AR closure, recomputes QPA Hom/DTr
and projective presentations, and checks the saved fans exactly.
"""

import argparse
from datetime import datetime
from importlib.metadata import version
from itertools import combinations
import json
from pathlib import Path
import platform
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import qpa
from lib.ar_knitting_qpa import _knitting_neighbors, isomorphism_class_index
from lib.finite_type_g_fan_qpa import finite_type_g_fan
from lib.g_fan_geometry import canonical, check_geometry, normalize

ARROWS = [("1", "2", "a"), ("2", "4", "b"), ("1", "3", "c"), ("3", "4", "d")]


def algebra(relation):
    p = qpa.PathAlgebra(qpa.Field.prime(5), qpa.Quiver(["1", "2", "3", "4"], ARROWS))
    return p.quotient([p.generator(relation[0]) * p.generator(relation[1])])


def encode(module):
    dims = module.dimension_vector
    matrices = []
    for (i, j, a), matrix in zip(ARROWS, module.arrow_matrices):
        if dims[int(i)-1] and dims[int(j)-1]:
            matrices.append((a, [[x.representative for x in row] for row in matrix]))
    return {"dimension_vector": dims, "arrow_matrices": matrices}


def generate():
    cases = []
    for relation in ("ab", "cd"):
        a = algebra(relation)
        result = finite_type_g_fan(a)
        cases.append({
            "relation": relation, "algebra_dimension": int(a.dimension()),
            "modules": [encode(m) for m in result.modules],
            "tau_hom_dimensions": result.tau_hom_dimensions,
            "rigid_module_indices": result.rigid_module_indices,
            "module_g_vectors": result.module_g_vectors,
            "rays": result.fan[0], "maximal_cones": result.fan[1],
            "mutation_coefficients": check_geometry(result.fan),
        })
    return {
        "date": datetime.now().astimezone().isoformat(),
        "python": platform.python_version(), "engine": "qpa-rust", "engine_version": version("qpa-rust"),
        "field": "GF(5)", "side": "right", "path_product": "left to right",
        "g_vector": "top(M) dimension vector minus top(Omega M) dimension vector",
        "quiver": ARROWS,
        "common_d": {"12": [1,1,1], "13": [1,1,1], "14": [1,1,0], "24": [1,1,1], "34": [1,1,1], "other_off_diagonal_pairs": [0,0,0]},
        "cases": cases,
    }


def verify(certificate):
    assert certificate["field"] == "GF(5)"
    assert certificate["quiver"] == [list(a) for a in ARROWS]
    assert [c["relation"] for c in certificate["cases"]] == ["ab", "cd"]
    fans = []
    for case in certificate["cases"]:
        a = algebra(case["relation"])
        assert int(a.dimension()) == case["algebra_dimension"] == 9
        modules = [a.module_from_integer_matrices(m["dimension_vector"], [(n, x) for n, x in m["arrow_matrices"]]) for m in case["modules"]]
        assert len(modules) == 14
        for i, m in enumerate(modules):
            assert m.is_indecomposable is True
            assert isomorphism_class_index(modules[:i], m) is None
        for m in [*a.simple_modules(), *a.indecomposable_projectives()]:
            assert isomorphism_class_index(modules, m) is not None
        for m in modules:
            for neighbor in _knitting_neighbors(m):
                assert isomorphism_class_index(modules, neighbor) is not None
        # The closed finite AR components, meeting every block, certify completeness.
        tau = [m.d_tr() for m in modules]
        hom = [[len(m.hom_basis_to(t) or []) for t in tau] for m in modules]
        assert hom == case["tau_hom_dimensions"]
        vectors = [[x-y for x,y in zip(m.top().dimension_vector, m.first_syzygy().top().dimension_vector)] for m in modules]
        assert vectors == case["module_g_vectors"]
        rigid = [i for i in range(14) if hom[i][i] == 0]
        assert rigid == case["rigid_module_indices"] and len(rigid) == 13
        rays = [tuple(vectors[i]) for i in rigid] + [tuple(-int(i==j) for j in range(4)) for i in range(4)]
        cones = []
        for cone in combinations(range(17), 4):
            valid = True
            for i,j in combinations(cone,2):
                if j < 13:
                    valid &= hom[rigid[i]][rigid[j]] == hom[rigid[j]][rigid[i]] == 0
                elif i < 13:
                    valid &= modules[rigid[i]].dimension_vector[j-13] == 0
            if valid:
                cones.append([rays[i] for i in cone])
        fan = normalize(rays, cones)
        assert fan == (tuple(map(tuple,case["rays"])), tuple(map(tuple,case["maximal_cones"])))
        assert len(fan[1]) == 56
        assert check_geometry(fan) == case["mutation_coefficients"]
        fans.append(fan)
    assert fans[0] != fans[1]
    assert canonical(fans[0]) == canonical(fans[1])
    assert (1,1,0,-1) in fans[0][0] and (1,1,0,-1) not in fans[1][0]
    return {"verified": True, "indecomposables_each": 14, "rays_each": 17, "maximal_cones_each": 56,
            "same_labelled_fan": False, "same_equivalence_class": True,
            "scope": "The two specified diamond algebras over GF(5); complete finite AR catalogs and g-fans"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("generate", "verify"))
    parser.add_argument("certificate", type=Path)
    args = parser.parse_args()
    if args.mode == "generate":
        certificate = generate()
        certificate["command"] = [sys.executable, *sys.argv]
        args.certificate.write_text(json.dumps(certificate, indent=2) + "\n")
    else:
        result = verify(json.loads(args.certificate.read_text()))
        result.update(date=datetime.now().astimezone().isoformat(), command=[sys.executable,*sys.argv], engine_version=version("qpa-rust"))
        args.certificate.with_name(args.certificate.stem + "-verification.json").write_text(json.dumps(result,indent=2)+"\n")
        print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
