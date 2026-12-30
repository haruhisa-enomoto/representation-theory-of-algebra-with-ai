"""Verify finite dual resolutions and recurring simple sources over GF(5)."""
from __future__ import annotations

import argparse
from datetime import datetime
from importlib.metadata import version
import json
from pathlib import Path
import platform

import qpa


VERTICES = [f"{s}{i}" for s in ("e", "f") for i in range(3)]


def algebra(m: int, coefficient: str):
    arrows = [("e1", "e2", "b"), ("e2", "e0", "c"),
              ("f1", "f2", "B"), ("f2", "f0", "C")]
    arrows += [("e0", "e1", f"a{i}") for i in range(m)]
    arrows += [("f0", "f1", f"A{i}") for i in range(m)]
    arrows += [(f"e{i}", f"f{i}", f"g{i}") for i in range(3)]
    arrows += [("f0", "e2", "x")]
    j = None if coefficient == "simple" else int(coefficient[1:])
    if j is not None:
        assert j in (0, 1)
        arrows.append(("f2", f"e{j}", "z"))
    P = qpa.PathAlgebra(qpa.Field.prime(5), qpa.Quiver(VERTICES, arrows))
    b, c, bb, cc, x = [P.generator(t) for t in ("b", "c", "B", "C", "x")]
    a = [P.generator(f"a{i}") for i in range(m)]
    aa = [P.generator(f"A{i}") for i in range(m)]
    g = [P.generator(f"g{i}") for i in range(3)]
    relations = [c*t for t in a] + [cc*t for t in aa]
    relations += [g[0]*aa[i]-a[i]*g[1] for i in range(m)]
    relations += [g[1]*bb-b*g[2], g[2]*cc-c*g[0],
                  g[0]*x-a[-1]*b, x*g[2]-aa[-1]*bb]
    if j is None:
        relations += [bb*cc*x, cc*x*c]
    else:
        z = P.generator("z")
        relations += [bb*z, g[2]*z, z*g[j]]
        if j == 0:
            relations += [z*a[-1]*b]
        point = z*a[0]*b if j == 0 else z*b
        relations += [cc*x-point]
    return P.quotient(relations)


def resolution(M, expected_pd: int) -> list[list[int]]:
    vectors = [M.dimension_vector]
    for _ in range(expected_pd):
        assert not M.is_projective, "An injective terminated too early"
        M = M.first_syzygy()
        vectors.append(M.dimension_vector)
    assert M.is_projective, "The claimed terminal syzygy is not projective"
    return vectors


def simple_source(T, injective_index: int, vertex: int, multiplicity: int) -> dict:
    S = T.simple_modules()[vertex]
    assert not S.is_projective
    M = S
    cycle = [M.dimension_vector]
    for _ in range(7):
        assert not M.is_projective
        M = M.first_syzygy()
        cycle.append(M.dimension_vector)
    assert M.isomorphic_to(S), "The actual seventh syzygy did not return"
    I = T.indecomposable_injectives()[injective_index]
    attachment = [I.dimension_vector]
    for _ in range(4):
        assert not I.is_projective
        I = I.first_syzygy()
        attachment.append(I.dimension_vector)
    target = qpa.MatrixModule.direct_sum([S]*multiplicity)
    assert target is not None and I.isomorphic_to(target)
    return {
        "simple_index": vertex,
        "injective_index": injective_index,
        "simple_return_degree": 7,
        "simple_return_vectors": cycle,
        "simple_return_isomorphism_checked": True,
        "injective_attachment_degree": 4,
        "injective_attachment_vectors": attachment,
        "multiplicity": multiplicity,
        "attachment_isomorphism_checked": True,
    }


def verify() -> dict:
    records = []
    for coefficient, dimension, right, opposite in [
        ("P1", 41, [5, 5, 6, 1, 1, 2], [2, 2, 1, 6, 6, 2]),
        ("P0", 43, [5, 5, 6, 1, 1, 2], [2, 2, 1, 6, 6, 6]),
    ]:
        A = algebra(2, coefficient)
        assert int(A.dimension()) == dimension
        record = {"m": 2, "coefficient": coefficient, "dimension": dimension,
                  "cartan": [P.dimension_vector for P in A.indecomposable_projectives()]}
        for name, T, expected in [("right", A, right), ("opposite", A.opposite(), opposite)]:
            injectives = T.indecomposable_injectives()
            assert len(injectives) == len(expected) == 6
            record[name] = {"injective_projective_dimensions": expected,
                            "syzygy_vectors": [resolution(I, pd) for I, pd in zip(injectives, expected)],
                            "regular_injective_dimension": max(expected)}
        records.append(record)
    for m, dimension in [(2, 39), (3, 48)]:
        A = algebra(m, "simple")
        assert int(A.dimension()) == dimension
        records.append({
            "m": m, "coefficient": "simple", "dimension": dimension,
            "cartan": [P.dimension_vector for P in A.indecomposable_projectives()],
            "right": simple_source(A, 1, 2, m-1),
            "opposite": simple_source(A.opposite(), 4, 5, m-1),
            "regular_injective_dimensions": ["infinity", "infinity"],
        })
    return {"schema_version": 1, "field": "GF(5)", "vertices": VERTICES,
            "conventions": "Traversal-order paths; right modules; zero-based list indices",
            "cases": records}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--verify", type=Path)
    args = parser.parse_args()
    record = verify()
    if args.verify:
        old = json.loads(args.verify.read_text())
        for key, value in record.items():
            assert old[key] == value, f"Saved record differs in {key}"
    record.update({"created_at": datetime.now().astimezone().isoformat(timespec="seconds"),
                   "agent": "/root", "engine": "qpa-rust", "engine_version": version("qpa-rust"),
                   "python_version": platform.python_version()})
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(record, indent=2) + "\n")
    for case in record["cases"]:
        print(json.dumps({"coefficient": case["coefficient"], "m": case["m"],
                          "dimension": case["dimension"], "verified": True}))


if __name__ == "__main__":
    main()
