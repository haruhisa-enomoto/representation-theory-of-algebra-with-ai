"""Fixed QPA certificate for the Fang--Fourier--Reineke E7 witness.

This program constructs seven prescribed right modules over GF(3), checks
the prescribed nonzero comparison maps and Hom obstruction, and compares
the resulting record with the local certificate. It performs no search.
The companion mathematical proof establishes the arbitrary-field statement.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.metadata
import json
from pathlib import Path

import qpa

DEFAULT_CERTIFICATE = Path(
    "data/homological-implications/ffr-extension-counterexample/certificate.json"
)
ARROWS = [
    ("0", "1", "a"), ("0", "2", "b"), ("2", "3", "c"),
    ("0", "4", "d"), ("4", "5", "e"), ("5", "6", "f"),
]
DIMS = {
    "U": [1, 1, 1, 1, 1, 1, 1],
    "A": [1, 1, 1, 1, 1, 0, 0],
    "B": [1, 1, 1, 1, 0, 0, 0],
    "Z": [1, 0, 1, 0, 1, 1, 1],
    "V": [2, 1, 2, 1, 1, 0, 0],
    "T1": [2, 1, 1, 0, 2, 2, 1],
    "T2": [2, 1, 1, 1, 2, 1, 0],
}
I = [[1, 0], [0, 1]]
MATRICES = {
    name: {arrow: [[1]] for s, t, arrow in ARROWS if dims[int(s)] and dims[int(t)]}
    for name, dims in DIMS.items() if name in ("U", "A", "B", "Z")
}
MATRICES.update({
    "V": {"a": [[0], [1]], "b": [[-1, 0], [0, 1]],
          "c": [[1], [1]], "d": [[1], [0]]},
    "T1": {"a": [[1], [0]], "b": [[0], [1]],
           "d": [[1, 1], [0, 1]], "e": I, "f": [[0], [1]]},
    "T2": {"a": [[1], [1]], "b": [[1], [0]],
           "c": [[-1]], "d": I, "e": [[0], [1]]},
})
MAPS = {
    f"U->{name}": {i: [[1]] for i, dim in enumerate(DIMS[name]) if dim}
    for name in ("A", "B", "Z")
}
MAPS.update({
    "A->V": {0: [[0, 1]], 1: [[1]], 2: [[0, 1]], 3: [[1]]},
    "B->V": {0: [[0, 1]], 1: [[1]], 2: [[0, 1]], 3: [[1]]},
    "Z->T1": {0: [[0, 1]], 2: [[1]], 4: [[0, 1]], 5: [[0, 1]], 6: [[1]]},
    "T1->T2": {0: [[0, 1], [0, 0]], 1: [[1]],
                4: [[0, 1], [0, 0]], 5: [[1], [0]]},
    "T2->V": {0: [[1, 0], [0, 0]], 2: [[-1, 0]],
               3: [[1]], 4: [[1], [0]]},
})


def check() -> dict:
    field = qpa.Field.prime(3)
    algebra = qpa.PathAlgebra(field, qpa.Quiver(list(map(str, range(7))), ARROWS))
    modules = {
        name: algebra.module_from_integer_matrices(dims, list(MATRICES[name].items()))
        for name, dims in DIMS.items()
    }
    assert len(algebra.canonical_basis()) == 17, "Unexpected algebra dimension"
    end_dims = {name: len(module.hom_basis_to(module) or [])
                for name, module in modules.items()}
    assert all(value == 1 for value in end_dims.values()), "A module is not a brick"

    map_results = {}
    for label, nonzero in MAPS.items():
        source, target = label.split("->")
        vertex_matrices = [
            nonzero.get(i, [[0] * max(DIMS[target][i], 1)
                            for _ in range(max(DIMS[source][i], 1))])
            for i in range(7)
        ]
        scalar_matrices = [[[field.element(value) for value in row] for row in matrix]
                           for matrix in vertex_matrices]
        morphism = modules[source].homomorphism_to(modules[target], scalar_matrices)
        nonzero_image = not morphism.image_module().is_zero
        hom_dim = len(modules[source].hom_basis_to(modules[target]) or [])
        assert nonzero_image and hom_dim > 0, f"Missing comparison map {label}"
        assert DIMS[source] != DIMS[target], f"Non-strict comparison {label}"
        map_results[label] = {"nonzero": nonzero_image, "hom_dimension": hom_dim}

    obstruction = {
        name: len(modules["Z"].hom_basis_to(modules[name]) or [])
        for name in ("U", "V", "A", "B", "Z")
    }
    assert obstruction == {"U": 0, "V": 0, "A": 0, "B": 0, "Z": 1}, obstruction
    x_dim = [sum(DIMS[name][i] for name in ("A", "B", "Z")) for i in range(7)]
    uv_dim = [DIMS["U"][i] + DIMS["V"][i] for i in range(7)]
    assert x_dim == uv_dim, "Dimension equality fails"
    return {
        "schema": "ffr-e7-extension-counterexample-v1",
        "backend": {"package": "qpa-rust", "version": importlib.metadata.version("qpa-rust")},
        "field": "GF(3)",
        "conventions": "right modules; row matrices; paths in traversal order; vertices 0,...,6",
        "quiver": {"vertices": list(map(str, range(7))), "arrows": ARROWS, "relations": []},
        "algebra_dimension": 17,
        "modules": {name: {"dimension_vector": DIMS[name], "nonzero_arrow_matrices": MATRICES[name]}
                    for name in DIMS},
        "comparison_maps": {label: {"nonzero_vertex_matrices": maps, **map_results[label]}
                            for label, maps in MAPS.items()},
        "endomorphism_dimensions": end_dims,
        "dimension_vector_X": x_dim,
        "dimension_vector_U_plus_V": uv_dim,
        "hom_from_Z": obstruction,
        "hom_Z_X": sum(obstruction[name] for name in ("A", "B", "Z")),
        "hom_Z_U_plus_V": obstruction["U"] + obstruction["V"],
        "status": "all fixed checks passed",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Generate the fixed local certificate")
    parser.add_argument("--certificate", type=Path, default=DEFAULT_CERTIFICATE)
    args = parser.parse_args()
    record = check()
    payload = json.dumps(record, sort_keys=True, indent=2) + "\n"
    if args.write:
        args.certificate.parent.mkdir(parents=True, exist_ok=True)
        args.certificate.write_text(payload)
    else:
        assert json.loads(args.certificate.read_text()) == json.loads(payload), "Certificate mismatch"
    print(json.dumps({"status": "passed", "field": "GF(3)",
                      "algebra_dimension": 17, "modules": 7, "comparison_maps": 8,
                      "hom_obstruction": "1 > 0 + 0", "backend": record["backend"],
                      "certificate": str(args.certificate),
                      "sha256": hashlib.sha256(payload.encode()).hexdigest()}, sort_keys=True))


if __name__ == "__main__":
    main()
