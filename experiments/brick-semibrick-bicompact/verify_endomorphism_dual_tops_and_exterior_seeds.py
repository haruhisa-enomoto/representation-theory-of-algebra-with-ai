"""Closed local-generator certificates; no Demonet counterexample is claimed.

QPA owns algebra, module, Hom, radical and quotient calculations. Python
constructs the fixed inputs, refines an explicitly complete polyhedral cover,
and checks the exact certificates. This is not the exploratory search.
"""
from __future__ import annotations

import importlib.metadata
import itertools
import json
import math
import random
import sys
from datetime import datetime
from functools import reduce
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

import qpa
from lib.ringel_zhang_qpa import build_ringel_zhang_template
from lib.two_term_complexes_qpa import two_term_shifted_hom_dimension as shifted_hom

OUTPUT = ROOT / "data/brick-semibrick-bicompact/endomorphism-dual-tops-and-exterior-seeds.json"
PARAMETERS = [-2, -1, 0, 1, 2]
RANK_TWO_RAYS = [
    (1, 0), (0, 1), (-1, 2), (-1, 1), (-2, 1),
    (-1, 0), (0, -1), (1, -2), (1, -1), (2, -1),
]
# Fixed stellar-subdivision inputs, not edges selected during verification.
RANK_THREE_SUBDIVISIONS = [
    ((-1, 0, 1), (0, 0, 1)),
    ((-1, -1, 1), (0, 0, 1)),
    ((-1, -1, 2), (0, 0, 1)),
    ((-1, -1, 1), (-1, 0, 2)),
    ((-1, 1, 0), (0, 1, 0)),
    ((-1, 1, -1), (0, 1, 0)),
    ((-1, 2, -1), (0, 1, 0)),
    ((-1, 1, -1), (-1, 2, 0)),
    ((-1, 0, 0), (-1, 1, 1)),
    ((1, -1, -1), (1, 0, 0)),
    ((0, -1, 0), (1, -1, 0)),
    ((0, 0, -1), (1, 0, -1)),
    ((0, -1, 0), (1, -1, 1)),
    ((0, -1, 0), (1, -2, 1)),
    ((1, -2, 0), (1, -1, 1)),
    ((0, 0, -1), (1, 1, -1)),
    ((0, 0, -1), (1, 1, -2)),
    ((1, 0, -2), (1, 1, -1)),
]


def endomorphism_algebra(modules, dimension):
    result = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(modules)
    assert not result.relations_may_be_incomplete
    algebra = result.quotient_algebra
    assert algebra is not None and int(algebra.dimension()) == dimension
    return algebra


def exterior_model(weights):
    field = qpa.Field.rational()
    names = [f"x{i}" for i in range(len(weights))]
    parent = qpa.PathAlgebra(field, qpa.Quiver(
        ["v"], [("v", "v", name) for name in names]))
    generators = [parent.generator(name) for name in names]
    relations = [g*g for g in generators]
    relations += [
        generators[i]*generators[j]
        + (generators[j]*generators[i]).scale_left(field.element(weights[j], weights[i]))
        for i in range(len(weights)) for j in range(i+1, len(weights))
    ]
    algebra = parent.quotient(relations)
    assert int(algebra.dimension()) == 2**len(weights)
    return algebra, algebra.indecomposable_projectives()[0]


def cyclic_quotient(algebra, regular, coefficients):
    a = algebra.zero()
    for c, (_, _, name) in zip(coefficients, algebra.quiver.arrows):
        a = a + algebra.generator(name).scale_left(algebra.field.element(c))
    vector = regular.minimal_generating_set()[0].act_by(a)
    return regular.subrepresentation_inclusion([vector]).cokernel()


def framed_projective(projective, vertex):
    inclusion = projective.radical_inclusion()
    vectors = [inclusion.image(v) for v in inclusion.source.basis_elements()
               if v.support_vertices == [vertex+1]]
    return projective.subrepresentation_inclusion(vectors).cokernel()


def check_hom_table(modules):
    table = [[m.hom_dimension_to(n) for n in modules] for m in modules]
    assert table == [[int(i == j) for j in range(len(modules))]
                     for i in range(len(modules))]
    return table


def fixed_quotient(name, algebra, kind, image_names):
    field = algebra.field
    if kind == "kronecker":
        target = qpa.PathAlgebra(field, qpa.Quiver(
            ["s", "t"], [("s", "t", "p"), ("s", "t", "q")]))
    elif kind == "triangle":
        target = qpa.PathAlgebra(field, qpa.Quiver(
            ["s", "m", "t"], [("s", "m", "p"), ("m", "t", "q"), ("s", "t", "r")]))
    else:
        parent = qpa.PathAlgebra(field, qpa.Quiver(
            ["s", "t"], [("s", "s", "u"), ("s", "s", "v"), ("s", "t", "a")]))
        u, v = parent.generator("u"), parent.generator("v")
        target = parent.quotient([u*u, u*v, v*u, v*v])
    names = algebra.quiver.vertices + [a[2] for a in algebra.quiver.arrows]
    images = [target.generator(image_names[a]) if a in image_names else target.zero() for a in names]
    assert set(image_names).issubset(names)
    assert set(target.quiver.vertices + [a[2] for a in target.quiver.arrows]).issubset(image_names.values())
    if isinstance(target, qpa.PathAlgebra):
        lift = qpa.AlgebraHomomorphism.path_to_path(algebra.original_path_algebra, target, images)
        quotient = qpa.AlgebraHomomorphism.quotient_to_path(algebra, target, images, True)
    else:
        lift = qpa.AlgebraHomomorphism.path_to_quotient(algebra.original_path_algebra, target, images)
        quotient = qpa.AlgebraHomomorphism.quotient_to_quotient(algebra, target, images, True)
    by_name = dict(zip(names, images))
    unit = target.zero()
    for vertex in algebra.quiver.vertices:
        unit = unit + by_name[vertex]
    assert unit == target.one()
    for s, t, a in algebra.quiver.arrows:
        assert by_name[s]*by_name[a] == by_name[a] == by_name[a]*by_name[t]
    for relation in algebra.relations:
        assert lift.image(qpa.QuiverAlgebraElement.from_path_element(relation)).is_zero
    modules = []
    for t in PARAMETERS:
        if kind == "kronecker":
            m = target.module_from_integer_matrices([1, 1], [("p", [[1]]), ("q", [[t]])])
        elif kind == "triangle":
            m = target.module_from_integer_matrices([1, 1, 1], [("p", [[1]]), ("q", [[1]]), ("r", [[t]])])
        else:
            m = target.module_from_integer_matrices([2, 1], [
                ("u", [[0, 0], [1, 0]]), ("v", [[0, 0], [t, 0]]), ("a", [[1], [0]])])
        modules.append(m.restrict_scalars(quotient))
    table = check_hom_table(modules)
    image_dimension = {"kronecker": 3, "triangle": 6, "two_loop_frame": 5}[kind]
    annihilators = [len(m.annihilator()) for m in modules]
    assert annihilators == [int(algebra.dimension())-image_dimension]*len(modules)
    target_weight = {"kronecker": {"s": 1, "t": -1},
                     "triangle": {"s": 1, "m": 0, "t": -1},
                     "two_loop_frame": {"s": 1, "t": -2}}[kind]
    weight = [target_weight[image_names[v]] if v in image_names else 0 for v in algebra.quiver.vertices]
    assert sum(a*b for a, b in zip(weight, modules[0].dimension_vector)) == 0
    print(f"PASS {name}: quotient and five inflated modules", flush=True)
    return {"name": name, "dimension": int(algebra.dimension()), "quiver": algebra.quiver.arrows,
            "generator_images": image_names, "target": kind,
            "relation_images": len(algebra.relations), "hom_dimensions": table,
            "module_dimension_vector": modules[0].dimension_vector, "weight": weight,
            "annihilator_dimensions": annihilators}


def flag_seed(template):
    actions = {a: [[0]*7 for _ in range(7)] for a in "xyz"}
    for a, pairs in [("x", [(0, 3)]), ("y", [(0, 4), (1, 3)]), ("z", [(0, 5), (1, 6), (2, 3)])]:
        for i, j in pairs:
            actions[a][i][j] = 1
    module = template.algebra.module_from_integer_matrices([7], list(actions.items()))
    assert module.hom_dimension_to(module) == 16
    assert module.top().dimension == 3 and module.star().top().dimension == 5
    algebra = endomorphism_algebra([template.regular_module(), module], 36)
    dual_frame = framed_projective(algebra.indecomposable_injectives()[0].dual(), 0)
    assert dual_frame.radical_series() == [[1, 0], [0, 1], [0, 2], [0, 2]]
    record = fixed_quotient("nonregular flag top", algebra, "two_loop_frame",
                            {"v1": "t", "v2": "s", "a5": "u", "a6": "v", "a4": "a"})
    record["dual_frame_radical_layers"] = dual_frame.radical_series()
    return record


def exterior_stable_family(weights, dimension):
    base, regular = exterior_model(weights)
    module = cyclic_quotient(base, regular, [1]*4)
    assert module.dimension == 8
    algebra = endomorphism_algebra([regular, module], dimension)
    frame = framed_projective(algebra.indecomposable_injectives()[1].dual(), 1)
    r1 = frame.radical_inclusion()
    r2 = r1.source.radical_inclusion()
    r3 = r2.source.radical_inclusion()
    frame = r3.compose(r2).compose(r1).cokernel()
    assert frame.radical_series() == [[0, 1], [1, 0], [2, 0]]
    socle = frame.socle_inclusion()
    basis = [socle.image(v) for v in socle.source.basis_elements() if v.support_vertices == [1]]
    assert len(basis) == 2
    modules = [frame.subrepresentation_inclusion([
        basis[0]+basis[1].scale_left(base.field.element(t))]).cokernel().dual() for t in PARAMETERS]
    assert [m.dimension_vector for m in modules] == [[2, 1]]*5
    assert [m.socle().dimension_vector for m in modules] == [[0, 1]]*5
    table = check_hom_table(modules)
    annihilators = [len(m.annihilator()) for m in modules]
    assert annihilators == [dimension-5]*5
    print(f"PASS exterior weights {weights}: five coframed stable-family samples", flush=True)
    return {"weights": weights, "dimension": dimension, "quiver": algebra.quiver.arrows,
            "module_dimension_vector": [2, 1], "weight": [1, -2],
            "framed_radical_layers": frame.radical_series(), "hom_dimensions": table,
            "annihilator_dimensions": annihilators}


def complete_three_dimensional_cover():
    cones = []
    for signs in itertools.product([-1, 1], repeat=3):
        for order in itertools.permutations(range(3)):
            v = [0, 0, 0]
            cone = []
            for i in order:
                v[i] = signs[i]
                cone.append(tuple(v))
            cones.append(tuple(cone))
    for a, b in RANK_THREE_SUBDIVISIONS:
        vector = tuple(x+y for x, y in zip(a, b))
        divisor = abs(reduce(math.gcd, vector))
        middle = tuple(x//divisor for x in vector)
        replacement = []
        affected = 0
        for cone in cones:
            if a in cone and b in cone:
                third = next(v for v in cone if v != a and v != b)
                replacement.extend([(a, middle, third), (middle, b, third)])
                affected += 1
            else:
                replacement.append(cone)
        assert affected == 2
        cones = replacement
    assert len(cones) == 84
    assert len({g for cone in cones for g in cone}) == 44
    return cones


def determinant(rows):
    n = len(rows)
    result = 0
    for p in itertools.permutations(range(n)):
        inversions = sum(p[i] > p[j] for i in range(n) for j in range(i+1, n))
        result += (-1)**inversions * math.prod(rows[i][p[i]] for i in range(n))
    return result


def finite_cover(name, algebra, cones):
    rays = sorted({g for cone in cones for g in cone})
    ps = algebra.indecomposable_projectives()
    zero = algebra.zero_module()
    complexes = {}
    records = []
    for g in rays:
        source = qpa.MatrixModule.direct_sum([p for p, c in zip(ps, g) for _ in range(max(-c, 0))]) or zero
        target = qpa.MatrixModule.direct_sum([p for p, c in zip(ps, g) for _ in range(max(c, 0))]) or zero
        f = source.zero_map_to(target)
        basis = source.hom_basis_to(target)
        rng = random.Random(9217)
        coefficients = [rng.randrange(-100, 101) for _ in basis]
        for h, c in zip(basis, coefficients):
            f = f+h.scale(algebra.field.element(c))
        assert shifted_hom(f, f) == 0, (name, g)
        assert tuple(a-b for a, b in zip(target.top().dimension_vector, source.top().dimension_vector)) == g
        complexes[g] = f
        records.append({"g": g, "hom_basis_coefficients": coefficients})
    cache = {}
    for cone in cones:
        assert abs(determinant(cone)) == 1
        for a, b in itertools.permutations(cone, 2):
            if (a, b) not in cache:
                cache[a, b] = shifted_hom(complexes[a], complexes[b])
            assert cache[a, b] == 0, (name, a, b)
    print(f"PASS {name}: {len(rays)} presentations, {len(cones)} cover cones, {len(rays)+len(cache)} shifted Hom checks", flush=True)
    return {"name": name, "dimension": int(algebra.dimension()),
            "projective_vectors": [p.dimension_vector for p in ps],
            "fixed_seed": 9217, "coefficient_range": [-100, 100],
            "complexes": records, "cones": cones,
            "shifted_hom_checks": len(rays)+len(cache),
            "all_shifted_hom_dimensions_zero": True,
            "conclusion": "brick-finite over C; cover cones need not be maximal g-cones"}


def main():
    template = build_ringel_zhang_template(2)
    quotients = [flag_seed(template)]
    regular = template.regular_module()
    for kind, alpha, dimension, target_kind, images in [
        ("z", 3, 25, "triangle", {"v1": "m", "v2": "t", "v3": "s", "a6": "p", "a2": "q", "a7": "r"}),
        ("u", 1, 25, "kronecker", {"v2": "t", "v3": "s", "a7": "p", "a8": "q"}),
        ("u", 2, 26, "triangle", {"v1": "m", "v2": "t", "v3": "s", "a5": "p", "a3": "q", "a6": "r"}),
    ]:
        small = template.algebra.module_from_integer_matrices([2], [
            ("x", [[0, 1 if kind == "z" else 2], [0, 0]]),
            ("y", [[0, 0 if kind == "z" else 1], [0, 0]])])
        algebra = endomorphism_algebra([regular, template.module(alpha), small], dimension)
        quotients.append(fixed_quotient(f"mixed lengths {kind}, alpha {alpha}", algebra, target_kind, images))
    exterior = [exterior_stable_family(w, d) for w, d in [
        ([1, 2, 3, 5], 37), ([1, 1, 2, 2], 37), ([1, -1, 1, -1], 38)]]
    base, regular = exterior_model([1, 2, 3])
    n1 = cyclic_quotient(base, regular, [1, 1, 1])
    n2 = cyclic_quotient(base, regular, [1, 2, 5])
    two = endomorphism_algebra([regular, n1], 19)
    cones2 = [(g, RANK_TWO_RAYS[(i+1) % len(RANK_TWO_RAYS)]) for i, g in enumerate(RANK_TWO_RAYS)]
    covers = [finite_cover("one exterior-three summand", two, cones2)]
    three = endomorphism_algebra([regular, n1, n2], 34)
    covers.append(finite_cover("two exterior-three summands", three, complete_three_dimensional_cover()))
    payload = {
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "engine": "qpa-rust", "engine_version": importlib.metadata.version("qpa-rust"),
        "field": "Q; conclusions in the note extended to C",
        "module_convention": "right modules; endomorphism paths compose left to right",
        "source_presentations": 9, "fixed_modules": 35, "ordinary_hom_dimensions": 175,
        "checked_relation_images": sum(r["relation_images"] for r in quotients),
        "shifted_hom_dimensions": sum(c["shifted_hom_checks"] for c in covers),
        "quotients": quotients, "exterior_stable_families": exterior,
        "finite_covers": covers, "rank_three_subdivision_inputs": RANK_THREE_SUBDIVISIONS,
        "all_checks_passed": True, "demonet_counterexample_claimed": False,
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(payload, indent=2)+"\n")
    print(f"Wrote {OUTPUT.relative_to(ROOT)}", flush=True)


if __name__ == "__main__":
    main()
