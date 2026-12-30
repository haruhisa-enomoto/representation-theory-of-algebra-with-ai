"""Replay the matched private leaf and unmatched ordinary leaf exchanges on 165 sites.

Usage: uv run python <this-file>
The adjacent JSON records all changed upper slots and sink multiplicities.
The second comparison in the output is restricted to the precise triangle sectors named.
"""
from collections import Counter
from functools import cache
from hashlib import sha256
from itertools import product
import json
import subprocess
import sys
from pathlib import Path

from sympy import Matrix, diag, eye, kronecker_product, zeros

import verify_balanced_165 as C
import verify_crossed_165_euler as E

HERE = Path(__file__).resolve().parent
SHAPE = json.loads((HERE / "balanced_165_profile.json").read_text())
PROFILE = C.Profile(SHAPE)
DATA = json.loads((HERE / "terminal_exchange_165_profile.json").read_text())
PRIVATE = {tuple(pair) for pair in DATA["private_leaves_added"]}
SOURCES = {tuple(pair) for pair in DATA["ordinary_source_copies_deleted"]}
ORDINARY = {tuple(pair) for pair in DATA["ordinary_leaves_added"]}
ENTRANCES = {tuple(pair) for pair in DATA["old_to_ordinary_entrances_deleted"]}


def fresh(*coordinates):
    encoded = ":".join(map(str, (1,) + coordinates)).encode()
    return 1 + int.from_bytes(sha256(encoded).digest()[:4], "big") % 255


def check_geometry():
    assert len(PRIVATE) == len(SOURCES) == 38
    assert len(ORDINARY) == len(ENTRANCES) == 9
    for site, label in PRIVATE:
        assert PROFILE.private(site) and label in (0, 1)
    for site, copy in SOURCES:
        s = PROFILE.satellites[site]
        multiplicity = 1 if s.tail > s.head and 1 <= s.index_on_arc <= 3 else 2
        assert not PROFILE.private(site) and 0 <= copy < multiplicity
    for site, label in ORDINARY:
        assert PROFILE.omitted_leaf.get(site) == label
    for old, site in ENTRANCES:
        s = PROFILE.satellites[site]
        assert not PROFILE.private(site) and old in C.OLD and old not in (s.tail, s.head)
        assert frozenset((old, site)) not in PROFILE.removed


class Operations(C.SocleComparison):
    @cache
    def coefficient(self, name, *coordinates):
        # Retain the old intersatellite switches and allow the two private initial mixed maps.
        value = C.Operations.coefficient(self, name, *coordinates)
        return 0 if name == "prod" and coordinates in self.switched else value

    @cache
    def merge(self, i, middle, j, left, right):
        # Traverse the old call even when deleting its slot, to preserve the shared GF assignment.
        old = super().merge(i, middle, j, left, right)
        return () if (i, j) in ENTRANCES else old

    @cache
    def extension(self, i, j, a, b):
        old = super().extension(i, j, a, b)
        result = [
            (tag, u, v, coefficient)
            for tag, u, v, coefficient in old
            if not (tag[0] == "source" and (i, tag[1]) in SOURCES)
        ]
        for active, name, private in (
            (PRIVATE, "newterminal", True),
            (ORDINARY, "newordinary", False),
        ):
            for label in C.LEAVES:
                if (i, label) not in active:
                    continue
                for residual in C.right_pure(b, label):
                    result.append(((name, label), a, residual, 1))
                if a in ((1, 2) if private else (1,)):
                    value = fresh(i, label, a) if private else fresh("ordinary", i, label)
                    for residual in C.right_mixed(b, label):
                        result.append(((name, label), 0, residual, value))
        return result


def triangle_ranks(operations):
    face = C.Matrix(operations)
    for v, s in PROFILE.satellites.items():
        word = (s.tail, v, s.head)
        for third in (9, 10, 11):
            face.column("head_third", word, (0, 0, third))
        if s.tail > s.head:
            continue
        for mark in ((1, 2) if PROFILE.private(v) else (1,)):
            for head in range(3, 9):
                face.column("first_and_second", word, (0, mark, head))
            for tail, head in product((1, 2), repeat=2):
                face.column("first_and_second", word, (tail, mark, head))
    counts = face.ranks(("head_third", "first_and_second"))
    return counts


def determinant_witness():
    witness = json.loads((HERE / "crossed_165_euler_profile.json").read_text())
    private = E.private_sites(SHAPE, 165)
    sites = [v for arc_sites in private.values() for v in arc_sites]
    index = {v: t for t, v in enumerate(sites)}
    entrance, exit_rows, _ = E.private_transfers(
        private, SHAPE["private_third_old_uppers"], witness["private_sink_exits"]
    )
    for v, label in PRIVATE:
        head = PROFILE.satellites[v].head
        exit_rows[index[v], E.slot(E.DL4 + label, head)] += 1
    total = 0
    for v, k, multiplicity in DATA["extra_sink_copies"]:
        site = PROFILE.satellites[v]
        assert k in C.OLD and k not in (site.tail, site.head) and multiplicity > 0
        exit_rows[index[v], E.slot(E.DT, k)] += multiplicity
        total += multiplicity
    assert total == 50
    physical = E.old_incidence(SHAPE, Matrix(witness["J"]))
    raw = E.packet_and_external_pairs()
    packet = eye(3) + 2 * raw[:3, :3]
    local = raw[3:, 3:] - 2 * raw[3:, :3] * packet.inv() * raw[:3, 3:]
    transfer = physical - entrance * exit_rows
    small = eye(30) + kronecker_product(local, eye(5)) * transfer
    large = eye(45) + kronecker_product(raw, eye(5)) * diag(2 * eye(15), transfer)
    results = [E.determinant(m) for m in (small, large)]
    assert results == [-1, -1]
    return results


def vacancies(v, i, j):
    options = PROFILE.on_arc[j, i] + [k for k in C.OLD if k not in (i, j)]
    return sum(frozenset((v, k)) in PROFILE.removed or (k, v) in ENTRANCES for k in options)


def lower_bounds():
    ordinary_kernel, private_kernel, third = 0, 0, 0
    inc_ord = inc_priv = dec_ord = dec_priv = 0
    per_arc = []
    removed = Counter(v for v, h in SOURCES)
    for (i, j), sites in PROFILE.on_arc.items():
        available = [0, 0, 0]
        for v in sites:
            s = PROFILE.satellites[v]
            vacant = vacancies(v, i, j)
            if PROFILE.private(v):
                terminal = {l for w, l in PRIVATE if w == v}
                if i < j:
                    private_kernel += max(2, 4 - 2 * len(terminal))
                    inc_priv += max(2, 4 - 2 * len(terminal)) + 2 * vacant
                else:
                    dec_priv += max(0, 2 * vacant - len(terminal))
            else:
                opposite = (
                    set(C.LEAVES) - {PROFILE.omitted_leaf[v]} if v in PROFILE.omitted_leaf
                    else {0} if i > j and s.index_on_arc == 0
                    else {0, 1}
                )
                terminal = (set(C.LEAVES) - opposite if v not in PROFILE.omitted_leaf else set())
                terminal |= {l for w,l in ORDINARY if w == v}
                h = (1 if i > j and 1 <= s.index_on_arc <= 3 else 2) - removed[v]
                if i < j:
                    second_dimension = max(0, 6 - len(opposite | terminal) - h)
                    first_dimension = 2 * max(0, 2 - len(terminal))
                    ordinary_kernel += max(0, second_dimension - 3,
                                           second_dimension + first_dimension - 4)
                    inc_ord += max(0, second_dimension + vacant - 3,
                                   second_dimension + first_dimension + vacant - 4)
                else:
                    dec_ord += max(0, 6 - len(opposite | terminal) - len(terminal) - h + vacant - 4)
            for l in set(C.LEAVES) - terminal:
                available[l] += 1
        if i < j:
            assert min(available) >= 4
            increment = sum(n - 4 for n in available)
        else:
            increment = sum(max(0, n - 3) for n in available)
        third += increment
        per_arc.append([i, j, available, increment])
    joint = [inc_priv, inc_ord, third, dec_priv, dec_ord]
    assert joint == [124, 90, 143, 24, 9]
    assert sum(joint) + 500 - 779 == 111
    return {"mixed_word_counts":joint, "arc_counts":per_arc, "private_first_terms":private_kernel,
            "ordinary_first_terms":ordinary_kernel, "head_third_terms":third,
            "joint_triangle_kernel_bound":private_kernel + ordinary_kernel + third}


def verify_relabeled_unit(high_profile=None, induced_factors=(), include_reverse_quartic=False, spectral=False):
    witness = json.loads((HERE / "relabeled_single_reverse_profile.json").read_text())
    old_profile = json.loads((HERE / "crossed_165_euler_profile.json").read_text())
    shape = SHAPE.copy()
    crosses = {tuple(row[:4]): row[4] for row in shape["crossed_left_leaves"]}
    for *physical, new_right in witness["crossed_changes"]:
        key = tuple(physical)
        if new_right == -1:
            del crosses[key]
        else:
            assert new_right in range(3)
            crosses[key] = new_right
    shape["crossed_left_leaves"] = [list(physical) + [m] for physical, m in sorted(crosses.items())]
    geometry = witness if high_profile is None else high_profile
    J = Matrix(geometry["J"])
    assert all(J[k,k] == 2 for k in E.OLD)
    assert all(0 <= J[i,j] <= (3 if i<j else 6) for i,j in E.ARCS)
    incidence = E.old_incidence(shape, J)
    extra_diagonals = geometry.get("unpaired_degree_eight_leaf_diagonals", [])
    if extra_diagonals:
        assert extra_diagonals == [[0, 0, 0], [9, 0, 0], [14, 4, 12], [17, 39, 36], [47, 45, 58]]
        for i, counts in enumerate(extra_diagonals):
            for leaf, count in enumerate(counts):
                incidence[E.slot(E.L4 + leaf, i), E.slot(E.DL4 + leaf, i)] += count
    groups = E.private_sites(shape, 165)
    entries, exits, basic_sinks = E.private_transfers(groups, shape["private_third_old_uppers"], old_profile["private_sink_exits"])
    degree_five = 0
    factors = induced_factors or (E.L4, E.L5)
    if high_profile is not None:
        for (i, j), vertices in groups.items():
            for label in factors:
                incidence[E.slot(label, i), E.slot(E.DX, j)] -= len(vertices)
                degree_five += len(vertices)
        assert degree_five == 50 * len(factors)
        assert all(k not in PROFILE.private_exits[v] for v, k in basic_sinks)
    index = {v:t for t,v in enumerate(v for group in groups.values() for v in group)}
    assert len(basic_sinks) == 21
    for v, l in PRIVATE:
        head = PROFILE.satellites[v].head
        exits[index[v], E.slot(E.DL4 + l, head)] += 1
    inherited_extra = DATA["extra_sink_copies"] if high_profile is None else []
    for rows in (inherited_extra, geometry["additional_dt"]):
        for v,k,n in rows:
            site = PROFILE.satellites[v]
            assert v in index and k in E.OLD and k not in (site.tail, site.head)
            assert isinstance(n,int) and n > 0
            assert high_profile is None or k not in PROFILE.private_exits[v]
            exits[index[v],E.slot(E.DT,k)] += n
    induced_counts = {}
    if induced_factors:
        diagonal = leaf = regular = sink = 0
        for (tail, head), vertices in groups.items():
            for v in vertices:
                for factor in induced_factors:
                    row = E.slot(factor, tail)
                    incidence[row, E.slot(E.DX, tail)] += 1 + int(include_reverse_quartic)
                    diagonal += 1
                    for k in E.OLD:
                        regular_copies = int(k in PROFILE.private_exits[v])
                        sink_copies = int(exits[index[v], E.slot(E.DT, k)])
                        incidence[row, E.slot(E.DX, k)] += regular_copies
                        incidence[row, E.slot(E.DT, k)] += sink_copies
                        regular += regular_copies
                        sink += sink_copies
        for v, label in PRIVATE:
            site = PROFILE.satellites[v]
            for factor in induced_factors:
                incidence[E.slot(factor, site.tail), E.slot(E.DL4 + label, site.head)] += 1
                leaf += 1
        copies = len(induced_factors)
        assert diagonal == 50 * copies and leaf == regular == 38 * copies
        assert sink == copies * (len(basic_sinks) + sum(n for _, _, n in geometry["additional_dt"]))
        induced_counts = {
            "old_left_factors": ["L4", "L5"] + (["source"] if E.SOURCE in induced_factors else []),
            "degree_six_diagonal_outputs": diagonal,
            "degree_six_leaf_outputs": leaf,
            "degree_six_regular_old_outputs": regular,
            "degree_six_sink_outputs": sink,
            "degree_eight_reverse_quartic_outputs": diagonal if include_reverse_quartic else 0,
            "every_sink_has_a_reciprocal_regular_upper": True,
            "unpaired_degree_eight_diagonals": sum(map(sum, extra_diagonals)),
        }
    raw = E.packet_and_external_pairs()
    raw45 = kronecker_product(raw, eye(5))
    packet = eye(3) + 2*raw[:3,:3]
    assert E.determinant(packet)==1
    kernel = raw[3:,3:] - 2*raw[3:,:3]*packet.inv()*raw[:3,3:]
    K = kronecker_product(kernel, eye(5))
    effective = incidence - entries*exits
    mat30 = eye(30) + K*effective
    mat45 = eye(45) + raw45*diag(2*eye(15), effective)
    mat80 = (eye(30) + incidence*K).row_join(entries).col_join((exits*K).row_join(eye(50)))
    entries45 = zeros(15,50).col_join(entries)
    exits45 = zeros(50,15).row_join(exits)
    mat95 = (eye(45) + diag(2*eye(15),incidence)*raw45).row_join(entries45).col_join((exits45*raw45).row_join(eye(50)))
    dets = {str(M.rows): E.determinant(M) for M in (mat30,mat45,mat80,mat95)}
    assert set(dets.values()) == {-1}
    if spectral:
        linear = raw45 * diag(2 * eye(15), incidence)
        quadratic = raw45 * diag(zeros(15), -entries * exits)
        return fourth_euler_factor(linear, quadratic, mat95 - eye(95))
    summary = {
        "determinants_by_matrix_order":dets,
        "old_crossed_slots":len(crosses),
        "physical_relabeling_edits":len(witness["crossed_changes"]),
        "added_sink_positions":len(geometry["additional_dt"]),
        "added_sink_copies":sum(n for _,_,n in geometry["additional_dt"]),
        "largest_single_added_multiplicity":max(n for _,_,n in geometry["additional_dt"]),
        "retained_preexisting_sink_copies":len(basic_sinks)+sum(n for _,_,n in inherited_extra),
        "incidence_rows_are_zero_based":True,
    }
    if high_profile is not None:
        summary["degree_five_copies"] = degree_five
    return {**summary, **induced_counts}


def fourth_euler_factor(linear, quadratic, transfer):
    """Evaluate the old pencil at the primitive eighth roots and check its norm."""
    def gp_matrix(matrix):
        return "[" + ";".join(",".join(map(str, row)) for row in matrix.tolist()) + "]"

    program = "\n".join([
        "a=" + gp_matrix(linear) + ";",
        "b=" + gp_matrix(quadratic) + ";",
        "w=Mod(x,x^4+1);",
        "c=lift(matdet(matid(45)+w*a+w^2*b));",
        "print(vector(4,i,polcoef(c,i-1)));",
        "print(polresultant(x^4+1,c));",
    ])
    gp = subprocess.run(["gp", "-f", "-q", "-s", "512M"], input=program,
                        text=True, capture_output=True, check=True)
    if gp.stderr:
        raise RuntimeError(gp.stderr)
    coefficient_line, resultant = gp.stdout.splitlines()
    coefficients = json.loads(coefficient_line)
    a, b, c, d = coefficients
    constant = a*a + b*b + c*c + d*d
    radical = a*b + b*c + c*d - d*a
    norm = constant**2 - 2*radical**2
    assert norm == int(resultant) == E.determinant(eye(95) + transfer**4)
    # Reduced modulo z²−2 and 5, the cyclotomic value is zero.
    assert (a + 2*c) % 5 == (b + 2*d) % 5 == 0 and norm % 25 == 0
    return {
        "profile": "three-quotient R0-induced; 1200 cancelling socle pairs",
        "source_determinant": -1,
        "eighth_cyclotomic_remainder_ascending": coefficients,
        "degree_four_euler_factor": norm,
        "extended_signed_determinant": -norm,
        "divisor_modulo_5": "z^2-2",
    }


def main():
    if "--fourth-euler-factor" in sys.argv:
        profiles = json.loads((HERE / "relabeled_induced_right_profiles.json").read_text())
        profile = profiles["two_leaves_and_source_over_reverse"]
        result = verify_relabeled_unit(profile, (E.L4, E.L5, E.SOURCE),
                                       include_reverse_quartic=True, spectral=True)
        print(json.dumps(result, indent=2))
        return
    if "--induced-right-units" in sys.argv:
        profiles = json.loads((HERE / "relabeled_induced_right_profiles.json").read_text())
        two = (E.L4, E.L5)
        three = (*two, E.SOURCE)
        cases = {
            "two_leaves": (two, False),
            "two_leaves_and_source": (three, False),
            "two_leaves_and_source_over_reverse": (three, True),
            "unpaired_leaf_diagonals_over_reverse": (three, True),
        }
        assert cases.keys() == profiles.keys()
        outputs = {
            name: verify_relabeled_unit(profiles[name], factors, with_reverse)
            for name, (factors, with_reverse) in cases.items()
        }
        print(json.dumps(outputs, indent=2))
        return
    if "--degree-five-unit" in sys.argv:
        profile = json.loads((HERE / "relabeled_degree_five_unit.json").read_text())
        print(json.dumps(verify_relabeled_unit(profile), indent=2))
        return
    if "--relabeled-unit" in sys.argv:
        print(json.dumps(verify_relabeled_unit(), indent=2))
        return
    check_geometry()
    operations = Operations(PROFILE, reverse_private_exits=True)
    checked = C.verify(PROFILE, operations=operations)
    early = [item["full_rank_with_diagonal"] for item in checked["early_comparisons"]]
    full = checked["degree_seven_zero_upper_to_degree_six_one_upper"]
    assert early == [340, 1270] and full["rank"] == 5680
    region = triangle_ranks(operations)
    assert region["source_dimension"] == 1780 and region["rank"] == 1504
    result = {"determinants":determinant_witness(), "field":"GF(256), modulus 0x11b", "old_seed":1, "early":early,
              "full":full, "triangle_ranks_GF256":region,
              "characteristic_zero_lower_bounds":lower_bounds()}
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
