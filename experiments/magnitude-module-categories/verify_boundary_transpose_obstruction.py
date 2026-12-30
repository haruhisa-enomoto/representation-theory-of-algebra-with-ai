#!/usr/bin/env python3
"""Verify terminal boundary-transpose failure for Pi(A4)/soc Pi(A4).

The computation is repeated over several prime and extension fields. AR
knitting is uncapped. For every irreducible monomorphism M -> P ending at a
projective, its boundary label is coker(M -> P). For every irreducible
epimorphism I -> N starting at an injective, its normalized boundary label is
tau^(-1) ker(I -> N).
"""

from __future__ import annotations

import argparse
from collections import Counter
import json
from pathlib import Path
import sys

import qpa


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from lib.ar_knitting_qpa import isomorphism_class_index, knit_indecomposables  # noqa: E402


def path(parent, labels):
    value = parent.generator(labels[0])
    for label in labels[1:]:
        value *= parent.generator(label)
    return value


def terminal_preprojective_a4(field):
    arrows = []
    for vertex in range(1, 4):
        arrows.extend(
            [
                (str(vertex), str(vertex + 1), f"a{vertex}"),
                (str(vertex + 1), str(vertex), f"b{vertex}"),
            ]
        )
    parent = qpa.PathAlgebra(
        field,
        qpa.Quiver(["1", "2", "3", "4"], arrows),
    )
    preprojective_relations = [
        path(parent, ["a1", "b1"]),
        path(parent, ["b3", "a3"]),
        path(parent, ["b1", "a1"]) - path(parent, ["a2", "b2"]),
        path(parent, ["b2", "a2"]) - path(parent, ["a3", "b3"]),
    ]
    socle_generators = [
        path(parent, ["a1", "a2", "a3"]),
        path(parent, ["b1", "a1", "a2"]),
        path(parent, ["b2", "b1", "a1"]),
        path(parent, ["b3", "b2", "b1"]),
    ]
    preprojective = parent.quotient(preprojective_relations)
    assert all(
        projective.socle().dimension == 1
        for projective in preprojective.indecomposable_projectives()
    )
    for generator in socle_generators:
        residue = preprojective.normal_form(generator)
        assert not residue.is_zero
        assert all(
            (residue * preprojective.generator(arrow_name)).is_zero
            for _source, _target, arrow_name in preprojective.quiver.arrows
        )
    return parent.quotient([*preprojective_relations, *socle_generators])


def starting_maps(module):
    try:
        return module.irreducible_morphisms_starting_in()
    except qpa.InvalidInputError as error:
        if "decompose a zero map source" in str(error):
            return []
        raise


def vector(module):
    return tuple(int(entry) for entry in module.dimension_vector)


def row(index, modules):
    module = modules[index]
    return {
        "index": index,
        "dimension_vector": vector(module),
        "length": sum(vector(module)),
    }


def analyze(field_name, field):
    algebra = terminal_preprojective_a4(field)
    knitting = knit_indecomposables(algebra, cap=None)
    assert knitting.exhausted
    modules = list(knitting.modules)

    arrows = []
    tau = {}
    for source, module in enumerate(modules):
        for mapping in starting_maps(module):
            target = isomorphism_class_index(modules, mapping.range)
            assert target is not None
            arrows.append((source, target, mapping))
    for target, module in enumerate(modules):
        if module.is_projective:
            continue
        sequence = module.almost_split_sequence()
        source = isomorphism_class_index(modules, sequence[0].source)
        assert source is not None
        tau[target] = source
    inverse_tau = {source: target for target, source in tau.items()}

    projective_labels = []
    injective_labels = []
    projective_boundary = []
    injective_boundary = []
    for source, target, mapping in arrows:
        if modules[target].is_projective:
            assert mapping.is_injective and not mapping.is_surjective
            label = isomorphism_class_index(modules, mapping.cokernel())
            assert label is not None
            cover = modules[source].projective_cover().source
            projective_labels.append(label)
            projective_boundary.append(
                {
                    "source": row(source, modules),
                    "target": row(target, modules),
                    "label": row(label, modules),
                    "source_top": vector(modules[source].top()),
                    "source_projective_cover": vector(cover),
                    "cover_summands": len(cover.decompose()),
                }
            )
        if modules[source].is_injective:
            assert mapping.is_surjective and not mapping.is_injective
            kernel = isomorphism_class_index(modules, mapping.kernel())
            assert kernel is not None and kernel in inverse_tau
            label = inverse_tau[kernel]
            injective_labels.append(label)
            injective_boundary.append(
                {
                    "source": row(source, modules),
                    "target": row(target, modules),
                    "kernel": row(kernel, modules),
                    "normalized_label": row(label, modules),
                }
            )

    projective_injectives = [
        index
        for index, module in enumerate(modules)
        if module.is_projective and module.is_injective
    ]
    expected_projective = {
        (1, 0, 0, 0),
        (0, 1, 0, 0),
        (0, 0, 1, 0),
        (0, 0, 0, 1),
    }
    expected_injective = {
        (1, 1, 1, 0),
        (1, 2, 1, 1),
        (1, 1, 2, 1),
        (0, 1, 1, 1),
    }
    assert algebra.dimension() == "16"
    assert algebra.loewy_length == 3
    assert len(modules) == 36
    assert len(arrows) == 60
    assert len(tau) == 32
    assert not projective_injectives
    assert len(projective_boundary) == len(injective_boundary) == 4
    assert {vector(modules[index]) for index in projective_labels} == expected_projective
    assert {vector(modules[index]) for index in injective_labels} == expected_injective
    assert set(projective_labels).isdisjoint(injective_labels)
    assert Counter(item["cover_summands"] for item in projective_boundary) == {
        1: 2,
        2: 2,
    }

    return {
        "field": field_name,
        "algebra_dimension": 16,
        "loewy_length": 3,
        "indecomposables": len(modules),
        "ar_arrows": len(arrows),
        "projective_injectives": [],
        "projective_boundary_labels": [
            row(index, modules) for index in projective_labels
        ],
        "injective_boundary_normalized_labels": [
            row(index, modules) for index in injective_labels
        ],
        "boundary_sets_disjoint": True,
        "projective_boundary": projective_boundary,
        "injective_boundary": injective_boundary,
    }


def verify() -> dict[str, object]:
    fields = [
        ("GF(2)", qpa.Field.prime(2)),
        ("GF(4)", qpa.Field.extension(2, 2)),
        ("GF(8)", qpa.Field.extension(2, 3)),
        ("GF(3)", qpa.Field.prime(3)),
        ("GF(9)", qpa.Field.extension(3, 2)),
        ("GF(5)", qpa.Field.prime(5)),
        ("GF(25)", qpa.Field.extension(5, 2)),
    ]
    cases = [analyze(field_name, field) for field_name, field in fields]
    profiles = {
        (
            case["algebra_dimension"],
            case["loewy_length"],
            case["indecomposables"],
            case["ar_arrows"],
            tuple(
                sorted(
                    tuple(item["dimension_vector"])
                    for item in case["projective_boundary_labels"]
                )
            ),
            tuple(
                sorted(
                    tuple(item["dimension_vector"])
                    for item in case["injective_boundary_normalized_labels"]
                )
            ),
        )
        for case in cases
    }
    assert len(profiles) == 1
    return {
        "algebra": "preprojective A4 modulo its socle",
        "presentation": {
            "preprojective_relations": [
                "a1*b1=0",
                "b3*a3=0",
                "b1*a1=a2*b2",
                "b2*a2=a3*b3",
            ],
            "socle_relations": [
                "a1*a2*a3=0",
                "b1*a1*a2=0",
                "b2*b1*a1=0",
                "b3*b2*b1=0",
            ],
        },
        "field_stable_profile": True,
        "cases": cases,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    rendered = json.dumps(verify(), indent=2, sort_keys=True) + "\n"
    if args.output is not None:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")


if __name__ == "__main__":
    main()
