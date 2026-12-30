"""Verify two infinite-pd injective sources in a specified GF(5) algebra.

The algebra has dimension 42. Each fourth injective syzygy is six copies
of a simple whose projective Euler row is nonintegral. This is a verifier,
not a search or a conclusion from bounded resolution nontermination.
"""
from __future__ import annotations

import argparse
from datetime import datetime
from importlib.metadata import version
import json
from pathlib import Path
import platform

import qpa
from sympy import Matrix


VERTICES = [f"{s}{i}" for s in ("e", "f") for i in range(3)]


def algebra():
    field = qpa.Field.prime(5)
    arrows = [
        ("e0", "e1", "a0"), ("e0", "e1", "a1"),
        ("e1", "e2", "b"), ("e2", "e0", "c"),
        ("f0", "f1", "A0"), ("f0", "f1", "A1"),
        ("f1", "f2", "B"), ("f2", "f0", "C"),
    ]
    arrows += [(f"e{i}", f"f{i}", f"g{i}") for i in range(3)]
    arrows += [("f0", "e2", f"x{i}") for i in range(2)]
    path = qpa.PathAlgebra(field, qpa.Quiver(VERTICES, arrows))
    a = [path.generator(f"a{i}") for i in range(2)]
    aa = [path.generator(f"A{i}") for i in range(2)]
    x = [path.generator(f"x{i}") for i in range(2)]
    b, c, bb, cc = [path.generator(t) for t in ("b", "c", "B", "C")]
    g = [path.generator(f"g{i}") for i in range(3)]
    relations = [c*t for t in a] + [cc*t for t in aa]
    relations += [g[0]*aa[i]-a[i]*g[1] for i in range(2)]
    relations += [g[1]*bb-b*g[2], g[2]*cc-c*g[0]]
    for i in range(2):
        relations += [
            g[0]*x[i]-a[i]*b, x[i]*g[2]-aa[i]*bb,
            bb*cc*x[i], cc*x[i]*c,
        ]
    result = path.quotient(relations)
    assert int(result.dimension()) == 42
    return result


def witness(A, injective_index: int, simple_index: int) -> dict:
    cartan = Matrix([P.dimension_vector for P in A.indecomposable_projectives()])
    assert cartan.det() == 3
    source = A.simple_modules()[simple_index]
    source_vector = source.dimension_vector
    euler = Matrix([source_vector]) * cartan.inv()
    assert any(entry.q != 1 for entry in euler), "The source has no claimed Cartan obstruction"
    M = A.indecomposable_injectives()[injective_index]
    vectors = [M.dimension_vector]
    for _ in range(4):
        assert not M.is_projective, "The selected injective terminated before its source"
        M = M.first_syzygy()
        vectors.append(M.dimension_vector)
    expected = [6*t for t in source_vector]
    assert M.dimension_vector == expected, (injective_index, vectors)
    six_sources = qpa.MatrixModule.direct_sum([source]*6)
    assert six_sources is not None and M.isomorphic_to(six_sources)
    return {
        "injective_index": injective_index,
        "source_simple_index": simple_index,
        "syzygy_degree": 4,
        "multiplicity": 6,
        "syzygy_dimension_vectors": vectors,
        "source_dimension_vector": source_vector,
        "source_projective_euler_row": [str(t) for t in euler],
        "isomorphism_to_six_sources_checked": True,
        "cartan": [[int(t) for t in row] for row in cartan.tolist()],
        "cartan_determinant": 3,
    }


def verify() -> dict:
    A = algebra()
    right = witness(A, 1, 2)
    opposite = witness(A.opposite(), 3, 5)
    assert Matrix(opposite["cartan"]) == Matrix(right["cartan"]).T
    return {
        "schema_version": 1,
        "field": "GF(5)",
        "dimension": 42,
        "vertices": VERTICES,
        "conventions": "Traversal-order paths; right modules; zero-based vertex indices",
        "right_injective_witness": right,
        "opposite_injective_witness": opposite,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--verify", type=Path)
    args = parser.parse_args()
    record = verify()
    if args.verify:
        old = json.loads(args.verify.read_text())
        for key, value in record.items():
            assert old[key] == value, f"Saved witness differs in {key}"
    record.update({
        "created_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "agent": "/root",
        "engine": "qpa-rust",
        "engine_version": version("qpa-rust"),
        "python_version": platform.python_version(),
        "sympy_version": version("sympy"),
    })
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(record, indent=2) + "\n")
    for side in ("right_injective_witness", "opposite_injective_witness"):
        w = record[side]
        print(json.dumps({
            "side": side,
            "fourth_syzygy": w["syzygy_dimension_vectors"][-1],
            "source_euler_row": w["source_projective_euler_row"],
            "source_isomorphism_checked": True,
        }))


if __name__ == "__main__":
    main()
