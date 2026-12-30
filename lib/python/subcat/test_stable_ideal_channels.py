from subcat.stable_ideal_channels import (
    GF2Basis,
    StableIdeals,
    pack_matrix,
    unpack_matrix,
)


def test_gf2_basis_reduces_to_canonical_signature():
    basis = GF2Basis()
    assert basis.add(0b110)
    assert basis.add(0b101)
    assert not basis.add(0b011)
    assert basis.signature() == (0b101, 0b011)
    assert basis.reduce(0b110) == 0


def test_matrix_pack_round_trip():
    rows = [[1, 0, 1], [0, 1, 1]]
    packed = pack_matrix(rows)
    assert unpack_matrix(packed, 2, 3) == [0b101, 0b110]


def test_stable_coordinate_ideal_arithmetic_on_two_scalar_vertices():
    data = {
        "dimensions": [1, 1],
        "injectives": [],
        "images": {
            (0, 0): [[1]],
            (0, 1): [[1]],
            (1, 0): [[1]],
            (1, 1): [[1]],
        },
    }
    algebra = StableIdeals(data)
    first = algebra.through(1 << 0)
    second = algebra.through(1 << 1)
    full = algebra.through(0b11)

    assert algebra.dimension(first) == 4
    assert algebra.signature(algebra.multiply(first, first)) == algebra.signature(first)
    assert algebra.signature(algebra.multiply(first, second)) == algebra.signature(full)
    assert algebra.block_signature(first, 0, 1) == (1,)
    assert algebra.signature(algebra.add_ideals(first, second)) == algebra.signature(full)
    assert algebra.is_subset(first, full)
