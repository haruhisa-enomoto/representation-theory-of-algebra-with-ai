"""Check the nine-dimensional Tor packet and its prefix obstruction.

All algebra and module calculations use QPA. Left modules X and V are
encoded by their right duals, so Ext_R^n(U, D(V)) computes D Tor_n^R(U,V).
The accompanying mathematical note supplies the all-degree argument.
"""

import argparse
from datetime import datetime
from importlib.metadata import version
import json
from pathlib import Path
import platform

import qpa


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=12)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.through < 1:
        parser.error("--through must be positive")

    field = qpa.Field.rational()
    paths = qpa.PathAlgebra(
        field, qpa.Quiver.indexed(1, [(1, 1, "x"), (1, 1, "y")])
    )
    x, y = (paths.generator(name) for name in ("x", "y"))
    algebra = paths.quotient([
        x.pow(3), y.pow(3), x * y - (y * x).scale_left(field.element(2)),
    ])
    assert algebra.dimension() == "9"

    upper = [[0, 1, 0], [0, 0, 1], [0, 0, 0]]
    lower = [[0, 0, 0], [1, 0, 0], [0, 1, 0]]
    matrices = {
        "U": {"x": upper, "y": [[0, 0, 1], [0, 0, 0], [0, 0, 0]]},
        "Y": {"x": upper, "y": [[0, 1, 0], [0, 0, 2], [0, 0, 0]]},
        "D(V)": {"x": lower, "y": [[0, 0, 0], [0, 0, 0], [2, 0, 0]]},
        "D(X)": {"x": lower, "y": [[0, 0, 0], [6, 0, 0], [0, 3, 0]]},
    }
    modules = {
        name: algebra.module_from_integer_matrices([3], list(actions.items()))
        for name, actions in matrices.items()
    }
    rows = []
    u_syzygy, y_syzygy = modules["U"], modules["Y"]
    for degree in range(1, args.through + 1):
        values = [
            u_syzygy.ext1(modules["D(V)"]).dimension,
            u_syzygy.ext1(modules["D(X)"]).dimension,
            y_syzygy.ext1(modules["D(V)"]).dimension,
            y_syzygy.ext1(modules["D(X)"]).dimension,
        ]
        assert values == [2, 0, 0, 0], (degree, values)
        expected_dimension = 3 if degree % 2 else 6
        assert u_syzygy.dimension == y_syzygy.dimension == expected_dimension
        assert u_syzygy.top().dimension_vector == [1]
        assert y_syzygy.top().dimension_vector == [1]
        rows.append({
            "degree": degree,
            "tor_dimensions_UV_UX_YV_YX": values,
            "source_syzygy_dimensions_U_Y": [
                u_syzygy.dimension, y_syzygy.dimension,
            ],
        })
        if degree < args.through:
            u_syzygy = u_syzygy.first_syzygy()
            y_syzygy = y_syzygy.first_syzygy()

    tester_rows = []
    for index in [0, 4]:
        scale = 8**index
        w = algebra.module_from_integer_matrices([3], [
            ("x", [[0, scale, 0], [0, 0, scale], [0, 0, 0]]),
            ("y", [[0, 6, 0], [0, 0, 12], [0, 0, 0]]),
        ])
        dz = algebra.module_from_integer_matrices([3], [
            ("x", [[0, 0, 0], [2, 0, 0], [0, 2, 0]]),
            ("y", [[0, 0, 0], [2 * scale, 0, 0], [0, scale, 0]]),
        ])
        u_syzygy, y_syzygy, w_syzygy = modules["U"], modules["Y"], w
        for degree in range(1, 2 * index + 3):
            values = [
                w_syzygy.ext1(modules["D(V)"]).dimension,
                w_syzygy.ext1(modules["D(X)"]).dimension,
                u_syzygy.ext1(dz).dimension,
                y_syzygy.ext1(dz).dimension,
            ]
            hit = int(degree in {2 * index, 2 * index + 1})
            assert values == [0, hit, 0, hit], (index, degree, values)
            tester_rows.append({
                "index": index, "degree": degree,
                "tor_dimensions_WV_WX_UZ_YZ": values,
            })
            if degree < 2 * index + 2:
                u_syzygy = u_syzygy.first_syzygy()
                y_syzygy = y_syzygy.first_syzygy()
                w_syzygy = w_syzygy.first_syzygy()

    output = {
        "schema": 2,
        "date": datetime.now().astimezone().isoformat(),
        "agent": "/root",
        "backend": {
            "name": "qpa-rust", "version": version("qpa-rust"),
            "python": platform.python_version(),
        },
        "field": "Q",
        "algebra": {"dimension": 9, "relations": ["x^3", "y^3", "xy-2yx"]},
        "conventions": "QPA right modules with row actions; left modules encoded by right duals",
        "right_module_matrices": matrices,
        "through_degree": args.through,
        "rows": rows,
        "tester_indices": [0, 4],
        "tester_rows": tester_rows,
        "scope": "Exact finite Tor dimensions only; not an Extension counterexample or an all-degree computational certificate",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({"passed": True, "through_degree": args.through, "output": str(args.output)}))


if __name__ == "__main__":
    main()
