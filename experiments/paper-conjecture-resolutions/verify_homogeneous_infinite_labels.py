"""QPA checks of the homogeneous-category infinite-label construction.

The infinitude and arbitrary-field construction are proved in the linked note.
This verifier exhausts P^1(F_p) for p=2,3,5, including every submodule of X_l.
"""

from datetime import datetime
from importlib.metadata import version
import json
from pathlib import Path

import qpa


def hom_dimension(source, target):
    return len(source.hom_basis_to(target) or [])


def verify_field(prime):
    quiver = qpa.Quiver(
        ["1", "2"], [("1", "2", "a"), ("2", "1", "b"), ("2", "1", "c")]
    )
    path_algebra = qpa.PathAlgebra(qpa.Field.prime(prime), quiver)
    a, b, c = [path_algebra.generator(name) for name in ("a", "b", "c")]
    algebra = path_algebra.quotient([b * a * b, b * a * c, c * a * b, c * a * c])
    assert algebra.dimension() == "11"
    assert algebra.loewy_length == 4
    simple_one, simple_two = algebra.simple_modules()
    brick = algebra.module_from_integer_matrices(
        [1, 1], [("a", [[1]]), ("b", [[0]]), ("c", [[0]])]
    )
    assert hom_dimension(brick, brick) == 1
    ext_dimension = brick.ext1(brick).dimension
    assert ext_dimension == 2
    parameters = [(str(lam), 1, lam) for lam in range(prime)] + [("infinity", 0, 1)]
    labels, rows = [], []
    for parameter, beta, gamma in parameters:
        label = algebra.module_from_integer_matrices(
            [1, 1], [("a", [[0]]), ("b", [[beta]]), ("c", [[gamma]])]
        )
        module = algebra.module_from_integer_matrices(
            [2, 2],
            [("a", [[1, 0], [0, 1]]),
             ("b", [[0, 0], [beta, 0]]), ("c", [[0, 0], [gamma, 0]])],
        )
        assert hom_dimension(label, label) == 1
        assert hom_dimension(module, module) == 2
        assert hom_dimension(simple_two, label) == 0
        assert hom_dimension(label, simple_one) == 0
        assert hom_dimension(simple_two, simple_one) == 0
        submodules = module.all_submodules().flattened
        assert len(submodules) == 5
        by_dimension = {tuple(inc.source.dimension_vector): inc for inc in submodules}
        expected_dimensions = [(0, 0), (0, 1), (1, 1), (1, 2), (2, 2)]
        assert sorted(by_dimension) == expected_dimensions
        for left, right in zip(expected_dimensions, expected_dimensions[1:]):
            assert by_dimension[right].lift_inclusion(by_dimension[left]) is not None
        b_copy = by_dimension[1, 1]
        assert b_copy.source.isomorphic_to(brick)
        assert b_copy.cokernel().isomorphic_to(brick)
        lower, upper = by_dimension[0, 1], by_dimension[1, 2]
        middle = upper.lift_inclusion(lower).cokernel()
        assert lower.source.isomorphic_to(simple_two)
        assert middle.isomorphic_to(label)
        assert upper.cokernel().isomorphic_to(simple_one)
        solids = []
        submodule_rows = []
        for dimension in expected_dimensions:
            inclusion = by_dimension[dimension]
            hom = hom_dimension(inclusion.source, inclusion.cokernel())
            submodule_rows.append({"dimension_vector": dimension, "hom_to_quotient": hom})
            if hom == 0:
                solids.append(dimension)
        assert solids == [(0, 0), (0, 1), (1, 2), (2, 2)]
        # The two omitted-cut quotients cannot be homogeneous: their dimension
        # vectors are primitive and their endomorphism spaces are not k.
        assert hom_dimension(upper.source, upper.source) == 2
        quotient = lower.cokernel()
        assert hom_dimension(quotient, quotient) == 2
        rows.append({"parameter": parameter, "beta": beta, "gamma": gamma,
                     "submodules": submodule_rows, "solid_dimensions": solids,
                     "brick_chain_types": [["B"], ["S2", f"C_{parameter}", "S1"]]})
        labels.append(label)
    hom_matrix = [[hom_dimension(x, y) for y in labels] for x in labels]
    assert hom_matrix == [[int(i == j) for j in range(len(labels))] for i in range(len(labels))]
    return {"prime": prime, "algebra_dimension": 11, "algebra_loewy_length": 4,
            "ext1_B_B": ext_dimension, "label_hom_matrix": hom_matrix, "modules": rows}


def main():
    rows = [verify_field(prime) for prime in (2, 3, 5)]
    output = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "agent": "Codex (GPT-6)", "engine": "qpa Python binding to Rust QPA port",
        "qpa_version": version("qpa-rust"),
        "module_side": "right", "matrix_action": "row vectors on the right",
        "path_products": "traversal order",
        "presentation": {"vertices": ["1", "2"],
                         "arrows": [["1", "2", "a"], ["2", "1", "b"], ["2", "1", "c"]],
                         "zero_relations": ["bab", "bac", "cab", "cac"]},
        "scope": "all P^1(F_p) parameters for p=2,3,5; complete submodule lattices of X",
        "parameter_count": sum(len(row["modules"]) for row in rows),
        "submodule_count": sum(len(m["submodules"]) for row in rows for m in row["modules"]),
        "fields": rows,
    }
    destination = Path("data/paper-conjecture-resolutions/homogeneous-infinite-labels.json")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({"output": str(destination), "qpa_version": output["qpa_version"],
                      "parameters": output["parameter_count"], "submodules": output["submodule_count"]}))


if __name__ == "__main__":
    main()
