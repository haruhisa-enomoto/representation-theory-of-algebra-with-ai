"""Exhaust the non-Nakayama two-simple representation-finite self-injective cell."""

from __future__ import annotations

import argparse
from collections import Counter
from importlib.metadata import version
import json
from pathlib import Path
import platform
import time

import qpa


def path_algebra(prime: int):
    field = qpa.Field.prime(prime)
    quiver = qpa.Quiver(
        ["v", "w"],
        [("v", "v", "beta"), ("v", "w", "a1"), ("w", "v", "a2")],
    )
    return qpa.PathAlgebra(field, quiver)


def standard_algebra():
    parent = path_algebra(3)
    beta = parent.generator("beta")
    a1 = parent.generator("a1")
    a2 = parent.generator("a2")
    relations = [
        a1 * a2 - beta * beta,
        a2 * a1,
        a1 * a2 * beta * a1,
        a2 * beta * a1 * a2,
    ]
    return qpa.QuiverAlgebra.from_quotient_algebra(parent.quotient(relations))


def nonstandard_algebra():
    parent = path_algebra(2)
    beta = parent.generator("beta")
    a1 = parent.generator("a1")
    a2 = parent.generator("a2")
    relations = [
        a1 * a2 - beta * beta,
        a1 * a2 * a1,
        a2 * a1 * a2,
        a2 * a1 - a2 * beta * a1,
    ]
    return qpa.QuiverAlgebra.from_quotient_algebra(parent.quotient(relations))


def self_ext_profile(module, depth: int = 6) -> list[int]:
    profile = []
    syzygy = module
    for degree in range(1, depth + 1):
        if degree > 1:
            syzygy = syzygy.first_syzygy()
        profile.append(syzygy.ext1(module).dimension)
    return profile


def certify(label: str, field: str, algebra, presentation: list[str]) -> dict:
    quotient = algebra.quotient_algebra
    projectives = quotient.indecomposable_projectives()
    modules = algebra.all_indec_modules_of_length_at_most(7)

    rows = []
    phi_counts = Counter()
    profile_counts = Counter()
    for module in modules:
        row = {
            "dimension_vector": list(module.dimension_vector),
            "dimension": module.dimension,
            "indecomposable": module.is_indecomposable,
            "projective": module.is_projective,
        }
        if module.is_projective:
            row["self_ext_1_through_6"] = None
            phi_counts["projective"] += 1
        else:
            profile = self_ext_profile(module)
            phi = next(degree for degree, value in enumerate(profile, 1) if value)
            row["self_ext_1_through_6"] = profile
            row["phi"] = phi
            phi_counts[f"phi_{phi}"] += 1
            profile_counts[tuple(profile)] += 1
        rows.append(row)

    result = {
        "label": label,
        "field": field,
        "module_side": "right",
        "presentation_convention": "QPA path products are written left-to-right",
        "quiver": {
            "vertices": ["v", "w"],
            "arrows": [
                ["v", "v", "beta"],
                ["v", "w", "a1"],
                ["w", "v", "a2"],
            ],
            "relations": presentation,
        },
        "dimension": int(quotient.dimension()),
        "cartan_matrix": [[int(entry) for entry in row] for row in algebra.cartan_matrix()],
        "number_of_simples": 2,
        "connected": True,
        "selfinjective": all(projective.is_injective for projective in projectives),
        "projective_dimension_vectors": [
            list(projective.dimension_vector) for projective in projectives
        ],
        "classified_indec_total": 20,
        "catalog_length_bound": 7,
        "catalog_size": len(modules),
        "phi_counts": dict(phi_counts),
        "profile_counts": {
            ",".join(str(value) for value in profile): count
            for profile, count in sorted(profile_counts.items())
        },
        "modules": rows,
    }

    assert result["dimension"] == 10
    assert result["cartan_matrix"] == [[4, 2], [2, 2]]
    assert result["selfinjective"] is True
    assert result["catalog_size"] == result["classified_indec_total"] == 20
    assert result["phi_counts"] == {"phi_1": 12, "phi_2": 6, "projective": 2}
    assert all(row["indecomposable"] is True for row in rows)
    assert not any(
        row.get("self_ext_1_through_6", [1, 1, 1])[:3] == [0, 0, 0]
        for row in rows
        if not row["projective"]
    )
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    started = time.perf_counter()
    algebras = [
        certify(
            "standard-(D6,1/3,1)",
            "GF(3)",
            standard_algebra(),
            [
                "a1*a2-beta^2",
                "a2*a1",
                "a1*a2*beta*a1",
                "a2*beta*a1*a2",
            ],
        ),
        certify(
            "nonstandard-(D6,1/3,1)",
            "GF(2)",
            nonstandard_algebra(),
            [
                "a1*a2-beta^2",
                "a1*a2*a1",
                "a2*a1*a2",
                "a2*a1-a2*beta*a1",
            ],
        ),
    ]
    result = {
        "schema_version": 1,
        "engine": {
            "python_package": "qpa-rust",
            "version": version("qpa-rust"),
            "python": platform.python_version(),
        },
        "classification_scope": {
            "tree_type": "(D6,1/3,1)",
            "stable_ar_vertices": 18,
            "indecomposable_projectives": 2,
            "total_indec_modules": 20,
        },
        "algebras": algebras,
        "elapsed_seconds": round(time.perf_counter() - started, 3),
    }

    rendered = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output is None:
        print(rendered, end="")
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")


if __name__ == "__main__":
    main()
