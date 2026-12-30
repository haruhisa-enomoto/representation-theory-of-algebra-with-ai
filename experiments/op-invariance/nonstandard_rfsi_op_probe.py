"""Exact OP probe for the smallest nonstandard RFS algebra in characteristic two.

The algebra is Asashiba's/Riedtmann's nonstandard representative Lambda(2):
two vertices on an oriented cycle, a loop rho at vertex 1, and the defining
socle-deformed relations.  The source uses right-to-left path multiplication;
the words below are converted to this repository's left-to-right convention.

This is a single theoretically selected counterexample probe, not a census.
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime
from pathlib import Path

from subcat.nonsb_op_test import op_cfg, profiles


REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_JSON = REPO_ROOT / "data/op-invariance/nonstandard_rfsi_op_probe.json"
DEFAULT_MD = REPO_ROOT / "results/op-invariance/nonstandard_rfsi_op_probe.md"


LAMBDA_2 = {
    "vertices": ["1", "2"],
    "arrows": [
        ("rho", "1", "1"),
        ("sigma1", "1", "2"),
        ("sigma2", "2", "1"),
    ],
    "mono": [
        ["sigma1", "sigma2", "sigma1"],
        ["sigma2", "sigma1", "sigma2"],
    ],
    "bi": [
        (["rho", "rho"], ["sigma1", "sigma2"]),
        (["sigma2", "sigma1"], ["sigma2", "rho", "sigma1"]),
    ],
}

EXPECTED_PROFILE = [
    1, 2, 4, 7, 10, 13, 16, 18, 19, 20, 20,
    18, 16, 14, 12, 8, 6, 4, 3, 2, 1,
]


def polynomial_text(coefficients: list[int]) -> str:
    terms: list[str] = []
    for degree, coefficient in enumerate(coefficients):
        if coefficient == 0:
            continue
        monomial = "1" if degree == 0 else ("q" if degree == 1 else f"q^{degree}")
        if coefficient == 1:
            terms.append(monomial)
        else:
            terms.append(f"{coefficient}*{monomial}")
    return " + ".join(terms)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out-json", type=Path, default=DEFAULT_JSON)
    parser.add_argument("--out-md", type=Path, default=DEFAULT_MD)
    parser.add_argument("--timeout", type=int, default=580)
    args = parser.parse_args()

    q_a, s_a, error_a = profiles(LAMBDA_2, want_sub=True, timeout=args.timeout)
    if error_a is not None or q_a is None or s_a is None:
        raise RuntimeError(f"Lambda(2) computation failed: {error_a}")

    q_op, _unused, error_op = profiles(
        op_cfg(LAMBDA_2), want_sub=True, timeout=args.timeout
    )
    if error_op is not None or q_op is None:
        raise RuntimeError(f"Lambda(2)^op computation failed: {error_op}")

    if q_a != EXPECTED_PROFILE:
        raise AssertionError(f"Q regression mismatch: {q_a}")
    if not (q_a == s_a == q_op):
        raise AssertionError(f"OP mismatch: Q={q_a}, S={s_a}, Qop={q_op}")

    now = datetime.now().astimezone().isoformat(timespec="seconds")
    payload = {
        "date": now,
        "case": "nonstandard_RFSI_Lambda_2",
        "field": "GF(2)",
        "module_convention": "right modules",
        "path_convention": "relation words are listed left-to-right",
        "scope": "one targeted characteristic-two nonstandard RFS algebra",
        "command": "bash tools/uv-run python experiments/op-invariance/nonstandard_rfsi_op_probe.py",
        "presentation": LAMBDA_2,
        "literature_identity": {
            "author": "Hideto Asashiba",
            "title": "The derived equivalence classification of representation-finite selfinjective algebras",
            "representative": "Lambda(2), nonstandard type (D_6,1/3,1) in characteristic 2",
        },
        "n_indec": len(q_a) - 1,
        "profile_Q_A": q_a,
        "profile_S_A": s_a,
        "profile_Q_Aop": q_op,
        "profile_sum": sum(q_a),
        "palindromic": q_a == list(reversed(q_a)),
        "op_ok": q_a == s_a == q_op,
    }

    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_md.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    markdown = f"""# Nonstandard representation-finite selfinjective OP probe

Date: `{now}`

Command: `bash tools/uv-run python experiments/op-invariance/nonstandard_rfsi_op_probe.py`

Conventions: right modules over `GF(2)`; relation words are written in left-to-right path order.  Fac uses all Hom-image spans (quotients of finite direct sums), and Sub uses the independent joint-kernel criterion.

This is one theoretically selected characteristic-two test, not a census.

- Algebra: Asashiba's nonstandard RFS representative `Lambda(2)`, type `(D_6,1/3,1)`.
- Indecomposables: `{len(q_a) - 1}`.
- Quotient-closed, submodule-closed, and opposite quotient profiles: exact match.
- Number of closed subcategories: `{sum(q_a)}` on each side.
- Palindromic: `{payload['palindromic']}`.

Profile:

`{q_a}`

Polynomial:

`{polynomial_text(q_a)}`

Interpretation: OP survives the smallest nonstandard representation-finite selfinjective algebra.  The profile is nonpalindromic, so this is not a consequence of rank reversal.  No claim is made for the full nonstandard family `Lambda(m)`.
"""
    args.out_md.write_text(markdown, encoding="utf-8")
    print(json.dumps({"n_indec": len(q_a) - 1, "sum": sum(q_a), "profile": q_a, "op_ok": True}, indent=2))


if __name__ == "__main__":
    main()
