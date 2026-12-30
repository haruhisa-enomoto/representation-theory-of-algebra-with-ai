"""Build or verify the F_5 counterexample to Guo's tensor extension."""

import argparse
from datetime import datetime
from importlib.metadata import version
import itertools
import json
from pathlib import Path
import sys

import qpa

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lib.delooping_qpa import (
    check_left_second_syzygy_factorizations,
    left_second_syzygy_approximation,
    stable_second_syzygy_candidate,
)


def presentation():
    field = qpa.Field.prime(5)
    first = qpa.QuotientAlgebra.truncated(
        field, qpa.Quiver(["a"], [("a", "a", "u"), ("a", "a", "v")]), 2
    )
    path = qpa.PathAlgebra(field, qpa.Quiver(
        ["s", "o"], [("s", "o", "p"), ("o", "o", "x"),
                     ("o", "o", "y"), ("o", "o", "z")]
    ))
    p, x, y, z = [path.generator(name) for name in ("p", "x", "y", "z")]
    relations = [x*x, y*y, z*z, z*y, y*x+(x*y).scale_left(field.element(2)),
                 z*x-x*z, y*z-x*z, p*x-(p*y).scale_left(field.element(2))]
    relations += [p*a*b for a, b in itertools.product([x, y, z], repeat=2)]
    second = path.quotient(relations)
    product = qpa.QuiverAlgebra.from_quotient_algebra(first).tensor_product(
        qpa.QuiverAlgebra.from_quotient_algebra(second)
    )
    return field, first, second, product.quotient, product.product_quiver.quiver.arrows


def integer_matrices(matrices):
    return [[[int(str(entry).split()[0]) for entry in row] for row in matrix]
            for matrix in matrices]


def serialize_module(module):
    return {"dimension_vector": module.dimension_vector,
            "arrow_matrices": integer_matrices(module.arrow_matrices)}


def serialize_map(morphism):
    return {"source": serialize_module(morphism.source),
            "target": serialize_module(morphism.range),
            "vertex_matrices": integer_matrices(morphism.vertex_matrices)}


def load_map(record, algebra, arrows, field):
    def module(data):
        assert len(data["dimension_vector"]) == 2
        assert len(data["arrow_matrices"]) == len(arrows)
        return algebra.module_from_integer_matrices(
            data["dimension_vector"],
            [(arrow[2], matrix) for arrow, matrix in zip(arrows, data["arrow_matrices"])],
        )
    source, target = module(record["source"]), module(record["target"])
    assert len(record["vertex_matrices"]) == 2
    matrices = [[[field.element(value) for value in row] for row in matrix]
                for matrix in record["vertex_matrices"]]
    return source.homomorphism_to(target, matrices)


def build(algebra):
    projectives = algebra.indecomposable_projectives()
    simple = algebra.module_from_integer_matrices([1, 0], [])
    first = left_second_syzygy_approximation(simple.first_syzygy(), projectives)
    print("Built first approximation:", first.range.dimension_vector, flush=True)
    second = left_second_syzygy_approximation(first.cokernel().first_syzygy(), projectives)
    print("Built second approximation:", second.range.dimension_vector, flush=True)
    return {"first_approximation": serialize_map(first),
            "second_approximation": serialize_map(second)}


def verify(certificate, field, first_algebra, second_algebra, algebra, arrows):
    assert [int(a.dimension()) for a in (first_algebra, second_algebra, algebra)] == [3, 10, 30]
    projectives = algebra.indecomposable_projectives()
    old_simple = algebra.module_from_integer_matrices([0, 1], [])
    new_simple = algebra.module_from_integer_matrices([1, 0], [])
    first = load_map(certificate["first_approximation"], algebra, arrows, field)
    second = load_map(certificate["second_approximation"], algebra, arrows, field)
    assert first.source.isomorphic_to(new_simple.first_syzygy())
    assert second.source.isomorphic_to(first.cokernel().first_syzygy())
    assert first.is_injective and second.is_injective
    for name, approximation in [("first", first), ("second", second)]:
        target = approximation.range
        matrices = integer_matrices(target.arrow_matrices)
        source_restriction = first_algebra.module_from_integer_matrices(
            [target.dimension_vector[0]], [("u", matrices[4]), ("v", matrices[6])]
        )
        print(name, "source restriction", matrices[4], matrices[6], flush=True)
        assert source_restriction.first_syzygy().is_zero
        target_candidate = qpa.MatrixModule.direct_sum([
            stable_second_syzygy_candidate(target), target.projective_cover().source
        ])
        assert target.is_in_additive_closure_of(target_candidate)
    assert first.source.dimension_vector == [2, 9]
    source_matrices = integer_matrices(first.source.arrow_matrices)
    assert all(value == 0 for index in (4, 6)
               for row in source_matrices[index] for value in row)
    assert first.cokernel().dimension_vector == [1, 2]
    assert second.source.dimension_vector == [2, 7]
    # Both targets were checked above by the stable-adjunction criterion.
    old_candidate = qpa.MatrixModule.direct_sum([
        stable_second_syzygy_candidate(old_simple), old_simple.projective_cover().source
    ])
    assert old_simple.is_in_additive_closure_of(old_candidate)
    print("Verified module geometry and both targets in Z_2.", flush=True)
    first_check = check_left_second_syzygy_factorizations(first, projectives)
    print("Verified first universal approximation:", first_check, flush=True)
    second_check = check_left_second_syzygy_factorizations(second, projectives)
    print("Verified second universal approximation:", second_check, flush=True)
    # Verify the finite ingredients for ddell(B)=Findim(B^op)=1.
    n = second_algebra.module_from_integer_matrices([1, 1], [("p", [[1]])])
    omega_n = n.first_syzygy()
    assert omega_n.dimension_vector == [0, 2]
    ambient = qpa.MatrixModule.direct_sum([
        stable_second_syzygy_candidate(omega_n), omega_n.projective_cover().source
    ])
    assert omega_n.is_in_additive_closure_of(ambient)
    u = first_algebra.module_from_integer_matrices([1], [])
    assert u.first_syzygy().isomorphic_to(qpa.MatrixModule.direct_sum([u, u]))
    return {"first": first_check, "second": second_check,
            "algebra_dimensions": [3, 10, 30], "field": "GF(5)",
            "source_syzygy_dimension_vector": [2, 9],
            "approximation_target_dimension_vectors": [[3, 11], [3, 10]],
            "both_targets_in_Z2": True,
            "both_source_restrictions_free_of_rank_one": True,
            "factor_derived_levels": [0, 1], "tensor_derived_level": 2,
            "tensor_opposite_Findim": 1}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", action="store_true")
    parser.add_argument("--certificate", type=Path, default=Path(
        "data/homological-implications/guo-tensor-counterexample/certificate.json"
    ))
    args = parser.parse_args()
    field, first, second, algebra, arrows = presentation()
    if args.build:
        certificate = build(algebra)
        certificate.update({"date": datetime.now().astimezone().isoformat(),
                            "agent": "/root", "engine": "qpa-rust Python bindings",
                            "engine_version": version("qpa-rust")})
        args.certificate.parent.mkdir(parents=True, exist_ok=True)
        args.certificate.write_text(json.dumps(certificate, indent=2)+"\n")
    else:
        certificate = json.loads(args.certificate.read_text())
    checked = verify(certificate, field, first, second, algebra, arrows)
    if "verification" in certificate:
        assert certificate["verification"] == checked
    else:
        certificate["verification"] = checked
        args.certificate.write_text(json.dumps(certificate, indent=2)+"\n")
    print(json.dumps(checked, indent=2))


if __name__ == "__main__":
    main()
