#!/usr/bin/env python3
"""Verify two finite-global-dimension terminal-overlap controls over GF(2)."""

from __future__ import annotations

import argparse
from datetime import datetime
import json
from pathlib import Path
import platform
import tomllib

import qpa

from lib.bounded_global_dimension_qpa import bounded_right_global_dimension


ROOT = Path(__file__).resolve().parents[2]
DEFAULT_OUTPUT = (
    ROOT
    / "data/cartan-determinant-counterexample/"
    "terminal-overlap-controls-gf2.json"
)


def _qpa_package_metadata() -> dict[str, str]:
    source_root = Path(qpa.__file__).resolve().parents[2]
    with (source_root / "pyproject.toml").open("rb") as stream:
        project = tomllib.load(stream)["project"]
    return {
        "package": str(project["name"]),
        "version": str(project["version"]),
        "api": "Python binding import qpa",
        "module": str(Path(qpa.__file__).resolve()),
    }


def _determinant(matrix: list[list[int]]) -> int:
    return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]


def _analyze(
    quotient,
    *,
    name: str,
    expected_dimension: int,
    expected_qpa_cartan: list[list[int]],
    expected_projective_dimensions_by_index: list[int],
    global_dimension_bound: int,
) -> dict[str, object]:
    algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
    dimension = int(quotient.dimension())
    qpa_cartan = algebra.cartan_matrix()
    bounded = bounded_right_global_dimension(
        quotient,
        bound=global_dimension_bound,
    ).to_dict()
    resolutions_by_index = sorted(
        bounded["finite_resolutions"],
        key=lambda row: row["simple_index"],
    )
    projective_dimensions_by_index = [
        row["projective_dimension"] for row in resolutions_by_index
    ]
    simple_dimension_vectors_by_index = [
        row["simple_dimension_vector"] for row in resolutions_by_index
    ]
    expected_simple_dimension_vectors = [
        [1 if index == simple else 0 for index in range(2)]
        for simple in range(2)
    ]
    if simple_dimension_vectors_by_index != expected_simple_dimension_vectors:
        raise RuntimeError(
            f"{name}: QPA simple indexing changed to "
            f"{simple_dimension_vectors_by_index}"
        )
    if [row["simple_index"] for row in resolutions_by_index] != list(
        range(2)
    ):
        raise RuntimeError(
            f"{name}: QPA simple indices are not consecutive"
        )
    repository_cartan = [list(row) for row in zip(*qpa_cartan, strict=True)]

    if dimension != expected_dimension:
        raise RuntimeError(
            f"{name}: dimension {dimension} != {expected_dimension}"
        )
    if qpa_cartan != expected_qpa_cartan:
        raise RuntimeError(
            f"{name}: QPA Cartan matrix {qpa_cartan} != "
            f"{expected_qpa_cartan}"
        )
    if bounded["status"] != "finite_within_bound":
        raise RuntimeError(f"{name}: bounded resolution did not terminate")
    if bounded["module_side"] != "right":
        raise RuntimeError(f"{name}: unexpected module convention")
    if (
        projective_dimensions_by_index
        != expected_projective_dimensions_by_index
    ):
        raise RuntimeError(
            f"{name}: indexed simple projective dimensions "
            f"{projective_dimensions_by_index} != "
            f"{expected_projective_dimensions_by_index}"
        )
    if bounded["global_dimension"] != max(
        expected_projective_dimensions_by_index
    ):
        raise RuntimeError(f"{name}: inconsistent global dimension")
    if _determinant(repository_cartan) != 1:
        raise RuntimeError(f"{name}: expected determinant one")

    return {
        "name": name,
        "dimension": dimension,
        "qpa_row_projective_cartan": qpa_cartan,
        "repository_row_simple_cartan": repository_cartan,
        "cartan_determinant": _determinant(repository_cartan),
        "simple_projective_dimensions_by_index": (
            projective_dimensions_by_index
        ),
        "bounded_right_global_dimension": bounded,
    }


def _two_cycle_control(field) -> dict[str, object]:
    quiver = qpa.Quiver(
        ["v0", "v1"],
        [("v0", "v1", "a"), ("v1", "v0", "b")],
    )
    parent = qpa.PathAlgebra(field, quiver)
    a = parent.generator("a")
    b = parent.generator("b")
    result = _analyze(
        parent.quotient([b * a]),
        name="two-cycle/(ba)",
        expected_dimension=5,
        expected_qpa_cartan=[[2, 1], [1, 1]],
        expected_projective_dimensions_by_index=[1, 2],
        global_dimension_bound=3,
    )
    result["presentation"] = {
        "arrows": ["a:0->1", "b:1->0"],
        "relations": ["ba"],
    }
    return result


def _kk2_control(field) -> dict[str, object]:
    quiver = qpa.Quiver(
        ["v0", "v1"],
        [
            ("v0", "v1", "c1"),
            ("v0", "v1", "c2"),
            ("v1", "v0", "b1"),
            ("v1", "v0", "b2"),
        ],
    )
    parent = qpa.PathAlgebra(field, quiver)
    c1 = parent.generator("c1")
    c2 = parent.generator("c2")
    b1 = parent.generator("b1")
    b2 = parent.generator("b2")
    relations = [
        b * c * trailing_b
        for b in (b1, b2)
        for c in (c1, c2)
        for trailing_b in (b1, b2)
    ]
    relations.extend(
        [
            c1 * b1,
            c2 * b2,
            b2 * c1,
            b1 * c2 + b1 * c1,
        ]
    )
    result = _analyze(
        parent.quotient(relations),
        name="KK_2 presentation",
        expected_dimension=12,
        expected_qpa_cartan=[[3, 4], [2, 3]],
        expected_projective_dimensions_by_index=[5, 4],
        global_dimension_bound=5,
    )
    result["presentation"] = {
        "arrows": ["c1,c2:0->1", "b1,b2:1->0"],
        "relations": [
            "all eight paths b_i c_j b_l",
            "c1 b1",
            "c2 b2",
            "b2 c1",
            "b1 c2+b1 c1",
        ],
    }
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    arguments = parser.parse_args()

    field = qpa.Field.prime(2)
    controls = [_two_cycle_control(field), _kk2_control(field)]
    output = {
        "generated_at": datetime.now().astimezone().isoformat(),
        "agent": "codex",
        "field": "GF(2)",
        "path_multiplication": "left-to-right",
        "module_side": "right",
        "deterministic": True,
        "controls": controls,
        "software": {
            "python": platform.python_version(),
            "qpa": _qpa_package_metadata(),
        },
    }
    arguments.output.parent.mkdir(parents=True, exist_ok=True)
    arguments.output.write_text(
        json.dumps(output, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
