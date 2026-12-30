"""Verify the cyclically graded rational ARC witnesses with Schurian marked vertices."""

import argparse
from collections import defaultdict, deque
from fractions import Fraction
from hashlib import sha256
from importlib.metadata import version
import json
from pathlib import Path

import qpa
from sympy import QQ, Rational
from sympy.polys.matrices import DomainMatrix


PERIOD = 5
# Weights follow the arrow order in each identified source presentation.
SOURCES = {
    "5376": (
        "arc-5376",
        [
            1,
            0,
            1,
            0,
            1,
            1,
            0,
            0,
            1,
            1,
            1,
            2,
            4,
            1,
            0,
            4,
            0,
            3,
            1,
            0,
            2,
            1,
            4,
            1,
            1,
            0,
            4,
            4,
            1,
            2,
            2,
            1,
            0,
            4,
            4,
            0,
            2,
            0,
            3,
            0,
            3,
            3,
        ],
    ),
    "7708": (
        "arc-explicit",
        [
            4,
            0,
            4,
            0,
            4,
            4,
            0,
            0,
            4,
            4,
            4,
            3,
            1,
            4,
            0,
            2,
            3,
            1,
            4,
            0,
            0,
            1,
            4,
            4,
            4,
            0,
            3,
            3,
            4,
            1,
            1,
            4,
            0,
            4,
            1,
            1,
            0,
            3,
            0,
            2,
            0,
            2,
            2,
        ],
    ),
}
INPUTS = Path("data/auslander-reiten-counterexample")


def basis_degrees(witness, weights):
    """Give the upper marked generator degree zero and propagate along nonzero entries."""
    graph = defaultdict(list)
    for arrow in witness["arrow_matrices"]:
        source = arrow["quiver_source"]
        target = arrow["quiver_target"]
        w = weights[arrow["name"]]
        for row, column, value in arrow["entries"]:
            assert Fraction(value) != 0
            key, image = (target, column), (source, row)
            graph[key].append((image, w))
            graph[image].append((key, -w))
    start = ("U3", 1)
    degrees = {start: 0}
    queue = deque([start])
    while queue:
        key = queue.popleft()
        for image, difference in graph[key]:
            expected = (degrees[key] + difference) % PERIOD
            if image in degrees:
                assert degrees[image] == expected
            else:
                degrees[image] = expected
                queue.append(image)
    assert len(degrees) == sum(witness["dimension_vector"])
    return degrees


def lifted_witness(
    ring, vertex_degrees, witness, groups, weights, shift, period=PERIOD
):
    # Public matrices describe a left module. Native right arrows are reversed
    # and use the transposes. Label every lifted arrow by its right source grade.
    dimensions = [
        len(groups[vertex, (residue - shift) % period])
        for vertex, residue in vertex_degrees
    ]
    actions = []
    for arrow in witness["arrow_matrices"]:
        name = arrow["name"]
        source, target = arrow["quiver_source"], arrow["quiver_target"]
        w = weights[name]
        original_entries = {(i, j): Fraction(value) for i, j, value in arrow["entries"]}
        for residue in range(period):
            cols = groups[target, residue]
            rows = groups[source, (residue + w) % period]
            if cols and rows:
                matrix = [[original_entries.get((i, j), 0) for i in rows] for j in cols]
                if any(any(row) for row in matrix):
                    actions.append((f"{name}_{(residue + shift) % period}", matrix))
    return ring.module_from_matrices(dimensions, actions)


def check(label):
    prefix, values = SOURCES[label]
    paths = [INPUTS / f"{prefix}-{kind}.json" for kind in ("presentation", "witness")]
    presentation, witness = (json.loads(path.read_text()) for path in paths)
    arrows = presentation["arrows"]
    vertices = presentation["vertices"]
    assert witness["vertices"] == vertices
    weights = dict(zip((name for _, _, name in arrows), values, strict=True))
    relation_count = 0
    for relation in (
        presentation["internal_relations"] + presentation["connecting_relations"]
    ):
        degrees = {sum(weights[a] for a in word) % PERIOD for word, _ in relation}
        assert len(degrees) == 1
        relation_count += 1
    degrees = basis_degrees(witness, weights)
    groups = defaultdict(list)
    for (vertex, index), residue in sorted(degrees.items()):
        groups[vertex, residue].append(index)
    vertex_degrees = [
        (vertex, residue) for vertex in vertices for residue in range(PERIOD)
    ]
    names = {key: f"{key[0]}_{key[1]}" for key in vertex_degrees}
    opposite_arrows = [
        (
            names[target, residue],
            names[source, (residue + weights[name]) % PERIOD],
            f"{name}_{residue}",
        )
        for source, target, name in arrows
        for residue in range(PERIOD)
    ]
    quiver = qpa.Quiver([names[key] for key in vertex_degrees], opposite_arrows)
    # Morphisms between bound-quiver representations satisfy exactly the same
    # intertwining equations on arrows as morphisms over the free path algebra.
    ring = qpa.PathAlgebra(qpa.Field.rational(), quiver)
    lifts = [
        lifted_witness(ring, vertex_degrees, witness, groups, weights, shift)
        for shift in range(PERIOD)
    ]
    hom = [len(lifts[0].hom_basis_to(target)) for target in lifts]
    assert hom[0] == 1
    assert sum(hom) == {"5376": 15, "7708": 13}[label]
    result = {
        "input_sha256": {
            str(path): sha256(path.read_bytes()).hexdigest() for path in paths
        },
        "field": "Q",
        "period": PERIOD,
        "arrow_weights_in_source_order": values,
        "homogeneous_relation_count": relation_count,
        "basis_degrees_in_source_order": {
            v: [degrees[v, j] for j in range(1, d + 1)]
            for v, d in zip(vertices, witness["dimension_vector"], strict=True)
        },
        "occupied_vertex_grade_pairs": sum(bool(groups[key]) for key in vertex_degrees),
        "graded_Hom_to_shifts_0_through_4": hom,
        "dimension_of_cover": PERIOD * int(label),
        "dimension_of_witness": sum(witness["dimension_vector"]),
        "primitive_count_of_single_witness_endomorphism_algebra": len(vertex_degrees)
        + 1,
    }
    if label == "7708":
        result["dimension_of_single_witness_endomorphism_algebra"] = 39737
    return result


def ordinary_core(pres, side):
    names = [v for v in pres["vertices"] if v.startswith(side.upper())]
    arrows = [tuple(a) for a in pres["arrows"] if a[2].startswith(side)]
    quiver = qpa.Quiver(names, arrows)
    paths = qpa.PathAlgebra(qpa.Field.rational(), quiver)
    relations = []
    for relation in pres["internal_relations"]:
        if not relation[0][0][0].startswith(side):
            continue
        polynomial = paths.zero()
        for word, coefficient in relation:
            c = Fraction(coefficient)
            polynomial += paths.element(quiver.path(word)).scale_left(
                paths.field.element(c.numerator, c.denominator)
            )
        relations.append(polynomial)
    return paths.quotient(relations), names


def diagonal(label, pres, weights, side):
    algebra, names = ordinary_core(pres, side)
    counts = [[[0] * PERIOD for _ in names] for _ in names]
    for element in algebra.canonical_basis():
        [(path, _)] = element.representative.terms
        words = [a.name for a in path.walk]
        residue = sum(weights[a] for a in words) % PERIOD
        counts[names.index(path.source)][names.index(path.target)][residue] += 1
    rows = [[sum(entry) for entry in row] for row in counts]
    assert rows == [p.dimension_vector for p in algebra.indecomposable_projectives()]
    assert sum(map(sum, rows)) == {"7708": 190, "5376": 188}[label]
    return counts


def connecting(label, pres, weights):
    if label == "7708":
        path = INPUTS / "arc-connecting-quotient.json"
        data = json.loads(path.read_text())
        nodes, dims = data["graded_vertices"], data["graded_dimension_vector"]
        edges, actions = data["arrows"], data["arrow_actions"]
    else:
        path = INPUTS / "arc-super-connecting/F5000.json"
        data = json.loads(path.read_text())
        nodes, dims, actions = data["keys"], data["dimension_vector"], data["actions"]
        edges = [
            (s, t, int(side == "R"), int(a[1:]))
            for s, t, side, a, _ in data["arrow_info"]
        ]

    nodes = list(map(tuple, nodes))
    index = {key: i for i, key in enumerate(nodes)}
    graph = defaultdict(list)
    left_incoming = defaultdict(list)
    ends = {name: (int(s[1:]), int(t[1:])) for s, t, name in pres["arrows"]}
    for (s, t, side, ai), entries in zip(edges, actions, strict=True):
        if not entries:
            continue
        name = ("l" if side == 0 else "u") + str(ai)
        a, b = ends[name]
        if side == 0:
            assert (nodes[s][0], nodes[t][0]) == (b, a) and nodes[s][1] == nodes[t][1]
            if nodes[t][0] == 3:
                left_incoming[t].append((dims[s], entries))
        else:
            assert (nodes[s][1], nodes[t][1]) == (a, b) and nodes[s][0] == nodes[t][0]
        graph[s].append((t, weights[name]))
        graph[t].append((s, -weights[name]))

    degrees = {}
    queue = deque()
    for i, generator in enumerate(pres["connecting_generators"]):
        node = index[tuple(generator["node"])]
        degree = weights["b" + str(i)]
        assert degrees.setdefault(node, degree) == degree
        assert ends["b" + str(i)] == nodes[node][:2]
        queue.append(node)
    while queue:
        s = queue.popleft()
        for t, weight in graph[s]:
            new = (degrees[s] + weight) % PERIOD
            if t in degrees:
                assert new == degrees[t], (label, nodes[s], nodes[t], new, degrees[t])
            else:
                degrees[t] = new
                queue.append(t)
    assert set(degrees) == {s for s, d in enumerate(dims) if d}

    counts = [[[0] * PERIOD for _ in range(4)] for _ in range(4)]
    top = [[0] * PERIOD for _ in range(4)]
    for t, degree in degrees.items():
        left_vertex, right_vertex = nodes[t][:2]
        counts[left_vertex][right_vertex][degree] += dims[t]
        if left_vertex != 3:
            continue
        incoming = left_incoming[t]
        rows = sum(n for n, _ in incoming)
        sparse = defaultdict(dict)
        offset = 0
        for n, entries in incoming:
            for i, j, c in entries:
                sparse[offset + i][j] = QQ.convert(Rational(c))
            offset += n
        top[right_vertex][degree] += (
            dims[t] - DomainMatrix(dict(sparse), (rows, dims[t]), QQ).rank()
        )
    expected = {
        "7708": [
            [436, 412, 672, 276],
            [412, 340, 608, 284],
            [672, 608, 1024, 432],
            [276, 284, 432, 160],
        ],
        "5376": [
            [288, 288, 448, 176],
            [288, 288, 448, 176],
            [448, 448, 704, 272],
            [176, 176, 272, 104],
        ],
    }[label]
    assert [[sum(entry) for entry in row] for row in counts] == expected
    return counts, top


def old_corners(label):
    label = str(label)
    prefix, weight_list = SOURCES[label]
    pres = json.loads((INPUTS / (prefix + "-presentation.json")).read_text())
    weights = dict(
        zip((name for _, _, name in pres["arrows"]), weight_list, strict=True)
    )
    blocks = {side: diagonal(label, pres, weights, side) for side in ["l", "u"]}
    bridge, top = connecting(label, pres, weights)
    counts = [[[0] * PERIOD for _ in range(8)] for _ in range(8)]
    for i in range(4):
        for j in range(4):
            counts[i][j] = blocks["l"][i][j]
            counts[i + 4][j + 4] = blocks["u"][i][j]
            counts[i][j + 4] = bridge[i][j]
    assert sum(sum(map(sum, row)) for row in counts) == int(label)
    return {"vertices": pres["vertices"], "corner_counts": counts, "left_top_at_3": top}


def lifted_core(presentation, weights, side, period=PERIOD):
    vertices = [
        (v, k)
        for v in presentation["vertices"]
        if v.startswith(side.upper())
        for k in range(period)
    ]
    names = {k: f"{k[0]}_{k[1]}" for k in vertices}
    arrows = [
        (names[t, k], names[s, (k + weights[a]) % period], f"{a}_{k}")
        for s, t, a in presentation["arrows"]
        if a.startswith(side)
        for k in range(period)
    ]
    quiver = qpa.Quiver(list(names.values()), arrows)
    paths = qpa.PathAlgebra(qpa.Field.rational(), quiver)
    relations = []
    for relation in presentation["internal_relations"]:
        if not relation[0][0][0].startswith(side):
            continue
        for k in range(period):
            polynomial = paths.zero()
            for word, coeff in relation:
                degree = k
                lifted = []
                for a in reversed(word):
                    lifted.append(f"{a}_{degree}")
                    degree = (degree + weights[a]) % period
                c = Fraction(coeff)
                polynomial += paths.element(quiver.path(lifted)).scale_left(
                    paths.field.element(c.numerator, c.denominator)
                )
            relations.append(polynomial)
    return paths.quotient(relations), vertices


def projective_fibres(
    label, pres, witness, weights, groups, period=PERIOD, include_upper=True
):
    lower, lvertices = lifted_core(pres, weights, "l", period)
    size = {"5376": 188, "7708": 190}[label]
    assert int(lower.dimension()) == period * size
    actions = [a for a in witness["arrow_matrices"] if a["name"].startswith("l")]
    N = lifted_witness(
        lower, lvertices, {"arrow_matrices": actions}, groups, weights, 0, period
    )
    field = lower.field
    images = []
    for a in witness["arrow_matrices"]:
        if not a["name"].startswith("b") or not a["entries"]:
            continue
        assert a["quiver_target"] == "U3"
        vertex = (a["quiver_source"], weights[a["name"]])
        values = {i: Fraction(c) for i, _, c in a["entries"]}
        coordinates = []
        for u in lvertices:
            row = [values.get(i, 0) if u == vertex else 0 for i in groups[u]]
            coordinates.append([field.element(c.numerator, c.denominator) for c in row])
        images.append(N.element(coordinates))
    inclusion = N.subrepresentation_inclusion(images)
    V = inclusion.source
    Q = inclusion.cokernel()

    def simple_grade(module, vertices, name):
        dimensions = module.dimension_vector
        assert sum(dimensions) == 1 and vertices[dimensions.index(1)][0] == name
        return vertices[dimensions.index(1)][1]

    quotient_grade = simple_grade(Q.top(), lvertices, "L3")
    if include_upper:
        upper, uvertices = lifted_core(pres, weights, "u", period)
        assert int(upper.dimension()) == period * size
        upper_projective = upper.indecomposable_projectives()[
            uvertices.index(("U3", 0))
        ]
        upper_socle_grade = simple_grade(upper_projective.socle(), uvertices, "U3")
    source_grade = simple_grade(Q.first_syzygy(), lvertices, "L3")
    second = V.first_syzygy().first_syzygy()
    multiplicities = [
        n
        for n, (name, _) in zip(second.socle().dimension_vector, lvertices)
        if name == "L3"
    ]
    assert sum(multiplicities) == 1
    return {
        "quotient_generator_grade": quotient_grade,
        **(
            {"upper_projective_socle_grade": upper_socle_grade} if include_upper else {}
        ),
        "omega_Q_grade": source_grade,
        "omega2_V_marked_socle": multiplicities,
        "omega_Q_dimension_vector": Q.first_syzygy().dimension_vector,
        "omega2_V_dimension_vector": second.dimension_vector,
        "image_V_dimension": sum(V.dimension_vector),
    }


def full_cartan(label):
    prefix, values = SOURCES[label]
    pres, witness = [
        json.loads((INPUTS / f"{prefix}-{name}.json").read_text())
        for name in ("presentation", "witness")
    ]
    weights = dict(zip((a[2] for a in pres["arrows"]), values, strict=True))
    groups = defaultdict(list)
    for (v, i), k in sorted(basis_degrees(witness, weights).items()):
        groups[v, k].append(i)
    record = old_corners(label)
    counts = record["corner_counts"]
    top = record["left_top_at_3"]
    fibres = projective_fibres(label, pres, witness, weights, groups)
    qgrade = fibres["quotient_generator_grade"]
    upper_socle = fibres["upper_projective_socle_grade"]
    labels = [(i, k) for i in range(8) for k in range(PERIOD)]
    C = []
    for i, r in labels:
        row = [counts[i][j][(r - s) % PERIOD] for j, s in labels]
        row.append(len(groups[pres["vertices"][i], r]))
        C.append(row)
    last = []
    for i, r in labels:
        degree = (qgrade - r) % PERIOD
        value = counts[3][i][degree]
        if i < 4:
            value -= int(i == 3 and degree == 0)
        else:
            value -= top[i - 4][degree]
            value += int(i == 7 and (upper_socle + r) % PERIOD == 0)
        assert value >= 0
        last.append(value)
    C.append(last + [1])
    dim = sum(map(sum, C))
    if label == "7708":
        assert [sum(last[i * 5 : i * 5 + 5]) for i in range(8)] == [
            6,
            2,
            8,
            5,
            256,
            256,
            400,
            153,
        ]
        assert dim == 39737
    return {
        "vertices": [f"{pres['vertices'][i]}_{r}" for i, r in labels] + ["marked"],
        "convention": "C_ij=dim e_i L e_j=dim Hom_B(G_i,G_j), original left-module convention",
        "cartan": C,
        "dimension": dim,
        "core_fibres": fibres,
        "ungraded_Hom_from_witness_to_original_projectives": [
            sum(last[i * 5 : i * 5 + 5]) for i in range(8)
        ],
        "left_top_at_3": top,
    }


def universal_character_basis(presentation, witness):
    """Compute all integral degree constraints and a rational character basis."""
    from flint import fmpz_mat
    from math import gcd

    names = [a for _, _, a in presentation["arrows"]]
    arrow_index = {a: i for i, a in enumerate(names)}
    coordinates = [
        (v, i)
        for v, dim in zip(witness["vertices"], witness["dimension_vector"], strict=True)
        for i in range(1, dim + 1)
    ]
    coordinate_index = {v: len(names) + i for i, v in enumerate(coordinates)}
    width = len(names) + len(coordinates)
    rows = set()

    def add_equation(terms):
        row = [0] * width
        for index, coefficient in terms:
            row[index] += coefficient
        if any(row):
            rows.add(tuple(row))

    for relation in (
        presentation["internal_relations"] + presentation["connecting_relations"]
    ):
        first_word = relation[0][0]
        for word, _ in relation[1:]:
            add_equation(
                [(arrow_index[a], 1) for a in word]
                + [(arrow_index[a], -1) for a in first_word]
            )
    for action in witness["arrow_matrices"]:
        source, target = action["quiver_source"], action["quiver_target"]
        for i, j, value in action["entries"]:
            assert Fraction(value) != 0
            add_equation(
                [
                    (coordinate_index[source, i], 1),
                    (coordinate_index[target, j], -1),
                    (arrow_index[action["name"]], -1),
                ]
            )
    for vertex, i in coordinates:
        if i == 1:
            add_equation([(coordinate_index[vertex, i], 1)])

    matrix = fmpz_mat(sorted(rows))
    smith = matrix.snf()
    invariants = [
        int(smith[i, i]) for i in range(min(matrix.nrows(), width)) if smith[i, i] != 0
    ]
    assert all(entry == 1 for entry in invariants)
    kernel, nullity = matrix.nullspace()
    assert nullity == width - len(invariants) == 5
    assert (matrix * kernel).is_zero()
    characters = []
    for column in range(nullity):
        vector = [int(kernel[i, column]) for i in range(width)]
        divisor = gcd(*vector)
        vector = [weight // divisor for weight in vector]
        # Use the same negative last nonzero coordinate for both presentations.
        if next(value for value in reversed(vector) if value) > 0:
            vector = [-value for value in vector]
        characters.append(
            (
                dict(zip(names, vector[: len(names)], strict=True)),
                dict(zip(coordinates, vector[len(names) :], strict=True)),
            )
        )
    dimensions = {
        "equations": len(rows),
        "generators": width,
        "smith_unit_factors": len(invariants),
        "free_rank": nullity,
        "torsion_invariants": [],
    }
    return dimensions, characters


def verify_universal_grading(label):
    prefix = SOURCES[label][0]
    paths = [INPUTS / f"{prefix}-{kind}.json" for kind in ("presentation", "witness")]
    presentation, witness = [json.loads(path.read_text()) for path in paths]
    dimensions, characters = universal_character_basis(presentation, witness)
    lower, _ = ordinary_core(presentation, "l")
    words = []
    for element in lower.canonical_basis():
        [(path, _)] = element.representative.terms
        words.append([arrow.name for arrow in path.walk])
    assert len(words) == {"5376": 188, "7708": 190}[label]

    results = []
    for weights, coordinates in characters:
        bounds = [sum(weights[arrow] for arrow in word) for word in words]
        lower_coordinates = [
            value
            for (vertex, _), value in coordinates.items()
            if vertex.startswith("L")
        ]
        lo = min(lower_coordinates) + 2 * min(bounds)
        hi = max(lower_coordinates) + 2 * max(bounds)
        period = hi - lo + 1
        result = {
            "arrow_weights_in_presentation_order": list(weights.values()),
            "lower_normal_path_bounds": [min(bounds), max(bounds)],
            "lower_witness_bounds": [min(lower_coordinates), max(lower_coordinates)],
            "syzygy_degree_interval": [lo, hi],
        }
        if lo == hi:
            assert lo == 0
            result.update({"omega_Q_degree": 0, "omega2_V_marked_socle_degree": 0})
        else:
            residues = {a: degree % period for a, degree in weights.items()}
            groups = defaultdict(list)
            for (vertex, index), degree in coordinates.items():
                groups[vertex, degree % period].append(index)
            fibre = projective_fibres(
                label,
                presentation,
                witness,
                residues,
                groups,
                period=period,
                include_upper=False,
            )
            source = fibre["omega_Q_grade"]
            target = fibre["omega2_V_marked_socle"].index(1)
            assert source == target
            result.update(
                {
                    "cyclic_test_period": period,
                    "omega_Q_degree": lo + (source - lo) % period,
                    "omega2_V_marked_socle_degree": lo + (target - lo) % period,
                }
            )
        results.append(result)
    assert sum(entry["syzygy_degree_interval"] != [0, 0] for entry in results) == 2
    return {
        "input_sha256": {
            str(path): sha256(path.read_bytes()).hexdigest() for path in paths
        },
        "integral_presentation": dimensions,
        "characters": results,
        "negative_Tate_line_character": [
            entry["omega2_V_marked_socle_degree"] - entry["omega_Q_degree"]
            for entry in results
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--universal-grading",
        action="store_true",
        help="verify abelian degrees of the negative Tate line (requires python-flint)",
    )
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--output", type=Path)
    mode.add_argument("--verify", type=Path)
    args = parser.parse_args()
    record = {"qpa-rust": version("qpa-rust"), "constructions": {}}
    if args.universal_grading:
        record["python-flint"] = version("python-flint")
        record["coefficient_field"] = "Q"
        record["convention"] = (
            "Left modules; arrow degrees are source-coordinate minus target-coordinate. First coordinate at each occupied vertex has degree zero."
        )
    for label in SOURCES:
        if args.universal_grading:
            record["constructions"][label] = verify_universal_grading(label)
            continue
        transport = check(label)
        host = full_cartan(label)
        path = (
            INPUTS
            / {
                "7708": "arc-connecting-quotient.json",
                "5376": "arc-super-connecting/F5000.json",
            }[label]
        )
        transport["input_sha256"][str(path)] = sha256(path.read_bytes()).hexdigest()
        transport["dimension_of_single_witness_endomorphism_algebra"] = host[
            "dimension"
        ]
        record["constructions"][label] = {**transport, **host}
    if args.output:
        args.output.write_text(json.dumps(record, indent=2) + "\n")
    elif record != json.loads(args.verify.read_text()):
        raise ValueError("The recomputed Schurian host differs from the certificate.")
    for label, result in record["constructions"].items():
        if args.universal_grading:
            print(
                label,
                "Smith presentation",
                result["integral_presentation"],
                "Tate degree",
                result["negative_Tate_line_character"],
            )
            continue
        print(
            label,
            "graded Hom dimensions",
            result["graded_Hom_to_shifts_0_through_4"],
            "Cartan sum",
            result["dimension"],
        )


if __name__ == "__main__":
    main()
