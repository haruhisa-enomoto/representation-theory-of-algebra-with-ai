"""Verify the two decisive GF(2) modules over T(FiniteGlobalDimKirkKuz(3))."""

from __future__ import annotations

import argparse
from importlib.metadata import version
import json
from pathlib import Path
import platform
import time

import qpa


def scalar_int(scalar) -> int:
    text = scalar.print_obj() if hasattr(scalar, "print_obj") else str(scalar)
    return int(text.split(" mod ")[0])


def inflate(module, base, extension):
    dimensions = list(module.dimension_vector)
    vertices = list(base.quiver.vertices)
    actions = []
    for index, (source, target, label) in enumerate(base.quiver.arrows):
        source_index = vertices.index(source)
        target_index = vertices.index(target)
        if dimensions[source_index] and dimensions[target_index]:
            actions.append(
                (
                    label,
                    [
                        [scalar_int(entry) for entry in row]
                        for row in module.arrow_matrices[index]
                    ],
                )
            )
    return extension.module_from_integer_matrices(dimensions, actions)


def self_ext_profile(module, depth: int) -> tuple[list[int], list[int]]:
    profile = []
    syzygy_dimensions = []
    syzygy = module
    for degree in range(1, depth + 1):
        if degree > 1:
            syzygy = syzygy.first_syzygy()
        syzygy_dimensions.append(syzygy.dimension)
        profile.append(syzygy.ext1(module).dimension)
    return profile, syzygy_dimensions


def undirected_connected(vertices, arrows) -> bool:
    adjacency = {vertex: set() for vertex in vertices}
    for source, target, _ in arrows:
        adjacency[source].add(target)
        adjacency[target].add(source)
    seen = set()
    pending = [vertices[0]]
    while pending:
        vertex = pending.pop()
        if vertex in seen:
            continue
        seen.add(vertex)
        pending.extend(adjacency[vertex] - seen)
    return len(seen) == len(vertices)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    started = time.perf_counter()
    field = qpa.Field.prime(2)
    base = qpa.finite_global_dim_kirk_kuz(field, 3)
    quotient = base.quotient_algebra
    candidate_specs = [
        ("base-degree-three-return", 1, 2, 460),
        ("nakayama-degree-two-return", 1, 3, 45),
    ]
    base_modules = [
        (label, source, target, seed, base.random_module(source, target, seed))
        for label, source, target, seed in candidate_specs
    ]

    trivial = base.trivial_extension()
    extension = trivial.quotient_algebra
    rows = []
    for label, source, target, seed, module in base_modules:
        base_profile, base_syzygies = self_ext_profile(module, 4)
        inflated = inflate(module, base, extension)
        profile, syzygies = self_ext_profile(inflated, 4)
        row = {
            "label": label,
            "random_module_spec": {
                "source_summands": source,
                "range_summands": target,
                "seed": seed,
            },
            "base_dimension_vector": list(module.dimension_vector),
            "base_dimension": module.dimension,
            "base_indecomposable": module.is_indecomposable,
            "base_projective": module.is_projective,
            "base_projective_dimension": str(module.projective_dimension(20)),
            "base_self_ext_1_through_4": base_profile,
            "base_syzygy_dimensions_0_through_3": base_syzygies,
            "nakayama_dimension_vector": list(module.nakayama().dimension_vector),
            "opposite_nakayama_dimension_vector": list(
                module.opposite_nakayama().dimension_vector
            ),
            "inflated_dimension_vector": list(inflated.dimension_vector),
            "inflated_dimension": inflated.dimension,
            "inflated_indecomposable": inflated.is_indecomposable,
            "inflated_projective": inflated.is_projective,
            "inflated_self_ext_1_through_4": profile,
            "inflated_syzygy_dimensions_0_through_3": syzygies,
        }
        rows.append(row)

    vertices = list(base.quiver.vertices)
    result = {
        "schema_version": 1,
        "engine": {
            "python_package": "qpa-rust",
            "version": version("qpa-rust"),
            "python": platform.python_version(),
        },
        "conventions": {
            "field": "GF(2)",
            "module_side": "right",
            "base": "FiniteGlobalDimKirkKuz(GF(2),3)",
            "module_constructor": "QPA RandomModule with explicit deterministic seed",
        },
        "base_algebra": {
            "dimension": int(quotient.dimension()),
            "global_dimension_bounded_20": str(quotient.global_dimension_bounded(20)),
            "vertices": vertices,
            "arrows": [list(arrow) for arrow in base.quiver.arrows],
            "connected": undirected_connected(vertices, list(base.quiver.arrows)),
        },
        "trivial_extension": {
            "dimension": int(extension.dimension()),
            "number_of_simples": len(list(extension.quiver.vertices)),
            "connected": undirected_connected(
                list(extension.quiver.vertices), list(extension.quiver.arrows)
            ),
            "selfinjective": all(
                projective.is_injective
                for projective in extension.indecomposable_projectives()
            ),
        },
        "modules": rows,
        "elapsed_seconds": round(time.perf_counter() - started, 3),
    }

    expected = {
        "base-degree-three-return": [0, 0, 9, 16],
        "nakayama-degree-two-return": [0, 75],
    }
    assert result["base_algebra"]["dimension"] == 23
    assert result["base_algebra"]["global_dimension_bounded_20"] == "7"
    assert result["trivial_extension"] == {
        "dimension": 46,
        "number_of_simples": 2,
        "connected": True,
        "selfinjective": True,
    }
    for row in rows:
        assert row["base_indecomposable"] is True
        assert row["base_projective"] is False
        assert row["inflated_indecomposable"] is True
        assert row["inflated_projective"] is False
        wanted = expected[row["label"]]
        assert row["inflated_self_ext_1_through_4"][: len(wanted)] == wanted

    rendered = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output is None:
        print(rendered, end="")
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")


if __name__ == "__main__":
    main()
