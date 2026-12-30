"""Exact statewise sorting certificate for the hard six-point incidence case.

The script independently regenerates the 38 QPA indecomposables and the full
FAC Horn system over GF(2).  It then verifies that a corrected reduced word for
the affine-D5 Weyl element identifies Armstrong lex-leftmost subword supports
with complements of quotient-closed subcategories, in all 172,800 states.

Run at repository root:

    bash tools/uv-run python \
      experiments/incidence-op/n6_affine_d5_sorting_certificate.py
"""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from collections import Counter, defaultdict, deque
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib" / "python"))

from subcat.nonsb_op_test import (  # noqa: E402
    gap_program,
    minimal_fac_source_masks,
    pack_row,
    packed_basis,
)
from subcat.qpa_pipeline_lib import run_gap_program  # noqa: E402


CASE = "poset_n6_01_02_03_04_05_14_15_24_34"
CONFIG_SOURCE = ROOT / "data/op-invariance/poset_incidence_op_hunt_v1.json"
PROFILE_SOURCE = ROOT / "data/incidence-op/canonical_matrix_transpose_battery.json"
AFFINE_SOURCE = ROOT / "data/incidence-op/n6_affine_d5_inversion.json"
OUT_JSON = ROOT / "data/incidence-op/n6_affine_d5_sorting_certificate.json"
OUT_MD = ROOT / "results/incidence-op/n6_affine_d5_sorting_certificate.md"

# q(x)=x^T C x/2 in the affine-D5 simple-root basis.  Edges are
# 0-2, 1-2, 1-3, 1-4, 2-5.
C_AFFINE_D5 = (
    (2, 0, -1, 0, 0, 0),
    (0, 2, -1, -1, -1, 0),
    (-1, -1, 2, 0, 0, -1),
    (0, -1, 0, 2, 0, 0),
    (0, -1, 0, 0, 2, 0),
    (0, 0, -1, 0, 0, 2),
)

# Columns are alpha_0,...,alpha_5 in the vertex basis e_0,...,e_5.
CHANGE_OF_BASIS = (
    (1, 0, 0, 0, 0, 0),
    (-2, 0, 1, 0, 0, 0),
    (-1, 0, 0, 1, 0, 0),
    (-1, 0, 0, 0, 1, 0),
    (-3, 1, 0, 0, 0, 0),
    (-1, 0, 0, 0, 0, 1),
)

# The first word gave the aggregate Bruhat certificate but failed statewise.
# The second is braid-equivalent and has the corrected reflection order.
OLD_WORD = tuple(map(int, "12131241231452012314120315201231412031"))
CORRECTED_WORD = tuple(map(int, "15254313254132541403201542301423103421"))

# This is the canonical serialization hash already emitted by the independent
# canonical-matrix battery.  The present script regenerates the rules from QPA.
EXPECTED_FAC_HORN_SHA256 = (
    "fd7d2df340bfbf1433ad6c82fb88ccd5dc3db80960b31c75f2a12fab0708aefe"
)


Matrix = tuple[tuple[int, ...], ...]  # stored by columns


def sha256(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def standard_basis(rank: int, index: int) -> tuple[int, ...]:
    return tuple(int(index == coordinate) for coordinate in range(rank))


def reflect(vector: tuple[int, ...], simple: int) -> tuple[int, ...]:
    pairing = sum(vector[j] * C_AFFINE_D5[j][simple] for j in range(6))
    result = list(vector)
    result[simple] -= pairing
    return tuple(result)


def inversion_sequence(word: tuple[int, ...]) -> list[tuple[int, ...]]:
    sequence = []
    for position, simple in enumerate(word):
        root = standard_basis(6, simple)
        for prefix_simple in reversed(word[:position]):
            root = reflect(root, prefix_simple)
        sequence.append(root)
    return sequence


def right_multiply_simple(columns: Matrix, simple: int) -> Matrix:
    old_simple = columns[simple]
    answer = []
    for column_index, column in enumerate(columns):
        if column_index == simple:
            answer.append(tuple(-entry for entry in column))
        elif C_AFFINE_D5[simple][column_index] == -1:
            answer.append(tuple(a + b for a, b in zip(column, old_simple)))
        else:
            answer.append(column)
    return tuple(answer)


def identity_matrix() -> Matrix:
    return tuple(standard_basis(6, index) for index in range(6))


def word_matrix(word: tuple[int, ...]) -> Matrix:
    matrix = identity_matrix()
    for simple in word:
        matrix = right_multiply_simple(matrix, simple)
    return matrix


def affine_to_vertex(root: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(
        sum(CHANGE_OF_BASIS[row][column] * root[column] for column in range(6))
        for row in range(6)
    )


def lexicographically_before(left: int, right: int) -> bool:
    """Compare equal-cardinality supports as increasing position sequences."""
    if left == right:
        return False
    first_difference = (left ^ right) & -(left ^ right)
    return bool(left & first_difference)


def armstrong_sorted_supports(
    word: tuple[int, ...],
) -> tuple[set[int], list[int]]:
    """Enumerate lex-leftmost reduced subwords, one per Bruhat element.

    Dynamic programming retains, for each exact Weyl matrix, the
    lexicographically first reduced support seen in the current prefix.
    """
    states: dict[Matrix, tuple[int, int]] = {identity_matrix(): (0, 0)}
    prefix_counts = [1]
    for position, simple in enumerate(word):
        enlarged = dict(states)
        position_bit = 1 << position
        for matrix, (length, support) in states.items():
            root = matrix[simple]
            positive = all(entry >= 0 for entry in root)
            negative = all(entry <= 0 for entry in root)
            if positive == negative:
                raise AssertionError("a real root is neither positive nor negative")
            if not positive:
                continue
            image = right_multiply_simple(matrix, simple)
            candidate = support | position_bit
            previous = enlarged.get(image)
            if previous is not None and previous[0] != length + 1:
                raise AssertionError("one Weyl element acquired two lengths")
            if previous is None or lexicographically_before(candidate, previous[1]):
                enlarged[image] = (length + 1, candidate)
        states = enlarged
        prefix_counts.append(len(states))
    if any(length != support.bit_count() for length, support in states.values()):
        raise AssertionError("a retained subword is not reduced")
    supports = {support for _length, support in states.values()}
    if len(supports) != len(states):
        raise AssertionError("two group elements retained the same support")
    return supports, prefix_counts


def load_case() -> tuple[dict, list[int], dict[str, str], dict]:
    config_raw = CONFIG_SOURCE.read_bytes()
    profile_raw = PROFILE_SOURCE.read_bytes()
    affine_raw = AFFINE_SOURCE.read_bytes()
    config_payload = json.loads(config_raw)
    profile_payload = json.loads(profile_raw)
    affine_payload = json.loads(affine_raw)
    config_row = next(row for row in config_payload["rows"] if row["case"] == CASE)
    profile_row = next(row for row in profile_payload["rows"] if row["case"] == CASE)
    if config_row["profile_Q_A"] != profile_row["profile"]:
        raise AssertionError("the two independent stored Q profiles disagree")
    config = {key: config_row[key] for key in ("vertices", "arrows", "mono", "bi")}
    hashes = {
        str(CONFIG_SOURCE.relative_to(ROOT)): sha256(config_raw),
        str(PROFILE_SOURCE.relative_to(ROOT)): sha256(profile_raw),
        str(AFFINE_SOURCE.relative_to(ROOT)): sha256(affine_raw),
    }
    return config, config_row["profile_Q_A"], hashes, affine_payload


def gap_program_with_dimension_vectors(config: dict) -> str:
    program = gap_program(config)
    marker = 'Print("DIMS "'
    if marker not in program:
        raise RuntimeError("the upstream GAP output marker changed")
    extra = (
        'for m in [1..n] do Print("DVEC ", m, " ", '
        'JoinStringsWithSeparator(List(DimensionVector(mods[m]), String), " "), '
        '"\\n"); od;\n'
    )
    return program.replace(marker, extra + marker, 1)


def qpa_module_data(
    config: dict,
) -> tuple[list[int], list[tuple[int, ...]], dict[tuple[int, int], list[list[int]]]]:
    status, output = run_gap_program(gap_program_with_dimension_vectors(config), 580)
    output = output.replace("\\\n", "")
    if status not in (0, "ok") or "NMOD" not in output or "DIMS" not in output:
        raise RuntimeError(f"QPA/GAP failed with status {status}: {output[-1000:]}")
    dimensions: list[int] = []
    vectors: dict[int, tuple[int, ...]] = {}
    images: dict[tuple[int, int], list[list[int]]] = defaultdict(list)
    for line in output.splitlines():
        parts = line.split()
        if not parts:
            continue
        if parts[0] == "DIMS":
            dimensions = [int(value) for value in parts[1:]]
        elif parts[0] == "DVEC":
            vectors[int(parts[1]) - 1] = tuple(int(value) for value in parts[2:])
        elif parts[0] == "IMG":
            source = int(parts[1]) - 1
            target = int(parts[2]) - 1
            images[(source, target)].append([int(value) for value in parts[3:]])
    ordered_vectors = [vectors[index] for index in range(len(dimensions))]
    if [sum(vector) for vector in ordered_vectors] != dimensions:
        raise AssertionError("QPA total dimensions and dimension vectors disagree")
    return dimensions, ordered_vectors, images


def subspace_mask(rows: list[int]) -> int:
    vectors = [0]
    for row in rows:
        vectors += [vector ^ row for vector in vectors]
    return sum(1 << vector for vector in vectors)


def fac_horn_rules(
    dimensions: list[int],
    images: dict[tuple[int, int], list[list[int]]],
) -> list[list[int]]:
    """Build the exact FAC rules, including collective direct-sum traces."""
    bases = {
        key: packed_basis([pack_row(row) for row in rows])
        for key, rows in images.items()
    }
    sources_by_target: list[list[tuple[int, int]]] = [
        [] for _ in dimensions
    ]
    for source in range(len(dimensions)):
        for target in range(len(dimensions)):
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


def serialize_horn(generators: list[list[int]]) -> bytes:
    n = len(generators)
    count = sum(len(items) for items in generators)
    lines = [f"OP_PROFILE_V1 {n} {count}"]
    for target, premises in enumerate(generators):
        for premise in premises:
            lines.append(f"{target} {premise}")
    return ("\n".join(lines) + "\n").encode()


def horn_closed_family(generators: list[list[int]]) -> set[int]:
    """Enumerate every Horn-closed mask by exact closure reverse search.

    Unlike deletion accessibility, this enumeration uses only the Horn closure
    operator: every closed set is reached as a closure of successively adjoined
    elements.  Incremental premise counters make the 172,800-state run small.
    """
    n = len(generators)
    rule_targets: list[int] = []
    rule_sizes: list[int] = []
    rules_by_source: list[list[int]] = [[] for _ in range(n)]
    empty_targets = []
    for target, premises in enumerate(generators):
        for premise in premises:
            if premise == 0:
                empty_targets.append(target)
                continue
            rule_index = len(rule_targets)
            rule_targets.append(target)
            rule_sizes.append(premise.bit_count())
            for source in range(n):
                if premise & (1 << source):
                    rules_by_source[source].append(rule_index)

    counts: dict[int, int] = {}

    def advance(start: int, initial_sources: list[int]) -> tuple[int, dict[int, int | None]]:
        closed = start
        changes: dict[int, int | None] = {}
        queue: deque[int] = deque()
        for source in initial_sources:
            bit = 1 << source
            if not closed & bit:
                closed |= bit
                queue.append(source)
        while queue:
            source = queue.popleft()
            for rule_index in rules_by_source[source]:
                if rule_index not in changes:
                    changes[rule_index] = counts.get(rule_index)
                previous = counts.get(rule_index, rule_sizes[rule_index])
                if previous == 0:
                    continue
                remaining = previous - 1
                counts[rule_index] = remaining
                if remaining:
                    continue
                target = rule_targets[rule_index]
                target_bit = 1 << target
                if not closed & target_bit:
                    closed |= target_bit
                    queue.append(target)
        return closed, changes

    def rollback(changes: dict[int, int | None]) -> None:
        for rule_index, old in reversed(list(changes.items())):
            if old is None:
                counts.pop(rule_index, None)
            else:
                counts[rule_index] = old

    bottom, bottom_changes = advance(0, empty_targets)
    family = {bottom}
    sys.setrecursionlimit(max(sys.getrecursionlimit(), 4 * n + 100))

    def explore(closed: int) -> None:
        for source in range(n):
            if closed & (1 << source):
                continue
            enlarged, changes = advance(closed, [source])
            if enlarged not in family:
                family.add(enlarged)
                explore(enlarged)
            rollback(changes)

    try:
        explore(bottom)
    finally:
        rollback(bottom_changes)
    return family


def horn_profile_with_rust(horn: bytes, n: int) -> list[int] | None:
    """Use the independent optimized Horn enumerator when it is available."""
    binary = ROOT / "lib/rust/op_profile/target/release/op_profile"
    if not binary.exists():
        return None
    completed = subprocess.run(
        [str(binary)],
        input=horn.decode(),
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
        timeout=580,
    )
    if completed.returncode:
        raise RuntimeError(f"Rust Horn verifier failed: {completed.stderr[-500:]}")
    for line in completed.stdout.splitlines():
        parts = line.split()
        if parts and parts[0] == "PROFILE" and len(parts) == n + 2:
            return [int(value) for value in parts[1:]]
    raise RuntimeError("Rust Horn verifier returned no PROFILE line")


def rank_profile(family: set[int], n: int) -> list[int]:
    counts = Counter(mask.bit_count() for mask in family)
    return [counts[rank] for rank in range(n + 1)]


def transport_mask(mask: int, position_to_module: tuple[int, ...]) -> int:
    transported = 0
    for position, module in enumerate(position_to_module):
        if mask & (1 << position):
            transported |= 1 << module
    return transported


def inverse_transport_mask(mask: int, position_to_module: tuple[int, ...]) -> int:
    inverse = {module: position for position, module in enumerate(position_to_module)}
    transported = 0
    for module in range(len(position_to_module)):
        if mask & (1 << module):
            transported |= 1 << inverse[module]
    return transported


def family_digest(family: set[int], n: int) -> str:
    width = (n + 7) // 8
    digest = hashlib.sha256()
    digest.update(f"mask-family-v1 n={n} width={width} little-endian\n".encode())
    for mask in sorted(family):
        digest.update(mask.to_bytes(width, "little"))
    return digest.hexdigest()


def vector_digest(vectors: list[tuple[int, ...]]) -> str:
    raw = json.dumps([list(vector) for vector in vectors], separators=(",", ":")).encode()
    return sha256(raw)


def violated_rule(
    missing: int, generators: list[list[int]]
) -> tuple[int, int] | None:
    full = (1 << len(generators)) - 1
    closed = full ^ missing
    for target, premises in enumerate(generators):
        if closed & (1 << target):
            continue
        for premise in premises:
            if premise & ~closed == 0:
                return target, premise
    return None


def word_record(
    word: tuple[int, ...],
    module_by_vector: dict[tuple[int, ...], int],
) -> tuple[dict, set[int], tuple[int, ...]]:
    sequence = inversion_sequence(word)
    position_vectors = [affine_to_vertex(root) for root in sequence]
    if not all(all(entry >= 0 for entry in root) for root in sequence):
        raise AssertionError("the displayed word has a negative inversion root")
    if len(set(sequence)) != len(word):
        raise AssertionError("the displayed word is not reduced")
    if set(position_vectors) != set(module_by_vector):
        raise AssertionError("inversion roots and QPA dimension vectors differ")
    position_to_module = tuple(module_by_vector[vector] for vector in position_vectors)
    supports, prefix_counts = armstrong_sorted_supports(word)
    record = {
        "word_0based": list(word),
        "word_string_0based": "".join(map(str, word)),
        "length": len(word),
        "weyl_matrix_by_columns": [list(column) for column in word_matrix(word)],
        "inversion_roots_affine_coordinates": [list(root) for root in sequence],
        "position_dimension_vectors": [list(vector) for vector in position_vectors],
        "position_to_QPA_module_0based": list(position_to_module),
        "position_to_QPA_module_1based": [module + 1 for module in position_to_module],
        "prefix_bruhat_interval_cardinalities": prefix_counts,
        "sorted_support_count": len(supports),
        "sorted_support_rank_profile": rank_profile(supports, len(word)),
        "sorted_support_family_sha256": family_digest(supports, len(word)),
    }
    return record, supports, position_to_module


def main() -> None:
    config, stored_q_profile, source_hashes, affine_payload = load_case()
    dimensions, qpa_vectors, images = qpa_module_data(config)
    if len(dimensions) != 38 or len(set(qpa_vectors)) != 38:
        raise AssertionError("expected 38 dimension-vector-distinct QPA modules")

    generators = fac_horn_rules(dimensions, images)
    horn = serialize_horn(generators)
    horn_sha = sha256(horn)
    if horn_sha != EXPECTED_FAC_HORN_SHA256:
        raise AssertionError(
            f"FAC Horn serialization changed: {horn_sha} != {EXPECTED_FAC_HORN_SHA256}"
        )
    flat_rules = [
        (target, premise)
        for target, premises in enumerate(generators)
        for premise in premises
    ]

    closed_family = horn_closed_family(generators)
    full = (1 << 38) - 1
    q_missing_family = {full ^ closed for closed in closed_family}
    q_profile = rank_profile(closed_family, 38)
    rust_profile = horn_profile_with_rust(horn, 38)
    if q_profile != stored_q_profile:
        raise AssertionError("regenerated Horn family disagrees with the stored Q profile")
    if rust_profile is not None and rust_profile != q_profile:
        raise AssertionError("Python and Rust Horn enumerations disagree")

    module_by_vector = {vector: index for index, vector in enumerate(qpa_vectors)}
    old_record, old_supports, old_mapping = word_record(OLD_WORD, module_by_vector)
    corrected_record, corrected_supports, corrected_mapping = word_record(
        CORRECTED_WORD, module_by_vector
    )
    if word_matrix(OLD_WORD) != word_matrix(CORRECTED_WORD):
        raise AssertionError("the two reduced words represent different Weyl elements")
    if tuple(affine_payload["reduced_word_0based"]) != OLD_WORD:
        raise AssertionError("the old word differs from the aggregate affine certificate")
    stored_vertex_roots = {tuple(root) for root in affine_payload["vertex_roots"]}
    if set(qpa_vectors) != stored_vertex_roots:
        raise AssertionError("QPA dimensions differ from the stored 38-root certificate")

    old_transported = {
        transport_mask(support, old_mapping) for support in old_supports
    }
    corrected_transported = {
        transport_mask(support, corrected_mapping) for support in corrected_supports
    }
    if corrected_transported != q_missing_family:
        raise AssertionError("corrected sorted supports do not equal Q-deletion masks")
    if old_transported == q_missing_family:
        raise AssertionError("the old word unexpectedly passed the statewise audit")

    old_only = old_transported - q_missing_family
    q_only = q_missing_family - old_transported
    old_bad_missing = min(old_only, key=lambda mask: (mask.bit_count(), mask))
    old_bad_support = inverse_transport_mask(old_bad_missing, old_mapping)
    old_violation = violated_rule(old_bad_missing, generators)
    if old_violation is None:
        raise AssertionError("the old false state has no violated FAC rule")
    violation_target, violation_premise = old_violation

    nonisomorphism_hom_edges = sorted(
        (source, target)
        for (source, target), rows in images.items()
        if source != target and rows
    )

    def hom_order_violations(mapping: tuple[int, ...]) -> list[tuple[int, int]]:
        position = {module: index for index, module in enumerate(mapping)}
        return [
            (source, target)
            for source, target in nonisomorphism_hom_edges
            if position[source] >= position[target]
        ]

    old_hom_violations = hom_order_violations(old_mapping)
    corrected_hom_violations = hom_order_violations(corrected_mapping)

    premise_histogram = Counter(premise.bit_count() for _target, premise in flat_rules)
    collective_rules = [
        (target, premise)
        for target, premise in flat_rules
        if premise.bit_count() >= 2 and not premise & (1 << target)
    ]
    family_hash = family_digest(q_missing_family, 38)
    corrected_hash = family_digest(corrected_transported, 38)

    checks = {
        "QPA_module_count_is_38": len(qpa_vectors) == 38,
        "QPA_dimension_vectors_are_distinct": len(set(qpa_vectors)) == 38,
        "FAC_horn_rule_count_is_279": len(flat_rules) == 279,
        "FAC_horn_hash_matches_independent_dump": horn_sha == EXPECTED_FAC_HORN_SHA256,
        "collective_direct_sum_rules_are_present": bool(collective_rules),
        "Horn_closed_family_count_is_172800": len(closed_family) == 172_800,
        "Horn_profile_matches_independent_stored_profile": q_profile == stored_q_profile,
        "Rust_Horn_profile_matches_when_available": (
            rust_profile is None or rust_profile == q_profile
        ),
        "old_and_corrected_words_are_reduced": (
            len(set(inversion_sequence(OLD_WORD))) == 38
            and len(set(inversion_sequence(CORRECTED_WORD))) == 38
        ),
        "old_and_corrected_words_have_same_product": (
            word_matrix(OLD_WORD) == word_matrix(CORRECTED_WORD)
        ),
        "corrected_inversion_roots_equal_all_QPA_dimension_roots": (
            set(tuple(vector) for vector in corrected_record["position_dimension_vectors"])
            == set(qpa_vectors)
        ),
        "corrected_Armstrong_support_count_is_172800": (
            len(corrected_supports) == 172_800
        ),
        "transported_corrected_supports_equal_all_Q_deletions": (
            corrected_transported == q_missing_family
        ),
        "transported_family_hashes_agree": corrected_hash == family_hash,
        "old_expression_statewise_model_fails": old_transported != q_missing_family,
        "corrected_position_order_is_Hom_forward": not corrected_hom_violations,
    }
    if not all(checks.values()):
        raise AssertionError(f"failed checks: {checks}")

    created_at = datetime.now().astimezone().isoformat(timespec="seconds")
    command = (
        "bash tools/uv-run python "
        "experiments/incidence-op/n6_affine_d5_sorting_certificate.py"
    )
    payload = {
        "schema": "incidence_n6_affine_d5_sorting_certificate_v1",
        "created_at": created_at,
        "command": command,
        "scope": (
            "the fixed six-point incidence algebra over GF(2); exact QPA/Horn "
            "and affine-D5 integer arithmetic; this is not a class theorem"
        ),
        "conventions": {
            "modules": "right modules",
            "FAC": (
                "quotient closure under quotients of arbitrary finite direct sums; "
                "Horn premises are minimal collections whose complete Hom traces "
                "jointly span the target"
            ),
            "sorting": (
                "Armstrong support is the lexicographically leftmost reduced "
                "subword of the displayed reduced word for its Weyl element"
            ),
            "missing_mask": (
                "bit i is 1 iff QPA indecomposable i is deleted from the full "
                "quotient-closed subcategory"
            ),
            "simple_indices": "0-based affine-D5 simple roots alpha_0,...,alpha_5",
            "QPA_module_indices": "both 0-based and 1-based lists are recorded",
            "family_digest": (
                "SHA-256 over a fixed ASCII header followed by all masks in "
                "increasing integer order, each as five little-endian bytes"
            ),
        },
        "case": CASE,
        "field": "GF(2)",
        "source_sha256": source_hashes,
        "qpa": {
            "module_total_dimensions": dimensions,
            "dimension_vectors_0based_module_order": [list(vector) for vector in qpa_vectors],
            "dimension_vector_list_sha256": vector_digest(qpa_vectors),
            "nonzero_nonisomorphism_Hom_edge_count": len(nonisomorphism_hom_edges),
        },
        "fac_horn": {
            "rule_count": len(flat_rules),
            "premise_size_histogram": {
                str(size): premise_histogram[size] for size in sorted(premise_histogram)
            },
            "collective_nontrivial_rule_count": len(collective_rules),
            "maximum_premise_size": max(premise_histogram),
            "canonical_serialization_sha256": horn_sha,
            "expected_independent_dump_sha256": EXPECTED_FAC_HORN_SHA256,
            "rules_0based": [
                {
                    "target": target,
                    "premise_mask": premise,
                    "premise_modules": [
                        source for source in range(38) if premise & (1 << source)
                    ],
                }
                for target, premise in flat_rules
            ],
        },
        "q_deletion_family": {
            "cardinality": len(q_missing_family),
            "Q_closed_size_profile_degrees_0_through_38": q_profile,
            "missing_rank_profile_degrees_0_through_38": rank_profile(
                q_missing_family, 38
            ),
            "family_sha256_in_QPA_coordinates": family_hash,
            "independent_Rust_profile_available": rust_profile is not None,
        },
        "old_expression": {
            **old_record,
            "transported_family_sha256_in_QPA_coordinates": family_digest(
                old_transported, 38
            ),
            "intersection_with_Q_deletion_family": len(
                old_transported & q_missing_family
            ),
            "old_only_count": len(old_only),
            "Q_only_count": len(q_only),
            "minimal_false_sorted_support_position_mask": old_bad_support,
            "minimal_false_missing_QPA_mask": old_bad_missing,
            "minimal_false_missing_QPA_modules_0based": [
                module for module in range(38) if old_bad_missing & (1 << module)
            ],
            "violated_FAC_rule": {
                "target_0based": violation_target,
                "premise_mask": violation_premise,
                "premise_modules_0based": [
                    module for module in range(38) if violation_premise & (1 << module)
                ],
            },
            "statewise_match": False,
            "Hom_forward_order_violation_count": len(old_hom_violations),
        },
        "corrected_expression": {
            **corrected_record,
            "transported_family_sha256_in_QPA_coordinates": corrected_hash,
            "statewise_match": True,
            "Hom_forward_order": {
                "statement": (
                    "for every distinct QPA indecomposable pair X,Y with "
                    "Hom(X,Y) nonzero, position(X)<position(Y)"
                ),
                "nonzero_nonisomorphism_Hom_edge_count": len(
                    nonisomorphism_hom_edges
                ),
                "violation_count": len(corrected_hom_violations),
                "status": "verified diagnostic, not used in the family-equality proof",
            },
            "exact_statement": (
                "transported lex-leftmost reduced-subword supports equal, as a set "
                "of 38-bit masks, all complements of FAC-Horn-closed masks"
            ),
        },
        "checks": checks,
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Corrected affine-D5 sorting certificate for the six-point incidence case",
        "",
        f"Date: {created_at}",
        "",
        "Exact command:",
        "",
        "```bash",
        command,
        "```",
        "",
        "The corrected affine-`D5` word is",
        "",
        "```text",
        corrected_record["word_string_0based"],
        "```",
        "",
        "It is reduced, has the same exact Weyl matrix as the earlier word, and",
        "its 38 inversion roots are exactly the 38 QPA dimension vectors. Matching",
        "each position to the unique module with that dimension vector gives an",
        "exact equality of mask families:",
        "",
        "```text",
        "transported Armstrong lex-leftmost supports",
        "  = complements of all FAC-Horn-closed subcategories,",
        "|both families| = 172800.",
        "```",
        "",
        "This is equality of all states, not only equality of rank profiles. The",
        f"common QPA-coordinate family digest is `{family_hash}`.",
        "",
        "## Exact audit",
        "",
        "| item | result |",
        "|---|---:|",
        f"| QPA indecomposables | {len(qpa_vectors)} |",
        f"| exact FAC Horn rules | {len(flat_rules)} |",
        f"| collective 2/3-source FAC rules | {len(collective_rules)} |",
        f"| Q-deletion masks | {len(q_missing_family)} |",
        f"| corrected sorted supports | {len(corrected_supports)} |",
        f"| family symmetric difference | {len(corrected_transported ^ q_missing_family)} |",
        f"| nonzero Hom edges violating position order | {len(corrected_hom_violations)} / {len(nonisomorphism_hom_edges)} |",
        "",
        "The FAC rules were regenerated from all QPA Hom images. A premise means",
        "that the complete traces of those source modules jointly span the target,",
        "so quotients of direct sums are included. Premise sizes are",
        f"`{dict(sorted(premise_histogram.items()))}`; the canonical Horn digest is",
        f"`{horn_sha}`, exactly the independent earlier dump digest.",
        "",
        "The Python closure reverse-search enumerates the full Horn closure system.",
        (
            "The independent optimized Rust profile enumerator also agrees."
            if rust_profile is not None
            else "The optimized Rust profile enumerator was not present; the stored independent profile agrees."
        ),
        "",
        "## Why the earlier obstruction disappears",
        "",
        "The earlier and corrected words represent the same Weyl element and have",
        "the same inversion-root set, but their root orders differ. Armstrong's",
        "sorting antimatroid depends on the chosen reduced expression. Under the",
        f"earlier expression only {len(old_transported & q_missing_family)} of",
        "172,800 transported supports lie in the Q-deletion family; the corrected",
        "reflection order gives all 172,800. Thus the old minimal witness remains a",
        "valid refutation for that expression, but not for the Weyl element as a",
        "whole.",
        "",
        "There is also a sharp structural diagnostic: for all",
        f"{len(nonisomorphism_hom_edges)} ordered pairs of distinct indecomposables",
        "with nonzero Hom, the source occurs earlier than the target in the corrected",
        "position order. There are zero violations (versus",
        f"{len(old_hom_violations)} for the earlier word). This Hom-forward property",
        "was not used to infer the statewise equality; it was checked independently",
        "from the QPA Hom-image output.",
        "",
        "This is a fixed-case `GF(2)` computational theorem. It does not by itself",
        "prove the incidence-algebra class theorem.",
    ]
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
