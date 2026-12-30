"""Find the largest weight-nine first-face rank over all single orientations at seed 1."""

import argparse
from itertools import product
from hashlib import sha256
from collections import Counter
from functools import cache
import json

import verify_relocated_165 as relocated

C, profile = relocated.C, relocated.P


class SingleReverse(relocated.Actual):
    @cache
    def merge(self, i, middle, j, a, b):
        original = super().merge(i, middle, j, a, b)
        if i not in C.OLD and profile.private(i) and j == profile.satellites[i].tail:
            # Pullback along Y → Y/S_bb is an isomorphism exactly in positive degrees.
            return ((("single-reverse", 0), a, b, 1),) if a else ()
        return original

    @cache
    def extension(self, i, j, a, b):
        return tuple(entry for entry in super().extension(i, j, a, b)
                     if entry[0][0] != "common")


def ordinary_old_cell(a, b):
    if (a in C.OLD) == (b in C.OLD):
        return False
    old, satellite = (a, b) if a in C.OLD else (b, a)
    site = profile.satellites[satellite]
    return (not profile.private(satellite) and old not in (site.tail, site.head)
            and (old, satellite) not in relocated.EMPTY)


class MarkedMatrix(C.Matrix):
    def __init__(self, operations):
        super().__init__(operations)
        self.opposite_columns = {}
        self.ordinary_old_columns = {}

    def column(self, sector, word, cuts):
        index = len(self.columns[sector])
        super().column(sector, word, cuts)
        satellites = [v for v in word if v not in C.OLD]
        if sector != "sat4":
            return
        marked, = (v for v, cut in zip(word, cuts) if cut)
        if len(satellites) == 1:
            satellite, = satellites
            old = next((v for v in word if ordinary_old_cell(satellite, v)), None)
            if old is not None:
                self.ordinary_old_columns[index] = satellite, old, marked
            return
        increasing, decreasing = sorted(
            satellites,
            key=lambda v: profile.satellites[v].tail > profile.satellites[v].head,
        )
        self.opposite_columns[index] = increasing, decreasing, marked



class SingleQuotientCheckerboard(SingleReverse):
    @cache
    def merge(self, i, middle, j, a, b):
        original = super().merge(i, middle, j, a, b)
        if i not in C.OLD and j not in C.OLD:
            first, last = profile.satellites[i], profile.satellites[j]
            if first.tail == last.head and first.head == last.tail:
                forward = (first.index_on_arc + last.index_on_arc) % 2 == 0
                if (first.tail < first.head) == forward:
                    return ((("regular", 0), a, b, 1),)
                return ()
        return original


def uppers(i, j):
    bricks = [(None, None)] * (4 if i < j else 3)
    right = [(None, label) for label in (range(3) if i < j else (0,))]
    left = [(leaf, profile.cross.get((i, j, leaf, h))) for leaf, h in profile.left_copies[i, j]]
    return bricks + right + left


def hom_and_first(left, right):
    if left is None and right is None:
        return 1, 2
    if left is None:
        return 1, 1
    if right is None:
        return 0, 1
    return int(left == right), 0


def verify_relabeling():
    data = json.loads((relocated.HERE / "relabeled_single_reverse_profile.json").read_text())
    for i, j, leaf, h, target in data["crossed_changes"]:
        if target < 0:
            del profile.cross[i, j, leaf, h]
        else:
            profile.cross[i, j, leaf, h] = target
    assert len(profile.cross) == 100 and profile.matched_crosses() == 45
    old_mates = []
    for i, j in C.ARCS:
        if i >= j:
            continue
        scalar = first = 0
        for (a, b), (c, d) in product(uppers(i, j), uppers(j, i)):
            h, e = hom_and_first(a, d)
            h2, e2 = hom_and_first(c, b)
            scalar += h * h2
            first += h * e2 + e * h2
        old_mates.append([i, j, scalar, first])
    old_first = sum(r[3] for r in old_mates) + 40
    operations = SingleQuotientCheckerboard(profile, reverse_private_exits=True)
    early = C.verify(profile, operations=operations)
    words = C.words_by_sector(profile)
    face = C.Matrix(operations)
    for sector, degree in (("old2", 5), ("old3", 3), ("sat3", 3)):
        face.build_sector(sector, words[sector], degree)
    relocated.fourth_words(face, words)
    ninth = face.ranks(("old4", "sat4", "old2", "old3", "sat3"))
    # Old first pairs, 50*4 private initial/reverse mates and 38*2 matched terminals.
    target = old_first + 200 + 76
    middle = 20047 - 300
    result = {"field": "GF(256), 0x11b", "seed": 1, "physical_crosses": len(profile.cross),
              "matched_crosses": profile.matched_crosses(), "old_pair_scalar_first": old_mates,
              "old_first_including_diagonals": old_first,
              "early": [x["full_rank_with_diagonal"] for x in early["early_comparisons"]],
              "weight_eight_incoming": early["degree_seven_zero_upper_to_degree_six_one_upper"],
              "weight_nine_incoming": ninth, "weight_nine_middle": middle,
              "weight_nine_last": target, "middle_minus_incoming_rank_minus_last": middle - ninth["rank"] - target}
    assert sum(row[2] for row in old_mates) + 5 == 460
    assert result["early"] == [340, 1270] and result["weight_eight_incoming"]["rank"] == 5680
    assert ninth["rank"] == 17591 and middle - target == ninth["rank"]
    print(json.dumps(result, indent=2))


def verify_ordinary_terminals():
    p = profile
    op=relocated.Actual(p,reverse_private_exits=True)
    kinds=Counter()
    triangles=Counter()
    free_count=Counter()
    for v,site in p.satellites.items():
        if p.private(v):continue
        i,j=site.tail,site.head
        # Every present physical ordinary leaf has its nonzero pure c_l.
        terminal_leaves=set()
        for old_second in range(3,9):
            for tag,_,_,value in op.extension(v,j,0,old_second):
                if tag[0] in ('R','newordinary') and value:terminal_leaves.add(tag[1])
        source_copies={tag[1] for old_second in range(3,9)
                       for tag,_,_,value in op.extension(v,j,0,old_second)
                       if tag[0]=='source' and value}
        kinds['ordinary_sites']+=1
        kinds['leaf_copies']+=len(terminal_leaves)
        kinds['source_copies']+=len(source_copies)
        assert len(terminal_leaves)<=2
        opposite=p.on_arc[j,i]
        proper=lambda n: (site.index_on_arc+p.satellites[n].index_on_arc)%2==0
        # On an even index sum the arrow goes from the increasing to the
        # decreasing satellite. Count k -> v among opposite satellites.
        incoming=sum(proper(k)==(j<i) for k in opposite)
        outgoing=len(opposite)-incoming
        free_count[(i<j,outgoing)]+=1
        reverse_bricks=4 if j<i else 3
        reverse_right=3 if j<i else 1
        assert outgoing>=reverse_bricks
        third=sum(any(value for *_,value in op.merge(k,i,v,0,0))
                  for k in range(5) if k not in (i,j))
        for kindsig,labels in (('leaf',terminal_leaves),('source',source_copies)):
            for label in labels:
                triangles[kindsig+'_P']+=reverse_bricks
                triangles[kindsig+'_R']+=reverse_right
                triangles[kindsig+'_third_old_regular']+=third
                triangles[kindsig+'_opposite_sat_regular']+=incoming
                if kindsig=='leaf':
                    triangles['leaf_left_or_cross']+=sum(a==label for a,h in p.left_copies[j,i])
    print(json.dumps({'multiplicities':dict(kinds),'by_companion':dict(triangles),
                      'total':sum(triangles.values()),'free_middle_counts':{str(k):n for k,n in free_count.items()}},indent=2))


class RootedMatrix(C.Matrix):
    def __init__(self, operations):
        super().__init__(operations)
        self.physical = {}

    def column(self, sector, word, marks):
        super().column(sector, word, marks)
        if len(word) == 4 and word[:2] == word[2:]:
            first = next(k for k, degree in enumerate(marks) if degree)
            word, marks = C.rotate(word, first), C.rotate(marks, first)
        key = word, marks
        assert key not in self.physical
        self.physical[key] = self.columns[sector][-1]


@cache
def first_basis(word, position):
    # Two of q4,q5,q6, selected independently of the coordinates on the cuts.
    byte = sha256(str(("A", word, position)).encode()).digest()[0]
    return ((0, 1), (0, 2), (1, 2))[byte % 3]


def dual_first(chosen, other):
    # Original dual vectors on q4,q5 in the dual of the new pair.
    # q6 = -q4-q5 over the integers, which reduces to q4+q5 in this field.
    return {(0, 1): (1,), (1, 0): (2,), (0, 2): (1, 2),
            (2, 0): (2,), (1, 2): (1, 2), (2, 1): (1,)}[chosen, other]


def input_record(word, marks):
    allowed, expansions = set(), []
    for pos, (site, mark) in enumerate(zip(word, marks)):
        if site not in C.OLD or mark == 0:
            expansions.append((mark,))
        elif mark in (1, 2):
            pair = first_basis(word, pos)
            chosen, other = pair[mark - 1], pair[2 - mark]
            allowed.add(3 * site + chosen)
            expansions.append(dual_first(chosen, other))
        else:
            # The y, z, d families each have labels 4, 5, 6 in order.
            allowed.add(3 * site + (mark - 3) % 3)
            expansions.append((mark,))
    return allowed, product(*expansions)


def verify_socle_allocation():
    data = json.loads((relocated.HERE / "relabeled_single_reverse_profile.json").read_text())
    for i, j, leaf, h, label in data["crossed_changes"]:
        if label < 0:
            del profile.cross[i, j, leaf, h]
        else:
            profile.cross[i, j, leaf, h] = label
    ops = SingleQuotientCheckerboard(profile, reverse_private_exits=True)
    C.verify(profile, operations=ops)
    face = RootedMatrix(ops)
    words = C.words_by_sector(profile)
    for sector, degree in (("old2", 5), ("old3", 3), ("sat3", 3)):
        face.build_sector(sector, words[sector], degree)
    relocated.fourth_words(face, words)
    allocation = json.loads((relocated.HERE / "relabeled_old_leaf_socles.json").read_text())
    readings = {(tuple(word), tuple(marks)): label for word, marks, label in allocation["readings"]}
    assert len(readings) == len(allocation["readings"]) == 919
    assert set(readings) <= set(face.physical)
    counts = Counter(readings.values())
    assert max(counts.values()) <= 80
    minor = C.Matrix(ops)
    for (word, marks) in face.physical:
        allowed, originals = input_record(word, marks)
        if (word, marks) in readings:
            assert readings[word, marks] in allowed
            continue
        column = {}
        for ordinary_marks in originals:
            for row, x in face.physical[word, ordinary_marks].items():
                value = column.get(row, 0) ^ x
                if value:
                    column[row] = value
                else:
                    column.pop(row, None)
        minor.columns["complement"].append(column)
    result = minor.ranks(("complement",))
    assert result["rank"] == result["source_dimension"] == 17591
    print(json.dumps({"field": "GF(256), 0x11b", "seed": 1, "source": len(face.physical),
                      "readings": len(readings), "counts_by_old_site_and_leaf":
                      [[counts[3*i+l] for l in range(3)] for i in C.OLD],
                      "complement_rank": result["rank"],
                      "augmented_rank": result["rank"] + len(readings)}, indent=2))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ordinary-old", action="store_true",
                        help="also orient the 211 occupied ordinary/third-old cells")
    parser.add_argument("--single-reverse", action="store_true",
                        help="replace the two reverse quotients at every private vertex")
    parser.add_argument("--relabeled", action="store_true",
                        help="replay both cyclic strands on the relabeled single-reverse profile")
    parser.add_argument("--terminal-triangles", action="store_true",
                        help="count the scalar triangles with an ordinary terminal")
    parser.add_argument("--socle-readings", action="store_true",
                        help="verify the 919 old-leaf norm coordinates")
    args = parser.parse_args()
    if args.socle_readings:
        verify_socle_allocation()
        return
    if args.terminal_triangles:
        verify_ordinary_terminals()
        return
    if args.relabeled:
        verify_relabeling()
        return
    model = SingleReverse if args.single_reverse else relocated.Actual
    operations = model(profile, reverse_private_exits=True)
    early = C.verify(
        profile, operations=operations
    )  # Preserve the published coefficient order.
    matrix = MarkedMatrix(operations)
    words = C.words_by_sector(profile)
    for name, degree in (("old2", 5), ("old3", 3), ("sat3", 3)):
        matrix.build_sector(name, words[name], degree)
    relocated.fourth_words(matrix, words)
    order = ("old4", "sat4", "old2", "old3", "sat3")
    existing_rows = len(matrix.row_ids)
    selected_columns = dict(matrix.opposite_columns)
    if args.ordinary_old:
        selected_columns.update(matrix.ordinary_old_columns)
    opposite_upper_rows = {
        row
        for (sites, upper, cuts), row in matrix.row_ids.items()
        if (sites[0] not in C.OLD and sites[1] not in C.OLD)
        or (args.ordinary_old and ordinary_old_cell(*sites[:2]))
    }
    frequency = Counter(
        row
        for family in matrix.columns.values()
        for col in family
        for row in col
        if row in opposite_upper_rows
    )
    assert set(frequency.values()) == {1}
    for index in selected_columns:
        column = matrix.columns["sat4"][index]
        for row in tuple(column):
            if row in opposite_upper_rows:
                del column[row]
    pairs = {(m, n) for m, n, _ in selected_columns.values()}
    assert len(pairs) == (811 if args.ordinary_old else 600)
    fixed = matrix.ranks(order)
    ranks = {}
    projections = {}
    for test in ("common", "checkerboard", "both"):
        count = 0
        for index, (m, n, marked) in selected_columns.items():
            im = profile.satellites[m]
            second_index = n if n in C.OLD else profile.satellites[n].index_on_arc
            forward = (im.index_on_arc + second_index) % 2 == 0
            enabled = (
                marked in (m, n)
                or test == "both"
                or test == "checkerboard"
                and marked == (im.tail if forward else im.head)
            )
            column = matrix.columns["sat4"][index]
            if enabled:
                column[existing_rows + index] = 1
                count += 1
            else:
                column.pop(existing_rows + index, None)
        result = matrix.ranks(order)
        ranks[test] = result["rank"]
        projections[test] = count
    upper_bound = ranks["common"] + 2 * len(pairs)
    assert ranks["checkerboard"] == upper_bound
    print(
        json.dumps(
            {
                "field": "GF(256), 0x11b",
                "seed": 1,
                "single_reverse": args.single_reverse,
                "early_ranks": [v["full_rank_with_diagonal"] for v in early["early_comparisons"]],
                "weight_eight_incoming_rank": early["degree_seven_zero_upper_to_degree_six_one_upper"]["rank"],
                "fixed_rows": fixed["generated_nonzero_rows"],
                "fixed_rank": fixed["rank"],
                "source": result["source_dimension"],
                "cells": len(pairs),
                "projections": projections,
                "ranks": ranks,
                "maximum_single_orientation_rank": upper_bound,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
