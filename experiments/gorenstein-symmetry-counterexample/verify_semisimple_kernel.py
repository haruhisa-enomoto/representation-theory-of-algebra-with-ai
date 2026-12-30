"""Check a rational nonsplit semisimple-kernel example and its two old Cartan null vectors."""

import argparse
from fractions import Fraction
from hashlib import sha256
from importlib.metadata import version
from itertools import combinations_with_replacement
import json
from pathlib import Path

import qpa
from sympy import Matrix, zeros


DATA = Path("data/gorenstein-symmetry-counterexample/schurian-hosts.json")
PRESENTATION = Path(
    "data/auslander-reiten-counterexample/arc-explicit-presentation.json"
)
HALF = [
    3,
    3,
    -13,
    19,
    -13,
    7,
    7,
    -9,
    7,
    -9,
    -20,
    12,
    -4,
    -4,
    12,
    -8,
    -8,
    8,
    -8,
    8,
    -19,
    13,
    -3,
    -3,
    13,
    -7,
    9,
    -7,
    9,
    -7,
    -12,
    4,
    4,
    -12,
    20,
    -8,
    8,
    -8,
    8,
    -8,
    16,
]


def covered_core(host, presentation, side):
    """Build the indicated fivefold covered diagonal in the source convention."""
    period = host["period"]
    weights = dict(
        zip(
            [a for _, _, a in presentation["arrows"]],
            host["arrow_weights_in_source_order"],
            strict=True,
        )
    )
    vertices = [
        f"{v}_{r}"
        for v in presentation["vertices"]
        if v.startswith(side.upper())
        for r in range(period)
    ]
    arrows = [
        (f"{t}_{r}", f"{s}_{(r + weights[a]) % period}", f"{a}_{r}")
        for s, t, a in presentation["arrows"]
        if a.startswith(side)
        for r in range(period)
    ]
    field = qpa.Field.rational()
    quiver = qpa.Quiver(vertices, arrows)
    path_algebra = qpa.PathAlgebra(field, quiver)
    relations = []
    for relation in presentation["internal_relations"]:
        if not relation[0][0][0].startswith(side):
            continue
        for residue in range(period):
            polynomial = path_algebra.zero()
            for word, coefficient in relation:
                current = residue
                lifted = []
                for arrow in reversed(word):
                    lifted.append(f"{arrow}_{current}")
                    current = (current + weights[arrow]) % period
                c = Fraction(coefficient)
                polynomial += path_algebra.element(quiver.path(lifted)).scale_left(
                    field.element(c.numerator, c.denominator)
                )
            relations.append(polynomial)
    algebra = path_algebra.quotient(relations)
    assert int(algebra.dimension()) == 950
    return algebra, vertices


def lower_syzygy_tops(host, presentation):
    """Dualize the paper-left lower cover, so native right modules now are paper-right."""
    algebra, vertices = covered_core(host, presentation, "l")
    opposite = algebra.opposite()
    simple = opposite.simple_modules()[vertices.index("L3_1")]
    first = simple.first_syzygy()
    tops = []
    for syzygy in (first, first.first_syzygy()):
        result = dict(zip(vertices, syzygy.top().dimension_vector, strict=True))
        tops.append({name: dim for name, dim in result.items() if dim})
    return tops


def upper_top_recurrence(host, presentation):
    algebra, vertices = covered_core(host, presentation, "u")
    syzygy = algebra.simple_modules()[vertices.index("U3_0")]
    target = vertices.index("U3_4")
    records = []
    for degree in range(21):
        multiplicity = int(syzygy.top().dimension_vector[target])
        dimension = sum(syzygy.dimension_vector)
        records.append(
            {"degree": degree, "dimension": dimension, "U3_4_top": multiplicity}
        )
        assert multiplicity == int(degree == 20)
        if degree < 20:
            syzygy = syzygy.first_syzygy()
    assert records[-1]["dimension"] == 1273
    return records


def short_integral_test(C):
    """Compare two integer null pairings and the binary row class at each label."""
    basis = {}

    def reduce_binary(row):
        for pivot in sorted(basis, reverse=True):
            if row & (1 << pivot):
                row ^= basis[pivot]
        return row

    for row in C.tolist():
        value = reduce_binary(sum((int(t) % 2) << i for i, t in enumerate(row)))
        if value:
            basis[value.bit_length() - 1] = value
    residues = [
        (
            reduce_binary(1 << i),
            HALF[i % 41] if i < 41 else 0,
            HALF[i % 41] if i >= 41 else 0,
        )
        for i in range(82)
        if i % 41 != 40
    ]
    checked = []
    for size in range(1, 4):
        count = 0
        for entries in combinations_with_replacement(residues, size):
            binary = sheet_zero = sheet_one = 0
            for v, x, y in entries:
                binary ^= v
                sheet_zero += x
                sheet_one += y
            assert binary or sheet_zero or sheet_one
            count += 1
        checked.append(count)
    return {"binary_rank": len(basis), "numbers_checked_in_lengths_1_to_3": checked}


def calculate():
    host = json.loads(DATA.read_text())["constructions"]["7708"]
    presentation = json.loads(PRESENTATION.read_text())
    base = Matrix(host["cartan"])
    assert len(base) == 41**2 and host["vertices"][40] == "marked"
    C = base.row_join(base.T).col_join(base.T.row_join(base))
    z = Matrix(HALF)
    left = z.col_join(zeros(41, 1))
    right = zeros(41, 1).col_join(z)
    for witness in (left, right):
        assert C * witness == zeros(82, 1)
        assert C.T * witness == zeros(82, 1)
    assert all(HALF)
    labels = [f"{sheet}/{v}" for sheet in range(2) for v in host["vertices"]]
    n = C.row(2) + C.row(6) - C.row(7)
    assert sum(n) == 1904 and min(n) == 0
    assert not any(n[i] for i in (40, 57, 76, 81))
    assert n[47] == 2 and labels[47] == "1/L1_1"
    assert labels[57] == "1/L3_1" and labels[76] == "1/U3_0"
    first_top, top = lower_syzygy_tops(host, presentation)
    assert first_top == {"L2_0": 1}
    assert host["core_fibres"]["upper_projective_socle_grade"] == 1
    assert labels[51] == "1/L2_0" and labels[80] == "1/U3_4"
    assert right[51] + right[80] == -28
    assert top == {"L1_1": 1, "L2_1": 1}
    return {
        "qpa-rust": version("qpa-rust"),
        "field": "Q",
        "source_files_sha256": {
            str(p): sha256(p.read_bytes()).hexdigest() for p in (DATA, PRESENTATION)
        },
        "labels": labels,
        "old_dimension": int(sum(C)),
        "small_regular_vectors": short_integral_test(C),
        "ordinary_cartan_right_null_vectors": [
            [int(t) for t in v] for v in (left, right)
        ],
        "old_multiplicities_of_semisimple_kernel": list(map(int, n)),
        "kernel_length": int(sum(n)),
        "upper_U3_0_syzygies": upper_top_recurrence(host, presentation),
        "lower_first_syzygy_top": first_top,
        "lower_second_syzygy_top": top,
        "partial_return_top_indices": [51, 80],
        "partial_return_top_null_pairing": int(right[51] + right[80]),
        "genuine_nonsplit_simple": labels[47],
        "simple_multiplicity": int(n[47]),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    args = parser.add_mutually_exclusive_group(required=True)
    args.add_argument("--output", type=Path)
    args.add_argument("--verify", type=Path)
    parameters = parser.parse_args()
    actual = calculate()
    if parameters.output:
        parameters.output.write_text(json.dumps(actual, indent=2) + "\n")
    else:
        recorded = json.loads(parameters.verify.read_text())
        if recorded != actual:
            raise ValueError(
                "The recorded certificate differs from the rational calculation."
            )
    print(
        "Kernel length",
        actual["kernel_length"],
        "with a nonsplit class at",
        actual["genuine_nonsplit_simple"],
    )
