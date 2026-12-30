"""Exact support tests for the Poincare-dual gen-minimal monomial basis.

Generate: uv run python experiments/wide-sperner/dual_perpendicular_basis.py
Verify:   uv run python experiments/wide-sperner/dual_perpendicular_basis.py --verify

Module data and g-vectors use QPA. Chow-ring operations use exact rational
fan localization. The parent categorical tables have their own verifier.
"""

from __future__ import annotations

import argparse
from datetime import datetime
from hashlib import sha256
from importlib.metadata import version
import json
from pathlib import Path
import sys

import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from lib.finite_type_g_fan_certificate import encode_g_fan, verify_g_fan
from lib.finite_type_g_fan_qpa import finite_type_g_fan

INPUT = ROOT / "data/wide-sperner/two_shadow_probe.json"
OUTPUT = ROOT / "data/wide-sperner/dual_perpendicular_basis.json"
CASES = ("outfork", "preproj_a4")


def algebra(record):
    import qpa

    arrows = [(a, b, f"a{i}") for i, (a, b) in enumerate(record["arrows"])]
    quiver = qpa.Quiver.indexed(record["vertices"], arrows)
    field = qpa.Field.prime(2)
    if record["truncation_length"]:
        return qpa.QuotientAlgebra.truncated(field, quiver, record["truncation_length"])
    path = qpa.PathAlgebra(field, quiver)
    relations = []
    for word in record["relations"]:
        terms = []
        for term in word.split("-"):
            factors = [path.generator(x) for x in term.split("*")]
            value = factors[0]
            for factor in factors[1:]:
                value = value * factor
            terms.append(value)
        value = terms[0]
        for term in terms[1:]:
            value = value - term
        relations.append(value)
    return path.quotient(relations)


def rational_rows(matrix):
    return [[str(x) for x in row] for row in matrix.tolist()]


def read_matrix(rows):
    return sp.Matrix([[sp.Rational(x) for x in row] for row in rows])


def ring_data(record, fan, evaluation):
    """Localization in the natural g-vector reduction, with exact arithmetic."""
    n = record["vertices"]
    rays = list(map(tuple, fan["rays"]))
    cones = fan["maximal_cones"]
    modules = fan["rigid_module_indices"]
    module_rays = [rays.index(tuple(fan["module_g_vectors"][j])) for j in modules]
    ray_of = dict(zip(modules, module_rays))
    generators = list(map(set, record["genminimal_faces"]))
    wides = list(map(set, record["wides"]))
    ranks = [[u for u, g in enumerate(generators) if len(g) == d] for d in range(n + 1)]
    values = sp.zeros(len(rays), len(cones))
    weights = []
    for k, cone in enumerate(cones):
        matrix = sp.Matrix.hstack(*(sp.Matrix(rays[v]) for v in cone))
        assert abs(matrix.det()) == 1
        local = matrix.inv() * sp.Matrix(evaluation)
        assert all(x != 0 for x in local)
        for v, value in zip(cone, local):
            values[v, k] = value
        weights.append(1 / sp.prod(local))
    basis = {d: sp.Matrix([[sp.prod(values[ray_of[x], k] for x in generators[u])
                           for k in range(len(cones))] for u in ranks[d]])
             for d in range(n + 1)}
    diagonal = sp.diag(*weights)
    # These pairings certify the monomial bases in every degree, including 0,n.
    pairings = [basis[n - d] * diagonal * basis[d].T for d in range(n + 1)]
    assert all(p.rows == p.cols and p.det() != 0 for p in pairings)
    assert pairings[0] == sp.ones(1)
    operators, witnesses, constraints = {}, [], []
    for d in range(1, n - 1):
        transform = pairings[d + 1].inv() * basis[n - d - 1] * diagonal
        ops = [transform * sp.diag(*list(values[ray, :])) * basis[d].T for ray in module_rays]
        operators[d] = ops
        for r, source in enumerate(ranks[d + 1]):
            for c, target in enumerate(ranks[d]):
                if not wides[source] <= wides[target]:
                    witnesses.append({"old_degree": d, "source_wide": source, "target_wide": target})
                    constraints.append([op[r, c] for op in ops])
    return {"ranks": ranks, "operators": operators, "constraints": sp.Matrix(constraints),
            "witnesses": witnesses, "values": values[module_rays, :], "weights": weights,
            "modules": modules, "pairings": pairings}


def support_certificate(ring):
    system = ring["constraints"]
    chosen_rows = list(system.T.rref()[1])
    selected = system[chosen_rows, :]
    chosen_columns = list(selected.rref()[1])
    minor = selected[:, chosen_columns]
    return {
        "constraints": [{**ring["witnesses"][r], "coefficients": rational_rows(system[r, :])[0]}
                        for r in chosen_rows],
        "minor_columns": chosen_columns,
        "minor_inverse": rational_rows(minor.inv()),
    }


def outfork_columns(record, ring):
    dimensions = {"1": (1, 0, 0, 0), "2": (0, 1, 0, 0), "3": (0, 0, 1, 0),
                  "4": (0, 0, 0, 1), "a": (1, 1, 0, 0), "b": (0, 1, 1, 0),
                  "c": (0, 1, 0, 1), "f": (0, 1, 1, 1)}
    column = {name: ring["modules"].index(record["module_dimensions"].index(list(dim)))
              for name, dim in dimensions.items()}
    eye = sp.eye(len(column))
    e = {name: eye[:, j] for name, j in column.items()}
    kernel = sp.Matrix.hstack(e["3"], e["4"], e["1"] + e["a"],
                             e["2"] / 2 + e["b"], e["2"] / 2 + e["c"], e["f"])
    nef_span = sp.Matrix.hstack(e["3"], e["4"], e["1"] + e["a"],
                               e["2"] + e["b"] + e["c"], e["f"])
    sample = e["1"] + e["2"] / 2 + e["3"] + e["4"] + e["a"] + e["b"] + e["f"]
    return column, kernel, nef_span, sample


def multiplication(ring, coefficients):
    ranks = ring["ranks"]
    return {d: sum((coefficients[j] * op for j, op in enumerate(ops)),
                   sp.zeros(len(ranks[d + 1]), len(ranks[d])))
            for d, ops in ring["operators"].items()}


def outfork_certificate(record, ring):
    column, kernel, nef_span, sample = outfork_columns(record, ring)
    operators = multiplication(ring, sample)
    middle = (operators[2] * operators[1]).T
    height = sample.T * ring["values"]
    top = sum(weight * value ** 4 for weight, value in zip(ring["weights"], height))
    return {"kernel_basis": rational_rows(kernel), "sample_coefficients": rational_rows(sample),
            "sample_middle_inverse": rational_rows(middle.inv()),
            "sample_middle_determinant": str(middle.det()), "sample_top": str(top)}


def verify_case(record, certificate):
    fan = certificate["fan"]
    alg = algebra(record)
    verify_g_fan(alg, fan)
    modules = [alg.module_from_integer_matrices(r["dimension_vector"],
               [(name, matrix) for name, matrix in r["arrow_matrices"]]) for r in fan["modules"]]
    assert [m.dimension_vector for m in modules] == record["module_dimensions"]
    assert [[len(a.hom_basis_to(b) or []) for b in modules] for a in modules] == record["hom_dimensions"]
    assert fan["tau_hom_dimensions"] == record["hom_to_tau_dimensions"]
    ring = ring_data(record, fan, [1] * record["vertices"])
    alternate = ring_data(record, fan, list(range(1, record["vertices"] + 1)))
    assert ring["pairings"] == alternate["pairings"]
    assert ring["operators"] == alternate["operators"]
    witnesses = {(w["old_degree"], w["source_wide"], w["target_wide"]): i
                 for i, w in enumerate(ring["witnesses"])}
    rows = []
    for witness in certificate["support"]["constraints"]:
        key = (witness["old_degree"], witness["source_wide"], witness["target_wide"])
        r = witnesses[key]
        row = ring["constraints"][r, :]
        assert rational_rows(row)[0] == witness["coefficients"]
        rows.append(row)
    selected = sp.Matrix.vstack(*rows)
    minor = selected[:, certificate["support"]["minor_columns"]]
    inverse = read_matrix(certificate["support"]["minor_inverse"])
    assert minor * inverse == inverse * minor == sp.eye(minor.rows)
    if record["case"] == "preproj_a4":
        assert minor.rows == minor.cols == len(ring["modules"]) == 26
        assert minor.det() == 1
        print("preproj_a4: 26 independent forbidden coefficients; only the zero multiplier")
        return
    assert record["case"] == "outfork" and minor.rows == 2
    column, kernel, nef_span, sample = outfork_columns(record, ring)
    assert ring["constraints"] * kernel == sp.zeros(ring["constraints"].rows, 6)
    assert kernel[[column[x] for x in ["3", "4", "a", "b", "c", "f"]], :] == sp.eye(6)
    extra = certificate["outfork"]
    assert read_matrix(extra["kernel_basis"]) == kernel
    assert read_matrix(extra["sample_coefficients"]) == sample
    maps = multiplication(ring, sample)
    middle = (maps[2] * maps[1]).T
    inv = read_matrix(extra["sample_middle_inverse"])
    assert middle * inv == inv * middle == sp.eye(8)
    assert middle.det() == sp.Rational(extra["sample_middle_determinant"])
    height = sample.T * ring["values"]
    top = sum(weight * value ** 4 for weight, value in zip(ring["weights"], height))
    assert top == sp.Rational(extra["sample_top"]) == 10
    assert abs(middle.det()) == 40
    # Check the whole polynomial identity ell^2*x_2=0 on the specified five-dimensional span.
    module2 = ring["modules"][column["2"]]
    atom = next(u for u, g in enumerate(record["genminimal_faces"]) if g == [module2])
    position = ring["ranks"][1].index(atom)
    families = [multiplication(ring, nef_span[:, j]) for j in range(5)]
    for j in range(5):
        for k in range(j, 5):
            term = families[j][2] * families[k][1]
            if j != k:
                term += families[k][2] * families[j][1]
            assert term[:, position] == sp.zeros(8, 1)
    print("outfork: support dimension 6; non-nef Lefschetz witness; nef-span annihilator checked")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", action="store_true")
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    parent_bytes = INPUT.read_bytes()
    parent = json.loads(parent_bytes)
    records = {r["case"]: r for r in parent["cases"]}
    parent_hash = sha256(parent_bytes).hexdigest()
    if args.verify:
        result = json.loads(args.output.read_text())
        assert result["schema"] == "wide-dual-perpendicular-basis-v1"
        assert result["input_sha256"] == parent_hash
    else:
        result = {"schema": "wide-dual-perpendicular-basis-v1", "date": datetime.now().astimezone().isoformat(),
                  "agent": "codex", "input_sha256": parent_hash, "module_field": "F_2",
                  "chow_field": "Q", "qpa_version": version("qpa-rust"), "sympy_version": sp.__version__,
                  "cases": []}
        for name in CASES:
            record = records[name]
            computed = finite_type_g_fan(algebra(record))
            arrows = [(a - 1, b - 1, f"a{i}") for i, (a, b) in enumerate(record["arrows"])]
            fan = json.loads(json.dumps(encode_g_fan(computed, arrows)))
            assert [m.dimension_vector for m in computed.modules] == record["module_dimensions"]
            assert [list(r) for r in computed.tau_hom_dimensions] == record["hom_to_tau_dimensions"]
            ring = ring_data(record, fan, [1] * record["vertices"])
            certificate = {"case": name, "fan": fan, "support": support_certificate(ring)}
            if name == "outfork":
                certificate["outfork"] = outfork_certificate(record, ring)
            result["cases"].append(certificate)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, separators=(",", ":")) + "\n")
    assert [c["case"] for c in result["cases"]] == list(CASES)
    for certificate in result["cases"]:
        verify_case(records[certificate["case"]], certificate)
    print("output_sha256", sha256(args.output.read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
