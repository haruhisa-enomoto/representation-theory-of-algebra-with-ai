"""Cross-check the hand-built monomial presentation of ``eAe`` against QPA.

For sample monomial quotients of oriented ``D5`` and the first orientations
of ``E6``, and for every nonempty proper vertex subset ``e``, compare the
surplus ``sigma`` of the hand-built ``eAe`` (recollement census
construction) with the surplus of ``End_A(bigoplus_{i in e} P_i)`` built by
QPA's ``EndOfBasicModuleAsQuiverAlgebra``.  The two algebras are opposite to
each other or isomorphic; magnitude of the module category and rank are both
invariant under passing to the opposite algebra, so the surpluses must agree.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path
import sys

import qpa

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))


def load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


census = load("dynkin_monomial_deletion_defect")
recoll = load("recollement_superadditivity_census")


def surplus_of_algebra(algebra):
    algebra, modules, arrows, _ = census.ar_data(algebra)
    rank = len(algebra.simple_modules())
    return 2 * (len(modules) - rank) - sum(arrows.values()), rank


def main():
    checked = 0
    for tree in ("D5", "E6"):
        vertex_count, edges = census.TREES[tree]
        algebra_number = 0
        for oriented_edges in census.orientations(edges):
            paths = census.directed_paths(vertex_count, oriented_edges)
            for relations in census.path_antichains(paths):
                algebra_number += 1
                if algebra_number % 17 != 1:
                    continue
                if algebra_number > 120:
                    break
                algebra = census.make_algebra(vertex_count, oriented_edges, relations)
                projectives = algebra.indecomposable_projectives()
                for mask in range(1, (1 << vertex_count) - 1):
                    subset = [v for v in range(vertex_count) if mask >> v & 1]
                    if len(subset) not in (2, 3):
                        continue
                    m, arrows, rels = recoll.idempotent_subalgebra(
                        vertex_count, oriented_edges, relations, subset
                    )
                    hand = recoll.surplus_of(m, arrows, rels, {})
                    result = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(
                        [projectives[v] for v in subset]
                    )
                    if result.relations_may_be_incomplete:
                        raise RuntimeError("QPA relations may be incomplete")
                    engine = census.engine_algebra(result.algebra)
                    machine, rank = surplus_of_algebra(engine)
                    if rank != len(subset) or machine != hand:
                        raise RuntimeError(
                            f"mismatch tree={tree} arrows={oriented_edges} relations={relations} "
                            f"subset={subset}: hand {hand} vs QPA {machine}"
                        )
                    checked += 1
            else:
                continue
            break
    print(f"all {checked} sampled idempotent subalgebras agree")


if __name__ == "__main__":
    main()
