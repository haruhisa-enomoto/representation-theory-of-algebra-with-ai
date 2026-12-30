"""Verify the fixed A5 boundary witness; no discovery or enumeration.

Run with --write to regenerate the local certificate, or without it to
check that certificate against fresh exact QPA calculations over GF(5).
"""

import argparse
import importlib.metadata
import json
from pathlib import Path
import platform

import qpa


DEFAULT = Path("data/brick-semibrick-bicompact/boundary-double-centralizer.json")
ARROWS = [("1", "0", "a"), ("1", "2", "b"),
          ("3", "2", "c"), ("3", "4", "d")]
DIMENSIONS = [[1, 1, 0, 0, 0], [0, 1, 1, 0, 0],
              [0, 0, 1, 1, 0], [0, 0, 0, 1, 1], [1, 1, 1, 1, 1]]
EXPECTED_HOM = [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0],
                [0, 0, 1, 0, 0], [0, 0, 0, 1, 0], [1, 0, 0, 1, 1]]


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def compute():
    field = qpa.Field.prime(5)
    algebra = qpa.PathAlgebra(field, qpa.Quiver(list("01234"), ARROWS))
    modules = [algebra.module_from_integer_matrices(
        dims, [(name, [[1]]) for s, t, name in ARROWS
               if dims[int(s)] and dims[int(t)]]) for dims in DIMENSIONS]
    lower, upper = modules[:4], modules[4]
    total = qpa.MatrixModule.direct_sum(modules)
    hom = [[x.hom_dimension_to(y) for y in modules] for x in modules]
    require(hom == EXPECTED_HOM, "Boundary Hom matrix differs")
    self_ext = [x.ext1_dimension(x) for x in modules]
    cross_ext = [x.ext1_dimension(upper) for x in lower]
    require(self_ext == [0] * 5, "A label is not rigid")
    require(cross_ext == [0] * 4, "Cross Ext is nonzero")
    require(not upper.annihilator(), "U is not faithful")
    require(not total.annihilator(), "Boundary sum is not faithful")
    projectives = algebra.indecomposable_projectives()
    injectives = algebra.indecomposable_injectives()
    projective_tests = [[x.hom_dimension_to(p) for x in lower] for p in projectives]
    injective_tests = [i.hom_dimension_to(upper) for i in injectives]
    require(all(row == [0] * 4 for row in projective_tests), "A is not in F")
    require(injective_tests == [0] * 5, "DA is not in T")
    algebra_dimension = sum(p.dimension for p in projectives)
    require(algebra_dimension == 9, "Wrong algebra dimension")
    end_dimension = total.hom_dimension_to(total)
    require(end_dimension == 7, "Wrong boundary endomorphism dimension")

    # End_A(G), with path products in traversal order, acts on G on the
    # right. Its only nonidentity basis maps are these two projections.
    end_algebra = qpa.PathAlgebra(field, qpa.Quiver(
        ["D0", "D1", "D2", "D3", "U"],
        [("U", "D0", "qL"), ("U", "D3", "qR")]))
    projections = [
        ("qL", [[1, 0], [0, 1], [0, 0], [0, 0], [0, 0]]),
        ("qR", [[0, 0], [0, 0], [0, 0], [1, 0], [0, 1]]),
    ]
    # Check the displayed projections really are A-module maps.
    for target_index, positions in [(0, {0, 1}), (3, {3, 4})]:
        target = modules[target_index]
        for source, dest, _ in ARROWS:
            s, t = int(source), int(dest)
            left = int(s in positions) * int(DIMENSIONS[target_index][s]
                                             and DIMENSIONS[target_index][t])
            right = int(t in positions)
            require(left == right, "A projection does not commute with an arrow")
        require(upper.hom_dimension_to(target) == 1, "Projection does not span Hom")
    natural = end_algebra.module_from_integer_matrices([2, 2, 2, 2, 5], projections)
    double_dimension = natural.hom_dimension_to(natural)
    require(double_dimension == 21, "Wrong double-centralizer dimension")

    # The basic double centralizer has arrows L -> C <- R and isolated
    # vertices E,F. The proof note gives the actual restriction functor.
    basic_vertices = ["L", "C", "R", "E", "F"]
    basic_arrows = [("L", "C", "l"), ("R", "C", "r")]
    basic = qpa.PathAlgebra(field, qpa.Quiver(basic_vertices, basic_arrows))
    basic_simples = basic.simple_modules()
    simple_at_2 = algebra.simple_modules()[2]
    hom_before = basic_simples[1].hom_dimension_to(basic_simples[3])
    hom_after = simple_at_2.hom_dimension_to(lower[1])
    require((hom_before, hom_after) == (0, 1), "Nonfull restriction witness differs")

    # X=[0,3] is an extension of D0 by D2, but no sum of the D_i
    # surjects onto X. All maps from the lower labels land in D2.
    interval = algebra.module_from_integer_matrices(
        [1, 1, 1, 1, 0], [(name, [[1]]) for name in ("a", "b", "c")])
    lower_to_interval = [d.hom_dimension_to(interval) for d in lower]
    require(lower_to_interval == [0, 0, 1, 0], "Unexpected lower-label trace")
    inclusion = lower[2].hom_basis_to(interval)[0]
    require(inclusion.kernel().is_zero, "D2 does not embed in X")
    quotient = inclusion.cokernel()
    require(quotient.dimension_vector == DIMENSIONS[0], "Quotient has wrong dimension")
    require(any(f.is_isomorphism for f in quotient.hom_basis_to(lower[0])),
            "Quotient is not D0")
    require(interval.hom_dimension_to(interval) == 1, "X is not a brick")
    require(lower[0].ext1_dimension(lower[2]) == 1, "Extension dimension differs")
    return {
        "field": "GF(5)", "module_side": "right; row action; traversal path products",
        "vertices": list("01234"), "arrows": ARROWS, "relations": [],
        "label_order": ["D0", "D1", "D2", "D3", "U"],
        "dimension_vectors": DIMENSIONS, "nonzero_arrow_maps": "identity 1 by 1",
        "hom_matrix": hom, "self_ext1": self_ext, "lower_to_upper_ext1": cross_ext,
        "upper_faithful": True, "boundary_sum_faithful": True,
        "projectives_in_F_hom_tests": projective_tests,
        "injectives_in_T_hom_tests": injective_tests,
        "algebra_dimension": algebra_dimension, "endomorphism_dimension": end_dimension,
        "endomorphism_action": projections, "double_centralizer_dimension": double_dimension,
        "restriction_obstructions": {
            "basic_vertices": basic_vertices, "basic_arrows": basic_arrows,
            "simple_restrictions": ["D0", "S2", "D3", "D1", "D2"],
            "hom_SC_SE_before_restriction": hom_before,
            "hom_S2_D1_after_restriction": hom_after,
            "extension_middle_dimension_vector": interval.dimension_vector,
            "lower_to_extension_middle_hom": lower_to_interval,
            "trace_dimension_vector": inclusion.image_module().dimension_vector,
            "trace_cokernel_dimension_vector": quotient.dimension_vector,
            "ext1_D0_D2": 1, "extension_middle_end_dimension": 1,
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--certificate", type=Path, default=DEFAULT)
    args = parser.parse_args()
    result = json.loads(json.dumps(compute()))
    if args.write:
        args.certificate.parent.mkdir(parents=True, exist_ok=True)
        args.certificate.write_text(json.dumps({
            "backend": "qpa-rust", "backend_version": importlib.metadata.version("qpa-rust"),
            "python_version": platform.python_version(), "witness": result,
        }, indent=2) + "\n")
    else:
        recorded = json.loads(args.certificate.read_text())
        require(recorded["witness"] == result, "Certificate differs from exact recomputation")
    print(json.dumps({"verified": True, "field": "GF(5)",
                      "algebra_dimension": 9, "endomorphism_dimension": 7,
                      "double_centralizer_dimension": 21,
                      "certificate": str(args.certificate)}))


if __name__ == "__main__":
    main()
