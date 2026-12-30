"""Certify degrees 0 through 6 of the rational seed's minimal bimodule resolution.

All module operations use Python QPA. The induced tensor-square term sizes
are arithmetic consequences of the computed projective multiplicities;
the large induced modules and the final counterexample are not constructed.
"""

import argparse
from datetime import datetime
from importlib.metadata import version
import json
from pathlib import Path
import platform
import time

import qpa


def scalar_string(value):
    numerator, denominator = value.numerator, value.denominator
    return numerator if denominator == "1" else numerator + "/" + denominator


def module_record(module):
    return {
        "dimension_vector": module.dimension_vector,
        "dimension": module.dimension,
        "arrow_matrices": [[[scalar_string(v) for v in row] for row in matrix]
                           for matrix in module.arrow_matrices],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    start = time.monotonic()
    field = qpa.Field.rational()
    quiver = qpa.Quiver(["e", "f"], [("e", "e", "x"), ("e", "f", "u"), ("f", "e", "t")])
    paths = qpa.PathAlgebra(field, quiver)
    x, u, t = [paths.generator(a) for a in ["x", "u", "t"]]
    quotient = paths.quotient([
        x * x,
        u * t * u - (x * u).scale_left(field.element(3)),
        t * u * t - (t * x).scale_left(field.element(6)),
    ])
    assert quotient.dimension() == "10"
    algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
    diagonal = algebra.algebra_as_module_over_enveloping_algebra()
    assert diagonal is not None and diagonal.dimension_vector == [4, 2, 2, 2]
    resolution = diagonal.projective_resolution()
    records = []
    previous_kernel = None
    previous_differential = None
    for degree in range(7):
        projective = resolution.object(degree)
        differential = resolution.differential(degree)
        kernel = differential.kernel()
        image = differential.image_module()
        assert projective.is_projective
        assert kernel.dimension_vector == [16, 10, 10, 6]
        assert projective.dimension == (52 if degree == 0 else 84)
        if degree == 0:
            assert differential.is_surjective
            assert projective.top().dimension_vector == [1, 0, 0, 1]
        else:
            assert differential.compose(previous_differential).is_zero
            assert image.dimension_vector == previous_kernel.dimension_vector
            assert differential.top().is_zero
            assert projective.top().dimension_vector == [1, 1, 1, 0]
        records.append({
            "degree": degree,
            "projective": module_record(projective),
            "projective_multiplicities": projective.top().dimension_vector,
            "kernel_dimension_vector": kernel.dimension_vector,
            "image_dimension_vector": image.dimension_vector,
            "differential_vertex_matrices": [
                [[scalar_string(v) for v in row] for row in matrix]
                for matrix in differential.vertex_matrices
            ],
        })
        previous_kernel, previous_differential = kernel, differential

    # Each left and right vertex projective of T has twice the dimension
    # of the corresponding C-projective. Hence induction multiplies each
    # C-bimodule projective dimension by four; external products then multiply.
    one_factor_sizes = [4 * record["projective"]["dimension"] for record in records]
    tensor_sizes = [sum(one_factor_sizes[i] * one_factor_sizes[n - i]
                        for i in range(n + 1)) for n in range(7)]
    assert tensor_sizes == [43264, 139776, 252672, 365568, 478464, 591360, 704256]
    output = {
        "schema": 1, "date": datetime.now().astimezone().isoformat(), "agent": "/root",
        "backend": {"name": "qpa-rust", "version": version("qpa-rust"),
                    "python": platform.python_version()},
        "field": "Q", "q": 2,
        "conventions": "QPA right enveloping modules; paths in traversal order; vertex and arrow order from QPA",
        "algebra_dimension": 10, "diagonal": module_record(diagonal),
        "resolution_terms": records,
        "verified_scope": "projective degrees 0..6; exact at diagonal and projective degrees 0..5; minimal differentials 1..6",
        "induced_one_factor_projective_dimensions": one_factor_sizes,
        "derived_tensor_square_projective_dimensions": tensor_sizes,
        "bar_tensor_square_projective_dimensions": [160000 * 100**n for n in range(7)],
        "large_modules_materialized": False,
        "elapsed_seconds": time.monotonic() - start,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({"output": str(args.output), "passed": True,
                      "projective_dimensions": [r["projective"]["dimension"] for r in records],
                      "induced_tensor_dimensions": tensor_sizes,
                      "elapsed_seconds": output["elapsed_seconds"]}))


if __name__ == "__main__":
    main()
