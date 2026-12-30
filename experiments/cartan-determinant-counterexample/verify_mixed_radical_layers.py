"""Check the mixed-relation radical series and their sign-changing factors."""

from importlib.metadata import version
import json

import qpa
from sympy import Matrix, Poly, symbols

t = symbols("t")


def verify(field, name, returns, long_length, return_length):
    vertices = ["u", "v"]
    arrows = []

    def route(label, start, end, length):
        internal = [f"{label}v{i}" for i in range(1, length)]
        vertices.extend(internal)
        sequence = [start, *internal, end]
        names = []
        for i, (source, target) in enumerate(zip(sequence, sequence[1:])):
            letter = f"{label}a{i}"
            arrows.append((source, target, letter))
            names.append(letter)
        return names

    short = route("c", "u", "v", 1)
    long = route("p", "u", "v", long_length)
    back = [route(f"f{i}", "v", "u", return_length) for i in range(returns)]
    free = qpa.PathAlgebra(field, qpa.Quiver(vertices, arrows))

    def path(sequence):
        result = free.generator(sequence[0])
        for letter in sequence[1:]:
            result *= free.generator(letter)
        return result

    c, p = path(short), path(long)
    relations = []
    for sequence in back:
        f = path(sequence)
        relations.extend([f * c, p * f - c * f])
    algebra = free.quotient(relations)
    records = [v.radical_series() for v in algebra.indecomposable_projectives()]
    hilbert = Matrix(len(vertices), len(vertices), lambda i, j: sum(
        layer[j] * t**k for k, layer in enumerate(records[i])
    ))
    determinant = 1 - returns * t**(1 + return_length) + returns * t**(long_length + return_length)
    assert Poly(hilbert.det(method="domain-ge"), t) == Poly(determinant, t)
    assert hilbert.subs(t, 1) == Matrix(algebra.cartan_matrix())
    if long_length == return_length + 2 and returns == 4:
        assert Poly(determinant, t) == Poly((1 - 2*t**(return_length+1))**2, t)
    third, fourth = zip(*[
        (s.nth_syzygy(3).dimension, s.nth_syzygy(4).dimension)
        for s in algebra.simple_modules()
    ])
    assert max(third) > 0 and max(fourth) == 0
    return dict(field=name, forward_length=long_length, return_length=return_length,
                returns=returns, vertices=vertices, dimension=algebra.dimension(),
                cartan=algebra.cartan_matrix(), right_projective_layers=records,
                determinant=str(determinant), third_syzygy_dimensions=third,
                fourth_syzygy_dimensions=fourth)


if __name__ == "__main__":
    binary = qpa.Field.prime(2)
    records = [
        verify(qpa.Field.rational(), "Q", 1, 2, 1),
        verify(binary, "GF(2)", 1, 2, 1),
        verify(binary, "GF(2)", 7, 2, 1),
        verify(binary, "GF(2)", 4, 3, 1),
        verify(binary, "GF(2)", 4, 4, 2),
    ]
    print(json.dumps(dict(qpa_rust=version("qpa-rust"), records=records), indent=2))
