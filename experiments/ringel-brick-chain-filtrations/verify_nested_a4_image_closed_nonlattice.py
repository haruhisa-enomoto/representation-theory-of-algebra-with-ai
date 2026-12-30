"""Verify the fixed two-summand A4 image-closed/nonlattice witness over QQ.

No enumeration of orientations, modules, or all solid cuts is performed.
The all-matrix image-closure assertion is proved symbolically in the note.
"""
import argparse
import json
from pathlib import Path

import qpa

ROOT = Path(__file__).resolve().parents[2]
CERT = ROOT / "data/ringel-brick-chain-filtrations/nested_a4_image_closed_nonlattice.json"


def calculate():
    field = qpa.Field.rational()
    quiver = qpa.Quiver(["1", "2", "3", "4"],
                       [("1", "2", "a"), ("3", "2", "b"), ("4", "3", "c")])
    algebra = qpa.PathAlgebra(field, quiver)
    edges = ((0, 1, "a"), (2, 1, "b"), (3, 2, "c"))
    modules, cache = {}, {}

    def module(mask):
        if mask not in modules:
            dims = [int(bool(mask & (1 << i))) for i in range(4)]
            modules[mask] = algebra.module_from_integer_matrices(
                dims, [(label, [[1]]) for i, j, label in edges if dims[i] and dims[j]])
        return modules[mask]

    def hom(source, target):
        if not source or not target:
            return 0
        if (source, target) not in cache:
            cache[source, target] = len(
                module(source).hom_basis_to(module(target)) or [])
        return cache[source, target]

    support = (15, 6)  # X=[1,4], Y=[2,3]
    cuts = {"U": (7, 0), "V": (15, 2), "L": (3, 2), "R": (7, 6), "W": (7, 2)}

    def le(u, v):
        return all(x & y == x for x, y in zip(u, v))

    def hom_to_quotient(u, v):
        return sum(hom(x, s ^ y) for x in u for s, y in zip(support, v))

    for cut in cuts.values():
        for full, sub in zip(support, cut):
            assert sub & full == sub
            assert all(not (sub & (1 << i)) or not (full & (1 << j))
                       or sub & (1 << j) for i, j, _ in edges)
    solid_homs = {name: hom_to_quotient(cut, cut) for name, cut in cuts.items()}
    assert solid_homs == {"U": 0, "V": 0, "L": 0, "R": 0, "W": 1}
    assert le(cuts["U"], cuts["V"])
    assert hom_to_quotient(cuts["U"], cuts["V"]) == 1
    assert tuple(x | y for x, y in zip(cuts["L"], cuts["U"])) == cuts["W"]
    assert tuple(x & y for x, y in zip(cuts["R"], cuts["V"])) == cuts["W"]
    for lower in ("L", "U"):
        for upper in ("R", "V"):
            assert le(cuts[lower], cuts[upper])
    hom_table = [[hom(x, y) for y in support] for x in support]
    assert hom_table == [[1, 0], [1, 1]]
    return {
        "scope": "Fixed right module X direct-sum Y over QQ, Q=1->2<-3<-4",
        "backend": "QPA Python binding / source-faithful qpa-rust 0.1.0",
        "vertex_bit_order": [1, 2, 3, 4],
        "support_masks": list(support),
        "cuts": {name: list(cut) for name, cut in cuts.items()},
        "hom_to_own_quotient_dimensions": solid_homs,
        "hom_U_to_M_over_V": 1,
        "summand_hom_table": hom_table,
        "lower_sum_equals_upper_intersection": list(cuts["W"]),
        "conclusion": "U,V are nested solid but incompatible; L,U have no solid join; R,V have no solid meet.",
        "image_closure_scope": "All-field all-matrix symbolic proof in the linked note, not a finite matrix enumeration.",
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
        assert CERT.exists(), "Regenerate the local certificate with --write."
        assert json.loads(CERT.read_text()) == result
    print(json.dumps({"certificate": str(CERT),
                      "four_solid_cuts_verified": True,
                      "nested_hom_dimension": 1,
                      "forced_nonsolid_bound_verified": True}))


if __name__ == "__main__":
    main()
