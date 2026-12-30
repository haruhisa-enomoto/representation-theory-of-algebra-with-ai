#!/usr/bin/env python3
"""Verify three fixed Coxeter-sorting certificates relevant to incidence OP.

This is deliberately not a census.  The two A3 systems are hand Horn systems.
The 13-object crossing Horn system is the exact raw FAC certificate whose
SHA-256 is recorded in data/op-invariance/projective_trace_flag_obstruction.json.
"""

from __future__ import annotations

import hashlib
import json
from itertools import combinations


CROSSING_HORN = """OP_PROFILE_V1 13 30
0 1
1 2
2 4
3 8
4 16
5 32
5 6
5 2052
5 4098
5 6144
6 2
6 32
6 64
6 2048
7 4
7 32
7 128
7 4096
8 1
8 256
8 512
8 1024
9 1
9 512
10 1
10 1024
11 2
11 2048
12 4
12 4096
"""


def coxeter_length(permutation: tuple[int, ...]) -> int:
    return sum(
        permutation[i] > permutation[j]
        for i in range(len(permutation))
        for j in range(i + 1, len(permutation))
    )


def right_multiply(permutation: tuple[int, ...], simple: int) -> tuple[int, ...]:
    result = list(permutation)
    result[simple - 1], result[simple] = result[simple], result[simple - 1]
    return tuple(result)


def word_product(word: tuple[int, ...], degree: int) -> tuple[int, ...]:
    result = tuple(range(1, degree + 1))
    for simple in word:
        result = right_multiply(result, simple)
    return result


def sorted_family(word: tuple[int, ...], degree: int) -> set[int]:
    """Lexicographically leftmost reduced subword position sets."""
    identity = tuple(range(1, degree + 1))
    first: dict[tuple[int, ...], tuple[int, ...]] = {}
    for size in range(len(word) + 1):
        for positions in combinations(range(len(word)), size):
            value = identity
            for position in positions:
                value = right_multiply(value, word[position])
            if coxeter_length(value) != size:
                continue
            if value not in first or positions < first[value]:
                first[value] = positions
    return {
        sum(1 << position for position in positions)
        for positions in first.values()
    }


def horn_family(n: int, rules: tuple[tuple[int, int], ...]) -> set[int]:
    return {
        mask
        for mask in range(1 << n)
        if all(
            (mask & premise) != premise or (mask & (1 << target))
            for target, premise in rules
        )
    }


def parse_horn(raw: str) -> tuple[int, tuple[tuple[int, int], ...]]:
    lines = raw.splitlines()
    n = int(lines[0].split()[1])
    rules = tuple(tuple(map(int, line.split())) for line in lines[1:])
    return n, rules


def profile(family: set[int], n: int) -> list[int]:
    return [sum(mask.bit_count() == rank for mask in family) for rank in range(n + 1)]


def permute_mask(mask: int, permutation: tuple[int, ...]) -> int:
    result = 0
    for source, target in enumerate(permutation):
        if mask & (1 << source):
            result |= 1 << target
    return result


def certificate(
    name: str,
    n: int,
    q_closed: set[int],
    word: tuple[int, ...],
    degree: int,
    position_to_module: tuple[int, ...],
) -> dict:
    full = (1 << n) - 1
    deletion = {full ^ closed for closed in q_closed}
    sorted_sets = sorted_family(word, degree)
    transported = {permute_mask(mask, position_to_module) for mask in sorted_sets}
    product = word_product(word, degree)
    assert coxeter_length(product) == len(word)
    assert transported == deletion
    return {
        "name": name,
        "n_indec": n,
        "q_closed_count": len(q_closed),
        "q_profile": profile(q_closed, n),
        "missing_profile": profile(deletion, n),
        "coxeter_type": f"A{degree - 1}",
        "reduced_word": "".join(map(str, word)),
        "word_product_one_line": "".join(map(str, product)),
        "bruhat_interval_size": len(sorted_sets),
        "position_to_module_zero_based": list(position_to_module),
        "deletion_antimatroid_equals_sorting_antimatroid": True,
    }


def main() -> None:
    # A=k(1->2->3)/(ab), labels [s,p,c,b,d].
    rad2_rules = ((2, 1 << 1), (4, 1 << 3))
    rad2_closed = horn_family(5, rad2_rules)

    # Its hereditary APR target, labels [b,d,e,p,m,c].
    hereditary_rules = (
        (4, 1 << 3),
        (5, 1 << 4),
        (2, 1 << 1),
    )
    hereditary_closed = horn_family(6, hereditary_rules)

    crossing_n, crossing_rules = parse_horn(CROSSING_HORN)
    crossing_closed = horn_family(crossing_n, crossing_rules)

    rows = [
        certificate(
            "radical_square_zero_A3",
            5,
            rad2_closed,
            (1, 2, 1, 3, 2),
            4,
            (0, 1, 2, 3, 4),
        ),
        certificate(
            "hereditary_A3_APR_target",
            6,
            hereditary_closed,
            (1, 2, 1, 3, 2, 1),
            4,
            (0, 1, 2, 3, 4, 5),
        ),
        certificate(
            "tilted_A5_crossing",
            13,
            crossing_closed,
            (2, 4, 3, 2, 1, 4, 3, 2, 5, 4, 3, 2, 4),
            6,
            (4, 3, 0, 10, 1, 9, 8, 11, 2, 12, 5, 7, 6),
        ),
    ]

    payload = {
        "schema": "tilted_sorting_wall_certificate_v1",
        "date": "2026-07-12",
        "command": "bash tools/uv-run python experiments/incidence-op/tilted_sorting_wall_certificate.py",
        "scope": "three fixed hand/certified Horn systems; no algebra or Coxeter census",
        "conventions": "Q profile grades selected indecomposables; Armstrong sorting grades the complementary missing set",
        "crossing_horn_sha256": hashlib.sha256(CROSSING_HORN.encode()).hexdigest(),
        "crossing_horn_expected_sha256": "cf44e2476b074fa5f9879d6c7fff1020ce2bc3151cbf4bdf9b5c0bf76c4822d5",
        "rows": rows,
    }
    assert payload["crossing_horn_sha256"] == payload["crossing_horn_expected_sha256"]
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
