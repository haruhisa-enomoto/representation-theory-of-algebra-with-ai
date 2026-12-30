"""Check q=-1 reversal on the stored asymmetric translation-quiver corpus.

This is deliberately a verifier for committed profiles, not a second
implementation of the ladder recursion.  The source sweeps already certify
that every listed pair LP/LP_rev is asymmetric; here we test the much weaker
specialization at q=-1 and record its (1+q)-adic order.
"""
from __future__ import annotations

from collections import Counter
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data/op-invariance"
OUTPUT_JSON = DATA / "translation_quiver_minus_one_probe.json"
OUTPUT_MD = ROOT / "results/op-invariance/translation_quiver_minus_one_probe.md"

MISMATCH_SOURCES = (
    "ladder_profile_translation_quivers.json",
    "ladder_profile_translation_quivers_ax_seed101.json",
    "ladder_profile_translation_quivers_ax_seed202.json",
    "ladder_profile_translation_quivers_ax_seed303.json",
    "ladder_profile_translation_quivers_ax_seed404.json",
    "ladder_profile_translation_quivers_ax_seed505.json",
)
BDBC_SOURCE = "bdbc_connected_middleonly_v1.json"


def trim(coefficients: list[int]) -> list[int]:
    result = list(coefficients)
    while len(result) > 1 and result[-1] == 0:
        result.pop()
    return result


def subtract(left: list[int], right: list[int]) -> list[int]:
    length = max(len(left), len(right))
    return trim(
        [
            (left[i] if i < len(left) else 0)
            - (right[i] if i < len(right) else 0)
            for i in range(length)
        ]
    )


def evaluate(coefficients: list[int], value: int) -> int:
    answer = 0
    for coefficient in reversed(coefficients):
        answer = answer * value + coefficient
    return answer


def divide_by_one_plus_q(coefficients: list[int]) -> list[int]:
    """Exact division in ascending coefficient order."""
    coefficients = trim(coefficients)
    if len(coefficients) <= 1 or evaluate(coefficients, -1) != 0:
        raise ValueError("polynomial is not divisible by 1+q")
    quotient: list[int] = []
    for coefficient in coefficients[:-1]:
        quotient.append(coefficient - (quotient[-1] if quotient else 0))
    if quotient[-1] != coefficients[-1]:
        raise AssertionError("synthetic division consistency failure")
    return trim(quotient)


def one_plus_q_order(coefficients: list[int]) -> tuple[int, list[int]]:
    quotient = trim(coefficients)
    order = 0
    while quotient != [0] and evaluate(quotient, -1) == 0:
        quotient = divide_by_one_plus_q(quotient)
        order += 1
    return order, quotient


def inspect_stored_mismatches() -> tuple[list[dict], list[dict]]:
    source_rows = []
    witnesses = []
    for source_name in MISMATCH_SOURCES:
        payload = json.loads((DATA / source_name).read_text())
        mismatches = payload["mismatches"]
        source_rows.append({"source": source_name, "asymmetric_pairs": len(mismatches)})
        for index, mismatch in enumerate(mismatches):
            difference = subtract(mismatch["LP"], mismatch["LP_rev"])
            if difference == [0]:
                raise AssertionError(f"stored mismatch became equal: {source_name}[{index}]")
            order, quotient = one_plus_q_order(difference)
            witnesses.append(
                {
                    "source": source_name,
                    "mismatch_index": index,
                    "trial": mismatch.get("trial"),
                    "n": mismatch["tq"]["n"],
                    "axioms": mismatch.get("axioms", {}),
                    "difference_at_minus_one": evaluate(difference, -1),
                    "one_plus_q_order": order,
                    "difference_coefficients": difference,
                    "quotient_after_removing_one_plus_q": quotient,
                }
            )
    return source_rows, witnesses


def main() -> None:
    source_rows, witnesses = inspect_stored_mismatches()
    failures = [row for row in witnesses if row["difference_at_minus_one"] != 0]
    orders = Counter(row["one_plus_q_order"] for row in witnesses)
    if failures:
        raise AssertionError("a stored asymmetric pair fails at q=-1")
    if not witnesses or min(orders) < 1:
        raise AssertionError("the asymmetric corpus was not checked correctly")

    all_axiom_example = next(
        row
        for row in witnesses
        if row["source"] == "ladder_profile_translation_quivers_ax_seed101.json"
        and row["mismatch_index"] == 10
    )
    if not all_axiom_example["axioms"] or not all(all_axiom_example["axioms"].values()):
        raise AssertionError("the recorded A0--A4 example changed")
    if all_axiom_example["difference_coefficients"] != [0, -1, -5, -10, -10, -5, -1]:
        raise AssertionError("the recorded seed101 example changed")

    bdbc = json.loads((DATA / BDBC_SOURCE).read_text())
    bdbc_difference = subtract(bdbc["LP"], bdbc["LP_rev"])
    if bdbc_difference != trim(bdbc["diff"]):
        raise AssertionError("BDBC stored difference is inconsistent")
    bdbc_order, bdbc_quotient = one_plus_q_order(bdbc_difference)
    if evaluate(bdbc_difference, -1) != 0:
        raise AssertionError("BDBC fails at q=-1")

    payload = {
        "name": "translation_quiver_minus_one_probe",
        "date": "2026-07-15",
        "scope": (
            "Read-only verification of already stored asymmetric synthetic "
            "translation-quiver ladder profiles; no algebra realizability or "
            "general translation-quiver theorem is claimed."
        ),
        "conventions": {
            "polynomial_coefficients": "ascending powers of q",
            "difference": "LP(q)-LP_rev(q)",
            "minus_one_test": "alternating coefficient sum",
        },
        "sources": source_rows,
        "stored_asymmetric_pairs": len(witnesses),
        "minus_one_failures": len(failures),
        "one_plus_q_order_distribution": {
            str(order): count for order, count in sorted(orders.items())
        },
        "minimum_one_plus_q_order": min(orders),
        "maximum_one_plus_q_order": max(orders),
        "a0_a4_seed101_example": all_axiom_example,
        "bdbc_connected_middle_only": {
            "source": BDBC_SOURCE,
            "difference_at_minus_one": evaluate(bdbc_difference, -1),
            "one_plus_q_order": bdbc_order,
            "difference_coefficients": bdbc_difference,
            "quotient_after_removing_one_plus_q": bdbc_quotient,
        },
    }
    OUTPUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")

    lines = [
        "# Stored synthetic translation-quiver minus-one probe",
        "",
        "Date: 2026-07-15",
        "",
        "Command:",
        "",
        "```bash",
        "uv run python experiments/op-invariance/translation_quiver_minus_one_probe.py",
        "```",
        "",
        "Conventions: coefficient lists are in ascending powers of `q`; every",
        "difference is `LP(q)-LP_rev(q)`.  This script reads the committed ladder",
        "profiles and does not reimplement the translation-quiver recursion.",
        "",
        "## Result",
        "",
        f"All {len(witnesses)} stored asymmetric synthetic pairs satisfy",
        "`LP(-1)=LP_rev(-1)`.  Equivalently, every nonzero difference is divisible",
        "by `1+q`; the exact divisibility-order distribution is",
        f"`{dict(sorted(orders.items()))}`.",
        "",
        "The seed-101 all-visible-axiom example at mismatch index 10 has",
        "",
        "```text",
        "LP(q)-LP_rev(q) = -q(1+q)^5.",
        "```",
        "",
        "The connected BDBC middle-only witness has",
        "",
        "```text",
        "LP(q)-LP_rev(q) = q^4(1+q)^6(q^2+q+1).",
        "```",
        "",
        "## Scope",
        "",
        "This is exact evidence only for the stored synthetic corpus.  It is not a",
        "theorem for finite translation quivers and none of these synthetic",
        "witnesses is asserted to be the AR quiver of an algebra.",
    ]
    OUTPUT_MD.write_text("\n".join(lines) + "\n")
    print(json.dumps({key: payload[key] for key in (
        "stored_asymmetric_pairs",
        "minus_one_failures",
        "one_plus_q_order_distribution",
        "minimum_one_plus_q_order",
        "maximum_one_plus_q_order",
    )}, indent=2))


if __name__ == "__main__":
    main()
