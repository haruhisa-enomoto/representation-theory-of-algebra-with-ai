"""Verify the 59-dimensional rational feedback algebra with the nonscalar pencil."""

import argparse
from collections import Counter
from fractions import Fraction
from importlib.metadata import version
import json
from pathlib import Path

import qpa


VERTICES = ["1", "2", "v"]
ARROWS = [
    ("2", "1", "b"), ("2", "1", "g"),
    ("1", "v", "u"), ("1", "v", "r"), ("2", "v", "c"),
    ("v", "2", "m0"), ("v", "2", "m1"),
    *[("v", "1", f"n{i}") for i in range(2, 12)],
]
IDENTITY = (Fraction(0), 0)


def arrow_grading():
    # (a,b) represents x^a t^b, where txt^-1 = x^3.
    h = [IDENTITY, (0, 1), (1, 0), (Fraction(2, 3), 0), (Fraction(1, 3), 0)]
    k = [IDENTITY, (1, 0), (1, -1), (Fraction(2, 3), -1), (Fraction(1, 3), -1)]
    degrees = {name: IDENTITY for _, _, name in ARROWS}
    degrees["g"] = (0, -1)
    for i, degree in enumerate(h + k, start=2):
        degrees[f"n{i}"] = degree
    return degrees, Counter([IDENTITY, IDENTITY] + h + k)


def group_degree(word, degrees):
    a, b = IDENTITY
    for letter in word:
        c, d = degrees[letter]
        a, b = a + Fraction(3) ** b * c, b + d
    return a, b


def presentation(degrees):
    quiver = qpa.Quiver(VERTICES, ARROWS)
    paths = qpa.PathAlgebra(qpa.Field.rational(), quiver)

    def element(word):
        return paths.element(quiver.path(list(word)))

    words = [
        "u m0", "r m1", "c n11 u", "b u", "g u",
        "m0 b u", "m1 b u", "m0 c", "m1 c",
    ]
    for i in range(2, 12):
        words.extend([f"n{i} u m0", f"n{i} r m1"])
    allowed = {(name,) for _, _, name in ARROWS}
    for text in words:
        word = tuple(text.split())
        for i in range(len(word)):
            for j in range(i + 1, len(word) + 1):
                allowed.add(word[i:j])

    targets = {name: target for _, target, name in ARROWS}
    forbidden = [
        word + (name,)
        for word in allowed
        for source, _, name in ARROWS
        if targets[word[-1]] == source
        and word + (name,) not in allowed
        and word[1:] + (name,) in allowed
    ]
    relations = [element(word) for word in sorted(forbidden)]
    identifications = [
        (("u", "m0"), ("r", "m1"), 1),
        (("m0", "c"), ("m1", "b", "u"), -1),
        (("m1", "c"), ("m0", "b", "u"), 1),
    ]
    for first, second, sign in identifications:
        assert group_degree(first, degrees) == group_degree(second, degrees)
        left, right = element(first), element(second)
        relations.append(left - right if sign == 1 else left + right)
    return paths.quotient(relations), len(forbidden), len(identifications)


def check_graded_dimensions(algebra, degrees, eta):
    basis = algebra.canonical_basis()
    corners = [[Counter() for _ in VERTICES] for _ in VERTICES]
    for element in basis:
        path = element.tip_monomial
        i = VERTICES.index(path.source)
        j = VERTICES.index(path.target)
        degree = group_degree([str(arrow) for arrow in path.walk], degrees)
        corners[i][j][degree] += 1

    one = Counter([IDENTITY])
    chi = Counter([(0, -1), (Fraction(1, 3), -1)])
    expected = [
        [one, one, one + one],
        [one + chi, one, one + one + chi],
        [eta, eta, eta + eta - one],
    ]
    assert corners == expected
    return [
        [
            [
                {"x_exponent": str(a), "t_exponent": b, "multiplicity": n}
                for (a, b), n in sorted(corner.items())
            ]
            for corner in row
        ]
        for row in corners
    ]


def feedback_actions(algebra):
    gen = algebra.generator
    beta, gamma, u, r, c = (gen(name) for name in ("b", "g", "u", "r", "c"))
    m = [gen("m0"), gen("m1")]
    alpha = u * m[0]
    assert alpha == r * m[1] and not alpha.is_zero
    n = [m[0] * beta, m[1] * beta] + [gen(f"n{i}") for i in range(2, 12)]
    m.extend([a * alpha for a in n[2:]])
    delta = c * n[11]
    assert not delta.is_zero
    assert (m[0] * c + m[1] * beta * u).is_zero
    assert m[1] * c == m[0] * beta * u
    assert (r * m[0]).is_zero and (gamma * r).is_zero
    assert all((gen(name) * gamma).is_zero for _, target, name in ARROWS if target == "2")

    # Both lists form actual corner bases. Their distinct normal words certify
    # independence, and the two corner dimensions are both 12.
    for columns in (m, n):
        assert all(not x.is_zero for x in columns)
        assert len({str(x.tip_monomial) for x in columns}) == 12
    zero = algebra.zero()
    for i, (ni, mi) in enumerate(zip(n, m, strict=True)):
        assert ni * alpha == (mi if i >= 2 else zero)
        assert mi * beta == (ni if i < 2 else zero)
        assert (mi * gamma).is_zero and (mi * delta).is_zero
    return {
        "N_alpha_rank": 10,
        "N_beta_gamma_delta_joint_image_dimension": 2,
        "matrix_of_m_times_c_in_the_m_beta_u_basis": [[0, -1], [1, 0]],
    }


def syzygy_record(module, expected):
    results = []
    for dimension, top, split in expected:
        module = module.first_syzygy()
        projection = module.socle_inclusion().compose(module.top_projection())
        actual = {
            "dimension": module.dimension_vector,
            "top": module.top().dimension_vector,
            "simple_summands": projection.image_module().dimension_vector,
        }
        assert list(actual.values()) == [dimension, top, split], actual
        results.append(actual)
    return results


def compute():
    degrees, eta = arrow_grading()
    algebra, num_zero, num_binomial = presentation(degrees)
    projectives = algebra.indecomposable_projectives()
    rows = [p.dimension_vector for p in projectives]
    assert int(algebra.dimension()) == 59
    assert rows == [[1, 1, 2], [3, 1, 4], [12, 12, 23]]
    opposite = algebra.opposite()
    _, s2, sv = opposite.simple_modules()
    i1, i2, iv = opposite.indecomposable_injectives()
    modules = {
        "S2": syzygy_record(s2, [
            ([1, 0, 12], [0, 0, 2], [0, 0, 0]),
            ([3, 8, 34], [3, 2, 0], [0, 0, 0]),
            ([2, 3, 26], [0, 3, 4], [0, 2, 0]),
        ]),
        "Sv": syzygy_record(sv, [
            ([2, 4, 22], [2, 1, 0], [0, 0, 0]),
            ([1, 3, 14], [0, 3, 2], [0, 2, 0]),
        ]),
        "I1": syzygy_record(i1, [([0, 0, 10], [0, 0, 10], [0, 0, 10])]),
        "I2": syzygy_record(i2, [([3, 11, 65], [3, 9, 29], [0, 3, 27])]),
        "Iv": syzygy_record(iv, [([2, 6, 143], [2, 4, 121], [0, 2, 119])]),
    }
    return {
        "field": "Q",
        "qpa-rust": version("qpa-rust"),
        "vertices": VERTICES,
        "path_order": "travel",
        "cartan_orientation": "H[i,j] counts e_i A e_j",
        "grading": "BS(1,3), listed as x^a t^b with txt^-1=x^3",
        "dimension": int(algebra.dimension()),
        "arrows": len(ARROWS),
        "minimal_forbidden_words": num_zero,
        "homogeneous_binomial_relations": num_binomial,
        "cartan": rows,
        "graded_cartan": check_graded_dimensions(algebra, degrees, eta),
        "feedback": feedback_actions(algebra),
        "left_module_convention": "right QPA modules over the opposite algebra",
        "syzygy_order": "successive positive degrees starting at one",
        "split_test": "dimension vector of image(socle -> module -> top)",
        "left_syzygies": modules,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--output", type=Path)
    mode.add_argument("--verify", type=Path)
    args = parser.parse_args()
    record = compute()
    if args.output:
        args.output.write_text(json.dumps(record, indent=2) + "\n")
    elif record != json.loads(args.verify.read_text()):
        raise ValueError("The recomputed feedback algebra differs from the certificate.")
    print("Verified the graded Cartan matrix, the two feedback ranks and eight left syzygies.")


if __name__ == "__main__":
    main()
