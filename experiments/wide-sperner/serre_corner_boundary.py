"""Verify the asymmetric upper interval on the commutative square over Q.

Generate: uv run python experiments/wide-sperner/serre_corner_boundary.py
Verify:   uv run python experiments/wide-sperner/serre_corner_boundary.py --verify

QPA computes Hom spaces, inclusions and their cokernels. The proof note
classifies the eleven indecomposables and all six submodules of P over
every field; this verifier checks the resulting named witness over Q.
"""

from __future__ import annotations

import argparse
from datetime import datetime
from hashlib import sha256
from importlib.metadata import version
from itertools import combinations
import json
from pathlib import Path
import platform

import qpa

ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "data/wide-sperner/serre_corner_boundary.json"
NAMES = ["1", "2", "3", "4", "12", "13", "24", "34", "U", "D", "P"]
SUPPORTS = [[1], [2], [3], [4], [1, 2], [1, 3], [2, 4], [3, 4],
            [1, 2, 3], [2, 3, 4], [1, 2, 3, 4]]
ARROWS = [(1, 2, "a"), (1, 3, "b"), (2, 4, "c"), (3, 4, "d")]
SUBMODULES = ["0", "4", "24", "34", "D", "P"]


def modules():
    path = qpa.PathAlgebra(qpa.Field.rational(), qpa.Quiver.indexed(4, ARROWS))
    a, b, c, d = [path.generator(x) for x in "abcd"]
    algebra = path.quotient([a * c - b * d])
    answer = {}
    for name, support in zip(NAMES, SUPPORTS, strict=True):
        dims = [int(i in support) for i in range(1, 5)]
        matrices = [(x, [[1]]) for i, j, x in ARROWS if i in support and j in support]
        answer[name] = algebra.module_from_integer_matrices(dims, matrices)
    return answer


def categorical_tables():
    ms = modules()
    hom = [[len(ms[a].hom_basis_to(ms[b]) or []) for b in NAMES] for a in NAMES]
    assert all(hom[i][i] == 1 for i in range(len(NAMES))), "Non-scalar endomorphisms"
    supports = {name: set(s) for name, s in zip(NAMES, SUPPORTS, strict=True)}
    supports["0"] = set()
    edges = []
    for lower, upper in combinations(SUBMODULES, 2):
        if not supports[lower] < supports[upper]:
            continue
        if lower == "0":
            quotient = ms[upper]
        else:
            basis = ms[lower].hom_basis_to(ms[upper]) or []
            assert len(basis) == 1 and basis[0].is_injective, (lower, upper)
            quotient = basis[0].cokernel()
        labels = [name for name in NAMES if quotient.isomorphic_to(ms[name])]
        assert len(labels) <= 1
        if not labels:
            assert (lower, upper) == ("4", "D"), (lower, upper)
            expected = qpa.MatrixModule.direct_sum([ms["2"], ms["3"]])
            assert quotient.isomorphic_to(expected), "Unexpected non-brick quotient"
        edges.append([lower, upper, labels[0] if labels else None])
    return hom, edges


def semibricks(hom):
    answer = []
    for size in range(len(NAMES) + 1):
        for face in combinations(range(len(NAMES)), size):
            if all(hom[i][j] == hom[j][i] == 0 for i, j in combinations(face, 2)):
                answer.append([NAMES[i] for i in face])
    return answer


def filtration(face, edges):
    paths = {"0": []}
    for upper in SUBMODULES[1:]:
        for lower, target, label in edges:
            if target == upper and lower in paths and label in face:
                paths[upper] = paths[lower] + [[lower, upper, label]]
                break
    return paths.get("P")


def generate():
    hom, edges = categorical_tables()
    faces = semibricks(hom)
    upper = [{"semibrick": face, "filtration": witness}
             for face in faces if (witness := filtration(face, edges)) is not None]
    return {
        "schema": "wide-serre-corner-boundary-v1",
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "agent": "codex", "field": "Q", "qpa_version": version("qpa-rust"),
        "python_version": platform.python_version(),
        "vertices": 4, "arrows": [list(x) for x in ARROWS], "relations": ["a*c-b*d"],
        "module_order": NAMES, "module_supports": SUPPORTS,
        "hom_dimensions": hom, "submodule_order": SUBMODULES, "subquotients": edges,
        "semibricks": faces, "upper_interval": upper,
        "global_rank_sizes": [sum(len(s) == i for s in faces) for i in range(5)],
        "upper_rank_sizes": [sum(len(s["semibrick"]) == i for s in upper) for i in range(1, 5)],
    }


def verify(certificate):
    assert certificate["schema"] == "wide-serre-corner-boundary-v1"
    assert certificate["field"] == "Q"
    assert certificate["vertices"] == 4
    assert certificate["arrows"] == [list(a) for a in ARROWS]
    assert certificate["relations"] == ["a*c-b*d"]
    assert certificate["module_order"] == NAMES and certificate["module_supports"] == SUPPORTS
    assert certificate["submodule_order"] == SUBMODULES
    hom, edges = categorical_tables()
    assert certificate["hom_dimensions"] == hom, "Hom table differs from QPA"
    assert certificate["subquotients"] == edges, "Subquotient table differs from QPA"
    faces = semibricks(hom)
    assert certificate["semibricks"] == faces, "Incomplete semibrick list"
    expected = []
    for face in faces:
        path = filtration(face, edges)
        if path is not None:
            expected.append({"semibrick": face, "filtration": path})
    assert certificate["upper_interval"] == expected, "Incorrect P-filtration census"
    assert certificate["global_rank_sizes"] == [sum(len(s) == i for s in faces) for i in range(5)] == [1, 11, 22, 11, 1]
    assert certificate["upper_rank_sizes"] == [sum(len(x["semibrick"]) == i for x in expected) for i in range(1, 5)] == [1, 6, 5, 1]
    print("QPA over Q: 121 Hom dimensions and all named subquotients checked")
    print("46 semibricks; 13 wides containing P; relative ranks (1,6,5,1)")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", action="store_true")
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    certificate = json.loads(args.output.read_text()) if args.verify else generate()
    verify(certificate)
    if not args.verify:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(certificate, indent=2) + "\n")
    raw = args.output.read_bytes()
    print(f"{args.output.relative_to(ROOT)}: {len(raw)} bytes; sha256 {sha256(raw).hexdigest()}")


if __name__ == "__main__":
    main()
