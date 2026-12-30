#!/usr/bin/env python3
"""Verify the nine-point counterexample to principal-certificate completeness."""

from __future__ import annotations

import argparse
import importlib.metadata
import importlib.util
import json
from pathlib import Path

import qpa


ROOT = Path(__file__).resolve().parents[2]
DEFAULT_CERTIFICATE = ROOT / (
    "data/pure-injective-lattice-distributivity/"
    "i1-principal-certificate-counterexample.json"
)
CENSUS_SOURCE = ROOT / (
    "experiments/pure-injective-lattice-distributivity/poset-purity-census.py"
)
SPEC = importlib.util.spec_from_file_location("poset_purity_census", CENSUS_SOURCE)
assert SPEC is not None and SPEC.loader is not None
census = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(census)


def order_from_covers(vertex_count, covers):
    leq = [[False] * vertex_count for _ in range(vertex_count)]
    for vertex in range(vertex_count):
        leq[vertex][vertex] = True
    for source, target in covers:
        if source == target:
            raise ValueError("a cover cannot be a loop")
        leq[source][target] = True
    for pivot in range(vertex_count):
        for source in range(vertex_count):
            if leq[source][pivot]:
                for target in range(vertex_count):
                    leq[source][target] |= leq[pivot][target]
    if any(leq[left][right] and leq[right][left] for left in range(vertex_count) for right in range(left)):
        raise ValueError("covers do not define a poset")
    return leq


def occurrence_multiplicity(leq, target):
    multiplicity = 0
    for b in range(len(leq)):
        outside_filter = [y for y in range(len(leq)) if not leq[b][y]]
        maxima = [
            x
            for x in outside_filter
            if not any(y != x and leq[x][y] for y in outside_filter)
        ]
        multiplicity += target in maxima
    return multiplicity


def principal_interval_audit(leq):
    triples = []
    for b in range(len(leq)):
        outside_filter = [y for y in range(len(leq)) if not leq[b][y]]
        maxima = [
            x
            for x in outside_filter
            if not any(y != x and leq[x][y] for y in outside_filter)
        ]
        for x in maxima:
            for a in range(len(leq)):
                if leq[a][x]:
                    hom, ext1 = census.exit_graph_dims(leq, a, x)
                    triples.append((b, x, a, hom, ext1))
    return triples


def verify_field(certificate, leq, prime):
    algebra = census.build_algebra(leq, p=prime)
    projectives = algebra.indecomposable_projectives()
    injectives = algebra.indecomposable_injectives()
    regular = qpa.MatrixModule.direct_sum(projectives)

    target_vector = certificate["witness_dimension_vector"]
    summand_vertex = certificate["i1_summand_vertex"]
    matches = [
        inclusion.source
        for inclusion in injectives[summand_vertex].all_submodules().flattened
        if list(inclusion.source.dimension_vector) == target_vector
    ]
    if len(matches) != 1:
        raise AssertionError(
            f"GF({prime}): expected one witness with dimension vector "
            f"{target_vector}, found {len(matches)}"
        )
    witness = matches[0]

    minimum = certificate["minimum"]
    cosyzygies = []
    for b, projective in enumerate(projectives):
        if b == minimum:
            continue
        inclusions = projective.hom_basis_to(projectives[minimum])
        if inclusions is None or len(inclusions) != 1:
            raise AssertionError(
                f"GF({prime}): expected a unique inclusion P({b}) -> P({minimum})"
            )
        cosyzygies.append(inclusions[0].cokernel())
    cosyzygy_homs = [
        len(witness.hom_basis_to(cosyzygy) or []) for cosyzygy in cosyzygies
    ]
    if any(cosyzygy_homs):
        raise AssertionError(f"GF({prime}): cosyzygy Hom dimensions {cosyzygy_homs}")

    simples = algebra.simple_modules()
    global_dimension = max(
        simple.projective_dimension(certificate["vertices"]) for simple in simples
    )
    result = {
        "field": f"GF({prime})",
        "global_dimension": global_dimension,
        "cosyzygy_hom_dimensions": cosyzygy_homs,
        "hom_to_regular": len(witness.hom_basis_to(regular) or []),
        "ext1_to_regular": witness.ext1(regular).dimension,
        "ext2_to_regular": witness.nth_syzygy(1).ext1(regular).dimension,
        "grade": census.grade(witness, regular, global_dimension),
        "projective_dimension": witness.projective_dimension(certificate["vertices"]),
    }
    expected = certificate["expected_field_result"]
    for key, value in expected.items():
        if result[key] != value:
            raise AssertionError(
                f"GF({prime}): expected {key}={value}, obtained {result[key]}"
            )
    return result


def verify(certificate):
    vertex_count = certificate["vertices"]
    leq = order_from_covers(vertex_count, certificate["covers"])
    minimum = certificate["minimum"]
    maximum = certificate["maximum"]
    if not all(leq[minimum][vertex] for vertex in range(vertex_count)):
        raise AssertionError("designated minimum is not below every vertex")
    if not all(leq[vertex][maximum] for vertex in range(vertex_count)):
        raise AssertionError("designated maximum is not above every vertex")

    summand_vertex = certificate["i1_summand_vertex"]
    multiplicity = occurrence_multiplicity(leq, summand_vertex)
    if multiplicity != certificate["i1_summand_multiplicity"]:
        raise AssertionError(
            f"expected I({summand_vertex}) multiplicity "
            f"{certificate['i1_summand_multiplicity']}, obtained {multiplicity}"
        )

    intervals = principal_interval_audit(leq)
    if len(intervals) != certificate["eligible_principal_interval_triples"]:
        raise AssertionError(
            f"expected {certificate['eligible_principal_interval_triples']} interval "
            f"triples, obtained {len(intervals)}"
        )
    certificates = [row for row in intervals if row[3] == 0 and row[4] == 0]
    if certificates:
        raise AssertionError(f"unexpected principal exit certificates: {certificates}")

    field_results = [
        verify_field(certificate, leq, prime) for prime in certificate["fields"]
    ]
    return {
        "status": "verified",
        "engine": {
            "name": "qpa-rust Python binding",
            "version": importlib.metadata.version("qpa-rust"),
        },
        "module_side": "right",
        "presentation": "Hasse quiver with all parallel-path commutativity relations",
        "vertices": vertex_count,
        "i1_summand": f"I({summand_vertex})",
        "i1_summand_multiplicity": multiplicity,
        "witness_dimension_vector": certificate["witness_dimension_vector"],
        "principal_interval_triples": len(intervals),
        "principal_exit_certificates": 0,
        "field_results": field_results,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--certificate", type=Path, default=DEFAULT_CERTIFICATE)
    args = parser.parse_args()
    certificate = json.loads(args.certificate.read_text())
    print(json.dumps(verify(certificate), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
