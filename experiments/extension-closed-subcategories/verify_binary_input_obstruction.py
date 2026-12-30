"""Verify the explicit three-factor obstruction to binary input checks.

The symbolic proof in the accompanying note works over every field. This
small verifier checks the saved integer matrices over Q and F2 using QPA.
It does not rerun the filtration or subcategory search.
"""

import argparse
from datetime import datetime
import importlib.metadata
import json
from pathlib import Path

import qpa


OUTPUT = Path("data/extension-closed-subcategories/binary-input-obstruction.json")


def certificate():
    return {
        "date": datetime.now().astimezone().isoformat(),
        "agent": "Codex /root",
        "engine": "qpa-rust",
        "version": importlib.metadata.version("qpa-rust"),
        "conventions": "right modules, row matrices, traversal-order paths",
        "algebra": {"vertices": ["1", "2"],
                    "arrows": [["1", "1", "a"], ["1", "2", "b"],
                               ["2", "1", "c"]],
                    "relations": ["a*a-b*c", "c*b"]},
        "modules": {
            "R": {"dim": [2, 0], "arrows": {"a": [[0, 1], [0, 0]]}},
            "S1": {"dim": [1, 0], "arrows": {"a": [[0]]}},
            "S2": {"dim": [0, 1], "arrows": {}},
            "X": {"dim": [3, 1], "arrows": {
                "a": [[0, 0, 0], [1, 0, 0], [0, 1, 0]],
                "b": [[0], [0], [1]], "c": [[1, 0, 0]]}},
            "E": {"dim": [4, 1], "arrows": {
                "a": [[0, 0, 0, 0], [0, 0, 0, 0],
                      [0, 1, 0, 0], [0, 0, 1, 0]],
                "b": [[0], [0], [0], [1]], "c": [[0, 1, 0, 0]]}},
            "W": {"dim": [2, 1], "arrows": {
                "a": [[0, 1], [0, 0]], "b": [[1], [0]],
                "c": [[0, 0]]}},
        },
        "maps": {
            "R_to_E": [[[1, 0, 1, 0], [0, 1, 0, 0]], [[0]]],
            "E_to_W": [[[0, -1], [0, 0], [0, 1], [1, 0]], [[1]]],
            "S2_to_W": [[[0, 0]], [[1]]],
            "W_to_R": [[[1, 0], [0, 1]], [[0]]],
        },
        "filtration_factors_bottom_to_top": ["R", "S2", "R"],
        "missing_summand": "S1",
        "obstruction": "B-filtered objects have even vertex-1 dimension",
    }


def verify(data, field):
    desc = data["algebra"]
    q = qpa.Quiver(desc["vertices"], [tuple(a) for a in desc["arrows"]])
    paths = qpa.PathAlgebra(field, q)
    a, b, c = [paths.generator(s) for s in ("a", "b", "c")]
    algebra = paths.quotient([a*a-b*c, c*b])
    assert int(algebra.dimension()) == 10
    modules = {
        name: algebra.module_from_integer_matrices(m["dim"], list(m["arrows"].items()))
        for name, m in data["modules"].items()
    }

    def arrow(name, source, target):
        matrices = [[[field.element(x) for x in row] for row in matrix]
                    for matrix in data["maps"][name]]
        return modules[source].homomorphism_to(modules[target], matrices)

    def exact(first_name, last_name, left, middle, right):
        first = arrow(first_name, left, middle)
        last = arrow(last_name, middle, right)
        assert first.is_injective and last.is_surjective
        assert first.compose(last).is_zero
        assert first.cokernel().isomorphism_to(modules[right]) is not None
        assert last.kernel().isomorphism_to(modules[left]) is not None

    exact("R_to_E", "E_to_W", "R", "E", "W")
    exact("S2_to_W", "W_to_R", "S2", "W", "R")
    split = qpa.MatrixModule.direct_sum([modules["S1"], modules["X"]])
    assert modules["E"].isomorphism_to(split) is not None
    assert modules["R"].is_indecomposable
    assert modules["X"].is_indecomposable
    assert modules["W"].is_indecomposable
    assert modules["R"].ext1(modules["R"]).dimension == 0
    assert modules["S2"].ext1(modules["S2"]).dimension == 0
    assert len(modules["R"].hom_basis_to(modules["S2"])) == 0
    assert len(modules["S2"].hom_basis_to(modules["R"])) == 0
    assert all(modules[s].dimension_vector[0] % 2 == 0 for s in ("R", "S2"))
    assert modules["S1"].dimension_vector[0] == 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--generate", action="store_true")
    args = parser.parse_args()
    if args.generate:
        OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT.write_text(json.dumps(certificate(), indent=2) + "\n")
    data = json.loads(OUTPUT.read_text())
    for name, field in [("Q", qpa.Field.rational()), ("F2", qpa.Field.prime(2))]:
        verify(data, field)
        print(f"{name}: explicit sequences, direct summand, rigidity and parity verified")


if __name__ == "__main__":
    main()
