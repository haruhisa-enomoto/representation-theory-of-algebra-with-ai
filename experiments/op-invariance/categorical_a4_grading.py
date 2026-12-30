"""Certify the categorical grading of preprojective A4 over GF(2).

Generate: uv run python experiments/op-invariance/categorical_a4_grading.py
Verify:   uv run python experiments/op-invariance/categorical_a4_grading.py --verify

Verification reconstructs the 40 supplied modules, checks AR closure and split
residues with QPA, and recomputes homogeneous irreducible degrees modulo rad^2.
All algebra/module operations use QPA; Python solves degree equations and does
linear algebra on matrices of QPA morphisms.
"""
from __future__ import annotations

import argparse
from datetime import datetime
from importlib.metadata import version
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import qpa
from lib.ar_knitting_qpa import knit_indecomposables, isomorphism_class_index
from subcat.qpa_lattice import rref, to_int

EDGES = [(0, 1), (1, 0), (1, 2), (2, 1), (2, 3), (3, 2)]
WEIGHTS = [0, 1, 0, 1, 0, 1]
DILATION = 12


def algebra():
    quiver = qpa.Quiver.indexed(
        4, [(v + 1, w + 1, f"a{i}") for i, (v, w) in enumerate(EDGES)])
    parent = qpa.PathAlgebra(qpa.Field.prime(2), quiver)
    a = [parent.generator(f"a{i}") for i in range(6)]
    return parent.quotient([a[0] * a[1], a[1] * a[0] - a[2] * a[3],
                           a[3] * a[2] - a[4] * a[5], a[5] * a[4]])


def module_record(module):
    dims = module.dimension_vector
    return {"dimensions": dims, "actions": [
        to_int(module.arrow_matrices[i], dims[v], dims[w], 2)
        for i, (v, w) in enumerate(EDGES)]}


def basis_grading(record):
    dims = record["dimensions"]
    nodes = [(v, j) for v, d in enumerate(dims) for j in range(d)]
    adjacency = {x: [] for x in nodes}
    for i, (v, w) in enumerate(EDGES):
        for j, row in enumerate(record["actions"][i]):
            for k, value in enumerate(row):
                if value:
                    adjacency[v, j].append(((w, k), WEIGHTS[i]))
                    adjacency[w, k].append(((v, j), -WEIGHTS[i]))
    heights = {nodes[0]: 0}
    stack = [nodes[0]]
    while stack:
        x = stack.pop()
        for y, delta in adjacency[x]:
            proposed = heights[x] + delta
            if y in heights:
                assert heights[y] == proposed, "basis is not homogeneous"
            else:
                heights[y] = proposed
                stack.append(y)
    assert len(heights) == len(nodes), "disconnected basis support"
    minimum = min(heights.values())
    return [[heights[v, j] - minimum for j in range(d)]
            for v, d in enumerate(dims)]


def flatten(morphism):
    return [x for v, d in enumerate(morphism.source.dimension_vector)
            for row in to_int(morphism.vertex_matrices[v], d,
                              morphism.range.dimension_vector[v], 2)
            for x in row]


def homogeneous_components(morphism, source_grades, target_grades):
    source, target = morphism.source, morphism.range
    components = {}
    for v, ds in enumerate(source.dimension_vector):
        dt = target.dimension_vector[v]
        matrix = to_int(morphism.vertex_matrices[v], ds, dt, 2)
        for r, row in enumerate(matrix):
            for c, value in enumerate(row):
                if not value:
                    continue
                degree = target_grades[v][c] - source_grades[v][r]
                if degree not in components:
                    components[degree] = [
                        [[0] * max(1, t) for _ in range(max(1, s))]
                        for s, t in zip(source.dimension_vector, target.dimension_vector)]
                components[degree][v][r][c] = value
    return {d: source.homomorphism_to(target, matrices)
            for d, matrices in components.items()}


def certificate(algebra, modules):
    assert len(modules) == 40
    for i, module in enumerate(modules):
        assert isomorphism_class_index(modules[:i], module) is None
    for i, projective in enumerate(algebra.indecomposable_projectives()):
        assert modules[i].isomorphic_to(projective)
    records = [module_record(m) for m in modules]
    grades = [basis_grading(record) for record in records]
    pairs = set()
    for i, module in enumerate(modules):
        for method in ("irreducible_morphisms_starting_in",
                       "irreducible_morphisms_ending_in"):
            for morphism in getattr(module, method)():
                start = isomorphism_class_index(modules, morphism.source)
                end = isomorphism_class_index(modules, morphism.range)
                assert start is not None and end is not None, "AR catalog not closed"
                pairs.add((start, end))
    assert len(pairs) == 68
    radical, residues = {}, []
    for i, source in enumerate(modules):
        end = source.endomorphism_algebra()
        residues.append(end.dimension - len(end.radical_basis_matrices))
        assert residues[-1] == 1
        for j, target in enumerate(modules):
            radical[i, j] = (source.hom_basis_to(target) if i != j else [
                source.endomorphism_from_matrix(b) for b in end.radical_basis_matrices])
    arrows = []
    for i, j in sorted(pairs):
        width = sum(s * t for s, t in zip(modules[i].dimension_vector,
                                         modules[j].dimension_vector))
        square = rref([flatten(f.compose(g)) for k in range(40)
                       for f in radical[i, k] for g in radical[k, j]], width, 2)
        assert len(radical[i, j]) - len(square) == 1
        surviving = set()
        for morphism in radical[i, j]:
            for degree, component in homogeneous_components(
                    morphism, grades[i], grades[j]).items():
                if len(rref(square + [flatten(component)], width, 2)) > len(square):
                    surviving.add(degree)
        assert len(surviving) == 1, "irreducible quotient not homogeneous"
        arrows.append({"source": i, "target": j, "degree": surviving.pop(),
                       "radical_dimension": len(radical[i, j]),
                       "radical_square_dimension": len(square)})
    adjacency = [[] for _ in modules]
    for arrow in arrows:
        i, j = arrow["source"], arrow["target"]
        difference = 1 - DILATION * arrow["degree"]
        adjacency[i].append((j, difference))
        adjacency[j].append((i, -difference))
    heights = {0: 0}
    stack = [0]
    while stack:
        i = stack.pop()
        for j, difference in adjacency[i]:
            proposed = heights[i] + difference
            if j in heights:
                assert heights[j] == proposed, "inconsistent categorical height"
            else:
                heights[j] = proposed
                stack.append(j)
    assert len(heights) == 40
    heights = [heights[i] for i in range(40)]
    assert heights[:4] == [0, -6, -12, -18]
    for i, module in enumerate(modules[:4]):
        top = module.top_projection()
        matrix = to_int(top.vertex_matrices[i], module.dimension_vector[i],
                        top.range.dimension_vector[i], 2)
        assert {grades[i][i][r] for r, row in enumerate(matrix) if any(row)} == {0}
    algebra_degrees = [DILATION * d + heights[v] - heights[w]
                       for (v, w), d in zip(EDGES, WEIGHTS)]
    assert algebra_degrees == [6] * 6
    # Vertex height change s -> s-6v gives degree 12d modulo eight.
    for (v, w), d in zip(EDGES, WEIGHTS):
        assert (6 - 6 * (w - v)) % 8 == (12 * d) % 8
    return {"field": "GF(2)", "module_side": "right", "modules": records,
            "original_grades": grades, "split_residue_dimensions": residues,
            "arrows": arrows, "dilation": DILATION, "heights": heights,
            "categorical_arrow_degrees": algebra_degrees,
            "ar_complete": True, "algebra_dimension": int(algebra.dimension())}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", action="store_true")
    parser.add_argument("--output", type=Path,
                        default=ROOT / "data/op-invariance/categorical_a4_grading.json")
    parser.add_argument("--profiles", type=Path,
                        default=ROOT / "data/op-invariance/cyclic_cover_power_probe.json")
    args = parser.parse_args()
    profiles = json.loads(args.profiles.read_text())
    rows = {r["period"]: r for r in profiles["rows"]
            if r["case"] == "preprojective_a4"}
    base, cover = rows[1]["profile_q"][:9], rows[2]["profile_q"][:9]
    assert base == [1, 4, 12, 30, 66, 126, 223, 360, 546]
    assert cover == [1, 8, 40, 156, 516, 1500, 3938, 9488, 21238]
    assert rows[1]["profile_s"][:9] == base and rows[2]["profile_s"][:9] == cover

    def low_power(coefficients, exponent):
        result = [1] + [0] * 8
        for _ in range(exponent):
            result = [sum(result[i] * coefficients[k - i] for i in range(k + 1))
                      for k in range(9)]
        return result

    comparison = {"base_first_nine": base, "old_twofold_first_nine": cover,
                  "categorical_period_eight": low_power(cover, 4),
                  "eighth_power_prediction": low_power(base, 8)}
    assert comparison["categorical_period_eight"][8] == 113669816
    assert comparison["eighth_power_prediction"][8] == 113669824
    a = algebra()
    if args.verify:
        stored = json.loads(args.output.read_text())
        modules = [a.module_from_integer_matrices(record["dimensions"], [
            (f"a{i}", record["actions"][i]) for i, (v, w) in enumerate(EDGES)
            if record["dimensions"][v] and record["dimensions"][w]])
            for record in stored["certificate"]["modules"]]
        assert certificate(a, modules) == stored["certificate"]
        assert comparison == stored["profile_comparison"]
    else:
        knit = knit_indecomposables(a, expected_count=40)
        assert knit.complete
        payload = {"date": datetime.now().astimezone().isoformat(),
                   "qpa_rust": version("qpa-rust"),
                   "certificate": certificate(a, list(knit.modules)),
                   "profile_comparison": comparison}
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(payload, indent=2) + "\n")
    print("Verified: 40 split indecomposables, 68 homogeneous irreducible spaces;")
    print("dilation 12, projective shifts (0,-6,-12,-18), all arrow degrees 6.")
    print("Categorical period-eight cover: four copies of the old period-two cover.")
    print("Certified profile dependency: rank eight is 113669816, versus 113669824.")


if __name__ == "__main__":
    main()
