"""Check the exponent-five word calculations over the formal ring F₂[I,L]."""

import argparse
import json
from itertools import product
from pathlib import Path


def multiply(*polynomials):
    result = {("", 0, 0)}
    for polynomial in polynomials:
        terms = set()
        for left, i, l in result:
            for right, j, m in polynomial:
                terms.symmetric_difference_update({(left + right, i + j, l + m)})
        result = terms
    return result


def primitive(polynomial):
    result = {("b" + word[2:], i, l) for word, i, l in polynomial if word.startswith("xx")}
    tails = {(word[2:], i, l) for word, i, l in polynomial if word.startswith("xb")}
    if tails:
        result ^= multiply({("xb", 0, 0), ("bx", 0, 0)}, primitive(tails))
    return result


def boundary(polynomial):
    result = set()
    for word, i, l in polynomial:
        for index, letter in enumerate(word):
            if letter == "b":
                result.symmetric_difference_update({(word[:index] + "xx" + word[index + 1 :], i, l)})
    return result


def commutator(left, right):
    return multiply(left, right) ^ multiply(right, left)


def required_differential(images, n):
    q = n // 2
    result = set()
    if n % 2:
        for j in range(1, q + 1):
            result ^= commutator(images[2 * j], images[2 * (q - j) + 1])
    else:
        for j in range(1, q):
            result ^= multiply(images[2 * j], images[2 * (q - j)])
        for indices in product(range(q), repeat=5):
            if sum(indices) == q - 1:
                result ^= multiply(*(images[2 * j + 1] for j in indices))
    return result


def build_symbolic_images():
    c = {("xb", 0, 0), ("bx", 0, 0)}
    x = {("x", 0, 0)}
    images = {1: x}
    for n in range(2, 7):
        differential = required_differential(images, n)
        value = primitive(differential)
        if n == 3:
            value ^= multiply(c, c, {("", 1, 0)})
        if n == 4:
            value ^= multiply(c, c, c, x, {("", 0, 1)})
        assert boundary(value) == differential
        images[n] = value
    return images


def coefficient(polynomial, witness):
    return {(i, l) for word, i, l in polynomial if word == witness}


def specialize(polynomial, first_bit, second_bit):
    result = set()
    for word, i, l in polynomial:
        if (first_bit or i == 0) and (second_bit or l == 0):
            result.symmetric_difference_update({word})
    return result



def compute_certificate():
    images = build_symbolic_images()
    witness = "xb" * 5 + "x"
    left = commutator(images[4], images[3])
    right = commutator(images[6], images[1])
    assert coefficient(commutator(images[2], images[5]), witness) == set()
    assert coefficient(left, witness) == {(0, 1)}
    assert coefficient(right, witness) == {(0, 0), (0, 1)}
    assert coefficient(required_differential(images, 7), witness) == {(0, 0)}

    return {
        "ring": "F2[I,L]",
        "relations": {"dx": "0", "db": "xx"},
        "witness_word": witness,
        "coefficient_monomials_I_L": {
            "commutator_u2_u5": sorted(map(list, coefficient(commutator(images[2], images[5]), witness))),
            "commutator_u4_u3": sorted(map(list, coefficient(left, witness))),
            "commutator_u6_x": sorted(map(list, coefficient(right, witness))),
            "sum": sorted(map(list, coefficient(required_differential(images, 7), witness))),
        },
        "specializations": [
            {
                "I": first_bit, "L": second_bit,
                "u4_u3_coefficient": int(witness in specialize(left, first_bit, second_bit)),
                "u6_x_coefficient": int(witness in specialize(right, first_bit, second_bit)),
                "u3_to_u6_terms": [
                    len(specialize(images[n], first_bit, second_bit)) for n in range(3, 7)
                ],
            }
            for first_bit, second_bit in product(range(2), repeat=2)
        ],
    }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="write the deterministic local certificate")
    args = parser.parse_args()
    path = Path(__file__).resolve().parents[2] / "data/auslander-reiten-counterexample/rp2-loop-obstruction.json"
    document = compute_certificate()
    if args.write:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(document, ensure_ascii=False, indent=2) + "\n")
    if json.loads(path.read_text()) != document:
        raise SystemExit("Stored certificate differs from the symbolic calculation.")
    print("Verified 0, L, and 1+L at the witness word, with total 1.")


if __name__ == "__main__":
    main()
