"""Construct the ordinary 200-dimensional trivial extension by undoing its graded twist.

The source is the recorded twisted tensor-first presentation. Its dual-ideal
grading has deg(w)=1, with all seed arrows in degree zero. Undoing the twist
changes the sign of each x or t after an odd number of w's in a word.
QPA constructs the new quotient and checks its dimension, Cartan matrix and
dual grading. The accompanying mathematical note identifies it with B semidirect DB.
"""

import argparse
from collections import Counter
from datetime import datetime
from hashlib import sha256
from importlib.metadata import version
import json
from pathlib import Path
import platform
import re

import qpa


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path,
                        default=Path("data/auslander-reiten-counterexample/tensor-first-core.json"))
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    source_bytes = args.source.read_bytes()
    source = json.loads(source_bytes)
    field = qpa.Field.rational()
    paths = qpa.PathAlgebra(field, qpa.Quiver(source["vertices"],
                                           [tuple(a) for a in source["arrows"]]))
    relations = []
    for expression in source["relations"]:
        terms = re.findall(r"\((-?\d+)\)\*([A-Za-z0-9_*^]+)", expression)
        assert "+".join(f"({c})*{w}" for c, w in terms) == expression
        relation = paths.zero()
        for coefficient, word in terms:
            coefficient = int(coefficient)
            degree = 0
            term = None
            for factor in word.split("*"):
                name, _, exponent = factor.partition("^")
                for _ in range(int(exponent or "1")):
                    if degree % 2 and name.startswith(("x", "t")):
                        coefficient = -coefficient
                    degree += name == "w"
                    term = paths.generator(name) if term is None else term * paths.generator(name)
            relation += term.scale_left(field.element(coefficient))
        relations.append(relation)
    core = paths.quotient(relations)
    assert core.dimension() == "200"
    cartan = [p.dimension_vector for p in core.indecomposable_projectives()]
    assert cartan == [[32, 16, 16, 8], [16, 16, 8, 8],
                      [16, 8, 16, 8], [8, 8, 8, 8]]
    basis = core.canonical_basis()
    counts = Counter()
    for element in basis:
        terms = element.representative.terms
        assert len(terms) == 1
        counts[sum(g.name == "w" for g in terms[0][0].walk_or_vertex())] += 1
    assert counts == {0: 100, 1: 100}
    output = {
        "date": datetime.now().astimezone().isoformat(), "agent": "/root",
        "field": "Q", "q": 2, "engine": "Python QPA",
        "qpa_version": version("qpa-rust"), "python_version": platform.python_version(),
        "source_sha256": sha256(source_bytes).hexdigest(),
        "construction": "ordinary symmetric trivial extension of C tensor C",
        "vertices": source["vertices"], "arrows": source["arrows"],
        "relations": [str(r) for r in relations], "dimension": 200,
        "cartan": cartan, "dual_degree_counts": dict(counts),
        "loewy_length": core.loewy_length,
        "scope": "quotient dimension, Cartan matrix and dual grading; identification by graded-twist proof",
        "verification_status": "passed",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output))


if __name__ == "__main__":
    main()
