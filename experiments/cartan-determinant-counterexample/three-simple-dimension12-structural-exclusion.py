#!/usr/bin/env python3
"""Enumerate and structurally prune the three-simple dimension-12 frontier."""

from __future__ import annotations

import argparse
import collections
import hashlib
import itertools
import json
import sys
from pathlib import Path


PERMUTATIONS = tuple(itertools.permutations(range(3)))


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
    cartan = tuple(
        tuple(cartan[permutation[i]][permutation[j]] for j in range(3))
        for i in range(3)
    )
    arrows = tuple(
        tuple(arrows[permutation[i]][permutation[j]] for j in range(3))
        for i in range(3)
    )
    if opposite:
        cartan = tuple(map(tuple, zip(*cartan)))
        arrows = tuple(map(tuple, zip(*arrows)))
    return cartan, arrows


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
    # Rows are targets and columns are sources.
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
    capacities = tuple(cartan[j][i] for i, j in positions)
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


def parallel_path_gap(arrows):
    # Iterate Boolean adjacency powers until their finite-state sequence
    # repeats, then retain one further period.  Two copies of the eventual
    # period capture both within-period and wraparound gaps exactly.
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
                any(current[source][middle] and arrows[middle][target]
                    for middle in range(3))
                for target in range(3)
            )
            for source in range(3)
        )
        length += 1
    period = length - seen[current]
    for _ in range(period):
        if length >= 2:
            for source in range(3):
                for target in range(3):
                    if current[source][target]:
                        lengths[(source, target)].add(length)
        current = tuple(
            tuple(
                any(current[source][middle] and arrows[middle][target]
                    for middle in range(3))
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
    # Strong connectivity on three loopless vertices gives a cycle of length
    # at most three through every vertex, hence delta_2 <= 3.
    assert 1 <= answer <= 3
    return answer


def pure_self_syzygies(algebra, opposite):
    answer = []
    for side, vectors in (("algebra", algebra), ("opposite", opposite)):
        for simple, vector in enumerate(vectors):
            if vector[simple] > 0 and sum(vector) == vector[simple]:
                answer.append(
                    {
                        "side": side,
                        "simple": simple,
                        "multiplicity": vector[simple],
                    }
                )
    return answer


def has_length_three_capacity(cartan, arrows):
    radical_square = radical_square_corners(cartan, arrows)
    return bool(support_compatible_walks(arrows, radical_square, 3))


def enumerate_frontier():
    counters = collections.Counter()
    representatives = set()
    for values in compositions(9, 9):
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


# These six certificates are sufficient positive-grading arguments, not a
# claim that the other rows admit no positive grading.
NO_QUADRATIC_GRADING = {
    10: (0, 1, 2, 1),
    11: (0, 1, 2, 1),
}

TRANSVECTION_GRADING = {
    # mode, supported cubic, sole quadratic in its corner
    20: ("replace_first_edge", (1, 0, 2, 1), (1, 2, 1)),
    21: ("replace_first_edge", (1, 0, 2, 1), (1, 2, 1)),
    24: ("replace_second_edge", (1, 0, 1, 2), (1, 0, 2)),
    26: ("replace_second_edge", (1, 0, 1, 2), (1, 0, 2)),
}


def verify_positive_grading_certificate(pair_index, arrows, radical_square):
    cubics = support_compatible_walks(arrows, radical_square, 3)
    quartics = support_compatible_walks(arrows, radical_square, 4)
    assert not quartics
    if pair_index in NO_QUADRATIC_GRADING:
        cubic = NO_QUADRATIC_GRADING[pair_index]
        assert cubics == (cubic,)
        source, target = cubic[0], cubic[-1]
        assert radical_square[target][source] == 1
        quadratics = tuple(
            walk
            for walk in walks(arrows, 2)
            if (walk[0], walk[-1]) == (source, target)
        )
        assert not quadratics
        return {
            "kind": "no_quadratic_word_in_unique_J3_corner",
            "unique_supported_cubic_vertex_walk": cubic,
            "quadratic_vertex_walks_in_J3_corner": quadratics,
        }

    mode, cubic, quadratic = TRANSVECTION_GRADING[pair_index]
    assert cubics == (cubic,)
    source, target = cubic[0], cubic[-1]
    assert radical_square[target][source] == 1
    quadratics = tuple(
        walk
        for walk in walks(arrows, 2)
        if (walk[0], walk[-1]) == (source, target)
    )
    assert quadratics == (quadratic,)
    if mode == "replace_first_edge":
        # cubic s->u->v->t, quadratic s->v->t.  Replace the unique
        # arrow s->v by an element of e_v J^2 e_s; the final arrow is
        # also unique.  Since the cubic generates J^3, this kills the
        # sole quadratic product in the J^3 corner.
        s, u, v, t = cubic
        assert quadratic == (s, v, t)
        assert arrows[s][v] == arrows[v][t] == 1
        assert radical_square[v][s] == 1
        replacement_path = (s, u, v)
        modified_arrow = (s, v)
    else:
        # cubic s->u->v->t, quadratic s->u->t.  Replace the unique
        # arrow u->t by an element of e_t J^2 e_u; the initial arrow is
        # also unique.
        s, u, v, t = cubic
        assert quadratic == (s, u, t)
        assert arrows[s][u] == arrows[u][t] == 1
        assert radical_square[t][u] == 1
        replacement_path = (u, v, t)
        modified_arrow = (u, t)
    return {
        "kind": "arrow_lift_transvection",
        "mode": mode,
        "unique_supported_cubic_vertex_walk": cubic,
        "sole_quadratic_vertex_walk_in_J3_corner": quadratic,
        "modified_arrow": modified_arrow,
        "replacement_length_two_vertex_path": replacement_path,
    }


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
        grading = None
        if pair_index in NO_QUADRATIC_GRADING or pair_index in TRANSVECTION_GRADING:
            grading = verify_positive_grading_certificate(
                pair_index, arrows, radical_square
            )

        if pure:
            classification = "excluded_pure_self_second_syzygy"
        elif support_contradiction:
            classification = "excluded_claim19_radical_support"
        elif grading is not None:
            classification = "excluded_positive_grading"
        else:
            classification = "survives_current_structural_filters"

        output.append(
            {
                "pair_index": pair_index,
                "cartan": cartan,
                "cartan_orbit_representative": canonical_cartan(cartan),
                "arrow_multiplicities_rows_are_sources": arrows,
                "arrow_count": sum(map(sum, arrows)),
                "euler_matrix_c_inverse_transpose": euler_matrix(cartan),
                "left_second_syzygy_dimensions": algebra,
                "right_second_syzygy_dimensions": opposite,
                "pure_self_second_syzygies": pure,
                "radical_square_corner_dimensions_rows_are_targets": radical_square,
                "parallel_path_gap_delta_2": gap,
                "claim19_required_nonzero_radical_power": required_power,
                "support_compatible_walks_at_required_power": supported_required,
                "claim19_radical_support_contradiction": support_contradiction,
                "support_compatible_cubic_vertex_walks": support_compatible_walks(
                    arrows, radical_square, 3
                ),
                "support_compatible_quartic_vertex_walks": support_compatible_walks(
                    arrows, radical_square, 4
                ),
                "positive_grading_certificate": grading,
                "classification": classification,
            }
        )
    return output


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    counters, representatives = enumerate_frontier()
    rows = analyze_rows(representatives)
    classifications = collections.Counter(row["classification"] for row in rows)
    arrow_counts = collections.Counter(row["arrow_count"] for row in rows)
    cartan_orbits = sorted({tuple(row["cartan_orbit_representative"]) for row in rows})

    assert counters == {
        "cartan_compositions": 24310,
        "det_minus_one_labeled_cartans": 576,
        "strongly_connected_labeled_pairs": 4044,
        "nonnegative_syzygy_labeled_pairs": 1308,
        "j3_capacity_labeled_pairs": 324,
    }
    assert len(rows) == 28
    assert len(cartan_orbits) == 6
    assert classifications == {
        "excluded_pure_self_second_syzygy": 12,
        "excluded_claim19_radical_support": 4,
        "excluded_positive_grading": 6,
        "survives_current_structural_filters": 6,
    }
    assert arrow_counts == {4: 5, 5: 14, 6: 9}
    assert [
        row["pair_index"]
        for row in rows
        if row["classification"] == "survives_current_structural_filters"
    ] == [0, 5, 8, 9, 14, 17]

    script_path = Path(__file__).resolve()
    result = {
        "schema": "cartan-three-simple-dimension12-structural-frontier-v1",
        "status": "exact necessary enumeration plus proved/agent structural filters",
        "scope": {
            "dimension": 12,
            "split_basic_simples": 3,
            "cartan_determinant": -1,
            "ordinary_quiver": "loopless and strongly connected",
            "equivalence": "simultaneous vertex relabeling and opposite algebra",
            "necessary_filters": [
                "left and right second-syzygy vectors nonnegative",
                "radical-corner support permits a nonzero length-three path",
            ],
            "strong_connectivity_reason": (
                "A reducible three-vertex quiver has a singleton SCC and any "
                "determinant-minus-one rank-two diagonal block has dimension at "
                "most 11, contrary to the exact rank-two dimension-12 lower bound."
            ),
        },
        "labeled_enumeration_counts": dict(counters),
        "pair_orbits": len(rows),
        "cartan_orbits": len(cartan_orbits),
        "cartan_orbit_representatives": cartan_orbits,
        "pair_orbits_by_arrow_count": dict(sorted(arrow_counts.items())),
        "classification_counts": dict(classifications),
        "surviving_pair_indices": [
            row["pair_index"]
            for row in rows
            if row["classification"] == "survives_current_structural_filters"
        ],
        "rows": rows,
        "proof_notes": {
            "pure_self": (
                "If Omega^2(S_i)=S_i^m with m>0, strong connectivity makes "
                "S_i nonprojective and projective dimension is infinite."
            ),
            "radical_support": (
                "H_ts=C_ts-delta_ts-R_st equals dim e_t J^2 e_s.  Every "
                "contiguous subpath of a nonzero path has positive H-corner.  "
                "Claim 19 requires J^(delta_2+2) nonzero."
            ),
            "positive_grading": (
                "For the six certified rows there is no supported quartic, so "
                "J^4=0.  The certificate chooses arrow lifts so V^2 intersects "
                "J^3 trivially; splitting J^2 over J^3 then gives a positive "
                "radical grading and Wilson forces determinant one at finite "
                "global dimension."
            ),
        },
        "reproduction": {
            "command": (
                f"uv run python {script_path.relative_to(Path.cwd().resolve())} "
                f"--output {args.output}"
            ),
            "python": sys.version,
            "script_sha256": hashlib.sha256(script_path.read_bytes()).hexdigest(),
        },
    }
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(
        json.dumps(
            {
                "pair_orbits": len(rows),
                "cartan_orbits": len(cartan_orbits),
                "classification_counts": dict(classifications),
                "survivors": result["surviving_pair_indices"],
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
