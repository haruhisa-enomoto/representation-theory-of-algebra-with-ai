#!/usr/bin/env python3
"""Classify endomorphism algebras built from the Ringel--Zhang orbit."""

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

from lib.ar_map_qpa import classify_with_periodicity  # noqa: E402
from lib.ringel_zhang_qpa import (  # noqa: E402
    build_ringel_zhang_template,
    fraction_text,
)


def parse_exponents(encoded: str) -> list[int]:
    values = [int(value) for value in encoded.split(",") if value]
    if not values:
        raise argparse.ArgumentTypeError("at least one exponent is required")
    if len(values) != len(set(values)):
        raise argparse.ArgumentTypeError("exponents must be distinct")
    return values


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--q-numerator", type=int, default=2)
    parser.add_argument("--q-denominator", type=int, default=1)
    parser.add_argument(
        "--exponents",
        type=parse_exponents,
        default=parse_exponents("1"),
        help="comma-separated n selecting the modules M(q^n)",
    )
    parser.add_argument(
        "--algebra-dual",
        action="store_true",
        help="use the right-Lambda(q) modules M(q^n)* instead",
    )
    parser.add_argument(
        "--include-injective-cogenerator",
        action="store_true",
        help="also include the indecomposable injective right module",
    )
    parser.add_argument("--conversion-bound", type=int, default=8)
    parser.add_argument("--resolution-bound", type=int, default=2)
    parser.add_argument("--periodicity-bound", type=int, default=2)
    parser.add_argument("--summand-class-bound", type=int, default=64)
    parser.add_argument(
        "--diagnostic-depth",
        type=int,
        help="record injective syzygy dimension vectors instead of classifying",
    )
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    q = Fraction(args.q_numerator, args.q_denominator)
    if q in (Fraction(-1), Fraction(0), Fraction(1)):
        parser.error("over Q, q must avoid -1, 0, and 1")
    if args.algebra_dual and args.include_injective_cogenerator:
        parser.error(
            "the injective-cogenerator option currently uses the Lambda(q)^op side"
        )
    for name in (
        "conversion_bound",
        "resolution_bound",
        "periodicity_bound",
        "summand_class_bound",
    ):
        if getattr(args, name) <= 0:
            parser.error(f"--{name.replace('_', '-')} must be positive")
    if args.diagnostic_depth is not None and args.diagnostic_depth < 0:
        parser.error("--diagnostic-depth must be nonnegative")

    template = build_ringel_zhang_template(q)
    regular = template.regular_module()
    orbit_modules = [template.module(q**exponent) for exponent in args.exponents]
    injective_summands: list[qpa.MatrixModule] = []
    if args.include_injective_cogenerator:
        injective_summands = template.algebra.indecomposable_injectives()
        if len(injective_summands) != 1:
            raise RuntimeError(
                "expected one indecomposable injective over the local algebra"
            )
    if args.algebra_dual:
        regular = regular.star()
        orbit_modules = [module.star() for module in orbit_modules]
    converted = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(
        [regular, *injective_summands, *orbit_modules], args.conversion_bound
    )
    if converted.relations_may_be_incomplete:
        raise RuntimeError(
            "endomorphism-algebra relations may be incomplete at conversion "
            f"bound {args.conversion_bound}"
        )
    classification = None
    diagnostic_rows: list[dict[str, object]] | None = None
    diagnostic_one_gorenstein_gate: bool | None = None
    if args.diagnostic_depth is None:
        classification = classify_with_periodicity(
            converted.algebra,
            args.resolution_bound,
            args.periodicity_bound,
        )
    else:
        concrete = converted.algebra.quotient_algebra
        if concrete is None:
            raise RuntimeError("expected a quotient endomorphism algebra")
        injectives = concrete.indecomposable_injectives()
        diagnostic_one_gorenstein_gate = all(
            injective.projective_cover().source.is_injective
            for injective in injectives
        )
        diagnostic_rows = []
        for injective_index, injective in enumerate(
            injectives, start=1
        ):
            current = injective
            syzygies: list[dict[str, object]] = []
            for degree in range(args.diagnostic_depth + 1):
                syzygies.append(
                    {
                        "degree": degree,
                        "dimension": current.dimension,
                        "dimension_vector": current.dimension_vector,
                        "top_dimension_vector": current.top().dimension_vector,
                        "projective": current.is_projective,
                    }
                )
                if current.is_projective or degree == args.diagnostic_depth:
                    break
                current = current.first_syzygy()
            diagnostic_rows.append(
                {"injective": injective_index, "syzygies": syzygies}
            )
    payload = {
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
            "module_side": (
                "right modules over Lambda(q) obtained by algebra duality"
                if args.algebra_dual
                else "right modules over Lambda(q)^op"
            ),
            "algebra_dual_family": args.algebra_dual,
            "injective_cogenerator_included": args.include_injective_cogenerator,
            "selected_exponents": args.exponents,
            "selected_parameters": [
                fraction_text(q**exponent) for exponent in args.exponents
            ],
        },
        "endomorphism_algebra": {
            "vertices": converted.quiver.number_of_vertices,
            "conversion_bound": converted.search_bound,
            "final_relation_search_length": converted.final_search_length,
            "relations_certified_complete": True,
        },
        "classifier_bounds": {
            "resolution": args.resolution_bound,
            "periodicity": args.periodicity_bound,
            "syzygy_summand_classes": "not used over Q",
        },
    }
    if classification is not None:
        payload["classification"] = {
            "status": classification.name,
            "detail": classification.detail,
        }
    if diagnostic_rows is not None:
        payload["one_gorenstein_projective_cover_gate"] = (
            diagnostic_one_gorenstein_gate
        )
        payload["injective_syzygy_diagnostics"] = diagnostic_rows
    encoded = json.dumps(payload, indent=2, sort_keys=True) + "\n"
    if args.output is not None:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(encoded, encoding="utf-8")
    print(encoded, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
