#!/usr/bin/env python3
"""P-64: the Ringel--Zhang witness over a field of finite multiplicative order.

Ringel--Zhang's theorem (arXiv:1808.01809v2, statement at source line 211)
needs ``o(q) = infinity``.  Over a prime field ``GF(p)`` every ``q`` in
``GF(p)^*`` has finite order ``m``, so the parameter shift ``Omega M(alpha) =
M(q*alpha)`` closes after ``m`` steps and every ``M(alpha)`` is
``Omega``-periodic.  A periodic module with vanishing ``Ext^1(-,A)`` along one
period is Gorenstein-projective, so the finite check below is COMPLETE in all
degrees, not a prefix.

For every prime ``p`` and every ``q, alpha`` in ``GF(p)^*`` the script reports
the period, whether the module is semi-Gorenstein-projective, and whether the
biduality map is injective.  The prediction under test: no ``M(alpha)`` is
semi-Gorenstein-projective and non-torsionless.
"""

from __future__ import annotations

import argparse
import json
import platform
import sys
from importlib.metadata import version
from pathlib import Path

import qpa


def build_opposite(field: qpa.Field, q_scalar: qpa.Scalar) -> qpa.QuotientAlgebra:
    """Return ``Lambda(q)^op`` with the reversed quadratic relations."""

    parent = qpa.PathAlgebra(
        field,
        qpa.Quiver(["v"], [("v", "v", name) for name in ("x", "y", "z")]),
    )
    x = parent.generator("x")
    y = parent.generator("y")
    z = parent.generator("z")
    return parent.quotient(
        [
            x * x,
            y * y,
            z * z,
            z * y,
            y * x + (x * y).scale_left(q_scalar),
            x * z - z * x,
            y * z - z * x,
        ]
    )


def module_of(algebra, qpa_algebra, alpha_scalar) -> qpa.MatrixModule:
    field = algebra.field
    zero = field.element(0)
    one = field.element(1)
    module = qpa_algebra.right_module_over_path_algebra_with_dimensions(
        [3],
        [
            ("x", [[zero, alpha_scalar, zero], [zero, zero, zero], [zero, zero, zero]]),
            ("y", [[zero, one, zero], [zero, zero, zero], [zero, zero, zero]]),
            ("z", [[zero, zero, one], [zero, zero, zero], [zero, zero, zero]]),
        ],
    )
    if module is None:
        raise RuntimeError("QPA rejected the checked M(alpha) matrices")
    return module


def multiplicative_order(value: int, prime: int) -> int:
    order = 1
    current = value % prime
    while current != 1:
        current = (current * value) % prime
        order += 1
    return order


def analyse_prime(prime: int, max_steps: int, dimension_cap: int) -> dict[str, object]:
    field = qpa.Field.prime(prime)
    rows: list[dict[str, object]] = []
    for q in range(1, prime):
        algebra = build_opposite(field, field.element(q))
        if algebra.dimension() != "6":
            raise RuntimeError(f"Lambda({q})^op over GF({prime}) was not 6-dimensional")
        qpa_algebra = qpa.QuiverAlgebra.from_quotient_algebra(algebra)
        regular = algebra.indecomposable_projectives()[0]
        order = multiplicative_order(q, prime)
        for alpha in range(1, prime):
            module = module_of(algebra, qpa_algebra, field.element(alpha))
            if module.dimension != 3:
                raise RuntimeError("M(alpha) was not three-dimensional")

            # syzygy orbit, until it repeats, exceeds the cap, or runs out of steps
            orbit = [module]
            period = None
            preperiod = None
            capped = False
            current = module
            ext1 = [module.ext1(regular).dimension]
            for step in range(1, max_steps + 1):
                current = current.first_syzygy()
                match = next(
                    (j for j, seen in enumerate(orbit) if seen.isomorphic_to(current)),
                    None,
                )
                orbit.append(current)
                if match is not None:
                    period = step - match
                    preperiod = match
                    break
                if current.dimension > dimension_cap:
                    capped = True
                    break
                ext1.append(current.ext1(regular).dimension)

            if any(value != 0 for value in ext1):
                semi_gp = "no"
            elif period is not None:
                semi_gp = "yes"
            else:
                semi_gp = "undetermined"
            evaluation = module.identity_to_double_star()
            kernel_dimension = evaluation.kernel().dimension
            rows.append(
                {
                    "prime": prime,
                    "q": q,
                    "order_of_q": order,
                    "alpha": alpha,
                    "alpha_in_q_powers": any(
                        pow(q, e, prime) == alpha for e in range(order)
                    ),
                    "syzygy_dimensions": [entry.dimension for entry in orbit],
                    "period": period,
                    "preperiod": preperiod,
                    "dimension_capped": capped,
                    "ext1_along_orbit": ext1,
                    "semi_gorenstein_projective": semi_gp,
                    "biduality_kernel_dimension": kernel_dimension,
                    "torsionless": kernel_dimension == 0,
                    "gorenstein_projective": semi_gp == "yes" and kernel_dimension == 0,
                    "witness": semi_gp == "yes" and kernel_dimension != 0,
                }
            )
    return {
        "prime": prime,
        "cases": len(rows),
        "witnesses": sum(1 for row in rows if row["witness"]),
        "undetermined": sum(
            1 for row in rows if row["semi_gorenstein_projective"] == "undetermined"
        ),
        "rows": rows,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--primes", type=int, nargs="+", default=[2, 3, 5, 7])
    parser.add_argument("--max-steps", type=int, default=12)
    parser.add_argument("--dimension-cap", type=int, default=48)
    parser.add_argument("--out", type=Path, required=True)
    arguments = parser.parse_args()

    results = []
    for prime in arguments.primes:
        result = analyse_prime(prime, arguments.max_steps, arguments.dimension_cap)
        results.append(result)
        print(
            f"[GF({prime})] cases={result['cases']} witnesses={result['witnesses']} "
            f"undetermined={result['undetermined']}",
            flush=True,
        )
        for row in result["rows"]:
            print(
                f"  q={row['q']} (order {row['order_of_q']}) alpha={row['alpha']}: "
                f"period={row['period']} preperiod={row['preperiod']} "
                f"dims={row['syzygy_dimensions']} ext1={row['ext1_along_orbit']} "
                f"semiGP={row['semi_gorenstein_projective']} "
                f"ker(phi)={row['biduality_kernel_dimension']}",
                flush=True,
            )

    payload = {
        "schema_version": 1,
        "engine": {
            "package": "qpa-rust",
            "version": version("qpa-rust"),
            "python": platform.python_version(),
        },
        "scope": {
            "algebra": "Lambda(q)=k<x,y,z>/(x^2,y^2,z^2,yz,xy+q*yx,zx-xz,zy-xz)",
            "fields": [f"GF({prime})" for prime in arguments.primes],
            "parameters": "every q and every alpha in GF(p)^*",
            "modules": "the three-dimensional M(alpha) of Ringel--Zhang 6.1",
            "completeness": (
                "the Ext^1 check runs over a full syzygy period, so a periodic "
                "orbit with vanishing Ext^1 is semi-Gorenstein-projective in "
                "every degree"
            ),
        },
        "results": results,
        "total_witnesses": sum(result["witnesses"] for result in results),
    }
    arguments.out.parent.mkdir(parents=True, exist_ok=True)
    arguments.out.write_text(json.dumps(payload, indent=2) + "\n")
    print(f"total witnesses: {payload['total_witnesses']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
