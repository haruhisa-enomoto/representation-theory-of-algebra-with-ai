"""Bruhat-interval certificate for the asymmetric seven-point grid deletion.

The incidence Tits lattice of ``([2] x [4]) - {(0,2)}`` is an E7 root
lattice in a non-simple basis.  This verifier exhausts its 126 roots using a
coordinate bound certified by the inverse Gram matrix, shows that the 47
nonnegative roots form a biclosed inversion set, constructs a reduced
47-letter word with exactly that inversion set, and enumerates its principal
Bruhat interval by the subword property.

The resulting Coxeter-length histogram is compared with the reverse of the
independently generated quotient-closed profile.

Run at repository root:

    bash tools/uv-run python \
      experiments/incidence-op/e7_grid_bruhat_interval_certificate.py
"""
from __future__ import annotations

import hashlib
import itertools
import json
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "data/incidence-op/asymmetric_e8_grid_deletion_certificate.json"
OUT_JSON = ROOT / "data/incidence-op/e7_grid_bruhat_interval_certificate.json"
OUT_MD = ROOT / "results/incidence-op/e7_grid_bruhat_interval_certificate.md"

# q(x)=x^T G x/2 in the seven incidence-vertex coordinates used by SOURCE.
GRAM = [
    [2, -1, 0, -1, 1, 0, 0],
    [-1, 2, -1, 0, -1, 0, 1],
    [0, -1, 2, 0, 0, 0, -1],
    [-1, 0, 0, 2, -1, 0, 0],
    [1, -1, 0, -1, 2, -1, 0],
    [0, 0, 0, 0, -1, 2, -1],
    [0, 1, -1, 0, 0, -1, 2],
]
FUNCTIONAL = (1, 3, 9, 27, 81, 243, 729)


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


def functional(root: tuple[int, ...]) -> int:
    return sum(weight * entry for weight, entry in zip(FUNCTIONAL, root))


def reflect(root: tuple[int, ...], reflecting_root: tuple[int, ...]) -> tuple[int, ...]:
    coefficient = inner(root, reflecting_root)
    return tuple(
        root[i] - coefficient * reflecting_root[i] for i in range(7)
    )


def coordinate_bounds() -> tuple[list[int], list[int]]:
    """Bounds from x_i^2 <= (x,Gx)(G^-1)_ii for roots."""
    det = determinant(GRAM)
    if det != 2:
        raise AssertionError("the seven-point Gram determinant changed")
    twice_inverse_diagonal = []
    bounds = []
    for omitted in range(7):
        minor = [
            [GRAM[i][j] for j in range(7) if j != omitted]
            for i in range(7) if i != omitted
        ]
        cofactor = determinant(minor)
        # 2*(G^-1)_ii = 2*cofactor/det = cofactor because det=2.
        twice_inverse_diagonal.append(cofactor)
        bound = 0
        while (bound + 1) ** 2 <= cofactor:
            bound += 1
        bounds.append(bound)
    return twice_inverse_diagonal, bounds


def root_system() -> tuple[list[tuple[int, ...]], list[int], list[int]]:
    inverse_diagonal, bounds = coordinate_bounds()
    roots = [
        root
        for root in itertools.product(
            *(range(-bound, bound + 1) for bound in bounds)
        )
        if inner(root, root) == 2
    ]
    if len(roots) != 126:
        raise AssertionError(f"expected 126 E7 roots, got {len(roots)}")
    return roots, inverse_diagonal, bounds


def is_sum_closed(subset: set[tuple[int, ...]], positive: set[tuple[int, ...]]) -> bool:
    for left in subset:
        for right in subset:
            total = tuple(a + b for a, b in zip(left, right))
            if total in positive and total not in subset:
                return False
    return True


def main() -> None:
    source = json.loads(SOURCE.read_text(encoding="utf-8"))
    roots, inverse_diagonal, bounds = root_system()
    if any(functional(root) == 0 for root in roots):
        raise AssertionError("the chosen positive-system functional lies on a root")
    positive = {root for root in roots if functional(root) > 0}
    module_roots = {root for root in roots if all(entry >= 0 for entry in root)}
    if len(positive) != 63 or len(module_roots) != 47:
        raise AssertionError("E7 positive/module-root count regression")

    simple_roots = sorted(
        root for root in positive
        if not any(
            tuple(root[i] - other[i] for i in range(7)) in positive
            for other in positive if other != root
        )
    )
    if len(simple_roots) != 7:
        raise AssertionError("the positive system does not have seven simples")
    cartan = [[inner(left, right) for right in simple_roots]
               for left in simple_roots]
    if determinant(cartan) != 2:
        raise AssertionError("the simple-root Cartan matrix is not E7")

    biclosed = (
        is_sum_closed(module_roots, positive)
        and is_sum_closed(positive - module_roots, positive)
    )
    if not biclosed:
        raise AssertionError("the 47 module roots are not biclosed")

    # Repeatedly remove a simple left descent. If S=Inv(w) and alpha_i is in
    # S, then Inv(s_i w)=s_i(S-{alpha_i}).
    current = set(module_roots)
    word: list[int] = []
    while current:
        choices = [i for i, root in enumerate(simple_roots) if root in current]
        if not choices:
            raise AssertionError(f"no simple left descent at size {len(current)}")
        letter = choices[0]
        reflecting_root = simple_roots[letter]
        current = {
            reflect(root, reflecting_root)
            for root in current if root != reflecting_root
        }
        if not current <= positive:
            raise AssertionError("left-descent peeling left the positive system")
        word.append(letter)
    if len(word) != 47:
        raise AssertionError("the peeled word does not have 47 letters")

    # Encode a Weyl element by the signed positive-root indices of the images
    # of the seven simple roots. This makes the million-state interval DP
    # compact while retaining exact integer root arithmetic.
    ordered_positive = sorted(positive)
    encode = {root: i + 1 for i, root in enumerate(ordered_positive)}
    encode.update({
        tuple(-entry for entry in root): -(i + 1)
        for i, root in enumerate(ordered_positive)
    })
    decode = {code: root for root, code in encode.items()}
    identity = tuple(encode[root] for root in simple_roots)

    def right_multiply_simple(state: tuple[int, ...], letter: int) -> tuple[int, ...]:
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

    # Independently reconstruct the inversion roots of the word.
    prefix = identity
    inversion_sequence = []
    for letter in word:
        root = decode[prefix[letter]]
        if root not in positive:
            raise AssertionError("the constructed word is not reduced")
        inversion_sequence.append(root)
        prefix = right_multiply_simple(prefix, letter)
    if set(inversion_sequence) != module_roots:
        raise AssertionError("word inversion set differs from module roots")

    # Principal Bruhat interval by the subword property. Coxeter length is
    # updated exactly from the sign of w(alpha_i).
    states: dict[tuple[int, ...], int] = {identity: 0}
    step_state_counts = []
    for letter in word:
        updates: dict[tuple[int, ...], int] = {}
        for state, length in states.items():
            target = right_multiply_simple(state, letter)
            target_length = length + (1 if state[letter] > 0 else -1)
            old_length = states.get(target)
            if old_length is None:
                old_length = updates.get(target)
            if old_length is not None and old_length != target_length:
                raise AssertionError("Coxeter length inconsistency")
            updates[target] = target_length
        states.update(updates)
        step_state_counts.append(len(states))

    histogram = [0] * 48
    for length in states.values():
        histogram[length] += 1
    q_profile = source["Q_profile_A"]
    if histogram != list(reversed(q_profile)):
        raise AssertionError("E7 Bruhat histogram differs from reverse Q profile")
    if len(states) != source["closed_state_count"]:
        raise AssertionError("E7 interval cardinality differs from closed-state count")

    payload = {
        "schema": "e7_grid_bruhat_interval_certificate_v1",
        "created_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": (
            "bash tools/uv-run python "
            "experiments/incidence-op/e7_grid_bruhat_interval_certificate.py"
        ),
        "source": str(SOURCE.relative_to(ROOT)),
        "source_sha256": sha256(SOURCE),
        "tits_gram": GRAM,
        "gram_determinant": determinant(GRAM),
        "twice_inverse_gram_diagonal": inverse_diagonal,
        "certified_coordinate_bounds": bounds,
        "root_count": len(roots),
        "positive_functional": list(FUNCTIONAL),
        "positive_root_count": len(positive),
        "module_root_count": len(module_roots),
        "module_roots_biclosed": biclosed,
        "simple_roots_in_incidence_coordinates": [list(root) for root in simple_roots],
        "simple_cartan_gram": cartan,
        "coxeter_type": "E7",
        "reduced_word_one_based": "".join(str(letter + 1) for letter in word),
        "word_length": len(word),
        "word_inversion_set_equals_nonnegative_tits_roots": True,
        "principal_interval_step_state_counts": step_state_counts,
        "principal_interval_state_count": len(states),
        "principal_interval_length_histogram": histogram,
        "quotient_selected_profile": q_profile,
        "bruhat_histogram_equals_reverse_quotient_profile": True,
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# E7 Bruhat interval for the asymmetric grid deletion",
        "",
        f"Date: {payload['created_at']}",
        "",
        f"Command: `{payload['command']}`",
        "",
        "The seven-point incidence Tits Gram has determinant two. Exact root",
        "enumeration, with coordinate bounds certified from its inverse Gram",
        f"matrix, gives `{len(roots)}` E7 roots. The `{len(module_roots)}`",
        "nonnegative roots are biclosed and are exactly the inversion set of",
        "the reduced word",
        "",
        "```text",
        payload["reduced_word_one_based"],
        "```",
        "",
        "Exact subword-property enumeration gives",
        f"`{len(states):,}` elements in the principal Bruhat interval. Its",
        "Coxeter-length histogram is",
        "",
        f"`{histogram}`.",
        "",
        "This is coefficientwise the reverse of the independently computed",
        "selected-object quotient profile. Thus",
        "",
        "```text",
        "R_Q(A;q) = sum_{u <= w} q^(47-length(u))",
        "```",
        "",
        "for this fixed specimen. This is an aggregate Bruhat certificate, not",
        "a statewise trace/sorting identification and not a proof for the full",
        "incidence class.",
    ]
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
