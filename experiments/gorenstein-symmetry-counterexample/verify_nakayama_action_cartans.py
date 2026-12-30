"""Arithmetic from the ARC thread's 2026-10-10 exact corner dimensions."""
from sympy import Matrix, ZZ, zeros
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form


def projective_subgroup(cartan):
    span = hermite_normal_form(cartan.row_join(cartan.T))
    coordinates, parameters = span.gauss_jordan_solve(cartan.T)
    assert parameters.rows == 0 and all(value.is_integer for value in coordinates)
    assert span * coordinates == cartan.T
    return tuple(abs(int(x)) for x in smith_normal_form(coordinates, domain=ZZ).diagonal())


corner = Matrix([[20, 12, 16, 6], [12, 20, 16, 2], [16, 16, 24, 8], [6, 2, 8, 6]])
connection = Matrix([[436, 412, 672, 276], [412, 340, 608, 284],
                     [672, 608, 1024, 432], [276, 284, 432, 160]])
triangular = corner.row_join(zeros(4)).col_join(connection.row_join(corner))
z = Matrix([0, 0, 0, 1, 26, 30, 40, 13])
w = Matrix([256, 256, 400, 153, 6, 2, 8, 5])
endomorphism = triangular.row_join(z).col_join(w.T.row_join(Matrix([[13]])))
v = Matrix([1, -3, 4, -8, -1, 3, -4, -8, 16])
assert endomorphism * v == endomorphism.T * v == zeros(9, 1)
for cartan, expected in (
    (triangular, (1, 1, 1, 1, 1, 1, 4, 4)),
    (triangular.T, (1, 1, 1, 1, 1, 1, 4, 4)),
    (endomorphism, (1, 1, 1, 1, 1, 1, 1, 4)),
    (endomorphism.T, (1, 1, 1, 1, 1, 1, 1, 4)),
):
    factors = projective_subgroup(cartan)
    assert factors == expected
    print(sum(cartan), factors)
m = z + w
symmetric_transfer = (triangular + triangular.T).row_join(m).col_join(m.T.row_join(Matrix([[26]])))
assert sum(symmetric_transfer) == 17834 and all(x % 2 == 0 for x in symmetric_transfer)
print('Cartan null vector for 8917', tuple(v))
print('All 17834 Cartan entries even')

residue = Matrix([1, 1, 0, 1, 1, 1, 0, 1, 1])
for cartan, witness in [
    (endomorphism, Matrix([0, 1, 0, 2, 0, -1, 0, -2, 2])),
    (endomorphism.T, Matrix([0, 1, 0, 0, 0, -1, 0, 4, 2])),
]:
    assert all(x % 8 == 0 for x in cartan * witness)
    assert all(x % 8 == 0 for x in cartan.T * witness - 4 * residue)
    assert witness.dot(residue) % 2 == 0
    assert all(x % 2 == 0 for x in list(cartan[0, :]) + list(cartan[:, 0]))
print('Modulo-eight obstruction in both 8917 orientations')
