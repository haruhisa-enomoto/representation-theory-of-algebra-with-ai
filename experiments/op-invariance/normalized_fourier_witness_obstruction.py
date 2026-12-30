"""Exact obstruction to normalized Fourier-witness transport for OP.

For an omitted indecomposable X and a selected set C, the quotient-side
witness space is the annihilator in D(top X) of the trace of C.  The
submodule-side witness space is soc(X) intersected with the joint kernel of
all maps X -> C.  Normalize the number of nonzero witnesses by the number of
nonzero vectors in the ambient top-dual/socle space and multiply over all
omitted X.

This fixed experiment evaluates that natural positive Fourier average on the
hereditary A3 fork and on the x^3 lollipop.  It uses their exact Horn systems
and coordinate top-cover data, so the calculation is symbolic in the finite
field cardinality K and valid over every finite field.
"""
from __future__ import annotations

import argparse
import json
from collections import Counter
from datetime import datetime
from pathlib import Path

import sympy as sp


REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_JSON = REPO_ROOT / "data/op-invariance/normalized_fourier_witness_obstruction.json"
DEFAULT_MD = REPO_ROOT / "results/op-invariance/normalized_fourier_witness_obstruction.md"

K, Z = sp.symbols("K Z")


CASES = {
    "A3_fork": {
        "objects": ["a", "b", "c", "x", "y", "t"],
        "description": "hereditary A3, 1 -> 2 <- 3",
        "q_rules": [
            (("x",), "a"),
            (("y",), "c"),
            (("t",), "a"),
            (("t",), "c"),
            (("x", "y"), "t"),
        ],
        "s_rules": [
            (("t",), "x"),
            (("t",), "y"),
            (("x",), "b"),
            (("y",), "b"),
        ],
        # For an omitted target, each set lists the sources whose trace hits
        # that coordinate axis in top(target).  The target identity need not
        # be listed because the target is omitted in the witness product.
        "q_multitops": {
            "t": [("x",), ("y",)],
        },
        "expected_profile": [1, 3, 5, 6, 5, 3, 1],
        "expected_exponents": [
            {0: 1},
            {0: 3},
            {0: 3, 1: 2},
            {0: 2, 1: 4},
            {0: 3, 1: 2},
            {0: 3},
            {0: 1},
        ],
        "expected_defect": -2 * K * Z**2 * (1 + Z) ** 2 / (K + 1),
    },
    "lollipop_x3": {
        "objects": ["P1", "P2", "I1", "I2", "S2", "P2B", "I2B"],
        "description": "k(1 -a-> 2, x:2->2)/(ax,x^3)",
        "q_rules": [
            (("P1",), "I1"),
            (("I2",), "I1"),
            (("I2B",), "I1"),
            (("P1", "P2"), "I2"),
            (("P2", "I2B"), "I2"),
            (("P2",), "S2"),
            (("P2",), "P2B"),
            (("I2",), "S2"),
            (("I2",), "P2B"),
            (("P2B",), "S2"),
            (("I2B",), "S2"),
            (("P1", "P2"), "I2B"),
            (("P1", "I2"), "I2B"),
            (("P1", "P2B"), "I2B"),
        ],
        "s_rules": [
            (("I2",), "P1"),
            (("I2",), "P2"),
            (("I2",), "S2"),
            (("I2",), "P2B"),
            (("I2",), "I2B"),
            (("I2B",), "P1"),
            (("I2B",), "S2"),
            (("I2B",), "P2B"),
            (("P1",), "S2"),
            (("P2",), "S2"),
            (("P2",), "P2B"),
            (("P2B",), "S2"),
        ],
        "q_multitops": {
            "I2": [("P1", "I2B"), ("P2",)],
            "I2B": [("P1",), ("P2", "I2", "P2B")],
        },
        "expected_profile": [1, 2, 3, 4, 4, 3, 2, 1],
        "expected_exponents": [
            {0: 1},
            {0: 2},
            {0: 1, 1: 1, 2: 1},
            {1: 2, 2: 2},
            {1: 3, 2: 1},
            {0: 1, 1: 2},
            {0: 2},
            {0: 1},
        ],
        "expected_defect": (
            -K
            * Z**2
            * (1 + Z)
            * (2 * K * (Z**2 + Z + 1) + 2 * Z**2 + 3 * Z + 3)
            / (K + 1) ** 2
        ),
    },
}


def closure(seed: frozenset[str], rules: list[tuple[tuple[str, ...], str]]) -> frozenset[str]:
    current = set(seed)
    while True:
        old = len(current)
        for premise, target in rules:
            if set(premise) <= current:
                current.add(target)
        if len(current) == old:
            return frozenset(current)


def closed_sets(objects: list[str], rules: list[tuple[tuple[str, ...], str]]) -> list[frozenset[str]]:
    out = []
    for mask in range(1 << len(objects)):
        subset = frozenset(objects[i] for i in range(len(objects)) if mask & (1 << i))
        if closure(subset, rules) == subset:
            out.append(subset)
    return out


def profile(family: list[frozenset[str]], n: int) -> list[int]:
    values = [0] * (n + 1)
    for subset in family:
        values[len(subset)] += 1
    return values


def q_exponent_counts(case: dict, family: list[frozenset[str]]) -> list[Counter[int]]:
    """Count partial two-dimensional top witnesses by closed-set rank.

    Each omitted two-dimensional top has either two uncovered axes (normalized
    factor 1), one uncovered axis (factor 1/(K+1)), or no uncovered axis.  The
    last case is forbidden by quotient closure.  The exponent records how many
    omitted targets are in the one-uncovered-axis state.
    """
    counts = [Counter() for _ in range(len(case["objects"]) + 1)]
    for subset in family:
        exponent = 0
        for target, axes in case["q_multitops"].items():
            if target in subset:
                continue
            covered = sum(bool(set(axis) & subset) for axis in axes)
            uncovered = len(axes) - covered
            if uncovered == 0:
                raise AssertionError(f"closed set spans omitted target {target}: {subset}")
            if uncovered == 1:
                exponent += 1
            elif uncovered != 2:
                raise AssertionError("fixed certificate only has two-dimensional multitops")
        counts[len(subset)][exponent] += 1
    return counts


def normalized_coefficients(counts: list[Counter[int]]) -> list[sp.Expr]:
    partial_weight = 1 / (K + 1)
    return [
        sp.factor(sum(multiplicity * partial_weight**exponent for exponent, multiplicity in row.items()))
        for row in counts
    ]


def polynomial(coefficients: list[sp.Expr]) -> sp.Expr:
    return sp.factor(sum(value * Z**rank for rank, value in enumerate(coefficients)))


def compute_case(name: str, case: dict) -> dict:
    q_family = closed_sets(case["objects"], case["q_rules"])
    s_family = closed_sets(case["objects"], case["s_rules"])
    q_profile = profile(q_family, len(case["objects"]))
    s_profile = profile(s_family, len(case["objects"]))
    assert q_profile == case["expected_profile"]
    assert s_profile == case["expected_profile"]

    counts = q_exponent_counts(case, q_family)
    plain_counts = [dict(sorted(row.items())) for row in counts]
    assert plain_counts == case["expected_exponents"]

    q_coefficients = normalized_coefficients(counts)
    # Every lollipop and A3 socle is simple.  Thus every nonzero S witness
    # space equals its one-dimensional ambient space, so the normalized S
    # weight of a submodule-closed set is one.
    s_coefficients = [sp.Integer(value) for value in s_profile]
    q_polynomial = polynomial(q_coefficients)
    s_polynomial = polynomial(s_coefficients)
    defect = sp.factor(q_polynomial - s_polynomial)
    assert sp.simplify(defect - case["expected_defect"]) == 0

    return {
        "description": case["description"],
        "objects": case["objects"],
        "number_Q_closed": len(q_family),
        "number_S_closed": len(s_family),
        "common_OP_profile": q_profile,
        "Q_partial_multitop_exponent_counts_by_rank": plain_counts,
        "normalized_Q_coefficients": [str(value) for value in q_coefficients],
        "normalized_S_coefficients": [str(value) for value in s_coefficients],
        "normalized_Q_polynomial": str(q_polynomial),
        "normalized_S_polynomial": str(s_polynomial),
        "Q_minus_S_factored": str(defect),
        "at_K_equals_2_Q_coefficients": [str(sp.factor(value.subs(K, 2))) for value in q_coefficients],
    }


def payload() -> dict:
    return {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": (
            "bash tools/uv-run python "
            "experiments/op-invariance/normalized_fourier_witness_obstruction.py"
        ),
        "conventions": {
            "modules": "right modules",
            "rank_variable": "Z",
            "field_cardinality": "K",
            "Fac": "all Hom-image spans, including quotients of finite direct sums",
            "Sub": "independent joint kernels",
            "scope": "two fixed split string controls; formulas valid over every finite field",
        },
        "normalized_local_weight": "(K^d-1)/(K^n-1) for witness dimension d in ambient dimension n",
        "A2_control": (
            "Every indecomposable has one-dimensional top and socle, so every "
            "nonzero normalized local witness has weight one and the transform "
            "equals the common profile [1,2,2,1]."
        ),
        "cases": {name: compute_case(name, case) for name, case in CASES.items()},
    }


def markdown(data: dict) -> str:
    a3 = data["cases"]["A3_fork"]
    lol = data["cases"]["lollipop_x3"]
    return f"""# Normalized Fourier-witness obstruction

Date: {data['date']}

Command: `{data['command']}`

Conventions: right modules; `K` is the finite-field cardinality and `Z` is
the OP rank variable. Fac uses all Hom-image spans (direct sums included),
and Sub uses independent joint kernels. The normalized local weight of a
`d`-dimensional nonzero witness space inside an `n`-dimensional ambient
top-dual/socle is

```text
(K^d-1)/(K^n-1).
```

This is the probability that a uniformly chosen nonzero ambient Fourier
character/vector lies in the witness kernel. A2 passes trivially because all
local ambient spaces are one-dimensional.

| case | common OP profile | normalized Q polynomial minus normalized S polynomial |
|---|---|---|
| hereditary A3 fork | `{a3['common_OP_profile']}` | `{a3['Q_minus_S_factored']}` |
| x^3 lollipop | `{lol['common_OP_profile']}` | `{lol['Q_minus_S_factored']}` |

The S polynomial equals the ordinary profile in both controls because every
indecomposable socle is simple. The exact normalized Q coefficients are:

- A3: `{a3['normalized_Q_coefficients']}`.
- lollipop: `{lol['normalized_Q_coefficients']}`.

The exponent tables in the JSON count, rank by rank, how many closed sets
have zero, one, or two omitted two-dimensional tops in the partial
one-uncovered-axis state. They are computed directly from the exact Horn
systems and coordinate top-cover data embedded in the script; no census or
floating-point calculation is used. The string graph-map data are
field-independent, so the displayed rational identities hold for every
finite-field cardinality `K`.

Interpretation: uniform nonzero-vector/Fourier averaging is not transported
from trace tops to joint-kernel socles, already on the A3 fork. Exact recovery
of the existential condition requires the alternating Gaussian-subspace
Möbius weights, not a positive normalized witness average.
"""


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out-json", type=Path, default=DEFAULT_JSON)
    parser.add_argument("--out-md", type=Path, default=DEFAULT_MD)
    args = parser.parse_args()
    data = payload()
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_md.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    args.out_md.write_text(markdown(data), encoding="utf-8")
    print(json.dumps(data, indent=2))


if __name__ == "__main__":
    main()
