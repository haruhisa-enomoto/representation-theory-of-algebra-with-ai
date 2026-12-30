"""Verify the integer Cartan data for the rational 27,649-dimensional input."""

import hashlib
import json
from pathlib import Path

from sympy import GF, Matrix, zeros


def main() -> None:
    source = Path("data/gorenstein-symmetry-counterexample/schurian-hosts.json")
    raw = source.read_bytes()
    input_hash = hashlib.sha256(raw).hexdigest()
    assert input_hash == "ec7df158597a26b655f4d9d8641c56014594f300dedcb4a69dea1d83f5c143bb"
    record = json.loads(raw)["constructions"]["5376"]
    cartan = Matrix(record["cartan"])
    size = cartan.rows
    assert record["field"] == "Q"
    assert size == cartan.cols == len(record["vertices"]) == 41
    assert sum(cartan) == record["dimension"] == 27_649

    # The first twenty and the next twenty vertices are the two old blocks.
    # Inside each block the first two consecutive groups of five give a relation.
    kernel_relations = []
    for start in (0, 20):
        relation = zeros(size, 1)
        for index in range(5):
            relation[start + index] = -1
            relation[start + 5 + index] = 1
        assert cartan * relation == zeros(size, 1)
        assert cartan.T * relation == zeros(size, 1)
        kernel_relations.append(list(map(int, relation)))
    keep = [index for index in range(size) if index not in (5, 25)]
    minor = cartan.extract(keep, keep).det(method="domain-ge")
    assert minor == 5_368_709_120 and minor % 3 == 2

    # Multiplicities of U=(1-j)B and a solution D^T w = Dh.
    h = Matrix([1] * 40 + [0])
    witness_blocks = [16, 0, 39, 93, -404, 0, -1309, -2747]
    w = Matrix([value for value in witness_blocks for _ in range(5)] + [0])
    assert cartan.T * w == cartan * h
    mu = (h.T * cartan * h)[0]
    beta = (h.T * cartan * w)[0]
    alpha = (1 - mu) ** 2 - beta
    assert (mu, beta, alpha) == (26_880, -25_448_000, 747_928_641)

    # The ungraded Cartan at z=1 gives a separate integral obstruction.
    first_row = Matrix([[1]]).row_join(h.T * cartan)
    extension = first_row.col_join(zeros(size, 1).row_join(cartan))
    lower_crossing = first_row.T * first_row - extension.T
    cover = extension.row_join(extension.T).col_join(lower_crossing.row_join(extension))
    mod_19 = GF(19)
    ranks = (
        cover.to_DM(domain=mod_19).rank(),
        cover.col_join(cover.T).to_DM(domain=mod_19).rank(),
    )
    assert ranks == (79, 80)

    target = Path("data/gorenstein-symmetry-counterexample/faithful-scalar-action.json")
    certificate = {
        "input_sha256": input_hash,
        "input_key": "constructions.5376.cartan",
        "algebra_field": "Q",
        "cartan_size": size,
        "common_kernel_relations": kernel_relations,
        "omitted_minor_indices": [5, 25],
        "principal_minor_determinant": int(minor),
        "projective_multiplicities": list(map(int, h)),
        "nakayama_coefficients": list(map(int, w)),
        "endomorphism_dimension": int(mu),
        "nakayama_euler_pairing": int(beta),
        "reciprocal_coefficient": int(alpha),
        "rank_mod_19": ranks[0],
        "rank_stacked_with_transpose_mod_19": ranks[1],
    }
    target.write_text(json.dumps(certificate, indent=2) + "\n")
    print(f"{target}  {hashlib.sha256(target.read_bytes()).hexdigest()}")


if __name__ == "__main__":
    main()
