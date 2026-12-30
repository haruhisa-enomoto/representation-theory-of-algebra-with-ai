"""Verify one alternating-A4 solid-lattice/image-closure counterexample.

Run with --write to regenerate the local certificate; otherwise verify it.
All module Hom/image operations use the documented QPA Python binding.
Bit i-1 records vertex i in a thin support. No orientation census is run.
"""
import argparse
import itertools
import json
from pathlib import Path

import qpa

ROOT = Path(__file__).resolve().parents[2]
CERT = ROOT / "data/ringel-brick-chain-filtrations/alternating_a4_image_closure_boundary.json"
SUPPORT = (3, 14, 7, 12, 6)  # L=[1,2], B=[2,4], A=[1,3], R=[3,4], C=[2,3]
EDGES = ((0, 1, "a"), (2, 1, "b"), (2, 3, "c"))


def calculate():
    field = qpa.Field.rational()
    quiver = qpa.Quiver(["1", "2", "3", "4"],
                       [("1", "2", "a"), ("3", "2", "b"), ("3", "4", "c")])
    algebra = qpa.PathAlgebra(field, quiver)
    modules, hom_cache = {}, {}

    def module(mask):
        if mask not in modules:
            dims = [int(bool(mask & (1 << i))) for i in range(4)]
            arrows = [(label, [[1]]) for i, j, label in EDGES if dims[i] and dims[j]]
            modules[mask] = algebra.module_from_integer_matrices(dims, arrows)
        return modules[mask]

    def hom(source, target):
        if not source or not target:
            return 0
        if (source, target) not in hom_cache:
            # Unlike the generic Hom wrapper, this documented API supports
            # the empty-nullspace case and returns None for a zero Hom space.
            hom_cache[source, target] = len(
                module(source).hom_basis_to(module(target)) or [])
        return hom_cache[source, target]

    def submasks(mask):
        return [s for s in range(16) if s & mask == s and all(
            not (s & (1 << i)) or not (mask & (1 << j)) or s & (1 << j)
            for i, j, _ in EDGES)]

    def le(u, v):
        return all(x & y == x for x, y in zip(u, v))

    candidates = list(itertools.product(*(submasks(s) for s in SUPPORT)))
    cuts = [u for u in candidates if all(
        hom(x, s ^ y) == 0 for x in u for s, y in zip(SUPPORT, u))]
    assert len(candidates) == 675 and len(cuts) == 28
    joins, meets = [], []
    compatible_pairs = 0
    for u in cuts:
        jr, mr = [], []
        for v in cuts:
            uppers = [i for i, w in enumerate(cuts) if le(u, w) and le(v, w)]
            lowers = [i for i, w in enumerate(cuts) if le(w, u) and le(w, v)]
            least = [i for i in uppers if all(le(cuts[i], cuts[j]) for j in uppers)]
            greatest = [i for i in lowers if all(le(cuts[j], cuts[i]) for j in lowers)]
            assert len(least) == len(greatest) == 1
            jr.append(least[0])
            mr.append(greatest[0])
            if le(u, v):
                assert all(hom(x, s ^ y) == 0 for x in u for s, y in zip(SUPPORT, v))
                compatible_pairs += 1
        joins.append(jr)
        meets.append(mr)

    domain = algebra.module_from_integer_matrices(
        [1, 2, 1, 1], [("a", [[1, 0]]), ("b", [[0, 1]]), ("c", [[1]])])
    target = algebra.module_from_integer_matrices(
        [1, 1, 2, 1], [("a", [[1]]), ("b", [[1], [0]]), ("c", [[0], [1]])])
    matrices = [[[1]], [[1], [1]], [[1, 1]], [[1]]]
    scalar_matrices = [[[field.element(x) for x in row] for row in mat] for mat in matrices]
    image = domain.homomorphism_to(target, scalar_matrices).image_module()
    assert image.dimension_vector == [1, 1, 1, 1]
    assert len(image.hom_basis_to(image) or []) == 1
    assert 15 not in SUPPORT
    hom_table = [[hom(x, y) for y in SUPPORT] for x in SUPPORT]
    # Nonzero maps between these indecomposables have image on the overlap.
    assert all(not hom(x, y) or x & y in SUPPORT for x in SUPPORT for y in SUPPORT)
    return {
        "scope": "One right Q-module over QQ; Q=1->2<-3->4",
        "backend": "QPA Python binding, source-faithful qpa-rust 0.1.0",
        "support_masks": list(SUPPORT),
        "coordinate_cut_candidates": len(candidates),
        "solid_cuts": [list(u) for u in cuts],
        "hom_table": hom_table,
        "join_indices": joins,
        "meet_indices": meets,
        "nested_compatible_pairs": compatible_pairs,
        "image_witness_vertex_matrices": matrices,
        "image_dimension": image.dimension_vector,
        "image_end_dimension": 1,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    result = calculate()
    if args.write:
        CERT.parent.mkdir(parents=True, exist_ok=True)
        CERT.write_text(json.dumps(result, indent=2) + "\n")
    else:
        assert CERT.exists(), "Regenerate the local certificate with --write first."
        assert json.loads(CERT.read_text()) == result, "Certificate differs from exact verification."
    print(json.dumps({
        "certificate": str(CERT),
        "solid_cuts": len(result["solid_cuts"]),
        "nested_compatible_pairs": result["nested_compatible_pairs"],
        "lattice": True,
        "image_closed": False,
    }))


if __name__ == "__main__":
    main()
