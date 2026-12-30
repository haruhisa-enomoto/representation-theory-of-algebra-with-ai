"""Exact right relative resolutions for the shifted U triple and its dual model."""

import argparse
import itertools
import json
from dataclasses import dataclass
from flint import fmpq_mat, fmpq
from pathlib import Path

import qpa


MARKS = ("L0", "L1", "L2", "OS", "OE")


@dataclass(frozen=True)
class Arrow:
    start: str
    end: str
    name: str
    indices: tuple
    crosses: bool


def word_signature(word, weights):
    """The basis label and scalar of a quadratic or cubic product."""
    linear_indices = [a.indices[0] for a in word if not a.crosses]
    quadratic = [a.indices for a in word if a.crosses]
    if not quadratic:
        return tuple(sorted(linear_indices)), 1
    remaining = list(quadratic[0])
    for index in linear_indices:
        if index not in remaining:
            return (), 0
        remaining.remove(index)
    coefficient = 1
    after_crossing = False
    for arrow in word:
        if arrow.crosses:
            after_crossing = True
        elif after_crossing:
            coefficient *= weights[arrow.indices[0]]
    return tuple(remaining), coefficient


def algebra(period, weights):
    field = qpa.Field.rational()
    vertices = [f"{i}.{s}" for s in range(period) for i in range(3)]
    groups = []
    for s in range(period):
        for i in range(2):
            groups.append(
                [
                    Arrow(f"{i}.{s}", f"{i + 1}.{s}", f"x{i}{j}.{s}", (j,), False)
                    for j in range(3)
                ]
            )
        groups.append(
            [
                Arrow(f"2.{s}", f"0.{(s + 1) % period}", f"u{i}{j}.{s}", (i, j), True)
                for i, j in itertools.combinations_with_replacement(range(3), 2)
            ]
        )
    quiver = qpa.Quiver(
        vertices, [(a.start, a.end, a.name) for group in groups for a in group]
    )
    paths = qpa.PathAlgebra(field, quiver)
    relations = []
    for start in range(len(groups)):
        for length in (2, 3):
            representatives = {}
            layers = [groups[(start + i) % len(groups)] for i in range(length)]
            for word in itertools.product(*layers):
                label, coefficient = word_signature(word, weights)
                element = paths.element(quiver.path([a.name for a in word]))
                if coefficient == 0:
                    relations.append(element)
                elif label not in representatives:
                    representatives[label] = element, coefficient
                else:
                    other, factor = representatives[label]
                    relations.append(
                        element.scale_left(field.element(factor))
                        - other.scale_left(field.element(coefficient))
                    )
            if length == 3:
                socle, _ = representatives[()]
                relations.extend(
                    socle * paths.generator(a.name)
                    for a in groups[(start + 3) % len(groups)]
                )
    result = paths.quotient(relations)
    assert int(result.dimension()) == 30 * period
    return result, groups


def point_module(host, groups, period, sheet, height, transpose=False):
    basis = [(i, degree - i) for degree in range(height) for i in range(degree + 1)]
    dimension = len(basis)
    identity = [[int(i == j) for j in range(dimension)] for i in range(dimension)]
    matrices = [identity]
    for di, dj in [(1, 0), (0, 1)]:
        matrices.append(
            [
                [
                    int(i == j) + int((a + di, b + dj) == (c, d))
                    for j, (a, b) in enumerate(basis)
                ]
                for i, (c, d) in enumerate(basis)
            ]
        )
    if transpose:
        matrices = [list(map(list, zip(*matrix))) for matrix in matrices]
    maps = [
        (arrow.name, matrices[arrow.indices[0]])
        for group in groups[3 * sheet : 3 * sheet + 2]
        for arrow in group
    ]
    dims = [dimension * int(s == sheet) for s in range(period) for _ in range(3)]
    return host.module_from_integer_matrices(dims, maps)


def line_module(host, groups, period, sheet, index):
    bases = [
        [
            monomial
            for monomial in itertools.product(range(3), repeat=3)
            if sum(monomial) == vertex - index
        ]
        for vertex in range(3)
    ]
    maps = []
    for vertex in range(2):
        if not bases[vertex] or not bases[vertex + 1]:
            continue
        for arrow in groups[3 * sheet + vertex]:
            axis = arrow.indices[0]
            rows = [
                [
                    int(
                        tuple(x + int(i == axis) for i, x in enumerate(source))
                        == target
                    )
                    for target in bases[vertex + 1]
                ]
                for source in bases[vertex]
            ]
            maps.append((arrow.name, rows))
    dims = [len(basis) * int(s == sheet) for s in range(period) for basis in bases]
    return host.module_from_integer_matrices(dims, maps)


def column_sum(maps):
    if len(maps) == 1:
        return maps[0]
    module = qpa.MatrixModule.direct_sum([f.source for f in maps])
    result = module.zero_map_to(maps[0].range)
    for projection, f in zip(module.direct_sum_projections(), maps, strict=True):
        result += projection.compose(f)
    return result


def dims(module):
    return [int(n) for n in module.dimension_vector]


def radical_table(marks):
    entries = {}
    for i, source in enumerate(marks):
        for j, target in enumerate(marks):
            if i == j:
                algebra = source.endomorphism_algebra()
                entries[i, j] = [
                    source.endomorphism_from_matrix(m)
                    for m in algebra.radical_basis_matrices
                ]
                assert len(entries[i, j]) + 1 == source.hom_dimension_to(source)
            else:
                assert not source.isomorphic_to(target)
                entries[i, j] = list(source.hom_basis_to(target))
    return entries


def approximation(target, marks, radical):
    hom = [m.hom_basis_with_coefficients_to(target) for m in marks]
    maps = []
    data = []
    for i, source in enumerate(marks):
        h = int(hom[i].dimension)
        multiplicity = 0
        radical_rank = 0
        if h:
            factors = list(source.hom_factoring_through_projectives_to(target))
            for j in range(len(marks)):
                factors.extend(
                    a.compose(f) for a in radical[i, j] for f in hom[j].basis
                )
            rows = [[fmpq(str(c)) for c in hom[i].coefficients(f)] for f in factors]
            rows.extend([int(s == j) for s in range(h)] for j in range(h))
            reduced, rank = fmpq_mat(rows).transpose().rref()
            pivots = [
                next(j for j in range(reduced.ncols()) if reduced[r, j])
                for r in range(rank)
            ]
            radical_rank = sum(j < len(factors) for j in pivots)
            chosen = [
                hom[i].basis[j - len(factors)] for j in pivots if j >= len(factors)
            ]
            multiplicity = len(chosen)
            assert multiplicity + radical_rank == h
            maps.extend(chosen)
        data.append([h, radical_rank, multiplicity])
    if maps:
        first = column_sum(maps)
        quotient = first.cokernel_projection()
        residual = quotient.range
        if sum(dims(residual)):
            lift = quotient.lift_from_projective(residual.projective_cover())
            assert lift is not None
            maps.append(lift)
    else:
        residual = target
        maps.append(target.projective_cover())
    projective_counts = dims(residual.top()) if sum(dims(residual)) else [0, 0, 0]
    cover = column_sum(maps)
    assert cover.is_surjective
    kernel = cover.kernel()
    assert dims(cover.source) == [a + b for a, b in zip(dims(target), dims(kernel))]
    return kernel, {
        "target": dims(target),
        "hom_radical_multiplicity": data,
        "projective_multiplicities": projective_counts,
        "source": dims(cover.source),
        "kernel": dims(kernel),
    }


def resolution(start, marks, radical):
    target = start.d_tr()
    steps = []
    degree = 2
    while True:
        if target.is_projective:
            return {
                "pd": degree,
                "terminal": {
                    "projective_top": dims(target.top()),
                    "dims": dims(target),
                },
                "approximations": steps,
            }
        for name, mark in zip(MARKS, marks):
            if dims(mark) == dims(target) and mark.isomorphic_to(target):
                return {
                    "pd": degree,
                    "terminal": {"marked_type": name, "dims": dims(target)},
                    "approximations": steps,
                }
        target, certificate = approximation(target, marks, radical)
        steps.append(certificate)
        if not sum(dims(target)):
            return {
                "pd": degree,
                "terminal": {"zero_kernel_of_cover": True},
                "approximations": steps,
            }
        degree += 1


def model(dual=False, trace=False, direct_opposite=False):
    weights = (6, 3, 2) if dual else (1, 2, 3)
    host, arrows = algebra(1, weights)
    points = [point_module(host, arrows, 1, 0, h, transpose=dual) for h in (1, 2)]
    lines = [line_module(host, arrows, 1, 0, i) for i in range(3)]
    marks = lines + [m.first_syzygy() for m in points]
    projectives = host.indecomposable_projectives()
    original = projectives + points + [m.injective_envelope().cokernel() for m in lines]
    ordinary_hom = [[int(a.hom_dimension_to(b)) for b in original] for a in original]
    if direct_opposite:
        marks = [m.dual() for m in marks]
    radical = radical_table(marks)
    records = {}
    for name, m in zip(MARKS, marks):
        records[name] = resolution(m, marks, radical)
        if trace:
            print(weights, name, records[name]["pd"], flush=True)
    return {
        "weights": list(weights),
        "transposed_point": dual,
        "original_dimension": sum(map(sum, ordinary_hom)),
        "original_hom_labels": ["P0", "P1", "P2", "S", "E", "U0", "U1", "U2"],
        "original_hom": ordinary_hom,
        "shifted_mark_labels": list(MARKS),
        "shifted_dims": [dims(m) for m in marks],
        "radical_dimensions": [
            [len(radical[i, j]) for j in range(len(marks))] for i in range(len(marks))
        ],
        "resolutions": records,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument("--output", type=Path)
    modes.add_argument("--verify", type=Path)
    parser.add_argument("--trace", action="store_true")
    parser.add_argument(
        "--direct-dual",
        action="store_true",
        help="Check the plain-dual QPA modules against their separate certificate.",
    )
    args = parser.parse_args()
    if args.direct_dual:
        result = model(direct_opposite=True, trace=args.trace)
        assert [r["pd"] for r in result["resolutions"].values()] == [10, 10, 10, 8, 8]
        if args.output:
            args.output.write_text(json.dumps(result, separators=(",", ":")) + "\n")
        elif result != json.loads(args.verify.read_text()):
            raise ValueError("Direct opposite finite-resolution replay differs.")
        print("All five plain-dual relative resolutions verified.")
        return
    result = {
        tag: model(dual=dual, trace=args.trace)
        for tag, dual in [("original_shift", False), ("inverse_twist_transpose", True)]
    }
    point_order = ["S", "E", "U0", "U1", "U2"]
    right = result["original_shift"]["resolutions"]
    left = result["inverse_twist_transpose"]["resolutions"]
    right_degrees = [right[label]["pd"] for label in ("OS", "OE", "L0", "L1", "L2")]
    left_degrees = [left[label]["pd"] for label in ("OS", "OE", "L2", "L1", "L0")]
    assert right_degrees == left_degrees == [8, 8, 10, 10, 10]
    assert result["original_shift"]["original_dimension"] == 346
    result["original_endomorphism_algebra"] = {
        "dimension": 346,
        "primitive_order": ["P0", "P1", "P2"] + point_order,
        "right_injective_projective_dimensions": [0, 0, 0] + right_degrees,
        "left_injective_projective_dimensions": [0, 0, 0] + left_degrees,
        "hom_rank_triples": [
            "ordinary_hom_dimension",
            "radical_and_projective_factor_rank",
            "marked_summand_multiplicity",
        ],
    }
    if args.output:
        args.output.write_text(json.dumps(result, separators=(",", ":")) + "\n")
    elif result != json.loads(args.verify.read_text()):
        raise ValueError("Finite-resolution replay differs.")
    print(result["original_endomorphism_algebra"])


if __name__ == "__main__":
    main()
