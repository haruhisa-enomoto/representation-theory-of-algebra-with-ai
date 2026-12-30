"""Reconstruct the rational 683-dimensional algebra and its 1002-dimensional repair."""

import argparse
import importlib.metadata
import itertools
import json
from pathlib import Path

import qpa
import sympy as sp

LETTERS = "xyz"
ARROW_STEPS = (4, 1, 1)
FACES = tuple(itertools.product(range(8), range(6)))
REMOVED = {(0, 0), (0, 1), (0, 3), (0, 5), (1, 1), (1, 3), (1, 5)}
BASE_BAD = [
    {"J"},
    {(0, 2), (0, 4), (1, 0), (2, 0), (4, 0)},
]
REPAIR_BAD = [
    {(0, 2), (0, 4), (1, 2), (2, 2), (2, 5), (4, 2), (4, 5), "K"},
    {(0, 2), (0, 4), (1, 0), (2, 0), (2, 3), (4, 0), (4, 3), "K"},
]


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def coordinate_marks():
    arrows = [
        (str(g), str((g + step) % 6), f"{a}{g}")
        for g in range(6)
        for a, step in zip(LETTERS, ARROW_STEPS, strict=True)
    ]
    quiver = qpa.Quiver([str(g) for g in range(6)], arrows)
    path = qpa.PathAlgebra(qpa.Field.rational(), quiver)

    def word(g, i, j):
        names = [f"{LETTERS[i]}{g}", f"{LETTERS[j]}{(g + ARROW_STEPS[i]) % 6}"]
        return path.element(quiver.path(names))

    relations = []
    for g in range(6):
        for i, j in itertools.combinations_with_replacement(range(3), 2):
            first = word(g, i, j)
            relations.append(first if i == j else first + word(g, j, i))
    algebra = path.quotient(relations)
    require(int(algebra.dimension()) == 48, "exterior cover dimension")
    projectives = algebra.indecomposable_projectives()
    marks = {}
    for face, g in FACES:
        if (face, g) in REMOVED:
            continue
        p = projectives[g]
        top = p.minimal_generating_set()[0]
        images = [
            top.act_by(algebra.path(quiver.path([f"{letter}{g}"])))
            for i, letter in enumerate(LETTERS)
            if not face & (1 << i)
        ]
        marks[face, g] = (
            p.subrepresentation_inclusion(images).cokernel() if images else p
        )
        require(
            sum(marks[face, g].dimension_vector) == 2 ** face.bit_count(),
            "coordinate module dimension",
        )
    return marks


def remove_marked_summands(module, marks):
    """Return the part relevant to the next relative syzygy."""
    if not sum(module.dimension_vector):
        return module
    for mark in marks:
        if any(
            a > b
            for a, b in zip(mark.dimension_vector, module.dimension_vector, strict=True)
        ):
            continue
        inclusions = mark.hom_basis_to(module)
        if not inclusions:
            continue
        projections = module.hom_basis_to(mark)
        for inclusion in inclusions:
            if any(
                inclusion.compose(projection).is_isomorphism
                for projection in projections
            ):
                return remove_marked_summands(inclusion.cokernel(), marks)
    return module


def minimal_approximation(marks, target):
    approximation = qpa.MatrixModule.right_approximation_by_add_list(marks, target)
    minimal, _ = approximation.right_minimal_version()
    require(minimal.is_surjective, "right approximation must be surjective")
    return minimal


def finite_injective_pd(mark, marks):
    target = mark.nth_syzygy(2)
    # A failure to terminate in the claimed degrees is a verifier error.
    for degree in range(2, 7):
        target = remove_marked_summands(target, marks)
        if not sum(target.dimension_vector):
            return degree
        if degree < 6:
            target = minimal_approximation(marks, target).kernel()
    raise AssertionError("a claimed finite injective did not terminate by degree six")


def kernel_and_lifting(marks):
    target = marks["J"].nth_syzygy(2)
    approximation = minimal_approximation(list(marks.values()), target)
    kernel = approximation.kernel()
    require(kernel.dimension_vector == [9, 10, 3, 6, 11, 4], "kernel dimension vector")
    require(kernel.top().dimension_vector == [9, 0, 0, 6, 0, 0], "kernel top")
    require(kernel.socle().dimension_vector == [0, 0, 3, 0, 0, 4], "kernel socle")
    require(kernel.hom_dimension_to(kernel) == 1, "kernel is an absolute brick")
    require(
        not any(target.isomorphic_to(m) for m in [*marks.values(), kernel]),
        "target is unmarked",
    )
    hom = kernel.hom_basis_with_coefficients_to(target)
    rows = [
        hom.coefficients(f.compose(approximation))
        for f in kernel.hom_basis_to(approximation.source)
    ]
    rank = sp.Matrix([[sp.Rational(str(x)) for x in row] for row in rows]).rank()
    require(rank == hom.dimension == 43, "new mark does not lift all maps")
    return kernel, {
        "source": approximation.source.dimension_vector,
        "target": target.dimension_vector,
        "kernel": kernel.dimension_vector,
        "kernel_end_dimension": 1,
        "lifting_rank_and_target_dimension": [int(rank), hom.dimension],
    }


def homogeneous_hom(source, target):
    """The proper summands are concentrated in one exterior degree at each vertex."""
    a, da = source
    b, db = target
    maps = [m.vertex_matrices for m in a.hom_basis_to(b)]
    groups = {}
    for v in da.keys() & db.keys():
        for i in range(a.dimension_vector[v]):
            for j in range(b.dimension_vector[v]):
                row = [sp.Rational(str(m[v][i][j])) for m in maps]
                if any(row):
                    groups.setdefault(db[v] - da[v], []).append(row)
    result = {deg: sp.Matrix(rows).rank() for deg, rows in groups.items()}
    require(sum(result.values()) == len(maps), "homogeneous Hom projections")
    return result


def cartan_evaluations(marks, kernel):
    projective = [label for label in marks if label != "J" and label[0] == 7]
    proper = [label for label in marks if label != "J" and label[0] != 7]
    labels = projective + proper + ["J", "K"]
    modules = [marks[label] for label in labels[:-1]] + [kernel]
    graded = [
        (
            marks[f, g],
            {v: (v - g) % 3 for v, n in enumerate(marks[f, g].dimension_vector) if n},
        )
        for f, g in proper
    ]
    extras = [
        (
            marks["J"],
            {
                v: 1 + (v - 3) % 3
                for v, n in enumerate(marks["J"].dimension_vector)
                if n
            },
        ),
        (kernel, {v: v % 3 for v in range(6)}),
    ]
    objects = graded + extras
    count = len(proper)
    hom = {
        (i, j): homogeneous_hom(a, b)
        for i, a in enumerate(objects)
        for j, b in enumerate(objects)
        if i >= count or j >= count
    }
    coordinate = projective + proper
    steps = [
        sum(step for i, step in enumerate(ARROW_STEPS) if face & (1 << i))
        for face in range(8)
    ]

    def matrix(t):
        # A coordinate map sends the top to a squarefree monomial
        # supported on the target and divisible by its free letters missing on the source.
        old = sp.Matrix(
            [
                [
                    sum(
                        t ** j.bit_count()
                        for j in range(8)
                        if not j & ~h
                        and not h & ~f & ~j
                        and (g - k - steps[j]) % 6 == 0
                    )
                    for h, k in coordinate
                ]
                for f, g in coordinate
            ]
        )
        upper = sp.Matrix(
            6,
            2,
            lambda v, j: extras[j][0].dimension_vector[v] * t ** extras[j][1].get(v, 0),
        )
        lower = sp.Matrix(
            2,
            6,
            lambda i, v: (
                extras[i][0].dimension_vector[v] * t ** (3 - extras[i][1].get(v, 0))
            ),
        )

        def value(i, j):
            return sum(t**deg * rank for deg, rank in hom[i, j].items())

        east = sp.Matrix(count, 2, lambda i, j: value(i, count + j))
        south = sp.Matrix(2, count, lambda i, j: value(count + i, j))
        se = sp.Matrix(2, 2, lambda i, j: value(count + i, count + j))
        return old.row_join(upper.col_join(east)).col_join(
            lower.row_join(south).row_join(se)
        )

    at_one = matrix(sp.Integer(1))
    require(
        at_one
        == sp.Matrix([[a.hom_dimension_to(b) for b in modules] for a in modules]),
        "full ordinary Hom matrix",
    )
    require(
        sum(at_one) == 1002 and sum(at_one[:-1, :-1]) == 683,
        "endomorphism algebra dimensions",
    )
    return labels, matrix(sp.Rational(2)), matrix(sp.Rational(1, 2))


def cartan_witnesses(labels, two, half, expected):
    records = []
    for transition, wanted in zip(
        [two.inv() * half.T, two.T.inv() * half], expected, strict=True
    ):
        witnesses = []
        for j in range(transition.cols):
            for i in range(transition.rows):
                x = transition[i, j]
                if int(sp.denom(x)).bit_count() != 1:
                    witnesses.append([labels[i], labels[j], str(x)])
                    break
        require({v[1] for v in witnesses} == wanted, "non-dyadic primitive columns")
        records.append(witnesses)
    return records


def run():
    marks = coordinate_marks()
    marks["J"] = marks[0, 2].first_syzygy()
    require(marks["J"].hom_dimension_to(marks["J"]) == 1, "J is an absolute brick")
    kernel, lifting = kernel_and_lifting(marks)
    all_labels, two, half = cartan_evaluations(marks, kernel)
    base_labels = all_labels[:-1]
    base_witnesses = cartan_witnesses(
        base_labels, two[:-1, :-1], half[:-1, :-1], BASE_BAD
    )
    repair_witnesses = cartan_witnesses(all_labels, two, half, REPAIR_BAD)
    dimensions = {}
    for side, bad in zip(("right", "opposite"), BASE_BAD, strict=True):
        side_marks = (
            marks if side == "right" else {k: m.dual() for k, m in marks.items()}
        )
        generator = list(side_marks.values())
        values = []
        for label in base_labels:
            if label in bad:
                values.append("infinity")
            elif label != "J" and label[0] == 7:
                values.append(0)
            else:
                values.append(finite_injective_pd(side_marks[label], generator))
        dimensions[side] = values
    require(dimensions["opposite"][-1] == 4, "opposite J degree")
    return {
        "field": "Q",
        "qpa_rust": importlib.metadata.version("qpa-rust"),
        "sympy": sp.__version__,
        "convention": "right modules, traversal-order paths, ordinary composition in End; label [free-letter bitmask,grade] with x=1,y=2,z=4",
        "removed": sorted(REMOVED),
        "witness_format": "[source row label, injective column label, reduced rational]; right side then opposite",
        "base": {
            "dimension": 683,
            "labels": base_labels,
            "injective_pds": dimensions,
            "cartan_witnesses_at_two": base_witnesses,
        },
        "repair": {
            "dimension": 1002,
            "right_J_injective_pd": 3,
            "approximating_map": lifting,
            "cartan_witnesses_at_two": repair_witnesses,
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--output", type=Path, help="write the reconstructed JSON certificate"
    )
    mode.add_argument(
        "--verify",
        type=Path,
        help="replay and compare with an existing JSON certificate",
    )
    args = parser.parse_args()
    data = json.loads(json.dumps(run()))
    if args.output:
        args.output.write_text(json.dumps(data, indent=2) + "\n")
    elif args.verify:
        require(
            data == json.loads(args.verify.read_text()),
            "saved certificate differs from reconstruction",
        )
        print(
            "Verified the 683-dimensional primitive lists and the 1002-dimensional repair."
        )
    else:
        print(json.dumps(data, indent=2))


if __name__ == "__main__":
    main()
