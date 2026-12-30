"""Check one six-dimensional symmetric-algebra witness over QQ.

No family classification or module/ideal search is performed.
All Hom and Ext computations use the source-faithful QPA Python binding.
The all-field symmetrizing form and exhaustion of possible intermediate
ideals are proved symbolically in the accompanying note.
"""
import argparse
import importlib.metadata
import json
from pathlib import Path

import qpa

ROOT = Path(__file__).resolve().parents[2]
CERT = ROOT / "data/ringel-brick-chain-filtrations/symmetric_regular_solid_obstruction.json"


def calculate():
    algebra = qpa.QuotientAlgebra.truncated(
        qpa.Field.rational(),
        qpa.Quiver(["1", "2"], [("1", "2", "a"), ("2", "1", "b")]), 3
    )
    assert algebra.dimension() == "6"
    a, b = algebra.generator("a"), algebra.generator("b")
    assert (a * b * a).is_zero and (b * a * b).is_zero
    assert not (a * b).is_zero and not (b * a).is_zero
    assert (a * b * a * b).is_zero
    assert (b * a * b * a).is_zero

    # Prescribed regular-module basis, grouped by ending vertex.
    basis = (("e1", "b", "ab"), ("e2", "a", "ba"))
    full = frozenset(sum(basis, ()))
    arrow_data = (
        ("a", 0, 1, ((0, 1, 0), (0, 0, 1), (0, 0, 0))),
        ("b", 1, 0, ((0, 1, 0), (0, 0, 1), (0, 0, 0))),
    )
    cuts = {
        "C1": frozenset(("ab",)),
        "C2": frozenset(("ba",)),
        "L": full - {"e2"},
        "R": full - {"e1"},
        "D": frozenset(("ab", "ba")),
        "D_plus_a": frozenset(("ab", "ba", "a")),
        "D_plus_b": frozenset(("ab", "ba", "b")),
        "radical": full - {"e1", "e2"},
    }

    def module(selected):
        rows = [[i for i, name in enumerate(vertex) if name in selected]
                for vertex in basis]
        dims = list(map(len, rows))
        matrices = [(label, [[matrix[i][j] for j in rows[target]]
                             for i in rows[source]])
                    for label, source, target, matrix in arrow_data
                    if dims[source] and dims[target]]
        return algebra.module_from_integer_matrices(dims, matrices)

    # Verify the prescribed coordinate cuts are actual submodules.
    for selected in cuts.values():
        for _, source, target, matrix in arrow_data:
            for i, x in enumerate(basis[source]):
                for j, y in enumerate(basis[target]):
                    assert x not in selected or not matrix[i][j] or y in selected

    modules = {name: module(cut) for name, cut in cuts.items()}
    quotients = {name: module(full - cut) for name, cut in cuts.items()}
    hom = {name: len(modules[name].hom_basis_to(quotients[name]) or [])
           for name in cuts}
    ideal_ext = {name: modules[name].ext1(modules[name]).dimension
                 for name in cuts}
    quotient_ext = {name: quotients[name].ext1(quotients[name]).dimension
                    for name in cuts}
    assert hom == ideal_ext == quotient_ext
    assert all(hom[name] == 0 for name in ("C1", "C2", "L", "R"))
    assert all(hom[name] > 0 for name in
               ("D", "D_plus_a", "D_plus_b", "radical"))
    assert cuts["C1"] | cuts["C2"] == cuts["D"]
    assert cuts["L"] & cuts["R"] == cuts["radical"]
    for lower in ("C1", "C2"):
        for upper in ("L", "R"):
            assert cuts[lower] <= cuts[upper]

    return {
        "scope": "One fixed symmetric algebra over QQ; eight specified ideals only",
        "backend": "QPA Python binding, source-faithful Rust port",
        "qpa_package_version": importlib.metadata.version("qpa-rust"),
        "algebra": "QQ(1 -a-> 2 -b-> 1)/(aba,bab)",
        "dimension": 6,
        "conventions": "right modules, row matrices; products in traversal order",
        "regular_basis_by_ending_vertex": [list(x) for x in basis],
        "cuts": {name: sorted(cut) for name, cut in cuts.items()},
        "hom_I_A_over_I": hom,
        "ext1_I_I": ideal_ext,
        "ext1_A_over_I_A_over_I": quotient_ext,
        "square_zero_solid_ideals": ["C1", "C2"],
        "lower_sum": "D",
        "upper_intersection": "radical",
        "all_intermediate_ideals_nonsolid":
            ["D", "D_plus_a", "D_plus_b", "radical"],
        "exhaustion_scope": "Only the interval D<=J<=radical; proved by two-sided idempotent projections in the note",
        "conclusion": "C1,C2 have no solid join; L,R have no solid meet",
        "all_field_scope": "Separate symbolic proof, not extrapolation from QQ",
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
        assert CERT.exists(), "Generate the certificate with --write."
        assert json.loads(CERT.read_text()) == result
    print(json.dumps({"certificate": str(CERT),
                      "hom_dimensions": result["hom_I_A_over_I"],
                      "both_rigidity_identities_checked": True}))


if __name__ == "__main__":
    main()
