"""Replay the private projective substitutions on the reduced 165-component profile."""

import json
from pathlib import Path

from sympy import Matrix, eye, kronecker_product, zeros

import verify_balanced_165 as cyclic
import verify_crossed_165_euler as euler

HERE = Path(__file__).resolve().parent


def read(name):
    return json.loads((HERE / name).read_text())


def contraction():
    # Right old factors in packet, then external order. Each entry is the
    # Euler pairing with the three-leaf submodule as left factor.
    ibar = Matrix([1, 0, 1, 0, 1, 0, 0, 0, 0])
    raw = euler.packet_and_external_pairs().row_join(ibar)
    packet = eye(3) + 2 * raw[:3, :3]
    reduced = raw[3:, 3:] - 2 * raw[3:, :3] * packet.inv() * raw[:3, 3:]
    return kronecker_product(reduced, eye(5))


def model_matrix(shape, witness, projective, connectors, extra):
    profile = cyclic.Profile(shape)
    private = [v for v in profile.satellites if profile.private(v)]
    index = {v: t for t, v in enumerate(private)}
    _, _, sink_ids = euler.private_transfers(
        euler.private_sites(shape, 165),
        shape["private_third_old_uppers"],
        witness["private_sink_exits"],
    )
    sinks = set(map(tuple, sink_ids))
    incidence = zeros(35 + 2 * len(private), 30 + 3 * len(private))
    pairing = zeros(incidence.cols, incidence.rows)
    incidence[:30, :30] = euler.old_incidence(shape, Matrix(connectors))
    pairing[:30, :35] = contraction()
    for v, t in index.items():
        site = profile.satellites[v]
        i, j = site.tail, site.head
        regular, reverse = 35 + 2 * t, 36 + 2 * t
        y, quotient, kernel = 30 + 3 * t, 31 + 3 * t, 32 + 3 * t
        pairing[y, regular] = int(projective)
        pairing[quotient, regular] = pairing[quotient, reverse] = 1
        pairing[kernel, regular] = 0 if projective else -1
        pairing[kernel, reverse] = -1
        incidence[i, y] -= 1
        incidence[30 + i, y] += 2
        incidence[i, quotient] += 1
        for leaf in (euler.L4, euler.L5):
            incidence[euler.slot(leaf, j), kernel] += 1
        incidence[regular, j] -= 1
        incidence[reverse, i] += 1 if projective else 2
        for k in set(cyclic.OLD) - {i, j}:
            if k in profile.private_exits[v]:
                incidence[regular, k] += 1
            else:
                incidence[k, y] += 1
            if (v, k) in sinks:
                incidence[regular, euler.slot(euler.DT, k)] += 1
        for other, u in index.items():
            next_site = profile.satellites[other]
            if next_site.tail == j and (next_site.head != i or i > j):
                incidence[regular, 30 + 3 * u] += 1
    for v, factor, multiplicity in extra:
        assert projective and 0 <= factor < 7 and multiplicity > 0
        head = profile.satellites[v].head
        incidence[euler.slot(factor, head), 32 + 3 * index[v]] += multiplicity
    return eye(incidence.rows) + incidence * pairing


def ranks(shape):
    profile = cyclic.Profile(shape)
    ops = cyclic.SocleComparison(profile, reverse_private_exits=True)
    cyclic.verify(profile, operations=ops)
    words = cyclic.words_by_sector(profile)
    ordinary_basis = profile.cut_basis
    results = []
    for basis in ((0, 2), (0,)):
        profile.cut_basis = lambda v: basis if v not in cyclic.OLD and profile.private(v) else ordinary_basis(v)
        matrix = cyclic.Matrix(ops)
        for sector, degree in (("sat4", 0), ("sat3", 2), ("old2", 4), ("old3", 2), ("old4", 0)):
            matrix.build_sector(sector, words[sector], degree)
        third = matrix.ranks(("old2", "old3", "old4", "sat3", "sat4"))
        assert third["rank"] == third["source_dimension"]
        early = []
        for pair_degree, triangle_degree, diagonal in ((2, 0, 120), (3, 1, 60)):
            matrix = cyclic.Matrix(ops)
            matrix.build_sector("old2", words["old2"], pair_degree, positive=True)
            for sector in ("old3", "sat3"):
                matrix.build_sector(sector, words[sector], triangle_degree)
            data = matrix.ranks(("old2", "old3", "sat3"))
            assert data["rank"] == data["source_dimension"]
            early.append(data["rank"] + diagonal)
        results.append([*early, third["rank"]])
    return results


def main():
    shape = read("balanced_165_profile.json")
    witness = read("crossed_165_euler_profile.json")
    compact = read("projective_private_165_profile.json")
    assert sum(row[2] for row in compact["extra_reverse_copies"]) == compact["sum"] == 145
    for i, j in cyclic.ARCS:
        assert 0 <= compact["J"][i][j] <= (3 if i < j else 6)
    assert all(compact["J"][i][i] == 2 for i in cyclic.OLD)
    dets = []
    for projective, connectors, extra in (
        (False, witness["J"], []),
        (True, witness["J"], []),
        (True, compact["J"], compact["extra_reverse_copies"]),
    ):
        matrix = model_matrix(shape, witness, projective, connectors, extra)
        dets.append(int(matrix.to_DM().det()))
    values = ranks(shape)
    assert dets == [-1, 1684746208760034896, -1]
    assert values == [[340, 1220, 5430], [340, 1170, 5230]]
    print(json.dumps({"order": 135, "determinants": dets, "early_ranks": values}))


if __name__ == "__main__":
    main()
