"""Check the small injective data and arithmetic for the 60,896-dimensional construction.

Actual quotient and module operations use Python QPA. The connecting bimodule
and final algebras are not materialized. Their dimensions and the Tachikawa I
bound are arithmetic consequences of the accompanying mathematical proof.
"""

import argparse
from datetime import datetime
from hashlib import sha256
from importlib.metadata import version
import json
from pathlib import Path
import platform
import re
import time

import qpa


def scalar_string(value):
    return value.numerator if value.denominator == "1" else value.numerator + "/" + value.denominator


def module_record(module):
    return {
        "dimension_vector": module.dimension_vector,
        "arrow_matrices": [
            [[scalar_string(value) for value in row] for row in matrix]
            for matrix in module.arrow_matrices
        ],
    }


def map_record(homomorphism):
    return [
        [[scalar_string(value) for value in row] for row in matrix]
        for matrix in homomorphism.vertex_matrices
    ]


def multiply_integer_matrices(left, right):
    # Only arithmetic with dimension formulas; not an algebra/module operation.
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--core-certificate", type=Path,
                        default=Path("data/auslander-reiten-counterexample/tensor-first-core.json"))
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    start = time.monotonic()
    source_bytes = args.core_certificate.read_bytes()
    source = json.loads(source_bytes)
    assert source["vertices"] == ["ee", "ef", "fe", "ff"]
    assert source["field"] == "Q" and source["dimension"] == 200
    assert len(source["arrows"]) == 13 and len(source["relations"]) == 26
    field = qpa.Field.rational()
    quiver = qpa.Quiver(source["vertices"], [tuple(arrow) for arrow in source["arrows"]])
    paths = qpa.PathAlgebra(field, quiver)

    def decode_relation(expression):
        # Restricted decoder for the predecessor certificate's exact format.
        terms = re.findall(r"\((-?\d+)\)\*([A-Za-z0-9_*^]+)", expression)
        assert "+".join(f"({c})*{word}" for c, word in terms) == expression
        result = paths.zero()
        for coefficient, word in terms:
            term = None
            for factor in word.split("*"):
                name, separator, exponent = factor.partition("^")
                for _ in range(int(exponent) if separator else 1):
                    term = paths.generator(name) if term is None else term * paths.generator(name)
            result = result + term.scale_left(field.element(int(coefficient)))
        return result

    core = paths.quotient([decode_relation(expression) for expression in source["relations"]])
    assert core.dimension() == "200"
    cartan = [module.dimension_vector for module in core.indecomposable_projectives()]
    assert cartan == [[32, 16, 16, 8], [16, 16, 8, 8],
                      [16, 8, 16, 8], [8, 8, 8, 8]]
    injective_records = []
    for side, algebra in [("right", core), ("left via opposite", core.opposite())]:
        simple = algebra.simple_modules()[3]
        first = simple.injective_envelope()
        quotient = first.cokernel()
        second = quotient.injective_envelope()
        assert first.is_injective and second.is_injective
        assert first.range.is_injective and second.range.is_injective
        assert first.range.is_projective and second.range.is_projective
        assert first.range.dimension == 32 and second.range.dimension == 96
        assert first.range.socle_inclusion().source.dimension_vector == [0, 0, 0, 1]
        assert second.range.socle_inclusion().source.dimension_vector == [0, 1, 1, 0]
        assert quotient.dimension_vector == [8, 8, 8, 7]
        injective_records.append({
            "side": side, "simple": module_record(simple),
            "first_injective": module_record(first.range),
            "first_inclusion": map_record(first),
            "cosyzygy": module_record(quotient),
            "second_injective": module_record(second.range),
            "second_inclusion": map_record(second),
            "injective_dimensions": [32, 96],
            "socle_multiplicities": [[0, 0, 0, 1], [0, 1, 1, 0]],
        })

    # The following are dimension formulas from the proof, not computations
    # of the corresponding large bimodules or their homology.
    enveloping_injectives = [32 * 32, 32 * 96 + 96 * 32]
    cosyzygies = [66864]
    cosyzygies.append(119616 - cosyzygies[-1])
    cosyzygies.append(91392 + enveloping_injectives[0] - cosyzygies[-1])
    cosyzygies.append(63168 + enveloping_injectives[1] - cosyzygies[-1])
    assert cosyzygies == [66864, 52752, 39664, 29648]

    adjacency = [[2, 1, 1, 0], [1, 1, 0, 1], [1, 0, 1, 1], [0, 1, 1, 0]]
    p, neighbours = [0, 0, 0, 1], [0, 1, 1, 0]
    coefficient = [[adjacency[i][j] - int(i == j)
                    + neighbours[i] * p[j] + p[i] * neighbours[j] - p[i] * p[j]
                    for j in range(4)] for i in range(4)]
    product = multiply_integer_matrices(coefficient, cartan)
    left_multiplicities = [[product[i][j] + 4 * int(i == j) for j in range(4)]
                           for i in range(4)]
    corners = multiply_integer_matrices(cartan, left_multiplicities)
    assert corners == [[4096, 2624, 2624, 1696], [2624, 1728, 1696, 1120],
                       [2624, 1696, 1728, 1120], [1696, 1120, 1120, 736]]
    assert [sum(row) for row in left_multiplicities] == [172, 140, 140, 132]
    f_dimension = sum(map(sum, corners))
    assert f_dimension == 30048 == 400 + cosyzygies[-1]

    fx = left_multiplicities[3]
    qx = [cartan[i][3] - p[i] for i in range(4)]
    lower_z = [fx[i] + qx[i] for i in range(4)]
    upper_nu_z = [corners[3][i] - left_multiplicities[3][i] + p[i] for i in range(4)]
    z_dimension = 1 + sum(lower_z)
    nu_z_dimension = sum(upper_nu_z) + sum(qx)
    raw_m_dimension = z_dimension + nu_z_dimension
    end_z_bound = 1 + lower_z[3]
    hom_z_nu_z_bound = upper_nu_z[3] + lower_z[1] + lower_z[2]
    end_raw_m_bound = end_z_bound + hom_z_nu_z_bound
    a_ii_dimension = 800 + 2 * f_dimension
    a_i_bound = a_ii_dimension + 2 * raw_m_dimension + end_raw_m_bound
    assert fx == [48, 32, 32, 20] and lower_z == [56, 40, 40, 27]
    assert upper_nu_z == [1648, 1088, 1088, 717]
    assert z_dimension == 164 and nu_z_dimension == 4572
    assert raw_m_dimension == 4736 and end_raw_m_bound == 825
    assert a_ii_dimension == 60896 and a_i_bound == 71193

    output = {
        "schema": 1, "date": datetime.now().astimezone().isoformat(), "agent": "/root",
        "backend": {"name": "qpa-rust", "version": version("qpa-rust"),
                    "python": platform.python_version()},
        "field": "Q", "source_certificate": str(args.core_certificate),
        "source_certificate_sha256": sha256(source_bytes).hexdigest(),
        "path_convention": "traversal order; right matrix modules, also over the opposite algebra",
        "cartan_matrix": cartan, "injective_records": injective_records,
        "verified_scope": "200-dimensional core Cartan matrix and first two injective envelopes of its ff-simple on both sides",
        "arithmetic_from_proof": {
            "enveloping_injective_dimensions": enveloping_injectives,
            "cosyzygy_dimensions": cosyzygies, "F_corner_dimensions": corners,
            "F_left_projective_multiplicity_matrix": left_multiplicities,
            "F_dimension": f_dimension, "FX_dimension_vector": fx,
            "Z_lower_dimension_vector": lower_z, "Z_dimension": z_dimension,
            "nu_Z_upper_dimension_vector": upper_nu_z,
            "nu_Z_dimension": nu_z_dimension, "raw_M_dimension": raw_m_dimension,
            "End_Z_upper_bound": end_z_bound,
            "Hom_Z_nu_Z_upper_bound": hom_z_nu_z_bound,
            "End_raw_M_upper_bound": end_raw_m_bound,
            "A_II_dimension": a_ii_dimension, "A_I_dimension_upper_bound": a_i_bound,
        },
        "large_modules_materialized": False,
        "elapsed_seconds": time.monotonic() - start,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({"passed": True, "output": str(args.output),
                      "enveloping_injective_dimensions": enveloping_injectives,
                      "F_dimension_from_proof": f_dimension,
                      "A_II_dimension_from_proof": a_ii_dimension,
                      "A_I_upper_bound_from_proof": a_i_bound,
                      "elapsed_seconds": output["elapsed_seconds"]}))


if __name__ == "__main__":
    main()
