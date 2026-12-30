"""Integral Euler root for the degree-six exterior power of the A12 Euler form."""

from itertools import combinations

particle_rank = 12
exterior_degree = 6
period = particle_rank + 1
labels = list(combinations(range(1, period), exterior_degree))
indices = {label: i for i, label in enumerate(labels)}
terms = {
    (1, 2, 3, 4, 6, 9): 1,
    (1, 2, 3, 4, 9, 12): 1,
    (1, 2, 3, 6, 7, 12): 1,
    (1, 2, 3, 6, 9, 10): 1,
    (1, 2, 3, 7, 9, 12): -1,
    (1, 2, 4, 6, 7, 12): -1,
    (1, 4, 5, 10, 11, 12): 1,
    (2, 3, 4, 5, 6, 9): -1,
    (2, 3, 4, 5, 7, 11): 1,
    (2, 4, 5, 6, 7, 12): -1,
    (3, 6, 7, 8, 9, 11): -1,
    (5, 6, 7, 10, 11, 12): 1,
}


def serre_power(vector, exponent):
    """Expand the wedge of e_(i-exponent)-e_(-exponent), setting e_0=0."""
    out = [0] * len(labels)
    anchor = -exponent % period
    for label, coefficient in zip(labels, vector):
        if not coefficient:
            continue
        shifted = [(i - exponent) % period for i in label]
        for replaced in range(-1, exterior_degree):
            word = shifted.copy()
            if replaced >= 0:
                word[replaced] = anchor
            if 0 in word or len(set(word)) != exterior_degree:
                continue
            inversions = sum(a > b for a, b in combinations(word, 2))
            sign = (-1) ** (inversions + int(replaced >= 0))
            out[indices[tuple(sorted(word))]] += sign * coefficient
    return out


def euler(left, right):
    """Use the interleaving rule for the projective Euler matrix."""
    result = 0
    for label, a in zip(labels, left):
        if not a:
            continue
        for other, b in zip(labels, right):
            if b and all(i <= j < k for i, j, k in zip(label, other, (*label[1:], period))):
                result += a * b
    return result


w = [(-1) ** sum(label) for label in labels]
z = [terms.get(label, 0) for label in labels]
norm_z = [sum(col) for col in zip(*(serre_power(z, i) for i in range(period)))]
v = [2 * a + b for a, b in zip(w, norm_z)]

assert serre_power(w, 1) == w
assert serre_power(v, 1) == v
assert euler(w, w) == 84
assert euler(w, z) == -5
assert euler(z, norm_z) == -6
assert euler(v, v) == -2
print("rank 924, Serre invariance holds, Euler square -2")

def simple_coordinates(projective_coordinates):
    return [
        sum(
            coefficient for label, coefficient in zip(labels, projective_coordinates)
            if all(i <= j < k for i, j, k in zip(source, label, (*source[1:], period)))
        )
        for source in labels
    ]


c = simple_coordinates(v)
assert c.count(0) == 462
assert [(v[i], c[i]) for i in range(3)] == [(-1, -1), (3, 2), (-1, 1)]
print("462 projectives pair to zero; first three coordinate pairs verified")

witness_index = indices[(1, 2, 3, 7, 8, 9)]
witness = [int(i == witness_index) for i in range(len(labels))]
assert c[witness_index] == 0
assert euler(witness, serre_power(witness, 7)) == 1
print("fixed P_{123789} has seventh-Serre Euler square 1")
