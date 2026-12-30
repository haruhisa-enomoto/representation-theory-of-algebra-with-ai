"""Exact OP check for the Ivanov--Volkov nonstandard RFS C2 contact.

This is the smallest (n=2) member of the characteristic-two presentation in
Ivanov--Volkov, J. Algebra 413 (2014), Section 3.3, derived equivalent to the
nonstandard RFS type.  It is one selected test supporting the
disconnected-outer Galois route, not a census.
"""
from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path

from subcat.nonsb_op_test import op_cfg, profiles


REPO_ROOT = Path(__file__).resolve().parents[2]
OUT_JSON = REPO_ROOT / "data/op-invariance/nonstandard_iv_c2_twist_probe.json"
OUT_MD = REPO_ROOT / "results/op-invariance/nonstandard_iv_c2_twist_probe.md"

# The paper composes paths right-to-left.  With a=alpha_0, b=alpha_1,
# x=beta, its n=2 relations become ba=0, bxa=0, and x^2=ab in this
# repository's left-to-right convention.
ALGEBRA = {
    "vertices": ["0", "1"],
    "arrows": [
        ("x", "0", "0"),
        ("a", "0", "1"),
        ("b", "1", "0"),
    ],
    "mono": [["b", "a"], ["b", "x", "a"]],
    "bi": [(["x", "x"], ["a", "b"])],
}

EXPECTED = [
    1, 2, 4, 7, 10, 12, 15, 16, 17, 17,
    17, 15, 13, 11, 9, 6, 4, 3, 2, 1,
]


def main() -> None:
    q_profile, s_profile, error = profiles(ALGEBRA, want_sub=True, timeout=580)
    if error is not None or q_profile is None or s_profile is None:
        raise RuntimeError(f"Ivanov--Volkov n=2 computation failed: {error}")

    q_opposite, _unused, error = profiles(
        op_cfg(ALGEBRA), want_sub=True, timeout=580
    )
    if error is not None or q_opposite is None:
        raise RuntimeError(f"opposite computation failed: {error}")

    if q_profile != EXPECTED:
        raise AssertionError(f"Q-profile regression mismatch: {q_profile}")
    if not (q_profile == s_profile == q_opposite):
        raise AssertionError(
            f"OP mismatch: Q={q_profile}, S={s_profile}, Qop={q_opposite}"
        )

    now = datetime.now().astimezone().isoformat(timespec="seconds")
    command = (
        "bash tools/uv-run python "
        "experiments/op-invariance/nonstandard_iv_c2_twist_probe.py"
    )
    payload = {
        "date": now,
        "case": "Ivanov_Volkov_nonstandard_RFS_n2_C2_contact",
        "field": "GF(2)",
        "module_convention": "right modules",
        "path_convention": "relation words are listed left-to-right",
        "scope": "one selected characteristic-two representative derived equivalent to the nonstandard RFS type",
        "command": command,
        "presentation": ALGEBRA,
        "literature_identity": {
            "authors": "S. O. Ivanov and Y. V. Volkov",
            "title": "Stable Calabi--Yau dimension of self-injective algebras of finite type",
            "journal": "Journal of Algebra 413 (2014), 72--99",
            "local_source": "references/items/arxiv/1212.2619/source/ivanov-volkov.tex:828",
        },
        "galois_contact": {
            "automorphism": "x -> x+x^2+x^3, a -> a, b -> b",
            "order": 2,
            "component_fact": "lies in the connected subgroup phi_(u,v): x -> x+u*x^2+v*x^3",
            "descent_fact": "over GF(q^2)/GF(q), choose w^q+w=1; phi_(w,w) conjugates sigma*F to F",
        },
        "n_indec": len(q_profile) - 1,
        "profile_Q": q_profile,
        "profile_S": s_profile,
        "profile_Q_opposite": q_opposite,
        "closed_set_total": sum(q_profile),
        "palindromic": q_profile == list(reversed(q_profile)),
        "op_ok": True,
    }

    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    OUT_MD.write_text(
        f"""# Ivanov--Volkov nonstandard RFS C2 contact

Date: `{now}`

Command: `{command}`

Conventions: right modules over `GF(2)`; relation words use left-to-right
path order.  Fac uses spans of all Hom images from arbitrary selected direct
sums, and Sub uses the independent joint-kernel criterion.

This is the smallest (`n=2`) Ivanov--Volkov characteristic-two representative
derived equivalent to the nonstandard RFS type.  It is not Asashiba's
different `Lambda(2)` presentation and not a census.

- Indecomposables: `{len(q_profile) - 1}`.
- Closed subcategories: `{sum(q_profile)}` on each side.
- Exact equality: `R_Q(A;q)=R_S(A;q)=R_Q(A^op;q)`.
- Palindromic: `{payload['palindromic']}`.
- Common profile: `{q_profile}`.

The order-two outer map `x -> x+x^2+x^3` lies in the connected subgroup
`x -> x+u*x^2+v*x^3`.  The accompanying proof note shows that its quadratic
semilinear twist is an explicit Lang/Artin--Schreier coboundary, so the fixed
algebra is this split `GF(2)` algebra.  The computation therefore certifies OP
for the one descended first contact; it does not assert OP for all nonstandard
representatives.
""",
        encoding="utf-8",
    )

    print(
        json.dumps(
            {
                "n_indec": len(q_profile) - 1,
                "closed_set_total": sum(q_profile),
                "profile": q_profile,
                "op_ok": True,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
