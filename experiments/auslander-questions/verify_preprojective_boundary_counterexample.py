"""Finite certificate for the doubled Kronecker one-point extension.

QPA checks the explicit algebra, tilting object, almost split sequence,
and witness module. The unrestricted partition/AR-quiver assertion is
proved analytically in the accompanying note, not by this computation.
"""

import argparse
from datetime import datetime
from fractions import Fraction
from importlib.metadata import version
import json
from pathlib import Path

import qpa


ARROWS = [("v1", "v2", a) for a in ("a", "b")] + [
    ("v0", "v1", f"u{j}_{i}") for j in range(2) for i in range(3)
]
RELATIONS = [
    relation for j in range(2) for relation in
    (f"u{j}_0*b", f"u{j}_1*b-u{j}_0*a", f"u{j}_2*b-u{j}_1*a", f"u{j}_2*a")
]


def algebra(field_name):
    field = qpa.Field.rational() if field_name == "Q" else qpa.Field.prime(5)
    path = qpa.PathAlgebra(field, qpa.Quiver(["v0", "v1", "v2"], ARROWS))
    a, b = (path.generator(x) for x in ("a", "b"))
    relations = []
    for j in range(2):
        u, v, w = (path.generator(f"u{j}_{i}") for i in range(3))
        relations += [u * b, v * b - u * a, w * b - v * a, w * a]
    return path.quotient(relations)


def old_preinjective(A, n):
    actions = []
    if n:
        actions = [
            ("a", [[int(i == j) for j in range(n)] for i in range(n + 1)]),
            ("b", [[int(i == j + 1) for j in range(n)] for i in range(n + 1)]),
        ]
    return A.module_from_integer_matrices([0, n + 1, n], actions)


def serialize(module):
    def scalar_text(x):
        if x.representative is not None:
            return str(x.representative)
        return str(Fraction(int(x.numerator), int(x.denominator)))

    return {
        "dimension_vector": module.dimension_vector,
        "actions": {
            name: [[scalar_text(x) for x in row] for row in matrix]
            for (_, _, name), matrix in zip(ARROWS, module.arrow_matrices, strict=True)
            if matrix and matrix[0]
        },
    }


def deserialize(A, record):
    def scalar(x):
        value = Fraction(x)
        return A.field.element(value.numerator, value.denominator)

    module = qpa.QuiverAlgebra.from_quotient_algebra(A).right_module_over_path_algebra_with_dimensions(
        record["dimension_vector"],
        [(name, [[scalar(x) for x in row] for row in matrix])
         for name, matrix in record["actions"].items()],
    )
    assert module is not None
    return module


def check_field(field_name, saved=None):
    print(f"{field_name}: checking algebra and tilting module", flush=True)
    A = algebra(field_name)
    assert A.dimension() == "15"
    assert A.global_dimension_bounded(2) == "2"
    P = A.indecomposable_projectives()[0]
    I1, X, I3 = [old_preinjective(A, n) for n in (1, 2, 3)]
    assert P.dimension_vector == [1, 6, 4]
    summands = [P, X, I3]
    T = qpa.MatrixModule.direct_sum(summands)
    assert T.projective_dimension(1) == 1
    assert T.ext1(T).dimension == 0
    # Together with the three distinct brick summands below, these are
    # the hypotheses of the classical tilting criterion.
    hom_dimensions = [[len(S.hom_basis_to(R)) for R in summands] for S in summands]
    assert hom_dimensions == [[1, 0, 0], [2, 1, 0], [4, 2, 1]]

    end = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(summands)
    assert not end.relations_may_be_incomplete
    H = (end.quotient_algebra or end.path_algebra).opposite()
    assert H.dimension() == "11" and H.global_dimension_bounded(1) == "1"
    hereditary_projectives = [L.dimension_vector for L in H.indecomposable_projectives()]
    assert hereditary_projectives == [[1, 2, 4], [0, 1, 2], [0, 0, 1]]

    print(f"{field_name}: checking almost split sequence and witness", flush=True)
    left, right = X.almost_split_sequence("starting")
    expected_middle = qpa.MatrixModule.direct_sum([P, P, I1, I1])
    assert left.range.isomorphic_to(expected_middle)
    computed_M = right.range
    M = deserialize(A, saved["witness"]) if saved is not None else computed_M
    assert M.isomorphic_to(computed_M)
    assert M.dimension_vector == [2, 13, 8]
    assert M.radical_series()[0] == [2, 1, 0]
    assert len(M.hom_basis_to(M)) == 1

    old_actions = [
        (name, matrix) for (_, _, name), matrix in zip(ARROWS, M.arrow_matrices, strict=True)
        if name in ("a", "b")
    ]
    W = qpa.QuiverAlgebra.from_quotient_algebra(A).right_module_over_path_algebra_with_dimensions([0, 13, 8], old_actions)
    assert W is not None
    expected_old = qpa.MatrixModule.direct_sum([X, X, X, I1, I1])
    assert W.isomorphic_to(expected_old)
    # The old submodule reaches the old simple quotient in top M.
    assert W.dimension_vector[1:] == M.dimension_vector[1:]
    assert M.radical_series()[0][1] == 1

    result = {
        "field": field_name,
        "algebra_dimension": 15,
        "global_dimension": 2,
        "tilting_pd": 1,
        "tilting_ext1": 0,
        "hom_dimensions": hom_dimensions,
        "ordinary_end_dimension": 11,
        "ordinary_end_global_dimension": 1,
        "ordinary_end_projectives": hereditary_projectives,
        "as_start": X.dimension_vector,
        "as_middle": left.range.dimension_vector,
        "witness": serialize(M),
        "witness_top": M.radical_series()[0],
        "witness_end_dimension": 1,
        "old_restriction_summands": [[0, 3, 2]] * 3 + [[0, 2, 1]] * 2,
    }
    if saved is not None:
        for key, value in result.items():
            if key != "witness":
                assert saved[key] == value, key
    print(f"{field_name}: presentation, tilting equivalence data, source sequence, and witness verified", flush=True)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--output", type=Path)
    group.add_argument("--verify", type=Path)
    args = parser.parse_args()
    if args.verify:
        saved = json.loads(args.verify.read_text())
        assert saved["module_side"] == "right"
        assert saved["path_multiplication"] == "traversal order"
        assert saved["arrows"] == [list(a) for a in ARROWS]
        assert saved["relations"] == RELATIONS
        assert saved["status"] == "complete"
        assert [r["field"] for r in saved["checks"]] == ["Q", "GF(5)"]
        for record in saved["checks"]:
            check_field(record["field"], record)
    else:
        output = {
            "date": datetime.now().astimezone().isoformat(timespec="seconds"),
            "engine": f"qpa-rust {version('qpa-rust')} through Python",
            "module_side": "right",
            "path_multiplication": "traversal order",
            "arrows": ARROWS,
            "relations": RELATIONS,
            "scope": "Finite algebra/module certificate; the global partition assertion requires the analytic proof.",
            "status": "incomplete",
            "checks": [],
        }
        args.output.parent.mkdir(parents=True, exist_ok=True)
        try:
            for field in ("Q", "GF(5)"):
                output["checks"].append(check_field(field))
                args.output.write_text(json.dumps(output, indent=2) + "\n")
        except Exception as error:
            output["error"] = f"{type(error).__name__}: {error}"
            args.output.write_text(json.dumps(output, indent=2) + "\n")
            raise
        output["status"] = "complete"
        args.output.write_text(json.dumps(output, indent=2) + "\n")


if __name__ == "__main__":
    main()
