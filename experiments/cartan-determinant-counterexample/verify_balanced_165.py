"""Verify the orbit-normalized incoming cyclic comparisons on the 165-site profile.

Run with standard Python 3.11+ next to balanced_165_profile.json. The calculation
is exact in GF(2)[u]/(u^8+u^4+u^3+u+1). One persistent coefficient table gives
the actual product/extension coefficient each time the operation is used.
"""

import argparse
import json
import random
from collections import Counter, defaultdict
from dataclasses import dataclass
from functools import cache
from itertools import combinations, permutations, product
from pathlib import Path

OLD = range(5)
ARCS = tuple(permutations(OLD, 2))
# Old cofunctional basis: 1, q4,q5, y4,y5,y6, z4,z5,z6, d4,d5,d6.
# An ordinary satellite uses 0,1. A private uses 0,1,2,3 for its scalar,
# two first cofunctionals and exterior second cofunctional, respectively.
DEGREE = (0, 1, 1, 2, 2, 2, 2, 2, 2, 3, 3, 3)
LEAVES = range(3)  # indices for ordinary old leaves 4,5,6
FIELD_MODULUS = 0x11B


def field_product(a, b):
    result = 0
    while b:
        if b & 1:
            result ^= a
        a <<= 1
        if a & 256:
            a ^= FIELD_MODULUS
        b >>= 1
    return result


MUL = tuple(bytes(field_product(a, b) for b in range(256)) for a in range(256))
INV = (0,) + tuple(MUL[a].index(1) for a in range(1, 256))


@dataclass(frozen=True)
class Satellite:
    tail: int
    head: int
    index_on_arc: int
    kind: str


class Profile:
    def __init__(self, data):
        self.satellites = {}
        self.on_arc = defaultdict(list)
        self.omitted_leaf = {}
        self.private_exits = defaultdict(set)
        self.initial_tests = data["private_initial_y_tests"]
        assert self.initial_tests == 2 and data["private_terminal_source_tests"] == 0
        for i, j in ARCS:
            orientation = "increasing" if i < j else "decreasing"
            counts = data[f"satellites_per_{orientation}_arc"]
            ordinary = []
            for kind in ("original", "private", "extra"):
                for _ in range(counts[kind]):
                    v = 5 + len(self.satellites)
                    self.satellites[v] = Satellite(i, j, len(self.on_arc[i, j]), kind)
                    self.on_arc[i, j].append(v)
                    if kind != "private":
                        ordinary.append(v)
            if i < j:
                for index in range(len(ordinary) - 3, len(ordinary)):
                    self.omitted_leaf[ordinary[index]] = index % 3

        counts = data["old_left_leaf_counts"]
        self.left_copies = {}
        for i, j in ARCS:
            if [i, j] == counts["decreasing_swap_at_zero_based"]:
                multiplicities = counts["swapped_counts"]
            else:
                multiplicities = counts["increasing" if i < j else "decreasing"]
            self.left_copies[i, j] = [
                (leaf, h)
                for leaf, count in enumerate(multiplicities)
                for h in range(count)
            ]
        self.cross = {}
        for i, j, leaf, h, m in data["crossed_left_leaves"]:
            assert (leaf, h) in self.left_copies[i, j] and m in LEAVES
            assert (i, j, leaf, h) not in self.cross
            self.cross[i, j, leaf, h] = m
        for i, j, k, n in data["private_third_old_uppers"]:
            private = [v for v in self.on_arc[i, j] if self.private(v)]
            assert len({i, j, k}) == 3 and k in OLD and 1 <= n <= len(private)
            for v in private[:n]:
                assert k not in self.private_exits[v]
                self.private_exits[v].add(k)
        self.removed = {frozenset(pair) for pair in data["removed_upper_pairs"]}
        assert len(self.removed) == len(data["removed_upper_pairs"]) == 110
        for pair in self.removed:
            a, b = sorted(pair)
            assert b in self.satellites and (
                not self.private(b) or a in self.satellites and not self.private(a)
            )
            if a in OLD:
                site = self.satellites[b]
                assert a not in (site.tail, site.head)
            else:
                first, second = self.satellites[a], self.satellites[b]
                assert (first.tail, first.head) == (second.head, second.tail)
        assert len(self.cross) == 100 and self.matched_crosses() == 45
        assert len(self.satellites) == 160 and len(self.omitted_leaf) == 30
        assert sum(map(len, self.private_exits.values())) == 38

    def private(self, v):
        return self.satellites[v].kind == "private"

    def matched_crosses(self):
        return sum(
            self.cross.get((j, i, ll, hh)) == leaf
            for (i, j, leaf, h), m in self.cross.items()
            if i < j
            for ll, hh in self.left_copies[j, i]
            if ll == m
        )

    def lower(self, i, j):
        if i in OLD and j in OLD:
            return i != j
        if i in OLD:
            return self.satellites[j].tail == i
        if j in OLD:
            return self.satellites[i].head == j
        return False

    def cut_basis(self, v):
        if v in OLD:
            return range(12)
        return range(4 if self.private(v) else 2)


def reads_first(a, leaf):
    # q6 = -q4-q5, and all signs reduce to plus in this field.
    return a in (1, 2) and (leaf == 2 or a == leaf + 1)


def left_quotient(a, leaf):
    if reads_first(a, leaf):
        return (1,)
    return (3,) if a == 6 + leaf else ()


def left_extension(a, leaf):
    if a == 3 + leaf:
        return (1,)
    return (3,) if a == 9 + leaf else ()


def right_pure(b, leaf):
    if b == 6 + leaf:
        return (0,)
    return (1,) if b == 9 + leaf else ()


def right_mixed(b, leaf):
    if reads_first(b, leaf):
        return (0,)
    return (1,) if b == 3 + leaf else ()


class Operations:
    def __init__(self, profile, seed=1):
        self.p = profile
        self.state = seed

    @cache
    def coefficient(self, name, *coordinates):
        self.state = self.state * 48271 % 2147483647
        return 1 + self.state % 255

    @cache
    def merge(self, i, k, j, a, b):
        """Merge two successive lowers through their scalar middle k."""
        if frozenset((i, j)) in self.p.removed:
            return ()
        outputs = []

        def put(upper, left=a, right=b):
            outputs.append(
                (upper, left, right, self.coefficient("prod", i, k, j, upper))
            )

        if i in OLD and j in OLD:
            for h in range(2 if i == j else 4 if i < j else 3):
                put(("P", h))
            if i != j:
                for leaf, h in self.p.left_copies[i, j]:
                    if (i, j, leaf, h) not in self.p.cross:
                        for left in left_quotient(a, leaf):
                            put(("L", leaf, h), left, b)
        elif i not in OLD and j in OLD:
            v = self.p.satellites[i]
            if self.p.private(i):
                if j == v.tail:
                    for h in range(2):
                        if a == h + 1 or a == 3:
                            put(("Q", h), 1 if a < 3 else 3, b)
                elif j in self.p.private_exits[i]:
                    put(("P", 0))
            elif j != v.head:
                put(("P", 0))
        elif i in OLD and j not in OLD:
            v = self.p.satellites[j]
            if i == v.head:
                if self.p.private(j):
                    if b:
                        for leaf in (0, 1):
                            for left in left_quotient(a, leaf):
                                put(("L/K", leaf), left, b)
                else:
                    if j in self.p.omitted_leaf:
                        labels = [
                            leaf for leaf in LEAVES if leaf != self.p.omitted_leaf[j]
                        ]
                    else:
                        labels = range(
                            1 if v.tail > v.head and v.index_on_arc == 0 else 2
                        )
                    for leaf in labels:
                        for left in left_quotient(a, leaf):
                            put(("L", leaf, 0), left, b)
            elif i != v.tail:
                put(("P", 0))
        else:
            put(("P", 0))
        return outputs

    @cache
    def extension(self, i, j, a, b):
        """Replace a lower by an upper, consuming two adjacent cut degrees."""
        outputs = []
        coef = self.coefficient

        def put(upper, left, right, scalar):
            outputs.append((upper, left, right, scalar))

        if i in OLD and j in OLD:
            for h in range(4 if i < j else 3):
                upper = ("P", h)
                if DEGREE[a] == 2:
                    put(upper, 0, b, coef("alpha", i, j, h, a))
                if DEGREE[b] == 2:
                    put(upper, a, 0, coef("beta", i, j, h, b))
                if DEGREE[a] == DEGREE[b] == 1:
                    put(upper, 0, 0, coef("mixedP", i, j, h, a, b))
            for leaf in LEAVES if i < j else (0,):
                for right in right_pure(b, leaf):
                    put(("R", leaf), a, right, coef("pureR", i, j, leaf))
                if DEGREE[a] == 1:
                    for right in right_mixed(b, leaf):
                        put(("R", leaf), 0, right, coef("mixedR", i, j, leaf, a))
            for leaf, h in self.p.left_copies[i, j]:
                upper = ("L", leaf, h)
                m = self.p.cross.get((i, j, leaf, h))
                if m is not None:
                    for left in left_quotient(a, leaf):
                        for right in right_pure(b, m):
                            put(upper, left, right, coef("LRpure", i, j, leaf, h))
                    for left in left_extension(a, leaf):
                        for right in right_mixed(b, m):
                            put(upper, left, right, coef("LRmix", i, j, leaf, h))
                else:
                    if DEGREE[b] == 2:
                        for left in left_quotient(a, leaf):
                            put(upper, left, 0, coef("pureL", i, j, leaf, h, b))
                    if DEGREE[b] == 1:
                        for left in left_extension(a, leaf):
                            put(upper, left, 0, coef("mixedL", i, j, leaf, h, b))
        elif i in OLD:
            v = self.p.satellites[j]
            if self.p.private(j):
                initial = self.p.initial_tests
            else:
                initial = 3 if v.tail > v.head or v.kind == "extra" else 0
            for h in range(initial):
                if 3 <= a < 6:
                    put(("initial", h), 0, b, coef("init", j, h, a))
                if a in (1, 2) and b in (1, 2):
                    put(("initial", h), 0, 0, coef("initmix", j, h, a, b))
            if self.p.private(j) and b == 3:
                put(("common", 0), a, 0, 1)
        else:
            v = self.p.satellites[i]
            if self.p.private(i):
                return ()
            labels = [leaf for leaf in LEAVES if leaf != self.p.omitted_leaf.get(i)]
            for leaf in labels:
                for right in right_pure(b, leaf):
                    put(("R", leaf), a, right, 1)
                if a == 1:
                    for right in right_mixed(b, leaf):
                        put(("R", leaf), 0, right, coef("terminalmix", i, leaf))
            if 3 <= b < 9:
                source_copies = 1 if v.tail > v.head and 1 <= v.index_on_arc <= 3 else 2
                for h in range(source_copies):
                    # The fourth source functional pulls back to z4+z5+z6.
                    put(("source", h), a, 0, coef("terminal", i, h, min(b, 6)))
        return outputs


class SocleComparison(Operations):
    """Disable incoming operations to the upper copies selected in either specialization."""

    def __init__(self, profile, *, reverse_private_exits=False):
        super().__init__(profile)
        self.switched = set()
        self.terminal = set()
        self.old_first = Counter()
        self.initial_copies = 0
        for m, site in profile.satellites.items():
            i, j = site.tail, site.head
            others = [k for k in OLD if k not in (i, j)]
            if profile.private(m):
                others = [k for k in others if k in profile.private_exits[m]]
            if i < j:
                others.extend(profile.on_arc[j, i])
            for end in others:
                if frozenset((m, end)) not in profile.removed:
                    self.switched.add((m, j, end, ("P", 0)))
                    self.old_first[i] += 2
            if profile.private(m):
                continue
            if i > j or site.kind == "extra":
                self.initial_copies += 3
                self.old_first[j] += 6
            if m in profile.omitted_leaf:
                labels = [leaf for leaf in LEAVES if leaf != profile.omitted_leaf[m]]
            else:
                labels = range(1 if i > j and site.index_on_arc == 0 else 2)
            for leaf in labels:
                self.terminal.add((m, j, leaf))
                self.old_first[i] += 2
        assert (len(self.switched), self.initial_copies, len(self.terminal)) == (
            858,
            300,
            210,
        )
        assert [self.old_first[i] for i in OLD] == [802, 670, 544, 422, 298]
        if reverse_private_exits:
            for v, dests in profile.private_exits.items():
                site = profile.satellites[v]
                for k in dests:
                    self.switched.remove((v, site.head, k, ("P", 0)))
                    self.switched.add((k, site.tail, v, ("P", 0)))
                    self.old_first[site.tail] -= 2
                    self.old_first[site.head] += 2
            assert sum(map(len, profile.private_exits.values())) == 38
            assert len(self.switched) == 858

    @cache
    def coefficient(self, name, *coordinates):
        # Advance the original generator even for a coefficient set to zero.
        value = super().coefficient(name, *coordinates)
        if name == "initmix" or (name == "prod" and coordinates in self.switched):
            return 0
        return value

    @cache
    def extension(self, i, j, a, b):
        outputs = super().extension(i, j, a, b)
        return tuple(
            (tag, left, right, scalar)
            for tag, left, right, scalar in outputs
            if not (tag[0] == "initial" and not self.p.private(j))
            and not (tag[0] == "R" and (i, j, tag[1]) in self.terminal)
        )


SUBSTITUTED_ARC = (2, 0)
SUBSTITUTED_LEAVES = ((0, 3), (1, 1))
REPLACED_OUTPUTS = {("L", leaf, copy) for leaf, copy in SUBSTITUTED_LEAVES}


class SubstitutedOperations(Operations):
    @cache
    def merge(self, i, middle, j, left, right):
        outputs = super().merge(i, middle, j, left, right)
        if (i, j) != SUBSTITUTED_ARC:
            return outputs
        outputs = [entry for entry in outputs if entry[0] not in REPLACED_OUTPUTS]
        if left in (1, 2) and right in (1, 2):
            scalar = self.coefficient("positive", i, middle, j)
            outputs.append((("positive",), left, right, scalar))
        return outputs

    @cache
    def extension(self, i, j, left, right):
        outputs = super().extension(i, j, left, right)
        if (i, j) != SUBSTITUTED_ARC:
            return outputs
        outputs = [entry for entry in outputs if entry[0] not in REPLACED_OUTPUTS]
        if DEGREE[right] == 2:
            for leaf, copy in SUBSTITUTED_LEAVES:
                for residual in left_quotient(left, leaf):
                    # A basis of the pullback is y_4,y_5,y_6 and z_4+z_5+z_6.
                    scalar = self.coefficient(
                        "source-read", i, j, leaf, copy, min(right, 6)
                    )
                    outputs.append((("source", leaf, copy), residual, 0, scalar))
        return outputs


def rotate(word, k):
    return word[k:] + word[:k]


def necklace(word):
    return min(rotate(word, k) for k in range(len(word)))


def words_by_sector(profile):
    old2 = {necklace(w) for w in permutations(OLD, 2)}
    old3 = {necklace(w) for w in permutations(OLD, 3)}
    old4 = {
        necklace(w)
        for w in product(OLD, repeat=4)
        if all(profile.lower(w[k - 1], w[k]) for k in range(4))
    }
    sat3 = {(s.tail, v, s.head) for v, s in profile.satellites.items()}
    sat4 = set()
    for v, s in profile.satellites.items():
        for k in list(OLD) + profile.on_arc[s.head, s.tail]:
            if profile.lower(s.head, k) and profile.lower(k, s.tail):
                sat4.add(necklace((s.tail, v, s.head, k)))
    return {
        name: sorted(family)
        for name, family in (
            ("sat4", sat4),
            ("sat3", sat3),
            ("old2", old2),
            ("old3", old3),
            ("old4", old4),
        )
    }


class Matrix:
    def __init__(self, operations):
        self.operations = operations
        self.row_ids = {}
        self.columns = defaultdict(list)
        self.divided_periods = 0

    def column(self, sector, word, cuts):
        vector = {}
        seen = set()

        def add(sites, upper, marks, value):
            key = (sites, upper, marks)
            row = self.row_ids.setdefault(key, len(self.row_ids))
            vector[row] = vector.get(row, 0) ^ value

        for offset in range(len(word)):
            sites = rotate(word, offset)
            marks = rotate(cuts, offset)
            if (sites, marks) in seen:
                continue
            seen.add((sites, marks))
            i, j = sites[:2]
            if len(word) < 4:
                for upper, a, b, c in self.operations.extension(i, j, *marks[:2]):
                    add(sites, upper, (a, b) + marks[2:], c)
            if len(word) >= 3 and marks[1] == 0:
                for upper, a, b, c in self.operations.merge(
                    i, j, sites[2], marks[0], marks[2]
                ):
                    add((i,) + sites[2:], upper, (a, b) + marks[3:], c)
        if len(seen) != len(word):
            # The two periods have equal signed faces before reduction mod two:
            # the lower letters are suspended to even degree and all cuts are scalar.
            assert len(word) == 4 and len(seen) == 2 and cuts == (0, 0, 0, 0)
            self.divided_periods += 1
        self.columns[sector].append({row: c for row, c in vector.items() if c})

    def build_sector(self, sector, words, degree, positive=False):
        for word in words:
            bases = [
                (0,) if degree == 0 else self.operations.p.cut_basis(v) for v in word
            ]
            for cuts in product(*bases):
                if sum(DEGREE[a] for a in cuts) == degree and (
                    not positive or 0 not in cuts
                ):
                    self.column(sector, word, cuts)

    def ranks(self, order):
        # Small-support rows first keep field elimination sparse. This only
        # permutes rows and does not affect the normalized incidence matrix.
        frequency = Counter(
            row for family in self.columns.values() for col in family for row in col
        )
        ordering = {
            r: i
            for i, r in enumerate(sorted(frequency, key=lambda r: (frequency[r], r)))
        }
        pivots = {}
        increments = {}
        for sector in order:
            preceding = len(pivots)
            for col in self.columns[sector]:
                vec = {ordering[row]: c for row, c in col.items()}
                while vec:
                    row = min(vec)
                    lead = vec[row]
                    if row not in pivots:
                        scale = MUL[INV[lead]]
                        pivots[row] = {r: scale[c] for r, c in vec.items()}
                        break
                    scale = MUL[lead]
                    for r, c in pivots[row].items():
                        value = vec.get(r, 0) ^ scale[c]
                        if value:
                            vec[r] = value
                        else:
                            vec.pop(r, None)
            increments[sector] = len(pivots) - preceding
        dims = {sector: len(self.columns[sector]) for sector in order}
        return {
            "source_dimensions": dims,
            "rank_increments": increments,
            "source_dimension": sum(dims.values()),
            "rank": len(pivots),
            "generated_nonzero_rows": len(frequency),
            "periodic_columns_divided_by_two": self.divided_periods,
        }


def verify(profile, *, one_positive=False, operations=None):
    sector_words = words_by_sector(profile)
    if one_positive:
        for leaf, copy in SUBSTITUTED_LEAVES:
            assert (leaf, copy) in profile.left_copies[SUBSTITUTED_ARC]
            assert (*SUBSTITUTED_ARC, leaf, copy) not in profile.cross
    if operations is None:
        operations = (
            SubstitutedOperations(profile) if one_positive else Operations(profile)
        )
    whole = Matrix(operations)
    # Enumerating all sectors before elimination fixes the order in which new
    # operation coordinates obtain values from the recurrence.
    for sector, degree in (
        ("sat4", 0),
        ("sat3", 2),
        ("old2", 4),
        ("old3", 2),
        ("old4", 0),
    ):
        whole.build_sector(sector, sector_words[sector], degree)
    order = ("old2", "old3", "old4", "sat3", "sat4")
    full = whole.ranks(order)
    expected = {"old2": 480, "old3": 600, "old4": 70, "sat3": 3450, "sat4": 1080}
    assert full["source_dimensions"] == full["rank_increments"] == expected
    assert full["periodic_columns_divided_by_two"] == 10

    # The early comparisons split off fixed diagonal-trace isomorphisms in
    # dimensions 120 and 60 respectively. Compute their remaining blocks:
    # positive reciprocal cuts, plus all triangle cuts in the indicated degree.
    early = []
    for reciprocal_degree, triangle_degree, diagonal, expected_rank in (
        (2, 0, 120, 220),
        (3, 1, 60, 1210),
    ):
        matrix = Matrix(operations)
        matrix.build_sector(
            "old2", sector_words["old2"], reciprocal_degree, positive=True
        )
        for sector in ("old3", "sat3"):
            matrix.build_sector(sector, sector_words[sector], triangle_degree)
        result = matrix.ranks(("old2", "old3", "sat3"))
        assert (
            result["source_dimension"]
            == result["generated_nonzero_rows"]
            == result["rank"]
            == expected_rank
        )
        result["diagonal_rank_from_old_comparison"] = diagonal
        result["full_rank_with_diagonal"] = diagonal + result["rank"]
        early.append(result)
    return {
        "field": "GF(2)[u]/(u^8+u^4+u^3+u+1)",
        "field_modulus_hex": hex(FIELD_MODULUS),
        "coefficient_seed": 1,
        "coefficient_rule": "At first encounter take s=48271*s mod 2147483647 and use the field byte 1+s mod 255; reuse each actual coefficient in all three calculations.",
        "normalization": "Each scalar old four-word ijij is divided by its two equal signed periods before reduction mod 2.",
        "old_sites": 5,
        "original_ordinary_sites": 50,
        "private_sites": 50,
        "additional_ordinary_sites": 60,
        "crossed_physical_left_leaves": len(profile.cross),
        "matched_crossed_upper_pairs": profile.matched_crosses(),
        "removed_reciprocal_upper_pairs": len(profile.removed),
        "early_comparisons": early,
        "degree_seven_zero_upper_to_degree_six_one_upper": full,
    }


MARKED_PRIME = 1009
MARKED_SEED = 42
LEAF_ROWS = ((1, 0), (0, 1), (-1, -1))


def rref(matrix):
    import numpy as np

    reduced = np.array(matrix, dtype=np.int64) % MARKED_PRIME
    pivots = []
    for column in range(reduced.shape[1]):
        row = len(pivots)
        nonzero = np.flatnonzero(reduced[row:, column])
        if not len(nonzero):
            continue
        first = row + nonzero[0]
        reduced[[row, first]] = reduced[[first, row]]
        inverse = pow(int(reduced[row, column]), -1, MARKED_PRIME)
        reduced[row] = reduced[row] * inverse % MARKED_PRIME
        coefficients = reduced[:, column].copy()
        coefficients[row] = 0
        reduced = (reduced - coefficients[:, None] * reduced[row]) % MARKED_PRIME
        pivots.append(column)
    return reduced, pivots


def marked_space(profile, source, target, randomizer):
    import numpy as np

    middles = [v for v in OLD if v not in (source, target)] + profile.on_arc[
        source, target
    ]
    leaves = [
        leaf
        for leaf, copy in profile.left_copies[source, target]
        if (source, target, leaf, copy) not in profile.cross
    ]
    parallel = 4 if source < target else 3
    matrix = []
    for label in [None] * parallel + leaves:
        coefficients = [randomizer.randrange(1, MARKED_PRIME) for _ in middles]
        readings = ((1, 0), (0, 1)) if label is None else (LEAF_ROWS[label],)
        for reading in readings:
            matrix.append([weight * x for weight in coefficients for x in reading])
    reduced, pivots = rref(matrix)
    free = [column for column in range(reduced.shape[1]) if column not in pivots]
    kernel = np.zeros((reduced.shape[1], len(free)), dtype=np.int64)
    kernel[free, np.arange(len(free))] = 1
    kernel[pivots, :] = -reduced[: len(pivots), free] % MARKED_PRIME
    evaluations = {
        middle: kernel[2 * i : 2 * i + 2] for i, middle in enumerate(middles)
    }
    fixed_line_bound = (
        len(middles)
        - parallel
        - len(leaves)
        + max(leaves.count(label) for label in LEAVES)
    )
    return evaluations, len(free), fixed_line_bound


def verify_marked_corners(profile):
    import numpy as np

    certificate = json.loads(
        Path(__file__).with_name("marked_165_operations.json").read_text()
    )
    assert certificate["prime"] == MARKED_PRIME and certificate["seed"] == MARKED_SEED
    arcs = list(combinations(OLD, 2))
    assert [tuple(entry["arc"]) for entry in certificate["arcs"]] == arcs
    randomizer = random.Random(MARKED_SEED)
    operations = []
    cells = set()
    for entry, (i, j) in zip(certificate["arcs"], arcs):
        left, left_dim, fixed_dim = marked_space(profile, i, j, randomizer)
        right, right_dim, _ = marked_space(profile, j, i, randomizer)
        assert (left_dim, right_dim) == (15, 8)
        matrices = []
        for m, n, a, b in entry["operations"]:
            assert m in profile.on_arc[i, j] and n in profile.on_arc[j, i]
            assert frozenset((m, n)) not in profile.removed
            right_reading = (a * right[n][0] + b * right[n][1]) % MARKED_PRIME
            matrices.append(np.kron(left[m], right_reading) % MARKED_PRIME)
            cells.add((m, n))
        _, pivots = rref(np.vstack(matrices))
        dimension = left_dim * right_dim
        sharp_bound = max((dimension + 1) // 2, fixed_dim * right_dim)
        assert len(matrices) == sharp_bound == entry["sharp_lower_bound"]
        assert len(pivots) == entry["rank"] == entry["source"] == dimension
        operations.append(len(matrices))
    return {
        "prime": MARKED_PRIME,
        "seed": MARKED_SEED,
        "per_arc_operations": operations,
        "total_operations": sum(operations),
        "distinct_cells": len(cells),
        "verified_rank_per_arc": 120,
        "old_pairs": len(arcs),
    }


def reduced_counts(profile):
    marked_paths = Counter()
    two_uppers = Counter()
    leaves_after_crossing = {}
    needed = []
    for i, j in combinations(OLD, 2):
        exits = sum(len(profile.private_exits.get(m, ())) for m in profile.on_arc[i, j])
        leaves = Counter(
            label
            for label, copy in profile.left_copies[i, j]
            if (i, j, label, copy) not in profile.cross
        )
        leaves_after_crossing[f"{i},{j}"] = [leaves[label] for label in LEAVES]
        needed.append((30 if max(leaves.values()) == 2 else 27) - exits)
        for m in profile.on_arc[i, j]:
            for n in profile.on_arc[j, i]:
                if frozenset((m, n)) in profile.removed:
                    continue
                satellite = profile.satellites[n]
                if not profile.private(n):
                    reverse_leaves = 1 if satellite.index_on_arc == 0 else 2
                    two_uppers[
                        "opposite then terminal, private"
                        if profile.private(m)
                        else "opposite then terminal, ordinary"
                    ] += reverse_leaves
                    if not profile.private(m) and satellite.index_on_arc in (1, 2, 3):
                        marked_paths[i, j] += 1
                if profile.satellites[m].kind == "extra":
                    key = (
                        "initial then opposite, private"
                        if profile.private(n)
                        else "initial then opposite, ordinary"
                    )
                    two_uppers[key] += 3
    for v, site in profile.satellites.items():
        if profile.private(v) or (site.tail < site.head and site.kind != "extra"):
            continue
        unrelated = [k for k in OLD if k not in (site.tail, site.head)]
        two_uppers["initial then third-old"] += 3 * sum(
            frozenset((v, k)) not in profile.removed for k in unrelated
        )
        num_matches = 1 if site.tail > site.head and site.index_on_arc == 0 else 2
        two_uppers["initial then terminal"] += 3 * num_matches
    first_choices = {
        "initial then third-old": 4,
        "initial then terminal": 3,
        "initial then opposite, ordinary": 3,
        "initial then opposite, private": 4,
        "opposite then terminal, ordinary": 3,
        "opposite then terminal, private": 4,
    }
    two_scalar = sum(two_uppers.values())
    two_first = sum(count * first_choices[key] for key, count in two_uppers.items())
    assert (two_scalar, two_first) == (2910, 10005)
    assert needed == [25, 24, 24, 27, 27, 25, 25, 29, 28, 25]
    assert [marked_paths[0, j] for j in range(1, 5)] == [17, 19, 18, 19]
    assert sum(marked_paths.values()) == 186
    return {
        "weight_eight": [5680, 6240, 560],
        "weight_nine": [18510, 20280, 2274],
        "two_upper_words_by_type": two_uppers,
        "two_upper_scalar_and_first_dimensions": [two_scalar, two_first],
        "cyclic_decrease_lower_bounds": [
            2736 + two_scalar,
            2736 + 2 * (162 + 38) + two_first,
        ],
        "ordinary_first_paths_starting_at_zero": sum(
            marked_paths[0, j] for j in range(1, 5)
        ),
        "remaining_old_leaf_counts": leaves_after_crossing,
        "necessary_scalar_cells_per_arc": needed,
        "necessary_scalar_cells": sum(needed),
    }


if __name__ == "__main__":
    data = json.loads(Path(__file__).with_name("balanced_165_profile.json").read_text())
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument(
        "--reduced-comparison",
        action="store_true",
        help="omit 1,368 uppers, retaining the 38 active private exits to unrelated old bricks",
    )
    modes.add_argument(
        "--socle-comparison",
        action="store_true",
        help="verify the 1,368 simultaneously selected upper copies",
    )
    modes.add_argument(
        "--marked-corners",
        action="store_true",
        help="verify the 612 listed degree-three operations over GF(1009)",
    )
    modes.add_argument(
        "--one-positive",
        action="store_true",
        help="replace two old leaf outputs and add one output detecting both first cuts",
    )
    args = parser.parse_args()
    profile = Profile(data)
    if args.marked_corners:
        result = verify_marked_corners(profile)
    elif args.socle_comparison or args.reduced_comparison:
        operations = SocleComparison(
            profile, reverse_private_exits=args.reduced_comparison
        )
        result = verify(profile, operations=operations)
        result["selected_upper_copies"] = (
            len(operations.switched)
            + operations.initial_copies
            + len(operations.terminal)
        )
        result["marked_tests_per_old_site"] = [operations.old_first[i] for i in OLD]
    else:
        result = verify(profile, one_positive=args.one_positive)
    if args.reduced_comparison:
        result["reduced_profile"] = reduced_counts(profile)
    if args.one_positive:
        result["added_positive_output_arc"] = SUBSTITUTED_ARC
        result["substituted_leaf_copies"] = SUBSTITUTED_LEAVES
    print(json.dumps(result, indent=2))
