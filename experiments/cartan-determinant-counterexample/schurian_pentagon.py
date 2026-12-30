"""Check positive Peirce degrees on the normalized five-vertex negative pentagon."""

import itertools
import json
from collections import Counter
from functools import lru_cache

vertices = tuple(range(5))
pairs = tuple(itertools.permutations(vertices, 2))
triples = tuple(itertools.permutations(vertices, 3))
index = {t: i for i, t in enumerate(triples)}
arrows = {(0, 1), (1, 4), (0, 2), (2, 3), (3, 4)}
required_triples = {(0, 1, 4), (0, 2, 3), (0, 2, 4), (0, 3, 4), (2, 3, 4)}
required_pairs = arrows | {(0, 3), (0, 4), (2, 4)}
free_pairs = sorted(set(pairs) - required_pairs)
forced = sum(1 << index[t] for t in required_triples)
all_triples = (1 << len(triples)) - 1


def bit(t):
    return (1 << index[t]) if t in index else 0


# A nonzero product x_ij x_jk x_kl forces all four listed triples.
implications = []
for i, j, k, l in itertools.product(vertices, repeat=4):
    if i == j or j == k or k == l:
        continue
    left = [bit((i, j, k)), bit((i, k, l))]
    right = [bit((j, k, l)), bit((i, j, l))]
    for antecedent, consequent in [(left, right), (right, left)]:
        if 0 not in antecedent:
            consequences = -1 if 0 in consequent else consequent[0] | consequent[1]
            implications.append((antecedent[0] | antecedent[1], consequences))
implications = sorted(set(implications))


@lru_cache(None)
def close(included):
    while True:
        extended = included
        for antecedent, consequent in implications:
            if included & antecedent == antecedent:
                if consequent < 0:
                    return -1
                extended |= consequent
        if extended == included:
            return included
        included = extended


def parity(permutation):
    return (-1) ** sum(
        a > b for i, a in enumerate(permutation) for b in permutation[i + 1 :]
    )


signed_permutations = [(parity(p), p) for p in itertools.permutations(vertices)]


def determinant(present):
    return sum(
        sign
        for sign, p in signed_permutations
        if all(i == j or (i, j) in present for i, j in enumerate(p))
    )


def indices(mask):
    while mask:
        lowest = mask & -mask
        yield lowest.bit_length() - 1
        mask ^= lowest


@lru_cache(None)
def weights(allowed):
    # Bounds 1 through 4 are only a search device. A leaf closes exclusively
    # when the returned vector meets every equation in integer arithmetic.
    equations = [
        (pairs.index((i, j)), pairs.index((j, k)), pairs.index((i, k)))
        for i, j, k in (triples[h] for h in indices(allowed))
    ]
    used = {index for equation in equations for index in equation}

    def find(domains):
        domains = list(domains)
        while True:
            changed = False
            for x, y, z in equations:
                candidates = [
                    (a, b, a + b)
                    for a in domains[x]
                    for b in domains[y]
                    if a + b in domains[z]
                ]
                if not candidates:
                    return None
                for v, values in zip((x, y, z), zip(*candidates)):
                    reduced = frozenset(values)
                    if reduced != domains[v]:
                        domains[v] = reduced
                        changed = True
            if not changed:
                break
        options = [v for v, d in enumerate(domains) if len(d) > 1]
        if not options:
            result = tuple(next(iter(d)) for d in domains)
            assert all(result[x] + result[y] == result[z] for x, y, z in equations)
            return result
        v = min(options, key=lambda n: len(domains[n]))
        for a in sorted(domains[v]):
            growth = domains.copy()
            growth[v] = frozenset([a])
            result = find(growth)
            if result:
                return result
        return None

    return find(
        [
            frozenset(range(1, 5)) if v in used else frozenset([1])
            for v in range(len(pairs))
        ]
    )


statistics = Counter()


def certify(included, allowed):
    included = close(included)
    if included < 0 or included & ~allowed:
        statistics["inconsistent"] += 1
        return None
    for h in list(indices(allowed & ~included)):
        augmented = close(included | (1 << h))
        if augmented < 0 or augmented & ~allowed:
            allowed &= ~(1 << h)
    witness = weights(allowed)
    if witness is not None:
        statistics["graded"] += 1
        return {"allowed": allowed, "weights": witness}
    if included == allowed:
        raise RuntimeError(
            f"no grading witness on full multiplication support {included}"
        )
    h = next(indices(allowed & ~included))
    statistics["branches"] += 1
    return {
        "triple": h,
        "present": certify(included | (1 << h), allowed),
        "absent": certify(included, allowed ^ (1 << h)),
    }


def run():
    records = {}
    for mask in range(1 << len(free_pairs)):
        present = required_pairs | {free_pairs[i] for i in indices(mask)}
        if determinant(present) != -1:
            continue
        allowed = sum(
            bit((i, j, k))
            for i, j, k in triples
            if (i, j) in present
            and (j, k) in present
            and (i, k) in present
            and (i, k) not in arrows
        )
        records[mask] = certify(forced, allowed)
    print(len(records), dict(statistics), weights.cache_info())
    import sys

    if len(sys.argv) > 1:
        with open(sys.argv[1], "w") as out:
            json.dump(
                {
                    "free_pairs": free_pairs,
                    "pairs": pairs,
                    "triples": triples,
                    "records": records,
                },
                out,
                separators=(",", ":"),
            )
            out.write("\n")


if __name__ == "__main__":
    run()
