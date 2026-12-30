"""Exact Horn bookkeeping for the smallest APR boundary/mixed compensation.

This is a fixed six-variable calculation.  The module labels and minimal
Fac/Sub implications are proved by hand in
2026-07-11-1829-apr-reflection-mixed-sector-obstruction.md.  We refine rank
by common-sector size x and exceptional-sector size t, delete the unique
mixed target object, and test one formal mixed-incidence perturbation.

The perturbation is deliberately only a pair of finite convex geometries; it
is not asserted to be a module category or an OP counterexample.
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime
from itertools import combinations
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_JSON = REPO_ROOT / "data/op-invariance/apr_defect_rad2_symbolic.json"
DEFAULT_MD = REPO_ROOT / "results/op-invariance/apr_defect_rad2_symbolic.md"


Rule = tuple[str, str]
Density = dict[tuple[int, int], int]


def subsets(labels: tuple[str, ...]):
    for size in range(len(labels) + 1):
        for chosen in combinations(labels, size):
            yield frozenset(chosen)


def is_closed(state: frozenset[str], rules: tuple[Rule, ...]) -> bool:
    return all(premise not in state or target in state for premise, target in rules)


def family(labels: tuple[str, ...], rules: tuple[Rule, ...]):
    return {state for state in subsets(labels) if is_closed(state, rules)}


def profile(states, degree: int) -> list[int]:
    answer = [0] * (degree + 1)
    for state in states:
        answer[len(state)] += 1
    return answer


def density(
    q_states,
    s_states,
    common: frozenset[str],
    exceptional: frozenset[str],
) -> Density:
    answer: Density = {}
    for sign, states in ((1, q_states), (-1, s_states)):
        for state in states:
            key = (len(state & common), len(state & exceptional))
            answer[key] = answer.get(key, 0) + sign
    return {key: value for key, value in sorted(answer.items()) if value}


def subtract(left: Density, right: Density) -> Density:
    keys = set(left) | set(right)
    return {
        key: left.get(key, 0) - right.get(key, 0)
        for key in sorted(keys)
        if left.get(key, 0) != right.get(key, 0)
    }


def diagonal(table: Density) -> list[int]:
    degree = max((r + e for r, e in table), default=0)
    answer = [0] * (degree + 1)
    for (common_rank, exceptional_rank), coefficient in table.items():
        answer[common_rank + exceptional_rank] += coefficient
    while answer and answer[-1] == 0:
        answer.pop()
    return answer or [0]


def encode_density(table: Density) -> dict[str, int]:
    return {f"x^{r}t^{e}": coefficient for (r, e), coefficient in table.items()}


def polynomial(coefficients: list[int]) -> str:
    terms: list[str] = []
    for degree, coefficient in enumerate(coefficients):
        if coefficient == 0:
            continue
        sign = "-" if coefficient < 0 else "+"
        magnitude = abs(coefficient)
        if degree == 0:
            body = str(magnitude)
        elif degree == 1:
            body = ("" if magnitude == 1 else str(magnitude)) + "q"
        else:
            body = ("" if magnitude == 1 else str(magnitude)) + f"q^{degree}"
        terms.append((sign, body))
    if not terms:
        return "0"
    first_sign, first_body = terms[0]
    text = ("-" if first_sign == "-" else "") + first_body
    for sign, body in terms[1:]:
        text += f" {sign} {body}"
    return text


def build_payload() -> dict:
    common = frozenset(("p", "b", "c", "d"))

    labels_a = ("p", "b", "c", "d", "s")
    q_a_rules = (("p", "c"), ("b", "d"))
    s_a_rules = (("p", "d"), ("b", "s"))
    q_a, s_a = family(labels_a, q_a_rules), family(labels_a, s_a_rules)
    d_a = density(q_a, s_a, common, frozenset(("s",)))

    labels_b = ("p", "b", "c", "d", "e", "m")
    q_b_rules = (("p", "m"), ("m", "c"), ("d", "e"))
    s_b_rules = (("p", "d"), ("d", "b"), ("m", "e"))
    q_b, s_b = family(labels_b, q_b_rules), family(labels_b, s_b_rules)
    d_b = density(q_b, s_b, common, frozenset(("e", "m")))

    # Intrinsic deletion of m.  In this unary model its visible consequences
    # are p=>c and d=>e on Fac, and p=>d=>b on Sub.
    labels_boundary = ("p", "b", "c", "d", "e")
    q_boundary_rules = (("p", "c"), ("d", "e"))
    s_boundary_rules = (("p", "d"), ("d", "b"))
    q_boundary = family(labels_boundary, q_boundary_rules)
    s_boundary = family(labels_boundary, s_boundary_rules)
    d_boundary = density(
        q_boundary, s_boundary, common, frozenset(("e",))
    )

    # Formal perturbation: retain the visible deletion and the torsion-pair
    # rules m=>c, m=>e, but remove the ambient mixed quotient p=>m.
    q_perturbed_rules = (("p", "c"), ("m", "c"), ("d", "e"))
    q_perturbed = family(labels_b, q_perturbed_rules)
    d_perturbed = density(
        q_perturbed, s_b, common, frozenset(("e", "m"))
    )

    boundary_anomaly = subtract(d_boundary, d_a)
    mixed_lift_anomaly = subtract(d_b, d_boundary)
    total_anomaly = subtract(d_b, d_a)

    assert profile(q_a, 5) == [1, 3, 5, 5, 3, 1]
    assert profile(s_a, 5) == [1, 3, 5, 5, 3, 1]
    assert profile(q_b, 6) == [1, 3, 5, 6, 5, 3, 1]
    assert profile(s_b, 6) == [1, 3, 5, 6, 5, 3, 1]
    assert diagonal(d_a) == [0]
    assert diagonal(d_b) == [0]
    assert diagonal(boundary_anomaly) == [0, 0, 1, 1]
    assert diagonal(mixed_lift_anomaly) == [0, 0, -1, -1]
    assert diagonal(total_anomaly) == [0]
    assert diagonal(d_perturbed) == [0, 0, 1, 2, 2, 1]

    return {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": (
            "bash tools/uv-run python "
            "experiments/op-invariance/apr_defect_rad2_symbolic.py"
        ),
        "scope": (
            "the hand-certified radical-square-zero A3 APR step and one "
            "formal six-element Horn perturbation"
        ),
        "common_sector": sorted(common),
        "source_A": {
            "exceptional": ["s"],
            "Fac_rules": [list(rule) for rule in q_a_rules],
            "Sub_rules": [list(rule) for rule in s_a_rules],
            "profile_Q": profile(q_a, 5),
            "profile_S": profile(s_a, 5),
            "signed_bivariate_density": encode_density(d_a),
            "factored_density": "x(x-t)(x^2+x+1)",
        },
        "APR_target_B": {
            "exceptional": ["e", "m"],
            "Fac_rules": [list(rule) for rule in q_b_rules],
            "Sub_rules": [list(rule) for rule in s_b_rules],
            "profile_Q": profile(q_b, 6),
            "profile_S": profile(s_b, 6),
            "signed_bivariate_density": encode_density(d_b),
            "factored_density": "(t-x)(x+1)^2(tx-t+x)",
        },
        "mixed_deleted_boundary_skeleton": {
            "exceptional": ["e"],
            "Fac_rules": [list(rule) for rule in q_boundary_rules],
            "Sub_rules": [list(rule) for rule in s_boundary_rules],
            "signed_bivariate_density": encode_density(d_boundary),
        },
        "anomalies": {
            "boundary_internal_bivariate": encode_density(boundary_anomaly),
            "boundary_internal_diagonal": diagonal(boundary_anomaly),
            "mixed_lift_bivariate": encode_density(mixed_lift_anomaly),
            "mixed_lift_diagonal": diagonal(mixed_lift_anomaly),
            "total_bivariate": encode_density(total_anomaly),
            "total_factored": (
                "(t-x)(tx^3+tx^2-tx-t+2x^3+3x^2+2x)"
            ),
            "total_diagonal": diagonal(total_anomaly),
        },
        "formal_perturbation": {
            "warning": (
                "finite convex-geometry/Horn witness only; not asserted to "
                "come from a module category"
            ),
            "Fac_rules": [list(rule) for rule in q_perturbed_rules],
            "Sub_rules": [list(rule) for rule in s_b_rules],
            "profile_Q": profile(q_perturbed, 6),
            "profile_S": profile(s_b, 6),
            "diagonal_defect": diagonal(d_perturbed),
            "factored_diagonal_defect": "q^2(1+q)(1+q+q^2)",
        },
    }


def write_markdown(payload: dict, path: Path) -> None:
    a = payload["source_A"]
    b = payload["APR_target_B"]
    anomalies = payload["anomalies"]
    perturbation = payload["formal_perturbation"]
    text = f"""# APR defect: boundary/mixed compensation at radical-square-zero A3

Date: {payload['date']}

Command: `{payload['command']}`

Scope: {payload['scope']}.  The common sector is `{payload['common_sector']}`;
`s` is the deleted simple projective, `e` the new APR simple, and `m` the
unique mixed indecomposable.  Rules are unary Horn implications
`premise => target`.

The source has

```text
Fac: p=>c, b=>d;       Sub: p=>d, b=>s.
```

The APR target has

```text
Fac: p=>m=>c, d=>e;    Sub: p=>d=>b, m=>e.
```

The exact profiles are

```text
R_Q(A)=R_S(A)={a['profile_Q']}
R_Q(B)=R_S(B)={b['profile_Q']}.
```

Refine rank by `x` on the four common objects and by `t` on the exceptional
objects.  The signed densities are

```text
D_A(x,t) = {a['factored_density']},
D_B(x,t) = {b['factored_density']}.
```

They are not equal pointwise, although both vanish on the diagonal `t=x`.
Deleting `m` intrinsically from the two target closure systems leaves the
visible boundary skeleton

```text
Fac: p=>c, d=>e;        Sub: p=>d=>b.
```

On diagonal specialization its boundary/internal anomaly relative to `A` is

```text
{polynomial(anomalies['boundary_internal_diagonal'])},
```

while lifting through the mixed coordinate contributes exactly

```text
{polynomial(anomalies['mixed_lift_diagonal'])}.
```

They cancel.  The full bivariate anomaly is nonzero and factors as

```text
{anomalies['total_factored']}.
```

Finally, retain the visible skeleton and the torsion-pair rules `m=>c` and
`m=>e`, but delete only the ambient mixed quotient `p=>m`.  This formal pair
of poset-closure convex geometries has

```text
R_Q={perturbation['profile_Q']},
R_S={perturbation['profile_S']},
R_Q-R_S={perturbation['factored_diagonal_defect']}.
```

This last object is deliberately not claimed to be a module category.  It is
a logic-independence witness: the source defect, visible APR boundary
skeleton, and abstract mixed torsion sequence do not determine the target
defect; the actual ambient rule into the mixed object is load-bearing.
"""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out-json", type=Path, default=DEFAULT_JSON)
    parser.add_argument("--out-md", type=Path, default=DEFAULT_MD)
    args = parser.parse_args()
    payload = build_payload()
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    write_markdown(payload, args.out_md)
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
