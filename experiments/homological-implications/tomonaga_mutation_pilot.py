"""Bounded F_2 mutation diagnostic for Tomonaga's d-silting conjecture.

See results/homological-implications/tomonaga-mutations-depth-two.md.
States are counted by ordered mutation path, with multiplicity.
All algebra and module operations use the Rust QPA Python binding.
"""

import argparse
import json
import time

import qpa
from lib.two_term_complexes_qpa import projective_left_mutation_map


def report(algebra, label):
    simples = algebra.simple_modules()
    projectives = algebra.indecomposable_projectives()
    table = [
        [s.first_syzygy().ext1(p).dimension for p in projectives]
        for s in simples
    ]
    pd = [s.projective_dimension(3) for s in simples]
    assert all(x is not None and x <= 2 for x in pd), pd
    records = []
    for i, s in enumerate(simples):
        f = projective_left_mutation_map(algebra, i)
        records.append({
            "vertex": i,
            "pd_simple": pd[i],
            "ext2_to_projectives": table[i],
            "ext2_self": s.first_syzygy().ext1(s).dimension,
            "is_2_silting_mutation": not any(x for j, x in enumerate(table[i]) if j != i),
            "kernel_dimension": f.kernel().dimension,
            "cokernel_dimension": f.cokernel().dimension,
        })
    row = {"label": label, "dimension": algebra.dimension(), "arrows": algebra.quiver.arrows,
           "projective_dimensions": [p.dimension for p in projectives], "vertices": records}
    print(json.dumps(row), flush=True)
    return row


def build():
    field = qpa.Field.prime(2)
    first = qpa.PathAlgebra(field, qpa.Quiver(["a", "b"], [("a", "b", f"x{i}") for i in range(2)]))
    second = qpa.PathAlgebra(field, qpa.Quiver(["c", "d"], [("c", "d", f"y{i}") for i in range(3)]))
    return qpa.QuiverAlgebra.from_path_algebra(first).tensor_product(qpa.QuiverAlgebra.from_path_algebra(second)).quotient


def mutate(algebra, vertex):
    simples = algebra.simple_modules()
    assert simples[vertex].projective_dimension(3) < 2
    f = projective_left_mutation_map(algebra, vertex)
    assert f.kernel().is_zero
    summands = algebra.indecomposable_projectives()
    summands[vertex] = f.cokernel()
    started = time.monotonic()
    end = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(summands)
    assert not end.relations_may_be_incomplete
    result = end.quotient_algebra if end.is_quotient else end.path_algebra
    print(json.dumps({"operation": "mutate", "vertex": vertex, "seconds": time.monotonic()-started}), flush=True)
    # The QPA row-composition endomorphism algebra is the opposite of the
    # ordinary endomorphism algebra. Restore ordinary composition.
    return result.opposite()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--depth", type=int, default=1)
    args = parser.parse_args()
    queue = [(build(), [])]
    visited = 0
    while queue:
        algebra, path = queue.pop(0)
        row = report(algebra, path)
        visited += 1
        candidates = [v for v in row["vertices"] if v["is_2_silting_mutation"] and v["pd_simple"] == 2]
        if candidates:
            print(json.dumps({"candidate_path": path, "vertices": candidates}), flush=True)
        if len(path) < args.depth:
            for v in row["vertices"]:
                if v["pd_simple"] < 2 and v["kernel_dimension"] == 0:
                    queue.append((mutate(algebra, v["vertex"]), path+[v["vertex"]]))
    print(json.dumps({"completed_depth": args.depth, "states_with_multiplicity": visited}), flush=True)
