#!/usr/bin/env python3
"""Exact rational sink-quotient brick certificate; no experiment imports.

The four matrices are copied from the first four arrow actions of N_F in
cotilting/higher_serre_modules.json, SHA256
 d011cf6373d12a095bb499984b95c6ef0d89ae886bb13170c589b6012ae2a9bf.
The program constructs only the 16-dimensional quotient module over the
6-dimensional four-arrow Kronecker algebra. It computes its endomorphisms;
the displayed self-Ext dimension is derived from the hereditary Euler form.
"""
from __future__ import annotations
import argparse
import hashlib
import importlib.metadata
import json
from pathlib import Path
import qpa

MATRICES = [[[[1, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1]], [[0, 1], [0, 1], [0, 1], [0, 1], [1, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1]], [[0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [1, 1], [0, 1], [0, 1], [0, 1], [0, 1]], [[0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [1, 1], [0, 1]]], [[[0, 1], [1, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1]], [[0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [1, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1]], [[0, 1], [0, 1], [-6, 1], [0, 1], [4, 7], [-5, 7], [0, 1], [2, 1], [0, 1], [0, 1], [0, 1], [0, 1]], [[0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [2, 3], [0, 1], [-2, 3], [0, 1], [-1, 1], [0, 1]]], [[[0, 1], [0, 1], [1, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1]], [[0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [1, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1]], [[0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [1, 1], [0, 1], [0, 1], [0, 1]], [[0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [1, 1]]], [[[0, 1], [0, 1], [0, 1], [1, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1]], [[-1, 1], [1, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1]], [[0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1], [1, 1], [0, 1], [0, 1]], [[0, 1], [0, 1], [2, 1], [0, 1], [2, 21], [-2, 7], [0, 1], [-2, 3], [0, 1], [0, 1], [0, 1], [0, 1]]]]
SOURCE_SHA256 = "d011cf6373d12a095bb499984b95c6ef0d89ae886bb13170c589b6012ae2a9bf"


def build():
    field = qpa.Field.rational()
    arrows = [("1", "2", f"a{i}") for i in range(1, 5)]
    quiver = qpa.Quiver(["1", "2"], arrows)
    algebra = qpa.PathAlgebra(field, quiver)
    wrapper = qpa.QuiverAlgebra.from_path_algebra(algebra)
    matrices = [[[field.element(n, d) for n, d in row] for row in matrix]
                for matrix in MATRICES]
    module = wrapper.right_module_over_path_algebra_with_dimensions(
        [4, 12], [(f"a{i+1}", matrix) for i, matrix in enumerate(matrices)])
    return module


def rational_matrix(matrix):
    return [[[int(x.numerator), int(x.denominator)] for x in row]
            for row in matrix]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    module = build()
    basis = module.hom_basis_to(module)
    assert module.dimension_vector == [4, 12]
    assert len(basis) == 1
    # The identity is nonzero, so End dimension one implies End = Q.
    assert not module.is_zero and module.identity().is_isomorphism
    euler = 4**2 + 12**2 - 4*4*12
    result = {
        "engine": "qpa-rust", "engine_version": importlib.metadata.version("qpa-rust"),
        "field": "Q", "module_convention": "QPA row-action right modules",
        "quiver": {"vertices": ["1", "2"],
                   "arrows": [["1", "2", f"a{i}"] for i in range(1, 5)],
                   "relations": []},
        "source_module": "sink quotient of N_F = S_A^-1(F)[2]",
        "source_bundle_sha256": SOURCE_SHA256,
        "program_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "dimension_vector": module.dimension_vector,
        "arrow_matrices": MATRICES,
        "endomorphism_dimension": len(basis),
        "endomorphism_basis_vertex_matrices": [
            [rational_matrix(matrix) for matrix in f.vertex_matrices] for f in basis],
        "euler_self_pairing": euler,
        "self_ext1_dimension_from_hereditary_euler_formula": len(basis)-euler,
        "computed_scope": "Only construction and Hom(M,M) for this rational 16-dimensional module.",
        "derived_scope": "Ext1 dimension follows from the hereditary Euler formula, not a separate resolution computation.",
    }
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2)+"\n")
        print(json.dumps({"output": str(args.output), "End": len(basis),
                          "euler": euler, "Ext1_derived": len(basis)-euler}))
    else:
        print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
