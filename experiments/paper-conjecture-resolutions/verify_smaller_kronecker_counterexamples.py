"""Verify hook-length certificates for smaller Kronecker counterexamples.

The proof supplies the geometric interpretation. Optional Sage checks audit
the combinatorial formula; optional QPA checks audit small rectangular brick
pairs. Neither optional check enumerates the large generic module.
"""

from __future__ import annotations

import argparse
from collections import Counter
from importlib.metadata import version
from itertools import product
import json
from math import factorial, prod
from pathlib import Path
import platform


WITNESSES = [(3, 74, 74, 63), (4, 52, 39, 32), (5, 47, 30, 23)]


def certificate(q, height, width, removed_staircase):
    a, b, t = height, width, removed_staircase
    assert q >= 3 and 0 <= t < min(a, b)
    partition = [min(b, a + b - t - 1 - i) for i in range(a)]
    columns = [sum(row >= j for row in partition) for j in range(1, b + 1)]
    hooks = Counter(partition[i] - j + columns[j] - i - 1
                    for i in range(a) for j in range(partition[i]))
    assert min(hooks) > 0
    size = sum(partition)
    assert size == a * b - t * (t + 1) // 2
    hook_product = prod(h ** count for h, count in hooks.items())
    # Independent factorial/Vandermonde expression for the hook product.
    shifted = [row + a - 1 - i for i, row in enumerate(partition)]
    vandermonde = prod(shifted[i] - shifted[j]
                       for i in range(a) for j in range(i + 1, a))
    assert hook_product * vandermonde == prod(factorial(x) for x in shifted)
    assert factorial(size) % hook_product == 0
    numerator = (q - 1) ** size * factorial(size)
    denominator = hook_product ** 2
    length = 2 * a + q * b
    comparison = factorial(length) * denominator
    assert numerator > comparison
    assert numerator > (numerator // comparison) * comparison
    integer_lower_bound = (numerator + denominator - 1) // denominator
    return {
        "arrows": q, "rectangle_height": a, "rectangle_width": b,
        "removed_staircase": t, "partition": partition,
        "partition_size": size, "hook_multiplicities": sorted(hooks.items()),
        "dimension_vector": [a + (q - 1) * b, a + b],
        "submodule_dimension_vector": [a, a],
        "quotient_dimension_vector": [(q - 1) * b, b],
        "composition_length": length,
        "certified_filtration_lower_bound": str(integer_lower_bound),
        "floor_of_rational_bound_divided_by_length_factorial": numerator // comparison,
        "factorial_bound_violated": True,
    }


def sage_audit(certificates):
    from sage.all import Partitions, PolynomialRing, QQ, SymmetricFunctions
    from sage.combinat.tableau import StandardTableaux
    from sage.env import SAGE_VERSION

    schur = SymmetricFunctions(QQ).s()
    checks = []
    for q, a, b in [(3, 1, 2), (3, 2, 1), (3, 2, 2),
                    (4, 1, 2), (4, 2, 2), (5, 2, 2)]:
        partitions = [p for size in range(a * b + 1)
                      for p in Partitions(size, max_part=b, max_length=a)]
        count = 0
        for inputs in product(partitions, repeat=q - 1):
            if sum(sum(p) for p in inputs) > a * b:
                continue
            expansion = schur.one()
            for p in inputs:
                expansion *= schur[p]
            count += sum(c ** 2 for p, c in expansion
                         if len(p) <= a and (not p or p[0] <= b))
        ring = PolynomialRing(QQ, names=[f"x{i}" for i in range(a)]
                              + [f"y{j}" for j in range(b)])
        x, y = ring.gens()[:a], ring.gens()[a:]
        polynomial = prod((xi + yj) ** q for xi in x for yj in y)
        polynomial *= prod(x[i] - x[j] for i in range(a) for j in range(i + 1, a))
        polynomial *= prod(y[i] - y[j] for i in range(b) for j in range(i + 1, b))
        monomial = prod(x[i] ** (a + (q - 1) * b - 1 - i) for i in range(a))
        monomial *= prod(y[j] ** (a + b - 1 - j) for j in range(b))
        chern_count = polynomial.monomial_coefficient(monomial)
        assert count == chern_count
        checks.append({"arrows": q, "height": a, "width": b,
                       "schur_square_sum": int(count), "chern_count": int(chern_count)})
    for item in certificates:
        degree = int(StandardTableaux(item["partition"]).cardinality())
        hook_product = prod(h ** count for h, count in item["hook_multiplicities"])
        assert degree * hook_product == factorial(item["partition_size"])
    return {"sage_version": SAGE_VERSION, "intersection_checks": checks,
            "all_three_specht_dimensions_agree": True}


def qpa_audit():
    import qpa

    checks = []
    for q, a, b in [(3, 1, 2), (3, 2, 1), (3, 3, 2),
                    (4, 2, 3), (5, 3, 2)]:
        names = [f"x{i}" for i in range(q)]
        algebra = qpa.PathAlgebra(qpa.Field.rational(),
                                 qpa.Quiver(["1", "2"], [("1", "2", x) for x in names]))
        u_matrices = [
            [[int(i == j) for j in range(a)] for i in range(a)],
            [[(i + 1) * int(i == j) for j in range(a)] for i in range(a)],
            [[1] * a for _ in range(a)],
        ] + [[[0] * a for _ in range(a)] for _ in range(q - 3)]
        v_matrices = [
            [[int(j == block * b + i) for j in range((q - 1) * b)] for i in range(b)]
            for block in range(q - 1)
        ]
        shift = a * b + a + 1
        v_matrices.append([
            [(shift + i + 1) * int(i == j) if j < b else int(j < 2 * b)
             for j in range((q - 1) * b)] for i in range(b)
        ])

        def module(dimensions, matrices):
            return algebra.module_from_integer_matrices(
                dimensions, [(name, [list(row) for row in zip(*matrix)])
                             for name, matrix in zip(names, matrices)])

        u = module([a, a], u_matrices)
        v = module([(q - 1) * b, b], v_matrices)
        dimensions = [algebra.hom(s, t).dimension for s, t in [(u, u), (v, v), (u, v), (v, u)]]
        assert dimensions == [1, 1, 0, 0]
        checks.append({"arrows": q, "height": a, "width": b,
                       "shift": shift, "End_U_End_V_Hom_UV_Hom_VU": dimensions})
    return {"engine": "QPA Rust Python binding", "version": version("qpa-rust"),
            "field": "Q", "module_side": "right row action; column matrices transposed",
            "presentation": "q arrows 1 -> 2, no relations; traversal-order paths",
            "scope": "Five explicit pairs; no large generic module enumerated",
            "checks": checks}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sage-audit", action="store_true")
    parser.add_argument("--qpa-audit", action="store_true")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    certificates = [certificate(*witness) for witness in WITNESSES]
    output = {"python_version": platform.python_version(),
              "scope": "Exact hook certificates; generic geometric interpretation requires proof",
              "certificates": certificates}
    if args.sage_audit:
        output["sage_audit"] = sage_audit(certificates)
    if args.qpa_audit:
        output["qpa_audit"] = qpa_audit()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({"certificates": [{k: v for k, v in item.items()
                                      if k not in {"partition", "hook_multiplicities", "certified_filtration_lower_bound"}}
                                     for item in certificates],
                      "sage_audit": output.get("sage_audit"),
                      "qpa_audit": output.get("qpa_audit")}, indent=2))


if __name__ == "__main__":
    main()
