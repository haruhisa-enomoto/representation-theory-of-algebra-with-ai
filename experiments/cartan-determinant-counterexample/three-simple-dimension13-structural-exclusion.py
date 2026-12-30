#!/usr/bin/env python3
"""Enumerate and structurally prune the irreducible three-simple dimension-13 frontier."""

from __future__ import annotations

import argparse
import collections
import hashlib
import itertools
import json
import sys
from pathlib import Path

import sympy
from sympy import Eq, Matrix, ilcm, symbols
from sympy.solvers.simplex import InfeasibleLPError, lpmin


PERMUTATIONS = tuple(itertools.permutations(range(3)))
DIMENSION = 13
RADICAL_DIMENSION = DIMENSION - 3
MAX_NONZERO_PATH_LENGTH = RADICAL_DIMENSION
SCRIPT_RELATIVE_PATH = Path(
    "experiments/cartan-determinant-counterexample/"
    "three-simple-dimension13-structural-exclusion.py"
)
OUTPUT_RELATIVE_PATH = Path(
    "data/cartan-determinant-counterexample/"
    "three-simple-dimension13-structural-exclusion.json"
)

EXPECTED_LABELED_COUNTS = {
    "cartan_compositions": 43758,
    "det_minus_one_labeled_cartans": 1362,
    "strongly_connected_labeled_pairs": 20370,
    "nonnegative_syzygy_labeled_pairs": 5802,
    "j3_capacity_labeled_pairs": 1764,
}
EXPECTED_PAIR_ORBITS = 148
EXPECTED_CARTAN_ORBITS = 31
EXPECTED_ARROW_COUNTS = {4: 2, 5: 46, 6: 76, 7: 24}
EXPECTED_ORBIT_SIZES = {6: 2, 12: 146}
EXPECTED_CLASSIFICATIONS = {
    "excluded_pure_self_second_syzygy": 49,
    "excluded_claim19_radical_support": 24,
    "excluded_support_forced_positive_grading": 60,
    "survives_current_structural_filters": 15,
}
EXPECTED_FILTER_OVERLAPS = {
    (False, False, False): 15,
    (False, False, True): 60,
    (False, True, True): 24,
    (True, False, False): 4,
    (True, False, True): 34,
    (True, True, True): 11,
}
EXPECTED_SURVIVORS = [24, 26, 27, 32, 33, 43, 48, 61, 62, 75, 76, 79, 88, 143, 144]


def determinant(matrix):
    a, b, c = matrix[0]
    d, e, f = matrix[1]
    g, h, i = matrix[2]
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def compositions(total, length, prefix=()):
    if length == 1:
        yield prefix + (total,)
        return
    for value in range(total + 1):
        yield from compositions(total - value, length - 1, prefix + (value,))


def strongly_connected(matrix):
    for adjacency in (matrix, tuple(zip(*matrix))):
        seen = {0}
        stack = [0]
        while stack:
            source = stack.pop()
            for target, multiplicity in enumerate(adjacency[source]):
                if multiplicity and target not in seen:
                    seen.add(target)
                    stack.append(target)
        if len(seen) != 3:
            return False
    return True


def transform(cartan, arrows, permutation, opposite):
    transformed_cartan = tuple(
        tuple(cartan[permutation[i]][permutation[j]] for j in range(3))
        for i in range(3)
    )
    transformed_arrows = tuple(
        tuple(arrows[permutation[i]][permutation[j]] for j in range(3))
        for i in range(3)
    )
    if opposite:
        transformed_cartan = tuple(map(tuple, zip(*transformed_cartan)))
        transformed_arrows = tuple(map(tuple, zip(*transformed_arrows)))
    return transformed_cartan, transformed_arrows


def canonical_pair(cartan, arrows):
    return min(
        transform(cartan, arrows, permutation, opposite)
        for permutation in PERMUTATIONS
        for opposite in (False, True)
    )


def canonical_cartan(cartan):
    dummy = ((0, 0, 0),) * 3
    return min(
        transform(cartan, dummy, permutation, opposite)[0]
        for permutation in PERMUTATIONS
        for opposite in (False, True)
    )


def orbit_size(cartan, arrows):
    return len(
        {
            transform(cartan, arrows, permutation, opposite)
            for permutation in PERMUTATIONS
            for opposite in (False, True)
        }
    )


def euler_matrix(cartan):
    assert determinant(cartan) == -1
    answer = []
    for i in range(3):
        row = []
        for j in range(3):
            rows = [index for index in range(3) if index != i]
            columns = [index for index in range(3) if index != j]
            minor = (
                cartan[rows[0]][columns[0]] * cartan[rows[1]][columns[1]]
                - cartan[rows[0]][columns[1]] * cartan[rows[1]][columns[0]]
            )
            row.append(((-1) ** (i + j)) * minor // -1)
        answer.append(tuple(row))
    return tuple(answer)


def second_syzygies(cartan, arrows):
    algebra = []
    opposite = []
    for simple in range(3):
        algebra.append(
            tuple(
                int(k == simple)
                - cartan[k][simple]
                + sum(arrows[simple][j] * cartan[k][j] for j in range(3))
                for k in range(3)
            )
        )
        opposite.append(
            tuple(
                int(k == simple)
                - cartan[simple][k]
                + sum(arrows[j][simple] * cartan[j][k] for j in range(3))
                for k in range(3)
            )
        )
    return tuple(algebra), tuple(opposite)


def radical_square_corners(cartan, arrows):
    # Cartan rows are targets and columns are sources. Arrow rows are sources.
    return tuple(
        tuple(
            cartan[target][source]
            - int(target == source)
            - arrows[source][target]
            for source in range(3)
        )
        for target in range(3)
    )


def arrow_matrices(cartan):
    positions = tuple((i, j) for i in range(3) for j in range(3) if i != j)
    capacities = tuple(cartan[target][source] for source, target in positions)
    for values in itertools.product(*(range(capacity + 1) for capacity in capacities)):
        matrix = [[0] * 3 for _ in range(3)]
        for (source, target), value in zip(positions, values, strict=True):
            matrix[source][target] = value
        matrix = tuple(map(tuple, matrix))
        if strongly_connected(matrix):
            yield matrix


def walks(arrows, length):
    partial = [(vertex,) for vertex in range(3)]
    for _ in range(length):
        partial = [
            (*walk, target)
            for walk in partial
            for target in range(3)
            if arrows[walk[-1]][target]
        ]
    return tuple(partial)


def support_compatible_walks(arrows, radical_square, length):
    return tuple(
        walk
        for walk in walks(arrows, length)
        if all(
            radical_square[walk[end]][walk[start]] > 0
            for start in range(len(walk))
            for end in range(start + 2, len(walk))
        )
    )


def has_length_three_capacity(cartan, arrows):
    return bool(
        support_compatible_walks(arrows, radical_square_corners(cartan, arrows), 3)
    )


def parallel_path_gap(arrows):
    # Boolean adjacency powers are eventually periodic. Two copies of the
    # eventual period capture both within-period and wraparound gaps exactly.
    lengths = collections.defaultdict(set)
    current = tuple(tuple(bool(value) for value in row) for row in arrows)
    seen = {}
    length = 1
    while current not in seen:
        seen[current] = length
        if length >= 2:
            for source in range(3):
                for target in range(3):
                    if current[source][target]:
                        lengths[(source, target)].add(length)
        current = tuple(
            tuple(
                any(
                    current[source][middle] and arrows[middle][target]
                    for middle in range(3)
                )
                for target in range(3)
            )
            for source in range(3)
        )
        length += 1
    period = length - seen[current]
    for _ in range(period):
        for source in range(3):
            for target in range(3):
                if current[source][target]:
                    lengths[(source, target)].add(length)
        current = tuple(
            tuple(
                any(
                    current[source][middle] and arrows[middle][target]
                    for middle in range(3)
                )
                for target in range(3)
            )
            for source in range(3)
        )
        length += 1
    gaps = [
        right - left
        for values in lengths.values()
        for left, right in itertools.combinations(sorted(values), 2)
    ]
    answer = min(gaps)
    assert 1 <= answer <= 3
    return answer


def pure_self_syzygies(algebra, opposite):
    answer = []
    for side, vectors in (("algebra", algebra), ("opposite", opposite)):
        for simple, vector in enumerate(vectors):
            if vector[simple] > 0 and sum(vector) == vector[simple]:
                answer.append(
                    {"side": side, "simple": simple, "multiplicity": vector[simple]}
                )
    return answer


def edge_types(arrows):
    return tuple(
        (source, target)
        for source in range(3)
        for target in range(3)
        if arrows[source][target]
    )


def path_vector(path, edges):
    positions = {edge: index for index, edge in enumerate(edges)}
    vector = [0] * len(edges)
    for source, target in zip(path, path[1:]):
        vector[positions[(source, target)]] += 1
    return tuple(vector)


def supported_path_vectors(arrows, radical_square):
    edges = edge_types(arrows)
    grouped = collections.defaultdict(list)
    path_count_by_length = collections.Counter()
    for length in range(2, MAX_NONZERO_PATH_LENGTH + 1):
        paths = support_compatible_walks(arrows, radical_square, length)
        path_count_by_length[length] = len(paths)
        for path in paths:
            grouped[(path[0], path[-1])].append(path_vector(path, edges))
    return edges, grouped, path_count_by_length


def independent_weight_equations(grouped, number_of_edges):
    raw_equations = []
    for vectors in grouped.values():
        anchor = vectors[0]
        for vector in vectors[1:]:
            difference = tuple(a - b for a, b in zip(vector, anchor, strict=True))
            if any(difference):
                raw_equations.append(difference)
    if not raw_equations:
        return raw_equations, []
    reduced, _ = Matrix(raw_equations).rref()
    equations = [
        tuple(reduced[row, column] for column in range(number_of_edges))
        for row in range(reduced.rows)
        if any(reduced[row, column] for column in range(number_of_edges))
    ]
    return raw_equations, equations


def support_forced_positive_weights(arrows, radical_square):
    """Return an exact sufficient universal positive-grading certificate."""
    edges, grouped, path_count_by_length = supported_path_vectors(
        arrows, radical_square
    )
    raw_equations, equations = independent_weight_equations(grouped, len(edges))
    variables = symbols(f"w0:{len(edges)}")
    constraints = [variable >= 1 for variable in variables]
    constraints.extend(
        Eq(
            sum(
                coefficient * variable
                for coefficient, variable in zip(row, variables, strict=True)
            ),
            0,
        )
        for row in equations
    )
    try:
        _, solution = lpmin(sum(variables), constraints)
    except InfeasibleLPError:
        return None

    rational_weights = [solution.get(variable, variable) for variable in variables]
    assert all(weight.is_Rational for weight in rational_weights)
    denominator = 1
    for weight in rational_weights:
        denominator = ilcm(denominator, int(weight.q))
    weights = tuple(int(weight * denominator) for weight in rational_weights)
    assert min(weights) > 0

    corner_weights = {}
    for corner, vectors in grouped.items():
        values = {
            sum(
                entry * weight
                for entry, weight in zip(vector, weights, strict=True)
            )
            for vector in vectors
        }
        assert len(values) == 1
        corner_weights[f"{corner[0]}->{corner[1]}"] = values.pop()

    return {
        "edge_type_weights": {
            f"{source}->{target}": weight
            for (source, target), weight in zip(edges, weights, strict=True)
        },
        "corner_weights_for_support_compatible_paths": corner_weights,
        "support_compatible_path_count_by_length": dict(path_count_by_length),
        "raw_weight_equations": len(raw_equations),
        "independent_weight_equations": len(equations),
    }


def verify_positive_weight_certificate(arrows, radical_square, certificate):
    edges, grouped, path_count_by_length = supported_path_vectors(
        arrows, radical_square
    )
    raw_equations, equations = independent_weight_equations(grouped, len(edges))
    expected_keys = {f"{source}->{target}" for source, target in edges}
    assert set(certificate["edge_type_weights"]) == expected_keys
    weights = tuple(
        certificate["edge_type_weights"][f"{source}->{target}"]
        for source, target in edges
    )
    assert all(isinstance(weight, int) and weight > 0 for weight in weights)
    assert certificate["support_compatible_path_count_by_length"] == dict(
        path_count_by_length
    )
    assert certificate["raw_weight_equations"] == len(raw_equations)
    assert certificate["independent_weight_equations"] == len(equations)

    corner_weights = {}
    for corner, vectors in grouped.items():
        values = {
            sum(
                entry * weight
                for entry, weight in zip(vector, weights, strict=True)
            )
            for vector in vectors
        }
        assert len(values) == 1
        corner_weights[f"{corner[0]}->{corner[1]}"] = values.pop()
    assert certificate["corner_weights_for_support_compatible_paths"] == corner_weights


def enumerate_frontier():
    counters = collections.Counter()
    representatives = set()
    for values in compositions(DIMENSION - 3, 9):
        counters["cartan_compositions"] += 1
        cartan = [list(values[3 * i : 3 * i + 3]) for i in range(3)]
        for i in range(3):
            cartan[i][i] += 1
        cartan = tuple(map(tuple, cartan))
        if determinant(cartan) != -1:
            continue
        counters["det_minus_one_labeled_cartans"] += 1
        for arrows in arrow_matrices(cartan):
            counters["strongly_connected_labeled_pairs"] += 1
            algebra, opposite = second_syzygies(cartan, arrows)
            if any(min(vector) < 0 for vector in (*algebra, *opposite)):
                continue
            counters["nonnegative_syzygy_labeled_pairs"] += 1
            if not has_length_three_capacity(cartan, arrows):
                continue
            counters["j3_capacity_labeled_pairs"] += 1
            representatives.add(canonical_pair(cartan, arrows))
    return counters, sorted(representatives)


def analyze_rows(representatives):
    output = []
    for pair_index, (cartan, arrows) in enumerate(representatives):
        algebra, opposite = second_syzygies(cartan, arrows)
        radical_square = radical_square_corners(cartan, arrows)
        pure = pure_self_syzygies(algebra, opposite)
        gap = parallel_path_gap(arrows)
        required_power = gap + 2
        supported_required = support_compatible_walks(
            arrows, radical_square, required_power
        )
        support_contradiction = not supported_required
        grading = support_forced_positive_weights(arrows, radical_square)

        if pure:
            classification = "excluded_pure_self_second_syzygy"
        elif support_contradiction:
            classification = "excluded_claim19_radical_support"
        elif grading is not None:
            classification = "excluded_support_forced_positive_grading"
        else:
            classification = "survives_current_structural_filters"

        output.append(
            {
                "pair_index": pair_index,
                "cartan": cartan,
                "cartan_orbit_representative": canonical_cartan(cartan),
                "arrow_multiplicities_rows_are_sources": arrows,
                "arrow_count": sum(map(sum, arrows)),
                "arrow_type_count": len(edge_types(arrows)),
                "euler_matrix_c_inverse_transpose": euler_matrix(cartan),
                "left_second_syzygy_dimensions": algebra,
                "right_second_syzygy_dimensions": opposite,
                "pure_self_second_syzygies": pure,
                "radical_square_corner_dimensions_rows_are_targets": radical_square,
                "parallel_path_gap_delta_2": gap,
                "claim19_required_nonzero_radical_power": required_power,
                "support_compatible_walks_at_required_power": supported_required,
                "claim19_radical_support_contradiction": support_contradiction,
                "support_forced_positive_grading_certificate": grading,
                "classification": classification,
            }
        )
    return output


def validate_complete_run(counters, representatives, rows):
    assert dict(counters) == EXPECTED_LABELED_COUNTS
    assert len(representatives) == EXPECTED_PAIR_ORBITS
    assert len(rows) == EXPECTED_PAIR_ORBITS
    assert representatives == sorted(set(representatives))

    cartan_orbits = {canonical_cartan(cartan) for cartan, _ in representatives}
    assert len(cartan_orbits) == EXPECTED_CARTAN_ORBITS
    arrow_counts = collections.Counter(row["arrow_count"] for row in rows)
    assert dict(arrow_counts) == EXPECTED_ARROW_COUNTS
    orbit_sizes = collections.Counter(
        orbit_size(cartan, arrows) for cartan, arrows in representatives
    )
    assert dict(orbit_sizes) == EXPECTED_ORBIT_SIZES
    assert sum(size * count for size, count in orbit_sizes.items()) == counters[
        "j3_capacity_labeled_pairs"
    ]

    classifications = collections.Counter(row["classification"] for row in rows)
    assert dict(classifications) == EXPECTED_CLASSIFICATIONS
    overlaps = collections.Counter(
        (
            bool(row["pure_self_second_syzygies"]),
            row["claim19_radical_support_contradiction"],
            row["support_forced_positive_grading_certificate"] is not None,
        )
        for row in rows
    )
    assert dict(overlaps) == EXPECTED_FILTER_OVERLAPS
    survivors = [
        row["pair_index"]
        for row in rows
        if row["classification"] == "survives_current_structural_filters"
    ]
    assert survivors == EXPECTED_SURVIVORS

    for pair_index, ((cartan, arrows), row) in enumerate(zip(representatives, rows, strict=True)):
        assert row["pair_index"] == pair_index
        assert (cartan, arrows) == canonical_pair(cartan, arrows)
        assert determinant(cartan) == -1
        assert strongly_connected(arrows)
        assert has_length_three_capacity(cartan, arrows)
        assert tuple(map(tuple, row["cartan"])) == cartan
        assert tuple(map(tuple, row["arrow_multiplicities_rows_are_sources"])) == arrows
        assert tuple(map(tuple, row["cartan_orbit_representative"])) == canonical_cartan(
            cartan
        )
        assert row["arrow_count"] == sum(map(sum, arrows))
        assert row["arrow_type_count"] == len(edge_types(arrows))
        assert tuple(
            map(tuple, row["euler_matrix_c_inverse_transpose"])
        ) == euler_matrix(cartan)

        algebra, opposite = second_syzygies(cartan, arrows)
        assert all(min(vector) >= 0 for vector in (*algebra, *opposite))
        assert tuple(map(tuple, row["left_second_syzygy_dimensions"])) == algebra
        assert tuple(map(tuple, row["right_second_syzygy_dimensions"])) == opposite
        pure = pure_self_syzygies(algebra, opposite)
        assert row["pure_self_second_syzygies"] == pure

        radical_square = radical_square_corners(cartan, arrows)
        assert tuple(
            map(tuple, row["radical_square_corner_dimensions_rows_are_targets"])
        ) == radical_square
        gap = parallel_path_gap(arrows)
        assert row["parallel_path_gap_delta_2"] == gap
        assert row["claim19_required_nonzero_radical_power"] == gap + 2
        supported_required = support_compatible_walks(arrows, radical_square, gap + 2)
        assert tuple(
            tuple(walk) for walk in row["support_compatible_walks_at_required_power"]
        ) == supported_required
        support_contradiction = not supported_required
        assert row["claim19_radical_support_contradiction"] == support_contradiction

        grading = row["support_forced_positive_grading_certificate"]
        if grading is not None:
            verify_positive_weight_certificate(arrows, radical_square, grading)
        if pure:
            expected_classification = "excluded_pure_self_second_syzygy"
        elif support_contradiction:
            expected_classification = "excluded_claim19_radical_support"
        elif grading is not None:
            expected_classification = "excluded_support_forced_positive_grading"
        else:
            expected_classification = "survives_current_structural_filters"
        assert row["classification"] == expected_classification

    assert sum(
        row["support_forced_positive_grading_certificate"] is not None for row in rows
    ) == 129
    assert sum(bool(row["pure_self_second_syzygies"]) for row in rows) == 49
    assert sum(row["claim19_radical_support_contradiction"] for row in rows) == 35

    return cartan_orbits, arrow_counts, orbit_sizes, classifications, overlaps, survivors


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    counters, representatives = enumerate_frontier()
    rows = analyze_rows(representatives)
    (
        cartan_orbits,
        arrow_counts,
        orbit_sizes,
        classifications,
        overlaps,
        survivors,
    ) = validate_complete_run(counters, representatives, rows)

    script_path = Path(__file__).resolve()
    result = {
        "schema": "cartan-three-simple-dimension13-structural-frontier-v1",
        "status": "exact necessary enumeration plus proved/agent structural filters",
        "scope": {
            "dimension": DIMENSION,
            "split_basic_simples": 3,
            "cartan_determinant": -1,
            "ordinary_quiver": "loopless and strongly connected",
            "equivalence": "simultaneous vertex relabeling and opposite algebra",
            "necessary_filters": [
                "left and right second-syzygy vectors nonnegative",
                "radical-corner support permits a nonzero length-three path",
            ],
            "irreducible_scope_note": (
                "At dimension 13 strong connectivity is a reduction to the new "
                "three-simple irreducible frontier, not an exhaustion of reducible "
                "three-simple algebras: a reducible case can contain a dimension-12 "
                "two-simple determinant-minus-one diagonal block."
            ),
        },
        "labeled_enumeration_counts": dict(counters),
        "pair_orbits": len(rows),
        "cartan_orbits": len(cartan_orbits),
        "cartan_orbit_representatives": sorted(cartan_orbits),
        "pair_orbits_by_arrow_count": dict(sorted(arrow_counts.items())),
        "pair_orbit_size_distribution": dict(sorted(orbit_sizes.items())),
        "classification_counts": dict(classifications),
        "filter_overlap_counts": [
            {
                "pure_self_second_syzygy": flags[0],
                "claim19_radical_support_contradiction": flags[1],
                "support_forced_positive_grading": flags[2],
                "pair_orbits": count,
            }
            for flags, count in sorted(overlaps.items())
        ],
        "surviving_pair_indices": survivors,
        "rows": rows,
        "proof_notes": {
            "pure_self": (
                "If Omega^2(S_i)=S_i^m with m>0, strong connectivity makes "
                "S_i nonprojective and projective dimension infinite."
            ),
            "radical_support": (
                "H_ts=C_ts-delta_ts-R_st equals dim e_t J^2 e_s. Every "
                "contiguous subpath of a nonzero path has positive H-corner; "
                "claim 19 requires J^(delta_2+2) nonzero."
            ),
            "support_forced_grading": (
                "Here dim J=10, hence J^11=0. If positive arrow-type weights "
                "give all support-compatible paths of lengths 2 through 10 in "
                "each fixed corner one weight, every admissible quotient with "
                "these (C,R) data is positively graded. Every recorded integer "
                "weight vector and all supported path weights are rechecked exactly."
            ),
        },
        "audit_notes": {
            "prior_maintained_stratum_comparison": (
                "The predecessor scratch run called the separately maintained "
                "three-simple-low-dimension-frontier.py stratum(13) function and "
                "asserted exact equality of all 148 canonical pair representatives "
                "and all 31 represented Cartan orbits. That import is deliberately "
                "absent from this standalone runnable artifact."
            ),
            "prior_maintained_frontier_script_sha256": (
                "6e47864115837117ff2219b9a387767cec0edbb75b8f9ecb9f45ece9a97e044b"
            ),
        },
        "reproduction": {
            "command": (
                f"uv run python {SCRIPT_RELATIVE_PATH} "
                f"--output {OUTPUT_RELATIVE_PATH}"
            ),
            "python": sys.version,
            "sympy": sympy.__version__,
            "script_sha256": hashlib.sha256(script_path.read_bytes()).hexdigest(),
        },
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(
        json.dumps(
            {
                "labeled_counts": dict(counters),
                "pair_orbits": len(rows),
                "cartan_orbits": len(cartan_orbits),
                "classification_counts": dict(classifications),
                "survivors": survivors,
                "positive_weight_certificates": sum(
                    row["support_forced_positive_grading_certificate"] is not None
                    for row in rows
                ),
                "all_assertions_passed": True,
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
