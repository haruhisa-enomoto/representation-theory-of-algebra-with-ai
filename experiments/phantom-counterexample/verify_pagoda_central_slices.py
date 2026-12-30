#!/usr/bin/env python3
"""Verify finite central slices of the Pagoda NCCR.

The algebra is the quotient of Booth's Pagoda NCCR by the central regular
sequence ``(u,v,y^N)``.  Products use traversal order and all modules are
right modules.  The verifier checks the colour-two Betti numbers of the
vertex-two simple against the relative-Shamash formula

    dim Ext^(2r)(S,S) = dim Ext^(2r+1)(S,S) = (r+1)^2.
"""

from __future__ import annotations

import json
import platform
from importlib.metadata import version

import qpa


def build(prime: int, n: int, cutoff: int):
    field = qpa.Field.prime(prime)
    quiver = qpa.Quiver.indexed(
        2,
        [
            (1, 1, "l"),
            (2, 2, "m"),
            (1, 2, "a"),
            (1, 2, "b"),
            (2, 1, "s"),
            (2, 1, "t"),
        ],
    )
    path = qpa.PathAlgebra(field, quiver)
    l = path.generator("l")
    m = path.generator("m")
    a = path.generator("a")
    b = path.generator("b")
    s = path.generator("s")
    t = path.generator("t")
    two = field.element(2)
    return path.quotient(
        [
            l * a - a * m,
            l * b - b * m,
            s * l - m * s,
            t * l - m * t,
            a * s - b * t - l.pow(n).scale_left(two),
            s * a - t * b - m.pow(n).scale_left(two),
            b * s,
            s * b,
            a * t,
            t * a,
            l.pow(cutoff),
            m.pow(cutoff),
        ]
    )


def expected_profile(depth: int) -> list[int]:
    return [((degree // 2) + 1) ** 2 for degree in range(depth + 1)]


def verify_case(
    prime: int,
    n: int,
    cutoff: int,
    depth: int,
    *,
    check_symmetry: bool = False,
) -> dict[str, object]:
    algebra = build(prime, n, cutoff)
    dimension = int(algebra.dimension())
    if dimension != 8 * cutoff:
        raise RuntimeError(
            f"GF({prime}), n={n}, N={cutoff}: dimension {dimension} != {8 * cutoff}"
        )
    current = algebra.simple_modules()[1]
    profile: list[int] = []
    for _ in range(depth + 1):
        profile.append(int(current.top().dimension_vector[1]))
        current = current.first_syzygy()
    expected = expected_profile(depth)
    if profile != expected:
        raise RuntimeError(
            f"GF({prime}), n={n}, N={cutoff}: profile {profile} != {expected}"
        )
    result: dict[str, object] = {
        "field": f"GF({prime})",
        "n": n,
        "cutoff": cutoff,
        "algebra_dimension": dimension,
        "checked_through_degree": depth,
        "vertex_two_top_multiplicities": profile,
    }
    if check_symmetry:
        wrapped = qpa.QuiverAlgebra.from_quotient_algebra(algebra)
        symmetric = wrapped.is_symmetric_algebra()
        selfinjective = wrapped.is_selfinjective_algebra()
        if not symmetric or not selfinjective:
            raise RuntimeError("the GF(5), n=2, N=3 slice was not symmetric")
        result["symmetric"] = symmetric
        result["selfinjective"] = selfinjective
    return result


def main() -> int:
    cases = [
        verify_case(5, 2, 3, 12, check_symmetry=True),
        verify_case(3, 2, 3, 8),
        verify_case(5, 3, 3, 8),
    ]
    payload = {
        "schema_version": 1,
        "engine": {
            "name": "qpa Python binding to the source-faithful Rust QPA port",
            "package": "qpa-rust",
            "version": version("qpa-rust"),
            "python": platform.python_version(),
        },
        "conventions": {
            "module_side": "right",
            "path_products": "left to right",
        },
        "formula": "dim Ext^(2r)(S,S)=dim Ext^(2r+1)(S,S)=(r+1)^2",
        "cases": cases,
        "verified": True,
    }
    print(json.dumps(payload, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
