"""Numerical rotation for two exceptional windows in tensor powers of A₂."""

import json
from itertools import product

from sympy import Matrix, eye, factor, kronecker_product, sign as sign_of, symbols, zeros


def perpendicular(ambient, *columns):
    equations = Matrix.hstack(*columns).T * ambient
    return Matrix.hstack(*equations.nullspace())


def rotation_in_basis(ambient, phi, exceptional, basis):
    mutation = eye(ambient.rows) - exceptional * exceptional.T * ambient
    return basis.gauss_jordan_solve(mutation * phi * basis)[0]


euler = Matrix([[1, -1], [0, 1]])
shifted_serre = -(euler.inv() * euler.T)
simple = eye(2)[:, 0]

ambient = kronecker_product(euler, euler, euler, euler)
positions = list(product(range(2), repeat=4))
permutation = [positions.index((j, i, k, l)) for i, j, k, l in positions]
phi = eye(16)[:, permutation] * kronecker_product(*([shifted_serre] * 4))
exceptional = kronecker_product(simple, shifted_serre * simple, simple, simple)
window = Matrix.hstack(exceptional, phi * exceptional)
assert window.T * ambient * window == eye(2)
basis = perpendicular(ambient, exceptional, phi * exceptional)
rotation = rotation_in_basis(ambient, phi, exceptional, basis)
assert rotation**24 == eye(14)
assert all(rotation**power != eye(14) for power in (8, 12))
t = symbols("t")
polynomial = factor(rotation.charpoly(t).as_expr())
assert polynomial == factor((t - 1)**3 * (t + 1) * (t**4 + 1) * (t*t + t + 1)**3)
sectors = []
for sign in (1, -1):
    vectors = basis * Matrix.hstack(*(rotation**12 - sign * eye(14)).nullspace())
    gram = vectors.T * ambient * vectors
    sectors.append([sign, vectors.cols, int(sign_of(gram.det()))])
assert sectors == [[1, 10, 1], [-1, 4, 1]]

orbit = []
point = (0, 1, 0, 0)
for _ in range(6):
    orbit.append(point)
    point = tuple((a + 1) % 3 for a in (point[1], point[0], point[2], point[3]))


def vanishes(source, target):
    return any((b - a) % 3 == 2 for a, b in zip(source, target))


assert all(vanishes(a, b) for i, a in enumerate(orbit)
           for j, b in enumerate(orbit) if (i - j) % 2)
assert all(vanishes(a, (0, 0, 0, 1)) for a in orbit)

ambient3 = kronecker_product(*([euler] * 3))
phi3 = kronecker_product(*([shifted_serre] * 3))
exceptional3 = kronecker_product(*([simple] * 3))
basis3 = perpendicular(ambient3, exceptional3, phi3 * exceptional3)
rotation3 = rotation_in_basis(ambient3, phi3, exceptional3, basis3)
nilpotent = rotation3**3 - eye(6)
assert nilpotent.rank() == 1 and nilpotent**2 == zeros(6)
print(json.dumps({
    "equal_triple_cube_minus_identity_rank": nilpotent.rank(),
    "orbit": orbit,
    "residual_rank": basis.cols,
    "characteristic_polynomial": str(polynomial),
    "numerical_order": 24,
    "involution_sectors": sectors,
}, indent=2))
