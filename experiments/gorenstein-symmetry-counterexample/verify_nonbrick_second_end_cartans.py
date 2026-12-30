"""Compute the integral Cartan obstructions for 64 second endomorphism algebras."""
import argparse
import json
import platform
from datetime import datetime, timezone
from importlib.metadata import version
from itertools import combinations, product
from pathlib import Path

import qpa
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form

ARROWS = ("x", "y", "z")
LABELS = ["P0", "P1", "P2", "S0", "S1", "S2", "U", "J"]
U = [[[1, 0], [0, 1], [0, 0]], [[0, 1], [0, 0], [0, 0]], [[0, 0], [0, 0], [0, 1]]]
J = [[[1, 0], [0, 1]], [[0, 1], [0, 0]], [[0, 0], [0, 0]]]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def generators():
    vertices = [str(i) for i in range(3)]
    arrows = [(str(i), str((i + 1) % 3), f"{a}{i}") for i in range(3) for a in ARROWS]
    path = qpa.PathAlgebra(qpa.Field.rational(), qpa.Quiver(vertices, arrows))
    relations = []
    for i in range(3):
        left = [path.generator(f"{a}{i}") for a in ARROWS]
        right = [path.generator(f"{a}{(i + 1) % 3}") for a in ARROWS]
        socle = left[0] * right[0]
        for j, k in product(range(3), repeat=2):
            if j == k == 0:
                continue
            word = left[j] * right[k]
            relations.append(word - socle if j == k else word)
    algebra = path.quotient(relations)
    require(int(algebra.dimension()) == 15, "dimension of R")
    modules = [*algebra.indecomposable_projectives(), *algebra.simple_modules()]
    for matrix_triple in (U, J):
        modules.append(algebra.module_from_integer_matrices(
            [len(matrix_triple[0]), len(matrix_triple[0][0]), 0],
            [(a + "0", matrix) for a, matrix in zip(ARROWS, matrix_triple, strict=True)],
        ))
    return modules


def hom_matrix(modules):
    return sp.Matrix([[x.hom_dimension_to(y) for y in modules] for x in modules])


def failed_columns(cartan):
    basis = hermite_normal_form(cartan)
    return [j for j in range(cartan.cols)
            if hermite_normal_form(cartan.row_join(cartan.T[:, j])) != basis]


def rank_mod_two(matrix):
    return matrix.to_DM().convert_to(sp.GF(2)).rank()


def orientation(algebra, expected_projective_rows):
    projectives = list(algebra.indecomposable_projectives())
    injectives = list(algebra.indecomposable_injectives())
    require(sp.Matrix([p.dimension_vector for p in projectives]) == expected_projective_rows,
            "orientation of the primary algebra")
    units = [[int(i == j) for j in range(8)] for i in range(8)]
    require([p.top_projection().range.dimension_vector for p in projectives] == units
            and [i.socle_inclusion().source.dimension_vector for i in injectives] == units,
            "primary primitive order")
    choices = [i for i, module in enumerate(injectives) if not module.is_projective]
    require(choices == list(range(3, 8)), "nonprojective injectives")
    full = hom_matrix(projectives + [injectives[i] for i in choices])
    results = []
    for size in range(6):
        for subset in combinations(choices, size):
            selected = [*range(8), *(8 + choices.index(i) for i in subset)]
            cartan = full.extract(selected, selected)
            right = failed_columns(cartan)
            opposite = failed_columns(cartan.T)
            require(right and opposite, "global Cartan survivor")
            result = {"subset": subset, "dimension": int(sum(cartan)),
                      "determinant": int(cartan.det()), "right_failed": right,
                      "opposite_failed": opposite}
            # A difference between the two column spaces modulo two already forbids inclusion.
            result["fails_mod_2"] = rank_mod_two(cartan.row_join(cartan.T)) > rank_mod_two(cartan)
            results.append(result)
    return {"full_hom_matrix": full.tolist(), "cases": results}


def trace_quotient(raw):
    # In the opposite presentation deleting U computes (E/E e_U E)^op.
    vertices = [name for index, name in enumerate(raw.quiver.vertices) if index != 6]
    arrows = [(a, b, name) for a, b, name in raw.quiver.arrows if a in vertices and b in vertices]
    names = {name for _, _, name in arrows}
    path = qpa.PathAlgebra(qpa.Field.rational(), qpa.Quiver(vertices, arrows))
    relations = []
    for old_relation in raw.relations:
        reduced = path.zero()
        for word, coefficient in old_relation.terms:
            arrows_in_word = [str(arrow) for arrow in word.walk]
            require(arrows_in_word, "bound-quiver relation contains an idempotent")
            if all(arrow in names for arrow in arrows_in_word):
                term = path.generator(arrows_in_word[0])
                for arrow in arrows_in_word[1:]:
                    term = term * path.generator(arrow)
                reduced += term.scale_left(coefficient)
        if not reduced.is_zero:
            relations.append(reduced)
    quotient = path.quotient(relations)
    require(int(quotient.dimension()) == 21, "trace quotient dimension")
    result = {"dimension": 21, "removed_primary_index": 6,
              "order": [label for label in LABELS if label != "U"]}
    units = [[int(i == j) for j in range(7)] for i in range(7)]
    for name, side in (("right", quotient.opposite()), ("opposite", quotient)):
        injectives = list(side.indecomposable_injectives())
        require([w.socle_inclusion().source.dimension_vector for w in injectives] == units,
                "trace quotient injective index")
        pds = [w.projective_dimension(3) for w in injectives]
        require(all(pd is not None for pd in pds) and max(pds) == 3, "trace quotient pds")
        for w, pd in zip(injectives, pds, strict=True):
            require((w.nth_syzygy(pd) if pd else w).is_projective, "nonprojective terminal syzygy")
            require(not pd or not w.nth_syzygy(pd-1).is_projective, "nonminimal quotient pd")
        result[name + "_injective_pds"] = pds
    return result


def calculate():
    modules = generators()
    hom = hom_matrix(modules)
    presentation = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(modules, 14)
    require(not presentation.relations_may_be_incomplete, "truncated relations")
    raw = presentation.algebra.quotient_algebra
    require(int(raw.dimension()) == int(sum(hom)) == 58, "primary endomorphism dimension")
    result = {"format_version": 1, "field": "Q", "colours": 3, "arrow_order": ARROWS,
              "U": U, "J": J, "primary_generator_order": LABELS, "presentation_bound": 14,
              "E": orientation(raw.opposite(), hom.T), "E_op": orientation(raw, hom),
              "trace_quotient": trace_quotient(raw)}
    return json.loads(json.dumps(result, default=int))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument("--verify", type=Path)
    modes.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = calculate()
    if args.verify:
        saved = json.loads(args.verify.read_text())
        saved.pop("run")
        require(saved == result, "certificate differs")
        print("Verified 64 integral Cartan obstructions on both sides and the trace quotient resolutions.")
        return
    result["run"] = {"date_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                     "engine": "qpa-rust", "engine_version": version("qpa-rust"),
                     "sympy": version("sympy"), "python": platform.python_version(),
                     "os": platform.system(), "architecture": platform.machine(),
                     "agent": "Codex /root/finite_side"}
    args.output.write_text(json.dumps(result, separators=(",", ":")) + "\n")
    for name in ("E", "E_op"):
        cases = result[name]["cases"]
        print(name, "cases", len(cases), "singular", sum(r["determinant"] == 0 for r in cases),
              "excluded mod 2", sum(r["fails_mod_2"] for r in cases))


if __name__ == "__main__":
    main()
