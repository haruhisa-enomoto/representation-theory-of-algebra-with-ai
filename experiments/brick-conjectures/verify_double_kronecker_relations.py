"""Check the two canonical pairings and the brick-cycle witness with QPA."""

from __future__ import annotations

import argparse
import importlib.metadata
import json
from datetime import datetime
from pathlib import Path

import qpa


VERTICES = ["1", "2", "3"]
ARROWS = [("1", "2", "a"), ("1", "2", "b"), ("2", "3", "c"), ("2", "3", "d")]
MODULES = {
    "S": ([0, 1, 0], {}),
    "B": ([1, 1, 1], {"a": [[1]], "b": [[0]], "c": [[1]], "d": [[0]]}),
    "E": ([1, 2, 1], {"a": [[1, 0]], "b": [[0, 1]], "c": [[1], [0]], "d": [[0], [0]]}),
    "F": ([1, 2, 1], {"a": [[1, 0]], "b": [[0, 0]], "c": [[1], [0]], "d": [[0], [1]]}),
}
CYCLE = [("S", "E"), ("E", "B"), ("B", "F"), ("F", "S")]


def check_field(label: str, field: qpa.Field) -> dict:
    quiver = qpa.Quiver(VERTICES, ARROWS)
    path_algebra = qpa.PathAlgebra(field, quiver)
    a, b, c, d = [path_algebra.generator(name) for name in "abcd"]
    degenerate = path_algebra.quotient([a * d, b * c, b * d])
    assert degenerate.dimension() == "8"
    modules = {
        name: degenerate.module_from_integer_matrices(dim, list(matrices.items()))
        for name, (dim, matrices) in MODULES.items()
    }
    end_dimensions = {name: len(module.hom_basis_to(module)) for name, module in modules.items()}
    assert all(value == 1 for value in end_dimensions.values())
    cycle = []
    for source, target in CYCLE:
        basis = modules[source].hom_basis_to(modules[target])
        assert len(basis) == 1
        morphism = basis[0]
        assert not morphism.is_isomorphism
        cycle.append({
            "source": source,
            "target": target,
            "hom_dimension": len(basis),
            "kernel_dimension_vector": morphism.kernel().dimension_vector,
            "cokernel_dimension_vector": morphism.cokernel().dimension_vector,
        })
    assert cycle[0]["kernel_dimension_vector"] == [0, 0, 0]
    assert cycle[1]["cokernel_dimension_vector"] == [0, 0, 0]
    assert cycle[2]["kernel_dimension_vector"] == [0, 0, 0]
    assert cycle[3]["cokernel_dimension_vector"] == [0, 0, 0]

    nondegenerate = path_algebra.quotient([a * d, b * c, a * c - b * d])
    projective = nondegenerate.indecomposable_projectives()[0]
    injective = nondegenerate.indecomposable_injectives()[2]
    assert nondegenerate.dimension() == "8"
    assert projective.dimension_vector == injective.dimension_vector == [1, 2, 1]
    assert projective.isomorphic_to(injective)
    assert len(projective.hom_basis_to(projective)) == 1
    self_ext = projective.ext1(projective).dimension
    assert self_ext == 0

    square_zero = path_algebra.quotient([a * c, a * d, b * c, b * d])
    assert square_zero.dimension() == "7"
    return {
        "field": label,
        "rank_one": {"algebra_dimension": 8, "endomorphism_dimensions": end_dimensions, "cycle": cycle},
        "rank_two": {
            "algebra_dimension": 8,
            "projective_at_1_is_injective_at_3": True,
            "dimension_vector": projective.dimension_vector,
            "endomorphism_dimension": 1,
            "self_ext1_dimension": self_ext,
        },
        "square_zero_algebra_dimension": 7,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("data/brick-conjectures/double-kronecker-relations.json"))
    args = parser.parse_args()
    results = [check_field("Q", qpa.Field.rational()), check_field("GF(2)", qpa.Field.prime(2))]
    record = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "engine": "qpa-rust Python binding",
        "version": importlib.metadata.version("qpa-rust"),
        "conventions": "Right modules, row matrices, paths multiplied in traversal order; ac means first a then c.",
        "vertices": VERTICES,
        "arrows": ARROWS,
        "rank_one_relations": ["ad", "bc", "bd"],
        "rank_two_relations": ["ad", "bc", "ac-bd"],
        "modules_over_rank_one_quotient": MODULES,
        "results": results,
        "scope": "Canonical quotient dimensions, four explicit bricks and their cycle, and the projective-injective brick, over Q and GF(2). No exhaustive module census.",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(record, indent=2) + "\n")
    print(f"Verified both fields; wrote {args.output}")


if __name__ == "__main__":
    main()
