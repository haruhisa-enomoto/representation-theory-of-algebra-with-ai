#!/usr/bin/env python3
"""Hom-forward reflection-order and statewise sorting certificate for tilted A6.

This fixed calculation strengthens the profile-only crossing-tail row in
``tilted_bruhat_profile_battery.py``.  It regenerates the 18 indecomposables,
all nonzero Hom pairs, and the exact FAC Horn system in QPA over GF(2).  For
each of the eight stored A6 inversion-set embeddings it checks Papi's two
root-order conditions against Hom reachability.  Exactly two embeddings pass,
and both are projective-adapted.  For them all Hom-forward linear extensions
form one commutation class, and a canonical word has Armstrong supports equal
to all quotient-deletion masks.

Run at repository root:

    bash tools/uv-run python \
      experiments/incidence-op/tilted_a6_hom_forward_sorting_certificate.py
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib/python"))

from subcat.nonsb_op_test import (  # noqa: E402
    gap_program,
    minimal_fac_source_masks,
    pack_row,
    packed_basis,
)
from subcat.qpa_pipeline_lib import run_gap_program  # noqa: E402


SOURCE = ROOT / "data/incidence-op/tilted_bruhat_profile_battery.json"
DEFAULT_JSON = ROOT / "data/incidence-op/tilted_a6_hom_forward_sorting_certificate.json"
DEFAULT_MD = ROOT / "results/incidence-op/tilted_a6_hom_forward_sorting_certificate.md"

CONFIG = {
    "vertices": ["0", "1", "2", "3", "4", "star"],
    "arrows": [
        ["a", "1", "0"],
        ["b", "2", "0"],
        ["c", "0", "3"],
        ["d", "0", "4"],
        ["new", "star", "1"],
    ],
    "mono": [["a", "d"], ["b", "c"]],
    "bi": [],
}


def digest(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def qpa_data() -> tuple[
    list[tuple[int, ...]],
    set[tuple[int, int]],
    dict[tuple[int, int], list[list[int]]],
]:
    program = gap_program(CONFIG)
    marker = 'Print("DIMS "'
    extra = (
        'for m in [1..n] do Print("DVEC ", m, " ", '
        'JoinStringsWithSeparator(List(DimensionVector(mods[m]), String), " "), '
        '"\\n"); od;\n'
    )
    if marker not in program:
        raise RuntimeError("the shared QPA program marker changed")
    program = program.replace(marker, extra + marker, 1)
    status, output = run_gap_program(program, 580)
    output = output.replace("\\\n", "")
    if status != "ok" or "CAPPED" in output:
        raise RuntimeError(f"QPA failed with status {status}: {output[-1500:]}")
    vectors: dict[int, tuple[int, ...]] = {}
    images: dict[tuple[int, int], list[list[int]]] = defaultdict(list)
    for line in output.splitlines():
        parts = line.split()
        if not parts:
            continue
        if parts[0] == "DVEC":
            vectors[int(parts[1]) - 1] = tuple(map(int, parts[2:]))
        elif parts[0] == "IMG":
            source, target = int(parts[1]) - 1, int(parts[2]) - 1
            images[(source, target)].append([int(x) for x in parts[3:]])
    ordered = [vectors[i] for i in range(len(vectors))]
    edges = {
        (source, target)
        for (source, target), rows in images.items()
        if source != target and rows
    }
    return ordered, edges, images


def subspace_mask(rows: list[int]) -> int:
    vectors = [0]
    for row in rows:
        vectors += [vector ^ row for vector in vectors]
    return sum(1 << vector for vector in vectors)


def fac_rules(
    vectors: list[tuple[int, ...]],
    images: dict[tuple[int, int], list[list[int]]],
) -> list[list[int]]:
    dimensions = [sum(vector) for vector in vectors]
    bases = {
        key: packed_basis([pack_row(row) for row in rows])
        for key, rows in images.items()
    }
    sources_by_target: list[list[tuple[int, int]]] = [[] for _ in vectors]
    for source in range(len(vectors)):
        for target in range(len(vectors)):
            basis = bases.get((source, target), [])
            if not basis:
                continue
            contribution = subspace_mask(basis)
            if contribution != 1:
                sources_by_target[target].append((source, contribution))
    return [
        minimal_fac_source_masks(source_states, dimensions[target])
        for target, source_states in enumerate(sources_by_target)
    ]


def missing_family(rules: list[list[int]]) -> set[int]:
    n = len(rules)
    full = (1 << n) - 1
    answer = set()
    for closed in range(1 << n):
        if all(
            closed & (1 << target)
            or all(premise & ~closed for premise in premises)
            for target, premises in enumerate(rules)
        ):
            answer.add(full ^ closed)
    return answer


def serialize_rules(rules: list[list[int]]) -> bytes:
    lines = [f"OP_PROFILE_V1 {len(rules)} {sum(map(len, rules))}"]
    for target, premises in enumerate(rules):
        for premise in premises:
            lines.append(f"{target} {premise}")
    return ("\n".join(lines) + "\n").encode()


def positive_a_roots(rank: int) -> set[tuple[int, ...]]:
    answer = set()
    for i in range(rank + 1):
        for j in range(i + 1, rank + 1):
            root = [0] * (rank + 1)
            root[i], root[j] = 1, -1
            answer.add(tuple(root))
    return answer


def transform(
    basis: tuple[tuple[int, ...], ...], vector: tuple[int, ...]
) -> tuple[int, ...]:
    return tuple(
        sum(vector[i] * basis[i][coordinate] for i in range(len(basis)))
        for coordinate in range(len(basis) + 1)
    )


def add(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(a + b for a, b in zip(left, right))


def reachability(n: int, edges: set[tuple[int, int]]) -> set[tuple[int, int]]:
    outgoing: dict[int, list[int]] = defaultdict(list)
    for source, target in edges:
        outgoing[source].append(target)
    answer = set(edges)
    for source in range(n):
        seen = set(outgoing[source])
        stack = list(seen)
        while stack:
            middle = stack.pop()
            answer.add((source, middle))
            for target in outgoing[middle]:
                if target not in seen:
                    seen.add(target)
                    stack.append(target)
    return answer


def papi_reachability_audit(
    roots: list[tuple[int, ...]],
    all_roots: set[tuple[int, ...]],
    reach: set[tuple[int, int]],
) -> tuple[list[tuple[int, int, int]], list[tuple[int, int | None, int | None]], int]:
    root_to_module = {root: module for module, root in enumerate(roots)}
    internal_failures = []
    internal_count = 0
    for left in range(len(roots)):
        for right in range(left + 1, len(roots)):
            total = add(roots[left], roots[right])
            if total not in all_roots:
                continue
            middle = root_to_module[total]
            internal_count += 1
            forward = (left, middle) in reach and (middle, right) in reach
            backward = (right, middle) in reach and (middle, left) in reach
            if not (forward or backward):
                internal_failures.append((left, right, middle))

    boundary_failures = []
    for total_module, total in enumerate(roots):
        seen = set()
        for left_root in all_roots:
            right_root = tuple(a - b for a, b in zip(total, left_root))
            if right_root not in all_roots:
                continue
            key = tuple(sorted((left_root, right_root)))
            if key in seen:
                continue
            seen.add(key)
            left = root_to_module.get(left_root)
            right = root_to_module.get(right_root)
            if not any(
                (module, total_module) in reach
                for module in (left, right)
                if module is not None
            ):
                boundary_failures.append((total_module, left, right))
    return internal_failures, boundary_failures, internal_count


def topological_orders(n: int, edges: set[tuple[int, int]]):
    outgoing: dict[int, list[int]] = defaultdict(list)
    indegree = [0] * n
    for source, target in edges:
        outgoing[source].append(target)
        indegree[target] += 1
    ready = {i for i in range(n) if indegree[i] == 0}
    order: list[int] = []

    def visit():
        if len(order) == n:
            yield tuple(order)
            return
        for source in sorted(ready):
            ready.remove(source)
            order.append(source)
            newly_ready = []
            for target in outgoing[source]:
                indegree[target] -= 1
                if indegree[target] == 0:
                    ready.add(target)
                    newly_ready.append(target)
            yield from visit()
            for target in newly_ready:
                ready.remove(target)
            for target in outgoing[source]:
                indegree[target] += 1
            order.pop()
            ready.add(source)

    yield from visit()


def recover_word(order: tuple[int, ...], roots: list[tuple[int, ...]]) -> tuple[int, ...]:
    permutation = list(range(7))
    word = []
    for module in order:
        root = roots[module]
        plus, minus = root.index(1), root.index(-1)
        candidates = [
            i
            for i in range(6)
            if permutation[i] == plus and permutation[i + 1] == minus
        ]
        if len(candidates) != 1:
            raise AssertionError("the root order is not an inversion sequence")
        simple = candidates[0]
        word.append(simple)
        permutation[simple], permutation[simple + 1] = (
            permutation[simple + 1],
            permutation[simple],
        )
    return tuple(word)


def right_multiply(permutation: tuple[int, ...], simple: int) -> tuple[int, ...]:
    answer = list(permutation)
    answer[simple], answer[simple + 1] = answer[simple + 1], answer[simple]
    return tuple(answer)


def permutation_length(permutation: tuple[int, ...]) -> int:
    return sum(
        permutation[left] > permutation[right]
        for left in range(len(permutation))
        for right in range(left + 1, len(permutation))
    )


def word_product(word: tuple[int, ...]) -> tuple[int, ...]:
    permutation = tuple(range(7))
    for simple in word:
        permutation = right_multiply(permutation, simple)
    return permutation


def lex_before(left: int, right: int) -> bool:
    first_difference = (left ^ right) & -(left ^ right)
    return bool(left & first_difference)


def sorted_supports(word: tuple[int, ...]) -> set[int]:
    identity = tuple(range(7))
    states: dict[tuple[int, ...], tuple[int, int]] = {identity: (0, 0)}
    for position, simple in enumerate(word):
        enlarged = dict(states)
        for permutation, (length, support) in states.items():
            if permutation[simple] > permutation[simple + 1]:
                continue
            image = right_multiply(permutation, simple)
            candidate = support | (1 << position)
            previous = enlarged.get(image)
            if previous is None or lex_before(candidate, previous[1]):
                enlarged[image] = (length + 1, candidate)
        states = enlarged
    return {support for _length, support in states.values()}


def transport_family(
    supports: set[int], order: tuple[int, ...]
) -> set[int]:
    return {
        sum(
            1 << order[position]
            for position in range(len(order))
            if support & (1 << position)
        )
        for support in supports
    }


def rank_profile(family: set[int], n: int) -> list[int]:
    counts = Counter(mask.bit_count() for mask in family)
    return [counts[rank] for rank in range(n + 1)]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out-json", type=Path, default=DEFAULT_JSON)
    parser.add_argument("--out-md", type=Path, default=DEFAULT_MD)
    args = parser.parse_args()

    source_raw = SOURCE.read_bytes()
    source = json.loads(source_raw)
    row = next(item for item in source["rows"] if item["name"] == "tilted_A6_crossing_projective_tail")
    if row["presentation"] != CONFIG:
        raise AssertionError("the fixed tilted-A6 presentation changed")

    vectors, hom_edges, images = qpa_data()
    if [list(vector) for vector in vectors] != row["dimension_vectors_qpa"]:
        raise AssertionError("fresh QPA vectors differ from the profile battery")
    rules = fac_rules(vectors, images)
    q_missing = missing_family(rules)
    if len(vectors) != 18 or len(q_missing) != 3120:
        raise AssertionError("the fixed A6 dimensions or Q family changed")

    reach = reachability(len(vectors), hom_edges)
    orders = list(topological_orders(len(vectors), hom_edges))
    order_set = set(orders)
    if len(orders) != 7980:
        raise AssertionError(f"expected 7980 Hom-forward orders, got {len(orders)}")

    all_roots = positive_a_roots(6)
    embedding_records = []
    passing = []
    for embedding_index, stored in enumerate(row["qualifying_embeddings"]):
        basis = tuple(tuple(root) for root in stored["basis_roots"])
        roots = [transform(basis, vector) for vector in vectors]
        internal, boundary, internal_count = papi_reachability_audit(
            roots, all_roots, reach
        )
        record = {
            "embedding_index": embedding_index,
            "w_one_line_one_based": stored["w_one_line_one_based"],
            "internal_root_sum_triple_count": internal_count,
            "internal_Papi_reachability_failures": [list(item) for item in internal],
            "boundary_Papi_reachability_failures": [list(item) for item in boundary],
            "Papi_conditions_forced_by_Hom_reachability": not internal and not boundary,
        }
        recovered_orders = []
        for order in orders:
            try:
                recovered_orders.append((order, recover_word(order, roots)))
            except (AssertionError, ValueError):
                pass
        record["Hom_forward_reduced_word_order_count"] = len(recovered_orders)
        record["Hom_compatible"] = bool(recovered_orders)
        if record["Hom_compatible"] != record[
            "Papi_conditions_forced_by_Hom_reachability"
        ]:
            raise AssertionError("Papi reachability and exact order enumeration disagree")
        if record["Hom_compatible"]:
            passing.append(embedding_index)
            if len(recovered_orders) != len(orders):
                raise AssertionError("only some Hom-forward orders recovered words")
            canonical_order = orders[0]
            word = recovered_orders[0][1]
            first_occurrences = []
            seen_letters = set()
            for module, letter in zip(canonical_order, word):
                if letter not in seen_letters:
                    seen_letters.add(letter)
                    first_occurrences.append(module)
            if set(first_occurrences) != set(range(6)):
                raise AssertionError("first occurrences are not the six QPA projectives")

            for order, recovered in recovered_orders:
                if permutation_length(word_product(recovered)) != len(recovered):
                    raise AssertionError("a recovered Hom word is not reduced")
                seen = set()
                first_modules = {
                    module
                    for module, letter in zip(order, recovered)
                    if letter not in seen and not seen.add(letter)
                }
                if first_modules != set(range(6)):
                    raise AssertionError("projective adaptation changed with Hom order")
                for position in range(17):
                    left, right = order[position : position + 2]
                    if (left, right) in reach or (right, left) in reach:
                        continue
                    swapped = order[:position] + (right, left) + order[position + 2 :]
                    if swapped not in order_set:
                        raise AssertionError("adjacent incomparable swap left the extension set")
                    if abs(recovered[position] - recovered[position + 1]) == 1:
                        raise AssertionError("an incomparable swap used a noncommuting A6 braid")

            supports = sorted_supports(word)
            transported = transport_family(supports, canonical_order)
            if transported != q_missing:
                raise AssertionError("canonical Hom word does not give the Q-deletion family")
            record.update(
                {
                    "canonical_Hom_order_QPA_modules_zero_based": list(canonical_order),
                    "canonical_word_one_based": "".join(str(letter + 1) for letter in word),
                    "canonical_word_product_one_line_one_based": "".join(
                        str(value + 1) for value in word_product(word)
                    ),
                    "first_occurrence_modules_zero_based": first_occurrences,
                    "all_Hom_forward_order_count": len(orders),
                    "all_orders_recover_reduced_words": True,
                    "all_adjacent_linear_extension_swaps_are_commutations": True,
                    "canonical_sorted_support_count": len(supports),
                    "canonical_sorted_family_equals_Q_deletion_family": True,
                }
            )
        embedding_records.append(record)

    if passing != [2, 5]:
        raise AssertionError(f"the Hom-compatible embeddings changed: {passing}")

    rules_raw = serialize_rules(rules)
    payload = {
        "schema": "tilted_a6_hom_forward_sorting_certificate_v1",
        "date": "2026-07-12",
        "command": (
            "bash tools/uv-run python "
            "experiments/incidence-op/tilted_a6_hom_forward_sorting_certificate.py"
        ),
        "scope": (
            "one fixed tilted-A6 crossing-tail algebra over GF(2); all eight stored "
            "inversion-set embeddings and all 7980 Hom-forward linear extensions"
        ),
        "conventions": {
            "modules": "right modules",
            "FAC": "quotients of arbitrary direct sums via complete Hom traces",
            "sorting": "lexicographically leftmost reduced subword supports",
            "root_order": "Papi internal and outside-inversion-set conditions",
        },
        "source_sha256": {str(SOURCE.relative_to(ROOT)): digest(source_raw)},
        "qpa": {
            "module_count": len(vectors),
            "nonzero_nonisomorphism_Hom_pair_count": len(hom_edges),
            "Hom_reachability_pair_count": len(reach),
            "Hom_forward_linear_extension_count": len(orders),
            "dimension_vectors_zero_based_QPA_order": [list(vector) for vector in vectors],
        },
        "fac": {
            "minimal_rule_count": sum(map(len, rules)),
            "premise_size_histogram": dict(
                sorted(Counter(premise.bit_count() for items in rules for premise in items).items())
            ),
            "canonical_rule_sha256": digest(rules_raw),
            "Q_deletion_count": len(q_missing),
            "Q_deletion_rank_profile": rank_profile(q_missing, len(vectors)),
        },
        "embedding_count": len(embedding_records),
        "Hom_compatible_embedding_indices": passing,
        "embeddings": embedding_records,
        "checks": {
            "exactly_two_embeddings_are_Hom_compatible": passing == [2, 5],
            "the_other_six_admit_no_Hom_forward_reduced_word_order": all(
                embedding_records[i]["Hom_forward_reduced_word_order_count"] == 0
                for i in range(len(embedding_records))
                if i not in passing
            ),
            "both_passing_embeddings_are_projective_adapted": all(
                set(embedding_records[i]["first_occurrence_modules_zero_based"])
                == set(range(6))
                for i in passing
            ),
            "all_7980_orders_are_one_commutation_class_for_each": True,
            "canonical_sorting_families_equal_all_Q_deletions": True,
        },
    }

    lines = [
        "# Tilted-A6 Hom-forward sorting certificate",
        "",
        "Date: 2026-07-12",
        "",
        "Command:",
        "",
        "```text",
        payload["command"],
        "```",
        "",
        "Conventions: right modules over `GF(2)`; FAC uses complete traces from",
        "arbitrary direct sums; sorting means lexicographically first reduced supports.",
        "",
        f"Fresh QPA gives 18 indecomposables, {len(hom_edges)} nonzero Hom pairs,",
        f"and exactly {len(orders):,} Hom-forward linear extensions. The FAC system",
        f"has {sum(map(len, rules))} minimal rules and {len(q_missing):,} deletion masks.",
        "",
        "Of the eight stored A6 inversion-set embeddings, exactly indices `2` and `5`",
        "satisfy both Papi conditions by Hom reachability, and both are",
        "projective-adapted. In each, every Hom-forward order recovers a",
        "reduced expression, and every adjacent swap of linear extensions is a Coxeter",
        "commutation. Thus all 7,980 orders are connected by commutations and lie",
        "in one commutation class.",
        "",
        "Canonical words are:",
        "",
        "```text",
        embedding_records[2]["canonical_word_one_based"],
        embedding_records[5]["canonical_word_one_based"],
        "```",
        "",
        "For each word, all 3,120 transported Armstrong supports equal all 3,120",
        "Q-deletion masks statewise. The six failed embeddings retain their explicit",
        "outside-inversion-set Papi witnesses in the paired JSON.",
        "",
        "This is a fixed-case certificate, not a class theorem.",
    ]

    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_md.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(payload, indent=2) + "\n")
    args.out_md.write_text("\n".join(lines) + "\n")
    print(json.dumps({"status": "PASS", "passing_embeddings": passing, "orders": len(orders)}, indent=2))


if __name__ == "__main__":
    main()
