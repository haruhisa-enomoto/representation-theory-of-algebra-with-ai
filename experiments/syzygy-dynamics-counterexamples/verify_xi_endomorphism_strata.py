#!/usr/bin/env python3
"""Verify bounded relative-endomorphism strata around the Xi critical corner."""

from __future__ import annotations

import argparse
from collections import Counter
from itertools import product
import importlib.metadata
import json
from pathlib import Path

import qpa


def dim_vec(module):
    return tuple(int(str(entry)) for entry in module.dimension_vector)


def build_corner():
    field = qpa.Field.rational()
    quiver = qpa.Quiver.indexed(1, [(1, 1, "x0"), (1, 1, "x1"), (1, 1, "x2")])
    parent = qpa.PathAlgebra(field, quiver)
    x0, x1, x2 = (parent.generator(name) for name in ("x0", "x1", "x2"))
    algebra = parent.quotient([
        x1*x0,
        x1*x1,
        x1*x2,
        x2*x2,
        x0*x0 + (x2*x0).scale_left(field.element(-1)),
        x0*x1 + (x2*x1).scale_left(field.element(-1)) + x2*x0,
        x0*x2 + x2*x1,
    ])
    regular = algebra.indecomposable_projectives()[0]
    generator = regular.minimal_generating_set()[0]
    terms = (
        algebra.generator("x0"), algebra.generator("x1"), algebra.generator("x2"),
        algebra.generator("x2")*algebra.generator("x0"),
        algebra.generator("x2")*algebra.generator("x1"),
    )
    return algebra, regular, generator, terms


def principal_modules(regular, generator, terms, ideals):
    modules = []
    vectors = []
    seen_vectors = set()
    for raw in product((-1, 0, 1), repeat=5):
        if not any(raw):
            continue
        first = next(value for value in raw if value)
        normalized = tuple(value * first for value in raw)
        if normalized in seen_vectors:
            continue
        seen_vectors.add(normalized)
        element = None
        for coefficient, term in zip(normalized, terms):
            if coefficient:
                scaled = term.scale_left(qpa.Field.rational().element(coefficient))
                element = scaled if element is None else element + scaled
        assert element is not None
        mapping = generator.act_by_quotient_element(element).hom_from_projective()
        assert mapping is not None
        module = mapping.image_module() if ideals else mapping.cokernel_projection().range
        if module.is_zero or module.is_projective:
            continue
        if any(module.isomorphic_to(old) for old in modules):
            continue
        modules.append(module)
        vectors.append(normalized)
    return list(zip(vectors, modules))


def profile_of_target(gamma, depth=5):
    module = gamma.simple_modules()[1]
    marked = []
    tops = []
    for _ in range(depth + 1):
        top = dim_vec(module.top())
        marked.append(top[1])
        tops.append(top)
        module = module.first_syzygy()
    return tuple(marked), tuple(tops)


def analyze_principal(regular, entries):
    loop_counts = Counter()
    profiles = Counter()
    looped = []
    for vector, module in entries:
        result = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic([regular, module])
        gamma = result.quotient_algebra
        assert gamma is not None and not result.relations_may_be_incomplete
        loops = result.quiver.adjacency_matrix[1][1]
        loop_counts[loops] += 1
        if loops:
            profile, tops = profile_of_target(gamma)
            profiles[profile] += 1
            looped.append({
                "generator": vector,
                "module_dimension": dim_vec(module),
                "gamma_dimension": int(gamma.dimension()),
                "marked_profile": profile,
                "projective_multiplicities": tops,
            })
    return {
        "isomorphism_classes": len(entries),
        "target_loop_count_histogram": dict(loop_counts),
        "marked_profile_histogram": [
            {"profile": profile, "count": count} for profile, count in sorted(profiles.items())
        ],
        "looped_cases": looped,
    }


def two_subspaces():
    spaces = {
        frozenset((0, first, second, first ^ second))
        for first in range(1, 32)
        for second in range(first + 1, 32)
    }
    assert len(spaces) == 155
    return sorted(spaces, key=lambda space: tuple(sorted(space)))


def vector_element(algebra, terms, bits):
    selected = [term for index, term in enumerate(terms) if bits & (1 << index)]
    result = selected[0]
    for term in selected[1:]:
        result = result + term
    return result


def analyze_two_generator(algebra, regular, terms):
    loop_counts = Counter()
    profiles = Counter()
    resolved_modules = []
    for space in two_subspaces():
        first_bits, second_bits = sorted(space - {0})[:2]
        first = vector_element(algebra, terms, first_bits)
        second = vector_element(algebra, terms, second_bits)
        first_map = regular.minimal_generating_set()[0].act_by_quotient_element(first).hom_from_projective()
        second_map = regular.minimal_generating_set()[0].act_by_quotient_element(second).hom_from_projective()
        assert first_map is not None and second_map is not None
        source = qpa.MatrixModule.direct_sum([regular, regular])
        assert source is not None
        mapping = qpa.ModuleHomomorphism.multiply_lists(
            source.direct_sum_projections(), [[first_map, second_map]], [regular.identity()]
        )
        module = mapping.cokernel_projection().range
        result = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic([regular, module])
        gamma = result.quotient_algebra
        assert gamma is not None and not result.relations_may_be_incomplete
        loops = result.quiver.adjacency_matrix[1][1]
        loop_counts[loops] += 1
        if loops and not any(module.isomorphic_to(old) for old in resolved_modules):
            resolved_modules.append(module)
            profile, _ = profile_of_target(gamma)
            profiles[profile] += 1
    return {
        "binary_two_subspaces": 155,
        "target_loop_count_histogram_by_presentation": dict(loop_counts),
        "resolved_looped_isomorphism_classes": len(resolved_modules),
        "marked_profile_histogram_by_isomorphism_class": [
            {"profile": profile, "count": count} for profile, count in sorted(profiles.items())
        ],
    }


def verify():
    algebra, regular, generator, terms = build_corner()
    assert int(algebra.dimension()) == 6
    quotient = analyze_principal(regular, principal_modules(regular, generator, terms, False))
    ideals = analyze_principal(regular, principal_modules(regular, generator, terms, True))
    two_generator = analyze_two_generator(algebra, regular, terms)
    assert quotient["isomorphism_classes"] == 17
    assert quotient["target_loop_count_histogram"] == {0: 8, 1: 9}
    assert ideals["isomorphism_classes"] == 5
    assert ideals["target_loop_count_histogram"] == {0: 4, 1: 1}
    assert two_generator["target_loop_count_histogram_by_presentation"] == {0: 77, 1: 78}
    assert two_generator["resolved_looped_isomorphism_classes"] == 11
    all_profiles = (
        quotient["marked_profile_histogram"]
        + ideals["marked_profile_histogram"]
        + two_generator["marked_profile_histogram_by_isomorphism_class"]
    )
    assert all(0 not in row["profile"][1:] for row in all_profiles)
    return {"principal_quotient_targets": quotient, "principal_ideal_targets": ideals, "two_generator_quotient_targets": two_generator}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("data/syzygy-dynamics-counterexamples/xi-endomorphism-strata.json"),
    )
    args = parser.parse_args()
    payload = {
        "engine": "qpa Python binding backed by qpa-rust",
        "qpa_version": importlib.metadata.version("qpa-rust"),
        "field": "Q",
        "module_side": "right",
        "checks": verify(),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    print(json.dumps(payload, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
