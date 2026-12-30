"""Check the one-variable torus equations on all two-by-two polynomial matrices of small degrees."""

import argparse
import json
from itertools import product
from math import comb, gcd
from pathlib import Path


def check(modulus, degrees):
    entries = list(product(range(modulus), repeat=4))
    index = {matrix: i for i, matrix in enumerate(entries)}
    zero = index[(0, 0, 0, 0)]
    identity = index[(1, 0, 0, 1)]
    addition = []
    multiplication = []
    for a, b, c, d in entries:
        add_row, multiply_row = [], []
        for u, v, w, z in entries:
            add_row.append(index[((a + u) % modulus, (b + v) % modulus,
                                  (c + w) % modulus, (d + z) % modulus)])
            multiply_row.append(index[((a*u + b*w) % modulus, (a*v + b*z) % modulus,
                                       (c*u + d*w) % modulus, (c*v + d*z) % modulus)])
        addition.append(add_row)
        multiplication.append(multiply_row)
    complement = [index[((1-a) % modulus, -b % modulus, -c % modulus, (1-d) % modulus)]
                  for a, b, c, d in entries]
    units = sum(gcd(t, modulus) == 1 for t in range(modulus))
    general_linear = sum(gcd(a*d - b*c, modulus) == 1 for a, b, c, d in entries)
    results = []
    for degree in degrees:
        by_mixed_law = by_group_law = 0
        coefficient_pairs = [[(i, j) for i in range(degree + 1) for j in range(degree + 1)
                              if i + 2*j == power] for power in range(3*degree + 1)]
        for prefix in product(range(len(entries)), repeat=degree):
            total = zero
            for coefficient in prefix:
                total = addition[total][coefficient]
            coefficients = (*prefix, complement[total])
            mixed = True
            for power, pairs in enumerate(coefficient_pairs):
                value = zero
                for i, j in pairs:
                    value = addition[value][multiplication[coefficients[i]][coefficients[j]]]
                expected = coefficients[power // 3] if power % 3 == 0 else zero
                if value != expected:
                    mixed = False
                    break
            group_law = all(multiplication[left][right] == (left if i == j else zero)
                            for i, left in enumerate(coefficients)
                            for j, right in enumerate(coefficients))
            assert mixed == group_law, (modulus, degree, coefficients)
            by_mixed_law += mixed
            by_group_law += group_law
        # Ranks 2 or 1+1 exhaust the direct-sum splittings over each local ring used here.
        rank_prediction = degree + 1 + comb(degree + 1, 2) * general_linear // units**2
        assert by_mixed_law == by_group_law == rank_prediction
        results.append({"ring_modulus": modulus, "degree_at_most": degree,
                        "normalized_candidates": len(entries)**degree,
                        "mixed_law_solutions": by_mixed_law, "group_law_solutions": by_group_law,
                        "weight_decompositions": rank_prediction})
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--pilot", action="store_true")
    args = parser.parse_args()
    cases = [(2, [1, 2])] if args.pilot else [(2, [1, 2, 3, 4]), (3, [1, 2]), (4, [1, 2])]
    results = [row for modulus, degrees in cases for row in check(modulus, degrees)]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(results, sort_keys=True, indent=2) + "\n")
    print(f"Checked {sum(row['normalized_candidates'] for row in results)} matrices in {len(results)} cases.")


if __name__ == "__main__":
    main()
