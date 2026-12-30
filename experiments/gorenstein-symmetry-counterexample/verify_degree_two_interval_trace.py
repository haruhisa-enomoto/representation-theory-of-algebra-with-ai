"""Verify the universal two-layer interval trace of the second syzygy of pi over Q."""

import argparse
from fractions import Fraction
from importlib.metadata import version
import json
from pathlib import Path

import qpa
from sympy import Matrix


SEED = Path("data/openai-homological-counterexample-audit/gamma336-verification.json")


def presentation(data, old):
    arrows = [tuple(a) for a in data["arrows"] if not old or a[2][0] not in "uv"]
    quiver = qpa.Quiver([str(i) for i in data["vertices"]], arrows)
    path = qpa.PathAlgebra(qpa.Field.rational(), quiver)
    relations = []
    for terms in data["relations"][:45] if old else data["relations"]:
        rel = path.zero()
        for coefficient, word in terms:
            rel += path.element(quiver.path(word)).scale_left(
                path.field.element(coefficient)
            )
        relations.append(rel)
    return path.quotient(relations)


def syzygy(f, source_cover=None, target_cover=None):
    if source_cover is None:
        source_cover = f.source.projective_cover()
    if target_cover is None:
        target_cover = f.range.projective_cover()
    lift = target_cover.lift_from_projective(source_cover.compose(f))
    return source_cover.morphism_on_kernel(target_cover, lift, f)


def approximation(m, intervals):
    selected = []
    results = []
    for i, target in enumerate(intervals):
        maps = m.hom_basis_with_coefficients_to(target)
        lower = (
            []
            if i == 0
            else [
                f.compose(g)
                for f in m.hom_basis_to(intervals[i - 1])
                for g in intervals[i - 1].hom_basis_to(target)
            ]
        )
        rows = [[str(c) for c in maps.coefficients(x)] for x in lower]
        rows += [
            [int(a == b) for b in range(maps.dimension)] for a in range(maps.dimension)
        ]
        pivots = Matrix(rows).T.rref()[1] if rows else []
        keep = [j - len(lower) for j in pivots if j >= len(lower)]
        selected.extend((i, maps.basis[j]) for j in keep)
        results.append((maps.dimension, len(keep)))
    assert results == [(0, 0), (10, 10), (10, 0), (6, 6)]
    return selected


def kernels(m, intervals, selected):
    covers = [x.projective_cover() for x in intervals]
    cover = m.projective_cover()
    lifted = [syzygy(f, cover, covers[j]) for j, f in selected]
    out = []
    for i, target in enumerate(intervals):
        domains = [s.ext1(target) for s in intervals]
        codomain = m.ext1(target)
        rows = [
            [str(c) for c in codomain.coefficients(lift.compose(g))]
            for (j, _), lift in zip(selected, lifted, strict=True)
            for g in domains[j].basis
        ]
        matrix = Matrix(rows)
        basis = matrix.T.nullspace()
        assert (matrix.rows, matrix.cols, len(basis)) == [
            (40, 20, 20),
            (40, 20, 20),
            (44, 12, 32),
            (44, 15, 32),
        ][i]
        out.append([[str(c) for c in vector] for vector in basis])
    return out


def slice_traces(algebra, intervals, g, selected, bases):
    checked = []
    for i, target in enumerate(intervals):
        maps = {j: intervals[j].ext1(target).basis for j, _ in selected}
        shapes = set()
        for vector in bases[i]:
            offset = 0
            terms = []
            for j, _ in selected:
                width = len(maps[j])
                block = [Fraction(x) for x in vector[offset : offset + width]]
                offset += width
                if any(block):
                    coefficient = next(x for x in block if x)
                    terms.append((j, tuple(x / coefficient for x in block)))
            assert offset == len(vector) and len(terms) in (2, 3)
            shapes.add(tuple(sorted(terms)))
        counts = []
        for terms in sorted(shapes):
            quotient = qpa.MatrixModule.direct_sum([intervals[j] for j, _ in terms])
            inclusion = quotient.projective_cover().kernel_inclusion()
            extension = inclusion.source.zero_map_to(target)
            for projection, (j, coefficients) in zip(
                quotient.direct_sum_projections(), terms, strict=True
            ):
                lift = syzygy(projection)
                for c, f in zip(coefficients, maps[j], strict=True):
                    if c:
                        scalar = algebra.field.element(
                            c.numerator
                        ) / algebra.field.element(c.denominator)
                        extension = extension.add(lift.compose(f).scale(scalar))
            submodule, _ = inclusion.push_out_with(extension)
            middle = submodule.range
            hom = g.range.hom_basis_to(middle)
            assert all(g.compose(f).is_zero for f in hom)
            counts.append(
                {
                    "quotient_blocks": [[j + 1, [str(c) for c in w]] for j, w in terms],
                    "middle": middle.dimension_vector,
                    "hom_dimension": len(hom),
                }
            )
        checked.append(counts)
    return checked


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=SEED)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--output", type=Path)
    action.add_argument("--verify", type=Path)
    args = parser.parse_args()
    data = json.loads(args.source.read_text())
    algebra, gamma = presentation(data, False), presentation(data, True)
    intervals = [
        algebra.module_from_matrices(
            [int(v in (i - 1, i)) for v in range(5)], [(f"s{i - 1}", [[1]])]
        )
        for i in range(1, 5)
    ]
    old_projective = gamma.indecomposable_projectives()[4]
    inflated = algebra.module_from_matrices(
        old_projective.dimension_vector,
        [
            (arrow[2], mat)
            for arrow, mat in zip(
                gamma.quiver.arrows, old_projective.arrow_matrices, strict=True
            )
        ],
    )
    pi = inflated.hom_basis_to(intervals[3])[0]
    assert pi.is_surjective
    g = syzygy(syzygy(pi))
    m = g.range
    selected = approximation(m, intervals)
    assert all(g.compose(f).is_zero for _, f in selected)
    bases = kernels(m, intervals, selected)
    checks = slice_traces(algebra, intervals, g, selected, bases)
    result = {
        "omega_squared_source": g.source.dimension_vector,
        "omega_squared_target": m.dimension_vector,
        "interval_multiplicities": [sum(j == i for j, _ in selected) for i in range(4)],
        "pullback_kernel_bases": bases,
        "slice_traces": checks,
    }
    if args.verify:
        assert json.loads(args.verify.read_text())["result"] == result
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(
            json.dumps(
                {
                    "field": "Q",
                    "backend": "qpa-rust",
                    "version": version("qpa-rust"),
                    "convention": "Travel-order R^op, right matrix modules encode left R-modules.",
                    "result": result,
                },
                separators=(",", ":"),
            )
            + "\n"
        )
    print(
        "kernel nullities",
        [len(x) for x in bases],
        "normalized slices",
        [len(x) for x in checks],
        flush=True,
    )


if __name__ == "__main__":
    main()
