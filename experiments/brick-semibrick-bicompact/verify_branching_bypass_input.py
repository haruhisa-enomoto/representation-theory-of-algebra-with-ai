"""Check a branching elliptic input and upper-label fixtures over Q.

The six displayed bricks are not a complete torsion pair: the verifier
also records a nonzero module missed by both sides. No counterexample
to bicompactness implies functorial finiteness is asserted.
"""
from __future__ import annotations

import json
import platform
from datetime import datetime
from importlib.metadata import version
from pathlib import Path

import qpa


VERTICES = ("o", "u1", "u2", "v1", "v2", "z", "x", "y")
LETTERS = ("e", "s", "t", "u", "v", "z")


def times(n, element):
    result = element
    for _ in range(n - 1):
        result = result + element
    return result


def build():
    arrows = [("o", f"u{i}", f"a{i}") for i in (1, 2)]
    arrows += [(f"u{i}", f"v{j}", f"b{i}{j}") for i in (1, 2) for j in (1, 2)]
    arrows += [(f"v{j}", "z", f"c{j}") for j in (1, 2)]
    arrows += [(source, target, f"{letter}{i}")
               for i, source, target in ((1, "z", "x"), (2, "x", "y"))
               for letter in LETTERS]
    arrows += [("o", "x", "d")]
    quiver = qpa.Quiver(list(VERTICES), arrows)
    path = qpa.PathAlgebra(qpa.Field.rational(), quiver)
    g = {name: path.element(quiver.arrow_path(name)) for _, _, name in arrows}
    relations = [g["a1"] * g[f"b1{j}"] - g["a2"] * g[f"b2{j}"] for j in (1, 2)]
    relations += [g[f"b{i}1"] * g["c1"] - g[f"b{i}2"] * g["c2"] for i in (1, 2)]
    e, s, t, u, v, z = ([g[f"{letter}{i}"] for i in (1, 2)] for letter in LETTERS)
    relations += [e[0] * g[f"{letter}2"] - g[f"{letter}1"] * e[1] for letter in LETTERS[1:]]
    relations += [
        t[0] * s[1] - s[0] * u[1], t[0] * t[1] - s[0] * v[1],
        v[0] * s[1] - u[0] * u[1], v[0] * t[1] - u[0] * v[1],
        u[0] * u[1] + s[0] * v[1] + times(3, u[0] * t[1]) + times(2, s[0] * s[1]),
        v[0] * u[1] + t[0] * v[1] + times(3, u[0] * v[1]) + times(2, s[0] * u[1]),
        s[0] * t[1] + u[0] * s[1] + times(3, s[0] * u[1]) + times(2, u[0] * v[1]),
        s[0] * v[1] + u[0] * u[1] + times(3, t[0] * u[1]) + times(2, v[0] * v[1]),
        z[0] * e[1] - s[0] * e[1] - s[0] * z[1],
        z[0] * s[1] - s[0] * z[1],
        g["d"] * e[1] - g["a1"] * g["b11"] * g["c1"] * s[0] * s[1],
    ]
    return path.quotient(relations), arrows


def module(algebra, arrows, dimensions, identities, coordinates=False):
    dims = dict(zip(VERTICES, dimensions, strict=True))
    matrices = []
    for source, target, name in arrows:
        if not dims[source] or not dims[target]:
            continue
        rows = [[0] * dims[target] for _ in range(dims[source])]
        if name in identities:
            assert dims[source] == dims[target]
            rows = [[int(i == j) for j in range(dims[target])] for i in range(dims[source])]
        if coordinates and name in [f"{letter}2" for letter in LETTERS[1:]]:
            j = list(LETTERS[1:]).index(name[:-1])
            rows = [[int(i == j) for i in range(5)]]
        matrices.append((name, rows))
    return algebra.module_from_integer_matrices(dimensions, matrices)


def hom(source, target):
    return len(source.hom_basis_to(target))


def upper_family(algebra, arrows, parameters):
    assert len(parameters) == 5
    dimensions = [6, 5, 5, 5, 5, 6, 1, 0]
    dims = dict(zip(VERTICES, dimensions, strict=True))
    matrices = []
    for source, target, name in arrows:
        if not dims[source] or not dims[target]:
            continue
        if name in {"a1", "a2"}:
            rows = [[int(i == j) for j in range(5)] for i in range(6)]
        elif name.startswith("b"):
            rows = [[int(i == j) for j in range(5)] for i in range(5)]
        elif name in {"c1", "c2"}:
            rows = [[parameters[i]] + [int(i == j) for j in range(5)] for i in range(5)]
        elif name == "d":
            rows = [[int(i == 5)] for i in range(6)]
        else:
            j = list(LETTERS).index(name[:-1])
            rows = [[int(i == j)] for i in range(6)]
        matrices.append((name, rows))
    return algebra.module_from_integer_matrices(dimensions, matrices)


def injective_kernel(injective, source_simple, path, endpoint):
    """Evaluate a source-to-endpoint path, using QPA module actions."""
    simple_basis = source_simple.basis_elements()[0]
    images = [
        simple_basis.scale_right(
            basis.act_by_quotient_element(path).external_representation[endpoint][0]
        )
        for basis in injective.basis_elements()
    ]
    evaluation = injective.homomorphism_from_images(source_simple, images)
    assert evaluation.image_module().dimension_vector == source_simple.dimension_vector
    return evaluation.kernel()


def main():
    algebra, arrows = build()
    prefix = {name for source, target, name in arrows if target in {"u1", "u2", "v1", "v2", "z"}}
    brick = module(algebra, arrows, [1] * 8, prefix | {"e1", "e2"})
    receiver = module(algebra, arrows, [1] * 7 + [5], prefix | {"d"}, coordinates=True)
    simples = algebra.simple_modules()
    uppers = [receiver]
    for j in (1, 2):
        dims = [0, 1, 1, int(j == 1), int(j == 2), 0, 0, 0]
        uppers.append(module(algebra, arrows, dims, {f"b1{j}", f"b2{j}"}))
    lowers = [brick, simples[1], simples[2]]
    witness = module(algebra, arrows, [0] * 6 + [1, 1], {"e2"})
    radical = module(algebra, arrows, [0] + [1] * 7, prefix | {"e1", "e2"})
    cokernel_p = module(algebra, arrows, [1, 1, 1, 1, 1, 0, 1, 5], prefix | {"d"}, coordinates=True)
    short_quotient = module(algebra, arrows, [1, 0, 0, 0, 0, 0, 1, 0], {"d"})
    parameters = [[0] * 5, [1, 0, 0, 0, 0]]
    family = [upper_family(algebra, arrows, values) for values in parameters]
    injectives = algebra.indecomposable_injectives()
    g = {name: algebra.generator(name) for _, _, name in arrows}
    p = g["a1"] * g["b11"] * g["c1"]
    x_paths = [p * g["e1"] + g["d"], p * g["e1"] + g["d"] + p * g["s1"]]
    y_paths = [p * g["e1"] * g["e2"] + g["d"] * g["s2"],
               p * g["e1"] * g["e2"] + g["d"] * g["s2"] + g["d"] * g["t2"]]
    x_family = [injective_kernel(injectives[6], simples[0], q, 6) for q in x_paths]
    y_family = [injective_kernel(injectives[7], simples[0], q, 7) for q in y_paths]
    modules = lowers + uppers
    record = {
        "dimension": algebra.dimension(),
        "projectives": [p.dimension_vector for p in algebra.indecomposable_projectives()],
        "module_order": ["B", "S_u1", "S_u2", "U", "J_v1", "J_v2"],
        "dimension_vectors": [m.dimension_vector for m in modules],
        "End_dimensions": [hom(m, m) for m in modules],
        "self_Ext1_dimensions": [m.ext1(m).dimension for m in modules],
        "lower_Hom": [[hom(m, n) for n in lowers] for m in lowers],
        "upper_Hom": [[hom(m, n) for n in uppers] for m in uppers],
        "cross_Hom": [[hom(m, n) for n in uppers] for m in lowers],
        "cross_Ext1": [[m.ext1(n).dimension for n in uppers] for m in lowers],
        "Hom_lower_to_witness": [hom(m, witness) for m in lowers],
        "Hom_witness_to_upper": [hom(witness, n) for n in uppers],
        "witness": witness.dimension_vector,
        "Hom_radB_U": hom(radical, receiver),
        "second_lower_order": ["B", "S_z"],
        "Q": cokernel_p.dimension_vector,
        "End_Q": hom(cokernel_p, cokernel_p),
        "Ext1_Q_Q": cokernel_p.ext1(cokernel_p).dimension,
        "Hom_second_lower_Q": [hom(m, cokernel_p) for m in (brick, simples[5])],
        "Ext1_second_lower_Q": [m.ext1(cokernel_p).dimension for m in (brick, simples[5])],
        "short_quotient": short_quotient.dimension_vector,
        "Hom_second_lower_short_quotient": [hom(m, short_quotient) for m in (brick, simples[5])],
        "Ext1_B_short_quotient": brick.ext1(short_quotient).dimension,
        "Q_to_short_quotient_images": [f.image_module().dimension_vector for f in cokernel_p.hom_basis_to(short_quotient)],
        "upper_family_parameters": parameters,
        "upper_family_dimensions": [m.dimension_vector for m in family],
        "upper_family_Hom": [[hom(m, n) for n in family] for m in family],
        "upper_family_self_Ext1": [m.ext1(m).dimension for m in family],
        "upper_family_cross_Hom": [[hom(m, n) for n in family] for m in (brick, simples[5])],
        "upper_family_cross_Ext1": [[m.ext1(n).dimension for n in family] for m in (brick, simples[5])],
        "upper_family_socle_multiplicities": [[hom(simple, n) for simple in simples] for n in family],
        "injectives_x_y": [n.dimension_vector for n in injectives[6:]],
    }
    for name, candidates, lower_indices in (("x", x_family, [1, 2, 3, 4, 5]),
                                             ("y", y_family, [1, 2, 3, 4, 5, 6])):
        sources = [brick] + [simples[i] for i in lower_indices]
        record[f"{name}_kernel_family"] = {
            "dimensions": [n.dimension_vector for n in candidates],
            "Hom": [[hom(m, n) for n in candidates] for m in candidates],
            "self_Ext1": [n.ext1(n).dimension for n in candidates],
            "lower_order": ["B"] + [f"S_{VERTICES[i]}" for i in lower_indices],
            "cross_Hom": [[hom(m, n) for n in candidates] for m in sources],
            "cross_Ext1": [[m.ext1(n).dimension for n in candidates] for m in sources],
            "socle_multiplicities": [[hom(simple, n) for simple in simples] for n in candidates],
        }
    assert record["dimension"] == "195", record
    assert record["End_dimensions"] == [1] * 6, record
    assert record["self_Ext1_dimensions"] == [4, 0, 0, 0, 0, 0], record
    identity = [[int(i == j) for j in range(3)] for i in range(3)]
    assert record["lower_Hom"] == record["upper_Hom"] == identity, record
    assert record["cross_Hom"] == record["cross_Ext1"] == [[0] * 3 for _ in range(3)], record
    assert record["Hom_lower_to_witness"] == record["Hom_witness_to_upper"] == [0] * 3, record
    assert record["Hom_radB_U"] == 1, record
    assert record["End_Q"] == 1 and record["Ext1_Q_Q"] == 0, record
    assert record["Hom_second_lower_Q"] == record["Ext1_second_lower_Q"] == [0, 0], record
    assert record["Hom_second_lower_short_quotient"] == [0, 0], record
    assert record["Ext1_B_short_quotient"] == 5, record
    assert record["Q_to_short_quotient_images"] == [short_quotient.dimension_vector], record
    assert record["upper_family_Hom"] == [[1, 0], [0, 1]], record
    assert record["upper_family_self_Ext1"] == [5, 5], record
    assert record["upper_family_cross_Hom"] == record["upper_family_cross_Ext1"] == [[0, 0], [0, 0]], record
    assert record["upper_family_socle_multiplicities"] == [[0] * 6 + [1, 0]] * 2, record
    assert record["injectives_x_y"] == [[7, 6, 6, 6, 6, 6, 1, 0], [26, 21, 21, 21, 21, 21, 6, 1]], record
    assert record["x_kernel_family"]["dimensions"] == [[6, 6, 6, 6, 6, 6, 1, 0]] * 2, record
    assert record["y_kernel_family"]["dimensions"] == [[25, 21, 21, 21, 21, 21, 6, 1]] * 2, record
    for name, endpoint in (("x", 6), ("y", 7)):
        check = record[f"{name}_kernel_family"]
        assert check["Hom"] == [[1, 0], [0, 1]], check
        assert check["cross_Hom"] == check["cross_Ext1"] == [[0, 0]] * len(check["lower_order"]), check
        assert check["socle_multiplicities"] == [[int(i == endpoint) for i in range(8)]] * 2, check
    print(json.dumps(record, sort_keys=True), flush=True)
    output = {
        "date": datetime.now().astimezone().isoformat(), "agent": "/root",
        "status": "complete", "field": "Q",
        "scope": "The specified 195-dimensional algebra, two lower choices, their displayed finite obstructions, and two fixtures each of three upper-label families",
        "engine": "QPA Rust port through Python qpa", "qpa_rust_version": version("qpa-rust"),
        "python_version": platform.python_version(),
        "conventions": "Right modules, row matrices, traversal-order paths; vertex order o,u1,u2,v1,v2,z,x,y",
        "record": record,
    }
    destination = Path("data/brick-semibrick-bicompact/branching-bypass-input.json")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(output, indent=2) + "\n")
    print(destination, flush=True)


if __name__ == "__main__":
    main()
