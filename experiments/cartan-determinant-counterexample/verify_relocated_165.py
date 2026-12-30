"""Verify the redistributed regular upper cells and their low-dimensional comparisons."""

from collections import Counter
from itertools import product
from functools import cache
from pathlib import Path
import json
import sys

import verify_terminal_exchange_165 as base

HERE = Path(__file__).resolve().parent
C, P = base.C, base.PROFILE
DATA = json.loads((HERE / "relocated_165_profile.json").read_text())
ADD = set(map(tuple, DATA["added_regular_oriented"]))
DROP = set(map(tuple, DATA["deleted_old_to_decreasing_ordinary"]))
ORIGINAL_VACANCIES = {tuple(sorted(cell)) for cell in P.removed} | base.ENTRANCES
EMPTY = (ORIGINAL_VACANCIES - {tuple(sorted(cell)) for cell in ADD}) | DROP


class Actual(base.Operations):
    @cache
    def merge(self, i, middle, j, a, b):
        old = super().merge(i, middle, j, a, b)
        if (i, j) in DROP:
            return ()
        if (i, j) in ADD:
            return ((("new-regular", 0), a, b, 1),)
        return old

    @cache
    def extension(self, i, j, a, b):
        # Higher-cut consequences of the private terminal and initial operations.
        out = list(super().extension(i, j, a, b))
        if i not in C.OLD and P.private(i) and a == 3:
            for v, l in base.PRIVATE:
                if i == v:
                    for r in C.right_mixed(b, l):
                        for h in (1, 2):
                            out.append(
                                (("newterminal", l), 3 - h, r, base.fresh(i, l, h))
                            )
        if i in C.OLD and j not in C.OLD and P.private(j):
            for h in range(P.initial_tests):
                if a in (9, 10, 11):
                    out.append(
                        (("initial", h), 1, b, self.coefficient("init", j, h, a - 6))
                    )
                if a in (6, 7) and b in (1, 2, 3):
                    if b in (1, 2):
                        out.append(
                            (
                                ("initial", h),
                                1,
                                0,
                                self.coefficient("initmix", j, h, a - 5, b),
                            )
                        )
                    else:
                        for k in (1, 2):
                            out.append(
                                (
                                    ("initial", h),
                                    1,
                                    3 - k,
                                    self.coefficient("initmix", j, h, a - 5, k),
                                )
                            )
                if a in (1, 2) and b == 3:
                    for k in (1, 2):
                        out.append(
                            (
                                ("initial", h),
                                0,
                                3 - k,
                                self.coefficient("initmix", j, h, a, k),
                            )
                        )
        return out


class AllIncreasing(Actual):
    @cache
    def merge(self, i, middle, j, left, right):
        original = super().merge(i, middle, j, left, right)
        if i in C.OLD or j in C.OLD:
            return original
        first, last = P.satellites[i], P.satellites[j]
        if (first.tail, first.head) != (last.head, last.tail):
            return original
        if first.tail > first.head:
            return ()
        if (i, j) in ADD:
            return original
        return ((("reoriented-regular", 0), left, right, 1),)


def mirror_bounds():
    result = Counter()
    for (i, j), sites in P.on_arc.items():
        if i < j:
            continue
        labels = Counter(
            l for l, h in P.left_copies[i, j] if (i, j, l, h) not in P.cross
        )
        assert sum(labels.values()) == 4 and max(labels.values()) == 2
        exits = sum(len(P.private_exits[v]) for v in sites if P.private(v))
        result[i] += max(12, 18 - 2 * exits)
    assert dict(result) == {1: 14, 2: 32, 3: 46, 4: 58}
    return result


def local_counts():
    old = 0
    third_old = 0
    inc_priv = inc_ord = dec_priv = dec_ord = 0
    reduced = base.lower_bounds()
    counts = Counter(v for v, h in base.SOURCES)
    active = Counter()
    for v, dests in P.private_exits.items():
        s = P.satellites[v]
        if s.tail < s.head:
            active[s.tail, s.head] += len(dests)
    for v, w in ADD:
        if v not in C.OLD:
            s = P.satellites[v]
            assert s.tail < s.head and w not in C.OLD
            active[s.tail, s.head] += 1
    for (i, j), sites in P.on_arc.items():
        if i < j:
            old += max(0, 54 - 2 * active[i, j])
        for k in set(C.OLD) - {i, j}:
            empty_count = sum(tuple(sorted((v, k))) in EMPTY for v in sites)
            third_old += 2 * max(0, empty_count - (4 if i < j else 3))
        for v in sites:
            s = P.satellites[v]
            ks = [*P.on_arc[j, i], *(k for k in C.OLD if k not in (i, j))]
            n = sum(tuple(sorted((k, v))) in EMPTY for k in ks)
            if P.private(v):
                t = sum(w == v for w, l in base.PRIVATE)
                if i < j:
                    inc_priv += 2 * n + max(2, 4 - 2 * t)
                else:
                    dec_priv += max(0, 2 * n - t)
            else:
                reverse = (
                    set(C.LEAVES) - {P.omitted_leaf[v]}
                    if v in P.omitted_leaf
                    else {0}
                    if i > j and s.index_on_arc == 0
                    else {0, 1}
                )
                term = set(C.LEAVES) - reverse if v not in P.omitted_leaf else set()
                term |= {l for w, l in base.ORDINARY if v == w}
                h = (1 if i > j and 1 <= s.index_on_arc <= 3 else 2) - counts[v]
                if i < j:
                    sz = max(0, 6 - len(reverse | term) - h) + n
                    ff = 2 * max(0, 2 - len(term))
                    inc_ord += max(0, sz - 3, sz + ff - 4)
                else:
                    dec_ord += max(0, 6 - len(reverse | term) - len(term) - h + n - 4)
    third = reduced["head_third_terms"]
    return {
        "active_forward_cells": sum(active.values()),
        "active_by_arc": [[i, j, k] for (i, j), k in sorted(active.items())],
        "old_first_original_placement": old,
        "old_first_extra_old_middle": third_old,
        "marked_third_old": third_old,
        "increasing_private": inc_priv,
        "increasing_ordinary": inc_ord,
        "head_third": third,
        "decreasing_private": dec_priv,
        "decreasing_ordinary": dec_ord,
        "source_kernel": old
        + 2 * third_old
        + inc_priv
        + inc_ord
        + dec_priv
        + dec_ord
        + third,
        "excess_plus_bound": old
        + 2 * third_old
        + inc_priv
        + inc_ord
        + dec_priv
        + dec_ord
        + third
        - 813,
    }


def shared_old_rows():
    # Group possible readings by the marked old site and the two endpoints
    # of the upper produced through the opposite old vertex.
    groups = {kind: [0, 0, 0] for kind in ("diagonal", "increasing", "decreasing")}
    for i in C.OLD:
        for m, n in product(set(C.OLD) - {i}, repeat=2):
            t = sum(j > i and j not in (m, n) for j in C.OLD)
            sites = P.on_arc.get((m, n), ())
            k = sum(tuple(sorted((v, i))) in EMPTY for v in sites)
            kind = "diagonal" if m == n else "increasing" if m < n else "decreasing"
            copies = {"diagonal": 2, "increasing": 4, "decreasing": 3}[kind]
            row = groups[kind]
            row[0] += t
            row[1] += k
            row[2] += min(copies, t + k)
    assert list(groups.values()) == [[30, 0, 25], [30, 4, 34], [30, 115, 90]]
    active = 0
    for i, j in C.ARCS:
        if i >= j:
            continue
        for m in set(C.OLD) - {i, j}:
            for n in P.on_arc[j, i]:
                if tuple(sorted((m, n))) not in EMPTY and m not in P.private_exits[n]:
                    active += 1
    assert active == 47
    extended = (
        900
        - 2 * (91 + active)
        + 2 * len(EMPTY)
        - 2 * sum(row[2] for row in groups.values())
    )
    assert extended == 564
    return groups, extended


def fourth_words(matrix, words):
    for sector in ("old4", "sat4"):
        for word in words[sector]:
            seen = set()
            for pos, site in enumerate(word):
                for first in (1, 2) if site in C.OLD or P.private(site) else (1,):
                    marks = tuple(first if j == pos else 0 for j in range(4))
                    key = min((C.rotate(word, j), C.rotate(marks, j)) for j in range(4))
                    if key not in seen:
                        matrix.column(sector, word, marks)
                        seen.add(key)


def main():
    base_empty = set(map(lambda s: tuple(sorted(s)), P.removed)) | base.ENTRANCES
    assert len(ADD) == len(DROP) == 93
    assert all(tuple(sorted(e)) in base_empty for e in ADD)
    assert all(
        i in C.OLD and not P.private(v) and P.satellites[v].tail > P.satellites[v].head
        for i, v in DROP
    )
    assert EMPTY == (base_empty - {tuple(sorted(e)) for e in ADD}) | DROP
    all_increasing = "--all-increasing" in sys.argv
    model = AllIncreasing if all_increasing else Actual
    op = model(P, reverse_private_exits=True)
    early = C.verify(P, operations=op)
    print(
        "early ranks",
        [t["full_rank_with_diagonal"] for t in early["early_comparisons"]],
        early["degree_seven_zero_upper_to_degree_six_one_upper"],
        flush=True,
    )
    if all_increasing:
        print("mirror periods", dict(mirror_bounds()))
    if not all_increasing:
        counts = local_counts()
        groups, marked = shared_old_rows()
        complementary = sum(
            counts[key]
            for key in (
                "increasing_private",
                "increasing_ordinary",
                "head_third",
                "decreasing_private",
                "decreasing_ordinary",
            )
        )
        assert counts["active_forward_cells"] == 91 and complementary == 294
        assert marked + complementary - 813 == 45
        assert [
            item["full_rank_with_diagonal"] for item in early["early_comparisons"]
        ] == [
            340,
            1270,
        ]
        assert early["degree_seven_zero_upper_to_degree_six_one_upper"]["rank"] == 5680
        print(
            json.dumps(
                {
                    "group_counts": groups,
                    "old_marked_kernel": marked,
                    "complementary_bound": complementary,
                    "HC7_lower_bound": 45,
                }
            )
        )
    if "--full" in sys.argv:
        words = C.words_by_sector(P)
        m = C.Matrix(op)
        for name, d in (("old2", 5), ("old3", 3), ("sat3", 3)):
            m.build_sector(name, words[name], d)
        fourth_words(m, words)
        for order in (
            ("old4", "sat4"),
            ("old2", "old3", "sat3"),
            ("old4", "sat4", "old2", "old3", "sat3"),
        ):
            print("ninth", order, m.ranks(order), flush=True)


if __name__ == "__main__":
    main()
