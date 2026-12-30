"""Certify a smooth integral specialization for the quartic receiver of dimension (49,29,19)."""

import hashlib
import json
import platform
from importlib.metadata import version
from pathlib import Path

import numpy as np
import qpa


ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "data/gorenstein-symmetry-counterexample/quartic-lifted-receiver.json"
PRIME = 31
PENCIL = [
    [[0, -1, 1, -1], [0, 0, -1, 0], [0, 0, 0, 1], [0, 0, -1, -1]],
    [[0, 0, 0, 0], [0, 0, -1, 0], [0, 0, 1, -1], [1, 0, 0, 0]],
    [[0, 1, 0, -1], [1, -1, 0, 0], [-1, -1, 0, -1], [1, 1, 0, -1]],
]

# Matrices act on right rows. Each coefficient in the two generator lists is an integer residue.
FIRST = [
    [[0, 0, 1, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 0, 1]],
    [[1, 22, 21, 0, 0, 0, 0], [1, 13, 0, 30, 0, 0, 0], [1, 2, 0, 0, 13, 0, 0], [1, 22, 0, 0, 0, 21, 0], [1, 7, 0, 0, 0, 0, 0]],
    [[14, 29, 12, 0, 0, 0, 0], [2, 4, 0, 18, 0, 0, 0], [25, 9, 0, 0, 26, 0, 0], [1, 29, 0, 0, 0, 4, 0], [11, 12, 0, 0, 0, 0, 7]],
    [[2, 13, 27, 0, 0, 0, 0], [22, 17, 0, 20, 0, 0, 0], [12, 0, 0, 0, 0, 0, 0], [2, 13, 0, 0, 0, 27, 0], [1, 5, 0, 0, 0, 0, 9]],
]
LAST = [
    [[19, 17, 23, 0, 0, 0, 0, 0], [25, 22, 18, 0, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 0, 0, 1]],
    [[9, 17, 2, 0, 0, 0, 0, 0], [9, 22, 18, 0, 0, 0, 0, 0], [23, 4, 27, 9, 0, 0, 0, 0], [3, 24, 28, 0, 9, 0, 0, 0], [28, 11, 24, 0, 0, 9, 0, 0], [30, 7, 11, 0, 0, 0, 15, 0], [1, 4, 27, 0, 0, 0, 0, 28]],
    [[8, 0, 8, 0, 0, 0, 0, 0], [22, 2, 24, 0, 0, 0, 0, 0], [26, 7, 2, 25, 0, 0, 0, 0], [22, 10, 13, 0, 28, 0, 0, 0], [1, 27, 27, 0, 0, 30, 0, 0], [21, 27, 9, 0, 0, 0, 3, 0], [17, 14, 18, 0, 0, 0, 0, 17]],
]


def quartic_algebra():
    field = qpa.Field.prime(PRIME)
    arrows = [("1", "2", f"a{i}") for i in range(4)] + [("2", "3", f"b{i}") for i in range(3)]
    path = qpa.PathAlgebra(field, qpa.Quiver(["1", "2", "3"], arrows))
    relations = []
    for r in range(4):
        terms = []
        for a in range(4):
            for b in range(3):
                coefficient = PENCIL[b][r][a]
                if coefficient:
                    terms.append((path.generator(f"a{a}") * path.generator(f"b{b}")).scale_left(field.element(coefficient)))
        relations.append(sum(terms[1:], terms[0]))
    result = path.quotient(relations)
    assert int(result.dimension()) == 18
    return result


def smooth_point():
    first = np.array(FIRST, dtype=np.int64)
    last = np.array(LAST, dtype=np.int64)
    pencil = np.array(PENCIL, dtype=np.int64)
    relations = np.einsum("bra,axj,bjy->rxy", pencil, first, last)
    assert not np.any(relations % PRIME)
    left = np.einsum("bra,bjy,xg->rxyagj", pencil, last, np.eye(5, dtype=np.int64))
    right = np.einsum("bra,axj,yh->rxybjh", pencil, first, np.eye(8, dtype=np.int64))
    jacobian = np.hstack((left.reshape(160, 140), right.reshape(160, 168))) % PRIME
    # Select a square minor invertible over the residue field, recording its determinant.
    pivots = []
    determinant = 1
    for column in range(jacobian.shape[1]):
        n = len(pivots)
        nz = np.flatnonzero(jacobian[n:, column])
        if not len(nz):
            continue
        i = n + int(nz[0])
        if i != n:
            jacobian[[i, n]] = jacobian[[n, i]]
            determinant = -determinant
        leading = int(jacobian[n, column])
        determinant = determinant * leading % PRIME
        jacobian[n] = jacobian[n] * pow(leading, -1, PRIME) % PRIME
        jacobian[n+1:] = (jacobian[n+1:] - jacobian[n+1:, column:column+1] * jacobian[n]) % PRIME
        pivots.append(column)
        if len(pivots) == 160:
            break
    assert len(pivots) == 160 and determinant
    return pivots, determinant


def ext_dimensions(source, target):
    return [source.hom_dimension_to(target), source.ext1_dimension(target), source.nth_syzygy(1).ext1_dimension(target)]


def pure_second_shift(module):
    resolution = module.projective_resolution()
    assert resolution.object(3).is_zero
    first = resolution.differential(1).nakayama()
    second = resolution.differential(2).nakayama()
    assert second.compose(first).is_zero
    assert first.cokernel().is_zero
    assert second.image_module().dimension_vector == first.kernel().dimension_vector
    return second.kernel()


def main():
    pivots, determinant = smooth_point()
    algebra = quartic_algebra()
    arrows = [(f"a{i}", m) for i, m in enumerate(FIRST)] + [(f"b{i}", m) for i, m in enumerate(LAST)]
    z = algebra.module_from_matrices([5, 7, 8], arrows)
    k = pure_second_shift(z)
    y = pure_second_shift(k)
    odd = pure_second_shift(y)
    assert [k.dimension_vector, y.dimension_vector, odd.dimension_vector] == [[9, 8, 7], [49, 29, 19], [405, 217, 128]]
    groups = {}
    for i, name in enumerate(("F", "V")):
        t = algebra.module_from_matrices([1, 1, 1], [(f"a{i}", [[1]]), (f"b{i}", [[1]])])
        groups[f"{name},Z"] = ext_dimensions(t, z)
        groups[f"K,{name}"] = ext_dimensions(k, t)
        assert groups[f"{name},Z"] == groups[f"K,{name}"] == [0, 0, 0]
        twice = pure_second_shift(pure_second_shift(t))
        assert twice.dimension_vector == [41, 22, 13]
        groups[f"N2_{name},Z"] = ext_dimensions(twice, z)
        assert groups[f"N2_{name},Z"] == [0, 0, 99]
    certificate = {"witness_field": "Q_31 (characteristic zero)", "residue_prime": PRIME,
                   "module_convention": "right rows over the opposite of the paper-left algebra",
                   "python": platform.python_version(), "qpa-rust": version("qpa-rust"), "numpy": np.__version__,
                   "verifier_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                   "jacobian_shape": [160, 308], "minor_columns_zero_based": pivots,
                   "minor_determinant_mod_31": determinant, "shifted_serre_vectors": [k.dimension_vector, y.dimension_vector, odd.dimension_vector],
                   "ext_dimensions_over_residue_field": groups, "first_arrows_of_Z_mod_31": FIRST,
                   "last_arrows_of_Z_mod_31": LAST}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(certificate, indent=2) + "\n")
    print(OUTPUT)


if __name__ == "__main__":
    main()
