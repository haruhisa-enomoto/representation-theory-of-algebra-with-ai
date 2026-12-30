#!/usr/bin/env python3
"""Compare the component-exit Hom formula with QPA on a fixed-size stratum."""

from __future__ import annotations

import argparse
import importlib.metadata
import importlib.util
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
CENSUS_SOURCE = ROOT / (
    "experiments/pure-injective-lattice-distributivity/poset-purity-census.py"
)
SPEC = importlib.util.spec_from_file_location("poset_purity_census", CENSUS_SOURCE)
assert SPEC is not None and SPEC.loader is not None
census = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(census)


def component_exit_hom_dimension(leq, covers, support, b):
    """Return dim Hom(thin(support), P(m)/P(b)) from the exit formula."""
    outside_filter = {y for y in range(len(leq)) if not leq[b][y]}
    intersection = set(support) & outside_filter
    unseen = set(intersection)
    components = []
    while unseen:
        start = unseen.pop()
        component = {start}
        stack = [start]
        while stack:
            vertex = stack.pop()
            for left, right in covers:
                neighbor = None
                if left == vertex and right in intersection:
                    neighbor = right
                elif right == vertex and left in intersection:
                    neighbor = left
                if neighbor in unseen:
                    unseen.remove(neighbor)
                    component.add(neighbor)
                    stack.append(neighbor)
        components.append(component)
    return sum(
        not any(
            left in component
            and right in outside_filter
            and right not in support
            for left, right in covers
        )
        for component in components
    )


def i1_vertices(leq):
    vertices = set()
    for b in range(len(leq)):
        outside_filter = [y for y in range(len(leq)) if not leq[b][y]]
        vertices.update(
            x
            for x in outside_filter
            if not any(y != x and leq[x][y] for y in outside_filter)
        )
    return vertices


def verify(size, prime):
    poset_count = 0
    submodule_count = 0
    pair_count = 0
    for up in census.bounded_posets(size)[size]:
        leq = census.leq_matrix(up)
        if census.theorem4_certificate(leq) is not None:
            continue
        covers = census.covers_of(leq)
        algebra = census.build_algebra(leq, p=prime)
        projectives = algebra.indecomposable_projectives()
        injectives = algebra.indecomposable_injectives()
        minimum = next(
            x for x in range(size) if all(leq[x][y] for y in range(size))
        )
        cosyzygies = {}
        for b, projective in enumerate(projectives):
            if b == minimum:
                continue
            inclusions = projective.hom_basis_to(projectives[minimum])
            if inclusions is None or len(inclusions) != 1:
                raise AssertionError(f"expected a unique P({b}) -> P({minimum})")
            cosyzygies[b] = inclusions[0].cokernel()
        for x in i1_vertices(leq):
            for inclusion in injectives[x].all_submodules().flattened:
                module = inclusion.source
                if module.is_zero:
                    continue
                support = {
                    vertex
                    for vertex, dimension in enumerate(module.dimension_vector)
                    if dimension
                }
                for b in range(size):
                    actual = (
                        0
                        if b == minimum
                        else len(module.hom_basis_to(cosyzygies[b]) or [])
                    )
                    predicted = component_exit_hom_dimension(
                        leq, covers, support, b
                    )
                    if actual != predicted:
                        raise AssertionError(
                            {
                                "size": size,
                                "prime": prime,
                                "covers": covers,
                                "summand_vertex": x,
                                "support": sorted(support),
                                "b": b,
                                "qpa": actual,
                                "component_exit": predicted,
                            }
                        )
                    pair_count += 1
                submodule_count += 1
        poset_count += 1
    return {
        "engine": {
            "name": "qpa-rust Python binding",
            "version": importlib.metadata.version("qpa-rust"),
        },
        "field": f"GF({prime})",
        "module_side": "right",
        "poset_size": size,
        "certificate_free_posets": poset_count,
        "nonzero_thin_submodules": submodule_count,
        "module_cosyzygy_pairs": pair_count,
        "mismatches": 0,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--size", type=int, required=True)
    parser.add_argument("--prime", type=int, default=2)
    args = parser.parse_args()
    print(json.dumps(verify(args.size, args.prime), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
