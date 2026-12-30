"""Verify the graded Hom tables and the two Cartan tests for every phased repair."""

import argparse
import itertools
import json
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

import qpa


DEGREES = (-2, -1, 0, 1, 2)
LABELS = (
    "P0",
    "P1",
    "P2",
    "S",
    "E",
    "L0",
    "L1",
    "L2",
    "D0",
    "D1",
    "D2",
    "U0",
    "U1",
    "U2",
)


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


def marked_family(period):
    host, groups = algebra(period)
    projectives = host.indecomposable_projectives()

    @lru_cache(None)
    def marked(label, sheet):
        if label.startswith("P"):
            return projectives[3 * sheet + int(label[1])]
        if label in ("S", "E"):
            return point_module(host, groups, period, sheet, 1 if label == "S" else 2)
        if label.startswith("L"):
            return line_module(host, groups, period, sheet, int(label[1]))
        line = marked("L" + label[1], sheet)
        if label.startswith("D"):
            return line.first_syzygy()
        if label.startswith("U"):
            return line.injective_envelope().cokernel()
        raise ValueError(label)

    return marked


def phased_hom():
    lift = marked_family(5)
    base = marked_family(1)
    support = {}
    for name in LABELS:
        dims = lift(name, 0).dimension_vector
        support[name] = {
            str(d): [int(n) for n in dims[3 * (d % 5) : 3 * (d % 5) + 3]]
            for d in DEGREES
            if any(dims[3 * (d % 5) : 3 * (d % 5) + 3])
        }
        assert all(-1 <= int(d) <= 1 for d in support[name])
        assert [
            sum(row[i] for row in support[name].values()) for i in range(3)
        ] == list(base(name, 0).dimension_vector)
        for shift in range(1, 5):
            expected = dims[-3 * shift :] + dims[: -3 * shift]
            assert list(lift(name, shift).dimension_vector) == list(expected)

    hom = {}
    ordinary = {}
    for a in LABELS:
        hom[a], ordinary[a] = {}, {}
        for b in LABELS:
            coefficients = [
                int(lift(a, 0).hom_dimension_to(lift(b, -d % 5))) for d in DEGREES
            ]
            dimension = int(base(a, 0).hom_dimension_to(base(b, 0)))
            assert sum(coefficients) == dimension, (a, b, coefficients, dimension)
            for d, count in zip(DEGREES, coefficients):
                if count:
                    assert any(
                        int(s) + d == int(t) and any(x * y for x, y in zip(u, v))
                        for s, u in support[a].items()
                        for t, v in support[b].items()
                    )
            hom[a][b] = coefficients
            ordinary[a][b] = dimension

    return {
        "period": 5,
        "base_algebra_dimension": 30,
        "cover_algebra_dimension": 150,
        "degrees": list(DEGREES),
        "labels": list(LABELS),
        "source_support": support,
        "graded_hom": hom,
        "ordinary_hom": ordinary,
    }


def lattice_scan(hom, names):
    """Test both reciprocal Cartan containments for every subset of the nine optional labels."""
    from flint import fmpq, fmpq_mat

    names = list(names)
    assert len(names) == 14 and len(set(names)) == 14
    assert set(names) == set(hom)
    assert all(set(row) == set(names) for row in hom.values())
    assert all(len(hom[a][b]) == 5 for a in names for b in names)
    mandatory = names[:5]
    optional = names[5:]
    parameters = (2, 3, 5)
    full = {}
    for t in parameters:
        evaluations = []
        for q in (fmpq(t), fmpq(1, t)):
            weights = [q**degree for degree in range(-2, 3)]
            evaluations.append(
                [
                    [
                        sum(
                            weight * m
                            for weight, m in zip(weights, hom[a][b], strict=True)
                        )
                        for b in names
                    ]
                    for a in names
                ]
            )
        full[t] = evaluations

    def witness(transition, indices, prime):
        for column, primitive in enumerate(indices):
            for row, coordinate in enumerate(indices):
                value = transition[row, column]
                den = int(value.denominator)
                while den % prime == 0:
                    den //= prime
                if den > 1:
                    return [names[primitive], names[coordinate], str(value)]
        return None

    def new_counts():
        return {
            "singular": 0,
            "right_witness": 0,
            "opposite_witness": 0,
            "both_witnesses": 0,
            "neither_witness": 0,
        }

    def count_result(counts, right, opposite):
        counts["right_witness"] += int(right)
        counts["opposite_witness"] += int(opposite)
        counts["both_witnesses"] += int(right and opposite)
        counts["neither_witness"] += int(not right and not opposite)

    counts = {str(t): new_counts() for t in parameters}
    union = new_counts()
    passing = []
    subsets = []
    for mask in range(1 << len(optional)):
        indices = list(range(len(mandatory)))
        indices.extend(
            len(mandatory) + k for k in range(len(optional)) if mask & (1 << k)
        )
        has_right = has_opposite = False
        tested = 0
        records = {}
        for prime in parameters:
            x, y = [
                fmpq_mat([[matrix[i][j] for j in indices] for i in indices])
                for matrix in full[prime]
            ]
            x_singular, y_singular = not x.det(), not y.det()
            stat = counts[str(prime)]
            if x_singular or y_singular:
                stat["singular"] += 1
                records[str(prime)] = {
                    "singular_at_t": x_singular,
                    "singular_at_reciprocal": y_singular,
                }
                continue
            inverse = x.inv()
            right = witness(inverse * y.transpose(), indices, prime)
            opposite = witness(inverse.transpose() * y, indices, prime)
            records[str(prime)] = [right, opposite]
            tested += 1
            has_right |= right is not None
            has_opposite |= opposite is not None
            count_result(stat, right is not None, opposite is not None)
        if tested == 0:
            union["singular"] += 1
        else:
            count_result(union, has_right, has_opposite)
            if not has_right and not has_opposite:
                passing.append(mask)
        subsets.append({"mask": mask, "probes": records})
    return {
        "mandatory": mandatory,
        "optional_mask_bits": optional,
        "parameters": list(parameters),
        "probe_order": ["C(t)^-1 C(1/t)^T", "C(t)^-T C(1/t)"],
        "witness_fields": [
            "primitive_column",
            "projective_coordinate_row",
            "rational_coefficient",
        ],
        "counts_per_parameter": counts,
        "counts_across_parameters": union,
        "masks_without_a_witness_at_any_nonsingular_probe": passing,
        "subsets": subsets,
    }


def calculate():
    result = phased_hom()
    scan = lattice_scan(result["graded_hom"], LABELS)
    assert len(scan["subsets"]) == 512
    assert scan["counts_across_parameters"]["both_witnesses"] == 410
    assert scan["counts_across_parameters"]["neither_witness"] == 102
    assert scan["optional_mask_bits"] == [
        "L0",
        "L1",
        "L2",
        "D0",
        "D1",
        "D2",
        "U0",
        "U1",
        "U2",
    ]
    # A terminal interval of syzygies and the other unshifted bundles.
    terminal_triples = (7, 35, 49, 56)
    complete_positive_triple = 448
    finite_masks = {complete_positive_triple}
    for mask in range(512):
        unshifted = mask & 7
        positive = mask >> 6
        if positive & ~unshifted:
            continue
        if any((mask & triple) == triple for triple in terminal_triples):
            finite_masks.add(mask)
    assert sum(mask < 64 for mask in finite_masks) == 20
    assert finite_masks == set(scan["masks_without_a_witness_at_any_nonsingular_probe"])
    for prime, expected in [(2, (385, 0)), (3, (390, 20)), (5, (410, 0))]:
        count = scan["counts_per_parameter"][str(prime)]
        assert (count["both_witnesses"], count["singular"]) == expected
    result["cartan_convention"] = (
        "C_ij(t) = sum_d dim Hom^d(M_i,M_j) t^d, with e_i A e_j = Hom(M_i,M_j)"
    )
    result["regular_sides_in_probe_order"] = [
        "right regular injective dimension",
        "left regular injective dimension",
    ]
    result["lattice_scan"] = scan
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--output", type=Path)
    action.add_argument("--verify", type=Path)
    args = parser.parse_args()
    result = calculate()
    if args.output:
        args.output.write_text(json.dumps(result, separators=(",", ":")) + "\n")
    elif result != json.loads(args.verify.read_text()):
        raise ValueError("Recomputed certificate differs from the supplied record.")
    print("Verified 196 graded and ordinary Hom spaces and 512 label subsets.")
    print(
        "Both sides obstructed in 410 subsets; 102 have no witness at the three probes."
    )


if __name__ == "__main__":
    main()
