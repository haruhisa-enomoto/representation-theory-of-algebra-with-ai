#!/usr/bin/env python3
"""Verify a boundedness-conjecture witness certificate.

A certificate is a JSON file describing an algebra `A = kQ/I` over a prime
field, a list of module matrices `U_1..U_m` with `m > |A|`, and, for each
module, a finite list of syzygy-type module matrices certifying all-degree
Ext-vanishing.  This program re-checks everything from scratch through the
QPA engine:

  1. the quiver and relations define the stated algebra (dimension check);
  2. every listed module satisfies the relations;
  3. the modules are indecomposable and pairwise non-isomorphic;
  4. every listed syzygy-type set is closed: for each type `T` in the set,
     the indecomposable summands of `Omega T` are again in the set (up to
     isomorphism), and the set contains the summands of `Omega U_r`;
  5. `Ext^1(X, U_s) = 0` for every `X` in `{U_r} ∪ types(U_r)` and every
     summand `U_s` — by dimension shifting this certifies
     `Ext^i(U_r, U_s) = 0` for all `i > 0` and all `r, s`.

Exit code 0 with the final line `WITNESS VERIFIED` means the certificate
refutes the boundedness conjecture (Enomoto, arXiv:2301.13498v2).

Certificate schema (JSON):
{
  "field": {"prime": 13},
  "quiver": {"vertices": ["v1","v2"],
             "arrows": [["v1","v2","a"], ...]},
  "relations": [[[coeff, ["a","b","c"]], ...], ...],   # sums of paths
  "expected_algebra_dimension": 7,
  "expected_simple_count": 2,
  "modules": [
     {"name": "Q", "dimension_vector": [4,1],
      "actions": {"a": [[...]], ...}},
     ...
  ],
  "closures": {"Q": [ {module...}, ... ], ...}
}
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import qpa

REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPOSITORY_ROOT))

from lib.boundedness_qpa import isomorphism_type_index  # noqa: E402


def fail(message: str) -> None:
    print(f"FAILED: {message}")
    raise SystemExit(1)


def build_algebra(spec: dict):
    prime = spec["field"]["prime"]
    field = qpa.Field.prime(prime)
    quiver = qpa.Quiver(
        spec["quiver"]["vertices"],
        [tuple(arrow) for arrow in spec["quiver"]["arrows"]],
    )
    parent = qpa.PathAlgebra(field, quiver)
    relations = []
    for relation in spec["relations"]:
        element = None
        for coefficient, word in relation:
            term = None
            for arrow_name in word:
                generator = parent.generator(arrow_name)
                term = generator if term is None else term * generator
            if term is None:
                fail("empty word in relation")
            term = term.scale_left(field.element(int(coefficient), 1))
            element = term if element is None else element + term
        if element is not None:
            relations.append(element)
    quotient = parent.quotient(relations)
    actual_dim = int(quotient.dimension())
    if actual_dim != spec["expected_algebra_dimension"]:
        fail(f"algebra dimension {actual_dim} != expected "
             f"{spec['expected_algebra_dimension']}")
    simples = quotient.simple_modules()
    if len(simples) != spec["expected_simple_count"]:
        fail(f"simple count {len(simples)} != expected "
             f"{spec['expected_simple_count']}")
    algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
    return field, algebra, len(simples)


def build_module(field, algebra, spec: dict):
    actions = [
        (name, [[field.element(int(v), 1) for v in row] for row in matrix])
        for name, matrix in spec["actions"].items()
    ]
    module = algebra.right_module_over_path_algebra_with_dimensions(
        [int(v) for v in spec["dimension_vector"]], actions
    )
    if module is None:
        fail(f"module {spec.get('name','?')} does not satisfy the relations")
    return module


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    args = parser.parse_args()
    spec = json.loads(args.certificate.read_text())

    field, algebra, simple_count = build_algebra(spec)
    print(f"algebra verified: dimension "
          f"{spec['expected_algebra_dimension']}, {simple_count} simples")

    summands = []
    for module_spec in spec["modules"]:
        module = build_module(field, algebra, module_spec)
        if not module.is_indecomposable:
            fail(f"module {module_spec['name']} is decomposable")
        summands.append((module_spec["name"], module))
    for i in range(len(summands)):
        for j in range(i + 1, len(summands)):
            if summands[i][1].isomorphic_to(summands[j][1]):
                fail(f"summands {summands[i][0]} and {summands[j][0]} "
                     "are isomorphic")
    if len(summands) <= simple_count:
        fail(f"only {len(summands)} summands; need more than {simple_count}")
    print(f"{len(summands)} pairwise non-isomorphic indecomposable summands"
          f" > {simple_count} simples")

    for name, module in summands:
        closure_specs = spec["closures"][name]
        types = [build_module(field, algebra, t) for t in closure_specs]
        # closure property: summands of Omega(module) and Omega(type) in set
        def check_omega(source, label):
            syzygy = source.first_syzygy()
            if syzygy.is_zero:
                return
            for part in syzygy.decompose():
                if isomorphism_type_index(types, part) is None:
                    fail(f"closure of {name} misses a syzygy summand of "
                         f"{label} with dimension vector "
                         f"{tuple(part.dimension_vector)}")
        check_omega(module, name)
        for k, t in enumerate(types):
            check_omega(t, f"{name}:type{k}")
        # Ext-vanishing in all positive degrees against every summand
        for other_name, other in summands:
            if module.ext1(other).dimension != 0:
                fail(f"Ext^1({name},{other_name}) != 0")
            for k, t in enumerate(types):
                if t.ext1(other).dimension != 0:
                    fail(f"Ext^1({name}:type{k},{other_name}) != 0, "
                         f"so a higher Ext of {name} against {other_name} "
                         "is nonzero")
        print(f"summand {name}: closure of {len(types)} types verified, "
              "all positive-degree Ext vanish")

    print("WITNESS VERIFIED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
