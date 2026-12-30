"""Audit the D4 counterexample with Sage's independent Coxeter implementation."""

import json
import operator
import sage.version
import sys
from collections import defaultdict
from pathlib import Path


DEFAULT_CERTIFICATE = Path(
    "data/paper-conjecture-resolutions/"
    "gorsky-williams-coxeter-inclusion-counterexample.json"
)
certificate_path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_CERTIFICATE
with certificate_path.open(encoding="utf-8") as stream:
    certificate = json.load(stream)
expected = certificate["expected"]
assert certificate["coxeter_system"]["type"] == "D4"

R = RootSystem(["D", 4]).root_lattice()
W = R.weyl_group(prefix="s")
S = W.simple_reflections()
ALPHA = R.simple_roots()
W0 = W.long_element()
REFERENCE = tuple(certificate["sorting_word"])
LOWER = tuple(certificate["witness"]["lower_word"])
UPPER = tuple(certificate["witness"]["upper_word"])

for i in (1, 2, 3, 4):
    for j in (1, 2, 3, 4):
        assert int(W.coxeter_matrix()[i, j]) == certificate["coxeter_system"][
            "coxeter_matrix"
        ][i - 1][j - 1]


def root_tuple(root):
    return tuple(int(root[i]) for i in (1, 2, 3, 4))


def root_sequence(word):
    prefix = W.one()
    roots = []
    for i in word:
        roots.append(root_tuple(prefix.action(ALPHA[i])))
        prefix = prefix * S[i]
    assert prefix == W0
    assert len(set(roots)) == W0.length()
    return tuple(roots)


assert W.from_reduced_word(REFERENCE) == W0
assert W.from_reduced_word(LOWER) == W0
assert W.from_reduced_word(UPPER) == W0

# Sage supplies the full reduced-word list independently of the certificate
# verifier's Coxeter-move BFS.
words = sorted(tuple(word) for word in W0.reduced_words())
word_index = {word: i for i, word in enumerate(words)}


class UnionFind:
    def __init__(self, size):
        self.parent = list(range(size))

    def find(self, value):
        while self.parent[value] != value:
            self.parent[value] = self.parent[self.parent[value]]
            value = self.parent[value]
        return value

    def union(self, left, right):
        left = self.find(left)
        right = self.find(right)
        if left != right:
            self.parent[right] = left


union_find = UnionFind(len(words))
for index, word in enumerate(words):
    for position in range(len(word) - 1):
        left, right = word[position : position + 2]
        if W.coxeter_matrix()[left, right] != 2:
            continue
        swapped = (*word[:position], right, left, *word[position + 2 :])
        union_find.union(index, word_index[swapped])

members = defaultdict(list)
for index, word in enumerate(words):
    members[union_find.find(index)].append(word)
classes = sorted(tuple(sorted(value)) for value in members.values())
class_of = {}
for class_index, value in enumerate(classes):
    for word in value:
        class_of[word] = class_index

# D4 is simply laced, so its noncommutative maximal rank-two subsystems are
# precisely its A2 positive-root triples.
positive_roots = set(root_tuple(root) for root in R.positive_roots())
packets = set()
for alpha in positive_roots:
    for beta in positive_roots:
        total = tuple(alpha[i] + beta[i] for i in range(4))
        if total in positive_roots:
            packets.add(frozenset((alpha, beta, total)))
packets = sorted(packets, key=lambda packet: tuple(sorted(packet)))
packet_record = [[list(root) for root in sorted(packet)] for packet in packets]
assert packet_record == certificate["packet_order"]

reference_roots = root_sequence(REFERENCE)
reference_position = {root: i for i, root in enumerate(reference_roots)}
reference_orders = {
    packet: tuple(sorted(packet, key=reference_position.__getitem__))
    for packet in packets
}

masks = []
for value in classes:
    roots = root_sequence(value[0])
    position = {root: i for i, root in enumerate(roots)}
    mask = int()
    for bit, packet in enumerate(packets):
        order = tuple(sorted(packet, key=position.__getitem__))
        packet_reference = reference_orders[packet]
        assert order in (packet_reference, tuple(reversed(packet_reference)))
        if order != packet_reference:
            mask |= int(1) << int(bit)
    masks.append(int(mask))
assert len(set(masks)) == len(classes)

# Construct every long-braid edge from Sage's complete word list.
adjacency = [set() for _ in classes]
for word in words:
    source = class_of[word]
    for position in range(len(word) - 2):
        left, middle, right = word[position : position + 3]
        if left != right or left == middle:
            continue
        if W.coxeter_matrix()[left, middle] != 3:
            continue
        moved = (*word[:position], middle, left, middle, *word[position + 3 :])
        target = class_of[moved]
        adjacency[source].add(target)
        adjacency[target].add(source)

oriented = [set() for _ in classes]
incoming = [set() for _ in classes]
for source, neighbors in enumerate(adjacency):
    for target in neighbors:
        difference = operator.xor(masks[source], masks[target])
        assert int(difference).bit_count() == 1
        if masks[target].bit_count() == masks[source].bit_count() + 1:
            oriented[source].add(target)
            incoming[target].add(source)

for source in range(len(classes)):
    for target in range(len(classes)):
        if masks[source] & ~masks[target]:
            continue
        if int(operator.xor(masks[source], masks[target])).bit_count() == 1:
            assert target in oriented[source]

ordered = sorted(range(len(classes)), key=lambda i: masks[i].bit_count(), reverse=True)
reach = {}
for source in ordered:
    reachable = {source}
    for target in oriented[source]:
        reachable.update(reach[target])
    reach[source] = reachable

lower_class = class_of[LOWER]
upper_class = class_of[UPPER]
lower_mask = masks[lower_class]
upper_mask = masks[upper_class]
assert lower_mask & ~upper_mask == 0
assert upper_class not in reach[lower_class]
assert sorted(masks[index] for index in reach[lower_class]) == certificate["witness"][
    "reachable_masks_from_lower"
]

summary = {
    "type": certificate["coxeter_system"]["type"],
    "coxeter_element": [int(i) for i in certificate["coxeter_element"]],
    "sorting_word": [int(i) for i in REFERENCE],
    "positive_roots": len(positive_roots),
    "rank_two_packets": len(packets),
    "reduced_words": len(words),
    "commutation_classes": len(classes),
    "long_braid_edges": sum(len(value) for value in oriented),
    "sources": sum(not value for value in incoming),
    "sinks": sum(not value for value in oriented),
    "lower_word": [int(i) for i in LOWER],
    "upper_word": [int(i) for i in UPPER],
    "lower_mask": int(lower_mask),
    "upper_mask": int(upper_mask),
    "inclusion_gap": int(operator.xor(lower_mask, upper_mask)).bit_count(),
    "classes_reachable_from_lower": len(reach[lower_class]),
    "upper_reachable_from_lower": upper_class in reach[lower_class],
}
assert summary == expected
print(json.dumps({"sage_version": sage.version.version, **summary}, indent=2, sort_keys=True))
