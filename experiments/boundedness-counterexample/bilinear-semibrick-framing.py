"""Verify a fixed six-module input to the projective-framing obstruction."""

import importlib.metadata
import json
import platform
from datetime import datetime
from pathlib import Path

import qpa


def main():
    field = qpa.Field.prime(2)
    arrows = [("v0", "v1", f"a{i}") for i in range(3)]
    arrows += [("v1", "v2", f"b{i}") for i in range(3)]
    parent = qpa.PathAlgebra(field, qpa.Quiver(["v0", "v1", "v2"], arrows))
    a = [parent.generator(f"a{i}") for i in range(3)]
    b = [parent.generator(f"b{i}") for i in range(3)]
    relations = [a[0]*b[2] + a[1]*b[0], a[0]*b[2] + a[1]*b[2],
                 a[0]*b[1] + a[2]*b[0], a[0]*b[1] + a[2]*b[1]]
    algebra = parent.quotient(relations)
    points = [(1, 1), (2, 2), (3, 5), (5, 3), (4, 4), (7, 7)]
    modules = [algebra.module_from_integer_matrices(
        [1, 1, 1],
        [(f"a{i}", [[(x >> i) & 1]]) for i in range(3)]
        + [(f"b{i}", [[(y >> i) & 1]]) for i in range(3)])
        for x, y in points]
    hom = [[len(m.hom_basis_to(n) or []) for n in modules] for m in modules]
    ext1 = [[m.ext1(n).dimension for n in modules] for m in modules]
    syzygies = [m.first_syzygy() for m in modules]
    ext2 = [[s.ext1(n).dimension for n in modules] for s in syzygies]
    pd = [m.projective_dimension(3) for m in modules]
    simple_pd = [s.projective_dimension(3) for s in algebra.simple_modules()]
    dimension = int(algebra.dimension())
    assert dimension == 14
    assert len(simple_pd) == 3 and max(simple_pd) == 2
    assert pd == [2] * 6
    for i in range(6):
        for j in range(6):
            assert hom[i][j] == int(i == j)
            assert ext1[i][j] == int(i + j == 5)
            assert ext2[i][j] == 1 - int(i == j) + int(i + j == 5)
    result = {
        "status": "verified-computationally",
        "scope": "One algebra and six specified right modules over GF(2)",
        "date": datetime.now().astimezone().isoformat(),
        "agent": "/root",
        "command": "uv run python experiments/boundedness-counterexample/bilinear-semibrick-framing.py",
        "engine": "qpa-rust",
        "engine_version": importlib.metadata.version("qpa-rust"),
        "python_version": platform.python_version(),
        "field": "GF(2)",
        "conventions": "Right modules, row action, paths traversed left to right",
        "vertices": ["v0", "v1", "v2"],
        "arrows": arrows,
        "relations": ["a0*b2+a1*b0", "a0*b2+a1*b2", "a0*b1+a2*b0", "a0*b1+a2*b1"],
        "algebra_dimension": dimension,
        "module_dimension_vectors": [[1, 1, 1]] * 6,
        "module_arrow_bits": points,
        "module_encoding": "(x,y): a_i acts by bit i of x; b_i by bit i of y",
        "hom": hom,
        "ext1": ext1,
        "ext2": ext2,
        "projective_dimensions": pd,
        "simple_projective_dimensions": simple_pd,
        "all_degree_certificate": "All six modules have projective dimension two; diagonal Ext1 and Ext2 vanish",
        "boundedness_counterexample": False,
    }
    output = Path("data/boundedness-counterexample/bilinear-semibrick-framing.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"output": str(output), "dimension": dimension,
                      "module_pd": pd, "simple_pd": simple_pd,
                      "verified": True}))


if __name__ == "__main__":
    main()
