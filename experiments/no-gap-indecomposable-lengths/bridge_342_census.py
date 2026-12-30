"""Generate or verify the split F_5 census for A(3,4,2).

All algebra/module operations use qpa.  Verification closes the supplied
catalog under irreducible predecessors and successors; it is not a new search.
"""

from __future__ import annotations

import argparse
from importlib.metadata import version
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import qpa

from lib.ar_knitting_qpa import isomorphism_class_index, knit_indecomposables


def algebra():
    field = qpa.Field.prime(5)
    quiver = qpa.Quiver(
        ["x", "y"], [("x", "x", "a"), ("y", "y", "c"), ("x", "y", "b")]
    )
    path = qpa.PathAlgebra(field, quiver)
    a, c, b = [path.generator(name) for name in ["a", "c", "b"]]
    return path.quotient([a**3, c**4, a*b-b*c, a*a*b])


def record(module, index):
    end = module.endomorphism_algebra()
    return {
        "id": index,
        "dimension": module.dimension_vector,
        "matrices": [
            [[int(value.representative) for value in row] for row in matrix]
            for matrix in module.arrow_matrices
        ],
        "end_dimension": end.dimension,
        "radical_dimension": len(end.radical_basis_matrices),
    }


def generate(path):
    result = knit_indecomposables(algebra())
    assert result.exhausted
    payload = {
        "field": "GF(5)",
        "engine": "qpa-rust",
        "engine_version": version("qpa-rust"),
        "complete": True,
        "modules": [record(module, i) for i, module in enumerate(result.modules)],
    }
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2) + "\n")
    print(f"Generated {len(result.modules)} modules: {path}")


def verify(path):
    payload = json.loads(path.read_text())
    assert payload["field"] == "GF(5)"
    A = algebra()
    assert A.dimension() == "9"
    modules = []
    for index, rec in enumerate(payload["modules"]):
        assert rec["id"] == index
        dimensions = rec["dimension"]
        endpoints = [(0, 0), (1, 1), (0, 1)]
        actions = [
            (name, matrix)
            for name, matrix, (source, target) in zip(
                ["a", "c", "b"], rec["matrices"], endpoints, strict=True
            )
            if dimensions[source] and dimensions[target]
        ]
        module = A.module_from_integer_matrices(dimensions, actions)
        end = module.endomorphism_algebra()
        assert end.dimension == rec["end_dimension"]
        assert len(end.radical_basis_matrices) == rec["radical_dimension"]
        assert end.dimension - len(end.radical_basis_matrices) == 1
        assert isomorphism_class_index(modules, module) is None
        modules.append(module)

    assert len(modules) == 48
    for family in [
        A.indecomposable_projectives(), A.indecomposable_injectives(), A.simple_modules()
    ]:
        for module in family:
            assert isomorphism_class_index(modules, module) is not None

    map_count = 0
    for index, module in enumerate(modules):
        for method, endpoint in [
            ("irreducible_morphisms_ending_in", "source"),
            ("irreducible_morphisms_starting_in", "range"),
        ]:
            try:
                maps = getattr(module, method)()
            except qpa.InvalidInputError as error:
                if "decompose a zero map source" not in str(error):
                    raise
                maps = []
            for morphism in maps:
                map_count += 1
                neighbor = getattr(morphism, endpoint)
                if neighbor.is_zero:
                    continue
                for summand in neighbor.decompose():
                    assert isomorphism_class_index(modules, summand) is not None
        print(f"Closed {index+1}/48", flush=True)
    lengths = sorted({sum(module.dimension_vector) for module in modules})
    print(json.dumps({
        "verified": True,
        "module_count": len(modules),
        "all_endomorphism_residues": "GF(5)",
        "lengths": lengths,
        "irreducible_maps_checked": map_count,
        "engine_version": version("qpa-rust"),
    }))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["generate", "verify"])
    parser.add_argument(
        "--certificate", type=Path,
        default=Path("data/no-gap-indecomposable-lengths/bridge-342-census-f5.json"),
    )
    args = parser.parse_args()
    (generate if args.mode == "generate" else verify)(args.certificate)


if __name__ == "__main__":
    main()
