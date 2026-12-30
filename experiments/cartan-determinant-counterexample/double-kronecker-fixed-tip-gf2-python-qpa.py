#!/usr/bin/env python3
"""Close a 12-point determinant-negative fixed-tip variety over GF(2)."""

from __future__ import annotations

import argparse
import itertools
import json
from importlib.metadata import version
from pathlib import Path

import qpa


ARROWS = (
    ("v0", "v1", "a"),
    ("v0", "v1", "b"),
    ("v1", "v0", "c"),
    ("v1", "v0", "d"),
)
EXPECTED_TIPS = {"a*c", "c*b", "d*a", "d*b", "b*c*a*d"}
EXPECTED_NONTIPS = {
    "v0",
    "v1",
    "a",
    "b",
    "c",
    "d",
    "a*d",
    "b*c",
    "b*d",
    "c*a",
    "b*c*a",
    "c*a*d",
}


def linear_combination(terms):
    answer = None
    for coefficient, term in terms:
        if not coefficient:
            continue
        answer = term if answer is None else answer + term
    assert answer is not None
    return answer


def build(parameters):
    u, v, w, p, q, r = parameters
    parent = qpa.PathAlgebra(
        qpa.Field.prime(2),
        qpa.Quiver(["v0", "v1"], list(ARROWS)),
    )
    a, b, c, d = (parent.generator(name) for name in "abcd")
    relations = [
        a * c,
        linear_combination(((1, c * b), (u, c * a))),
        linear_combination(((1, d * a), (v, c * a))),
        linear_combination(((1, d * b), (w, c * a))),
        linear_combination(
            (
                (1, b * c * a * d),
                (p, a * d),
                (q, b * c),
                (r, b * d),
            )
        ),
    ]
    return parent, parent.quotient(relations)


def overlap_equations(parameters):
    u, v, w, p, q, r = parameters
    return {
        "p_plus_r_u": p ^ (r & u),
        "q_plus_r_v": q ^ (r & v),
        "p_v_plus_r_w": (p & v) ^ (r & w),
        "q_u_plus_r_w": (q & u) ^ (r & w),
    }


def reduced_tips_and_nontips(parent, quotient):
    reduced = quotient.groebner_basis.completely_reduced_basis()
    relations = reduced.as_list
    tips = {
        str(parent.tip_monomial_and_coefficient_of_vector([relation])[1])
        for relation in relations
    }
    nontips = {str(path) for path in reduced.nontips()}
    return relations, tips, nontips


def determinant(matrix):
    return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]


def second_syzygy_certificate(quotient):
    simple = quotient.simple_modules()[0]
    second_syzygy = simple.nth_syzygy(2)
    parts = second_syzygy.decompose()
    multiplicity = sum(part.isomorphic_to(simple) for part in parts)
    return {
        "simple_index": 0,
        "simple_dimension_vector": list(simple.dimension_vector),
        "second_syzygy_dimension_vector": list(
            second_syzygy.dimension_vector
        ),
        "summand_dimension_vectors": [
            list(part.dimension_vector) for part in parts
        ],
        "simple_summand_multiplicity": multiplicity,
        "certifies_infinite_projective_dimension": multiplicity > 0,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    rows = []
    for parameters in itertools.product(range(2), repeat=6):
        parent, quotient = build(parameters)
        reduced_relations, tips, nontips = reduced_tips_and_nontips(
            parent, quotient
        )
        equations = overlap_equations(parameters)
        equations_vanish = not any(equations.values())
        qpa_fixed_tip = (
            quotient.is_admissible
            and len(reduced_relations) == 5
            and tips == EXPECTED_TIPS
            and nontips == EXPECTED_NONTIPS
        )
        assert qpa_fixed_tip == equations_vanish
        if not qpa_fixed_tip:
            continue

        algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
        cartan = algebra.cartan_matrix()
        assert cartan is not None
        certificate = second_syzygy_certificate(quotient)
        row = {
            "parameters_u_v_w_p_q_r": list(parameters),
            "overlap_equations": equations,
            "reduced_groebner_basis": [
                str(relation) for relation in reduced_relations
            ],
            "nontips": sorted(nontips),
            "admissible": quotient.is_admissible,
            "algebra_dimension": int(quotient.dimension()),
            "cartan_matrix": cartan,
            "cartan_determinant": determinant(cartan),
            "genuinely_inhomogeneous": parameters[5] == 1,
            "second_syzygy_certificate": certificate,
        }
        assert row["algebra_dimension"] == 12
        assert row["cartan_matrix"] == [[4, 3], [3, 2]]
        assert row["cartan_determinant"] == -1
        assert certificate["simple_summand_multiplicity"] == 1
        rows.append(row)

    assert len(rows) == 12
    assert sum(row["genuinely_inhomogeneous"] for row in rows) == 4
    result = {
        "schema": "cartan-double-kronecker-fixed-tip-gf2-v1",
        "engine": "qpa-rust Python binding",
        "engine_version": version("qpa-rust"),
        "field": "GF(2)",
        "module_side": "right",
        "path_product_convention": "left to right",
        "quiver": "a,b:v0->v1 and c,d:v1->v0",
        "default_qpa_path_order": "length, then left lexicographic a<b<c<d",
        "fixed_tips": sorted(EXPECTED_TIPS),
        "seed_nontips": sorted(EXPECTED_NONTIPS),
        "relations": [
            "ac",
            "cb + u ca",
            "da + v ca",
            "db + w ca",
            "bcad + p ad + q bc + r bd",
        ],
        "parameter_order": ["u", "v", "w", "p", "q", "r"],
        "ambient_parameter_points": 64,
        "overlap_equations": [
            "p + r*u = 0",
            "q + r*v = 0",
            "p*v + r*w = 0",
            "q*u + r*w = 0",
        ],
        "equivalent_overlap_equations": [
            "p = r*u",
            "q = r*v",
            "r*(w + u*v) = 0",
        ],
        "fixed_tip_points": len(rows),
        "genuinely_inhomogeneous_points": sum(
            row["genuinely_inhomogeneous"] for row in rows
        ),
        "certified_infinite_global_dimension_points": sum(
            row["second_syzygy_certificate"][
                "certifies_infinite_projective_dimension"
            ]
            for row in rows
        ),
        "unresolved_points": sum(
            not row["second_syzygy_certificate"][
                "certifies_infinite_projective_dimension"
            ]
            for row in rows
        ),
        "rows": rows,
        "reproduction_command": (
            "uv run python experiments/cartan-determinant-counterexample/"
            "double-kronecker-fixed-tip-gf2-python-qpa.py "
            f"--output {args.output}"
        ),
    }
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(
        json.dumps(
            {
                "ambient_parameter_points": result[
                    "ambient_parameter_points"
                ],
                "fixed_tip_points": result["fixed_tip_points"],
                "genuinely_inhomogeneous_points": result[
                    "genuinely_inhomogeneous_points"
                ],
                "certified_infinite_global_dimension_points": result[
                    "certified_infinite_global_dimension_points"
                ],
                "unresolved_points": result["unresolved_points"],
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
