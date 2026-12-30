"""Check opposite edge modules and regular extensions on radical-square-zero tails."""

import argparse
import importlib.metadata
import json
from pathlib import Path

import qpa


def tail(field, length):
    vertices = ["q", *(f"v{i}" for i in range(length + 1))]
    arrows = [("q", "v0", "b"), ("v0", "q", "a")]
    arrows.extend((f"v{i}", f"v{i + 1}", f"t{i}") for i in range(length))
    quiver = qpa.Quiver(vertices, arrows)
    paths = qpa.PathAlgebra(field, quiver)
    relations = [paths.element(quiver.path([left, right]))
                 for _, target, left in arrows for source, _, right in arrows
                 if target == source]
    algebra = paths.quotient(relations)
    profile = [1, 1] + [0] * length
    return (algebra, algebra.module_from_integer_matrices(profile, [("a", [[1]])]),
            algebra.module_from_integer_matrices(profile, [("b", [[1]])]))


def check_case(field, label, length):
    algebra, opposite, forward = tail(field, length)
    simples = algebra.simple_modules()
    projectives = algebra.indecomposable_projectives()
    dimension = int(algebra.dimension())
    assert dimension == 2 * length + 4
    assert forward.isomorphic_to(projectives[0])
    assert opposite.projective_dimension(length + 2) == length
    targets = [opposite, *projectives]
    syzygy = opposite
    scalar_syzygy = simples[0]
    rows = []
    for degree in range(2 * length + 3):
        if degree == 0:
            edge = [opposite.hom_dimension_to(target) for target in targets]
            scalar = simples[0].hom_dimension_to(simples[0])
        else:
            edge = syzygy.ext1_dimensions(targets)
            scalar = scalar_syzygy.ext1_dimensions([simples[0]])[0]
            syzygy = syzygy.first_syzygy()
            scalar_syzygy = scalar_syzygy.first_syzygy()
            if degree <= length:
                assert syzygy.isomorphic_to(simples[degree + 1])
        assert edge[0] == int(degree == 0)
        assert sum(edge[1:]) == int(degree in (0, length))
        assert scalar == int(degree % 2 == 0)
        rows.append({"degree": degree, "edge_self": edge[0],
                     "edge_to_projectives": edge[1:], "new_scalar_self": scalar})
    return {"field": label, "length": length, "dimension": dimension,
            "pd_edge": length, "through_degree": 2 * length + 2, "dimensions": rows}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--lengths", nargs="+", type=int, default=[1, 2, 3, 4, 5, 6])
    args = parser.parse_args()
    if any(length < 1 for length in args.lengths):
        parser.error("each tail must have positive length")
    fields = [("Q", qpa.Field.rational()), ("GF(2)", qpa.Field.prime(2)),
              ("GF(3)", qpa.Field.prime(3))]
    result = {"qpa_rust": importlib.metadata.version("qpa-rust"),
              "conventions": "Right modules with row action. Projectives are ordered q,0,1,...,length.",
              "cases": [check_case(field, label, length) for label, field in fields
                        for length in args.lengths]}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, sort_keys=True, separators=(",", ":")) + "\n")
    print(f"Checked {len(result['cases'])} field and length pairs.")


if __name__ == "__main__":
    main()
