"""Test every universal extension of the canonical pair in a rank-two MT host."""

from __future__ import annotations

import argparse
import itertools
import json
import sys
from collections import Counter
from pathlib import Path

import qpa


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.boundedness_qpa import (  # noqa: E402
    isomorphism_type_index,
    mutually_orthogonal,
    orthogonal_using_closure,
    self_orthogonal_closure,
)


TYPE_BOUND = 512
DIMENSION_BOUND = 65536
GAUSSIAN_COUNTS = {1: 63, 2: 651, 3: 1395, 4: 651, 5: 63, 6: 1}


def direct_sum_map(maps):
    target = qpa.MatrixModule.direct_sum([mapping.range for mapping in maps])
    if target is None:
        raise RuntimeError("empty direct sum")
    inclusions = target.direct_sum_inclusions()
    terms = [mapping.compose(inclusion) for mapping, inclusion in zip(maps, inclusions)]
    result = terms[0]
    for term in terms[1:]:
        result = result.add(term)
    return result


def residue(module):
    endomorphisms = module.endomorphism_algebra()
    dimension = endomorphisms.dimension
    radical = len(endomorphisms.radical_basis_matrices)
    return [dimension, radical, dimension - radical]


def profile(source, target, depth=6):
    result = []
    current = source
    for _ in range(depth):
        result.append(current.ext1(target).dimension)
        current = current.first_syzygy()
        if current.is_zero:
            result.extend([0] * (depth - len(result)))
            break
    return result


def build_pair():
    field = qpa.Field.prime(2)
    parent = qpa.PathAlgebra(
        field, qpa.Quiver(["v"], [("v", "v", "x"), ("v", "v", "y")])
    )
    x, y = parent.generator("x"), parent.generator("y")
    base = parent.quotient([x * x, x * y, y * x, y * y])
    projective = base.indecomposable_projectives()[0]
    injective = base.indecomposable_injectives()[0]
    converted = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(
        [projective, injective], 12
    )
    if converted.relations_may_be_incomplete:
        raise RuntimeError("incomplete host presentation")
    host = converted.algebra.quotient_algebra
    simple1, simple2 = host.simple_modules()
    X = simple1.d_tr()
    Y = simple2.tr_d()
    if X is None or Y is None:
        raise RuntimeError("missing Auslander--Reiten translates")
    return host, X, Y


def rref_bases(ambient_dimension: int, subspace_dimension: int):
    """Yield the unique binary RREF basis of every subspace of fixed dimension."""

    for pivots in itertools.combinations(range(ambient_dimension), subspace_dimension):
        nonpivots = [column for column in range(ambient_dimension) if column not in pivots]
        free_positions = [
            (row, column)
            for row, pivot in enumerate(pivots)
            for column in nonpivots
            if column > pivot
        ]
        for assignment in range(1 << len(free_positions)):
            basis = [1 << pivot for pivot in pivots]
            for bit, (row, column) in enumerate(free_positions):
                if assignment & (1 << bit):
                    basis[row] |= 1 << column
            yield basis


def linear_combination(maps, mask):
    selected = [mapping for index, mapping in enumerate(maps) if mask & (1 << index)]
    result = selected[0]
    for mapping in selected[1:]:
        result = result.add(mapping)
    return result


def longest_sequence(edges):
    best = ()
    seen = set()

    def extend(sequence, remaining):
        nonlocal best
        key = frozenset(sequence)
        if key in seen:
            return
        seen.add(key)
        if len(sequence) > len(best):
            best = tuple(sequence)
        for vertex in tuple(remaining):
            if all(vertex in edges[old] for old in sequence):
                extend([*sequence, vertex], [item for item in remaining if item != vertex])

    extend([], list(range(len(edges))))
    return best


def analyze(ext, X, Y, subspace_dimension: int):
    bases = list(rref_bases(ext.dimension, subspace_dimension))
    if len(bases) != GAUSSIAN_COUNTS[subspace_dimension]:
        raise RuntimeError(f"unexpected subspace count {len(bases)}")
    expected_dimension = [
        x + subspace_dimension * y for x, y in zip(X.dimension_vector, Y.dimension_vector)
    ]
    middle_types = []
    summand_occurrences = 0
    decomposable_middles = 0
    for basis_masks in bases:
        cocycles = [linear_combination(ext.basis, mask) for mask in basis_masks]
        universal_cocycle = direct_sum_map(cocycles)
        pushout = ext.syzygy_inclusion.push_out_with(universal_cocycle)
        if pushout is None:
            raise RuntimeError(f"pushout failed for basis {basis_masks}")
        middle = pushout[0].range
        if list(middle.dimension_vector) != expected_dimension:
            raise RuntimeError((basis_masks, list(middle.dimension_vector), expected_dimension))
        decomposition = middle.decompose()
        summand_occurrences += len(decomposition)
        decomposable_middles += int(len(decomposition) > 1)
        for summand in decomposition:
            if isomorphism_type_index(middle_types, summand) is None:
                middle_types.append(summand)

    closures = []
    residues = []
    type_rows = []
    for index, module in enumerate(middle_types):
        closure = self_orthogonal_closure(module, TYPE_BOUND, DIMENSION_BOUND)
        endomorphism = residue(module)
        closures.append(closure)
        residues.append(endomorphism)
        type_rows.append(
            {
                "index": index,
                "dimension_vector": list(module.dimension_vector),
                "endomorphism": endomorphism,
                "closure": closure.status,
            }
        )
    certified = [index for index, closure in enumerate(closures) if closure.status == "certified"]
    exotic = [index for index, value in enumerate(residues) if value[2] > 1]
    return {
        "subspace_dimension": subspace_dimension,
        "subspaces": len(bases),
        "expected_middle_dimension_vector": expected_dimension,
        "decomposable_middles": decomposable_middles,
        "summand_occurrences": summand_occurrences,
        "distinct_middle_summand_types": len(middle_types),
        "closure_statuses": dict(sorted(Counter(item.status for item in closures).items())),
        "residue_degree_distribution": dict(
            sorted(Counter(value[2] for value in residues).items())
        ),
        "certified_middle_types": certified,
        "exotic_middle_types": exotic,
        "certified_exotic_middle_types": [index for index in certified if index in exotic],
        "types": type_rows,
        "_modules": middle_types,
        "_closures": closures,
    }


def amplification_tests(X, Y, rows):
    modules = [X, Y]
    labels = ["X", "Y"]
    closures = [
        self_orthogonal_closure(X, TYPE_BOUND, DIMENSION_BOUND),
        self_orthogonal_closure(Y, TYPE_BOUND, DIMENSION_BOUND),
    ]
    for row in rows:
        for index in row["certified_middle_types"]:
            modules.append(row["_modules"][index])
            labels.append(f"r{row['subspace_dimension']}:E{index}")
            closures.append(row["_closures"][index])

    compatible = []
    for left, right in itertools.combinations(range(len(modules)), 2):
        if mutually_orthogonal(modules[left], closures[left], modules[right], closures[right]):
            compatible.append([labels[left], labels[right]])

    directed = [set() for _ in modules]
    for source in range(len(modules)):
        for target in range(len(modules)):
            if source == target or modules[source].hom_basis_to(modules[target]):
                continue
            if orthogonal_using_closure(modules[source], closures[source], modules[target]):
                directed[source].add(target)
    sequence = longest_sequence(directed)
    return {
        "certified_types_including_endpoints": len(modules),
        "compatible_pairs": compatible,
        "longest_nonnegative_semiorthogonal_sequence": [labels[index] for index in sequence],
        "tensor_permutation_candidate": len(sequence) > 2,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--subspace-dimension", type=int, choices=tuple(GAUSSIAN_COUNTS), action="append"
    )
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    host, X, Y = build_pair()
    ext = X.ext1(Y)
    if ext.dimension != 6:
        raise RuntimeError(f"expected Ext dimension six, got {ext.dimension}")
    dimensions = args.subspace_dimension or list(GAUSSIAN_COUNTS)
    rows = []
    for subspace_dimension in dimensions:
        row = analyze(ext, X, Y, subspace_dimension)
        rows.append(row)
        print(
            f"r={subspace_dimension} subspaces={row['subspaces']}"
            f" types={row['distinct_middle_summand_types']}"
            f" certified={len(row['certified_middle_types'])}"
            f" exotic={len(row['exotic_middle_types'])}",
            flush=True,
        )
    tests = amplification_tests(X, Y, rows)
    endpoint_closures = [
        self_orthogonal_closure(X, TYPE_BOUND, DIMENSION_BOUND),
        self_orthogonal_closure(Y, TYPE_BOUND, DIMENSION_BOUND),
    ]
    projective_injective_indices = [
        index + 1
        for index, module in enumerate(host.indecomposable_projectives())
        if module.is_injective
    ]
    for row in rows:
        del row["_modules"]
        del row["_closures"]
    result = {
        "field": "GF(2)",
        "module_side": "right",
        "host_rank": 2,
        "host_dimension": int(host.dimension()),
        "projective_injective_indices": projective_injective_indices,
        "base_algebra": "GF(2)<x,y>/(x^2,xy,yx,y^2)",
        "pair": {
            "X": {
                "definition": "tau(S1)",
                "dimension_vector": list(X.dimension_vector),
                "projective": X.is_projective,
                "injective": X.is_injective,
                "endomorphism": residue(X),
                "closure": endpoint_closures[0].status,
            },
            "Y": {
                "definition": "tau^(-1)(S2)",
                "dimension_vector": list(Y.dimension_vector),
                "projective": Y.is_projective,
                "injective": Y.is_injective,
                "endomorphism": residue(Y),
                "closure": endpoint_closures[1].status,
            },
            "hom_dimensions": {"X_to_Y": len(X.hom_basis_to(Y) or []), "Y_to_X": len(Y.hom_basis_to(X) or [])},
            "ext_profiles_degrees_1_to_6": {"X_to_Y": profile(X, Y), "Y_to_X": profile(Y, X)},
            "ext1_X_to_Y_dimension": ext.dimension,
        },
        "construction": "For every nonzero subspace L of Ext^1(X,Y), use its RREF basis to push out the first syzygy sequence of X along Omega(X)->Y^dim(L).",
        "closure_bounds": {"type_bound": TYPE_BOUND, "dimension_bound": DIMENSION_BOUND},
        "rows": rows,
        "amplification_tests": tests,
    }
    print(json.dumps(tests, sort_keys=True), flush=True)
    if args.output:
        args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
