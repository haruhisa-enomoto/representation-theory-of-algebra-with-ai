"""Verify the four reciprocal-arrow and reciprocal-return quotients at U and J."""
import argparse
import json
import platform
from datetime import datetime, timezone
from importlib.metadata import version
from itertools import product
from pathlib import Path

import qpa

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


def reciprocal_quotient(raw, kind):
    vertices = raw.quiver.vertices
    arrows = raw.quiver.arrows
    u, j = vertices[6], vertices[7]
    forward, = [name for a, b, name in arrows if (a, b) == (u, j)]
    backward, = [name for a, b, name in arrows if (a, b) == (j, u)]
    words = {"U_to_J": [forward], "J_to_U": [backward],
             "return_U": [forward, backward], "return_J": [backward, forward]}
    word = words[kind]
    removed = word[0] if len(word) == 1 else None
    retained = [(a, b, name) for a, b, name in arrows if name != removed]
    path = qpa.PathAlgebra(qpa.Field.rational(), qpa.Quiver(vertices, retained))

    def product_word(names):
        value = path.generator(names[0])
        for name in names[1:]:
            value *= path.generator(name)
        return value

    relations = []
    for definition in raw.relations:
        reduced = path.zero()
        for term, coefficient in definition.terms:
            labels = [str(a) for a in term.walk]
            require(labels, "constant term in admissible presentation")
            if removed not in labels:
                reduced += product_word(labels).scale_left(coefficient)
        if not reduced.is_zero:
            relations.append(reduced)
    if len(word) == 2:
        relations.append(product_word(word))
    return path.quotient(relations)


def verify_pds(modules, bound):
    result = []
    for module in modules:
        pd = module.projective_dimension(bound)
        require(pd is not None, "resolution exceeds its announced bound")
        require((module.nth_syzygy(pd) if pd else module).is_projective, "terminal syzygy")
        if pd:
            require(not module.nth_syzygy(pd - 1).is_projective, "exact final degree")
        result.append(pd)
    return result


def calculate():
    modules = generators()
    hom = [[x.hom_dimension_to(y) for y in modules] for x in modules]
    pres = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(modules, 14)
    require(not pres.relations_may_be_incomplete, "truncated set of relations")
    raw = pres.algebra.quotient_algebra
    require(int(raw.dimension()) == sum(map(sum,hom)) == 58, "primary dimension")
    require([p.dimension_vector for p in raw.indecomposable_projectives()] == hom,
            "orientation of generated presentation")
    result = {}
    for kind, size, degree in (("U_to_J",37,6), ("J_to_U",30,5), ("return_U",42,8),
                               ("return_J",42,6)):
        opposite = reciprocal_quotient(raw, kind)
        require(int(opposite.dimension()) == size, "quotient dimension")
        units = [[int(i == j) for j in range(8)] for i in range(8)]
        result[kind] = {"dimension": size}
        simples = opposite.simple_modules()
        require([s.dimension_vector for s in simples] == units, "primitive simple indexing")
        result[kind]["opposite_simple_pds"] = verify_pds(simples, degree)
        for label, side in (("right",opposite.opposite()), ("opposite",opposite)):
            injectives = side.indecomposable_injectives()
            require([i.socle_inclusion().source.dimension_vector for i in injectives] == units,
                    "primitive injective indexing")
            result[kind][label + "_injective_pds"] = verify_pds(injectives, degree)
        require(all(max(values) == degree for key, values in result[kind].items()
                    if key.endswith("_pds")), "global or regular dimension")
    return {"format_version": 1, "field": "Q", "colours": 3, "arrow_order": list(ARROWS),
            "U": U, "J": J, "presentation_bound": 14, "order": LABELS, "cases": result}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--verify", type=Path)
    mode.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = calculate()
    if args.verify:
        stored = json.loads(args.verify.read_text())
        stored.pop("run")
        require(stored == result, "certificate mismatch")
        print("Verified four finite global dimensions and both sets of regular resolutions.")
        return
    result["run"] = {"date_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                     "engine": "qpa-rust", "engine_version": version("qpa-rust"),
                     "python": platform.python_version(), "os": platform.system(),
                     "architecture": platform.machine(), "agent": "Codex /root/finite_side"}
    args.output.write_text(json.dumps(result,separators=(",",":")) + "\n")


if __name__ == "__main__":
    main()
