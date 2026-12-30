"""Native relative resolutions for the two point modules and the ideal triple."""

import argparse
import itertools
import json
from dataclasses import dataclass
from flint import fmpq_mat, fmpq
from pathlib import Path

import qpa


MARKS = ("S", "E", "I2", "I1", "I0")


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


def objects():
    host, arrows = algebra(1, (1, 2, 3))
    marks = [point_module(host, arrows, 1, 0, h) for h in (1, 2)]
    for i in range(3):
        line = line_module(host, arrows, 1, 0, i)
        hom = line.hom_basis_to(marks[0])
        assert len(hom) == 1
        f = hom[0]
        if not f.is_surjective:
            f = column_sum([f, marks[0].projective_cover()])
        marks.append(f.kernel())
    return host, marks


def calculate(dual, label, trace=False):
    host, marks = objects()
    if dual:
        marks = [m.dual() for m in marks]
    radical = radical_table(marks)
    target = marks[MARKS.index(label)].d_tr()
    steps = []
    degree = 2
    while True:
        if trace:
            print(
                ("left" if dual else "right"), label, degree, dims(target), flush=True
            )
        if target.is_projective:
            terminal = {"projective_top": dims(target.top()), "dims": dims(target)}
            break
        terminal_types = [
            name
            for name, mark in zip(MARKS, marks)
            if dims(mark) == dims(target) and mark.isomorphic_to(target)
        ]
        if terminal_types:
            terminal = {"marked_type": terminal_types[0], "dims": dims(target)}
            break
        target, certificate = approximation(target, marks, radical)
        steps.append(certificate)
        if not sum(dims(target)):
            terminal = {"zero_kernel_of_cover": True}
            break
        degree += 1
    return {"pd": degree, "terminal": terminal, "approximations": steps}


SIDES = ("right", "left")


def inventory():
    host, marks = objects()
    summands = host.indecomposable_projectives() + marks
    hom = [[int(x.hom_dimension_to(y)) for y in summands] for x in summands]
    return {
        "base_dimension": int(host.dimension()),
        "twist_diagonal": [1, 2, 3],
        "endomorphism_algebra_dimension": sum(map(sum, hom)),
        "order": ["P0", "P1", "P2", *MARKS],
        "mark_dimensions": [dims(m) for m in marks],
        "ordinary_hom": hom,
        "hom_rank_triples": [
            "ordinary_hom_dimension",
            "radical_and_projective_factor_rank",
            "marked_summand_multiplicity",
        ],
    }


def work(args):
    side, mark, trace = args
    return side, mark, calculate(side == "left", mark, trace)


def assemble(rows):
    result = inventory()
    result["resolutions"] = {side: {} for side in SIDES}
    for side, mark, record in rows:
        result["resolutions"][side][mark] = record
    for side in SIDES:
        degrees = [result["resolutions"][side][mark]["pd"] for mark in MARKS]
        result[side + "_injective_projective_dimensions"] = [0, 0, 0] + degrees
    return result


def main():
    from concurrent.futures import ProcessPoolExecutor

    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--verify", type=Path)
    action.add_argument("--output", type=Path)
    parser.add_argument("--jobs", type=int, default=1)
    parser.add_argument("--trace", action="store_true")
    args = parser.parse_args()
    inputs = [(side, mark, args.trace) for side in SIDES for mark in MARKS]
    if args.jobs > 1:
        with ProcessPoolExecutor(max_workers=args.jobs) as pool:
            result = assemble(pool.map(work, inputs))
    else:
        result = assemble(map(work, inputs))
    if args.output:
        args.output.write_text(json.dumps(result, separators=(",", ":")) + "\n")
    elif result != json.loads(args.verify.read_text()):
        raise ValueError("The projective resolution replay differs.")
    print("Dimension", result["endomorphism_algebra_dimension"])
    for side in SIDES:
        print(side, result[side + "_injective_projective_dimensions"])


if __name__ == "__main__":
    main()
