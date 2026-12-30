"""Certify a one-brick quotient of a projective-injective-free algebra.

Generate: uv run python experiments/wide-sperner/one_brick_quotient.py
Verify:   uv run python experiments/wide-sperner/one_brick_quotient.py --verify

The complete twelve-module classification is proved separately in the note.
This program uses QPA over Q for the specified modules and their maps/actions.
"""
from __future__ import annotations

import argparse
from datetime import datetime
from importlib.metadata import version
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "data/wide-sperner/one_brick_quotient.json"
NAMES = ["S1", "S2", "S3", "S4", "R", "E", "P", "N", "J", "U", "V", "F"]


def modules():
    import qpa

    field = qpa.Field.rational()
    quiver = qpa.Quiver.indexed(4, [(1, 2, "b"), (2, 2, "a"),
                                    (3, 1, "c"), (3, 4, "d")])
    path = qpa.PathAlgebra(field, quiver)
    a, b, c = (path.generator(label) for label in ("a", "b", "c"))
    algebra = path.quotient([a * a, c * b])
    jordan = [[0, 1], [0, 0]]
    definitions = [
        ([1, 0, 0, 0], []),
        ([0, 1, 0, 0], [("a", [[0]])]),
        ([0, 0, 1, 0], []),
        ([0, 0, 0, 1], []),
        ([0, 2, 0, 0], [("a", jordan)]),
        ([1, 1, 0, 0], [("b", [[1]]), ("a", [[0]])]),
        ([1, 2, 0, 0], [("b", [[1, 0]]), ("a", jordan)]),
        ([1, 2, 0, 0], [("b", [[0, 1]]), ("a", jordan)]),
        ([2, 2, 0, 0], [("b", [[1, 0], [0, 1]]), ("a", jordan)]),
        ([1, 0, 1, 0], [("c", [[1]])]),
        ([0, 0, 1, 1], [("d", [[1]])]),
        ([1, 0, 1, 1], [("c", [[1]]), ("d", [[1]])]),
    ]
    return algebra, [algebra.module_from_integer_matrices(d, mats)
                     for d, mats in definitions]


def faces(vertices, hom):
    result = []

    def grow(face, remaining):
        result.append(face)
        for i, x in enumerate(remaining):
            grow(face + [x], [y for y in remaining[i + 1:]
                             if hom[x][y] == hom[y][x] == 0])

    grow([], list(vertices))
    return result


def qpa_facts():
    algebra, ms = modules()
    hom = [[len(x.hom_basis_to(y) or []) for y in ms] for x in ms]
    x = algebra.generator("b") * algebra.generator("a")
    active = [i for i, m in enumerate(ms)
              if any(not v.act_by_quotient_element(x).is_zero
                     for v in m.basis_elements())]

    def identify(m):
        matches = [i for i, q in enumerate(ms)
                   if q.dimension_vector == m.dimension_vector and q.isomorphic_to(m)]
        assert len(matches) == 1, "Standard module not uniquely identified"
        return matches[0]

    return {
        "algebra_dimension": int(algebra.dimension()),
        "module_dimensions": [m.dimension_vector for m in ms],
        "hom_dimensions": hom,
        "active_modules": active,
        "projectives": [identify(m) for m in algebra.indecomposable_projectives()],
        "injectives": [identify(m) for m in algebra.indecomposable_injectives()],
    }


def combinatorics(facts):
    hom = facts["hom_dimensions"]
    # The classification identifies the other three endomorphism algebras
    # as Q[t]/t^2. QPA also checks their diagonal dimensions below.
    assert [hom[i][i] for i in range(12)] == [1, 1, 1, 1, 2, 1, 1, 2, 2, 1, 1, 1]
    bricks = [i for i in range(12) if hom[i][i] == 1]
    assert facts["active_modules"] == [6, 8]
    assert facts["projectives"] == [6, 4, 11, 3]
    assert facts["injectives"] == [9, 8, 2, 10]
    assert not set(facts["projectives"]) & set(facts["injectives"])
    assert facts["algebra_dimension"] == 9
    all_faces = faces(bricks, hom)
    old_faces = [s for s in all_faces if 6 not in s]
    new_faces = [s for s in all_faces if 6 in s]
    side = faces([2, 3, 10], hom)
    assert {frozenset(s) for s in new_faces} == {frozenset([6] + s) for s in side}

    def counts(fs, n):
        return [sum(len(s) == i for s in fs) for i in range(n + 1)]

    result = {"bricks": bricks, "semibricks": all_faces,
              "old_semibricks": old_faces, "new_semibricks": new_faces,
              "side_semibricks": side, "ranks": counts(all_faces, 4),
              "quotient_ranks": counts(old_faces, 4), "side_ranks": counts(side, 2)}
    assert result["ranks"] == [1, 9, 18, 9, 1]
    assert result["quotient_ranks"] == [1, 8, 15, 8, 1]
    assert result["side_ranks"] == [1, 3, 1]
    return result


def verify(data):
    assert data["schema"] == "wide-one-brick-quotient-v1"
    assert data["field"] == "Q" and data["module_names"] == NAMES
    assert data["presentation"] == {
        "vertices": 4, "arrows": [[1, 2, "b"], [2, 2, "a"],
                                    [3, 1, "c"], [3, 4, "d"]],
        "relations": ["a*a", "c*b"], "quotient_ideal_generator": "b*a"}
    actual = qpa_facts()
    assert actual == data["qpa_facts"], "QPA facts differ from stored certificate"
    assert combinatorics(actual) == data["combinatorics"], "Finite face certificate differs"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", action="store_true")
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    if args.verify:
        data = json.loads(args.output.read_text())
        verify(data)
    else:
        facts = qpa_facts()
        data = {"schema": "wide-one-brick-quotient-v1",
                "date": datetime.now().astimezone().isoformat(), "agent": "codex",
                "field": "Q", "qpa_version": version("qpa-rust"),
                "conventions": "Right modules and row actions; paths in traversal order; zero-based stored module indices.",
                "presentation": {"vertices": 4,
                    "arrows": [[1, 2, "b"], [2, 2, "a"], [3, 1, "c"], [3, 4, "d"]],
                    "relations": ["a*a", "c*b"], "quotient_ideal_generator": "b*a"},
                "module_names": NAMES, "qpa_facts": facts,
                "combinatorics": combinatorics(facts)}
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(data, indent=2) + "\n")
    print("Verified 144 rational Hom dimensions, all projectives and injectives,")
    print("the b*a actions, and the complete semibrick partition of the twelve-module list.")
    print("Rank vectors:", data["combinatorics"]["ranks"],
          data["combinatorics"]["quotient_ranks"], data["combinatorics"]["side_ranks"])


if __name__ == "__main__":
    main()
