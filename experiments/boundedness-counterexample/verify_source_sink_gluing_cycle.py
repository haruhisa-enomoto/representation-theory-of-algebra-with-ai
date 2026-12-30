"""Verify the smallest source--sink gluing shift obstruction.

The bound quiver is

    L2 -a-> L1 -b-> f -c-> R1 -d-> R2,    bc=0.

The four indicated indecomposables model an old summand and the new boundary
summand on each side of a source--sink gluing.  Each two-object block is
presilting, but the glued four-object collection has a positive weighted Hom
cycle, so no independent cohomological shifts can make it presilting.
"""

from __future__ import annotations

import argparse
from collections import Counter
import json
from pathlib import Path
import tomllib

import qpa


VERTICES = ["L2", "L1", "f", "R1", "R2"]
ARROWS = [
    ("L2", "L1", "a"),
    ("L1", "f", "b"),
    ("f", "R1", "c"),
    ("R1", "R2", "d"),
]
OBJECTS = {
    "L_old": (0, 1, 0, 0, 0),
    "L_boundary": (0, 1, 1, 0, 0),
    "R_boundary": (0, 0, 1, 1, 0),
    "R_old": (0, 0, 0, 1, 0),
}


def ext_profile(source, target, degree_bound=4):
    profile = {0: len(source.hom_basis_to(target))}
    syzygy = source
    for degree in range(1, degree_bound + 1):
        profile[degree] = syzygy.ext1(target).dimension
        syzygy = syzygy.first_syzygy()
    return {degree: dimension for degree, dimension in profile.items() if dimension}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    parent = qpa.PathAlgebra(qpa.Field.prime(2), qpa.Quiver(VERTICES, ARROWS))
    algebra = parent.quotient([parent.generator("b") * parent.generator("c")])
    assert algebra.dimension() == "11"
    quiver_algebra = qpa.QuiverAlgebra.from_quotient_algebra(algebra)
    indecomposables = quiver_algebra.all_indec_modules_of_length_at_most(2)
    multiplicities = Counter(tuple(module.dimension_vector) for module in indecomposables)
    assert all(multiplicities[dimension] == 1 for dimension in OBJECTS.values())
    by_dimension = {
        tuple(module.dimension_vector): module for module in indecomposables
    }
    modules = {name: by_dimension[dimension] for name, dimension in OBJECTS.items()}
    projective_dimensions = {
        name: module.projective_dimension(8) for name, module in modules.items()
    }
    assert max(projective_dimensions.values()) <= 2

    profiles = {
        f"{source_name}->{target_name}": ext_profile(source, target)
        for source_name, source in modules.items()
        for target_name, target in modules.items()
    }
    maximum_degrees = {
        key: max(profile) for key, profile in profiles.items() if profile
    }
    expected_cycle = [
        ("L_old", "R_old", 2),
        ("R_old", "R_boundary", 0),
        ("R_boundary", "L_boundary", 0),
        ("L_boundary", "L_old", 0),
    ]
    assert all(
        maximum_degrees[f"{source}->{target}"] == weight
        for source, target, weight in expected_cycle
    )
    assert sum(weight for _, _, weight in expected_cycle) > 0
    assert all(
        not any(degree > 0 for degree in profiles[f"{source}->{target}"])
        for block in (("L_old", "L_boundary"), ("R_boundary", "R_old"))
        for source in block
        for target in block
    )

    qpa_root = Path(qpa.__file__).resolve().parents[2]
    with (qpa_root / "pyproject.toml").open("rb") as handle:
        qpa_version = tomllib.load(handle)["project"]["version"]
    result = {
        "backend": "qpa Python binding",
        "qpa_version": qpa_version,
        "field": "GF(2)",
        "module_side": "right",
        "path_product_convention": "left-to-right",
        "quiver": {"vertices": VERTICES, "arrows": ARROWS, "relation": "bc=0"},
        "rank": len(VERTICES),
        "objects": {
            name: {
                "dimension_vector": module.dimension_vector,
                "projective_dimension": projective_dimensions[name],
            }
            for name, module in modules.items()
        },
        "graded_hom_profiles": profiles,
        "positive_weight_cycle": expected_cycle,
        "cycle_weight": sum(weight for _, _, weight in expected_cycle),
        "shift_feasible": False,
        "reason": (
            "Presilting shifts require s(target)-s(source) >= weight on every "
            "graded-Hom edge; summing around the displayed cycle gives 0 >= 2."
        ),
    }
    encoded = json.dumps(result, indent=2, sort_keys=True) + "\n"
    print(encoded, end="")
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(encoded)


if __name__ == "__main__":
    main()
