"""Verify the ordered monomial presentations and the four simultaneous arrow substitutions."""

import json
from importlib.metadata import version
from pathlib import Path
import sys

import qpa
from sympy import Matrix, eye, zeros

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lib.bounded_global_dimension_qpa import bounded_right_global_dimension


def increasing_chains(word, n, doubled=()):
    # Multiply the graded counting factors I + t^weight E_ij in order.
    powers = [eye(n)]
    for index, (i, j) in enumerate(word):
        weight = 2 if index in doubled else 1
        powers.extend(zeros(n) for _ in range(weight))
        for degree in range(len(powers) - 1, weight - 1, -1):
            powers[degree][:, j] += powers[degree - weight][:, i]
        while len(powers) > 1 and powers[-1].is_zero_matrix:
            powers.pop()
    return powers


def qpa_quotient(word, n, replacements):
    # An eliminated arrow is represented by its unique length-two lift.
    quiver = qpa.Quiver(
        [str(i) for i in range(n)],
        [(str(i), str(j), f"a{r}") for r, (i, j) in enumerate(word)
         if r not in replacements],
    )
    paths = qpa.PathAlgebra(qpa.Field.prime(2), quiver)
    letters = {r: paths.generator(f"a{r}") for r in range(len(word))
               if r not in replacements}
    for x, (a, b) in replacements.items():
        assert word[a][1] == word[b][0]
        assert (word[a][0], word[b][1]) == word[x]
        letters[x] = letters[a] * letters[b]
    exceptions = set(replacements.values())
    relations = [
        letters[a] * letters[b]
        for a, (_, j) in enumerate(word)
        for b, (k, _) in enumerate(word[:a + 1])
        if j == k and (a, b) not in exceptions
    ]
    return paths.quotient(relations)


def common_homology(betti, exchange):
    # Minimum new boundary ranks compatible with the two special fibers.
    n = len(exchange)
    previous = zeros(n)
    result = []
    for term in betti:
        relabeled = term.extract(exchange, exchange)
        difference = term - relabeled - previous
        largest = (term - previous.applyfunc(lambda a: max(0, a))
                   - difference.applyfunc(lambda a: max(0, a)))
        if min(largest) < 0:
            return None
        assert largest == largest.extract(exchange, exchange)
        result.append(largest)
        previous = difference
    assert previous.is_zero_matrix
    return result


def verify(word, n, replacements):
    exchange = [1, 0, *range(2, n)]
    algebra = qpa_quotient(word, n, replacements)
    layers = increasing_chains(word, n, doubled=replacements)
    cartan = sum(layers, zeros(n))
    assert Matrix(algebra.cartan_matrix()) == cartan
    assert int(algebra.dimension()) == sum(cartan)
    assert cartan == cartan.extract(exchange, exchange)
    folded = cartan[:, 0] + cartan[:, 1]
    folded = folded.row_join(cartan[:, 2:]).extract([0, *range(2, n)], range(n - 1))
    assert cartan.det() == 1 and folded.det() == -1

    betti = increasing_chains(list(reversed(word)), n)
    # Selected descending pairs have no descending extension at either end.
    for x, (a, b) in replacements.items():
        assert not any(j == word[a][0] for _, j in word[a + 1:])
        assert not any(i == word[b][1] for i, _ in word[:b])
        i, j = word[x]
        betti[1][i, j] -= 1
        betti[2][i, j] -= 1
    assert betti[1] == layers[1]
    euler = sum(((-1)**i * v for i, v in enumerate(betti)), zeros(n))
    assert euler * cartan == eye(n)
    common = common_homology(betti, exchange)
    dimensions = [
        max(m for m, v in enumerate(betti) if any(v[i, :]))
        for i in range(n)
    ]
    if n == 3:
        resolution = bounded_right_global_dimension(algebra, bound=5).to_dict()
        assert resolution["status"] == "finite_within_bound"
        actual = sorted(resolution["finite_resolutions"], key=lambda r: r["simple_index"])
        assert dimensions == [r["projective_dimension"] for r in actual]
        assert common is None
    else:
        assert common is not None
    return {
        "ordered_arrows": word, "eliminated_arrows": replacements,
        "dimension": int(sum(cartan)), "cartan": cartan.tolist(),
        "orbit_matrix": folded.tolist(), "radical_layers": [v.tolist() for v in layers],
        "right_simple_projective_dimensions": dimensions,
        "betti": [v.tolist() for v in betti],
        "maximal_common_betti": None if common is None else [v.tolist() for v in common],
    }


def main():
    seed = [(2, 1)] * 2 + [(0, 2)] + [(1, 0)] * 2 + [(2, 1)] * 2 + [(0, 2)]
    x = [(1, 3)] * 2 + [(3, 1)] + [(0, 1)] * 2 + [(0, 3)] * 2 + [(3, 0)]
    z = [(3, 0)] + [(2, 0)] * 4 + [(2, 3)] * 4 + [(3, 1)]
    y = [(0, 3)] * 2 + [(3, 2)] + [(1, 2)] * 2 + [(1, 3)] * 2
    balanced = seed + x + z + y
    early = [(3, 0)] * 2 + [(3, 1)] * 2
    late = [(0, 3), (1, 3)]
    enlarged = early + balanced + late
    replacements = {}
    for i in range(2):
        targets = [r for r, arrow in enumerate(enlarged) if arrow == (i, 1 - i)]
        assert len(targets) == 2
        for k, target in enumerate(targets):
            replacements[target] = (len(early + balanced) + i, 2 * (1 - i) + k)
    records = {
        "triangle": verify(seed, 3, {}),
        "balanced": verify(balanced, 4, {}),
        "deformed": verify(enlarged, 4, replacements),
    }
    assert [r["dimension"] for r in records.values()] == [23, 1149, 2503]
    print(json.dumps({"field": "GF(2)", "qpa_rust": version("qpa-rust"),
                      "records": records}, indent=2, default=int))


if __name__ == "__main__":
    main()
