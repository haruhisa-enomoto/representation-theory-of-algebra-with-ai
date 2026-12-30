"""Exact ORT probe for four equioriented tails on the double fork.

The external tail lengths ``(a,b,c,d)`` belong respectively to endpoints
``(2,3,4,5)`` in

    tail_a -> 2 -> v -> 3 -> tail_b,
                    |
                    v
                    w
                   ^ \
                  /   -> 5 -> tail_d
        tail_c -> 4

with zero turns ``2->v->3`` and ``4->w->5``.  Total reversal sends the
parameter tuple to ``(d,c,b,a)``.

Run from the repository root:

    bash tools/uv-run python \
      experiments/op-invariance/four_arm_double_fork_ort_probe.py

Use ``--write`` only to refresh the paired JSON and Markdown artifacts.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, "lib/python")

from subcat.ort_square import (
    four_arm_double_fork_boundaries as four_arm_boundaries,
    joint_square_count_at_one,
    joint_square_evaluations,
    joint_square_profile,
    poly_add,
    poly_exact_div,
    poly_mul,
    poly_shift,
    poly_sub,
    poly_evaluate,
    q_factorial,
    q_integer,
)


ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = ROOT / "data/op-invariance/four_arm_double_fork_ort_probe.json"
RESULT_PATH = ROOT / "results/op-invariance/four_arm_double_fork_ort_probe.md"
COMMAND = (
    "bash tools/uv-run python "
    "experiments/op-invariance/four_arm_double_fork_ort_probe.py"
)
CONVENTIONS = (
    "Finite-dimensional right modules over an algebraically closed field; "
    "quotient closure means Fac(add C), including quotients of arbitrary "
    "finite direct sums; the ORT kept-set grading is q^{|C|}."
)


def product(polynomials):
    answer = (1,)
    for polynomial in polynomials:
        answer = poly_mul(answer, polynomial)
    return answer


def nerve_profile(a: int, b: int, c: int, d: int):
    numerator = product(
        [
            q_factorial(a + d + 5),
            q_factorial(a + c + 5),
            q_factorial(b + d + 5),
            q_factorial(b + c + 5),
            q_factorial(3),
        ]
    )
    denominator = product(q_factorial(x + 4) for x in (a, b, c, d))
    return poly_exact_div(numerator, denominator)


def first_carrier_defect(a: int, b: int, c: int, d: int):
    numerator = product(
        [
            poly_shift((1,), 8),
            q_integer(5),
            q_factorial(3),
            *(q_integer(x + 1) for x in (a, b, c, d)),
            *(
                q_factorial(left + right + 5)
                for left in (a, b)
                for right in (c, d)
            ),
        ]
    )
    denominator = product(q_factorial(x + 5) for x in (a, b, c, d))
    return poly_exact_div(numerator, denominator)


def second_carrier_seed():
    return product(
        [
            poly_shift((1,), 21),
            *(q_integer(2) for _ in range(4)),
            q_integer(3),
            q_integer(4),
            q_integer(7),
        ]
    )


def second_carrier_restoration(a: int, b: int, c: int, d: int):
    pars = (a, b, c, d)
    numerator = product(
        [
            first_carrier_defect(*pars),
            poly_shift((1,), 13),
            q_integer(4),
            q_integer(7),
            *(q_integer(x) for x in pars),
        ]
    )
    denominator = product(
        [q_integer(2), q_integer(5), *(q_integer(x + 6) for x in pars)]
    )
    return poly_exact_div(numerator, denominator)


def third_carrier_correction(a: int, b: int, c: int, d: int):
    pars = (a, b, c, d)
    numerator = product(
        [
            second_carrier_restoration(*pars),
            poly_shift((1,), 18),
            q_integer(5),
            q_integer(9),
            *(q_integer(x - 1) for x in pars),
        ]
    )
    denominator = product(
        [q_integer(3), q_integer(7), *(q_integer(x + 7) for x in pars)]
    )
    magnitude = poly_exact_div(numerator, denominator)
    return tuple(-coefficient for coefficient in magnitude)


def q1_nerve(a: int, b: int, c: int, d: int) -> int:
    numerator = (
        math.factorial(a + d + 5)
        * math.factorial(a + c + 5)
        * math.factorial(b + d + 5)
        * math.factorial(b + c + 5)
        * math.factorial(3)
    )
    denominator = math.prod(math.factorial(x + 4) for x in (a, b, c, d))
    return numerator // denominator


def q1_first_carrier(a: int, b: int, c: int, d: int) -> int:
    pars = (a, b, c, d)
    return (
        q1_nerve(*pars)
        * 5
        * math.prod(x + 1 for x in pars)
        // math.prod(x + 5 for x in pars)
    )


def q1_total_only_second_candidate(a: int, b: int, c: int, d: int) -> int:
    pars = (a, b, c, d)
    total = sum(pars)
    return (
        2**4
        * 3
        * 4
        * math.factorial(total + 3)
        // math.factorial(6)
        * math.prod(math.comb(x + 1, 2) for x in pars)
    )


def q1_second_carrier(a: int, b: int, c: int, d: int) -> int:
    pars = (a, b, c, d)
    numerator = q1_first_carrier(*pars) * 14 * math.prod(pars)
    denominator = 5 * math.prod(x + 6 for x in pars)
    if numerator % denominator:
        raise AssertionError("the second carrier is not integral at q=1")
    return numerator // denominator


def q1_candidate_terms(a: int, b: int, c: int, d: int):
    """Conjectural very-well-poised terms, with k<=3 currently tested."""

    pars = (a, b, c, d)
    terms = [Fraction(q1_nerve(*pars)), Fraction(-q1_first_carrier(*pars))]
    for k in range(2, min(pars) + 2):
        ratio = Fraction((k + 2) * (2 * k + 3), k * (2 * k + 1))
        for x in pars:
            ratio *= Fraction(x + 2 - k, x + 4 + k)
        terms.append(-terms[-1] * ratio)
    return terms


def exact_profile(pars):
    rows, columns = four_arm_boundaries(*pars)
    return joint_square_profile(rows, columns, ("v", "w"))


def exact_count_at_one(pars):
    rows, columns = four_arm_boundaries(*pars)
    return joint_square_count_at_one(rows, columns, ("v", "w"))


def exact_evaluations(pars, values):
    rows, columns = four_arm_boundaries(*pars)
    return joint_square_evaluations(rows, columns, ("v", "w"), values)


def case_key(pars) -> str:
    return ",".join(map(str, pars))


def build_payload():
    q_exact = {}
    boolean_profiles = {}
    seed = second_carrier_seed()
    for a in range(2):
        for b in range(2):
            for c in range(2):
                for d in range(2):
                    pars = (a, b, c, d)
                    profile, compatible = exact_profile(pars)
                    predicted = poly_sub(nerve_profile(*pars), first_carrier_defect(*pars))
                    predicted = poly_add(predicted, second_carrier_restoration(*pars))
                    if profile != predicted:
                        raise AssertionError(f"Boolean formula failed at {pars}")
                    boolean_profiles[pars] = profile
                    q_exact[case_key(pars)] = {
                        "profile": list(profile),
                        "compatible_boundary_tuples": compatible,
                        "identity": "Nerve-D1" if 0 in pars else "Nerve-D1+E2_seed",
                    }
    for pars, profile in boolean_profiles.items():
        if profile != boolean_profiles[tuple(reversed(pars))]:
            raise AssertionError(f"total reversal failed at Boolean tuple {pars}")

    deep_expected = poly_add(
        poly_sub(nerve_profile(2, 1, 1, 1), first_carrier_defect(2, 1, 1, 1)),
        second_carrier_restoration(2, 1, 1, 1),
    )
    if second_carrier_restoration(1, 1, 1, 1) != seed:
        raise AssertionError("the rational second-carrier formula lost its seed")
    for pars in ((2, 1, 1, 1), (1, 1, 1, 2)):
        profile, compatible = exact_profile(pars)
        if profile != deep_expected:
            raise AssertionError(f"deep q-profile formula failed at {pars}")
        q_exact[case_key(pars)] = {
            "profile": list(profile),
            "compatible_boundary_tuples": compatible,
            "identity": "Nerve-D1+q^21[2]^4[3][4][7][3][8]",
        }
    if q_exact["2,1,1,1"]["profile"] != q_exact["1,1,1,2"]["profile"]:
        raise AssertionError("non-Boolean reversal profile failed")

    q1_cases = (
        (1, 1, 1, 1),
        (2, 1, 1, 1),
        (1, 1, 1, 2),
        (1, 1, 2, 1),
        (2, 1, 2, 1),
        (2, 2, 1, 1),
        (2, 1, 1, 2),
        (1, 2, 2, 1),
        (3, 1, 1, 1),
        (2, 2, 2, 2),
    )
    q1_controls = {}
    all_two_numeric = exact_evaluations((2, 2, 2, 2), (1, 2, 3))
    for pars in q1_cases:
        if pars == (2, 2, 2, 2):
            total = all_two_numeric[1]
        elif case_key(pars) in q_exact:
            total = sum(q_exact[case_key(pars)]["profile"])
        else:
            total = exact_count_at_one(pars)
        nerve = q1_nerve(*pars)
        first = q1_first_carrier(*pars)
        restoration = total - nerve + first
        arm_gaussians = math.prod(math.comb(x + 1, 2) for x in pars)
        total_only = q1_total_only_second_candidate(*pars)
        corrected_second = q1_second_carrier(*pars)
        terms = q1_candidate_terms(*pars)
        if any(term.denominator != 1 for term in terms):
            raise AssertionError(f"nonintegral candidate term at q=1 for {pars}")
        predicted_total = sum(terms)
        if predicted_total != total:
            raise AssertionError(f"candidate series failed at q=1 for {pars}")
        q1_controls[case_key(pars)] = {
            "exact_closed_sets": total,
            "nerve_at_one": nerve,
            "D1_at_one": first,
            "restoration_E": restoration,
            "product_binomial_xplus1_choose2": arm_gaussians,
            "normalized_E": restoration // arm_gaussians,
            "total_only_E2_candidate": total_only,
            "residual_after_total_only_candidate": restoration - total_only,
            "corrected_E2_from_D1_ratio": corrected_second,
            "residual_after_corrected_E2": restoration - corrected_second,
            "candidate_terms_T0_onward": [int(term) for term in terms],
            "candidate_series_total": int(predicted_total),
        }

    base = q1_controls["1,1,1,1"]["normalized_E"]
    kernel = [
        [
            q1_controls["1,1,1,1"]["normalized_E"] // base,
            q1_controls["1,1,2,1"]["normalized_E"] // base,
        ],
        [
            q1_controls["2,1,1,1"]["normalized_E"] // base,
            q1_controls["2,1,2,1"]["normalized_E"] // base,
        ],
    ]
    determinant = kernel[0][0] * kernel[1][1] - kernel[0][1] * kernel[1][0]
    if kernel != [[1, 8], [8, 72]] or determinant != 8:
        raise AssertionError("the smallest normalized side kernel changed")
    if q1_controls["2,2,1,1"]["residual_after_total_only_candidate"] != -96_768:
        raise AssertionError("the same-side total-only obstruction changed")
    if q1_controls["3,1,1,1"]["normalized_E"] // base != 72:
        raise AssertionError("the within-side distribution control changed")
    if q1_controls["2,2,1,1"]["normalized_E"] // base != 64:
        raise AssertionError("the balanced within-side control changed")

    all_two_candidate = poly_add(
        poly_add(
            poly_sub(nerve_profile(2, 2, 2, 2), first_carrier_defect(2, 2, 2, 2)),
            second_carrier_restoration(2, 2, 2, 2),
        ),
        third_carrier_correction(2, 2, 2, 2),
    )
    numeric_values = (2, 3)
    numeric_actual = {value: all_two_numeric[value] for value in numeric_values}
    numeric_expected = {
        value: poly_evaluate(all_two_candidate, value) for value in numeric_values
    }
    if numeric_actual != numeric_expected:
        raise AssertionError("the k=3 candidate failed at numeric q")

    return {
        "schema": "op_invariance_four_arm_double_fork_ort_probe_v1",
        "date": "2026-07-13",
        "command": COMMAND,
        "conventions": CONVENTIONS,
        "parameter_convention": {
            "tuple": "(a,b,c,d) are tail lengths beyond endpoints (2,3,4,5)",
            "equioriented_arrows": (
                "tail_a->2->v; v->3->tail_b; tail_c->4->w; w->5->tail_d"
            ),
            "relations": ["2->v->3=0", "4->w->5=0"],
            "total_reversal": "(a,b,c,d) -> (d,c,b,a)",
        },
        "formulae": {
            "Nerve": (
                "[a+d+5]![a+c+5]![b+d+5]![b+c+5]![3]!/"
                "([a+4]![b+4]![c+4]![d+4]!)"
            ),
            "D1": (
                "q^8[5][3]! prod_x[x+1] "
                "prod_{i in {a,b},j in {c,d}}[i+j+5]!/prod_x[x+5]!"
            ),
            "E2_seed": "q^21[2]^4[3][4][7]",
            "E2_over_D1": (
                "q^13[4][7]/([2][5]) prod_x [x]/[x+6]"
            ),
            "conjectural_hypergeometric_term_ratio": (
                "T_k/T_{k-1}=-q^(5k+3)[k+2][2k+3]/([k][2k+1]) "
                "prod_x[x+2-k]/[x+4+k]; k=1,2 exact-q verified, "
                "k=3 verified at q=1,2,3 for (2,2,2,2)"
            ),
            "conjectural_normalized_series": (
                "R/Nerve=sum_k (-1)^k q^((5k^2+11k)/2) "
                "([2k+3]/[3])Gauss(k+2,2) "
                "prod_x Gauss(x+1,k)/Gauss(x+4+k,k)"
            ),
            "very_well_poised_dictionary": (
                "lim_{f->infinity} 8W7(q^3; q^(-a-1),q^(-b-1),"
                "q^(-c-1),q^(-d-1),f; q, q^(a+b+c+d+12)/f)"
            ),
        },
        "q_exact_cases": q_exact,
        "q1_controls": q1_controls,
        "normalized_side_kernel": {
            "interpretation": (
                "pre-D1 normalization artifact; E2/D1 is fully symmetric in the four arms"
            ),
            "side_states": ["(1,1)", "(2,1)"],
            "matrix_after_dividing_base_and_arm_Gaussians": kernel,
            "determinant": determinant,
            "rank": 2,
            "within_left_total_four": {
                "distribution_(3,1)": 72,
                "distribution_(2,2)": 64,
            },
        },
        "k3_all_two": {
            "q1_exact_profile": q1_controls["2,2,2,2"]["exact_closed_sets"],
            "q1_T3": q1_controls["2,2,2,2"]["residual_after_corrected_E2"],
            "numeric_q_actual": {str(key): value for key, value in numeric_actual.items()},
            "numeric_q_candidate": {str(key): value for key, value in numeric_expected.items()},
            "full_symbolic_candidate_coefficients": list(all_two_candidate),
        },
        "verified_scope": (
            "exact q profiles for all 16 tuples in {0,1}^4 and the reversal "
            "pair (2,1,1,1),(1,1,1,2); exact q=1 contractions for the ten "
            "listed controls, including four same/cross-position length-two tests "
            "and the first k=3 case (2,2,2,2), also evaluated exactly at q=2,3"
        ),
    }


def result_markdown(payload) -> str:
    same = payload["q1_controls"]["2,2,1,1"]
    cross = payload["q1_controls"]["2,1,2,1"]
    return f"""# Four-arm double-fork ORT probe

Date: {payload['date']}

Command: `{payload['command']}`

Conventions: {payload['conventions']}

The parameters `(a,b,c,d)` are the equioriented tail lengths beyond
`(2,3,4,5)`.  Total reversal is `(a,b,c,d) -> (d,c,b,a)`.

The exact four-line ORT inverse limit verifies on all 16 Boolean tuples:

```text
R = Nerve - D1                         if some arm is zero,
R = Nerve - D1 + q^21[2]^4[3][4][7]  at (1,1,1,1).
```

It also verifies the full `q` profile at `(2,1,1,1)` and its total reversal,
where the restoration is multiplied by `[3][8]`.

Uniformly on every exact control, the second term is recovered from the
first by

```text
E2/D1 = q^13 [4][7]/([2][5]) product_x [x]/[x+6].
```

This keeps the grouping dependence already present in `D1`.

The scalar total-length continuation is false.  At `(2,2,1,1)` the exact
restoration is **{same['restoration_E']:,}**, whereas the total-only candidate
is **{same['total_only_E2_candidate']:,}**, leaving **{same['residual_after_total_only_candidate']:,}**.
At the cross-position tuple `(2,1,2,1)`, both values are
**{cross['restoration_E']:,}**.

The first two ratios have the hypergeometric continuation

```text
T_k/T_(k-1) = -q^(5k+3) [k+2][2k+3]/([k][2k+1])
               product_x [x+2-k]/[x+4+k].
```

The cases `k=1,2` are verified at full `q`.  The first new term `k=3` is
verified at `q=1` on `(2,2,2,2)`, where the exact profile is
`322,555,322,880` and `T_3=-233,280`.  The general terms `k>=3` remain a
conjectural terminating very-well-poised continuation.

Equivalently, with `S=a+b+c+d`, the candidate normalized profile is

```text
lim_(f->infinity) 8W7(q^3;
  q^(-a-1),q^(-b-1),q^(-c-1),q^(-d-1),f;
  q,q^(S+12)/f).
```

This is the natural Bailey-argument degeneration of the very-well-poised
series; generic independent arms do not satisfy the extra `z=q` condition
of Jackson's terminating balanced specialization.

If one divides only by the four arm factors `binom(x+1,2)` and by the
minimal restoration, the smallest left/right table is

```text
[[1, 8],
 [8, 72]],
```

of determinant `8` and rank `2`.  Moreover the left-side distributions
`(3,1)` and `(2,2)`, which have the same total, give normalized values `72`
and `64`.  This is **not** a second-carrier asymmetry: after the correct
normalization by `D1`, `E2/D1` is symmetric in all four arms.  The table
only records the grouping dependence already carried by the nerve/`D1`
prefactor.

Verified scope: {payload['verified_scope']}.
"""


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    payload = build_payload()
    rendered = result_markdown(payload)
    if args.write:
        DATA_PATH.write_text(json.dumps(payload, indent=2) + "\n")
        RESULT_PATH.write_text(rendered)
    else:
        expected = json.loads(DATA_PATH.read_text())
        if payload != expected:
            raise AssertionError("fresh payload differs from paired JSON")
        if rendered != RESULT_PATH.read_text():
            raise AssertionError("fresh summary differs from paired Markdown")
    print("four-arm exact q cases:", len(payload["q_exact_cases"]))
    print("four-arm q=1 controls:", len(payload["q1_controls"]))
    print("normalized side kernel:", payload["normalized_side_kernel"])
    print("all checks pass")


if __name__ == "__main__":
    main()
