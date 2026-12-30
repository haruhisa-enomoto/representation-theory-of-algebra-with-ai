"""Certify the affine-D5 inversion set behind the six-point incidence test.

The fixed campaign poset has covers

    0->1, 0->2, 0->3, 1->4, 1->5, 2->4, 3->4.

Its Tits form has 38 nonnegative roots.  This script proves, using exact
integer arithmetic, that an explicit unimodular change of lattice basis turns
those 38 roots into the inversion set of an explicit reduced word in the
affine-D5 Weyl group.  It also records the radical-square-zero A3 warning:
representation-directedness without a sincere indecomposable does not imply
the inversion-set property.

Run at repository root:

    bash tools/uv-run python \
      experiments/incidence-op/n6_affine_d5_inversion.py
"""
from __future__ import annotations

import hashlib
import json
from collections import Counter, deque
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
OUT_JSON = ROOT / "data/incidence-op/n6_affine_d5_inversion.json"
OUT_MD = ROOT / "results/incidence-op/n6_affine_d5_inversion.md"
PROFILE_SOURCE = ROOT / "data/incidence-op/canonical_matrix_transpose_battery.json"

# The symmetric Gram matrix C is normalized by q(x)=x^T C x / 2.
C_VERTEX = (
    (2, -1, -1, -1, 2, 0),
    (-1, 2, 0, 0, -1, -1),
    (-1, 0, 2, 0, -1, 0),
    (-1, 0, 0, 2, -1, 0),
    (2, -1, -1, -1, 2, 0),
    (0, -1, 0, 0, 0, 2),
)

# Columns are alpha_0,...,alpha_5 in the original vertex basis e_0,...,e_5:
# alpha_0=e_0-2e_1-e_2-e_3-3e_4-e_5,
# alpha_1=e_4, alpha_2=e_1, alpha_3=e_2, alpha_4=e_3, alpha_5=e_5.
CHANGE_OF_BASIS = (
    (1, 0, 0, 0, 0, 0),
    (-2, 0, 1, 0, 0, 0),
    (-1, 0, 0, 1, 0, 0),
    (-1, 0, 0, 0, 1, 0),
    (-3, 1, 0, 0, 0, 0),
    (-1, 0, 0, 0, 0, 1),
)

C_AFFINE_D5 = (
    (2, 0, -1, 0, 0, 0),
    (0, 2, -1, -1, -1, 0),
    (-1, -1, 2, 0, 0, -1),
    (0, -1, 0, 2, 0, 0),
    (0, -1, 0, 0, 2, 0),
    (0, 0, -1, 0, 0, 2),
)

# In variables (s,x1,x2,x3,x5), where s=x0+x4, the form is finite D5.
C_FINITE_D5 = (
    (2, -1, -1, -1, 0),
    (-1, 2, 0, 0, -1),
    (-1, 0, 2, 0, 0),
    (-1, 0, 0, 2, 0),
    (0, -1, 0, 0, 2),
)

REDUCED_WORD = (
    1, 2, 1, 3, 1, 2, 4, 1, 2, 3, 1, 4, 5, 2, 0, 1, 2, 3, 1,
    4, 1, 2, 0, 3, 1, 5, 2, 0, 1, 2, 3, 1, 4, 1, 2, 0, 3, 1,
)


def transpose(matrix: tuple[tuple[int, ...], ...]) -> tuple[tuple[int, ...], ...]:
    return tuple(tuple(row[j] for row in matrix) for j in range(len(matrix[0])))


def matmul(
    left: tuple[tuple[int, ...], ...],
    right: tuple[tuple[int, ...], ...],
) -> tuple[tuple[int, ...], ...]:
    right_t = transpose(right)
    return tuple(
        tuple(sum(a * b for a, b in zip(row, column)) for column in right_t)
        for row in left
    )


def determinant(matrix: tuple[tuple[int, ...], ...]) -> int:
    """Exact determinant by fraction-free Bareiss elimination."""
    work = [list(row) for row in matrix]
    n = len(work)
    sign = 1
    previous = 1
    for pivot_index in range(n - 1):
        if work[pivot_index][pivot_index] == 0:
            swap = next(
                index
                for index in range(pivot_index + 1, n)
                if work[index][pivot_index] != 0
            )
            work[pivot_index], work[swap] = work[swap], work[pivot_index]
            sign *= -1
        pivot = work[pivot_index][pivot_index]
        for i in range(pivot_index + 1, n):
            for j in range(pivot_index + 1, n):
                numerator = work[i][j] * pivot - work[i][pivot_index] * work[pivot_index][j]
                if numerator % previous:
                    raise AssertionError("Bareiss division was not exact")
                work[i][j] = numerator // previous
        previous = pivot
    return sign * work[-1][-1]


def quadratic(vector: tuple[int, ...], gram: tuple[tuple[int, ...], ...]) -> int:
    doubled = sum(
        vector[i] * gram[i][j] * vector[j]
        for i in range(len(vector))
        for j in range(len(vector))
    )
    if doubled % 2:
        raise AssertionError("Gram normalization did not give an integral form")
    return doubled // 2


def reflect(
    vector: tuple[int, ...],
    simple_index: int,
    gram: tuple[tuple[int, ...], ...],
) -> tuple[int, ...]:
    pairing = sum(vector[j] * gram[j][simple_index] for j in range(len(vector)))
    answer = list(vector)
    answer[simple_index] -= pairing
    return tuple(answer)


def standard_basis(rank: int, index: int) -> tuple[int, ...]:
    return tuple(1 if index == j else 0 for j in range(rank))


def finite_d5_roots() -> set[tuple[int, ...]]:
    """Generate the complete finite D5 real-root orbit by simple reflections."""
    roots = {standard_basis(5, index) for index in range(5)}
    queue = deque(roots)
    while queue:
        root = queue.popleft()
        for index in range(5):
            image = reflect(root, index, C_FINITE_D5)
            if image not in roots:
                roots.add(image)
                queue.append(image)
    return roots


def vertex_roots() -> tuple[list[tuple[int, ...]], Counter[int]]:
    """Generate all nonnegative roots via q=q_D5(x0+x4,x1,x2,x3,x5)."""
    d5_positive = sorted(
        root for root in finite_d5_roots() if all(coordinate >= 0 for coordinate in root)
    )
    coefficient_distribution = Counter(root[0] for root in d5_positive)
    roots = []
    for s, x1, x2, x3, x5 in d5_positive:
        for x0 in range(s + 1):
            x4 = s - x0
            root = (x0, x1, x2, x3, x4, x5)
            if quadratic(root, C_VERTEX) != 1:
                raise AssertionError("D5 lift is not a vertex-basis root")
            roots.append(root)
    return sorted(roots), coefficient_distribution


def to_affine_coordinates(vector: tuple[int, ...]) -> tuple[int, ...]:
    """Apply the exact inverse of CHANGE_OF_BASIS."""
    x0, x1, x2, x3, x4, x5 = vector
    return (
        x0,
        x4 + 3 * x0,
        x1 + 2 * x0,
        x2 + x0,
        x3 + x0,
        x5 + x0,
    )


def inversion_sequence(word: tuple[int, ...]) -> list[tuple[int, ...]]:
    """Return beta_k=s_i1...s_i(k-1)(alpha_ik) for the displayed word."""
    sequence = []
    for position, simple_index in enumerate(word):
        root = standard_basis(6, simple_index)
        # Matrix products act on the rightmost vector first.
        for prefix_index in reversed(word[:position]):
            root = reflect(root, prefix_index, C_AFFINE_D5)
        sequence.append(root)
    return sequence


def right_multiply_simple(
    columns: tuple[tuple[int, ...], ...],
    simple_index: int,
) -> tuple[tuple[int, ...], ...]:
    """Return the exact Weyl matrix ``columns * s_i``.

    Matrices are stored by columns.  In a simply-laced root basis, right
    multiplication by ``s_i`` negates column ``i`` and adds the old column
    ``i`` to every neighbouring column.
    """
    old_simple_column = columns[simple_index]
    answer = []
    for column_index, column in enumerate(columns):
        if column_index == simple_index:
            answer.append(tuple(-entry for entry in column))
        elif C_AFFINE_D5[simple_index][column_index] == -1:
            answer.append(tuple(a + b for a, b in zip(column, old_simple_column)))
        else:
            answer.append(column)
    return tuple(answer)


def bruhat_interval_by_subwords(
    word: tuple[int, ...],
) -> tuple[dict[tuple[tuple[int, ...], ...], int], list[int]]:
    """Enumerate ``[e,w]`` by the subword property using exact Weyl matrices."""
    identity = tuple(standard_basis(6, index) for index in range(6))
    elements = {identity: 0}
    prefix_sizes = [1]
    for simple_index in word:
        enlarged = dict(elements)
        for matrix, length in elements.items():
            image = right_multiply_simple(matrix, simple_index)
            root = matrix[simple_index]  # matrix(alpha_i)
            positive = all(entry >= 0 for entry in root)
            negative = all(entry <= 0 for entry in root)
            if positive == negative:
                raise AssertionError("a real root has neither a positive nor negative sign")
            image_length = length + (1 if positive else -1)
            previous = enlarged.get(image)
            if previous is not None and previous != image_length:
                raise AssertionError("one Weyl matrix acquired two Coxeter lengths")
            enlarged[image] = image_length
        elements = enlarged
        prefix_sizes.append(len(elements))
    return elements, prefix_sizes


def n6_q_profile() -> tuple[list[int], str]:
    """Read the independently computed quotient-closed size profile."""
    raw = PROFILE_SOURCE.read_bytes()
    source = json.loads(raw)
    wanted = "poset_n6_01_02_03_04_05_14_15_24_34"
    row = next(row for row in source["rows"] if row["case"] == wanted)
    profile = row["profile"]
    if len(profile) != 39 or sum(profile) != row["state_count"]:
        raise AssertionError("the source n6 profile has inconsistent dimensions")
    return profile, hashlib.sha256(raw).hexdigest()


def a3_obstruction() -> dict:
    """The natural A3-coordinate roots for k(1->2->3)/(path length two)."""
    roots = {
        (1, 0, 0),
        (0, 1, 0),
        (0, 0, 1),
        (1, 1, 0),
        (0, 1, 1),
    }
    left = (1, 1, 0)
    right = (0, 0, 1)
    missing_sum = tuple(a + b for a, b in zip(left, right))
    return {
        "algebra": "k(1->2->3)/(length-two path)",
        "natural_A3_coordinate_roots": [list(root) for root in sorted(roots)],
        "root_count": len(roots),
        "has_sincere_root": any(all(entry > 0 for entry in root) for root in roots),
        "addition_closure_witness": {
            "left_root": list(left),
            "right_root": list(right),
            "sum_is_A3_root": list(missing_sum),
            "sum_belongs_to_module_root_set": missing_sum in roots,
        },
        "is_inversion_set_in_natural_A3_positive_system": False,
        "reason": (
            "finite Weyl inversion sets are closed when the sum of two members "
            "is a root; the displayed two roots belong but their highest-root sum does not"
        ),
    }


def main() -> None:
    determinant_change = determinant(CHANGE_OF_BASIS)
    transformed_gram = matmul(
        matmul(transpose(CHANGE_OF_BASIS), C_VERTEX),
        CHANGE_OF_BASIS,
    )
    if abs(determinant_change) != 1:
        raise AssertionError("the lattice basis is not unimodular")
    if transformed_gram != C_AFFINE_D5:
        raise AssertionError("the transformed Gram matrix is not affine D5")

    finite_roots = finite_d5_roots()
    if len(finite_roots) != 40:
        raise AssertionError("finite D5 should have 40 roots")
    vertex, distribution = vertex_roots()
    affine = [to_affine_coordinates(root) for root in vertex]
    if len(vertex) != 38 or len(set(vertex)) != 38:
        raise AssertionError("expected exactly 38 distinct vertex roots")
    if not all(all(coordinate >= 0 for coordinate in root) for root in affine):
        raise AssertionError("a module root is not positive in the affine D5 basis")
    if not all(quadratic(root, C_AFFINE_D5) == 1 for root in affine):
        raise AssertionError("an affine-coordinate vector is not a real root")

    sequence = inversion_sequence(REDUCED_WORD)
    sequence_positive = all(all(coordinate >= 0 for coordinate in root) for root in sequence)
    sequence_distinct = len(set(sequence)) == len(sequence)
    if not sequence_positive or not sequence_distinct:
        raise AssertionError("the word is not certified reduced by its root sequence")
    if set(sequence) != set(affine):
        raise AssertionError("the inversion sequence differs from the module-root set")

    interval, prefix_interval_sizes = bruhat_interval_by_subwords(REDUCED_WORD)
    interval_histogram_counter = Counter(interval.values())
    interval_histogram = [
        interval_histogram_counter[length] for length in range(len(REDUCED_WORD) + 1)
    ]
    q_profile, profile_source_sha256 = n6_q_profile()
    reverse_q_profile = list(reversed(q_profile))
    full_word_matrix = tuple(standard_basis(6, index) for index in range(6))
    for simple_index in REDUCED_WORD:
        full_word_matrix = right_multiply_simple(full_word_matrix, simple_index)
    if interval.get(full_word_matrix) != len(REDUCED_WORD):
        raise AssertionError("the displayed full word does not have Coxeter length 38")
    if len(interval) != 172_800:
        raise AssertionError("unexpected Bruhat interval cardinality")
    if interval_histogram != reverse_q_profile:
        raise AssertionError("Bruhat length histogram does not reverse the n6 Q profile")

    checks = {
        "change_of_basis_is_unimodular": abs(determinant_change) == 1,
        "gram_is_affine_D5": transformed_gram == C_AFFINE_D5,
        "finite_D5_has_40_roots": len(finite_roots) == 40,
        "finite_D5_has_20_positive_roots": sum(
            all(entry >= 0 for entry in root) for root in finite_roots
        ) == 20,
        "vertex_root_count_is_38": len(vertex) == 38,
        "all_vertex_roots_positive_in_affine_basis": all(
            all(entry >= 0 for entry in root) for root in affine
        ),
        "word_length_is_38": len(REDUCED_WORD) == 38,
        "root_sequence_is_positive": sequence_positive,
        "root_sequence_is_distinct": sequence_distinct,
        "module_roots_equal_inversion_set": set(sequence) == set(affine),
        "bruhat_interval_cardinality_is_172800": len(interval) == 172_800,
        "bruhat_length_histogram_reverses_Q_profile": interval_histogram == reverse_q_profile,
    }
    if not all(checks.values()):
        raise AssertionError(f"failed checks: {checks}")

    created_at = datetime.now().astimezone().isoformat(timespec="seconds")
    command = (
        "bash tools/uv-run python "
        "experiments/incidence-op/n6_affine_d5_inversion.py"
    )
    payload = {
        "schema": "incidence_n6_affine_d5_inversion_v1",
        "created_at": created_at,
        "command": command,
        "conventions": {
            "poset_case": "poset_n6_01_02_03_04_05_14_15_24_34",
            "covers": [[0, 1], [0, 2], [0, 3], [1, 4], [1, 5], [2, 4], [3, 4]],
            "vertex_coordinate_order": ["e0", "e1", "e2", "e3", "e4", "e5"],
            "gram_normalization": "q(x)=x^T C x / 2",
            "simple_indices_in_word": "0-based alpha_0,...,alpha_5",
            "inversion_convention": (
                "for w=s_i1...s_iN, Inv(w) is the set of "
                "beta_k=s_i1...s_i(k-1)(alpha_ik)"
            ),
        },
        "vertex_gram_matrix": [list(row) for row in C_VERTEX],
        "change_of_basis_columns_alpha_in_vertex_basis": [
            list(row) for row in CHANGE_OF_BASIS
        ],
        "change_of_basis_determinant": determinant_change,
        "affine_D5_gram_matrix": [list(row) for row in transformed_gram],
        "affine_D5_edges": [[0, 2], [1, 2], [1, 3], [1, 4], [2, 5]],
        "finite_D5_positive_root_count_by_s": {
            str(key): distribution[key] for key in sorted(distribution)
        },
        "vertex_roots": [list(root) for root in vertex],
        "vertex_roots_in_affine_D5_coordinates": [list(root) for root in affine],
        "reduced_word_0based": list(REDUCED_WORD),
        "inversion_root_sequence": [list(root) for root in sequence],
        "bruhat_interval": {
            "method": (
                "subword DP for the displayed reduced word, deduplicating the exact "
                "6-by-6 integral geometric-representation matrices"
            ),
            "prefix_interval_cardinalities": prefix_interval_sizes,
            "cardinality": len(interval),
            "length_histogram_degrees_0_through_38": interval_histogram,
            "q_profile_source": str(PROFILE_SOURCE.relative_to(ROOT)),
            "q_profile_source_sha256": profile_source_sha256,
            "q_profile_size_degrees_0_through_38": q_profile,
            "reversed_q_profile": reverse_q_profile,
            "graded_identity": (
                "R_Q(q)=sum_{u<=w} q^(38-length(u)) for this certified n6 case"
            ),
        },
        "checks": checks,
        "non_sincere_representation_directed_obstruction": a3_obstruction(),
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Six-point incidence roots as an affine-D5 inversion set",
        "",
        f"Date: {created_at}",
        "",
        f"Command: `{command}`",
        "",
        "Conventions: `q(x)=x^T C x/2`; vertex coordinates are",
        "`(e0,e1,e2,e3,e4,e5)`; simple-reflection indices in the word are",
        "zero-based.",
        "",
        "The columns of the unimodular basis matrix are",
        "",
        "```text",
        "alpha0=e0-2e1-e2-e3-3e4-e5",
        "alpha1=e4, alpha2=e1, alpha3=e2, alpha4=e3, alpha5=e5.",
        "```",
        "",
        f"Its determinant is `{determinant_change}`. The transformed Gram graph has edges",
        "`0-2, 1-2, 1-3, 1-4, 2-5`, hence is affine `D5`.",
        "",
        "The exact finite-D5 reduction gives 20 positive roots, distributed by",
        "the coefficient `s=x0+x4` as `5,12,3` for `s=0,1,2`. Splitting `s`",
        "between `x0,x4` gives `5+2*12+3*3=38` vertex-basis roots.",
        "",
        "The following affine-D5 word has length 38:",
        "",
        "```text",
        " ".join(map(str, REDUCED_WORD)),
        "```",
        "",
        "Its 38 root-sequence entries are positive and pairwise distinct, so the",
        "word is reduced. Their set equals exactly the 38 transformed incidence",
        "roots. Thus the indecomposable-root set is `Inv(w)`.",
        "",
        "Exact subword dynamic programming, deduplicating integral 6-by-6 Weyl",
        "matrices, gives",
        "",
        "```text",
        f"|[e,w]| = {len(interval)}",
        "Bruhat length histogram = reverse(n6 quotient-closed size profile).",
        "```",
        "",
        "The equality holds in all 39 coefficients. Equivalently, for this case",
        "",
        "```text",
        "R_Q(q) = sum_(u <= w) q^(38-length(u)).",
        "```",
        "",
        "The independently computed profile is read from",
        f"`{PROFILE_SOURCE.relative_to(ROOT)}` (SHA-256 `{profile_source_sha256}`).",
        "",
        "## Exact checks",
        "",
    ]
    lines.extend(f"- `{name}`: `{value}`" for name, value in checks.items())
    lines += [
        "",
        "## Why representation-directedness alone is insufficient",
        "",
        "For `k(1->2->3)/(length-two path)`, the natural A3-coordinate module",
        "roots are the three simples together with `(1,1,0)` and `(0,1,1)`.",
        "There is no sincere root. The set is not an A3 inversion set: it contains",
        "`(1,1,0)` and `(0,0,1)` but omits their root sum `(1,1,1)`, whereas a",
        "finite Weyl inversion set is closed under root addition. Therefore the",
        "sincere/directing (equivalently here, tilted) hypothesis is genuinely doing",
        "work in the six-point phenomenon.",
    ]
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print("Conventions: q=x^T C x/2; word indices are 0-based alpha_0,...,alpha_5")
    print(f"wrote {OUT_JSON.relative_to(ROOT)}")
    print(f"wrote {OUT_MD.relative_to(ROOT)}")
    print(json.dumps(checks, sort_keys=True))


if __name__ == "__main__":
    main()
