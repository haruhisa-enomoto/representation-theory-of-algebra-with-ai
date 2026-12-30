"""Verify the ordinary rational algebra for the five-vertex grading construction."""

import argparse
from pathlib import Path
from importlib.metadata import version
from itertools import pairwise
import json

import qpa


VERTICES = ["1", "2", "s", "u", "f"]
PAIRS = [("b", "g"), ("d", "b"), ("g", "d"), ("g", "d"), ("g", "d")]


def presentation(variant):
    vertices = {
        "original": VERTICES,
        "one": ["1", "2", "v", "u"],
        "both": ["1", "2", "v"],
        "split": ["1", "2", "v"],
    }[variant]
    source = "s" if variant == "original" else "v"
    sink = "f" if variant == "original" else "v"
    second_source = "v" if variant in ("both", "split") else "u"
    arrows = [
        ("1", "2", "a"),
        *[("2", "1", name) for name in ("b", "g", "d")],
        (source, "1", "p"),
        (source, "2", "q"),
        ("1", sink, "v1"),
        ("2", sink, "v2"),
    ]
    for i in range(1, 6):
        arrows.extend(
            [
                (second_source, "2", f"z{i}"),
                (second_source, "1", f"p{i}"),
                (second_source, "2", f"q{i}"),
            ]
        )
    if variant == "split":
        arrows.append(("1", "v", "r"))
    quiver = qpa.Quiver(vertices, arrows)
    paths = qpa.PathAlgebra(qpa.Field.rational(), quiver)
    # Each tuple of paths below specifies one nonzero class. A singleton
    # declares a surviving path with no relation. All their subpaths survive.
    classes = [["g v1"], ["d v1"]]
    if variant == "original":
        classes.append(["p v1", "q v2", "p a v2", "q b v1"])
    elif variant == "split":
        classes.extend([["p v1", "p r"], ["p a"], ["q v2", "q b v1"]])
    else:
        classes.extend([["p v1", "p a v2"], ["q v2", "q b v1"]])
    for i, (first, second) in enumerate(PAIRS, start=1):
        j = i % 5 + 1
        classes.append([f"z{i} {first}", f"z{j} {second}"])
        for pair in ([f"p{i} v1", f"z{i} v2"], [f"q{i} v2", f"z{i} {first} v1"]):
            if variant in ("both", "split"):
                classes.extend([word] for word in pair)
            else:
                classes.append(pair)
    allowed = {
        pair for group in classes for word in group for pair in pairwise(word.split())
    }

    # Both representatives of w_i times v1 are equal by right multiplication
    # of the already listed relation for w_i.
    def element(names):
        return paths.element(quiver.path(list(names)))

    relations = [
        element((a, b))
        for _, target, a in arrows
        for source, _, b in arrows
        if target == source and (a, b) not in allowed
    ]
    zero_count = len(relations)
    for group in classes:
        representative = element(group[0].split())
        relations.extend(element(word.split()) - representative for word in group[1:])
    return (
        paths.quotient(relations),
        vertices,
        len(arrows),
        zero_count,
        len(relations) - zero_count,
    )


def compute(variant):
    algebra, vertices, arrows, monomials, binomials = presentation(variant)
    rows = [list(p.dimension_vector) for p in algebra.indecomposable_projectives()]
    expected = {
        "original": [
            [1, 1, 0, 0, 2],
            [3, 1, 0, 0, 4],
            [2, 2, 1, 0, 1],
            [10, 10, 0, 1, 10],
            [0, 0, 0, 0, 1],
        ],
        "one": [[1, 1, 2, 0], [3, 1, 4, 0], [2, 2, 3, 0], [10, 10, 10, 1]],
        "both": [[1, 1, 2], [3, 1, 4], [12, 12, 23]],
        "split": [[1, 1, 2], [3, 1, 4], [12, 12, 23]],
    }[variant]
    assert rows == expected
    dimension = int(algebra.dimension())
    assert dimension == sum(map(sum, rows))
    result = {
        "field": "Q",
        "qpa-rust": version("qpa-rust"),
        "vertices": vertices,
        "arrows": arrows,
        "quadratic_zero_relations": monomials,
        "binomial_relations": binomials,
        "dimension": dimension,
        "corners_start_rows_end_columns": rows,
    }
    if variant == "original":
        return result
    left = algebra.opposite()
    simples = left.simple_modules()
    if variant == "split":
        kernels = [simples[2].first_syzygy().first_syzygy()] + [
            injective.first_syzygy() for injective in left.indecomposable_injectives()
        ]
        multiplicities = []
        for kernel in kernels:
            socle_to_top = kernel.socle_inclusion().compose(kernel.top_projection())
            image = socle_to_top.image_module().dimension_vector
            assert image[:2] == [0, 0]
            multiplicities.append(image[2])
        assert multiplicities == [7, 11, 15, 118]
        result["left_modules"] = {
            "kernel_order": ["omega2_Sv", "omega_I1", "omega_I2", "omega_Iv"],
            "dimensions": [kernel.dimension_vector for kernel in kernels],
            "split_Sv_multiplicities": multiplicities,
        }
        return result
    injective_kernel = left.indecomposable_injectives()[2].first_syzygy()
    first = simples[2].first_syzygy()
    second = first.first_syzygy()
    copies = [simples[2]] * 2
    description = {"Sv": 2}
    if variant == "one":
        copies.extend([simples[3]] * 10)
        description["Su"] = 10
    assert simples[2].is_direct_summand_of(injective_kernel)
    assert second.isomorphic_to(qpa.MatrixModule.direct_sum(copies))
    result["left_modules"] = {
        "omega_Iv": injective_kernel.dimension_vector,
        "Sv_splits_in_omega_Iv": True,
        "omega_Sv": first.dimension_vector,
        "omega2_Sv": second.dimension_vector,
        "omega2_Sv_isomorphic_to": description,
    }
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--merged",
        action="store_true",
        help="test the two identifications of sources with the sink",
    )
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--output", type=Path)
    mode.add_argument("--verify", type=Path)
    args = parser.parse_args()
    record = (
        {key: compute(key) for key in ("one", "both", "split")}
        if args.merged
        else compute("original")
    )
    if args.output:
        args.output.write_text(json.dumps(record, indent=2) + "\n")
    elif record != json.loads(args.verify.read_text()):
        raise ValueError(
            "The rational presentation differs from the stored certificate."
        )
    print("Verified the specified rational quiver calculation.")


if __name__ == "__main__":
    main()
