"""Verify the line and conic constructions through the moving rational point."""

import argparse
import itertools
import json
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path

import qpa


from flint import fmpq, fmpq_mat


@dataclass(frozen=True)
class Arrow:
    start: str
    end: str
    name: str
    indices: tuple
    crosses: bool


def word_signature(word):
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
            coefficient *= (1, 2, 3)[arrow.indices[0]]
    return tuple(remaining), coefficient


def algebra(period):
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
                label, coefficient = word_signature(word)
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


def point_module(host, groups, period, sheet, height):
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
    maps = [
        (arrow.name, matrices[arrow.indices[0]])
        for group in groups[3 * sheet : 3 * sheet + 2]
        for arrow in group
    ]
    dims = [dimension * int(s == sheet) for s in range(period) for _ in range(3)]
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


def line_curve(host, groups, period, sheet, twist, axes, geometric_degree):
    # Each coordinate is a binary form, listed by increasing exponent of t.
    sizes = [max(0, 1 + twist + (i - 2) * geometric_degree) for i in range(3)]
    maps = []
    for i in range(2):
        if not sizes[i]:
            continue
        for a in groups[3 * sheet + i]:
            coeffs = axes[a.indices[0]]
            rows = [
                [
                    coeffs[col - row] if 0 <= col - row < len(coeffs) else 0
                    for col in range(sizes[i + 1])
                ]
                for row in range(sizes[i])
            ]
            maps.append((a.name, rows))
    return host.module_from_matrices(
        [n * int(s == sheet) for s in range(period) for n in sizes], maps
    )


def pencil_curves(height):
    first = ((1, 0), (1, 0), (0, 1))
    second = ((1, 0), (0, 1), (1, 0))
    extra = [((1, 0), (-k, k + 1), (0, 1)) for k in range(1, height)]
    return [(1, form, (1, 2)) for form in [first, second, *extra]]


def mark_labels(curve):
    if curve == "three-lines":
        return ["P0", "P1", "P2", "S", "E", "L1", "L2", "M1", "M2", "N1", "N2"]
    last_pair = ["C3", "C4"] if curve == "conic" else ["M1", "M2"]
    return ["P0", "P1", "P2", "S", "L1", "L2"] + last_pair


def family(period, curve, height=None):
    if height is None:
        height = 2 if curve == "three-lines" else 1
    host, groups = algebra(period)
    projectives = host.indecomposable_projectives()
    curves = pencil_curves(height)
    if curve == "conic":
        curves[1] = (2, ((1, 0, 0), (0, 1, 0), (0, 0, 1)), (3, 4))

    def row(sheet):
        points = [
            point_module(host, groups, period, sheet, a) for a in range(1, height + 1)
        ]
        branches = [
            line_curve(host, groups, period, sheet, twist, axes, degree)
            for degree, axes, twists in curves
            for twist in twists
        ]
        return list(projectives[3 * sheet : 3 * sheet + 3]) + points + branches

    return row


def table(curve):
    labels = mark_labels(curve)
    f = family(5, curve)
    lst = [f(s) for s in range(5)]
    base = family(1, curve)(0)
    H = [
        [
            [int(a.hom_dimension_to(lst[-d % 5][j])) for d in range(-2, 3)]
            for j in range(len(labels))
        ]
        for a in lst[0]
    ]
    C = [[int(a.hom_dimension_to(b)) for b in base] for a in base]
    assert [[sum(p) for p in row] for row in H] == C
    test = {}
    for t in (2, 3, 5):

        def matrix(q):
            return fmpq_mat(
                [
                    [sum(v * q**d for v, d in zip(p, range(-2, 3))) for p in row]
                    for row in H
                ]
            )

        A = matrix(fmpq(t))
        B = matrix(fmpq(1, t))
        if not A.det() or not B.det():
            test[str(t)] = "singular"
            continue

        def bad(M):
            out = {}
            for j in range(len(labels)):
                for i in range(len(labels)):
                    z = M[i, j]
                    den = int(z.denominator)
                    while den % t == 0:
                        den //= t
                    if den != 1:
                        out[labels[j]] = [labels[i], str(z)]
                        break
            return out

        test[str(t)] = {
            "right_regular": bad(A.inv() * B.transpose()),
            "left_regular": bad(A.inv().transpose() * B),
        }
    return {
        "labels": labels,
        "dimension": sum(map(sum, C)),
        "hom": C,
        "graded": H,
        "tests": test,
    }


def primitive(side, index, curve, height=None):
    labels = mark_labels(curve)[3:] if height is None else pencil_labels(height)
    marks = family(1, curve, height)(0)[3:]
    if side == "left":
        marks = [m.dual() for m in marks]
    return primitive_resolution(marks, labels, radical_table(marks), index)


def primitive_resolution(marks, labels, r, index):
    X = marks[index].d_tr()
    history = []
    degree = 2
    while True:
        dim = dims(X)
        if X.is_projective:
            return {
                "pd": degree,
                "terminal_projective_top": dims(X.top()),
                "steps": history,
            }
        for label, mark in zip(labels, marks, strict=True):
            if dims(mark) == dim and mark.isomorphic_to(X):
                return {"pd": degree, "terminal_mark": label, "steps": history}
        X, step = approximation(X, marks, r)
        history.append(step)
        if not sum(dims(X)):
            return {"pd": degree, "terminal_zero_kernel": True, "steps": history}
        degree += 1


def glued_generator(branches, chord=None):
    # At height m-2 retain all m lines from the balanced height-(m-1) family.
    full = family(1, "lines", branches - 1)(0)
    projectives = full[:3]
    point_marks = full[3 : 3 + branches - 2]
    line_marks = full[3 + branches - 1 :]
    if chord is not None:
        host = projectives[0].right_acting_algebra
        _, groups = algebra(1)
        slope = Fraction(2) if chord == 1 else Fraction(4, 3)
        axes = ((1, 0), (0, 1), (1 - slope, slope))
        line_marks[:2] = [line_curve(host, groups, 1, 0, j, axes, 1) for j in (1, 2)]
    upper = line_marks[1::2]
    simple = point_marks[0]
    target = qpa.MatrixModule.direct_sum([simple] * (branches - 1))
    # The Vandermonde rows leave one fibre direction nonzero on every branch.
    rows = [[i**power for power in range(branches - 1)] for i in range(branches)]
    maps = [
        line.homomorphism_to(target, [[row[:] for _ in range(d)] for d in dims(line)])
        for line, row in zip(upper, rows, strict=True)
    ]
    evaluation = column_sum(maps)
    assert evaluation.is_surjective
    glued = evaluation.kernel()
    labels = [f"E{i}" for i in range(1, branches - 1)]
    labels += [f"L{i}({j})" for i in range(branches) for j in (1, 2)]
    return projectives, point_marks + line_marks + [glued], labels + ["Y"]


def split_off_old(kernel, old, labels):
    removed = []
    for obj, label in zip(old, labels, strict=True):
        while all(a >= b for a, b in zip(dims(kernel), dims(obj), strict=True)):
            incoming = obj.hom_basis_to(kernel)
            if not incoming:
                break
            projection = next(
                (
                    f
                    for f in kernel.hom_basis_to(obj)
                    if f.is_surjective
                    and any(s.compose(f).is_isomorphism for s in incoming)
                ),
                None,
            )
            if projection is None:
                break
            kernel = projection.kernel()
            removed.append(label)
    end = kernel.endomorphism_algebra()
    assert end.dimension - len(end.radical_basis_matrices) == 1
    return kernel, removed


def cartan_for_inflated(old, marks):
    # In the native vertex order the Cartan of B is lower triangular.
    simple_dims = [dims(x) for x in marks]
    hom = [[int(x.hom_dimension_to(y)) for y in marks] for x in marks]
    core = [[1, 0, 0], [3, 1, 0], [6, 3, 1]]

    def matrix(z):
        rows = [
            [core[i][j] + z * core[j][i] for j in range(3)]
            + [d[i] for d in simple_dims]
            for i in range(3)
        ]
        rows += [[z * a for a in d] + h for d, h in zip(simple_dims, hom, strict=True)]
        return fmpq_mat(rows)

    for mark in marks:
        assert all(
            all(str(c) == "0" for row in mat for c in row)
            for mat in mark.arrow_matrices[6:]
        )
    full = old + marks
    ordinary = [[int(x.hom_dimension_to(y)) for y in full] for x in full]
    assert matrix(1) == fmpq_mat(ordinary)
    at_two = matrix(2)
    reciprocal = matrix(fmpq(1, 2)).transpose()

    def offending(rows):
        bad = {}
        for i in range(rows.nrows()):
            for j in range(rows.ncols()):
                x = rows[i, j]
                d = int(x.denominator)
                if d & (d - 1):
                    bad[str(i)] = [j, str(x)]
                    break
        return bad

    return {
        "dimension": sum(map(sum, ordinary)),
        "hom": ordinary,
        "left_injective_witnesses": offending(reciprocal * at_two.inv()),
        "right_injective_witnesses": offending((at_two.inv() * reciprocal).transpose()),
    }


def first_glued_repair(old, marks, labels):
    opposite = [m.dual() for m in marks]
    kernel, first = approximation(
        opposite[-1].d_tr(), opposite, radical_table(opposite)
    )
    proper_part, removed = split_off_old(
        kernel, opposite + [p.dual() for p in old], labels + ["P0", "P1", "P2"]
    )
    W = proper_part.dual()
    return W, first, removed


def shifted_glued_report(branches, branch, chord=None):
    old, marks, labels = glued_generator(branches, chord)
    W, _, _ = first_glued_repair(old, marks, labels)
    i = branches - 2 + 2 * branch
    pair = marks[i : i + 2]
    shifted_names = [label + "[1]" for label in labels[i : i + 2]]
    marks += [W] + [m.injective_envelope().cokernel() for m in pair]
    labels += ["W"] + shifted_names
    full = old + marks
    result = {
        "branches": branches,
        "shifted_branch": branch,
        "dimension": sum(int(a.hom_dimension_to(b)) for a in full for b in full),
        "proper_mark_order": labels,
        "common_shift": {"right": 0, "left": 2},
    }
    if chord is not None:
        result["chord_orbit_index"] = chord
    for side in ("right", "left"):
        ms = marks
        if side == "left":
            ms = [m.dual() for m in marks]
            for _ in range(2):
                ms = [m.injective_envelope().cokernel() for m in ms]
        rad = radical_table(ms)
        result[side] = {
            label: primitive_resolution(ms, labels, rad, j)
            for j, label in enumerate(labels)
        }
    return result


def glued_repair_report(branches):
    old, marks, labels = glued_generator(branches)
    initial = cartan_for_inflated(old, marks)
    for side, ms in [("right", marks), ("left", [m.dual() for m in marks])]:
        rad = radical_table(ms)
        initial[side] = {
            label: primitive_resolution(ms, labels, rad, i)
            for i, label in enumerate(labels)
        }
    W, first, removed = first_glued_repair(old, marks, labels)
    marks.append(W)
    labels.append("W")
    repaired = cartan_for_inflated(old, marks)
    assert set(repaired["left_injective_witnesses"]) == {str(len(marks) + 2)}
    assert set(repaired["right_injective_witnesses"]) == {str(3 + branches - 3)}
    exceptional_point = branches - 3
    for side, ms, exceptional in [
        ("right", marks, exceptional_point),
        ("left", [m.dual() for m in marks], len(marks) - 1),
    ]:
        rad = radical_table(ms)
        repaired[side] = {
            label: primitive_resolution(ms, labels, rad, i)
            for i, label in enumerate(labels)
            if i != exceptional
        }
        assert all(x["pd"] == 3 for x in repaired[side].values())
    target = marks[exceptional_point].d_tr()
    steps = []
    rad = radical_table(marks)
    for _ in range(4):
        target, step = approximation(target, marks, rad)
        steps.append(step)
    assert dims(target) == [1, 1, 1]
    arrows = [str(mat[0][0]) for mat in target.arrow_matrices[:6]]
    for i in (0, 3):
        row = [fmpq(x) for x in arrows[i : i + 3]]
        assert row[0] != 0 and row == [row[0] * a for a in (1, 2, 3)]
    return {
        "branches": branches,
        "labels": labels,
        "field": "Q",
        "twist": [1, 2, 3],
        "original": initial,
        "new_mark": {
            "dimension_vector": dims(W),
            "removed": removed,
            "first_approximation": first,
        },
        "stalk_input": {
            "W_dimensions": dims(W),
            "W_arrows": [
                [[str(c) for c in row] for row in matrix]
                for matrix in W.arrow_matrices[:6]
            ],
            "base": labels,
            "base_hom": [row[3:] for row in repaired["hom"][3:]],
            "base_dims": [dims(module) for module in marks],
            "base_arrows": [
                [
                    [[str(c) for c in row] for row in matrix]
                    for matrix in module.arrow_matrices[:6]
                ]
                for module in marks
            ],
        },
        "repaired": repaired,
        "escape": {"relative_steps": steps, "point_arrow_scalars": arrows},
    }


def pencil_labels(height):
    return [f"E{a}" for a in range(1, height + 1)] + [
        f"L{i}p{twist}" for i in range(height + 1) for twist in (1, 2)
    ]


def pencil_report(height, jobs, selected):
    from concurrent.futures import ProcessPoolExecutor

    labels = pencil_labels(height)
    if selected is None:
        selected = labels
    if len(set(selected)) != len(selected) or not set(selected) <= set(labels):
        raise ValueError("Unknown or repeated pencil label.")
    summands = family(1, "lines", height)(0)
    hom = [
        [int(source.hom_dimension_to(target)) for target in summands]
        for source in summands
    ]
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        futures = {
            label: pool.submit(primitive, "left", labels.index(label), "lines", height)
            for label in selected
        }
        reports = {label: job.result() for label, job in futures.items()}
    for report in reports.values():
        report["hist"] = report.pop("steps")
    return {
        "height": height,
        "mark_order": labels,
        "base_dimension": 30,
        "base_weights": [1, 2, 3],
        "ordinary_dimension": sum(map(sum, hom)),
        "ordinary_hom": hom,
        "line_parametrizations": [["s", "s", "t"], ["s", "t", "s"]]
        + [["s", f"{c + 1}t-{c}s", "t"] for c in range(1, height)],
        "opposite": reports,
    }


def save_or_verify(args, result):
    if args.output:
        args.output.write_text(json.dumps(result, separators=(",", ":")) + "\n")
    elif result != json.loads(args.verify.read_text()):
        raise ValueError("Transverse-curve certificate differs from replay.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "curve",
        choices=("lines", "conic", "three-lines", "pencil", "glued", "glued-shift"),
    )
    opts = parser.add_mutually_exclusive_group(required=True)
    opts.add_argument("--output", type=Path)
    opts.add_argument("--verify", type=Path)
    parser.add_argument("--height", type=int, choices=(3, 4, 5))
    parser.add_argument("--jobs", type=int, default=1)
    parser.add_argument("--samples", nargs="+")
    parser.add_argument("--branches", type=int, choices=(3, 4))
    parser.add_argument("--shift-branch", type=int)
    parser.add_argument("--chord", type=int, choices=(-1, 1))
    args = parser.parse_args()
    curve = args.curve
    if curve == "glued-shift":
        if (
            args.branches is None
            or args.shift_branch is None
            or not 0 <= args.shift_branch < args.branches
            or args.height is not None
            or args.samples
            or args.jobs != 1
        ):
            parser.error("Choose --branches and a zero-based --shift-branch.")
        result = shifted_glued_report(args.branches, args.shift_branch, args.chord)
        save_or_verify(args, result)
        print("Ordinary dimension", result["dimension"])
        return
    if args.chord is not None:
        parser.error("--chord applies only to glued-shift.")
    if args.shift_branch is not None:
        parser.error("--shift-branch applies only to glued-shift.")
    if curve == "glued":
        if (
            args.branches is None
            or args.height is not None
            or args.samples
            or args.jobs != 1
        ):
            parser.error("Use --branches 3 or --branches 4 for the glued construction.")
        result = glued_repair_report(args.branches)
        save_or_verify(args, result)
        print(
            "Dimensions before and after the repair:",
            result["original"]["dimension"],
            result["repaired"]["dimension"],
        )
        return
    if args.branches is not None:
        parser.error("--branches only applies to the glued construction.")
    if curve == "pencil":
        if args.height is None:
            parser.error("Specify the height for a pencil.")
        result = pencil_report(args.height, args.jobs, args.samples)
        save_or_verify(args, result)
        print({label: row["pd"] for label, row in result["opposite"].items()})
        return
    if args.height is not None or args.samples or args.jobs != 1:
        parser.error("Height, sample and job options are for the pencil.")
    labels = mark_labels(curve)
    result = table(curve)
    result["degrees"] = [-2, -1, 0, 1, 2]
    result["proper_mark_order"] = labels[3:]
    result["hom_rank_triples"] = [
        "ordinary_hom_dimension",
        "radical_plus_projective_rank",
        "proper_multiplicity",
    ]
    result["input"] = {
        "p": [1, 1, 1],
        "twist": [1, 2, 3],
        "axes_for_XYZ_on_L": ["s", "s", "t"],
    }
    if curve == "conic":
        result["input"].update(
            axes_for_XYZ_on_C=["s^2", "st", "t^2"],
            line_twists=[1, 2],
            intrinsic_conic_twists=[3, 4],
        )
    else:
        result["input"].update(
            axes_for_XYZ_on_M=["s", "t", "s"], line_bundle_twists=[1, 2]
        )
    if curve == "three-lines":
        result["input"].update(
            axes_for_XYZ_on_N=["s", "2t-s", "t"], point_heights=[1, 2]
        )
    for side in ("right", "left"):
        finite_indices = [0] if curve == "conic" else range(len(labels) - 3)
        records = [primitive(side, index, curve) for index in finite_indices]
        result[side + "_resolutions"] = records
        signature = [0, 0, 0] + [record["pd"] for record in records]
        if curve == "conic":
            regular_side = "left_regular" if side == "right" else "right_regular"
            assert all(
                label in result["tests"]["2"][regular_side] for label in labels[4:]
            )
            signature.extend(["infinite"] * 4)
        result[side + "_injective_projective_dimensions"] = signature
    save_or_verify(args, result)
    for side in ("right", "left"):
        print(side, result[side + "_injective_projective_dimensions"])


if __name__ == "__main__":
    main()
