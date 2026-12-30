"""Check two proposed generators in the n=4 Auslander/triangular comparison.

This is a closed diagnostic over F_2, not a representation-dimension search.
QPA performs all module operations and relative projective resolutions.
"""

import argparse
from datetime import datetime
from importlib.metadata import version
import json
from pathlib import Path

import qpa


def holm_hu_types(n):
    types = {(i, 0, 0) for i in range(1, n + 1)}
    types |= {(0, i, 0) for i in range(1, n + 1)}
    types |= {(n, n, 0), (1, 1, 0), (n, n - 1, 0)}
    for i in range(n - 1):
        for j in range(n - 1 - i):
            types.add((i + j + 1, i + 2, 1))
            if j:
                types.add((i + 2, i + j + 1, j))
    return types


def triangular_modules(n, types):
    path = qpa.PathAlgebra(qpa.Field.prime(2), qpa.Quiver(
        ["s", "t"], [("s", "s", "u"), ("t", "t", "v"), ("s", "t", "a")]
    ))
    u, v, arrow = [path.generator(x) for x in ("u", "v", "a")]
    algebra = path.quotient([u.pow(n), v.pow(n), u * arrow - arrow * v])
    assert int(algebra.dimension()) == 3 * n
    modules = []
    for a, b, c in types:
        matrices = []
        for label, size in (("u", a), ("v", b)):
            if size:
                matrices.append((label, [
                    [int(j == i + 1) for j in range(size)] for i in range(size)
                ]))
        if a and b:
            matrices.append(("a", [
                [int(j == i + c) for j in range(b)] for i in range(a)
            ]))
        modules.append(algebra.module_from_integer_matrices([a, b], matrices))
    return algebra, modules


def image_modules(n, types):
    arrows = [(str(i), str(i + 1), f"u{i}") for i in range(1, n)]
    arrows += [(str(i + 1), str(i), f"d{i}") for i in range(1, n)]
    path = qpa.PathAlgebra(qpa.Field.prime(2), qpa.Quiver(
        [str(i) for i in range(1, n + 1)], arrows
    ))
    u = {i: path.generator(f"u{i}") for i in range(1, n)}
    d = {i: path.generator(f"d{i}") for i in range(1, n)}
    algebra = path.quotient(
        [u[1] * d[1]] + [u[i] * d[i] - d[i - 1] * u[i - 1] for i in range(2, n)]
    )
    assert int(algebra.dimension()) == sum(
        min(i, j) for i in range(1, n + 1) for j in range(1, n + 1)
    )
    modules = []
    for a, b, c in types:
        # Monomial quotient basis of Hom(U_i,U_b) / t^c Hom(U_i,U_a).
        basis = {
            i: list(range(max(b - i, 0), min(b, c + max(a - i, 0)) if a else b))
            for i in range(1, n + 1)
        }
        matrices = []
        for i in range(1, n):
            if basis[i] and basis[i + 1]:
                matrices.append((f"u{i}", [
                    [int(x == y) for y in basis[i + 1]] for x in basis[i]
                ]))
                matrices.append((f"d{i}", [
                    [int(x + 1 == y) for y in basis[i]] for x in basis[i + 1]
                ]))
        modules.append(algebra.module_from_integer_matrices(
            [len(basis[i]) for i in range(1, n + 1)], matrices
        ))
    return algebra, modules


def check_case(name, factory, types):
    algebra, candidates = factory(4, sorted(types))
    labels, modules = [], []
    for label, module in zip(sorted(types), candidates):
        if module.dimension == 0 or any(module.isomorphic_to(m) for m in modules):
            continue
        assert module.is_indecomposable
        end = module.endomorphism_algebra()
        # A one-dimensional semisimple quotient certifies absolute indecomposability.
        assert end.dimension - len(end.radical_basis_matrices) == 1
        labels.append(label)
        modules.append(module)
    projective_count = sum(m.is_projective for m in modules)
    injective_count = sum(m.is_injective for m in modules)
    expected_count = 2 if factory is triangular_modules else 4
    assert projective_count == injective_count == expected_count
    index = labels.index((0, 3, 0)) + 1
    length = 5
    result = qpa.MatrixModule.projective_resolution_of_simple_module_over_endo(
        modules, index, length
    )
    # The legacy nontermination string prints the module index, not the cutoff.
    # Do not interpret its numeral as a bound. Three non-additive relative
    # kernels certify pd > 4 for this length parameter (see source audit).
    assert not isinstance(result.projective_dimension, int)
    assert len(result.syzygies) == length - 2
    return {
        "name": name,
        "algebra_dimension": int(algebra.dimension()),
        "summand_types": labels,
        "summand_dimension_vectors": [m.dimension_vector for m in modules],
        "all_summands_absolutely_indecomposable": True,
        "indecomposable_projective_count": projective_count,
        "indecomposable_injective_count": injective_count,
        "simple_index_one_based": index,
        "simple_label": labels[index - 1],
        "resolution_length_parameter": length,
        "raw_status": result.projective_dimension,
        "projective_dimension_strict_lower_bound": length - 1,
        "relative_kernel_dimension_vectors": [m.dimension_vector for m in result.syzygies],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    report = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "engine": "QPA Rust port through Python",
        "package": "qpa-rust",
        "version": version("qpa-rust"),
        "field": "F_2",
        "n": 4,
        "conventions": "Right modules, row matrices, traversal-order paths",
        "complete": False,
        "cases": [],
    }
    n = 4
    h = holm_hu_types(n)
    extra = {(n, n, i) for i in range(1, n)}
    cases = [
        ("enlarged triangular generator", triangular_modules,
         h | extra | {(i, i, 0) for i in range(1, n + 1)}),
        ("image generator plus injectives", image_modules, h | extra),
    ]
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(report, indent=2) + "\n")
    for name, factory, types in cases:
        case = check_case(name, factory, types)
        report["cases"].append(case)
        args.out.write_text(json.dumps(report, indent=2) + "\n")
        print(json.dumps(case), flush=True)
    report["complete"] = True
    args.out.write_text(json.dumps(report, indent=2) + "\n")


if __name__ == "__main__":
    main()
