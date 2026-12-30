"""Closed certificates for cyclic endomorphism seeds, not a Demonet refutation.

Check three low-Loewy orbit quotients, one Jordan-top quotient, and a
finite complete cone cover for one 45-dimensional endomorphism algebra.
The general quotient theorems are proved in the associated note.
"""
from __future__ import annotations

import importlib.metadata
import json
import random
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

import qpa
from lib.ringel_zhang_qpa import build_ringel_zhang_template
from lib.two_term_complexes_qpa import two_term_shifted_hom_dimension as E

OUTPUT = ROOT / "data/brick-semibrick-bicompact/cyclic-endomorphism-obstructions.json"
PARAMETERS = [-2, -1, 0, 1, 2]
FAN_VECTORS = [
    (1, 0), (0, 1), (-1, 3), (-1, 2), (-2, 3), (-1, 1),
    (-3, 2), (-2, 1), (-3, 1), (-1, 0), (0, -1),
    (1, -1), (3, -2), (2, -1), (3, -1),
]


def jordan_module(template, size, alpha):
    matrices = {name: [[0]*(3*size) for _ in range(3*size)] for name in "xyz"}
    for i in range(size):
        matrices["x"][i][size+i] = alpha
        if i+1 < size:
            matrices["x"][i][size+i+1] = 1
        matrices["y"][i][size+i] = 1
        matrices["z"][i][2*size+i] = 1
    return template.qpa_algebra.module_from_integer_matrices(
        [3*size], list(matrices.items()))


def endomorphism_algebra(modules, expected_dimension):
    result = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(modules)
    assert not result.relations_may_be_incomplete
    algebra = result.quotient_algebra
    assert algebra is not None and int(algebra.dimension()) == expected_dimension
    return algebra


def target_algebra(field, kind):
    if kind == "kronecker":
        return qpa.PathAlgebra(field, qpa.Quiver(
            ["s", "t"], [("s", "t", "p"), ("s", "t", "q")]))
    if kind == "triangle":
        return qpa.PathAlgebra(field, qpa.Quiver(
            ["s", "m", "t"], [("s", "m", "p"), ("m", "t", "q"),
                                  ("s", "t", "r")]))
    if kind == "framed_four":
        parent = qpa.PathAlgebra(field, qpa.Quiver(
            ["s", "t"], [("s", "t", "a"), ("t", "t", "w")]))
        return parent.quotient([parent.generator("w").pow(4)])
    raise ValueError(kind)


def stable_module(target, kind, parameter):
    if kind == "kronecker":
        return target.module_from_integer_matrices([1, 1], [
            ("p", [[1]]), ("q", [[parameter]])])
    if kind == "triangle":
        return target.module_from_integer_matrices([1, 1, 1], [
            ("p", [[1]]), ("q", [[1]]), ("r", [[parameter]])])
    if kind == "framed_four":
        return target.module_from_integer_matrices([2, 4], [
            ("a", [[1, 0, 0, 0], [0, 1, 0, parameter]]),
            ("w", [[0, 1, 0, 0], [0, 0, 1, 0],
                   [0, 0, 0, 1], [0, 0, 0, 0]])])
    raise ValueError(kind)


def check_quotient(name, algebra, kind, image_names):
    target = target_algebra(algebra.field, kind)
    target_dimension = sum(p.dimension for p in target.indecomposable_projectives())
    assert target_dimension == {"kronecker": 4, "triangle": 7, "framed_four": 9}[kind]
    names = algebra.quiver.vertices + [row[2] for row in algebra.quiver.arrows]
    assert set(image_names).issubset(names)
    images = [target.generator(image_names[name]) if name in image_names
              else target.zero() for name in names]
    if isinstance(target, qpa.PathAlgebra):
        lift = qpa.AlgebraHomomorphism.path_to_path(
            algebra.original_path_algebra, target, images)
        quotient = qpa.AlgebraHomomorphism.quotient_to_path(
            algebra, target, images, generators_with_one=True)
    else:
        lift = qpa.AlgebraHomomorphism.path_to_quotient(
            algebra.original_path_algebra, target, images)
        quotient = qpa.AlgebraHomomorphism.quotient_to_quotient(
            algebra, target, images, generators_with_one=True)
    # GeneratorsOfAlgebraWithOne is vertices then arrows, without the extra
    # leading identity in QPA's ordinary quotient-generator list.
    by_name = dict(zip(names, images))
    unit_image = target.zero()
    for vertex in algebra.quiver.vertices:
        unit_image = unit_image + by_name[vertex]
    assert unit_image == target.one()
    for s,t,arrow in algebra.quiver.arrows:
        assert by_name[s]*by_name[arrow] == by_name[arrow]
        assert by_name[arrow]*by_name[t] == by_name[arrow]
    for relation in algebra.relations:
        assert lift.image(qpa.QuiverAlgebraElement.from_path_element(relation)).is_zero
    target_names = target.quiver.vertices + [row[2] for row in target.quiver.arrows]
    # Each target path-algebra generator is itself an image, proving surjectivity.
    assert set(target_names).issubset(set(image_names.values()))
    modules = [stable_module(target, kind, t).restrict_scalars(quotient) for t in PARAMETERS]
    hom = [[m.hom_dimension_to(n) for n in modules] for m in modules]
    assert hom == [[int(i == j) for j in range(len(modules))] for i in range(len(modules))]
    image_dimension = {"kronecker": 3, "triangle": 6, "framed_four": 9}[kind]
    annihilators = [len(m.annihilator()) for m in modules]
    assert annihilators == [int(algebra.dimension())-image_dimension]*len(modules)
    weights = {"kronecker": {"s": 1, "t": -1},
               "triangle": {"s": 1, "m": 0, "t": -1},
               "framed_four": {"s": 2, "t": -1}}[kind]
    theta = [weights[image_names[v]] if v in image_names else 0
             for v in algebra.quiver.vertices]
    for module in modules:
        assert sum(a*b for a,b in zip(theta,module.dimension_vector)) == 0
    print(f"PASS {name}: {len(algebra.relations)} relation images and 25 Hom dimensions", flush=True)
    return {
        "name": name, "source_dimension": int(algebra.dimension()),
        "source_quiver": algebra.quiver.arrows,
        "target": kind, "target_dimension": target_dimension,
        "generator_image_names": image_names,
        "checked_relation_images": len(algebra.relations),
        "parameters": PARAMETERS, "inflated_dimension_vector": modules[0].dimension_vector,
        "weight": theta, "hom_dimensions": hom, "annihilator_dimensions": annihilators,
    }


def check_finite_cover(algebra):
    projectives = algebra.indecomposable_projectives()
    zero = algebra.zero_module()
    complexes = []
    records = []
    for g in FAN_VECTORS:
        source_parts = [p for p,c in zip(projectives,g) for _ in range(max(-c,0))]
        target_parts = [p for p,c in zip(projectives,g) for _ in range(max(c,0))]
        source = qpa.MatrixModule.direct_sum(source_parts) if source_parts else zero
        target = qpa.MatrixModule.direct_sum(target_parts) if target_parts else zero
        basis = source.hom_basis_to(target)
        # This is a fixed certificate input recipe, with no retry or search.
        rng = random.Random(1941)
        coefficients = [rng.randrange(-10, 11) for _ in basis]
        differential = source.zero_map_to(target)
        for coefficient, h in zip(coefficients, basis):
            differential = differential + h.scale(algebra.field.element(coefficient))
        value = E(differential, differential)
        assert value == 0, (g,value)
        actual = tuple(a-b for a,b in zip(target.top().dimension_vector,
                                          source.top().dimension_vector))
        assert actual == g
        complexes.append(differential)
        records.append({"g": g, "hom_basis_coefficients": coefficients,
                        "shifted_endomorphism_dimension": value})
    adjacent = []
    for i, f in enumerate(complexes):
        j = (i+1) % len(complexes)
        values = [E(f,complexes[j]), E(complexes[j],f)]
        assert values == [0,0], (FAN_VECTORS[i],FAN_VECTORS[j],values)
        a,b = FAN_VECTORS[i]; c,d = FAN_VECTORS[j]
        assert a*d-b*c == 1
        adjacent.append(values)
    print("PASS Jordan size 3, alpha 3: complete fifteen-sector cover, 45 shifted Hom dimensions", flush=True)
    return {"algebra_dimension": int(algebra.dimension()),
            "cartan_rows": [p.dimension_vector for p in projectives],
            "fixed_input_seed": 1941, "complexes": records,
            "directed_adjacent_dimensions": adjacent,
            "number_of_checked_shifted_hom_dimensions": 45,
            "conclusion": "brick-finite after scalar extension to C; sectors need not be maximal cones"}


def main():
    template = build_ringel_zhang_template(2)
    regular = template.regular_module()
    cases = []
    for parameters, kind, images in [
        ([1,2], "kronecker", {"v2":"t", "v3":"s", "a8":"p", "a9":"q"}),
        ([1,3], "triangle", {"v1":"m", "v2":"s", "v3":"t", "a4":"p", "a3":"q", "a6":"r"}),
        ([1,2,4], "kronecker", {"v2":"t", "v3":"s", "a10":"p", "a11":"q"}),
    ]:
        modules = [regular] + [template.module(t) for t in parameters]
        r = len(parameters)
        dimension = 6+9*r+2*r*(r-1)
        algebra = endomorphism_algebra(modules, dimension)
        cases.append(check_quotient(f"RZ{parameters}", algebra, kind, images))
    four = endomorphism_algebra([regular,jordan_module(template,4,3)],66)
    cases.append(check_quotient("Jordan size 4, alpha 3",four,"framed_four",
                               {"v1":"s","v2":"t","a2":"a","a5":"w"}))
    three = endomorphism_algebra([regular,jordan_module(template,3,3)],45)
    finite = check_finite_cover(three)
    payload = {
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "engine": "qpa-rust", "engine_version": importlib.metadata.version("qpa-rust"),
        "field": "Q", "geometric_field_in_note": "C",
        "conventions": "right modules; R is the opposite Ringel-Zhang presentation; endomorphism paths compose in traversal order",
        "source_presentations": 5, "fixed_inflated_modules": 20,
        "ordinary_hom_dimensions": 100, "shifted_hom_dimensions": 45,
        "quotients": cases, "finite_cover": finite,
        "all_checks_passed": True, "demonet_counterexample_claimed": False,
    }
    OUTPUT.parent.mkdir(parents=True,exist_ok=True)
    OUTPUT.write_text(json.dumps(payload,indent=2)+"\n")
    print(f"Wrote {OUTPUT.relative_to(ROOT)}",flush=True)


if __name__ == "__main__":
    main()
