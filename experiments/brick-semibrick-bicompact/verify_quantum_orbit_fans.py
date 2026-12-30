"""Fixed rational certificates for three quantum-exterior endomorphism fans.

Default: construct witnesses only for the listed rays, verify the whole fan,
and save the certificate. --verify: check saved matrices without choosing maps.
All algebra, module, radical and shifted-Hom calculations use QPA.
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
from fractions import Fraction
from importlib.metadata import version
from itertools import combinations, product
import json
from math import prod
from pathlib import Path
import random
import sys

from sympy import Matrix
import qpa

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from lib.two_term_complexes_qpa import two_term_shifted_hom_dimension as shifted_hom

OUTPUT = ROOT / "data/brick-semibrick-bicompact/quantum-orbit-fans.json"
CASES = {
    "1,3": (18, 24, [
        [-1,0,0],[-1,0,1],[-1,1,0],[-1,1,1],[0,-1,0],[0,-1,1],
        [0,0,-1],[0,0,1],[0,1,-1],[0,1,0],[1,-1,-1],[1,-1,0],
        [1,0,-1],[1,0,0],
    ]),
    "1,2": (18, 28, [
        [-1,-1,1],[-1,0,0],[-1,0,1],[-1,1,0],[-1,1,1],[0,-1,0],
        [0,-1,1],[0,0,-1],[0,0,1],[0,1,-1],[0,1,0],[1,-1,-1],
        [1,-1,0],[1,-1,1],[1,0,-1],[1,0,0],
    ]),
    "1,2,4": (28, 212, [
        [-2,1,1,1],[-1,-1,1,0],[-1,-1,1,1],[-1,-1,1,2],
        [-1,0,-1,1],[-1,0,0,0],[-1,0,0,1],[-1,0,1,0],[-1,0,1,1],
        [-1,1,-1,1],[-1,1,0,0],[-1,1,0,1],[-1,1,1,-1],[-1,1,1,0],
        [-1,1,1,1],[-1,2,-1,1],[0,-1,-1,1],[0,-1,0,0],[0,-1,0,1],
        [0,-1,1,-1],[0,-1,1,0],[0,-1,1,1],[0,0,-1,0],[0,0,-1,1],
        [0,0,0,-1],[0,0,0,1],[0,0,1,-1],[0,0,1,0],[0,1,-1,-1],
        [0,1,-1,0],[0,1,-1,1],[0,1,0,-1],[0,1,0,0],[0,1,1,-1],
        [1,-2,-1,1],[1,-1,-1,-1],[1,-1,-1,0],[1,-1,-1,1],
        [1,-1,0,-1],[1,-1,0,0],[1,-1,1,-2],[1,-1,1,-1],[1,-1,1,0],
        [1,0,-1,-1],[1,0,-1,0],[1,0,-1,1],[1,0,0,-1],[1,0,0,0],
        [1,1,-1,-1],[2,-1,-1,-1],
    ]),
}


def make_algebra(parameters):
    field = qpa.Field.rational()
    path = qpa.PathAlgebra(field, qpa.Quiver(["v"], [("v","v","x"),("v","v","y")]))
    x, y = path.generator("x"), path.generator("y")
    base = path.quotient([x*x, y*y, y*x + (x*y).scale_left(field.element(2))])
    modules = [base.indecomposable_projectives()[0]]
    modules += [base.module_from_integer_matrices(
        [2], [("x", [[0,-a],[0,0]]), ("y", [[0,1],[0,0]])]
    ) for a in parameters]
    result = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(modules)
    assert not result.relations_may_be_incomplete, "Incomplete endomorphism presentation"
    return result.quotient_algebra


def terms(algebra, projectives, g):
    def summed(sign):
        parts = [p for i,p in enumerate(projectives) for _ in range(max(sign*g[i],0))]
        return qpa.MatrixModule.direct_sum(parts) if parts else algebra.zero_module()
    return summed(-1), summed(1)


def witness_invariants(differential, g):
    assert shifted_hom(differential, differential) == 0, (g, "not presilting")
    module = differential.cokernel()
    if module.is_zero:
        assert sum(abs(v) for v in g) == 1 and min(g) == -1, "Not a negative stalk"
        return {"module_dimension_vector": module.dimension_vector, "negative_stalk": True}
    actual = [a-b for a,b in zip(module.top().dimension_vector, module.first_syzygy().top().dimension_vector)]
    assert actual == g, (g, actual, "not the minimal module presentation")
    end = module.endomorphism_algebra()
    radical_dimension = len(end.radical_basis_matrices)
    assert end.dimension - radical_dimension == 1, (g, "endomorphism quotient not Q")
    return {"module_dimension_vector": module.dimension_vector,
            "endomorphism_dimension": end.dimension,
            "endomorphism_radical_dimension": radical_dimension}


def choose_witness(source, target, g, field, rng):
    basis = source.hom_basis_to(target)
    assert basis is not None
    for _ in range(32):
        differential = source.zero_map_to(target)
        for h in basis:
            differential = differential + h.scale(field.element(rng.randrange(1,32)))
        if shifted_hom(differential, differential) == 0:
            # The ray list is fixed; indecomposability is verified below.
            return differential
    raise RuntimeError(f"No rigid witness found for the prescribed ray {g}")


def verify_case(key, saved=None):
    dimension, expected_cones, rays = CASES[key]
    algebra = make_algebra([int(a) for a in key.split(",")])
    computed_dimension = int(algebra.dimension())
    assert computed_dimension == dimension, (key, computed_dimension, dimension)
    projectives = algebra.indecomposable_projectives()
    rank = len(projectives)
    rng = random.Random(20261111)
    complexes, witnesses = [], []
    if saved is not None:
        assert saved["rays"] == rays
        assert len(saved["witnesses"]) == len(rays)
    for index,g in enumerate(rays):
        source, target = terms(algebra, projectives, g)
        if saved is None:
            differential = choose_witness(source, target, g, algebra.field, rng)
        else:
            matrices = [[[Fraction(x) for x in row] for row in matrix]
                        for matrix in saved["witnesses"][index]["differential_vertex_matrices"]]
            differential = source.homomorphism_to(target, matrices)
        invariants = witness_invariants(differential, g)
        invariants["differential_vertex_matrices"] = [
            [[str(c) for c in row] for row in matrix] for matrix in differential.vertex_matrices]
        if saved is not None:
            assert invariants == saved["witnesses"][index]
        witnesses.append(invariants)
        complexes.append(differential)
    edges = set()
    for i,j in combinations(range(len(rays)),2):
        if any(a*b < 0 for a,b in zip(rays[i],rays[j])):
            continue
        if shifted_hom(complexes[i],complexes[j]) == 0 and shifted_hom(complexes[j],complexes[i]) == 0:
            edges.add((i,j))
    cones = [c for c in combinations(range(len(rays)),rank)
             if all(e in edges for e in combinations(c,2))]
    assert len(cones) == expected_cones, (key, len(cones))
    volumes = {signs: Fraction(0) for signs in product([-1,1], repeat=rank)}
    for cone in cones:
        determinant = Matrix.hstack(*(Matrix(rays[i]) for i in cone)).det()
        assert abs(determinant) == 1, (key, cone, determinant)
        signs = tuple(next(1 if rays[i][j]>0 else -1 for i in cone if rays[i][j]) for j in range(rank))
        volumes[signs] += Fraction(1, prod(sum(abs(v) for v in rays[i]) for i in cone))
    assert all(v == 1 for v in volumes.values()), (key, volumes)
    result = {"parameters": [int(a) for a in key.split(",")], "algebra_dimension": dimension,
              "rays": rays, "witnesses": witnesses, "cones": [list(c) for c in cones],
              "orthant_volumes": {str(k): str(v) for k,v in volumes.items()}}
    if saved is not None:
        assert result == saved, "Certificate metadata differs from recomputation"
    print(f"{key}: dimension {dimension}, {len(rays)} rays, {len(cones)} cones; every orthant volume is 1", flush=True)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", type=Path, help="Check existing differential matrices")
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    if args.verify:
        saved = json.loads(args.verify.read_text())
        assert set(saved["cases"]) == set(CASES)
        for key in CASES:
            verify_case(key, saved["cases"][key])
    else:
        results = {key: verify_case(key) for key in CASES}
        payload = {"date": datetime.now(timezone.utc).isoformat(),
                   "agent": "OpenAI Codex", "qpa_rust_version": version("qpa-rust"),
                   "field": "Q", "module_side": "right; traversal-order actions",
                   "seed": 20261111, "cases": results}
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(payload, indent=2) + "\n")
        print(args.output)


if __name__ == "__main__":
    main()
