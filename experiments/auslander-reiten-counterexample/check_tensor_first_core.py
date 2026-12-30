"""Certify the 200-dimensional tensor-first Tachikawa core over Q.

The presentation is checked by mapping it into T tensor T, where T is the
previously certified 20-dimensional twisted extension. Products in each
factor, quotient reduction, dimensions, and ranks use Python QPA. No final
Tachikawa algebra or all-degree Ext group is computed by this program.
"""

import argparse
from collections import Counter
from datetime import datetime
from fractions import Fraction
from importlib.metadata import version
import json
from pathlib import Path
import platform
import time

import qpa


def rational(value):
    return Fraction(int(value.numerator), int(value.denominator))


def walk(path):
    return [generator.name for generator in path.walk_or_vertex()]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    start = time.monotonic()
    field = qpa.Field.rational()

    # The existing six-relation presentation of C semidirect (DC)_beta.
    small_quiver = qpa.Quiver(
        ["e", "f"],
        [("e", "e", "x"), ("e", "f", "u"),
         ("f", "e", "t"), ("e", "e", "w")],
    )
    small_paths = qpa.PathAlgebra(field, small_quiver)
    x, u, t, w = [small_paths.generator(name) for name in ["x", "u", "t", "w"]]
    small = small_paths.quotient([
        x * x, w * w, w * x + (x * w).scale_left(field.element(2)),
        u * t * u - (x * u).scale_left(field.element(3)),
        t * u * t - (t * x).scale_left(field.element(6)),
        u * t * w + (w * u * t).scale_left(field.element(2))
        + (x * w).scale_left(field.element(6)),
    ])
    assert small.dimension() == "20"
    small_basis = small.canonical_basis_object()
    small_basis_vectors = small_basis.basis_vectors
    assert small_basis_vectors is not None and len(small_basis_vectors) == 20
    small_dual_degrees = [
        walk(element.representative.terms[0][0]).count("w")
        for element in small_basis_vectors
    ]
    assert Counter(small_dual_degrees) == {0: 10, 1: 10}

    vertices = ["ee", "ef", "fe", "ff"]
    seed_arrows = [("e", "e", "x"), ("e", "f", "u"), ("f", "e", "t")]
    arrows = []
    tensor_images = {vertex: (small.generator(vertex[0]), small.generator(vertex[1]))
                     for vertex in vertices}
    for factor in [1, 2]:
        for other in ["e", "f"]:
            for source, target, name in seed_arrows:
                label = f"{name}{factor}_{other}"
                arrows.append((source + other if factor == 1 else other + source,
                               target + other if factor == 1 else other + target,
                               label))
                tensor_images[label] = (
                    (small.generator(name), small.generator(other)) if factor == 1
                    else (small.generator(other), small.generator(name))
                )
    arrows.append(("ee", "ee", "w"))
    tensor_images["w"] = (small.generator("w"), small.generator("w"))
    quiver = qpa.Quiver(vertices, arrows)
    paths = qpa.PathAlgebra(field, quiver)
    a = {name: paths.generator(name) for _, _, name in arrows}
    relations = []
    for factor in [1, 2]:
        for other in ["e", "f"]:
            x, u, t = [a[f"{name}{factor}_{other}"] for name in ["x", "u", "t"]]
            relations.extend([
                x * x,
                u * t * u - (x * u).scale_left(field.element(3)),
                t * u * t - (t * x).scale_left(field.element(6)),
            ])
    for source, target, name in seed_arrows:
        for other_source, other_target, other_name in seed_arrows:
            relations.append(
                a[f"{name}1_{other_source}"] * a[f"{other_name}2_{target}"]
                - a[f"{other_name}2_{source}"] * a[f"{name}1_{other_target}"]
            )
    w = a["w"]
    relations.append(w * w)
    for factor in [1, 2]:
        x, u, t = [a[f"{name}{factor}_e"] for name in ["x", "u", "t"]]
        relations.extend([
            w * x + (x * w).scale_left(field.element(2)),
            u * t * w + (w * u * t).scale_left(field.element(2))
            + (x * w).scale_left(field.element(6)),
        ])
    core = paths.quotient(relations)
    assert len(arrows) == 13 and len(relations) == 26
    assert core.dimension() == "200" and core.loewy_length == 10
    normal_basis = core.canonical_basis()
    assert normal_basis is not None and len(normal_basis) == 200

    def evaluate(polynomial):
        # A path has a pure-tensor image. The factors are multiplied by QPA;
        # Python only forms the resulting tensor coordinates and scalar sums.
        coordinates = [Fraction(0)] * 400
        for path, coefficient in polynomial.terms:
            names = walk(path)
            left, right = tensor_images[names[0]]
            for name in names[1:]:
                next_left, next_right = tensor_images[name]
                left, right = left * next_left, right * next_right
            left_coordinates = small_basis.coefficients(left)
            right_coordinates = small_basis.coefficients(right)
            for i, c in enumerate(left_coordinates):
                if rational(c):
                    for j, d in enumerate(right_coordinates):
                        if rational(d):
                            coordinates[20 * i + j] += rational(coefficient) * rational(c) * rational(d)
        return coordinates

    for index, relation in enumerate(relations):
        assert not any(evaluate(relation)), ("relation image", index)
    image_rows = [evaluate(element.representative) for element in normal_basis]
    # Ranks of rational matrices are taken by QPA on modules over Q.
    vectors = qpa.PathAlgebra(field, qpa.Quiver(["V"], []))
    source = vectors.module_from_integer_matrices([200], [])
    target = vectors.module_from_integer_matrices([400], [])
    comparison = source.homomorphism_to(target, [
        [[field.element(v.numerator, v.denominator) for v in row] for row in image_rows]
    ])
    assert comparison.kernel().dimension == 0
    for row in image_rows:
        for index, coefficient in enumerate(row):
            if coefficient:
                assert small_dual_degrees[index // 20] == small_dual_degrees[index % 20]

    w_counts = Counter()
    for element in normal_basis:
        terms = element.representative.terms
        assert len(terms) == 1 and rational(terms[0][1]) == 1
        w_counts[walk(terms[0][0]).count("w")] += 1
    assert w_counts == {0: 100, 1: 100}
    projectives = [module.dimension for module in core.indecomposable_projectives()]
    assert projectives == [72, 48, 48, 32]

    # Arithmetic consequences of the existing certified C-bimodule prefix.
    # These are not newly materialized induced projectives or homology groups.
    seed_sizes = [52] + [84] * 6
    induced_sizes = [4 * sum(seed_sizes[i] * seed_sizes[n - i] for i in range(n + 1))
                     for n in range(7)]
    assert induced_sizes == [10816, 34944, 63168, 91392, 119616, 147840, 176064]
    homology_sizes = [381, 0, 18, 0, 1]
    differential_rank = 0
    for term_size, homology_size in zip(induced_sizes, homology_sizes):
        differential_rank = term_size - differential_rank - homology_size
    n0_minimal = differential_rank
    n0_bar = 40000 * (100**4 - 100**3 + 100**2 - 100 + 1) - 400
    assert n0_minimal == 66864 and n0_bar == 3960396039600
    final_dimensions = {}
    for prefix, n0 in [("minimal_prefix", n0_minimal), ("bar_prefix", n0_bar)]:
        new_dimension = 1600 + 2 * 39999**5 * n0
        old_dimension = 3200 + 2 * 159999**5 * (4 * n0)
        assert old_dimension > 4096 * new_dimension
        final_dimensions[prefix] = {
            "new_c5_dimension": n0, "old_c5_dimension": 4 * n0,
            "new_A_II_dimension_with_full_coinductions_and_free_cover": new_dimension,
            "old_A_II_dimension_with_full_coinductions_and_free_cover": old_dimension,
            "ratio_old_over_new": str(Fraction(old_dimension, new_dimension)),
        }

    output = {
        "schema": 1, "date": datetime.now().astimezone().isoformat(), "agent": "/root",
        "backend": {"name": "qpa-rust", "version": version("qpa-rust"),
                    "python": platform.python_version()},
        "field": "Q", "q": 2, "vertices": vertices, "arrows": arrows,
        "path_convention": "traversal order; right modules for projective dimensions",
        "relations": [str(relation) for relation in relations],
        "dimension": 200, "loewy_length": 10, "projective_dimensions": projectives,
        "normal_basis": [str(element) for element in normal_basis],
        "normal_basis_w_counts": dict(w_counts),
        "target_factor_basis": [str(element) for element in small_basis_vectors],
        "basis_image_sparse_coordinates": [
            [[i, str(value)] for i, value in enumerate(row) if value] for row in image_rows
        ],
        "relation_images_zero": 26, "presentation_map_rank": 200,
        "target_subspace": "(C tensor C) direct_sum ((DC)_beta tensor (DC)_beta)",
        "derived_induced_minimal_prefix_dimensions": induced_sizes,
        "homology_dimensions_from_proof_not_computation": homology_sizes,
        "dimension_formulas": final_dimensions,
        "scope": "200-dimensional core presentation and embedding only; final dimensions are arithmetic from the proof; no final algebra, module, or Ext computation",
        "elapsed_seconds": time.monotonic() - start,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({"output": str(args.output), "passed": True,
                      "dimension": 200, "loewy_length": 10,
                      "presentation_map_rank": 200, "projective_dimensions": projectives,
                      "elapsed_seconds": output["elapsed_seconds"]}))


if __name__ == "__main__":
    main()
