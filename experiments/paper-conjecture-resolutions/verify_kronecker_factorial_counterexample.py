"""Verify the finite combinatorial certificate for the Kronecker counterexample.

This checks integer hives and numerical inequalities, not module operations.
The geometric passage from these integers to generic representations is proved
in the accompanying research note. Optional Sage checks independently compare
the Chern-root coefficient with the Littlewood--Richardson sum of squares.
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
import platform


def hive_certificate(rank: int) -> dict:
    assert rank >= 3
    points = {(i, j) for i in range(rank + 1) for j in range(rank + 1 - i)}
    interior = {(i, j) for i, j in points if i > 0 and j > 0 and i + j < rank}

    def h(p: tuple[int, int]) -> int:
        i, j = p
        return -2 * (i * i + i * j + j * j) + 4 * rank * i + 6 * rank * j

    # Unit vectors have angle 60 degrees in these lattice coordinates.
    # The two translated single-step vertices are the obtuse vertices.
    direction_pairs = [((1, 0), (0, 1)), ((1, 0), (1, -1)), ((0, 1), (-1, 1))]
    counts = []
    smallest_margin = 2
    for u, v in direction_pairs:
        count = 0
        for i, j in points:
            p = (i, j)
            pu = (i + u[0], j + u[1])
            pv = (i + v[0], j + v[1])
            puv = (i + u[0] + v[0], j + u[1] + v[1])
            if not all(q in points for q in (pu, pv, puv)):
                continue
            count += 1
            slack = h(pu) + h(pv) - h(p) - h(puv)
            assert slack == 2, (rank, p, u, v, slack)
            # Minimize over ALL independent binary interior perturbations:
            # positive coefficients contribute 0, negative coefficients -1.
            minimum = slack - int(p in interior) - int(puv in interior)
            assert minimum >= 0
            smallest_margin = min(smallest_margin, minimum)
        assert count == rank * (rank - 1) // 2
        counts.append(count)

    lam = [h((i, 0)) - h((i - 1, 0)) for i in range(1, rank + 1)]
    mu = [h((rank - i, i)) - h((rank - i + 1, i - 1)) for i in range(1, rank + 1)]
    nu = [h((0, i)) - h((0, i - 1)) for i in range(1, rank + 1)]
    assert lam == mu == [4 * rank - 4 * i + 2 for i in range(1, rank + 1)]
    assert nu == [6 * rank - 4 * i + 2 for i in range(1, rank + 1)]
    assert sum(lam) + sum(mu) == sum(nu)
    square = 6 * rank
    assert all(len(p) <= square and max(p) <= square for p in (lam, mu, nu))
    assert len(interior) == (rank - 1) * (rank - 2) // 2
    length = 5 * square
    exponent = 2 * len(interior)
    factorial = math.factorial(length)
    assert (1 << exponent) > factorial
    return {
        "hive_rank": rank,
        "square_side": square,
        "dimension_vector": [3 * square, 2 * square],
        "submodule_dimension_vector": [square, square],
        "quotient_dimension_vector": [2 * square, square],
        "composition_length": length,
        "rhombi_per_orientation": counts,
        "minimum_margin_over_all_binary_perturbations": smallest_margin,
        "independent_binary_interior_values": len(interior),
        "lambda_and_mu": lam,
        "nu": nu,
        "two_step_filtration_lower_bound_power_of_two": exponent,
        "factorial_bit_length": factorial.bit_length(),
        "factorial_bound_violated": True,
    }


def schur_audit() -> dict:
    from sage.all import Partitions, PolynomialRing, QQ, SymmetricFunctions, prod
    from sage.env import SAGE_VERSION
    from sage.libs.lrcalc.lrcalc import lrcoef

    schur = SymmetricFunctions(QQ).s()
    square_sums = {}
    chern_counts = {}
    for n, expected in [(1, 3), (2, 21), (3, 231), (4, 3969)]:
        partitions = [p for d in range(n * n + 1)
                      for p in Partitions(d, max_part=n, max_length=n)]
        total = 0
        for a in partitions:
            for b in partitions:
                if sum(a) + sum(b) > n * n:
                    continue
                for c, coefficient in schur[a] * schur[b]:
                    if len(c) <= n and (not c or c[0] <= n):
                        total += coefficient * coefficient
        assert total == expected
        square_sums[n] = int(total)
        if n <= 3:
            ring = PolynomialRing(QQ, names=[f"x{i}" for i in range(n)]
                                  + [f"y{i}" for i in range(n)])
            x, y = ring.gens()[:n], ring.gens()[n:]
            polynomial = prod((xi + yj) ** 3 for xi in x for yj in y)
            polynomial *= prod(x[i] - x[j] for i in range(n) for j in range(i + 1, n))
            polynomial *= prod(y[i] - y[j] for i in range(n) for j in range(i + 1, n))
            monomial = prod(x[i] ** (3 * n - 1 - i) for i in range(n))
            monomial *= prod(y[i] ** (2 * n - 1 - i) for i in range(n))
            coefficient = polynomial.monomial_coefficient(monomial)
            assert coefficient == total
            chern_counts[n] = int(coefficient)
    hive_checks = {}
    for r, expected in [(1, 1), (2, 1), (3, 5), (4, 50)]:
        lam = [4 * r - 4 * i + 2 for i in range(1, r + 1)]
        nu = [6 * r - 4 * i + 2 for i in range(1, r + 1)]
        value = lrcoef(nu, lam, lam)
        assert value == expected
        assert value >= 2 ** ((r - 1) * (r - 2) // 2)
        hive_checks[r] = int(value)
    return {"sage_version": SAGE_VERSION, "lr_square_sums": square_sums,
            "independent_chern_root_counts": chern_counts,
            "small_hive_boundary_lr_coefficients": hive_checks}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rank", type=int, default=512)
    parser.add_argument("--schur-audit", action="store_true")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    output = {"python_version": platform.python_version(),
              "scope": "Integer hive certificate; geometric implications require the proof note.",
              "certificate": hive_certificate(args.rank)}
    if args.schur_audit:
        output["schur_audit"] = schur_audit()
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(output, indent=2) + "\n")
    brief = {k: v for k, v in output["certificate"].items()
             if k not in {"lambda_and_mu", "nu"}}
    print(json.dumps({"certificate": brief, "schur_audit": output.get("schur_audit")}, indent=2))


if __name__ == "__main__":
    main()
