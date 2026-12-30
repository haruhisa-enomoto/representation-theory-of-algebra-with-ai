"""Verify recurring sources in four pointed 43-dimensional GF(5) contexts."""
from __future__ import annotations

import argparse
from datetime import datetime
from importlib.metadata import version
import json
from pathlib import Path
import platform

import qpa


VERTICES = [f"{s}{i}" for s in ("e", "f") for i in range(3)]
CASES = {
    "regular0": [10, 10, 5, 2, 0, 2],
    "regular1": [6, 6, 3, 0, 0, 0],
    "projective": [6, 6, 3, 0, 0, 0],
    "injective": [3, 1, 1, 3, 0, 3],
}


def algebra(case: str):
    assert case in CASES
    arrows = [("e1", "e2", "b"), ("e2", "e0", "c"),
              ("f1", "f2", "B"), ("f2", "f0", "C")]
    arrows += [("e0", "e1", f"a{i}") for i in range(2)]
    arrows += [("f0", "f1", f"A{i}") for i in range(2)]
    arrows += [(f"e{i}", f"f{i}", f"g{i}") for i in range(3)]
    r = 2 if case == "injective" else 1
    arrows += [("f0", "e2", "x")]
    arrows += [("f2", "e0", f"z{i}") for i in range(r)]
    if case.startswith("regular"):
        arrows.append(("f2", "e1", "w"))
    P = qpa.PathAlgebra(qpa.Field.prime(5), qpa.Quiver(VERTICES, arrows))
    b, c, bb, cc, x = [P.generator(t) for t in ("b", "c", "B", "C", "x")]
    a = [P.generator(f"a{i}") for i in range(2)]
    aa = [P.generator(f"A{i}") for i in range(2)]
    g = [P.generator(f"g{i}") for i in range(3)]
    z = [P.generator(f"z{i}") for i in range(r)]
    relations = [c*t for t in a] + [cc*t for t in aa]
    relations += [g[0]*aa[i]-a[i]*g[1] for i in range(2)]
    relations += [g[1]*bb-b*g[2], g[2]*cc-c*g[0],
                  g[0]*x-a[1]*b, x*g[2]-aa[1]*bb, bb*cc*x]
    for v in z:
        relations += [bb*v, g[2]*v, v*g[0]]
        relations += [v*t*b for t in a]
    if case.startswith("regular"):
        relations.append(z[0]*a[1] if case == "regular0" else z[0]*a[1]-z[0]*a[0])
        w = P.generator("w")
        relations += [bb*w, g[2]*w, w*g[1], w*b]
    elif case == "injective":
        relations += [z[0]*a[0]-z[1]*a[1], z[0]*a[1], z[1]*a[0]]
    return P.quotient(relations)


def matrices(f) -> list:
    return [[[str(value) for value in row] for row in matrix]
            for matrix in f.vertex_matrices]


def split_certificate(source, target) -> dict:
    """An invertible composite gives a section and retraction after normalization."""
    sections = source.hom_basis_to(target)
    retractions = target.hom_basis_to(source)
    assert sections is not None and retractions is not None
    for section in sections:
        for retraction in retractions:
            composite = section.compose(retraction)
            if composite.is_isomorphism:
                return {"source_vector": source.dimension_vector,
                        "target_vector": target.dimension_vector,
                        "section": matrices(section),
                        "retraction_before_normalization": matrices(retraction),
                        "invertible_composite": matrices(composite)}
    raise AssertionError("No split copy of the prescribed source was found")


def syzygies(module, steps: int):
    vectors = [module.dimension_vector]
    for _ in range(steps):
        assert not module.is_projective, "A required nonzero syzygy terminated early"
        module = module.first_syzygy()
        vectors.append(module.dimension_vector)
    return module, vectors


def verify() -> dict:
    cases = []
    for case, expected in CASES.items():
        A = algebra(case)
        assert int(A.dimension()) == 43
        Q = A.module_from_integer_matrices([1, 0, 1, 0, 0, 0], [("c", [[1]])])
        assert not Q.is_projective
        assert Q.hom_dimension_to(Q) == 1
        return_module, return_vectors = syzygies(Q, 2)
        returned = split_certificate(Q, return_module)
        injective = A.indecomposable_injectives()[0]
        attachment, attachment_vectors = syzygies(injective, 4)
        assert attachment.dimension_vector == expected
        attached = split_certificate(Q, attachment)
        ext_dimensions = Q.ext1_dimensions(A.indecomposable_projectives())
        assert sum(ext_dimensions) == 2
        cases.append({"case": case, "dimension": 43,
                      "cartan": [P.dimension_vector for P in A.indecomposable_projectives()],
                      "source": "upper inflation of e2B", "source_endomorphism_dimension": 1,
                      "return_degree": 2, "return_vectors": return_vectors,
                      "return_splitting": returned,
                      "injective_index": 0, "attachment_degree": 4,
                      "attachment_vectors": attachment_vectors,
                      "attachment_splitting": attached,
                      "ext1_to_projectives": ext_dimensions,
                      "regular_injective_dimensions": ["infinity", "infinity"]})
    return {"schema_version": 1, "field": "GF(5)", "vertices": VERTICES,
            "conventions": "Traversal-order paths; right modules; zero-based indices; row-action matrices",
            "cases": cases}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--verify", type=Path)
    args = parser.parse_args()
    record = verify()
    if args.verify:
        saved = json.loads(args.verify.read_text())
        for key, value in record.items():
            assert saved[key] == value, f"Saved certificate differs in {key}"
    record.update({"created_at": datetime.now().astimezone().isoformat(timespec="seconds"),
                   "agent": "/root", "engine": "qpa-rust", "engine_version": version("qpa-rust"),
                   "python_version": platform.python_version()})
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(record, indent=2) + "\n")
    for case in record["cases"]:
        print(json.dumps({"case": case["case"], "dimension": 43,
                          "return_splitting_checked": True,
                          "injective_splitting_checked": True,
                          "ext1_dimension": sum(case["ext1_to_projectives"])}))


if __name__ == "__main__":
    main()
