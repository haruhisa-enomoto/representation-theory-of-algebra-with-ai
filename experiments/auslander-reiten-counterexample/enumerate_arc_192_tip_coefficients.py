"""Enumerate the integral Cartan data for a tip and arm of total dimension < 80."""
import argparse
import json
from itertools import combinations_with_replacement, permutations, product
from pathlib import Path


def cartan_cases(profile, cap):
    count = len(profile)
    sources, sinks = zip(*profile)
    multiplicities = [a + b for a, b in profile]
    visible = [int(a != b) for a, b in profile]
    indices = list(product(range(count), repeat=2))
    weights = {
        (i, j): (5 * multiplicities[i] + visible[i]) * (multiplicities[j] + visible[j])
        for i, j in indices
    }
    cartan = [[int(i == j) for j in range(count)] for i in range(count)]
    minimum = sum(weights[i, i] for i in range(count))
    if minimum > cap:
        return
    relabelings = [p for p in permutations(range(count))
                   if all(profile[i] == profile[p[i]] for i in range(count))]

    def pairing(left, right):
        return sum(left[i] * cartan[i][j] * right[j] for i, j in indices)

    def extend(position, remaining):
        if position == len(indices):
            if pairing(sources, sources) < 2 or pairing(sinks, sinks) < 2 or pairing(sinks, sources) < 4:
                return
            entries = tuple(cartan[i][j] for i, j in indices)
            if any(tuple(cartan[p[i]][p[j]] for i, j in indices) < entries for p in relabelings):
                return
            yield {"multiplicities": profile, "cartan": [row.copy() for row in cartan],
                   "cost": cap - remaining}
            return
        i, j = indices[position]
        initial = cartan[i][j]
        weight = weights[i, j]
        for increment in range(remaining // weight + 1):
            cartan[i][j] = initial + increment
            yield from extend(position + 1, remaining - increment * weight)
        cartan[i][j] = initial

    yield from extend(0, cap - minimum)


def enumerate_cases():
    possible_types = [(r, size - r) for size in (1, 2, 3) for r in range(size + 1)]
    cases = [case for n in range(1, 7)
             for profile in combinations_with_replacement(possible_types, n)
             for case in cartan_cases(profile, 79)]
    assert len(cases) == 3 and all(case["cost"] == 76 for case in cases)
    return {"strict_upper_bound": 80, "cases_up_to_equal_profile_permutations": cases}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    result = json.dumps(enumerate_cases(), indent=2) + "\n"
    if args.check:
        if args.output.read_text() != result:
            raise SystemExit("The Cartan cases differ from the recorded enumeration.")
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(result)
