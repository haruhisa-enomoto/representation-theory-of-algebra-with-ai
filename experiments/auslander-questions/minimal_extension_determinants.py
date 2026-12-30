"""Check the determinantal criterion for minimal extension classes.

QPA computes translates and Hom spaces. Singular computes maximal minors,
radicals and homogeneous Groebner bases. Computations over Q and F_2 describe
the corresponding algebraic closures, not only their rational points.
"""

from __future__ import annotations

import argparse
from datetime import datetime
from importlib.metadata import version
import json
from pathlib import Path
import subprocess

import qpa


def scalar_text(value, characteristic):
    if characteristic:
        return str(value.representative)
    return f"({value.numerator}/{value.denominator})"


def minimal_space(coefficients, endpoint, characteristic):
    """Return the criterion for an indecomposable coefficient module.

    Supported exact base fields are Q and prime fields. Their perfection
    makes ideal radicals and the dimension of their linear parts commute
    with passage to an algebraic closure.
    """
    if coefficients.is_injective:
        return {"minimal_dimension": 0, "reason": "injective coefficient"}
    source = coefficients.tr_d()
    basis = source.hom_basis_to(endpoint) or []
    result = {"translate_dimensions": source.dimension_vector,
              "endpoint_dimensions": endpoint.dimension_vector,
              "hom_dimension": len(basis)}
    if not basis:
        return result | {"minimal_dimension": 0, "reason": "zero Hom space"}
    variables = [f"x{i+1}" for i in range(len(basis))]
    rows, columns = source.dimension, endpoint.dimension
    matrix = [["0"] * columns for _ in range(rows)]
    r0 = c0 = 0
    for vertex, (m, n) in enumerate(zip(source.dimension_vector,
                                        endpoint.dimension_vector, strict=True)):
        for r in range(m):
            for c in range(n):
                terms = [f"{scalar_text(f.vertex_matrices[vertex][r][c], characteristic)}*{x}"
                         for x, f in zip(variables, basis, strict=True)
                         if not f.vertex_matrices[vertex][r][c].is_zero]
                matrix[r0+r][c0+c] = "+".join(terms) or "0"
        r0 += m
        c0 += n
    defining = (f"ideal I=minor(M,{columns});" if rows >= columns
                else "ideal I=0;")
    script = f'''LIB "primdec.lib";
ring r={characteristic},({','.join(variables)}),dp;
matrix M[{rows}][{columns}]={','.join(x for row in matrix for x in row)};
{defining}
option(redSB);
ideal R=std(radical(I));
int count=0;
int j;
for(j=1;j<=size(I);j++){{if(I[j]!=0){{print("MINOR="+string(I[j]));}}}}
for(j=1;j<=size(R);j++){{
 if(R[j]!=0){{print("RADICAL="+string(R[j]));}}
 if(deg(R[j])==1){{count++;print("LINEAR="+string(R[j]));}}
}}
print("DIM="+string(count));
quit;
'''
    completed = subprocess.run(["Singular", "-q"], input=script, text=True,
                               capture_output=True, check=True)
    if "?" in completed.stdout or completed.stderr.strip():
        raise RuntimeError(completed.stdout + completed.stderr)
    parsed = {tag: [line.split("=", 1)[1] for line in completed.stdout.splitlines()
                    if line.startswith(tag + "=")]
              for tag in ("MINOR", "RADICAL", "LINEAR", "DIM")}
    assert len(parsed["DIM"]) == 1, completed.stdout
    return result | {"variables": variables, "generic_matrix": matrix,
                     "maximal_minors": parsed["MINOR"],
                     "radical_groebner_basis": parsed["RADICAL"],
                     "linear_basis": parsed["LINEAR"],
                     "minimal_dimension": int(parsed["DIM"][0]),
                     "singular_input": script}


def examples(field, characteristic):
    loop = qpa.QuotientAlgebra.truncated(
        field, qpa.Quiver(["v"], [("v", "v", "x")]), 3)
    simple = loop.simple_modules()[0]
    length_two = loop.module_from_integer_matrices([2], [("x", [[0, 1], [0, 0]])])
    projective = loop.indecomposable_projectives()[0]
    assert length_two.tr_d().isomorphic_to(length_two)
    assert simple.tr_d().isomorphic_to(simple)
    cases = [("local_length_two", length_two, length_two, 1, 1),
             ("local_endpoint_too_large", simple, length_two, 0, 1),
             ("injective_coefficient", projective, simple, 0, 0)]

    kronecker = qpa.QuotientAlgebra.truncated(
        field, qpa.Quiver(["1", "2"], [("1", "2", "a"), ("1", "2", "b")]), 2)
    b = kronecker.module_from_integer_matrices(
        [2, 1], [("a", [[1], [0]]), ("b", [[0], [1]])])
    a = b.d_tr()
    assert a.tr_d().isomorphic_to(b)
    assert len(b.hom_basis_to(b)) == 1
    cases.append(("kronecker_simple_endpoint", a, kronecker.simple_modules()[0], 2, 2))
    cases.append(("kronecker_zero_hom", a, kronecker.simple_modules()[1], 0, 0))

    d4 = qpa.QuotientAlgebra.truncated(field, qpa.Quiver(
        ["1", "2", "3", "4"],
        [("1", "3", "a"), ("2", "3", "b"), ("3", "4", "c")]), 3)
    c = d4.module_from_integer_matrices(
        [1, 1, 2, 1], [("a", [[1, 0]]), ("b", [[0, 1]]), ("c", [[1], [1]])])
    v = d4.module_from_integer_matrices([1, 1, 1, 0], [("a", [[1]]), ("b", [[1]])])
    assert c.d_tr().tr_d().isomorphic_to(c)
    assert len(c.hom_basis_to(c)) == len(v.hom_basis_to(v)) == 1
    cases.append(("d4_proper_quotient", c.d_tr(), v, 0, 2))

    records = []
    for name, a, v, expected_minimal, expected_ext in cases:
        record = minimal_space(a, v, characteristic)
        assert record["minimal_dimension"] == expected_minimal, (name, record)
        ext = v.ext1(a).dimension
        assert ext == expected_ext, (name, ext)
        records.append({"name": name, "coefficient_dimensions": a.dimension_vector,
                        "ext_dimension": ext, **record})
    return {"base_field": "Q" if not characteristic else f"F_{characteristic}",
            "geometric_field": "algebraic closure of the base field", "cases": records}


def main():
    parser = argparse.ArgumentParser(__doc__)
    parser.add_argument("--output", type=Path, default=Path(
        "data/auslander-questions/minimal-extension-determinants.json"))
    args = parser.parse_args()
    singular_version = subprocess.run(["Singular", "--version"], text=True,
                                     capture_output=True, check=True).stdout.splitlines()[0]
    result = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "agent": "/root", "qpa_rust_version": version("qpa-rust"),
        "singular_version": singular_version,
        "conventions": "QPA right modules, row action, traversal-order products",
        "scope": "Six fixed pairs over Q and F_2, with geometric rank loci over their algebraic closures",
        "checks": [examples(qpa.Field.rational(), 0), examples(qpa.Field.prime(2), 2)],
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(f"Verified 12 cases; wrote {args.output}")


if __name__ == "__main__":
    main()
