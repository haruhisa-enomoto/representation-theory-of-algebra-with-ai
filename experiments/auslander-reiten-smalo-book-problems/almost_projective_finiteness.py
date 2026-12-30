"""Verify the P6 presentation criterion and finite-orbit tests.

QPA computes all modules, maps, covers, pullbacks, and splitting tests.
SymPy and the maintained constructible-set library do polynomial geometry.
The finite-field tensor census is deliberately separate from the theorem's
algebraically closed multiplicity inequality.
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
from lib.constructible_sets import BasicSet, dimension, intersect, nonzero_minors


def algebra(kind, field):
    if kind in ("one_arrow", "kronecker"):
        labels = ["x"] if kind == "one_arrow" else ["x", "y"]
        quiver = qpa.Quiver(["s", "t"], [("s", "t", x) for x in labels])
        return qpa.PathAlgebra(field, quiver).quotient([])
    if kind == "local_square_zero":
        return qpa.QuotientAlgebra.truncated(
            field, qpa.Quiver(["v"], [("v", "v", x) for x in ("x", "y")]), 2
        )
    if kind == "local_cubic":
        return qpa.QuotientAlgebra.truncated(
            field, qpa.Quiver(["v"], [("v", "v", "x")]), 3
        )
    if kind == "fork_dual_numbers":
        path = qpa.PathAlgebra(field, qpa.Quiver(
            ["i", "j", "v"], [("i", "v", "a"), ("j", "v", "b"), ("v", "v", "x")]
        ))
        return path.quotient([path.generator("x").pow(2)])
    raise ValueError(kind)


def flatten(morphism):
    return [matrix[i][j]
            for matrix, a, b in zip(morphism.vertex_matrices,
                                    morphism.source.dimension_vector,
                                    morphism.range.dimension_vector)
            for i in range(a) for j in range(b)]


def rational_vector(morphism):
    return sp.Matrix([sp.Rational(int(x.numerator), int(x.denominator))
                      for x in flatten(morphism)])


def qpa_almost_projective(module):
    """Check the literal book definition on every proper submodule."""
    cover = module.projective_cover()
    if cover.is_isomorphism:
        return False, 0
    checked = 0
    result = True
    for inclusion in module.all_submodules().flattened:
        # The restriction over zero splits tautologically; QPA's predicate
        # reports False for this zero-target edge, so do not query it.
        if inclusion.source.dimension in (0, module.dimension):
            continue
        restriction, _ = cover.pull_back_with(inclusion)
        assert restriction.range.dimension == inclusion.source.dimension
        checked += 1
        if not restriction.is_split_epimorphism:
            result = False
    return result, checked


def symbolic_slice(kind):
    A = algebra(kind, qpa.Field.rational())
    projectives = A.indecomposable_projectives()
    if kind == "fork_dual_numbers":
        P = qpa.MatrixModule.direct_sum(projectives[:2])
        K = projectives[2]
        projections = P.direct_sum_projections()
    else:
        P = projectives[0]
        K = P.radical() if kind == "local_cubic" else A.simple_modules()[-1]
        projections = [P.identity()]
    basis = K.hom_basis_to(P)
    variables = sp.symbols(f"z0:{len(basis)}")
    generic = sum((z * rational_vector(f) for z, f in zip(variables, basis)),
                  sp.zeros(len(flatten(basis[0])), 1))
    # K is simple, or is the indecomposable radical of each chosen P_i.
    # The split-monomorphism condition here is exactly injectivity of
    # each component K -> P_i; for the fork both components are required.
    good = [BasicSet()]
    for projection in projections:
        projected = sum((z * rational_vector(f.compose(projection))
                         for z, f in zip(variables, basis)),
                        sp.zeros(len(flatten(basis[0].compose(projection))), 1))
        vertex_blocks, offset = [], 0
        for a, b in zip(K.dimension_vector, projection.range.dimension_vector):
            vertex_blocks.append(sp.Matrix(a, b, list(projected[offset:offset + a * b, 0])))
            offset += a * b
        full_matrix = sp.diag(*vertex_blocks)
        good = intersect(good, [BasicSet((), minor)
                               for minor in nonzero_minors(full_matrix, K.dimension)], variables)
    end_K, end_P = K.hom_basis_to(K), P.hom_basis_to(P)
    columns = []
    for u in end_K:
        columns.append(sum((-z * rational_vector(u.compose(f))
                            for z, f in zip(variables, basis)), sp.zeros(generic.rows, 1)))
    for v in end_P:
        columns.append(sum((z * rational_vector(f.compose(v))
                            for z, f in zip(variables, basis)), sp.zeros(generic.rows, 1)))
    action = sp.Matrix.hstack(*columns)
    strata = []
    for rank in range(min(action.shape) + 1):
        rank_locus = [BasicSet(tuple(nonzero_minors(action, rank + 1)), minor)
                      for minor in nonzero_minors(action, rank)]
        locus = intersect(good, rank_locus, variables)
        dim = dimension(locus, variables)
        if dim >= 0:
            strata.append({"orbit_dimension": rank, "stratum_dimension": dim})
    expected = {
        "one_arrow": [(1, 1)], "kronecker": [(1, 2)],
        "local_square_zero": [(1, 2)], "local_cubic": [(2, 2)],
        "fork_dual_numbers": [(3, 4)],
    }[kind]
    assert [(s["orbit_dimension"], s["stratum_dimension"]) for s in strata] == expected, (kind, strata)
    return {"algebra": kind, "algebra_dimension": int(A.dimension()),
            "kernel_dimension_vector": K.dimension_vector,
            "cover_dimension_vector": P.dimension_vector,
            "hom_dimension": len(basis), "group_dimension": len(end_K) + len(end_P),
            "good_locus": [{"equations": [str(x) for x in c.equations],
                            "nonzero": str(c.nonzero)} for c in good],
            "action_matrix": [[str(x) for x in row] for row in action.tolist()],
            "strata": strata,
            "finitely_many_orbits": all(s["stratum_dimension"] <= s["orbit_dimension"]
                                        for s in strata)}


def tensor_census(kind, a, b):
    field = qpa.Field.prime(2)
    A = algebra(kind, field)
    P0, X = A.indecomposable_projectives()[0], A.simple_modules()[-1]
    elementary = X.hom_basis_to(P0)
    assert len(elementary) == 2
    K, P = qpa.MatrixModule.direct_sum([X] * a), qpa.MatrixModule.direct_sum([P0] * b)
    kp, pi = K.direct_sum_projections(), P.direct_sum_inclusions()
    positions = list(product(range(b), range(a), range(2)))
    basis = [kp[column].compose(elementary[t]).compose(pi[row]) for row, column, t in positions]
    nonzero_a = [v for v in product(range(2), repeat=a) if any(v)]
    nonzero_b = [u for u in product(range(2), repeat=b) if any(u)]
    rows = []
    for coefficients in product(range(2), repeat=len(basis)):
        f = basis[0].scale(field.element(0))
        for c, h in zip(coefficients, basis):
            if c:
                f = f + h
        nonsingular = all(any(sum(c * u[i] * v[j]
                                 for c, (i, j, t) in zip(coefficients, positions) if t == h) % 2
                             for h in range(2)) for u in nonzero_b for v in nonzero_a)
        injective = f.kernel().is_zero
        if not injective:
            assert not nonsingular
            rows.append({"coefficients": coefficients, "injective": False,
                         "nonsingular_bilinear": False})
            continue
        C = f.cokernel()
        actual, submodules = qpa_almost_projective(C)
        assert actual == nonsingular, (kind, a, b, coefficients)
        if actual:
            assert C.is_indecomposable
        rows.append({"coefficients": coefficients, "injective": True,
                     "nonsingular_bilinear": nonsingular, "almost_projective": actual,
                     "proper_submodules_checked": submodules,
                     "cokernel_dimension_vector": C.dimension_vector})
    summary = {"algebra": kind, "a": a, "b": b, "maps": len(rows),
               "monomorphisms": sum(r["injective"] for r in rows),
               "almost_projective_maps": sum(r["nonsingular_bilinear"] for r in rows),
               "proper_submodules_checked": sum(r.get("proper_submodules_checked", 0) for r in rows)}
    if (a, b) == (2, 2):
        assert summary["almost_projective_maps"] == 12
    return {**summary, "rows": rows}


def polynomial_multiplication_check():
    """A 2 by 2 coefficient block with three independent irreducible maps."""
    u0, u1, v0, v1 = sp.symbols("u0 u1 v0 v1")
    values = (u0 * v0, u0 * v1 + u1 * v0, u1 * v1)
    variables = (u0, u1, v0, v1)
    bad = [BasicSet(values, u * v) for u in (u0, u1) for v in (v0, v1)]
    assert dimension(bad, variables) == -1
    return {"a": 2, "b": 2, "m": 3, "zero_divisor_locus_dimension_over_C": -1}


def fork_family_check():
    A = algebra("fork_dual_numbers", qpa.Field.prime(3))
    modules, rows = [], []
    for t in range(3):
        M = A.module_from_integer_matrices(
            [1, 1, 2], [("a", [[1, 0]]), ("b", [[1, t]]), ("x", [[0, 1], [0, 0]])]
        )
        actual, checked = qpa_almost_projective(M)
        assert actual
        assert all(not M.isomorphic_to(N) for N in modules)
        modules.append(M)
        kernel = M.projective_cover().kernel()
        assert kernel.isomorphic_to(A.indecomposable_projectives()[2])
        assert len(M.hom_basis_to(M)) == 1
        rows.append({"t": t, "almost_projective": actual,
                     "nonzero_proper_submodules_checked": checked,
                     "endomorphism_dimension": 1, "kernel_dimension_vector": kernel.dimension_vector})
    return {"field": "F_3", "pairwise_nonisomorphic": True, "rows": rows}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    symbolic = [symbolic_slice(k) for k in
                ("one_arrow", "kronecker", "local_square_zero", "local_cubic", "fork_dual_numbers")]
    finite = []
    for kind in ("kronecker", "local_square_zero"):
        for a, b in ((1, 1), (1, 2), (2, 1), (2, 2)):
            row = tensor_census(kind, a, b)
            print(json.dumps({k: v for k, v in row.items() if k != "rows"}), flush=True)
            finite.append(row)
    data = {"date": datetime.now().astimezone().isoformat(timespec="seconds"),
            "qpa_version": version("qpa-rust"), "sympy_version": sp.__version__,
            "fields": {"symbolic": "QQ with algebraic-closure semantics over C",
                       "modules": "F_2 tensor censuses; F_3 explicit fork family"},
            "module_side": "QPA right modules, hence left modules over the opposite algebra",
            "conventions": "paths in traversal order; row-vector action matrices",
            "symbolic_orbit_tests": symbolic,
            "polynomial_multiplication": polynomial_multiplication_check(),
            "fork_family": fork_family_check(),
            "finite_censuses": finite}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(data, indent=2) + "\n")
    print(json.dumps({"maps_checked": sum(r["maps"] for r in finite),
                      "monomorphisms": sum(r["monomorphisms"] for r in finite),
                      "proper_submodules_checked": sum(r["proper_submodules_checked"] for r in finite),
                      "output": str(args.output)}, indent=2))


if __name__ == "__main__":
    main()
