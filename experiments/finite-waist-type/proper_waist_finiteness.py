"""Check P9's constructible waist loci and finite-orbit dimension test.

The symbolic computations cover all representations of dimension (1,1)
of the one-arrow and two-arrow quivers over C, with a framed simple waist
at either vertex. QPA separately checks every such representation over F_3
using its complete submodule lattice. The one-arrow case is a full positive
P9 example because the exact projective/injective length bound is 2.
The two-arrow case has an infinite-family witness already in length 2.
"""

from __future__ import annotations

import argparse
from datetime import datetime
from importlib.metadata import version
from itertools import product
import json
from pathlib import Path
import sys

import qpa
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from lib.constructible_sets import (  # noqa: E402
    BasicSet, complement, dimension, intersect, nonzero_minors, project, rank_increases,
)


def waist_locus(arrow_count, waist_vertex):
    arrows = sp.symbols(f"a0:{arrow_count}")
    t, u, v = sp.symbols("t u v")
    parameters = arrows + (t,)
    variables = parameters + (u, v)
    vector = sp.Matrix([u, v])
    waist = sp.Matrix([t, 0] if waist_vertex == 0 else [0, t])
    matrices = [sp.Matrix([[0, 0], [a, 0]]) for a in arrows]
    cyclic = sp.Matrix.hstack(sp.Matrix([u, 0]), sp.Matrix([0, v]),
                             *(matrix * vector for matrix in matrices))
    stable_equations = tuple(a * t for a in arrows) if waist_vertex == 0 else ()
    candidate = [BasicSet(stable_equations, t)]
    outside = [BasicSet((), minor) for minor in nonzero_minors(waist.row_join(vector), 2)]
    misses_waist = rank_increases(cyclic, waist, variables)
    bad = intersect(intersect(candidate, outside, variables), misses_waist, variables)
    bad_parameters = project(bad, variables, (v, u))
    good = intersect(candidate, complement(bad_parameters, parameters), parameters)
    return parameters, good


def holds_mod_three(clauses, substitution):
    def nonzero(value):
        numerator, denominator = sp.fraction(sp.cancel(value.subs(substitution)))
        assert int(denominator) % 3
        return int(numerator) % 3 != 0
    return any(all(not nonzero(f) for f in c.equations) and nonzero(c.nonzero) for c in clauses)


def qpa_waists(module):
    inclusions = module.all_submodules().flattened
    waists = []
    for candidate in inclusions:
        if candidate.source.dimension in (0, module.dimension):
            continue
        if all(candidate.lift_inclusion(other) is not None or
               other.lift_inclusion(candidate) is not None for other in inclusions):
            waists.append(candidate.source.dimension_vector)
    return waists, len(inclusions)


def run_case(arrow_count):
    labels = [f"a{i}" for i in range(arrow_count)]
    quiver = qpa.Quiver(["s", "t"], [("s", "t", a) for a in labels])
    rational = qpa.PathAlgebra(qpa.Field.rational(), quiver).quotient([])
    algebra = qpa.PathAlgebra(qpa.Field.prime(3), quiver).quotient([])
    projective_max = max(p.dimension for p in rational.indecomposable_projectives())
    injective_max = max(e.dimension for e in rational.indecomposable_injectives())
    rows, loci = [], []
    for vertex in (0, 1):
        parameters, clauses = waist_locus(arrow_count, vertex)
        locus_dimension = dimension(clauses, parameters)
        assert locus_dimension == (-1 if vertex == 0 else arrow_count + 1)
        loci.append((parameters, clauses))
        rows.append({"waist_vertex": vertex, "dimension": locus_dimension,
                     "clauses": [{"equations": [str(f) for f in c.equations],
                                  "nonzero": str(c.nonzero)} for c in clauses]})
    checks = []
    for coefficients in product(range(3), repeat=arrow_count):
        module = algebra.module_from_integer_matrices([1, 1],
                                                     [(a, [[c]]) for a, c in zip(labels, coefficients)])
        waists, submodule_count = qpa_waists(module)
        predicted = []
        for vertex, (parameters, clauses) in enumerate(loci):
            substitution = dict(zip(parameters, coefficients + (1,)))
            if holds_mod_three(clauses, substitution):
                predicted.append([1, 0] if vertex == 0 else [0, 1])
        assert sorted(waists) == sorted(predicted)
        end = len(module.hom_basis_to(module))
        assert end == (1 if any(coefficients) else 2)
        checks.append({"coefficients": coefficients, "waists": waists,
                       "submodules": submodule_count, "endomorphism_dimension": end})
    # The other total-length-two dimension vectors are semisimple.
    for dimensions in ([2, 0], [0, 2]):
        module = algebra.module_from_integer_matrices(dimensions, [])
        waists, _ = qpa_waists(module)
        assert waists == []
    return {"arrows": arrow_count, "projective_max_Q": projective_max,
            "injective_max_Q": injective_max, "length_bound": projective_max + injective_max - 2,
            "framed_group_dimension": 3, "endomorphism_dimension_on_nonempty_waist_locus": 1,
            "orbit_dimension": 2, "waist_locus_dimension": arrow_count + 1,
            "finite_waist_type_over_C": arrow_count == 1, "loci": rows, "qpa_checks": checks}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    rows = [run_case(count) for count in (1, 2)]
    data = {"date": datetime.now().astimezone().isoformat(timespec="seconds"),
            "qpa_version": version("qpa-rust"), "sympy_version": sp.__version__,
            "symbolic_field": "QQ, with constructible-set semantics over C",
            "module_field": "F_3; length bounds also computed over QQ",
            "module_side": "QPA right modules; equivalent to left modules over the opposite",
            "paths": "traversal order, row-vector actions",
            "qpa_matrix_modules": sum(len(row["qpa_checks"]) + 2 for row in rows), "examples": rows}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(data, indent=2) + "\n")
    print(json.dumps({key: value for key, value in data.items() if key != "examples"}, indent=2))
    for row in rows:
        print(json.dumps({key: value for key, value in row.items() if key not in ("loci", "qpa_checks")}))


if __name__ == "__main__":
    main()
