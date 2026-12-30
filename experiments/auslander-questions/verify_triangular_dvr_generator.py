"""Check the proposed triangular-ring generator over F_2 at small exponents.

The all-prime, all-exponent result is analytic. This checks only the
specified equal-characteristic examples with the source-faithful QPA port.
"""

import argparse
from datetime import datetime
from importlib.metadata import version
import json
from pathlib import Path

import qpa


def summand_types(n):
    types = {(i, 0, 0) for i in range(1, n + 1)}
    types |= {(0, i, 0) for i in range(1, n + 1)}
    types |= {(n, n, 0), (1, 1, 0), (n, n - 1, 0)}
    for i in range(n - 1):
        for j in range(n - 1 - i):
            types.add((i + j + 1, i + 2, 1))
            if j:
                types.add((i + 2, i + j + 1, j))
    return sorted(types)


def check(n):
    field = qpa.Field.prime(2)
    quiver = qpa.Quiver(
        ["s", "t"], [("s", "s", "u"), ("t", "t", "v"), ("s", "t", "a")]
    )
    path = qpa.PathAlgebra(field, quiver)
    u, v, arrow = [path.generator(name) for name in ("u", "v", "a")]
    algebra = path.quotient([u.pow(n), v.pow(n), u * arrow - arrow * v])
    assert algebra.dimension() == str(3 * n)
    types = summand_types(n)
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
    print(f"n={n}: computing End of {len(modules)} summands", flush=True)
    details = {}
    if n <= 3:
        end = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(modules)
        assert not end.relations_may_be_incomplete
        end_algebra = end.quotient_algebra or end.path_algebra
        dimension = int(end_algebra.dimension())
        global_dimension = int(end_algebra.global_dimension_bounded(3))
        details["method"] = "complete endomorphism presentation and global dimension"
        details["endomorphism_relations_complete"] = True
    else:
        # QPA computes these resolutions in the original module category;
        # constructing a bound-quiver presentation of End is unnecessary.
        dimensions = []
        syzygies = []
        for index in range(1, len(modules) + 1):
            resolution = qpa.MatrixModule.projective_resolution_of_simple_module_over_endo(
                modules, index, 4
            )
            pd = resolution.projective_dimension
            assert isinstance(pd, int) and pd <= 3, (n, index, pd)
            dimensions.append(pd)
            syzygies.append([module.dimension_vector for module in resolution.syzygies])
        dimension = sum(len(source.hom_basis_to(target))
                        for source in modules for target in modules)
        global_dimension = max(dimensions)
        details.update({
            "method": "QPA simple resolutions through radical approximations",
            "simple_projective_dimensions": dimensions,
            "remaining_syzygy_dimension_vectors": syzygies,
        })
    assert global_dimension == 3, (n, global_dimension)
    result = {
        "n": n,
        "field": "F_2",
        "algebra_dimension": 3 * n,
        "summand_types": types,
        "endomorphism_dimension": dimension,
        "endomorphism_global_dimension": global_dimension,
        **details,
    }
    print(json.dumps(result), flush=True)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--n", nargs="+", type=int, default=[2, 3, 4])
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    if any(n < 2 for n in args.n):
        parser.error("each exponent must be at least two")
    report = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "engine": "QPA Rust port through Python",
        "package": "qpa-rust",
        "version": version("qpa-rust"),
        "conventions": "Right matrix modules; row actions; paths in traversal order",
        "requested_exponents": args.n,
        "complete": False,
        "cases": [],
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    for n in args.n:
        report["cases"].append(check(n))
        args.out.write_text(json.dumps(report, indent=2) + "\n")
    report["complete"] = True
    args.out.write_text(json.dumps(report, indent=2) + "\n")


if __name__ == "__main__":
    main()
