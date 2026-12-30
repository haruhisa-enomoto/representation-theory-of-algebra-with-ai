"""Verify the 165-site crossed-profile integer determinant in orders 80, 45, 30 and 5.

Run 'uv run python verify_crossed_165_euler.py' with its two adjacent JSON
profiles. Indices of old sites, satellites and copies are zero-based. The
first old leaf (leaf index zero) is the physical leaf labelled 4.
"""

import argparse
import json
from itertools import permutations
from pathlib import Path

from sympy import Matrix, diag, eye, kronecker_product, zeros


HERE = Path(__file__).resolve().parent
OLD = range(5)
ARCS = list(permutations(OLD, 2))
X, SOURCE, PROJECTIVE, L4, L5, L6 = range(6)
DX, DT, DZ, DL4, DL5, DL6 = range(6)


def slot(factor, site):
    return 5 * factor + site


def determinant(matrix):
    return int(matrix.det(method="domain-ge"))


def private_sites(shape, number_of_sites):
    result = {}
    next_id = 5
    for i, j in ARCS:
        direction = "increasing" if i < j else "decreasing"
        counts = shape[f"satellites_per_{direction}_arc"]
        next_id += counts["original"]
        result[i, j] = list(range(next_id, next_id + counts["private"]))
        next_id += counts["private"] + counts["extra"]
    assert next_id == number_of_sites and sum(map(len, result.values())) == 50
    return result


def old_incidence(shape, connectors):
    result = zeros(30)
    for i in OLD:
        result[slot(X, i), slot(DX, i)] = 2
    counts = shape["old_left_leaf_counts"]
    crosses = {
        (i, j, leaf, copy): m for i, j, leaf, copy, m in shape["crossed_left_leaves"]
    }
    encountered = set()
    for i, j in ARCS:
        result[slot(X, i), slot(DX, j)] = (4 if i < j else 3) - 1
        for label in range(3) if i < j else (0,):
            result[slot(X, i), slot(DL4 + label, j)] = 1
        leaf_counts = counts["increasing" if i < j else "decreasing"]
        if [i, j] == counts["decreasing_swap_at_zero_based"]:
            leaf_counts = counts["swapped_counts"]
        for label, multiplicity in enumerate(leaf_counts):
            for copy in range(multiplicity):
                physical = (i, j, label, copy)
                right_factor = DX
                if physical in crosses:
                    assert crosses[physical] in range(3)
                    right_factor = DL4 + crosses[physical]
                    encountered.add(physical)
                result[slot(L4 + label, i), slot(right_factor, j)] += 1
    assert encountered == set(crosses)
    result[5:10, 5:10] = connectors
    return result


def private_transfers(private, dx_exits, dt_exits):
    private_ids = [v for sites in private.values() for v in sites]
    private_column = {v: n for n, v in enumerate(private_ids)}
    entry, exit_row = zeros(30, 50), zeros(50, 30)
    for (i, j), sites in private.items():
        for v in sites:
            t = private_column[v]
            entry[slot(X, i), t] = 1
            for leaf in (L4, L5):
                entry[slot(leaf, j), t] = -1
            exit_row[t, slot(DX, i)] = 2
            exit_row[t, slot(DX, j)] = -1
    by_type = {}
    exit_ids = {DX: [], DT: []}
    for factor, records in ((DX, dx_exits), (DT, dt_exits)):
        for i, j, k, count in records:
            assert len({i, j, k}) == 3 and k in OLD and count > 0
            assert (factor, i, j, k) not in by_type
            by_type[factor, i, j, k] = count
            start = 0 if factor == DX else by_type.get((DX, i, j, k), 0)
            ids = private[i, j][start : start + count]
            assert len(ids) == count
            for v in ids:
                exit_row[private_column[v], slot(factor, k)] = 1
                exit_ids[factor].append([v, k])
    assert set(map(tuple, exit_ids[DX])).isdisjoint(map(tuple, exit_ids[DT]))
    assert len(exit_ids[DX]) == sum(count for _, _, _, count in dx_exits)
    return entry, exit_row, sorted(exit_ids[DT])


def packet_and_external_pairs():
    # Vectors are (source, centre, leaves 1...7, sink).
    zero_leaves = (0,) * 7
    old_star = (2,) + (1,) * 7
    brick = (1,) + old_star + (1,)
    source_projective = (1,) + old_star + (0,)
    sink_injective = (0,) + old_star + (1,)
    source = (1, 0) + zero_leaves + (0,)
    sink = (0, 0) + zero_leaves + (1,)
    submodule = (0, 1, 1, 1, 1, 0, 0, 0, 0, 0)
    two_leaf_submodule = (0, 1, 1, 1, 0, 0, 0, 0, 0, 0)
    leaves = [tuple(int(p == 1 + label) for p in range(10)) for label in (4, 5, 6)]

    def vector_sum(vectors):
        return tuple(map(sum, zip(*vectors)))

    # For a hereditary star with arrows from each leaf to its centre.
    def star_euler(u, v):
        uc, *ul = u
        vc, *vl = v
        return uc * vc + sum(a * b for a, b in zip(ul, vl)) - sum(ul) * vc

    # Source extension by L and sink coextension by DZ, both with old_star
    # as dimension vector. The source-to-sink algebra block is zero.
    def framed_euler(left, right):
        a, *x, b = left
        c, *y, d = right
        return (
            a * c
            + star_euler(x, y)
            + b * d
            - a * star_euler(old_star, y)
            - d * star_euler(x, old_star)
            + a * d * star_euler(old_star, old_star)
        )

    packets_left = [vector_sum(leaves[:2]), source, vector_sum(leaves)]
    packets_right = [submodule, two_leaf_submodule, sink]
    left = packets_left + [brick, source, source_projective, *leaves]
    right = packets_right + [brick, sink, sink_injective, *leaves]
    return Matrix([[framed_euler(u, v) for u in left] for v in right])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument(
        "--sink-only",
        action="store_true",
        help="verify the 21 reselected sink exits with no private third-old brick exits",
    )
    modes.add_argument(
        "--uncrossed-195",
        action="store_true",
        help="use nine extra ordinary sites on increasing arcs and leave all old leaf copies uncrossed",
    )
    args = parser.parse_args()
    number_of_sites = 195 if args.uncrossed_195 else 165
    shape = json.loads((HERE / "balanced_165_profile.json").read_text())
    if args.uncrossed_195:
        shape["satellites_per_increasing_arc"]["extra"] = 9
        shape["crossed_left_leaves"] = []
    else:
        assert len(shape["crossed_left_leaves"]) == 100
    witness_file = (
        "uncrossed_195_euler_profile.json"
        if args.uncrossed_195
        else "crossed_165_euler_profile.json"
    )
    witness = json.loads((HERE / witness_file).read_text())
    if args.sink_only:
        original = witness
        witness = json.loads((HERE / "sink_only_165_profile.json").read_text())
        assert witness["J"] == original["J"]
    connectors = Matrix(witness["J"])
    assert all(connectors[i, i] == 2 for i in OLD)
    assert all(0 <= connectors[i, j] <= (3 if i < j else 6) for i, j in ARCS)
    physical = old_incidence(shape, connectors)
    raw = packet_and_external_pairs()
    packet = eye(3) + 2 * raw[:3, :3]
    assert determinant(packet) == 1
    local = raw[3:, 3:] - 2 * raw[3:, :3] * packet.inv() * raw[:3, 3:]
    assert list(map(int, local[-1, :])) == [22, -5, 0, -4, -4, -3]
    contraction = kronecker_product(local, eye(5))
    private = private_sites(shape, number_of_sites)
    dx = [] if args.sink_only else shape["private_third_old_uppers"]
    assert sum(count for _, _, _, count in dx) == (0 if args.sink_only else 38)
    dt = witness["private_sink_exits"]
    entries, exits, sink_ids = private_transfers(private, dx, dt)
    assert len(sink_ids) == (33 if args.uncrossed_195 else 21)
    augmented = (
        (eye(30) + physical * contraction)
        .row_join(entries)
        .col_join((exits * contraction).row_join(eye(50)))
    )
    effective = physical - entries * exits
    reduced = eye(30) + contraction * effective
    raw45 = eye(45) + kronecker_product(raw, eye(5)) * diag(2 * eye(15), effective)
    assert determinant(raw45) == -1

    if args.sink_only:
        from itertools import product
        from math import prod

        _, fixed_exits, _ = private_transfers(
            private, [], original["private_sink_exits"]
        )
        fixed = eye(30) + contraction * (physical - entries * fixed_exits)
        start_det = determinant(fixed)
        projected = fixed.inv()[:5, :] * contraction
        gains, weights = [], []
        for i, j, k, count in shape["private_third_old_uppers"]:
            gain = -projected[:, i] + projected[:, 15 + j] + projected[:, 20 + j]
            gains.append(gain)
            change = start_det * gain[k]
            assert change.is_Integer
            if change:
                weights.append((count, int(change)))
        assert Matrix.hstack(*gains).rank() == 1
        ranges = [range(count + 1) for count, _ in weights]
        hits = [
            choice
            for choice in product(*ranges)
            if start_det + sum(n * w for n, (_, w) in zip(choice, weights, strict=True))
            == -1
        ]
        assert hits == [tuple(count for count, _ in weights)]
        assert sum(hits[0]) == 16 and prod(map(len, ranges)) == 49152
        dets = [determinant(matrix) for matrix in (reduced, raw45, augmented)]
        assert dets == [-1, -1, -1] and start_det == 117460048
        print(
            json.dumps(
                {
                    "determinants_in_orders_30_45_80": dets,
                    "private_sink_exits": sink_ids,
                    "private_brick_exits": 0,
                    "fixed_sink_minimum_brick_exits": sum(hits[0]),
                    "fixed_sink_count_vectors": prod(map(len, ranges)),
                },
                indent=2,
            )
        )
        return

    predecessor = {}
    if not args.uncrossed_195:
        former = witness["superseded_20_exit_input"]
        _, old_exits, old_ids = private_transfers(
            private, dx, former["private_sink_exits"]
        )
        old_effective = old_incidence(shape, Matrix(former["J"])) - entries * old_exits
        old_matrix = eye(45) + kronecker_product(raw, eye(5)) * diag(
            2 * eye(15), old_effective
        )
        assert len(old_ids) == 20 and determinant(old_matrix) == 95222457
        predecessor["twenty_sink_exit_raw_determinant"] = determinant(old_matrix)

    # Only the five DT columns move from the reference to the witness.
    # Multiplication by the displayed quotient gives the last five coordinates
    # modulo the fixed columns. An invertible reference fixes its signed scale.
    reference_exits = private_transfers(private, dx, [])[1]
    reference_incidence = old_incidence(shape, 2 * eye(5)) - entries * reference_exits
    reference = eye(30) + contraction * reference_incidence
    fixed = reference[:, :5].row_join(reference[:, 10:])
    assert fixed == reduced[:, :5].row_join(reduced[:, 10:])
    quotient = Matrix(witness["fixed_column_left_kernel"])
    assert quotient * fixed == zeros(5, 25)
    reference_pencil = quotient * reference[:, 5:10]
    pencil = quotient * reduced[:, 5:10]
    ref_full, ref_small = determinant(reference), determinant(reference_pencil)
    assert ref_full == ref_small and ref_full != 0
    order80, order30, raw5 = map(determinant, (augmented, reduced, pencil))
    assert order80 == order30 == raw5 == -1
    print(
        json.dumps(
            {
                **predecessor,
                "field": "Q; all displayed matrices have integer entries",
                "number_of_sites": number_of_sites,
                "number_of_private_sites": 50,
                "J": witness["J"],
                "old_private_DX_exits": sum(n for i, j, k, n in dx),
                "new_private_DT_exits_zero_based_satellite_and_destination": sink_ids,
                "determinant_order_80": order80,
                "determinant_order_30": order30,
                "order_5_pencil": [list(map(int, row)) for row in pencil.tolist()],
                "raw_order_5_determinant": raw5,
                "order_5_prefactor": 1,
                "reference_order_30_determinant": ref_full,
                "reference_order_5_determinant": ref_small,
                "signed_order_5_determinant": raw5,
                "raw_order_45_determinant": determinant(raw45),
                "raw_packet_and_external_table": raw.tolist(),
                "contracted_old_euler_table": local.tolist(),
            },
            indent=2,
            default=int,
        )
    )


if __name__ == "__main__":
    main()
