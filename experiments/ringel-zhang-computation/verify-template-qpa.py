#!/usr/bin/env python3
"""Verify a finite prefix of the Ringel--Zhang semi-Gorenstein template.

The computation uses QPA's Python binding for the quotient algebra, checked
matrix modules, projective covers, syzygies, Ext^1, Hom spaces, algebra dual,
double dual, decomposition, and isomorphism tests.  It does not turn a finite
prefix into an all-degree proof; the parameter-shift argument in the paper is
the source of the unrestricted statement.
"""

from __future__ import annotations

import argparse
import json
import platform
import sys
from fractions import Fraction
from importlib.metadata import version
from pathlib import Path

import qpa


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPOSITORY_ROOT))

from lib.ringel_zhang_qpa import (  # noqa: E402
    build_ringel_zhang_template,
    common_kernel_dimension_to_regular,
    fraction_text,
)


DEFAULT_OUTPUT = Path(
    "data/ringel-zhang-computation/ringel-zhang-q2-depth12-qpa.json"
)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def pairwise_nonisomorphic(modules: list[qpa.MatrixModule]) -> bool:
    return all(
        not modules[left].isomorphic_to(modules[right])
        for left in range(len(modules))
        for right in range(left + 1, len(modules))
    )


def verify(q: Fraction, depth: int) -> dict[str, object]:
    if depth < 1:
        raise ValueError("depth must be positive")
    if q in (Fraction(-1), Fraction(0), Fraction(1)):
        raise ValueError(
            "over Q the selected q must avoid -1, 0, and 1; then q has infinite multiplicative order"
        )

    template = build_ringel_zhang_template(q)
    require(template.algebra.dimension() == "6", "Lambda(q)^op did not have dimension 6")
    regular = template.regular_module()
    require(regular.dimension == 6, "the regular module did not have dimension 6")

    module = template.module(q)
    require(module.dimension == 3, "M(q) did not have dimension 3")
    require(module.is_indecomposable is True, "M(q) was not certified indecomposable")

    evaluation = module.identity_to_double_star()
    hom_dimension, common_kernel_dimension = common_kernel_dimension_to_regular(
        module, regular
    )
    algebra_dual = module.star()
    double_star = algebra_dual.star()
    syzygy_m1 = template.module(1).first_syzygy()
    simple = template.algebra.simple_modules()[0]
    explicit_double_star_sum = type(module).direct_sum(
        [evaluation.image_module(), simple]
    )
    require(explicit_double_star_sum is not None, "failed to form the explicit 2+1 direct sum")

    require(hom_dimension == 3, "expected dim Hom(M(q),Lambda(q))=3")
    require(common_kernel_dimension == 1, "expected a one-dimensional common Hom kernel")
    require(not evaluation.is_injective, "the evaluation map unexpectedly became injective")
    require(evaluation.kernel().dimension == 1, "expected a one-dimensional evaluation kernel")
    require(evaluation.image_module().dimension == 2, "expected a two-dimensional evaluation image")
    require(double_star.dimension == 3, "expected dim M(q)**=3")
    require(
        double_star.isomorphic_to(explicit_double_star_sum),
        "expected M(q)** to split as the evaluation image plus the simple module",
    )
    require(
        double_star.isomorphic_to(syzygy_m1),
        "expected M(q)** to be isomorphic to Omega M(1)",
    )

    left_rows: list[dict[str, object]] = []
    left_prefix: list[qpa.MatrixModule] = []
    current = module
    for ext_degree in range(1, depth + 1):
        expected_alpha = q**ext_degree
        expected = template.module(expected_alpha)
        require(
            current.isomorphic_to(expected),
            f"Omega^{ext_degree - 1} M(q) did not match M(q^{ext_degree})",
        )
        require(current.dimension == 3, "a left-orbit syzygy changed dimension")
        require(current.is_indecomposable is True, "a left-orbit syzygy decomposed")
        ext1_dimension = current.ext1(regular).dimension
        require(ext1_dimension == 0, f"Ext^{ext_degree}(M(q),Lambda(q)) did not vanish")

        next_syzygy = current.first_syzygy()
        next_expected_alpha = q ** (ext_degree + 1)
        next_expected = template.module(next_expected_alpha)
        require(
            next_syzygy.isomorphic_to(next_expected),
            f"Omega M(q^{ext_degree}) did not match M(q^{ext_degree + 1})",
        )
        left_prefix.append(current)
        left_rows.append(
            {
                "ext_degree": ext_degree,
                "syzygy_degree": ext_degree - 1,
                "expected_alpha": fraction_text(expected_alpha),
                "dimension": current.dimension,
                "indecomposable": True,
                "ext1_to_regular_dimension": ext1_dimension,
                "next_syzygy_expected_alpha": fraction_text(next_expected_alpha),
                "next_syzygy_matches": True,
            }
        )
        current = next_syzygy
    left_prefix.append(current)
    left_pairwise_distinct = pairwise_nonisomorphic(left_prefix)
    require(left_pairwise_distinct, "the tested left parameter orbit repeated")

    dual_regular = regular.star()
    require(dual_regular.dimension == 6, "the opposite regular module had wrong dimension")
    require(dual_regular.is_projective, "the opposite regular module was not projective")
    dual_rows: list[dict[str, object]] = []
    dual_prefix: list[qpa.MatrixModule] = []
    current = algebra_dual
    for ext_degree in range(1, depth + 1):
        expected_source_alpha = q ** (2 - ext_degree)
        expected = template.module(expected_source_alpha).star()
        require(
            current.isomorphic_to(expected),
            f"dual syzygy {ext_degree - 1} did not match M(q^{2 - ext_degree})*",
        )
        require(current.dimension == 3, "an algebra-dual syzygy changed dimension")
        require(current.is_indecomposable is True, "an algebra-dual syzygy decomposed")
        ext1_dimension = current.ext1(dual_regular).dimension
        require(
            ext1_dimension == 0,
            f"Ext^{ext_degree}(M(q)*,Lambda(q)_right) did not vanish",
        )

        next_syzygy = current.first_syzygy()
        next_source_alpha = q ** (1 - ext_degree)
        next_expected = template.module(next_source_alpha).star()
        require(
            next_syzygy.isomorphic_to(next_expected),
            f"next dual syzygy did not match M(q^{1 - ext_degree})*",
        )
        dual_prefix.append(current)
        dual_rows.append(
            {
                "ext_degree": ext_degree,
                "syzygy_degree": ext_degree - 1,
                "expected_as_algebra_dual_of_M_alpha": fraction_text(
                    expected_source_alpha
                ),
                "dimension": current.dimension,
                "indecomposable": True,
                "ext1_to_regular_dimension": ext1_dimension,
                "next_expected_as_algebra_dual_of_M_alpha": fraction_text(
                    next_source_alpha
                ),
                "next_syzygy_matches": True,
            }
        )
        current = next_syzygy
    dual_prefix.append(current)
    dual_pairwise_distinct = pairwise_nonisomorphic(dual_prefix)
    require(dual_pairwise_distinct, "the tested algebra-dual orbit repeated")

    return {
        "schema_version": 1,
        "engine": {
            "name": "qpa Python binding to the source-faithful Rust QPA port",
            "package": "qpa-rust",
            "version": version("qpa-rust"),
            "python": platform.python_version(),
        },
        "scope": {
            "field": "Q",
            "q": fraction_text(q),
            "q_has_infinite_multiplicative_order_in_Q": True,
            "ext_degrees_checked_on_each_side": [1, depth],
            "module_side_in_paper": "finitely generated left Lambda(q)-modules",
            "qpa_encoding": "right modules over Lambda(q)^op",
            "nondeterminism": "none",
        },
        "presentation": {
            "paper": "Lambda(q)=Q<x,y,z>/(x^2,y^2,z^2,yz,xy+q*yx,zx-xz,zy-xz)",
            "qpa_opposite": "Q<x,y,z>/(x^2,y^2,z^2,zy,yx+q*xy,xz-zx,yz-zx)",
            "algebra_dimension": 6,
            "regular_module_dimension": 6,
        },
        "M_q": {
            "dimension": module.dimension,
            "indecomposable": True,
            "hom_to_regular_dimension": hom_dimension,
            "common_kernel_of_hom_to_regular_dimension": common_kernel_dimension,
            "evaluation_to_double_star_injective": False,
            "evaluation_kernel_dimension": evaluation.kernel().dimension,
            "evaluation_image_dimension": evaluation.image_module().dimension,
            "algebra_dual_dimension": algebra_dual.dimension,
            "algebra_dual_indecomposable": algebra_dual.is_indecomposable,
            "double_star_dimension": double_star.dimension,
            "double_star_decomposable": True,
            "double_star_explicit_summand_dimensions": [2, 1],
            "double_star_isomorphic_to_evaluation_image_plus_simple": True,
            "double_star_isomorphic_to_syzygy_M_1": True,
        },
        "left_semi_gorenstein_prefix": {
            "rows": left_rows,
            "tested_syzygies_pairwise_nonisomorphic": left_pairwise_distinct,
        },
        "algebra_dual_semi_gorenstein_prefix": {
            "rows": dual_rows,
            "tested_syzygies_pairwise_nonisomorphic": dual_pairwise_distinct,
        },
        "interpretation": {
            "verified_computationally": (
                "the presentation, module structure, non-torsionless witness, and both Ext-vanishing "
                f"prefixes in degrees 1..{depth} for q={fraction_text(q)} over Q"
            ),
            "not_verified_by_finite_computation": (
                "all-degree semi-Gorenstein-projectivity; its unrestricted proof uses the exact "
                "parameter-shift sequences in Ringel--Zhang"
            ),
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--q-numerator", type=int, default=2)
    parser.add_argument("--q-denominator", type=int, default=1)
    parser.add_argument("--depth", type=int, default=12)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()

    q = Fraction(args.q_numerator, args.q_denominator)
    result = verify(q, args.depth)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    print(
        f"verified Ringel--Zhang template over Q with q={fraction_text(q)} "
        f"through Ext degree {args.depth} on both sides; wrote {args.output}"
    )


if __name__ == "__main__":
    main()
