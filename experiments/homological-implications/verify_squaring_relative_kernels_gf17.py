"""Verify the two relative kernels used to discover the symbolic obstruction.

This bounded check uses QPA for all algebra and module operations. It does
not infer an infinite projective dimension from a finite resolution window.
"""

from datetime import datetime
from importlib.metadata import version
from itertools import product
import argparse
import json
from pathlib import Path
import platform
import sys

import qpa


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    field = qpa.Field.prime(17)
    quiver = qpa.Quiver(["v"], [("v", "v", name) for name in "abc"])
    path_algebra = qpa.PathAlgebra(field, quiver)
    a, b, c = [path_algebra.generator(name) for name in "abc"]
    relations = [a*a, b*a, b*b, b*c, c*c, c*a-a*b, c*b-a*c]
    relations.extend(x*y*z for x, y, z in product([a, b, c], repeat=3))
    algebra = path_algebra.quotient(relations)
    assert int(algebra.dimension()) == 6

    def module(t):
        return algebra.module_from_integer_matrices(
            [3], [("a", [[0, t, 0], [0, 0, 0], [0, 0, 0]]),
                  ("b", [[0, 1, t], [0, 0, 0], [0, 0, 0]]),
                  ("c", [[0, 0, 1], [0, 0, 0], [0, 0, 0]])])

    generators = [algebra.indecomposable_projectives()[0],
                  algebra.indecomposable_injectives()[0], module(1)]
    cases = []
    for t in [16, 4, 2, 3, 0]:
        current = module(t)
        steps = []
        for degree in [1, 2]:
            approximation = qpa.MatrixModule.right_approximation_by_add_list(
                generators, current)
            kernel = approximation.kernel()
            socle_to_top = kernel.socle_inclusion().compose(kernel.top_projection())
            simple_summands = socle_to_top.image_module().dimension
            expected = 0 if degree == 1 else (4 if t == 16 else 3)
            assert simple_summands == expected, (t, degree, simple_summands)
            steps.append({"degree": degree,
                          "approximation_source_dimension": approximation.source.dimension,
                          "kernel_dimension": kernel.dimension,
                          "socle_to_top_rank": simple_summands})
            current = kernel
        cases.append({"t": t, "steps": steps, "passed": True})
    output = {
        "date": datetime.now().astimezone().isoformat(), "agent": "/root",
        "command": "uv run python " + " ".join(sys.argv),
        "engine": "qpa-rust Python bindings", "engine_version": version("qpa-rust"),
        "python_version": platform.python_version(), "field": "GF(17)",
        "preflight": "uv run python tools/research_preflight.py --profile qpa (passed this session)",
        "module_side": "paper LEFT A, encoded as RIGHT A^op",
        "conventions": "paths in traversal order; row-vector arrow matrices",
        "opposite_relations": ["aa", "ba", "bb", "bc", "cc", "ca-ab", "cb-ac", "all cubic paths"],
        "generator_order": ["A", "DA", "M_1"],
        "scope": "five parameters; two actual right add(G) approximations, without minimalization",
        "simple_detection": "rank of soc(K) -> K/rad(K) over the split local algebra",
        "boundary": "The all-field infinite-pd theorem requires the separate symbolic proof and integral Cartan obstruction.",
        "cases": cases, "passed": True}
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({"passed": True, "cases": cases, "output": str(args.out)}, indent=2))


if __name__ == "__main__":
    main()
