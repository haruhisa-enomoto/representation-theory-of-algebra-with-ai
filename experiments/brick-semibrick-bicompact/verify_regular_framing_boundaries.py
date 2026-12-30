"""Check fixed regular source--sink framing boundary modules using QPA.

These are finite fixtures for a separate all-field theorem, not an exhaustive
search or a counterexample certificate. All modules are right modules and
paths/matrices use traversal/row-action order.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from importlib.metadata import version
from pathlib import Path

import qpa


def term(*word):
    return [(1, word)]


def cases():
    local = ["v"]
    loop = [("v", "v", "x")]
    cycle = [("u", "v", "x"), ("v", "u", "y")]
    exterior = [("v", "v", "x"), ("v", "v", "y")]
    exterior_rel = [term("x", "x"), term("y", "y"),
                    [(1, ("x", "y")), (1, ("y", "x"))]]
    cycle_rel = [term("x", "y", "x"), term("y", "x", "y")]
    return [
        ("field", local, [], [], [], ["v"]),
        ("dual-numbers", local, loop, [term("x", "x")], [], ["v"]),
        ("length-four-partial", local, loop, [term("x", "x", "x", "x")],
         [term("x", "x", "x")], ["v"]),
        ("length-four-full", local, loop, [term("x", "x", "x", "x")],
         [term("x"), term("x", "x"), term("x", "x", "x")], ["v"]),
        ("exterior-free", local, exterior, exterior_rel, [], ["v"]),
        ("exterior-linear-mixed", local, exterior, exterior_rel,
         [[(1, ("x",)), (1, ("y",))], term("x", "y")], ["v"]),
        ("cycle-one-label", ["u", "v"], cycle, cycle_rel,
         [term("x", "y"), term("y", "x")], ["u"]),
        ("cycle-two-labels", ["u", "v"], cycle, cycle_rel,
         [term("x", "y"), term("y", "x")], ["u", "v"]),
        ("cycle-nonhomogeneous", ["u", "v"], cycle, cycle_rel,
         [[(1, ("v",)), (1, ("x", "y"))], term("x"), term("y"),
          term("y", "x")], ["u"]),
        ("cycle-full", ["u", "v"], cycle, cycle_rel,
         [term("v"), term("x"), term("y"), term("x", "y"), term("y", "x")],
         ["u"]),
        ("two-character-laurent", ["u", "v"], [("u", "v", "x")], [],
         [term("x")], ["u", "v"]),
    ]


def element(path, terms, field, framing=None):
    answer = path.zero()
    for coefficient, word in terms:
        value = path.one()
        for label in word:
            value = value * path.generator(label)
        if framing is not None:
            vertices, arrows = framing
            start = word[0] if word[0] in vertices else arrows[word[0]][0]
            end = word[-1] if word[-1] in vertices else arrows[word[-1]][1]
            value = path.generator(f"a_{start}") * value * path.generator(f"c_{end}")
        answer = answer + value.scale_left(field.element(coefficient))
    return answer


def source_map(domain, simple, matrix):
    matrices = [matrix]
    for a, b in zip(domain.dimension_vector[1:], simple.dimension_vector[1:]):
        matrices.append([[0] * max(1, b) for _ in range(max(1, a))])
    return domain.homomorphism_to(simple, matrices)


def payload(module, arrow_names):
    return {"dimension_vector": module.dimension_vector,
            "arrow_matrices": {a: [[str(x) for x in row] for row in matrix]
                               for a, matrix in zip(arrow_names, module.arrow_matrices)}}


def verify_module(module, lower, source_simple, sink_simple, rank, degree):
    end = module.hom_dimension_to(module)
    self_ext = module.ext1_dimension(module)
    assert end == degree, ("endomorphisms", end, degree)
    assert self_ext == (rank - 1) * degree**2 + degree
    hom = [b.hom_dimension_to(module) for b in lower]
    ext = [b.ext1_dimension(module) for b in lower]
    assert hom == [0] * len(lower)
    assert ext == [0] * len(lower)
    assert module.socle().isomorphic_to(qpa.MatrixModule.direct_sum([sink_simple] * degree))
    inclusion = module.socle_inclusion()
    assert inclusion.kernel().is_zero
    quotient = inclusion.cokernel()
    assert quotient.dimension_vector[-1] == 0
    assert module.hom_dimension_to(source_simple) == rank * degree
    return {"degree": degree, "end_dimension": end, "self_ext1": self_ext,
            "Hom_lower_N": hom, "Ext1_lower_N": ext,
            "socle_is_sink_power": True, "socle_quotient_dimension_vector": quotient.dimension_vector}


def run_case(spec, field_name, field):
    name, vertices, arrows, relations, subspace, selected = spec
    central_path = qpa.PathAlgebra(field, qpa.Quiver(vertices, arrows))
    central = central_path.quotient([element(central_path, r, field) for r in relations])
    r = int(central.dimension())
    d = r - len(subspace)
    assert d >= len(selected)
    for selected_vertex in selected:
        assert all(sum(c for c, w in rel if w == (selected_vertex,)) == 0 for rel in subspace)
    all_vertices = ["source"] + vertices + ["sink"]
    all_arrows = [("source", v, f"a_{v}") for v in vertices] + arrows
    all_arrows += [(v, "sink", f"c_{v}") for v in vertices]
    arrow_names = [a for _, _, a in all_arrows]
    path = qpa.PathAlgebra(field, qpa.Quiver(all_vertices, all_arrows))
    all_relations = [element(path, rel, field) for rel in relations]
    framing = (vertices, {a: (s, t) for s, t, a in arrows})
    all_relations += [element(path, rel, field, framing) for rel in subspace]
    algebra = path.quotient(all_relations)
    assert int(algebra.dimension()) == 4*r + 2 - len(subspace)
    simples = algebra.simple_modules()
    source, sink = simples[0], simples[-1]
    framed = []
    for v in selected:
        dims = [1] + [int(w == v) for w in vertices] + [1]
        framed.append(algebra.module_from_integer_matrices(
            dims, [(f"a_{v}", [[1]]), (f"c_{v}", [[1]])]))
    lower = list(simples[1:-1]) + framed
    lower_hom = [[x.hom_dimension_to(y) for y in lower] for x in lower]
    assert lower_hom == [[int(i == j) for j in range(len(lower))] for i in range(len(lower))]
    injective = algebra.indecomposable_injectives()[-1]
    expected_dims = [d] + [p.dimension for p in central.indecomposable_projectives()] + [1]
    assert injective.dimension_vector == expected_dims
    assert injective.hom_dimension_to(injective) == 1
    into_injective = []
    for b in framed:
        maps = b.hom_basis_to(injective)
        assert len(maps) == 1
        into_injective.append(maps[0])
    samples, modules = [], []
    # At most four fixed binary-coordinate hyperplanes per presentation.
    for row in itertools.product((0, 1), repeat=d):
        if not any(row):
            continue
        quotient_map = source_map(injective, source, [[x] for x in row])
        if any(f.compose(quotient_map).is_zero for f in into_injective):
            continue
        assert quotient_map.cokernel().is_zero
        module = quotient_map.kernel()
        check = verify_module(module, lower, source, sink, d-1, 1)
        check.update({"hyperplane_functional": list(row), **payload(module, arrow_names)})
        samples.append(check)
        modules.append(module)
        if len(samples) == 4:
            break
    assert samples
    closed_point = None
    if name in ("dual-numbers", "two-character-laurent"):
        assert d == 2
        # The injective construction puts the first character in source coordinate 0.
        expected_character_rows = [[1, 0]] if len(framed) == 1 else [[1, 0], [0, 1]]
        assert [f.vertex_matrices[0][0] for f in into_injective] == [
            [field.element(x) for x in row] for row in expected_character_rows]
        linear_coefficient = 0 if field_name == "F3" else 1
        companion = [[0, 1], [-1, -linear_coefficient]]
        isum = qpa.MatrixModule.direct_sum([injective, injective])
        ssum = qpa.MatrixModule.direct_sum([source, source])
        qmatrix = []
        for copy in range(2):
            qmatrix.append([int(copy == column) for column in range(2)])
            qmatrix.append(companion[copy])
        qmap = source_map(isum, ssum, qmatrix)
        assert qmap.cokernel().is_zero
        module = qmap.kernel()
        closed_point = verify_module(module, lower, source, sink, 1, 2)
        closed_point.update({"polynomial_coefficients_ascending": [1, linear_coefficient, 1],
                             "quotient_source_matrix": qmatrix, **payload(module, arrow_names)})
        modules.append(module)
    hom = [[x.hom_dimension_to(y) for y in modules] for x in modules]
    expected = [[0] * len(modules) for _ in modules]
    for i in range(len(modules)):
        expected[i][i] = 2 if closed_point is not None and i == len(modules)-1 else 1
    assert hom == expected
    print(f"{field_name}: {name}, dim A={int(algebra.dimension())}, d={d}, "
          f"{len(modules)} boundary modules", flush=True)
    return {"case": name, "central_vertices": vertices, "central_arrows": arrows,
            "central_relations": relations, "K_generators": subspace,
            "selected_characters": selected, "central_dimension": r,
            "quotient_vector_space_dimension": d, "algebra_dimension": int(algebra.dimension()),
            "lower_hom_matrix": lower_hom, "injective_dimension_vector": expected_dims,
            "scalar_samples": samples, "degree_two_closed_point": closed_point,
            "boundary_hom_matrix": hom}


def run_nonregular(field_name, field, dependent):
    """Source--sink fixtures not having regular adjacent framing modules."""
    arrows = [("source", "v", "a"), ("source", "v", "b"), ("v", "sink", "c")]
    if dependent:
        arrows.append(("v", "sink", "d"))
    path = qpa.PathAlgebra(field, qpa.Quiver(["source", "v", "sink"], arrows))
    relations = [path.generator("a") * path.generator("c")]
    if dependent:
        relations.append(path.generator("b") * path.generator("d"))
    algebra = path.quotient(relations)
    source, central, sink = algebra.simple_modules()
    injective = algebra.indecomposable_injectives()[-1]
    d = 2 if dependent else 1
    assert int(algebra.dimension()) == (9 if dependent else 7)
    assert injective.dimension_vector == [d, d, 1]
    lines = [[1, 0], [0, 1], [1, 1]] if dependent else [[1]]
    lower = [central]
    projective = algebra.indecomposable_projectives()[0]
    raw_source_maps = projective.hom_basis_to(injective)
    assert len(raw_source_maps) == d
    source_maps = []
    for i in range(d):
        coordinate_row = [field.element(int(i == j)) for j in range(d)]
        matching = [f for f in raw_source_maps if f.vertex_matrices[0][0] == coordinate_row]
        assert len(matching) == 1
        source_maps.append(matching[0])
    for line in lines:
        generating_map = source_maps[0].scale(field.element(line[0]))
        for coefficient, f in zip(line[1:], source_maps[1:]):
            generating_map = generating_map + f.scale(field.element(coefficient))
        sub = generating_map.image_module()
        assert sub.top().isomorphic_to(source)
        assert sub.socle().isomorphic_to(sink)
        lower.append(sub)
    lower_hom = [[x.hom_dimension_to(y) for y in lower] for x in lower]
    assert lower_hom == [[int(i == j) for j in range(len(lower))] for i in range(len(lower))]
    arrow_names = [a for _, _, a in arrows]
    samples, modules = [], []
    for row in itertools.product((0, 1), repeat=d):
        if not any(row):
            continue
        quotient_map = source_map(injective, source, [[x] for x in row])
        if any(b.hom_basis_to(injective)[0].compose(quotient_map).is_zero for b in lower[1:]):
            continue
        module = quotient_map.kernel()
        check = verify_module(module, lower, source, sink, d-1, 1)
        check.update({"hyperplane_functional": list(row), **payload(module, arrow_names)})
        samples.append(check)
        modules.append(module)
    closed_point = None
    if dependent:
        assert len(samples) == (0 if field_name == "F2" else 1)
        linear_coefficient = 0 if field_name == "F3" else 1
        companion = [[0, 1], [-1, -linear_coefficient]]
        isum = qpa.MatrixModule.direct_sum([injective, injective])
        ssum = qpa.MatrixModule.direct_sum([source, source])
        qmatrix = []
        for copy in range(2):
            qmatrix.append([int(copy == column) for column in range(2)])
            qmatrix.append(companion[copy])
        module = source_map(isum, ssum, qmatrix).kernel()
        closed_point = verify_module(module, lower, source, sink, 1, 2)
        closed_point.update({"polynomial_coefficients_ascending": [1, linear_coefficient, 1],
                             "quotient_source_matrix": qmatrix, **payload(module, arrow_names)})
        modules.append(module)
    hom = [[x.hom_dimension_to(y) for y in modules] for x in modules]
    assert hom == [[(2 if dependent and i == len(modules)-1 else 1) if i == j else 0
                    for j in range(len(modules))] for i in range(len(modules))]
    name = "nonregular-dependent-lines" if dependent else "nonregular-one-path"
    print(f"{field_name}: {name}, {len(samples)} scalar and {int(dependent)} closed-point modules", flush=True)
    return {"case": name, "arrows": arrows, "zero_relations": [["a", "c"], ["b", "d"]] if dependent else [["a", "c"]],
            "algebra_dimension": int(algebra.dimension()), "source_lines": lines,
            "lower_modules": [payload(b, arrow_names) for b in lower], "lower_hom_matrix": lower_hom,
            "injective": payload(injective, arrow_names), "scalar_samples": samples,
            "degree_two_closed_point": closed_point, "boundary_hom_matrix": hom}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--pilot", action="store_true", help="only the dual-number rational fixture")
    args = parser.parse_args()
    fields = [("Q", qpa.Field.rational()), ("F2", qpa.Field.prime(2)), ("F3", qpa.Field.prime(3))]
    specs = cases()
    if args.pilot:
        fields, specs = fields[:1], specs[1:2]
    answer = {"backend": "qpa-rust", "version": version("qpa-rust"),
              "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "module_side": "right", "path_order": "traversal", "pilot": args.pilot,
              "fields": {}, "nonregular_fields": {}}
    for field_name, field in fields:
        answer["fields"][field_name] = [run_case(spec, field_name, field) for spec in specs]
        if not args.pilot:
            answer["nonregular_fields"][field_name] = [run_nonregular(field_name, field, dependent)
                                                       for dependent in (False, True)]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(answer, indent=2) + "\n")
    print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
