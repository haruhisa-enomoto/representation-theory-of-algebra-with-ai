"""Certify Enomoto's root-sum counterexample using exact QPA operations.

Run from the repository root with uv run python. All algebra products,
vector-space membership, module quotients, and Hom spaces use QPA.
The word check and certificate handling are ordinary Python.
"""

from __future__ import annotations

import argparse
import importlib.metadata
import json
import platform
from datetime import datetime
from pathlib import Path

import qpa


INPUT = {
    "vertices": ["1", "2", "3"],
    "arrows": [["1", "2", "a"], ["2", "1", "b"], ["2", "3", "c"], ["3", "2", "d"]],
    "relations": ["ab", "ba-cd", "dc"],
    "path_product": "left-to-right",
    "module_side": "right",
    "reduced_word": [2, 1, 2, 3, 2, 1],
    "target_indices": {"i": 2, "m": 4, "j": 6},
    "basis": ["e1", "e2", "e3", "a", "b", "c", "d", "ac", "t", "db"],
    "t": "ba=cd",
    "ideal_bases": [
        ["e1", "e2", "e3", "a", "b", "c", "d", "ac", "t", "db"],
        ["e1", "e3", "a", "b", "c", "d", "ac", "t", "db"],
        ["b", "c", "t", "e3", "d", "db", "ac"],
        ["ac", "e3", "d", "db", "c", "t"],
        ["ac", "c", "t"],
        ["ac"],
        [],
    ],
    "layer_dimensions": [[0, 1, 0], [1, 1, 0], [1, 0, 0], [1, 1, 1], [0, 1, 1], [0, 0, 1]],
    "layer_nonzero_arrows": [[], ["a"], [], ["b", "d"], ["d"], []],
    "coefficient_fields": ["Q", "F_2"],
}


def check_word() -> dict:
    permutation = [1, 2, 3, 4]
    permutations = [permutation.copy()]
    roots = []
    for letter in INPUT["reduced_word"]:
        left, right = permutation[letter - 1 : letter + 1]
        assert left < right, "Each adjacent swap must increase Coxeter length"
        roots.append([int(left <= vertex < right) for vertex in [1, 2, 3]])
        permutation[letter - 1], permutation[letter] = right, left
        permutations.append(permutation.copy())
    assert permutation == [4, 3, 2, 1]
    assert roots == INPUT["layer_dimensions"]
    return {"permutations": permutations, "root_sequence": roots, "length": 6}


def verify_field(field_name: str) -> dict:
    field = qpa.Field.rational() if field_name == "Q" else qpa.Field.prime(2)
    quiver = qpa.Quiver(INPUT["vertices"], [tuple(arrow) for arrow in INPUT["arrows"]])
    path_algebra = qpa.PathAlgebra(field, quiver)
    a, b, c, d = [path_algebra.generator(name) for name in "abcd"]
    algebra = path_algebra.quotient([a * b, b * a - c * d, d * c])
    assert algebra.dimension() == "10"
    a, b, c, d = [algebra.generator(name) for name in "abcd"]
    elements = {f"e{i}": algebra.generator(str(i)) for i in [1, 2, 3]}
    elements.update(a=a, b=b, c=c, d=d, ac=a * c, t=b * a, db=d * b)

    # Identify the right regular module with the sum of its projectives.
    projectives = algebra.indecomposable_projectives()
    regular = qpa.MatrixModule.direct_sum(projectives)
    generators = [
        inclusion.image(module.minimal_generating_set()[0])
        for module, inclusion in zip(projectives, regular.direct_sum_inclusions(), strict=True)
    ]
    unit = generators[0] + generators[1] + generators[2]
    assert regular.subrepresentation([unit]).dimension_vector == regular.dimension_vector

    def vectors(names: list[str]) -> list:
        return [unit.act_by_quotient_element(elements[name]) for name in names]

    def check_span(expected_names: list[str], actual: list) -> None:
        expected_vectors = vectors(expected_names)
        expected_space = regular.element_space(expected_vectors)
        actual_space = regular.element_space(actual)
        assert len(expected_space.basis()) == len(expected_names)
        assert all(expected_space.contains(vector) for vector in actual)
        assert all(actual_space.contains(vector) for vector in expected_vectors)

    check_span(INPUT["basis"], regular.basis_elements())
    full_basis = [elements[name] for name in INPUT["basis"]]

    # Verify I_i = A(1-e_i)A as subspaces, not merely as abstract modules.
    elementary_ideals = {}
    for vertex in [1, 2, 3]:
        names = [name for name in INPUT["basis"] if name != f"e{vertex}"]
        complement = algebra.one() - elements[f"e{vertex}"]
        products = [
            unit.act_by_quotient_element(left * complement * right)
            for left in full_basis
            for right in full_basis
        ]
        check_span(names, products)
        elementary_ideals[vertex] = names

    layers = []
    layer_output = []
    for step, vertex in enumerate(INPUT["reduced_word"], start=1):
        previous = INPUT["ideal_bases"][step - 1]
        current = INPUT["ideal_bases"][step]
        products = [
            unit.act_by_quotient_element(elements[left] * elements[right])
            for left in elementary_ideals[vertex]
            for right in previous
        ]
        check_span(current, products)
        # QPA constructs J_(step-1)/J_step inside A/J_step.
        inclusion = regular.subrepresentation_inclusion(vectors(current))
        quotient = inclusion.cokernel_projection()
        layer = quotient.range.subrepresentation(quotient.images(vectors(previous)))
        expected = algebra.module_from_integer_matrices(
            INPUT["layer_dimensions"][step - 1],
            [(arrow, [[1]]) for arrow in INPUT["layer_nonzero_arrows"][step - 1]],
        )
        assert layer.isomorphic_to(expected)
        assert len(layer.hom_basis_to(layer)) == 1
        layers.append(layer)
        layer_output.append({
            "dimension_vector": layer.dimension_vector,
            "endomorphism_dimension": 1,
            "matches_specified_arrow_actions": True,
        })

    # Sanity check the source's direction of Hom vanishing.
    for later in range(6):
        for earlier in range(later):
            assert len(layers[later].hom_basis_to(layers[earlier])) == 0

    first, middle, last = [layers[index - 1] for index in [2, 4, 6]]
    assert middle.dimension_vector == [
        x + y for x, y in zip(first.dimension_vector, last.dimension_vector, strict=True)
    ]
    maps = first.hom_basis_to(middle)
    assert len(maps) == 1 and not maps[0].is_zero
    assert not maps[0].is_injective
    assert maps[0].kernel().dimension_vector == [0, 1, 0]
    assert maps[0].image_module().dimension_vector == [1, 0, 0]
    # A one-dimensional Hom space consists of scalar multiples of this map.
    epimorphisms = middle.hom_basis_to(last)
    assert len(epimorphisms) == 1 and epimorphisms[0].is_surjective
    kernel = epimorphisms[0].kernel()
    reverse = algebra.module_from_integer_matrices([1, 1, 0], [("b", [[1]])])
    assert kernel.isomorphic_to(reverse) and not kernel.isomorphic_to(first)
    assert middle.isomorphic_to(projectives[2])
    return {
        "field": field_name,
        "algebra_dimension": 10,
        "ideal_dimensions": [len(names) for names in INPUT["ideal_bases"]],
        "ideal_products_verified_as_subspaces": True,
        "layers": layer_output,
        "later_to_earlier_hom_vanishing": True,
        "target": {
            "dimension_sum": True,
            "middle_is_P3": True,
            "hom_B2_B4_dimension": 1,
            "nonzero_map_kernel": [0, 1, 0],
            "nonzero_map_image": [1, 0, 0],
            "injection_exists": False,
            "hom_B4_B6_dimension": 1,
            "nonzero_B4_to_B6_is_surjective": True,
            "epimorphism_kernel_dimension": kernel.dimension_vector,
            "epimorphism_kernel_nonzero_arrow": "b",
            "epimorphism_kernel_is_B2": False,
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--output", type=Path)
    mode.add_argument("--verify", type=Path)
    args = parser.parse_args()
    previous = json.loads(args.verify.read_text()) if args.verify else None
    if previous:
        assert previous["input"] == INPUT, "Certificate input differs from this fixed witness"
    result = {
        "schema": "preprojective-a3-root-sum-counterexample-v1",
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "engine": {"name": "qpa-rust Python binding", "version": importlib.metadata.version("qpa-rust")},
        "python_version": platform.python_version(),
        "scope": "Exact verification over Q and F_2; the accompanying proof establishes every field",
        "input": INPUT,
        "word_check": check_word(),
        "field_checks": [verify_field(field) for field in INPUT["coefficient_fields"]],
    }
    if previous:
        for key in ["schema", "input", "word_check", "field_checks"]:
            assert previous[key] == result[key], f"Certificate mismatch: {key}"
        print(f"Verified {args.verify}: ideal chains and counterexample over Q and F_2")
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2) + "\n")
        print(f"Wrote {args.output}: no injection B2 -> B4 over Q or F_2")


if __name__ == "__main__":
    main()
