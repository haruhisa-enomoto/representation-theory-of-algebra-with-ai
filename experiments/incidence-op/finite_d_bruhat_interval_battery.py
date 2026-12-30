"""Exact finite-D Bruhat test for three incidence campaign specimens.

For the commutative diamond and the two fixed five-point incidence algebras,
this script exhausts W(D4) or W(D5), finds every principal Bruhat interval
whose length polynomial is the reverse quotient-closed profile, and checks an
explicit Tits-lattice realization of the indecomposable dimension vectors as
the corresponding inversion set.

This is a mechanism test, not an algebra census.  It does not assert that the
closed-set lattice is Bruhat order or construct a statewise correspondence.

Run at repository root:

    bash tools/uv-run python \
      experiments/incidence-op/finite_d_bruhat_interval_battery.py
"""
from __future__ import annotations

import hashlib
import json
import math
from collections import Counter, deque
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "data/incidence-op/extremal_deletion_probe.json"
OUT_JSON = ROOT / "data/incidence-op/finite_d_bruhat_interval_battery.json"
OUT_MD = ROOT / "results/incidence-op/finite_d_bruhat_interval_battery.md"


CASES = (
    {
        "case": "diamond",
        "weyl_type": "D4",
        "rank": 4,
        "gram": (
            (2, -1, -1, 1),
            (-1, 2, 0, -1),
            (-1, 0, 2, -1),
            (1, -1, -1, 2),
        ),
        "expected_relative_suffix_words_0based": {(0,), (2,), (3,)},
        "expected_match_count": 3,
        "poincare_complement": "q^6 P_A3(q)",
    },
    {
        "case": "poset_n5_01_02_03_04_13_23",
        "weyl_type": "D5",
        "rank": 5,
        "gram": (
            (2, -1, -1, 1, -1),
            (-1, 2, 0, -1, 0),
            (-1, 0, 2, -1, 0),
            (1, -1, -1, 2, 0),
            (-1, 0, 0, 0, 2),
        ),
        "expected_relative_suffix_words_0based": {(0, 1), (1, 0)},
        "expected_match_count": 2,
        "poincare_complement": "q^7 (1+q) P_D4(q)",
    },
    {
        "case": "poset_n5_01_02_03_04_13_14_23",
        "weyl_type": "D5",
        "rank": 5,
        "gram": (
            (2, -1, -1, 1, 0),
            (-1, 2, 0, -1, -1),
            (-1, 0, 2, -1, 0),
            (1, -1, -1, 2, 0),
            (0, -1, 0, 0, 2),
        ),
        "expected_relative_suffix_words_0based": {(3,), (4,)},
        "expected_match_count": 2,
        "poincare_complement": "q^10 P_A4(q)",
    },
)


def right_simple(w: tuple[int, ...], simple: int) -> tuple[int, ...]:
    """Right-multiply an even signed permutation by a standard D_n generator."""
    answer = list(w)
    if simple < len(w) - 1:
        answer[simple], answer[simple + 1] = answer[simple + 1], answer[simple]
    else:
        answer[-2], answer[-1] = -answer[-1], -answer[-2]
    return tuple(answer)


def multiply(
    left: tuple[int, ...],
    right: tuple[int, ...],
) -> tuple[int, ...]:
    """Composition of signed permutations: the product ``left * right``."""
    answer = []
    for signed_index in right:
        image = left[abs(signed_index) - 1]
        answer.append(image if signed_index > 0 else -image)
    return tuple(answer)


def inverse(w: tuple[int, ...]) -> tuple[int, ...]:
    answer = [0] * len(w)
    for index, signed_image in enumerate(w, 1):
        answer[abs(signed_image) - 1] = index if signed_image > 0 else -index
    return tuple(answer)


def weyl_group_d(rank: int):
    """Enumerate W(D_n) by BFS, recording exact Coxeter lengths and words."""
    identity = tuple(range(1, rank + 1))
    length = {identity: 0}
    word = {identity: ()}
    queue = deque([identity])
    while queue:
        element = queue.popleft()
        for simple in range(rank):
            image = right_simple(element, simple)
            if image not in length:
                length[image] = length[element] + 1
                word[image] = word[element] + (simple,)
                queue.append(image)
    expected_order = (2 ** (rank - 1)) * math.factorial(rank)
    if len(length) != expected_order:
        raise AssertionError(f"W(D{rank}) has {len(length)} rather than {expected_order} elements")
    return identity, length, word


def bruhat_interval(
    reduced_word: tuple[int, ...],
    identity: tuple[int, ...],
) -> set[tuple[int, ...]]:
    """Use the subword property to enumerate the principal Bruhat interval."""
    elements = {identity}
    for simple in reduced_word:
        elements |= {right_simple(element, simple) for element in elements}
    return elements


def length_profile(elements, length, maximum):
    counts = Counter(length[element] for element in elements)
    return [counts[degree] for degree in range(maximum + 1)]


def simple_root(rank: int, simple: int) -> tuple[int, ...]:
    """Standard D_n roots in the epsilon basis."""
    root = [0] * rank
    if simple < rank - 1:
        root[simple], root[simple + 1] = 1, -1
    else:
        root[-2] = root[-1] = 1
    return tuple(root)


def act(
    signed_permutation: tuple[int, ...],
    vector: tuple[int, ...],
) -> tuple[int, ...]:
    answer = [0] * len(vector)
    for index, coefficient in enumerate(vector):
        if coefficient:
            image = signed_permutation[index]
            answer[abs(image) - 1] += coefficient * (1 if image > 0 else -1)
    return tuple(answer)


def inversion_sequence(rank: int, reduced_word: tuple[int, ...]):
    """Return beta_k=s_i1...s_i(k-1)(alpha_ik)."""
    prefix = tuple(range(1, rank + 1))
    roots = []
    for simple in reduced_word:
        roots.append(act(prefix, simple_root(rank, simple)))
        prefix = right_simple(prefix, simple)
    if len(set(roots)) != len(roots):
        raise AssertionError("the purported reduced word has a repeated inversion root")
    if not all(
        sum(entry != 0 for entry in root) == 2
        and all(abs(entry) <= 1 for entry in root)
        and next(entry for entry in root if entry) > 0
        for root in roots
    ):
        raise AssertionError("a D_n inversion root is not positive in the standard system")
    return roots


def dot(left, right):
    return sum(a * b for a, b in zip(left, right))


def determinant(matrix: tuple[tuple[int, ...], ...]) -> int:
    """Exact determinant by fraction-free Bareiss elimination."""
    work = [list(row) for row in matrix]
    sign = 1
    previous = 1
    for pivot_index in range(len(work) - 1):
        if work[pivot_index][pivot_index] == 0:
            swap = next(
                row
                for row in range(pivot_index + 1, len(work))
                if work[row][pivot_index]
            )
            work[pivot_index], work[swap] = work[swap], work[pivot_index]
            sign *= -1
        pivot = work[pivot_index][pivot_index]
        for row in range(pivot_index + 1, len(work)):
            for column in range(pivot_index + 1, len(work)):
                numerator = (
                    work[row][column] * pivot
                    - work[row][pivot_index] * work[pivot_index][column]
                )
                if numerator % previous:
                    raise AssertionError("Bareiss division was not exact")
                work[row][column] = numerator // previous
        previous = pivot
    return sign * work[-1][-1]


def dimension_image(dimension, basis):
    return tuple(
        sum(coefficient * root[coordinate] for coefficient, root in zip(dimension, basis))
        for coordinate in range(len(basis))
    )


def compatible_embeddings(gram, dimensions, inversion_roots):
    """Find every simple-class basis whose module roots are exactly Inv(w)."""
    rank = len(gram)
    target = set(inversion_roots)
    basis: list[tuple[int, ...] | None] = [None] * rank
    solutions = []
    order = sorted(
        range(rank),
        key=lambda vertex: -sum(
            abs(gram[vertex][other]) for other in range(rank) if other != vertex
        ),
    )

    def partial_image(dimension):
        return tuple(
            sum(
                coefficient * root[coordinate]
                for coefficient, root in zip(dimension, basis)
                if root is not None
            )
            for coordinate in range(rank)
        )

    def visit(depth):
        if depth == rank:
            complete = tuple(root for root in basis if root is not None)
            images = [dimension_image(dimension, complete) for dimension in dimensions]
            if len(set(images)) == len(target) and set(images) == target:
                # Columns form a basis of the D_n root lattice, whose index in Z^n is 2.
                columns_as_rows = tuple(
                    tuple(complete[column][row] for column in range(rank))
                    for row in range(rank)
                )
                if abs(determinant(columns_as_rows)) != 2:
                    raise AssertionError("the embedding does not span the D_n root lattice")
                solutions.append(complete)
            return

        vertex = order[depth]
        for root in sorted(target):
            if root in basis:
                continue
            if any(
                basis[other] is not None
                and dot(root, basis[other]) != gram[vertex][other]
                for other in range(rank)
            ):
                continue
            basis[vertex] = root
            assigned = {index for index, value in enumerate(basis) if value is not None}
            if all(
                partial_image(dimension) in target
                for dimension in dimensions
                if {index for index, value in enumerate(dimension) if value} <= assigned
            ):
                visit(depth + 1)
            basis[vertex] = None

    visit(0)
    return solutions


def convolve(left, right):
    answer = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            answer[i + j] += a * b
    return answer


def q_integer(maximum_degree):
    return [1] * (maximum_degree + 1)


def poincare_a(rank):
    answer = [1]
    for exponent in range(1, rank + 1):
        answer = convolve(answer, q_integer(exponent))
    return answer


def poincare_d(rank):
    exponents = list(range(1, 2 * rank - 2, 2)) + [rank - 1]
    answer = [1]
    for exponent in exponents:
        answer = convolve(answer, q_integer(exponent))
    return answer


def shifted(polynomial, shift, total_degree):
    answer = [0] * (total_degree + 1)
    for degree, coefficient in enumerate(polynomial):
        answer[degree + shift] = coefficient
    return answer


def expected_complement(case, longest_degree):
    if case["case"] == "diamond":
        return shifted(poincare_a(3), 6, longest_degree)
    if case["case"] == "poset_n5_01_02_03_04_13_23":
        return shifted(convolve([1, 1], poincare_d(4)), 7, longest_degree)
    return shifted(poincare_a(4), 10, longest_degree)


def verify_case(case, source_row):
    rank = case["rank"]
    identity, length, words = weyl_group_d(rank)
    maximum_length = rank * (rank - 1)
    longest = [element for element, degree in length.items() if degree == maximum_length]
    if len(longest) != 1:
        raise AssertionError("finite W(D_n) should have a unique longest element")
    w0 = longest[0]

    q_profile = source_row["FAC"]["profile"]
    if q_profile != source_row["SUB"]["profile"]:
        raise AssertionError("the source battery no longer has graded OP")
    target = list(reversed(q_profile))
    module_count = source_row["n_indec"]
    if len(target) != module_count + 1:
        raise AssertionError("profile degree and module count disagree")

    matches = []
    for element, degree in length.items():
        if degree != module_count:
            continue
        interval = bruhat_interval(words[element], identity)
        profile = length_profile(interval, length, module_count)
        if profile == target:
            matches.append((element, interval))

    matches.sort(key=lambda pair: pair[0])
    if len(matches) != case["expected_match_count"]:
        raise AssertionError(f"unexpected number of profile matches for {case['case']}")

    relative_words = {
        words[multiply(inverse(w0), element)]
        for element, _ in matches
    }
    if relative_words != case["expected_relative_suffix_words_0based"]:
        raise AssertionError(f"the exhaustive matches have the wrong w0-relative pattern: {relative_words}")

    group_profile = length_profile(length, length, maximum_length)
    target_padded = target + [0] * (maximum_length + 1 - len(target))
    complement = [left - right for left, right in zip(group_profile, target_padded)]
    if complement != expected_complement(case, maximum_length):
        raise AssertionError("the Poincare complement factorization failed")

    dimensions = source_row["dimension_vectors_1based_modules"]
    match_records = []
    for element, interval in matches:
        reduced_word = words[element]
        inversion_roots = inversion_sequence(rank, reduced_word)
        embeddings = compatible_embeddings(case["gram"], dimensions, inversion_roots)
        if not embeddings:
            raise AssertionError("no Tits-lattice embedding realizes the module roots as Inv(w)")
        relative = multiply(inverse(w0), element)
        extension_word = tuple(reversed(words[relative]))
        extended = element
        for simple in extension_word:
            extended = right_simple(extended, simple)
        if extended != w0 or len(reduced_word) + len(extension_word) != maximum_length:
            raise AssertionError("the displayed candidate word does not extend reducedly to w0")

        canonical_basis = embeddings[0]
        position_by_root = {root: position + 1 for position, root in enumerate(inversion_roots)}
        correspondence = []
        for module_index, dimension in enumerate(dimensions, 1):
            root = dimension_image(dimension, canonical_basis)
            correspondence.append(
                {
                    "module_index_1based": module_index,
                    "dimension_vector": dimension,
                    "D_root_epsilon_coordinates": list(root),
                    "inversion_sequence_position_1based": position_by_root[root],
                }
            )

        match_records.append(
            {
                "signed_permutation": list(element),
                "inverse_signed_permutation": list(inverse(element)),
                "reduced_word_1based": [simple + 1 for simple in reduced_word],
                "w0_relative_suffix_word_1based": [simple + 1 for simple in words[relative]],
                "extension_to_w0_word_1based": [simple + 1 for simple in extension_word],
                "interval_cardinality": len(interval),
                "interval_length_profile": target,
                "inversion_roots_epsilon_coordinates": [list(root) for root in inversion_roots],
                "compatible_tits_embedding_count": len(embeddings),
                "compatible_tits_bases_vertex_order": [
                    [list(root) for root in basis] for basis in embeddings
                ],
                "canonical_module_root_correspondence": correspondence,
            }
        )

    checks = {
        "entire_W_Dn_exhausted": True,
        "group_order_correct": len(length) == (2 ** (rank - 1)) * math.factorial(rank),
        "maximum_length_correct": max(length.values()) == maximum_length,
        "all_profile_matches_found": len(matches) == case["expected_match_count"],
        "matches_have_expected_w0_relative_pattern": relative_words == case["expected_relative_suffix_words_0based"],
        "poincare_complement_identity": complement == expected_complement(case, maximum_length),
        "every_match_realizes_module_roots_as_inversion_set": all(
            record["compatible_tits_embedding_count"] > 0 for record in match_records
        ),
    }
    if not all(checks.values()):
        raise AssertionError(checks)

    return {
        "case": case["case"],
        "source_field": "GF(2)",
        "weyl_type": case["weyl_type"],
        "weyl_group_order": len(length),
        "weyl_longest_length": maximum_length,
        "weyl_longest_signed_permutation": list(w0),
        "module_count": module_count,
        "q_closed_state_count": sum(q_profile),
        "q_profile_subcategory_size_grading": q_profile,
        "target_bruhat_profile_missing_grading": target,
        "exhaustive_profile_match_count": len(matches),
        "match_structure": (
            "the displayed relative words u satisfy w=w0*u; their inverses "
            "are the reduced suffixes extending the chosen word for w to w0"
        ),
        "poincare_complement_identity": case["poincare_complement"],
        "matches": match_records,
        "checks": checks,
    }


def main() -> None:
    raw_source = SOURCE.read_bytes()
    source = json.loads(raw_source)
    source_rows = {row["case"]: row for row in source["rows"]}
    rows = [verify_case(case, source_rows[case["case"]]) for case in CASES]

    payload = {
        "schema": "incidence_finite_d_bruhat_interval_battery_v1",
        "created_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": (
            "bash tools/uv-run python "
            "experiments/incidence-op/finite_d_bruhat_interval_battery.py"
        ),
        "conventions": {
            "modules": "right modules; quotient closure uses Fac(add C)",
            "profile_grading": (
                "Q profile is by selected subcategory size; Bruhat profile is by "
                "Coxeter length, hence the coefficient list is reversed"
            ),
            "weyl_model": (
                "W(D_n) as even signed permutations; s_1,...,s_(n-1) swap "
                "adjacent positions and s_n swaps and negates the last two"
            ),
            "inversion_set": (
                "for w=s_i1...s_iN, beta_k=s_i1...s_i(k-1)(alpha_ik)"
            ),
            "tits_gram": "q(x)=x^T G x/2 in the incidence vertex basis",
        },
        "scope": (
            "exactly the commutative diamond and the two named five-point "
            "incidence-op first-contact cases; exhaustive over W(D4) and W(D5), "
            "not an algebra or poset census"
        ),
        "source": {
            "path": str(SOURCE.relative_to(ROOT)),
            "sha256": hashlib.sha256(raw_source).hexdigest(),
        },
        "rows": rows,
        "global_conclusion": (
            "For all three cases, the reverse Q profile is the length polynomial "
            "of a principal Bruhat interval [e,w], and the complete module "
            "dimension-root set is exactly Inv(w) after an explicit integral "
            "Tits-lattice embedding. This certificate does not identify the "
            "closed-set lattice with Bruhat order and does not construct a "
            "statewise quotient-closed/Bruhat bijection."
        ),
    }

    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Finite-D Bruhat interval battery for incidence algebras",
        "",
        "Date: 2026-07-12",
        "",
        "Exact command:",
        "",
        "```bash",
        payload["command"],
        "```",
        "",
        "Input field: GF(2). Conventions: right modules, quotient closure under",
        "`Fac(add C)`. The Bruhat polynomial uses Coxeter length, hence it is",
        "compared with the reverse of the subcategory-size profile.",
        "",
        "| case | type | indec. | Q states | exhaustive hits | hit pattern | root embeddings per hit |",
        "|---|---|---:|---:|---:|---|---|",
    ]
    for row in rows:
        patterns = ", ".join(
            "w0*(" + " ".join(map(str, match["w0_relative_suffix_word_1based"])) + ")"
            for match in row["matches"]
        )
        embeddings = ", ".join(
            str(match["compatible_tits_embedding_count"]) for match in row["matches"]
        )
        lines.append(
            f"| {row['case']} | {row['weyl_type']} | {row['module_count']} | "
            f"{row['q_closed_state_count']} | {row['exhaustive_profile_match_count']} | "
            f"{patterns} | {embeddings} |"
        )
    lines += [
        "",
        "Every row exhausts the entire finite Weyl group. For every hit, an",
        "explicit integral basis sends the incidence Tits Gram matrix to the",
        "standard `D_n` root lattice and sends all indecomposable dimension",
        "vectors bijectively onto the inversion roots of the displayed word.",
        "The JSON gives every hit, reduced word, basis, inversion root, and",
        "module-to-root correspondence.",
        "",
        "The exact Poincare-complement identities are:",
        "",
    ]
    for row in rows:
        lines.append(
            f"- `{row['case']}`: `P_{row['weyl_type']}(q) - P_[e,w](q) = "
            f"{row['poincare_complement_identity'].replace('P_', 'P_')}`."
        )
    lines += [
        "",
        "## Boundary of the certificate",
        "",
        "This proves a root-set statement and a coefficientwise length-profile",
        "identity for the three fixed algebras. It does **not** identify the",
        "quotient-closed inclusion lattice with Bruhat order, and it does not",
        "supply a statewise sorting-word bijection. Those stronger assertions",
        "must be proved separately before the pattern becomes a class theorem.",
        "",
    ]
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
