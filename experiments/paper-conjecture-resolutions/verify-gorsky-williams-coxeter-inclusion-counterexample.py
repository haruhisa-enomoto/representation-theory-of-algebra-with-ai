#!/usr/bin/env python3
"""Verify a type-D4 counterexample to Gorsky--Williams Problem 8.4(ii).

The certificate supplies a Coxeter presentation, the c-sorting word for w0,
and two reduced words.  The verifier reconstructs every commutation class of
reduced words for w0 using Coxeter moves, computes its rank-two inversion set,
and checks that the certified inversion-set inclusion is not a relation in the
polygon-move order.
"""

from __future__ import annotations

import argparse
import json
from collections import deque
from pathlib import Path
from typing import Any


DEFAULT_CERTIFICATE = Path(
    "data/paper-conjecture-resolutions/"
    "gorsky-williams-coxeter-inclusion-counterexample.json"
)

Matrix = tuple[tuple[int, ...], ...]
Root = tuple[int, ...]
Word = tuple[int, ...]


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def as_matrix(rows: list[list[int]]) -> Matrix:
    matrix = tuple(tuple(int(value) for value in row) for row in rows)
    require(matrix and all(len(row) == len(matrix) for row in matrix), "matrix not square")
    return matrix


def identity(size: int) -> Matrix:
    return tuple(tuple(int(i == j) for j in range(size)) for i in range(size))


def matmul(left: Matrix, right: Matrix) -> Matrix:
    size = len(left)
    return tuple(
        tuple(sum(left[i][k] * right[k][j] for k in range(size)) for j in range(size))
        for i in range(size)
    )


class CounterexampleVerifier:
    def __init__(self, certificate: dict[str, Any]) -> None:
        require(certificate.get("schema_version") == 1, "unsupported certificate schema")
        system = certificate["coxeter_system"]
        self.certificate = certificate
        self.coxeter = as_matrix(system["coxeter_matrix"])
        self.cartan = as_matrix(system["cartan_matrix"])
        self.longest = as_matrix(system["longest_element_matrix"])
        self.size = len(self.coxeter)
        require(len(self.cartan) == self.size, "Cartan/Coxeter rank mismatch")
        require(len(self.longest) == self.size, "longest-matrix rank mismatch")
        require(
            all(self.coxeter[i][i] == 1 for i in range(self.size)),
            "bad Coxeter diagonal",
        )
        require(
            all(
                self.coxeter[i][j] == self.coxeter[j][i]
                and self.coxeter[i][j] in (2, 3)
                for i in range(self.size)
                for j in range(self.size)
                if i != j
            ),
            "verifier supports simply-laced finite presentations only",
        )
        self.reflections = {
            generator: self.reflection(generator)
            for generator in range(1, self.size + 1)
        }
        self.class_cache: dict[Word, tuple[Word, frozenset[Word]]] = {}

    def reflection(self, generator: int) -> Matrix:
        i = generator - 1
        matrix = [list(row) for row in identity(self.size)]
        for column in range(self.size):
            matrix[i][column] -= self.cartan[i][column]
        return tuple(tuple(row) for row in matrix)

    def root_sequence(self, word: Word) -> tuple[Root, ...]:
        prefix = identity(self.size)
        roots = []
        for generator in word:
            require(1 <= generator <= self.size, f"bad generator {generator}")
            column = generator - 1
            root = tuple(prefix[row][column] for row in range(self.size))
            require(any(root) and all(value >= 0 for value in root), "word is not reduced")
            roots.append(root)
            prefix = matmul(prefix, self.reflections[generator])
        require(prefix == self.longest, "word does not represent the certified w0")
        require(len(set(roots)) == len(roots), "root sequence repeats a root")
        return tuple(roots)

    def commutation_class(self, seed: Word) -> frozenset[Word]:
        seen = {seed}
        queue = deque([seed])
        while queue:
            word = queue.popleft()
            for position in range(len(word) - 1):
                left, right = word[position : position + 2]
                if self.coxeter[left - 1][right - 1] != 2:
                    continue
                candidate = (*word[:position], right, left, *word[position + 2 :])
                if candidate not in seen:
                    seen.add(candidate)
                    queue.append(candidate)
        return frozenset(seen)

    def canonical_class(self, seed: Word) -> tuple[Word, frozenset[Word]]:
        cached = self.class_cache.get(seed)
        if cached is not None:
            return cached
        words = self.commutation_class(seed)
        canonical = min(words)
        value = (canonical, words)
        for word in words:
            self.class_cache[word] = value
        return value

    def long_braid_neighbors(self, words: frozenset[Word]) -> set[Word]:
        neighbors = set()
        for word in words:
            for position in range(len(word) - 2):
                left, middle, right = word[position : position + 3]
                if left != right or left == middle:
                    continue
                if self.coxeter[left - 1][middle - 1] != 3:
                    continue
                moved = (*word[:position], middle, left, middle, *word[position + 3 :])
                canonical, _ = self.canonical_class(moved)
                neighbors.add(canonical)
        return neighbors

    def enumerate_classes(
        self, reference_word: Word
    ) -> tuple[Word, dict[Word, frozenset[Word]], dict[Word, set[Word]]]:
        reference, reference_words = self.canonical_class(reference_word)
        classes = {reference: reference_words}
        adjacency = {reference: set()}
        queue = deque([reference])
        while queue:
            source = queue.popleft()
            for target in self.long_braid_neighbors(classes[source]):
                _, words = self.canonical_class(target)
                adjacency.setdefault(source, set()).add(target)
                adjacency.setdefault(target, set()).add(source)
                if target not in classes:
                    classes[target] = words
                    queue.append(target)
        return reference, classes, adjacency

    @staticmethod
    def packets(positive_roots: tuple[Root, ...]) -> list[frozenset[Root]]:
        positive = set(positive_roots)
        packets = set()
        for alpha in positive:
            for beta in positive:
                total = tuple(alpha[i] + beta[i] for i in range(len(alpha)))
                if total in positive:
                    packets.add(frozenset((alpha, beta, total)))
        return sorted(packets, key=lambda packet: tuple(sorted(packet)))

    def inversion_masks(
        self,
        reference_word: Word,
        classes: dict[Word, frozenset[Word]],
        packets: list[frozenset[Root]],
    ) -> dict[Word, int]:
        reference_roots = self.root_sequence(reference_word)
        reference_position = {root: position for position, root in enumerate(reference_roots)}
        reference_orders = {
            packet: tuple(sorted(packet, key=reference_position.__getitem__))
            for packet in packets
        }
        masks = {}
        seen_masks = set()
        for canonical in classes:
            roots = self.root_sequence(canonical)
            position = {root: index for index, root in enumerate(roots)}
            mask = 0
            for bit, packet in enumerate(packets):
                order = tuple(sorted(packet, key=position.__getitem__))
                expected = reference_orders[packet]
                require(
                    order in (expected, tuple(reversed(expected))),
                    "rank-two packet has an inadmissible order",
                )
                if order != expected:
                    mask |= 1 << bit
            require(mask not in seen_masks, "two commutation classes have one inversion set")
            seen_masks.add(mask)
            masks[canonical] = mask
        return masks

    def verify(self) -> dict[str, Any]:
        record = self.certificate
        expected = record["expected"]
        coxeter_element = tuple(int(value) for value in record["coxeter_element"])
        reference_word = tuple(int(value) for value in record["sorting_word"])
        lower_word = tuple(int(value) for value in record["witness"]["lower_word"])
        upper_word = tuple(int(value) for value in record["witness"]["upper_word"])

        require(
            reference_word
            == coxeter_element * (len(reference_word) // len(coxeter_element)),
            "certified word is not the stated prefix of c-infinity",
        )
        positive_roots = self.root_sequence(reference_word)
        require(
            len(positive_roots) == int(expected["positive_roots"]),
            "positive-root count mismatch",
        )
        self.root_sequence(lower_word)
        self.root_sequence(upper_word)

        reference, classes, adjacency = self.enumerate_classes(reference_word)
        packets = self.packets(positive_roots)
        packet_record = [
            [list(root) for root in sorted(packet)]
            for packet in packets
        ]
        require(packet_record == record["packet_order"], "rank-two packet order mismatch")
        masks = self.inversion_masks(reference_word, classes, packets)
        require(masks[reference] == 0, "reference class has nonzero inversion set")

        oriented = {canonical: set() for canonical in classes}
        incoming = {canonical: set() for canonical in classes}
        for source, neighbors in adjacency.items():
            for target in neighbors:
                difference = masks[source] ^ masks[target]
                require(difference.bit_count() == 1, "braid edge changes multiple packets")
                if masks[target].bit_count() == masks[source].bit_count() + 1:
                    oriented[source].add(target)
                    incoming[target].add(source)

        # This is the finite-instance audit of the source's one-packet cover
        # criterion: no abstract cover is missing from the braid graph.
        canonicals = list(classes)
        for source in canonicals:
            for target in canonicals:
                if masks[source] & ~masks[target]:
                    continue
                if (masks[source] ^ masks[target]).bit_count() == 1:
                    require(target in oriented[source], "missing one-packet cover")

        ordered = sorted(classes, key=lambda word: masks[word].bit_count(), reverse=True)
        reach: dict[Word, set[Word]] = {}
        for source in ordered:
            reachable = {source}
            for target in oriented[source]:
                reachable.update(reach[target])
            reach[source] = reachable

        lower, _ = self.canonical_class(lower_word)
        upper, _ = self.canonical_class(upper_word)
        require(lower in classes and upper in classes, "witness class not in census")
        lower_mask = masks[lower]
        upper_mask = masks[upper]
        require(lower_mask & ~upper_mask == 0, "certified inversion sets are not nested")
        require(upper not in reach[lower], "certified classes are related in polygon order")
        require(
            sorted(masks[canonical] for canonical in reach[lower])
            == record["witness"]["reachable_masks_from_lower"],
            "reachable-set cut differs from certificate",
        )

        summary = {
            "type": record["coxeter_system"]["type"],
            "coxeter_element": list(coxeter_element),
            "sorting_word": list(reference_word),
            "positive_roots": len(positive_roots),
            "rank_two_packets": len(packets),
            "reduced_words": sum(len(words) for words in classes.values()),
            "commutation_classes": len(classes),
            "long_braid_edges": sum(len(targets) for targets in oriented.values()),
            "sources": sum(not predecessors for predecessors in incoming.values()),
            "sinks": sum(not successors for successors in oriented.values()),
            "lower_word": list(lower_word),
            "upper_word": list(upper_word),
            "lower_mask": lower_mask,
            "upper_mask": upper_mask,
            "inclusion_gap": (lower_mask ^ upper_mask).bit_count(),
            "classes_reachable_from_lower": len(reach[lower]),
            "upper_reachable_from_lower": upper in reach[lower],
        }
        require(summary == expected, "verified summary differs from certificate")
        return summary


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--certificate", type=Path, default=DEFAULT_CERTIFICATE)
    args = parser.parse_args()
    with args.certificate.open(encoding="utf-8") as stream:
        certificate = json.load(stream)
    summary = CounterexampleVerifier(certificate).verify()
    print(json.dumps(summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
