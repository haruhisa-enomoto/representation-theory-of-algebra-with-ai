"""Verify the first and delayed refinement obstructions with the QPA engine.

Run from the repository root with uv run python and --output to retain JSON.
The hand proof works over every field; this checks GF(2) and GF(3) only.
"""

from __future__ import annotations

import argparse
import json
from importlib.metadata import version
from pathlib import Path

import qpa


def verify(prime: int) -> dict:
    field = qpa.Field.prime(prime)
    quiver = qpa.Quiver(["1", "2"], [("1", "2", "a"), ("2", "1", "b")])
    algebra = qpa.QuotientAlgebra.truncated(field, quiver, 4)
    brick = algebra.module_from_integer_matrices(
        [1, 1], [("a", [[1]]), ("b", [[0]])]
    )
    extension = algebra.module_from_integer_matrices(
        [2, 2], [("a", [[1, 0], [0, 1]]), ("b", [[0, 1], [0, 0]])]
    )
    length_three = algebra.module_from_integer_matrices(
        [2, 1], [("a", [[1], [0]]), ("b", [[0, 1]])]
    )
    simple_one, simple_two = algebra.simple_modules()

    def scalars(matrices):
        return [[[field.element(x) for x in row] for row in mat] for mat in matrices]

    inclusion = brick.homomorphism_to(extension, scalars([[[0, 1]], [[0, 1]]]))
    projection = extension.homomorphism_to(brick, scalars([[[1], [0]], [[1], [0]]]))
    assert inclusion.kernel().is_zero
    assert projection.cokernel().is_zero
    assert inclusion.compose(projection).is_zero
    assert projection.kernel().isomorphic_to(brick)
    assert len(brick.hom_basis_to(brick)) == 1
    assert brick.ext1(brick).dimension == 1
    assert simple_two.ext1(simple_one).dimension == 1
    assert len(simple_two.hom_basis_to(simple_one)) == 0
    assert extension.radical_series() == [[1, 0], [0, 1], [1, 0], [0, 1]]

    def cuts(module):
        submodules = module.all_submodules().flattened
        result = []
        solid = []
        for inc in submodules:
            source = inc.source
            quotient = inc.cokernel()
            hom_dimension = len(source.hom_basis_to(quotient))
            result.append({
                "length": source.dimension,
                "dimension_vector": list(source.dimension_vector),
                "hom_to_quotient": hom_dimension,
            })
            if 0 < source.dimension < module.dimension and hom_dimension == 0:
                solid.append(inc)
        solid.sort(key=lambda inc: inc.source.dimension)
        compatible_pairs = []
        for left_index, left in enumerate(solid):
            for right in solid[left_index + 1:]:
                hom_dimension = len(left.source.hom_basis_to(right.cokernel()))
                compatible_pairs.append({
                    "lengths": [left.source.dimension, right.source.dimension],
                    "hom_to_later_quotient": hom_dimension,
                })
        return sorted(result, key=lambda item: item["length"]), compatible_pairs

    extension_cuts, extension_pairs = cuts(extension)
    three_cuts, three_pairs = cuts(length_three)
    assert [item["length"] for item in extension_cuts] == list(range(5))
    assert [item["length"] for item in three_cuts] == list(range(4))
    assert not any(item["dimension_vector"] == [0, 2] for item in extension_cuts)
    assert extension_pairs == [{"lengths": [1, 3], "hom_to_later_quotient": 0}]
    assert three_pairs == [{"lengths": [1, 2], "hom_to_later_quotient": 1}]
    return {
        "field": f"GF({prime})",
        "algebra_dimension": algebra.dimension(),
        "brick_end_dimension": 1,
        "self_extension_dimension": 1,
        "obstruction_target_dimension": 1,
        "extension_radical_series": extension.radical_series(),
        "extension_submodules": extension_cuts,
        "extension_solid_pairs": extension_pairs,
        "length_three_submodules": three_cuts,
        "length_three_solid_pairs": three_pairs,
        "has_required_S2_squared_submodule": False,
        "exact_self_extension_verified": True,
    }


def verify_delayed(prime: int, delay: int) -> dict:
    field = qpa.Field.prime(prime)
    quiver = qpa.Quiver(
        ["1", "2"],
        [("1", "1", "x"), ("2", "2", "y"), ("1", "2", "a"), ("2", "1", "b")],
    )
    path_algebra = qpa.PathAlgebra(field, quiver)
    x, y, a, b = [path_algebra.generator(name) for name in ("x", "y", "a", "b")]
    algebra = path_algebra.quotient([
        x.pow(delay + 1), y.pow(delay + 1),
        x * a - a * y, y * b - b * x,
        a * b - x.pow(delay), b * a - y.pow(delay),
    ])
    assert algebra.dimension() == str(4 * (delay + 1))
    simple_one, simple_two = algebra.simple_modules()
    assert simple_two.ext1(simple_one).dimension == 1
    cases = []
    for length in range(1, delay + 2):
        jordan = [[int(j == i + 1) for j in range(length)] for i in range(length)]
        power = [[int(j == i + delay) for j in range(length)] for i in range(length)]
        identity = [[int(i == j) for j in range(length)] for i in range(length)]
        module = algebra.module_from_integer_matrices(
            [length, length], [("x", jordan), ("y", jordan), ("a", identity), ("b", power)]
        )
        assert len(module.hom_basis_to(module)) == length
        if length == 1:
            assert module.ext1(module).dimension == 1
        try:
            cut = algebra.module_from_integer_matrices([0, length], [("y", jordan)])
        except qpa.RelationNotSatisfiedError:
            assert length == delay + 1
            cut_exists = False
        else:
            assert length <= delay
            assert len(cut.hom_basis_to(module)) == length
            cut_exists = True
        submodules = module.all_submodules().flattened
        expected_count = (length + 1) * (length + 2) // 2 - int(length == delay + 1)
        assert len(submodules) == expected_count
        solid_vectors = sorted(
            list(inc.source.dimension_vector)
            for inc in submodules if not inc.source.hom_basis_to(inc.cokernel())
        )
        expected_solid = (
            [[0, 0], [0, length], [length, length]] if cut_exists
            else [[0, 0], [0, delay], [1, length], [length, length]]
        )
        assert solid_vectors == expected_solid
        cases.append({
            "relative_length": length,
            "endomorphism_dimension": length,
            "prescribed_vertex_two_cut_satisfies_relations": cut_exists,
            "submodule_count": len(submodules),
            "solid_submodule_dimension_vectors": solid_vectors,
        })
    return {
        "field": f"GF({prime})",
        "delay": delay,
        "algebra_dimension": algebra.dimension(),
        "brick_self_extension_dimension": 1,
        "obstruction_target_dimension": 1,
        "cases": cases,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = {
        "engine": "qpa-rust Python binding",
        "version": version("qpa-rust"),
        "conventions": {
            "module_side": "right",
            "left_module_interpretation": "left modules over the opposite algebra",
            "paths": "traversal order",
            "base_algebra": "a:1->2, b:2->1; all paths of length four vanish",
            "delayed_algebra": "add loops x at 1, y at 2; x^(d+1)=y^(d+1)=0, xa=ay, yb=bx, ab=x^d, ba=y^d",
            "matrices": "row vectors act on the right",
        },
        "checks": [verify(prime) for prime in (2, 3)],
        "delayed_checks": [verify_delayed(prime, delay) for prime in (2, 3) for delay in (2, 3)],
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(f"Verified both fields; wrote {args.output}")


if __name__ == "__main__":
    main()
