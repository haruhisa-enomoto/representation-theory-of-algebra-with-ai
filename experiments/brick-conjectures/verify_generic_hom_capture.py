"""Check the finite Kronecker modules in the generic Hom-capture obstruction.

QPA performs the algebra, module, Hom, Ext and kernel calculations. The
infinite Weyl-division-ring module and the all-dimensional rank-one
classification have separate mathematical proofs in the linked note.
"""

from __future__ import annotations

import json
import platform
from datetime import datetime
from importlib.metadata import version
from pathlib import Path

import qpa


def main() -> None:
    field = qpa.Field.rational()
    quiver = qpa.Quiver.indexed(2, [(1, 2, name) for name in ("a", "b", "c")])
    # There are no paths of length two, so this truncation is the path algebra.
    algebra = qpa.QuotientAlgebra.truncated(field, quiver, 2)
    # Source: 1, p, t, tp. Target: 1, p, t, tp, p^2, tp^2, t^2, t^2p.
    # The arrows are the restrictions of 1, L_p and L_t, with pt-tp=1.
    matrices = {
        "a": [
            [1, 0, 0, 0, 0, 0, 0, 0],
            [0, 1, 0, 0, 0, 0, 0, 0],
            [0, 0, 1, 0, 0, 0, 0, 0],
            [0, 0, 0, 1, 0, 0, 0, 0],
        ],
        "b": [
            [0, 1, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 1, 0, 0, 0],
            [1, 0, 0, 1, 0, 0, 0, 0],
            [0, 1, 0, 0, 0, 1, 0, 0],
        ],
        "c": [
            [0, 0, 1, 0, 0, 0, 0, 0],
            [0, 0, 0, 1, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 1, 0],
            [0, 0, 0, 0, 0, 0, 0, 1],
        ],
    }
    module = algebra.module_from_integer_matrices([4, 8], list(matrices.items()))
    small = algebra.module_from_integer_matrices(
        [1, 3], [(name, [row]) for name, row in (
            ("a", [1, 0, 0]), ("b", [0, 1, 0]), ("c", [0, 0, 1])
        )],
    )
    inclusion_matrices = [
        [[1, 0, 0, 0]],
        [[int(i == j) for j in range(8)] for i in range(3)],
    ]
    inclusion = small.homomorphism_to(
        module,
        [[[field.element(entry) for entry in row] for row in matrix]
         for matrix in inclusion_matrices],
    )
    invariants = {
        "algebra_dimension": algebra.dimension(),
        "N0_dimension": small.dimension_vector,
        "N_dimension": module.dimension_vector,
        "inclusion_kernel": inclusion.kernel().dimension_vector,
        "inclusion_cokernel": inclusion.cokernel().dimension_vector,
        "End_N0": len(small.hom_basis_to(small)),
        "End_N": len(module.hom_basis_to(module)),
        "Ext1_N_N": module.ext1(module).dimension,
    }
    assert str(invariants["algebra_dimension"]) == "5", invariants
    assert invariants["inclusion_kernel"] == [0, 0], invariants
    assert invariants["inclusion_cokernel"] == [3, 5], invariants
    assert invariants["End_N0"] == invariants["End_N"] == 1, invariants
    assert invariants["Ext1_N_N"] == 17, invariants
    record = {
        "date": datetime.now().astimezone().isoformat(),
        "agent": "/root",
        "status": "complete",
        "scope": "Two explicit modules and one inclusion over the three-arrow Kronecker algebra",
        "backend": "QPA Rust port through Python binding",
        "qpa_rust_version": version("qpa-rust"),
        "python_version": platform.python_version(),
        "field": "Q",
        "conventions": "Right modules, row actions, arrows 1 to 2, traversal-order path products",
        "N_matrices": matrices,
        "inclusion_matrices": inclusion_matrices,
        "invariants": invariants,
    }
    destination = Path("data/brick-conjectures/generic-hom-capture.json")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps(invariants, sort_keys=True), flush=True)
    print(destination, flush=True)


if __name__ == "__main__":
    main()
