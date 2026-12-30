"""Check the 64 rational Jørgensen–Şega generator enlargements by radical sections."""

import argparse
import hashlib
import itertools
import json
import platform
from functools import lru_cache
from graphlib import TopologicalSorter
from importlib.metadata import version
from pathlib import Path

import qpa
import sympy as sp


SOURCE = Path("experiments/weak-gorenstein-symmetry-counterexample/js29-input.json")
OUTPUT = Path("data/gorenstein-symmetry-counterexample/js-loewy-repairs.json")
BASE = ("R", "M", "k")
OPTIONAL = ("R01", "R02", "R12", "R13", "R23", "M01")
NAMES = BASE + OPTIONAL
# A quotient or radical with just one nonzero degree is a sum of copies of k.
TRUNCATION = {"R": "R02", "M": "M01", "R02": "R01", "R13": "R12",
              "M01": "k", "R01": "k", "R12": "k", "R23": "k"}
RADICAL = {"R": "R13", "R02": "R12", "R13": "R23",
           "M01": "k", "R01": "k", "R12": "k", "R23": "k"}
SPECIAL = ("R01", "R02", "R13", "M01")


def covering_algebra(inputs):
    assert inputs["schema"] == "weak-gorenstein-js29-v1"
    assert inputs["field"] == "Q" and inputs["parameter"] == 2
    loops = inputs["corner_loops"]
    assert loops == list("tuvxyz")
    vertices = [f"d{i}" for i in range(4)]
    arrows = [(vertices[i], vertices[i + 1], f"{letter}{i}")
              for i in range(3) for letter in loops]
    field = qpa.Field.rational()
    path = qpa.PathAlgebra(field, qpa.Quiver(vertices, arrows))
    definitions = list(inputs["corner_relations"])
    for x, y in itertools.combinations(loops, 2):
        definitions.append([(1, x + y), (-1, y + x)])
    relations = []
    for degree in range(2):
        for terms in definitions:
            relation = path.zero()
            for coefficient, (x, y) in terms:
                word = path.generator(f"{x}{degree}") * path.generator(f"{y}{degree + 1}")
                relation += word.scale_left(field.element(coefficient))
            relations.append(relation)
    return path.quotient(relations), loops


def graded_modules(algebra, loops):
    regular = algebra.indecomposable_projectives()[0]
    free = qpa.MatrixModule.direct_sum([regular, regular])
    zero = algebra.field.element(0)
    generators = []
    # Columns of [[v, 2x], [y, z]]. Evaluate each path on its own free generator.
    for x, y in (("v", "y"), ("x", "z")):
        a = free.arrow_matrices[loops.index(x)][0]
        b = free.arrow_matrices[loops.index(y)][1]
        if x == "x":
            a = [entry + entry for entry in a]
        coordinates = [[zero] * d for d in free.dimension_vector]
        coordinates[1] = [a_i + b_i for a_i, b_i in zip(a, b, strict=True)]
        generators.append(free.element(coordinates))
    marked = free.subrepresentation_inclusion(generators).cokernel()
    assert regular.dimension_vector == [1, 6, 6, 1]
    assert marked.dimension_vector == [2, 10, 2, 0]
    assert marked.socle().dimension_vector == [0, 1, 2, 0]
    modules = {"R": regular, "M": marked, "k": algebra.simple_modules()[0]}
    for name in OPTIONAL:
        modules[name] = section(algebra, loops, modules[name[0]], int(name[1]), int(name[2]))
    for module in modules.values():
        assert module.top().dimension == module.dimension_vector[0]
    return modules


def section(algebra, loops, module, first, last):
    """Take the module's degrees first through last, and place its first degree at zero."""
    dimensions = [module.dimension_vector[first + i] if first + i <= last else 0
                  for i in range(4)]
    actions = []
    for i in range(3):
        if dimensions[i] and dimensions[i + 1]:
            for j, letter in enumerate(loops):
                matrix = module.arrow_matrices[(first + i) * len(loops) + j]
                actions.append((f"{letter}{i}", matrix))
    return algebra.module_from_matrices(dimensions, actions)


def hom_table(algebra, loops, modules):
    shifts = {name: [section(algebra, loops, module, i, 3) for i in range(4)]
              for name, module in modules.items()}
    hom = {(x, y): [modules[x].hom_dimension_to(shift) for shift in shifts[y]]
           for x in NAMES for y in NAMES}
    assert all(hom[x, x][0] == 1 for x in NAMES)
    assert hom["M", "M"] == [1, 16, 4, 0]
    # The original grading can be refined to make every nonidentity map positive.
    predecessors = {y: [x for x in NAMES if x != y and hom[x, y][0]] for y in NAMES}
    order = list(TopologicalSorter(predecessors).static_order())
    return hom, order


def classify(hom, lengths):
    t = sp.symbols("t")
    polynomials = {key: sum(a * t**j for j, a in enumerate(values))
                   for key, values in hom.items()}

    @lru_cache(None)
    def reductions(group):
        if group == ("k",):
            return []
        for x in group:
            if x == "k":
                continue
            smaller = tuple(y for y in group if y != x)
            target = TRUNCATION[x]
            last_degree_killed = all(not any(hom[x, y][:max(0, lengths[y] - lengths[x] + 1)])
                                     for y in smaller)
            if target in smaller and last_degree_killed:
                rest = reductions(smaller)
                if rest is not None:
                    return [{"remove": x, "map": "top truncation", "section": target}] + rest
            source = RADICAL.get(x)
            if source in smaller and all(hom[y, x][0] == 0 for y in smaller):
                rest = reductions(smaller)
                if rest is not None:
                    return [{"remove": x, "map": "radical inclusion", "section": source}] + rest
        return None

    cases = []
    counts = {"nonreciprocal": 0, "elementary_reductions": 0, "two_step": 0}
    for size in range(len(OPTIONAL) + 1):
        for extra in itertools.combinations(OPTIONAL, size):
            group = BASE + extra
            matrix = sp.Matrix([[polynomials[x, y] for y in group] for x in group])
            coefficients = list(map(int, reversed(sp.Poly(matrix.det(method="domain-ge"), t).all_coeffs())))
            assert coefficients[0] == 1
            case = {"additional_summands": extra, "endomorphism_algebra_dimension":
                    sum(sum(hom[x, y]) for x in group for y in group),
                    "determinant_ascending": coefficients}
            reciprocal = coefficients in (coefficients[::-1], [-a for a in reversed(coefficients)])
            if not reciprocal:
                outcome = "nonreciprocal"
            else:
                assert coefficients == [1]
                steps = reductions(group)
                if steps is not None:
                    outcome = "elementary_reductions"
                    case["resolution_steps"] = steps
                else:
                    assert extra == SPECIAL
                    outcome = "two_step"
                    targets = ("M", "k", "R01", "R02", "R13", "M01")
                    hom_dimensions = [sum(hom["R12", y]) for y in targets]
                    assert hom_dimensions == [20, 6, 36, 37, 12, 60]
                    assert hom_dimensions == [sum(hom["R02", y]) + 6 * sum(hom["k", y])
                                              - sum(hom["R01", y]) for y in targets]
                    assert all(not any(hom["R13", y][:max(0, lengths[y] - lengths["R13"] + 1)])
                               for y in targets if y != "R13")
                    assert reductions(tuple(y for y in targets if y != "R13")) is not None
                    case["first_removal"] = {"remove": "R", "map": "top truncation", "section": "R02"}
                    case["second_removal"] = {"remove": "R13", "map": "two-step coresolution of R12",
                                              "targets": targets, "hom_dimensions": hom_dimensions}
                    case["remaining_steps"] = reductions(tuple(y for y in targets if y != "R13"))
            case["outcome"] = outcome
            counts[outcome] += 1
            cases.append(case)
    assert counts == {"nonreciprocal": 49, "elementary_reductions": 14, "two_step": 1}
    return counts, cases


def certificate():
    inputs = json.loads(SOURCE.read_text())
    algebra, loops = covering_algebra(inputs)
    modules = graded_modules(algebra, loops)
    hom, order = hom_table(algebra, loops, modules)
    lengths = {name: mod.loewy_length for name, mod in modules.items()}
    counts, cases = classify(hom, lengths)
    return {"schema": "js-loewy-repairs-v1", "field": "Q", "parameter": 2,
            "source_algebra_input": str(SOURCE),
            "source_input_sha256": hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
            "software": {"python": platform.python_version(), "qpa-rust": version("qpa-rust"),
                         "sympy": sp.__version__}, "base_summands": BASE, "optional_summands": OPTIONAL,
            "graded_dimension_vectors": {x: m.dimension_vector for x, m in modules.items()},
            "graded_hom_dimensions_degrees_0_to_3": {x: {y: hom[x, y] for y in NAMES} for x in NAMES},
            "degree_zero_topological_order": order, "counts": counts, "cases": cases}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    parser.add_argument("--verify", action="store_true", help="compare the mathematical data with --output")
    args = parser.parse_args()
    result = json.loads(json.dumps(certificate()))
    if args.verify:
        saved = json.loads(args.output.read_text())
        # Version strings document the run; compare the actual mathematical certificate on replay.
        assert {k: v for k, v in saved.items() if k != "software"} == {
            k: v for k, v in result.items() if k != "software"}
        print(f"Verified {args.output}")
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2) + "\n")
        print(f"Wrote {args.output}")
    print(result["counts"])


if __name__ == "__main__":
    main()
