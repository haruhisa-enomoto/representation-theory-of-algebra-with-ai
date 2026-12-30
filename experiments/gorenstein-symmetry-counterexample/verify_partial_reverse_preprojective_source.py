"""Certify the GF(5) partial-reverse dimension48 injective source.

Run --generate once to save the discovered maps. Default mode reads those
maps, constructs the actual injective-cover prefix, and checks a splitting;
it performs no Hom-basis search. This is a closed one-off experiment.
Right modules, traversal-order paths, row-vector matrices; qpa is the oracle.
"""
from __future__ import annotations

import argparse
from datetime import datetime
from fractions import Fraction
from importlib.metadata import version
from itertools import permutations
import json
from pathlib import Path

import qpa


DEFAULT = Path("data/gorenstein-symmetry-counterexample/2026-10-15-partial-reverse48-GF5-third-injective-source.json")
NAMES = ["a0", "a1", "a2", "b", "c0", "c1", "c2", "d", "g", "tau", "x", "vp0", "vp1", "vp2"]
CARTAN = [[4, 3, 4, 3], [1, 1, 1, 1], [7, 4, 4, 3], [6, 4, 1, 1]]


def context():
    field = qpa.Field.prime(5)
    arrows = [("e0", "e1", f"a{i}") for i in range(3)] + [("e1", "e0", "b")]
    arrows += [("f0", "f1", f"c{i}") for i in range(3)] + [("f1", "f0", "d")]
    arrows += [("e0", "f0", "g"), ("e1", "f1", "tau"), ("f0", "e0", "x")]
    arrows += [("f1", "e0", f"vp{i}") for i in range(3)]
    path = qpa.PathAlgebra(field, qpa.Quiver(["e0", "e1", "f0", "f1"], arrows))
    a0, a1, a2, b, c0, c1, c2, d, g, tau, x, *vs = [path.generator(s) for s in NAMES]
    relations = [b*a0, b*a1, b*a2, d*c0, d*c1, d*c2,
                 g*c0-a0*tau, g*c1-a1*tau, g*c2-a2*tau, tau*d-b*g,
                 g*x-a2*b, x*g-c2*d, d*x-vs[0]*a0*b,
                 vs[0]*a1-vs[1]*a0, vs[1]*a1-vs[2]*a0,
                 vs[0]*a2-vs[2]*a1, vs[1]*a2, vs[2]*a2, vs[2]*a1*b,
                 x*a0-c0*vs[2]*a1, x*a1-c0*vs[0]*a0, x*a2-c0*vs[0]*a0]
    for i, v in enumerate(vs):
        relations += [tau*v, v*g, c1*v-c0*v-c0*v*a0*b,
                      c2*v-c0*v-c0*vs[(i+1) % 3]*a0*b]
    algebra = path.quotient(relations)
    assert int(algebra.dimension()) == 48
    assert [list(p.dimension_vector) for p in algebra.indecomposable_projectives()] == CARTAN
    return algebra


def coefficient(algebra):
    actions = []
    for i in range(3):
        matrix = [[0]*4 for _ in range(6)]
        if i < 2:
            for j in range(3):
                matrix[j][j+i] = 1
        else:
            matrix[0][3] = 1
        actions.append((f"a{i}", matrix))
    b = [[0]*6 for _ in range(4)]
    for j in range(3):
        b[j][j+3] = 1
    return algebra.module_from_integer_matrices([6, 4, 0, 0], actions + [("b", b)])


def pack(matrix):
    return {"rows": len(matrix), "columns": len(matrix[0]) if matrix else 0,
            "entries": [[i, j, x.representative] for i, row in enumerate(matrix)
                        for j, x in enumerate(row) if not x.is_zero]}


def unpack(data):
    rows, columns = data["rows"], data["columns"]
    matrix = [[0]*columns for _ in range(rows)]
    seen = set()
    for i, j, x in data["entries"]:
        assert 0 <= i < rows and 0 <= j < columns and 0 < x < 5
        assert (i, j) not in seen
        seen.add((i, j)); matrix[i][j] = x
    return matrix


def pack_map(f):
    return [pack(m) for m in f.vertex_matrices]


def pack_module(module):
    return {"dimension": list(module.dimension_vector),
            "actions": [pack(m) for m in module.arrow_matrices]}


def third_injective_kernel(algebra):
    module = algebra.indecomposable_injectives()[1]
    prefix = []
    for step in range(3):
        cover = module.projective_cover()
        inclusion = cover.kernel_inclusion()
        assert cover.source.is_projective and cover.cokernel().is_zero
        assert inclusion.kernel().is_zero
        assert inclusion.compose(cover).image_module().is_zero
        prefix.append({"step": step, "target_dimension": list(module.dimension_vector),
                       "projective_dimension": list(cover.source.dimension_vector),
                       "kernel_dimension": list(inclusion.source.dimension_vector),
                       "cover": pack_map(cover), "kernel_inclusion": pack_map(inclusion)})
        module = inclusion.source
    assert list(module.dimension_vector) == [114, 80, 109, 85]
    return module, prefix


def generate(path):
    algebra = context(); source = coefficient(algebra)
    target, prefix = third_injective_kernel(algebra)
    incoming = source.hom_basis_to(target); outgoing = target.hom_basis_to(source)
    f, g = incoming[99], outgoing[139]
    composite = f.compose(g)
    assert composite.is_isomorphism
    r = g.compose(composite.inverse())
    assert f.compose(r) == source.identity()
    record = {"schema": 1, "date": datetime.now().astimezone().isoformat(),
              "agent": "assistant (pi)", "engine": "qpa-rust", "version": version("qpa-rust"),
              "field": "GF(5)", "vertices": ["e0", "e1", "f0", "f1"],
              "arrow_order": NAMES, "cartan": CARTAN, "source": pack_module(source),
              "target": pack_module(target), "prefix": prefix,
              "section": pack_map(f), "retraction": pack_map(r)}
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(record, indent=2) + "\n")


def verify(path):
    record = json.loads(path.read_text())
    assert record["schema"] == 1 and record["field"] == "GF(5)"
    assert record["vertices"] == ["e0", "e1", "f0", "f1"]
    assert record["arrow_order"] == NAMES and record["cartan"] == CARTAN
    algebra = context(); source = coefficient(algebra)
    assert pack_module(source) == record["source"]
    actual, prefix = third_injective_kernel(algebra)
    same_basis = pack_module(actual) == record["target"]
    if same_basis:
        target = actual
    else:
        target = algebra.module_from_integer_matrices(record["target"]["dimension"],
                    [(name, unpack(m)) for name, m in zip(NAMES, record["target"]["actions"])
                     if m["entries"]])
        # Transport the recorded target to the actual third syzygy if an engine
        # release changes bases. No version/hash allowlist is imposed.
        iso = target.isomorphism_to(actual)
        assert iso is not None and iso.is_isomorphism
    f = source.homomorphism_to(target, [unpack(m) for m in record["section"]])
    r = target.homomorphism_to(source, [unpack(m) for m in record["retraction"]])
    assert f.compose(r) == source.identity()
    if not same_basis:
        f = f.compose(iso); r = iso.inverse().compose(r)
        assert f.compose(r) == source.identity()
    euler = [Fraction(1, 2), Fraction(-3, 2), Fraction(-1, 2), Fraction(3, 2)]
    assert [sum(euler[i]*CARTAN[i][j] for i in range(4)) for j in range(4)] == [6, 4, 0, 0]
    assert any(x.denominator != 1 for x in euler)
    determinant = 0
    for permutation in permutations(range(4)):
        inversions = sum(permutation[i] > permutation[j] for i in range(4) for j in range(i+1, 4))
        term = (-1)**inversions
        for i in range(4):
            term *= CARTAN[i][permutation[i]]
        determinant += term
    assert determinant == 4
    print(json.dumps({"verified": True, "engine": "qpa-rust", "version": version("qpa-rust"),
                      "field": "GF(5)", "algebra_dimension": 48, "cartan_determinant": determinant,
                      "source": list(source.dimension_vector), "third_kernel": list(actual.dimension_vector),
                      "section_retraction_identity": True, "same_target_basis": same_basis,
                      "saved_prefix_matches": prefix == record["prefix"],
                      "euler": [str(x) for x in euler]}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--certificate", type=Path, default=DEFAULT)
    parser.add_argument("--generate", action="store_true")
    args = parser.parse_args()
    if args.generate:
        generate(args.certificate)
    verify(args.certificate)
