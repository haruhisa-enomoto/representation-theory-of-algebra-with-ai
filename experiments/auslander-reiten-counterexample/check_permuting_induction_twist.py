"""Check the mixed rows for the signed-interchange induction twist over Q.

For theta=(beta tensor identity) composed with factor interchange, compute
the minimal cosyzygy of each twisted mixed row. Vanishing of its socle-to-top
map excludes all simple direct summands. The mathematical note explains why
this excludes projective cancellation for every two-branch extension.
"""

import argparse
from datetime import datetime
from fractions import Fraction
from hashlib import sha256
from importlib.metadata import version
import json
from pathlib import Path
import platform
import re
import time

import qpa


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--core", type=Path,
                        default=Path("data/auslander-reiten-counterexample/symmetric-tensor-first-core.json"))
    parser.add_argument("--rows", type=Path,
                        default=Path("data/auslander-reiten-counterexample/symmetric-periodic-quotient-rows.json"))
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    start = time.monotonic()
    core_bytes, rows_bytes = args.core.read_bytes(), args.rows.read_bytes()
    rec, row_certificate = json.loads(core_bytes), json.loads(rows_bytes)
    assert row_certificate["verification_status"] == "passed"
    assert row_certificate["core_sha256"] == sha256(core_bytes).hexdigest()
    rows = row_certificate["rows"]
    field = qpa.Field.rational()

    def scalar(value):
        value = Fraction(value)
        return field.element(value.numerator, value.denominator)

    def sparse(matrices):
        return [[[i, j, str(Fraction(int(c.numerator), int(c.denominator)))]
                 for i, line in enumerate(matrix) for j, c in enumerate(line) if not c.is_zero]
                for matrix in matrices]

    paths = qpa.PathAlgebra(field, qpa.Quiver(rec["vertices"], [tuple(a) for a in rec["arrows"]]))
    relations = []
    for expression in rec["relations"]:
        terms = re.findall(r"\((-?\d+)\)\*([A-Za-z0-9_*^]+)", expression)
        assert "+".join(f"({c})*{w}" for c, w in terms) == expression
        value = paths.zero()
        for coefficient, word in terms:
            term = None
            for factor in word.split("*"):
                name, _, exponent = factor.partition("^")
                for _ in range(int(exponent or "1")):
                    term = paths.generator(name) if term is None else term * paths.generator(name)
            value += term.scale_left(scalar(coefficient))
        relations.append(value)
    algebra = paths.quotient(relations)
    assert algebra.dimension() == "200"
    wrapper = qpa.QuiverAlgebra.from_quotient_algebra(algebra)
    checks = []
    for vertex in [1, 2]:
        row = rows[vertex]
        dimensions, actions = row["dimension_vector"], {}
        for (source, target, name), entries in zip(rec["arrows"], row["arrow_actions"], strict=True):
            matrix = [[Fraction(0) for _ in range(dimensions[rec["vertices"].index(target)])]
                      for _ in range(dimensions[rec["vertices"].index(source)])]
            for i, j, coefficient in entries:
                matrix[i][j] = Fraction(coefficient)
            actions[name] = matrix
        twisted_actions = []
        for _, _, name in rec["arrows"]:
            if name == "w":
                other, sign = "w", 1
            else:
                letter, factor, _, other_vertex = name
                other = letter + ("2" if factor == "1" else "1") + "_" + other_vertex
                sign = -1 if factor == "2" and letter in "xt" else 1
            twisted_actions.append((name, [[scalar(sign * c) for c in line] for line in actions[other]]))
        twisted_dimensions = [dimensions[0], dimensions[2], dimensions[1], dimensions[3]]
        module = wrapper.right_module_over_path_algebra_with_dimensions(twisted_dimensions, twisted_actions)
        socle = module.socle().dimension_vector
        assert socle[vertex] == 1
        inclusion = module.injective_envelope()
        assert inclusion.is_injective
        assert inclusion.range.socle().dimension_vector == socle
        cosyzygy = inclusion.cokernel()
        socle_to_top = cosyzygy.socle_inclusion().compose(cosyzygy.top_projection())
        assert socle_to_top.is_zero
        ranks = socle_to_top.image_module().dimension_vector
        assert ranks == [0, 0, 0, 0]
        checks.append({
            "vertex": vertex, "twisted_dimension_vector": twisted_dimensions,
            "socle": socle, "injective_dimension_vector": inclusion.range.dimension_vector,
            "injective_arrow_actions": sparse(inclusion.range.arrow_matrices),
            "essential_inclusion": sparse(inclusion.vertex_matrices),
            "cosyzygy_dimension_vector": cosyzygy.dimension_vector,
            "cosyzygy_arrow_actions": sparse(cosyzygy.arrow_matrices),
            "cosyzygy_socle": cosyzygy.socle().dimension_vector,
            "cosyzygy_top": cosyzygy.top().dimension_vector,
            "socle_to_top_ranks": ranks,
        })
        print(f"row {vertex}: cosyzygy {cosyzygy.dimension_vector}, simple summands {ranks}", flush=True)
    output = {
        "date": datetime.now().astimezone().isoformat(), "agent": "/root",
        "field": "Q", "engine": "Python QPA", "qpa_version": version("qpa-rust"),
        "python_version": platform.python_version(),
        "inputs": [{"path": str(path), "sha256": sha256(raw).hexdigest()}
                   for path, raw in [(args.core, core_bytes), (args.rows, rows_bytes)]],
        "scope": "Two mixed right rows, their essential injective embeddings and zero cosyzygy socle-to-top maps",
        "twist": "(beta tensor identity) composed with factor interchange; right action",
        "checks": checks, "verification_status": "passed",
        "elapsed_seconds": time.monotonic() - start,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(f"passed in {output['elapsed_seconds']:.2f} seconds")


if __name__ == "__main__":
    main()
