"""Statewise Hom-adapted sorting certificate for the seven-point grid deletion.

For the fixed incidence algebra ``([2] x [4]) - {(0,2)}`` over GF(2), this
script performs one fresh QPA AR-knitting run, reconstructs every Hom space
and every FAC Horn rule, chooses a deterministic Hom-forward order, and
reconstructs the E7 simple chamber and reduced word forced by that order.

It then enumerates, independently:

* all lexicographically leftmost reduced subword supports of the word; and
* all quotient-deletion masks from the complete direct-sum trace rules.

The two 1,059,840-element families are compared state by state after labeling
the word positions by QPA dimension vectors.

Run at repository root:

    bash tools/uv-run python \
      experiments/incidence-op/e7_grid_hom_sorting_certificate.py
"""
from __future__ import annotations

import hashlib
import heapq
import itertools
import json
from collections import defaultdict, deque
from datetime import datetime
from pathlib import Path

from subcat.nonsb_op_test import (
    gap_program,
    minimal_fac_source_masks,
    pack_row,
    packed_basis,
)
from subcat.qpa_pipeline_lib import run_gap_program


ROOT = Path(__file__).resolve().parents[2]
PROFILE_SOURCE = ROOT / "data/incidence-op/asymmetric_e8_grid_deletion_certificate.json"
AGGREGATE_SOURCE = ROOT / "data/incidence-op/e7_grid_bruhat_interval_certificate.json"
OUT_JSON = ROOT / "data/incidence-op/e7_grid_hom_sorting_certificate.json"
OUT_MD = ROOT / "results/incidence-op/e7_grid_hom_sorting_certificate.md"

CFG = {
    "vertices": [f"v{i}" for i in range(7)],
    "arrows": [
        ("a0", "v0", "v1"),
        ("a1", "v0", "v3"),
        ("a2", "v1", "v2"),
        ("a3", "v1", "v4"),
        ("a4", "v2", "v6"),
        ("a5", "v3", "v4"),
        ("a6", "v4", "v5"),
        ("a7", "v5", "v6"),
    ],
    "mono": [],
    "bi": [
        (["a0", "a3"], ["a1", "a5"]),
        (["a0", "a3", "a6"], ["a1", "a5", "a6"]),
        (["a2", "a4"], ["a3", "a6", "a7"]),
        (["a0", "a2", "a4"], ["a0", "a3", "a6", "a7"]),
        (["a0", "a2", "a4"], ["a1", "a5", "a6", "a7"]),
    ],
}

# q(x)=x^T G x/2 in the QPA/incidence vertex coordinates.
GRAM = [
    [2, -1, 0, -1, 1, 0, 0],
    [-1, 2, -1, 0, -1, 0, 1],
    [0, -1, 2, 0, 0, 0, -1],
    [-1, 0, 0, 2, -1, 0, 0],
    [1, -1, 0, -1, 2, -1, 0],
    [0, 0, 0, 0, -1, 2, -1],
    [0, 1, -1, 0, 0, -1, 2],
]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def determinant(matrix: list[list[int]]) -> int:
    """Exact Bareiss determinant."""
    work = [row[:] for row in matrix]
    n = len(work)
    if n == 0:
        return 1
    sign = 1
    previous = 1
    for pivot_index in range(n - 1):
        pivot_row = next(
            (row for row in range(pivot_index, n)
             if work[row][pivot_index] != 0),
            None,
        )
        if pivot_row is None:
            return 0
        if pivot_row != pivot_index:
            work[pivot_index], work[pivot_row] = (
                work[pivot_row], work[pivot_index]
            )
            sign *= -1
        pivot = work[pivot_index][pivot_index]
        for row in range(pivot_index + 1, n):
            for column in range(pivot_index + 1, n):
                numerator = (
                    work[row][column] * pivot
                    - work[row][pivot_index] * work[pivot_index][column]
                )
                if numerator % previous:
                    raise AssertionError("Bareiss exact-division regression")
                work[row][column] = numerator // previous
        previous = pivot
    return sign * work[-1][-1]


def inner(left: tuple[int, ...], right: tuple[int, ...]) -> int:
    return sum(
        left[i] * GRAM[i][j] * right[j]
        for i in range(7)
        for j in range(7)
    )


def matrix_vector(matrix: list[list[int]], vector: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(
        sum(matrix[i][j] * vector[j] for j in range(7))
        for i in range(7)
    )


def matrix_product(left: list[list[int]], right: list[list[int]]) -> list[list[int]]:
    return [
        [sum(left[i][k] * right[k][j] for k in range(7)) for j in range(7)]
        for i in range(7)
    ]


def reflection_matrix(root: tuple[int, ...]) -> list[list[int]]:
    gram_root = [sum(GRAM[i][j] * root[j] for j in range(7)) for i in range(7)]
    return [
        [int(i == j) - root[i] * gram_root[j] for j in range(7)]
        for i in range(7)
    ]


def inverse_unimodular(matrix: list[list[int]]) -> list[list[int]]:
    det = determinant(matrix)
    if abs(det) != 1:
        raise AssertionError(f"simple-root matrix determinant is {det}, not a unit")
    inverse = [[0] * 7 for _ in range(7)]
    for row in range(7):
        for column in range(7):
            minor = [
                [matrix[i][j] for j in range(7) if j != row]
                for i in range(7) if i != column
            ]
            # adj(A)_(row,column)=cofactor_(column,row)
            inverse[row][column] = (
                ((-1) ** (row + column)) * determinant(minor) // det
            )
    identity = matrix_product(inverse, matrix)
    if identity != [[int(i == j) for j in range(7)] for i in range(7)]:
        raise AssertionError("unimodular inverse regression")
    return inverse


def subspace_mask(rows: list[int]) -> int:
    vectors = [0]
    for row in rows:
        vectors += [vector ^ row for vector in vectors]
    answer = 0
    for vector in vectors:
        answer |= 1 << vector
    return answer


def qpa_data() -> tuple[list[int], list[tuple[int, ...]], dict, set[tuple[int, int]]]:
    program = gap_program(CFG)
    marker = 'Print("DIMS "'
    if marker not in program:
        raise AssertionError("upstream QPA program marker changed")
    extra = (
        'for m in [1..n] do Print("DVEC ", m, " ", '
        'JoinStringsWithSeparator(List(DimensionVector(mods[m]), String), " "), '
        '"\\n"); od;\n'
    )
    program = program.replace(marker, extra + marker, 1)
    status, output = run_gap_program(program, 300)
    output = output.replace("\\\n", "")
    if status not in (0, "ok") or "CAPPED" in output or "NMOD 47" not in output:
        raise RuntimeError(f"QPA failed with status {status}: {output[-1000:]}")

    dimensions: list[int] = []
    dimension_vectors: dict[int, tuple[int, ...]] = {}
    images = defaultdict(list)
    hom_pairs: set[tuple[int, int]] = set()
    for line in output.splitlines():
        parts = line.split()
        if not parts:
            continue
        if parts[0] == "IMG":
            source, target = int(parts[1]) - 1, int(parts[2]) - 1
            images[(source, target)].append([int(value) for value in parts[3:]])
            hom_pairs.add((source, target))
        elif parts[0] == "DIMS":
            dimensions = [int(value) for value in parts[1:]]
        elif parts[0] == "DVEC":
            dimension_vectors[int(parts[1]) - 1] = tuple(
                int(value) for value in parts[2:]
            )
    if len(dimensions) != 47 or len(dimension_vectors) != 47:
        raise AssertionError("QPA module parse regression")
    ordered_vectors = [dimension_vectors[i] for i in range(47)]
    if len(set(ordered_vectors)) != 47:
        raise AssertionError("dimension vectors do not distinguish the modules")
    return dimensions, ordered_vectors, images, hom_pairs


def fac_premises(dimensions: list[int], images: dict) -> tuple[list[list[int]], int]:
    packed = {
        key: [pack_row(row) for row in rows]
        for key, rows in images.items()
    }
    sources_by_target = [[] for _ in range(47)]
    for (source, target), rows in packed.items():
        basis = packed_basis(rows)
        if basis:
            contribution = subspace_mask(basis)
            if contribution != 1:
                sources_by_target[target].append((source, contribution))

    all_generators = [
        minimal_fac_source_masks(sources, dimensions[target])
        for target, sources in enumerate(sources_by_target)
    ]
    raw_count = sum(len(generators) for generators in all_generators)
    nontrivial = [
        [premise for premise in generators if not premise & (1 << target)]
        for target, generators in enumerate(all_generators)
    ]
    return nontrivial, raw_count


def hom_forward_order(hom_pairs: set[tuple[int, int]]) -> tuple[list[int], int]:
    successors = [set() for _ in range(47)]
    indegree = [0] * 47
    for source, target in hom_pairs:
        if source == target or target in successors[source]:
            continue
        successors[source].add(target)
        indegree[target] += 1
    edge_count = sum(len(items) for items in successors)
    available = [module for module in range(47) if indegree[module] == 0]
    heapq.heapify(available)
    order = []
    while available:
        module = heapq.heappop(available)
        order.append(module)
        for target in successors[module]:
            indegree[target] -= 1
            if indegree[target] == 0:
                heapq.heappush(available, target)
    if len(order) != 47:
        raise AssertionError("nonzero Hom relation is not directed")
    return order, edge_count


def reconstruct_word(
    order: list[int], dimension_vectors: list[tuple[int, ...]]
) -> tuple[list[tuple[int, ...]], list[int], list[list[int]]]:
    inverse_prefix = [[int(i == j) for j in range(7)] for i in range(7)]
    simple_roots: list[tuple[int, ...]] = []
    word = []
    for module in order:
        root = dimension_vectors[module]
        simple = matrix_vector(inverse_prefix, root)
        if simple not in simple_roots:
            simple_roots.append(simple)
        word.append(simple_roots.index(simple))
        inverse_prefix = matrix_product(inverse_prefix, reflection_matrix(root))
    if len(simple_roots) != 7:
        raise AssertionError(f"Hom word produced {len(simple_roots)} simple roots")
    cartan = [[inner(left, right) for right in simple_roots]
               for left in simple_roots]
    if determinant(cartan) != 2:
        raise AssertionError("reconstructed Cartan matrix is not E7")
    if any(
        cartan[i][i] != 2
        or any(cartan[i][j] not in (0, -1) for j in range(7) if j != i)
        for i in range(7)
    ):
        raise AssertionError("reconstructed roots are not a simply-laced simple system")
    return simple_roots, word, cartan


def all_roots() -> tuple[list[tuple[int, ...]], list[int], list[int]]:
    det = determinant(GRAM)
    if det != 2:
        raise AssertionError("incidence Gram determinant changed")
    inverse_diagonal = []
    bounds = []
    for omitted in range(7):
        minor = [
            [GRAM[i][j] for j in range(7) if j != omitted]
            for i in range(7) if i != omitted
        ]
        cofactor = determinant(minor)
        inverse_diagonal.append(cofactor)
        bound = 0
        while (bound + 1) ** 2 <= cofactor:
            bound += 1
        bounds.append(bound)
    roots = [
        root
        for root in itertools.product(*(range(-bound, bound + 1) for bound in bounds))
        if inner(root, root) == 2
    ]
    if len(roots) != 126:
        raise AssertionError("certified coordinate box did not give 126 E7 roots")
    return roots, inverse_diagonal, bounds


def sorted_supports(
    simple_roots: list[tuple[int, ...]],
    word: list[int],
    cartan: list[list[int]],
    roots: list[tuple[int, ...]],
) -> tuple[set[int], list[int], list[int]]:
    simple_matrix = [[simple_roots[column][row] for column in range(7)]
                     for row in range(7)]
    inverse = inverse_unimodular(simple_matrix)
    positive = []
    for root in roots:
        coordinates = matrix_vector(inverse, root)
        if all(value >= 0 for value in coordinates):
            positive.append(root)
        elif not all(value <= 0 for value in coordinates):
            raise AssertionError("a root has mixed signs in the simple basis")
    if len(positive) != 63:
        raise AssertionError("reconstructed chamber does not have 63 positive roots")
    positive.sort()
    encode = {root: i + 1 for i, root in enumerate(positive)}
    encode.update({
        tuple(-entry for entry in root): -(i + 1)
        for i, root in enumerate(positive)
    })
    decode = {code: root for root, code in encode.items()}
    identity = tuple(encode[root] for root in simple_roots)

    def right_simple(state: tuple[int, ...], letter: int) -> tuple[int, ...]:
        image_of_letter = decode[state[letter]]
        answer = []
        for j, code in enumerate(state):
            image = decode[code]
            coefficient = cartan[j][letter]
            target = tuple(
                image[k] - coefficient * image_of_letter[k] for k in range(7)
            )
            answer.append(encode[target])
        return tuple(answer)

    states: dict[tuple[int, ...], int] = {identity: 0}
    prefix_counts = []
    for position, letter in enumerate(word):
        updates: dict[tuple[int, ...], int] = {}
        bit = 1 << position
        for state, mask in states.items():
            # A reduced subword may take the next letter only on an ascent.
            if state[letter] < 0:
                continue
            target = right_simple(state, letter)
            candidate = mask | bit
            old = states.get(target)
            if old is None:
                old = updates.get(target)
            if old is None:
                updates[target] = candidate
                continue
            if old.bit_count() != candidate.bit_count():
                raise AssertionError("two reduced supports have different lengths")
            difference = old ^ candidate
            # For equal-size supports, the one containing the first differing
            # position is the lexicographically leftmost position sequence.
            if difference and candidate & (difference & -difference):
                updates[target] = candidate
        states.update(updates)
        prefix_counts.append(len(states))

    supports = set(states.values())
    if len(supports) != len(states):
        raise AssertionError("two Weyl elements received the same sorted support")
    histogram = [0] * 48
    for support in supports:
        histogram[support.bit_count()] += 1
    return supports, histogram, prefix_counts


def remap_deleted(mask: int, full_mask: int, module_bits: list[int]) -> int:
    deleted = full_mask ^ mask
    answer = 0
    while deleted:
        bit = deleted & -deleted
        module = bit.bit_length() - 1
        answer |= module_bits[module]
        deleted ^= bit
    return answer


def compare_fac_family(
    premises: list[list[int]],
    order: list[int],
    sorted_family: set[int],
) -> tuple[list[int], int, list[dict]]:
    full_mask = (1 << 47) - 1
    position = {module: index for index, module in enumerate(order)}
    module_bits = [1 << position[module] for module in range(47)]
    family = {full_mask}
    queue = deque([full_mask])
    profile = [0] * 48
    profile[47] = 1
    mismatches = []

    while queue:
        closed = queue.popleft()
        candidates = closed
        while candidates:
            bit = candidates & -candidates
            target = bit.bit_length() - 1
            candidates ^= bit
            next_state = closed ^ bit
            if any(premise & ~next_state == 0 for premise in premises[target]):
                continue
            if next_state in family:
                continue
            family.add(next_state)
            queue.append(next_state)
            profile[next_state.bit_count()] += 1
            deletion = remap_deleted(next_state, full_mask, module_bits)
            if deletion not in sorted_family and len(mismatches) < 10:
                mismatches.append({
                    "qpa_kept_mask": next_state,
                    "word_deletion_mask": deletion,
                })
    return profile, len(family), mismatches


def main() -> None:
    profile_source = json.loads(PROFILE_SOURCE.read_text(encoding="utf-8"))
    dimensions, dimension_vectors, images, hom_pairs = qpa_data()
    premises, raw_rule_count = fac_premises(dimensions, images)
    order, hom_edge_count = hom_forward_order(hom_pairs)
    simple_roots, word, cartan = reconstruct_word(order, dimension_vectors)
    roots, inverse_diagonal, coordinate_bounds = all_roots()

    # Directly verify that the reconstructed reduced word's inversion sequence
    # is the Hom-forward dimension-vector list.
    prefix = list(simple_roots)
    inversion_sequence = []
    for letter in word:
        inversion_sequence.append(prefix[letter])
        image_of_letter = prefix[letter]
        prefix = [
            tuple(
                image[k] - cartan[j][letter] * image_of_letter[k]
                for k in range(7)
            )
            for j, image in enumerate(prefix)
        ]
    hom_order_vectors = [dimension_vectors[module] for module in order]
    if inversion_sequence != hom_order_vectors:
        raise AssertionError("Hom order is not the reconstructed inversion sequence")

    sorted_family, sorted_histogram, prefix_counts = sorted_supports(
        simple_roots, word, cartan, roots
    )
    fac_profile, fac_count, mismatches = compare_fac_family(
        premises, order, sorted_family
    )
    if mismatches or fac_count != len(sorted_family):
        raise AssertionError(
            f"statewise trace/sorting mismatch: count={fac_count}/"
            f"{len(sorted_family)}, witnesses={mismatches}"
        )
    if fac_profile != profile_source["Q_profile_A"]:
        raise AssertionError("fresh FAC family profile differs from source")
    if sorted_histogram != list(reversed(fac_profile)):
        raise AssertionError("sorted missing profile differs from reverse FAC profile")
    if fac_count != 1_059_840 or raw_rule_count != 516:
        raise AssertionError("hard-specimen count/rule regression")

    nontrivial_rule_count = sum(len(items) for items in premises)
    payload = {
        "schema": "e7_grid_hom_sorting_certificate_v1",
        "created_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "field": "GF(2)",
        "command": (
            "bash tools/uv-run python "
            "experiments/incidence-op/e7_grid_hom_sorting_certificate.py"
        ),
        "conventions": (
            "right modules; quotient closure uses complete traces from arbitrary "
            "finite direct sums; sorted supports are lexicographically leftmost "
            "reduced subwords and label missing/deleted indecomposables"
        ),
        "profile_source": str(PROFILE_SOURCE.relative_to(ROOT)),
        "profile_source_sha256": sha256(PROFILE_SOURCE),
        "aggregate_source": str(AGGREGATE_SOURCE.relative_to(ROOT)),
        "aggregate_source_sha256": sha256(AGGREGATE_SOURCE),
        "presentation": CFG,
        "module_count": len(dimension_vectors),
        "dimension_vectors_qpa_order": [list(root) for root in dimension_vectors],
        "nonzero_hom_pair_count_including_identities": len(hom_pairs),
        "nonidentity_hom_edge_count": hom_edge_count,
        "hom_forward_qpa_module_order": order,
        "hom_forward_dimension_vectors": [list(root) for root in hom_order_vectors],
        "tits_gram": GRAM,
        "gram_determinant": determinant(GRAM),
        "twice_inverse_gram_diagonal": inverse_diagonal,
        "certified_root_coordinate_bounds": coordinate_bounds,
        "root_count": len(roots),
        "coxeter_type": "E7",
        "simple_roots_in_incidence_coordinates": [list(root) for root in simple_roots],
        "simple_root_matrix_determinant": determinant([
            [simple_roots[column][row] for column in range(7)]
            for row in range(7)
        ]),
        "simple_cartan_gram": cartan,
        "hom_adapted_reduced_word_one_based": "".join(
            str(letter + 1) for letter in word
        ),
        "word_length": len(word),
        "inversion_sequence_equals_hom_forward_module_roots": True,
        "fac_raw_rule_count_including_identity_rules": raw_rule_count,
        "fac_nontrivial_rule_count": nontrivial_rule_count,
        "sorted_prefix_state_counts": prefix_counts,
        "quotient_deletion_state_count": fac_count,
        "sorted_support_state_count": len(sorted_family),
        "statewise_symmetric_difference_size": 0,
        "statewise_trace_sorting_equal": True,
        "quotient_selected_profile": fac_profile,
        "sorted_missing_profile": sorted_histogram,
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Statewise E7 Hom-sorting certificate",
        "",
        f"Date: {payload['created_at']}",
        "",
        f"Command: `{payload['command']}`",
        "",
        "A fresh QPA run over `GF(2)` gives 47 indecomposables and 712",
        "nonidentity Hom edges. The deterministic Hom-forward order reconstructs",
        "the E7 simple chamber and reduced word",
        "",
        "```text",
        payload["hom_adapted_reduced_word_one_based"],
        "```",
        "",
        "whose inversion sequence is exactly the ordered module dimension-vector",
        "list. Independent enumeration gives:",
        "",
        f"- `{raw_rule_count}` FAC rules (`{nontrivial_rule_count}` nontrivial);",
        f"- `{fac_count:,}` quotient-deletion masks;",
        f"- `{len(sorted_family):,}` lex-leftmost reduced-subword supports; and",
        "- statewise symmetric difference `0` after dimension-vector labeling.",
        "",
        "Thus, for this fixed algebra, the quotient-deletion antimatroid is",
        "exactly the sorting antimatroid of the Hom-adapted word—not merely equal",
        "in rank profile. This is a fixed `GF(2)` certificate, not a proof of the",
        "trace-sorting circuit lemma for all incidence algebras.",
    ]
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
