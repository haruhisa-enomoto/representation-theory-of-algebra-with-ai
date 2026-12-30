"""Verify saved syzygy approximations for the ordinary-equality tensor candidate."""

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
    check_left_syzygy_factorizations,
    left_syzygy_approximation,
    stable_syzygy_candidate,
    transpose_syzygy_unit,
    map_to_direct_sum,
    projective_preapproximation,
    remove_projective_cokernel_summands,
    remove_cokernel_summands_of_type,
)


def presentation():
    field = qpa.Field.prime(5)
    first_path = qpa.PathAlgebra(field, qpa.Quiver(
        ["a", "b"], [("a", "b", "h"), ("b", "b", "u")]
    ))
    h, u = [first_path.generator(name) for name in ("h", "u")]
    first = first_path.quotient([h*u, u*u])
    second_path = qpa.PathAlgebra(field, qpa.Quiver(
        ["s", "o"], [("s", "o", "p"), ("o", "o", "x"),
                     ("o", "o", "y"), ("o", "o", "z")]
    ))
    p, x, y, z = [second_path.generator(name) for name in ("p", "x", "y", "z")]
    relations = [x*x, y*y, z*z, z*y, y*x+(x*y).scale_left(field.element(2)),
                 z*x-x*z, y*z-x*z, p*x-(p*y).scale_left(field.element(3))]
    relations += [p*a*b for a, b in itertools.product([x, y, z], repeat=2)]
    second = second_path.quotient(relations)
    product = qpa.QuiverAlgebra.from_quotient_algebra(first).tensor_product(
        qpa.QuiverAlgebra.from_quotient_algebra(second)
    )
    return field, first, second, product


def load_module(record, algebra, quiver):
    dimensions = dict(zip(quiver.vertices, record["dimension_vector"]))
    assert len(record["dimension_vector"]) == len(quiver.vertices)
    assert len(record["arrow_matrices"]) == len(quiver.arrows)
    matrices = []
    for arrow, matrix in zip(quiver.arrows, record["arrow_matrices"]):
        if dimensions[arrow[0]] and dimensions[arrow[1]]:
            matrices.append((arrow[2], matrix))
        else:
            assert all(not row or not any(row) for row in matrix)
    return algebra.module_from_integer_matrices(record["dimension_vector"], matrices)


def load_map(record, algebra, quiver, field):
    source = load_module(record["source"], algebra, quiver)
    target = load_module(record["target"], algebra, quiver)
    return source.homomorphism_to(target, [
        [[field.element(c) for c in row] for row in matrix]
        for matrix in record["matrices"]
    ])


def integer_matrix(matrix):
    return [[int(str(c).split()[0]) for c in row] for row in matrix]


def serialize_map(morphism):
    def module_record(module):
        return {"dimension_vector": module.dimension_vector,
                "arrow_matrices": [integer_matrix(m) for m in module.arrow_matrices]}
    return {"source": module_record(morphism.source),
            "target": module_record(morphism.range),
            "matrices": [integer_matrix(m) for m in morphism.vertex_matrices]}


def build_second_unit(first_certificate):
    field, _, _, product = presentation()
    algebra, quiver = product.quotient, product.product_quiver.quiver
    first_map = load_map(first_certificate["maps"][0], algebra, quiver, field)
    module = first_map.cokernel().first_syzygy()
    unit = transpose_syzygy_unit(
        module, 3, algebra.indecomposable_projectives(),
        progress=lambda stage, index, mapping: print(
            stage, index, mapping.source.dimension_vector,
            mapping.range.dimension_vector, flush=True
        ),
    )
    return {
        "date": datetime.now().astimezone().isoformat(), "agent": "/root",
        "engine": "qpa-rust", "engine_version": version("qpa-rust"),
        "field": "GF(5)", "side": "right", "path_order": "left to right",
        "construction": "transpose_syzygy_unit, depth 3",
        "scope": "second stable unit; not a complete derived obstruction",
        **serialize_map(unit),
    }


def check_second_unit_corner(first_certificate, unit_record):
    field, _, _, product = presentation()
    algebra, quiver = product.quotient, product.product_quiver.quiver
    first_map = load_map(first_certificate["maps"][0], algebra, quiver, field)
    unit = load_map(unit_record, algebra, quiver, field)
    assert unit.source.isomorphic_to(first_map.cokernel().first_syzygy())
    assert unit.source.dimension_vector == [0, 3, 1, 43]
    assert unit.range.dimension_vector == [0, 300, 21, 676]
    assert not any(c for row in integer_matrix(unit.vertex_matrices[2]) for c in row)
    assert integer_matrix(unit.source.arrow_matrices[10]) == [[0]]
    projectives = algebra.indecomposable_projectives()
    basis = unit.source.hom_basis_to(projectives[0])
    assert all(not any(c for row in integer_matrix(mapping.vertex_matrices[2])
                       for c in row) for mapping in basis)
    return {
        "engine": "qpa-rust", "engine_version": version("qpa-rust"),
        "field": "GF(5)", "side": "right", "path_order": "left to right",
        "source_is_expected_second_input": True,
        "source_dimension_vector": unit.source.dimension_vector,
        "unit_target_dimension_vector": unit.range.dimension_vector,
        "unit_corner_map_zero": True,
        "hom_to_P_as_dimension": len(basis),
        "all_maps_to_P_as_zero_at_b_s": True,
        "verifies_universal_property": False,
        "scope": "source and corner checks; universality uses the recorded construction proof",
        "complete_derived_obstruction": False,
    }


def build_first(construction="iterated"):
    _, _, _, product = presentation()
    algebra = product.quotient
    module = algebra.module_from_integer_matrices([1, 0, 0, 0], []).nth_syzygy(2)
    approximation = left_syzygy_approximation(
        module, 3, algebra.indecomposable_projectives(), construction=construction
    )

    def serialize(module):
        return {"dimension_vector": module.dimension_vector,
                "arrow_matrices": [integer_matrix(m) for m in module.arrow_matrices]}

    return {
        "date": datetime.now().astimezone().isoformat(),
        "agent": "/root", "engine": "qpa-rust", "engine_version": version("qpa-rust"),
        "field": "GF(5)", "side": "right", "path_order": "left to right",
        "construction": construction,
        "maps": [{"source": serialize(module), "target": serialize(approximation.range),
                  "matrices": [integer_matrix(m) for m in approximation.vertex_matrices]}],
    }


def verify(certificate, first_only):
    field, first, second, product = presentation()
    algebra, quiver = product.quotient, product.product_quiver.quiver
    assert [int(a.dimension()) for a in (first, second, algebra)] == [4, 10, 40]
    assert quiver.vertices == ["a_s", "a_o", "b_s", "b_o"]
    assert quiver.arrows[10] == ("b_s", "b_s", "u_s")
    # Exact finite tests for the second factor's ordinary level-one premise.
    old = second.module_from_integer_matrices([0, 1], [])
    new = second.module_from_integer_matrices([1, 0], [])
    omega_new = new.first_syzygy()
    for module, depth in [(old, 1), (omega_new, 2)]:
        ambient = qpa.MatrixModule.direct_sum([
            stable_syzygy_candidate(module, depth), module.projective_cover().source
        ])
        assert module.is_in_additive_closure_of(ambient)
    assert all(not new.hom_basis_to(p) for p in second.indecomposable_projectives())
    print("Verified second-factor ordinary delooping data.", flush=True)

    projectives = algebra.indecomposable_projectives()
    y = algebra.module_from_integer_matrices([1, 0, 0, 0], [])
    expected = y.nth_syzygy(2)
    records = certificate["maps"][:1] if first_only else certificate["maps"]
    assert records
    dual_numbers = qpa.QuotientAlgebra.truncated(
        field, qpa.Quiver(["b"], [("b", "b", "u")]), 2
    )
    checks = []
    for index, record in enumerate(records):
        approximation = load_map(record, algebra, quiver, field)
        assert approximation.source.isomorphic_to(expected)
        assert approximation.is_injective
        candidate = stable_syzygy_candidate(approximation.source, 3)
        # This ambient module is already in Z_3 and avoids a much larger
        # second transpose calculation on the approximation target.
        ambient = qpa.MatrixModule.direct_sum([candidate, *projectives])
        assert approximation.range.is_in_additive_closure_of(ambient)
        print("Verified target membership for approximation", index, flush=True)
        check = check_left_syzygy_factorizations(approximation, 3, projectives)
        loop = integer_matrix(approximation.range.arrow_matrices[10])
        size = approximation.range.dimension_vector[2]
        restricted = dual_numbers.module_from_integer_matrices(
            [size], [("u", loop)] if size else []
        )
        check["target_dimension_vector"] = approximation.range.dimension_vector
        check["corner_is_projective"] = restricted.first_syzygy().is_zero
        source_size = approximation.source.dimension_vector[2]
        if source_size:
            restricted_source = dual_numbers.module_from_integer_matrices(
                [source_size], [("u", integer_matrix(
                    approximation.source.arrow_matrices[10]
                ))]
            )
            restricted_map = restricted_source.homomorphism_to(
                restricted, [approximation.vertex_matrices[2]]
            )
            envelope = restricted_source.injective_envelope()
            pushout = envelope.push_out_with(restricted_map)
            check["corner_map_factors_through_injective"] = (
                pushout is not None and pushout[0].is_split_monomorphism
            )
        else:
            check["corner_map_factors_through_injective"] = True
        # Keeping the entire first factor also permits projective summands
        # supported at a_s. The b_s corner alone need not preserve those.
        dimensions = approximation.range.dimension_vector
        actions = []
        if dimensions[0] and dimensions[2]:
            actions.append(("h", integer_matrix(approximation.range.arrow_matrices[8])))
        if dimensions[2]:
            actions.append(("u", loop))
        source_restriction = first.module_from_integer_matrices(
            [dimensions[0], dimensions[2]], actions
        )
        check["source_restriction_is_projective"] = source_restriction.first_syzygy().is_zero
        checks.append(check)
        print("Verified approximation", index, check, flush=True)
        expected = approximation.cokernel().first_syzygy()
    first_map = load_map(records[0], algebra, quiver, field)
    assert first_map.source.dimension_vector == [0, 3, 1, 9]
    assert integer_matrix(first_map.source.arrow_matrices[10]) == [[0]]
    assert checks[0]["corner_is_projective"]
    return {
        "engine": "qpa-rust", "engine_version": version("qpa-rust"),
        "field": "GF(5)", "side": "right", "path_order": "left to right",
        "algebra_dimensions": [4, 10, 40], "checks": checks,
        "ordinary_tensor_level_greater_than_two": True,
        "derived_obstruction_tests": [
            "projective A-restrictions at the B source vertex s",
            "injective-factor maps at the dual-number corner b_s",
        ],
        "complete_derived_obstruction": len(checks) == 3 and (
            all(check["source_restriction_is_projective"] for check in checks)
            or all(check["corner_map_factors_through_injective"] for check in checks)
        ),
    }


def build_second_reduced(certificate, unit_record):
    field, _, second, product = presentation()
    algebra, quiver = product.quotient, product.product_quiver.quiver
    unit = load_map(unit_record, algebra, quiver, field)
    approximation = map_to_direct_sum([
        unit, projective_preapproximation(unit.source, algebra.indecomposable_projectives())
    ])
    approximation = remove_projective_cokernel_summands(
        approximation, algebra.indecomposable_projectives(),
        progress=lambda count, mapping: print("projectives removed", count,
            mapping.range.dimension_vector, flush=True),
    )
    radical = second.indecomposable_projectives()[1].radical()
    xyz = [integer_matrix(matrix) for matrix in radical.arrow_matrices[1:4]]
    types = [
        algebra.module_from_integer_matrices([0,1,0,1], [("h_o", [[1]])]),
        algebra.module_from_integer_matrices([0,0,0,1], []),
        algebra.module_from_integer_matrices([0,0,1,3], [
            ("b_p", [[1,0,0]]), ("b_x", [[0,3,0],[0,0,0],[0,0,0]]),
            ("b_y", [[0,1,0],[0,0,0],[0,0,0]]),
            ("b_z", [[0,0,1],[0,0,0],[0,0,0]])]),
        algebra.module_from_integer_matrices([0,5,0,5], [
            (prefix+name, matrix) for prefix in ["a_", "b_"]
            for name, matrix in zip(["x", "y", "z"], xyz)
        ]+[("h_o", [[int(i==j) for j in range(5)] for i in range(5)])]),
        algebra.indecomposable_projectives()[3].radical(),
    ]
    removals = []
    for module_type in types:
        approximation, count = remove_cokernel_summands_of_type(approximation, module_type)
        removals.append(count)
        print("removed type", module_type.dimension_vector, count,
              approximation.range.dimension_vector, flush=True)
    approximation = approximation.left_minimal_version()[0]
    return {**certificate, "maps": [certificate["maps"][0], serialize_map(approximation)],
            "type_removals": removals,
            "scope": "two left Z_3 approximations; no derived counterexample"}


def check_terminal(certificate):
    field, _, _, product = presentation()
    algebra, quiver = product.quotient, product.product_quiver.quiver
    first, second = [load_map(record, algebra, quiver, field)
                     for record in certificate["maps"]]
    assert second.source.isomorphic_to(first.cokernel().first_syzygy())
    assert second.is_injective
    assert second.range.dimension_vector == [0,3,2,46]
    cokernel = second.cokernel()
    source = cokernel.first_syzygy()
    assert cokernel.dimension_vector == [0,0,1,3]
    assert source.isomorphic_to(cokernel)
    unit = transpose_syzygy_unit(source, 3, algebra.indecomposable_projectives())
    assert unit.is_isomorphism
    assert source.dimension_vector[2] == 1
    assert integer_matrix(source.arrow_matrices[10]) == [[0]]
    return {
        "engine": "qpa-rust", "engine_version": version("qpa-rust"),
        "field": "GF(5)", "side": "right", "path_order": "left to right",
        "second_target": second.range.dimension_vector,
        "cokernel": serialize_map(cokernel.identity())["source"],
        "third_source": serialize_map(source.identity())["source"],
        "third_unit": serialize_map(unit),
        "cokernel_is_periodic": True, "third_unit_is_isomorphism": True,
        "third_corner_map_factors_through_injective": False,
        "checks_prior_approximation_universality": False,
        "complete_derived_obstruction": False,
        "derived_level_two_certificate": False,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--certificate", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--first-only", action="store_true")
    parser.add_argument("--build-first", action="store_true")
    parser.add_argument("--construction", choices=["iterated", "transpose"],
                        default="iterated")
    parser.add_argument("--build-second-unit", action="store_true")
    parser.add_argument("--check-second-unit-corner", type=Path)
    parser.add_argument("--build-second-reduced", type=Path)
    parser.add_argument("--check-terminal", action="store_true")
    args = parser.parse_args()
    if args.build_second_reduced or args.check_terminal:
        certificate = json.loads(args.certificate.read_text())
        result = (build_second_reduced(certificate, json.loads(args.build_second_reduced.read_text()))
                  if args.build_second_reduced else check_terminal(certificate))
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2)+"\n")
        print("Saved:", args.output)
        return
    if args.build_second_unit:
        if args.build_first:
            parser.error("Build the first certificate before building its second unit")
        result = build_second_unit(json.loads(args.certificate.read_text()))
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result)+"\n")
        print("Saved second stable unit:", args.output)
        return
    if args.check_second_unit_corner:
        result = check_second_unit_corner(
            json.loads(args.certificate.read_text()),
            json.loads(args.check_second_unit_corner.read_text()),
        )
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2)+"\n")
        print(json.dumps(result, indent=2))
        return
    if args.build_first:
        args.certificate.parent.mkdir(parents=True, exist_ok=True)
        args.certificate.write_text(json.dumps(build_first(args.construction), indent=2)+"\n")
    result = verify(json.loads(args.certificate.read_text()), args.first_only)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
