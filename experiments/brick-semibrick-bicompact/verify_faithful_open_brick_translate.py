"""Verify the explicit faithful open brick and its nonbrick AR translate.

Run from the repository root with uv run python and this file's path.
All algebra and module operations use the QPA Rust port's Python binding.
Openness and the all-field assertion are proved in the accompanying note.
"""

import json
import platform
from datetime import datetime
from importlib.metadata import version
from pathlib import Path

import qpa


def jordan_blocks(*sizes):
    matrix = [[0] * sum(sizes) for _ in range(sum(sizes))]
    offset = 0
    for size in sizes:
        for index in range(offset, offset + size - 1):
            matrix[index][index + 1] = 1
        offset += size
    return matrix


B_INPUT = {
    "dimension_vector": [2, 5],
    "b": [[1, 0, 0, 0, 0], [0, 1, 0, 0, 1]],
    "a": jordan_blocks(4, 1),
}
X_INPUT = {
    "dimension_vector": [3, 8],
    "b": [
        [1, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 1, 0, 0],
        [0, 1, 0, 0, 0, 0, 0, 1],
    ],
    "a": jordan_blocks(4, 4),
}


def verify(field, name):
    quiver = qpa.Quiver(["1", "2"], [("1", "2", "b"), ("2", "2", "a")])
    path_algebra = qpa.PathAlgebra(field, quiver)
    algebra = path_algebra.quotient([path_algebra.generator("a").pow(4)])

    def module(data):
        return algebra.module_from_integer_matrices(
            data["dimension_vector"], [("b", data["b"]), ("a", data["a"])]
        )

    brick, translated = module(B_INPUT), module(X_INPUT)
    radical = [
        translated.endomorphism_from_matrix(matrix)
        for matrix in translated.endomorphism_algebra().radical_basis_matrices
    ]
    result = {
        "field": name,
        "B_end_dimension": len(brick.hom_basis_to(brick)),
        "B_annihilator_dimension": len(brick.annihilator()),
        "B_self_ext1_dimension": brick.ext1(brick).dimension,
        "tau_X_is_B": translated.d_tr().isomorphic_to(brick),
        "tau_inverse_B_is_X": brick.tr_d().isomorphic_to(translated),
        "X_end_dimension": len(translated.hom_basis_to(translated)),
        "X_end_radical_dimension": len(radical),
        "X_end_radical_square_zero": all(
            left.compose(right).is_zero for left in radical for right in radical
        ),
        "X_projective_factor_end_dimension": len(
            translated.hom_factoring_through_projectives_to(translated)
        ),
        "X_projective_dimension": translated.projective_dimension(1),
        "X_self_ext1_dimension": translated.ext1(translated).dimension,
        "X_projective_cover_dimension_vector": translated.projective_cover().source.dimension_vector,
        "X_syzygy_dimension_vector": translated.first_syzygy().dimension_vector,
    }
    expected = {
        "field": name,
        "B_end_dimension": 1,
        "B_annihilator_dimension": 0,
        "B_self_ext1_dimension": 1,
        "tau_X_is_B": True,
        "tau_inverse_B_is_X": True,
        "X_end_dimension": 3,
        "X_end_radical_dimension": 2,
        "X_end_radical_square_zero": True,
        "X_projective_factor_end_dimension": 2,
        "X_projective_dimension": 1,
        "X_self_ext1_dimension": 2,
        "X_projective_cover_dimension_vector": [3, 16],
        "X_syzygy_dimension_vector": [0, 8],
    }
    if result != expected:
        raise AssertionError({"actual": result, "expected": expected})
    return result


def main():
    output = Path("data/brick-semibrick-bicompact/faithful-open-brick-translate.json")
    certificate = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "agent": "codex",
        "engine": "QPA Rust port, Python binding",
        "qpa_rust_version": version("qpa-rust"),
        "python_version": platform.python_version(),
        "conventions": "right modules; row-vector actions; paths in traversal order",
        "algebra": {"vertices": ["1", "2"], "arrows": [["1", "2", "b"], ["2", "2", "a"]], "relations": ["a^4"]},
        "inputs": {"B": B_INPUT, "X": X_INPUT},
        "results": [verify(qpa.Field.rational(), "Q"), verify(qpa.Field.prime(2), "F_2")],
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(certificate, indent=2) + "\n")
    print(json.dumps(certificate, indent=2))


if __name__ == "__main__":
    main()
