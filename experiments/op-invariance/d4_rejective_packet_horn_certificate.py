"""Exact finite certificate for the hereditary D4 central rejective packet.

The mathematical input is the Hom/trace derivation in
threads/op-invariance/notes/2026-07-13-1258-codex-d4-central-rejective-packet-calculus.md.
This script only enumerates the resulting twelve-vertex Q/S Horn systems,
checks the eight packet fibers, and verifies the polynomial compensation.

Run from repository root:
  bash tools/uv-run python \
    experiments/op-invariance/d4_rejective_packet_horn_certificate.py
"""

from __future__ import annotations

import itertools
import json
from datetime import datetime
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[2]
OUT_JSON = REPO_ROOT / "data" / "op-invariance" / "d4_rejective_packet_horn_certificate.json"
OUT_MD = REPO_ROOT / "results" / "op-invariance" / "d4_rejective_packet_horn_certificate.md"
CONVENTIONS = (
    "finite-dimensional right modules for kD4 with central source; equivalently "
    "representations with three arrows arm->centre; kept-set grading q^{|C|}; "
    "packet variables M_U (U subset {1,2,3}) and highest root H; residual arm "
    "simples a1,a2,a3"
)
SCOPE = (
    "all 2^12 subsets of the twelve indecomposables, checked against the exact "
    "Q and S Horn bases derived from packet Hom traces and joint kernels"
)

ARMS = frozenset({1, 2, 3})
RESIDUAL = tuple(f"a{i}" for i in sorted(ARMS))
PACKET_M = tuple(f"M{mask}" for mask in range(8))
HIGHEST = "H"
PACKET = PACKET_M + (HIGHEST,)
VERTICES = RESIDUAL + PACKET


def subset(mask: int) -> frozenset[int]:
    return frozenset(i for i in ARMS if mask & (1 << (i - 1)))


def poly_add(left: list[int], right: list[int]) -> list[int]:
    out = [0] * max(len(left), len(right))
    for i, value in enumerate(left):
        out[i] += value
    for i, value in enumerate(right):
        out[i] += value
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def poly_scale(poly: list[int], scalar: int) -> list[int]:
    return [scalar * value for value in poly]


def poly_shift(poly: list[int], degree: int) -> list[int]:
    return [0] * degree + poly


def poly_mul(left: list[int], right: list[int]) -> list[int]:
    out = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[i + j] += a * b
    return out


def q_integer(n: int) -> list[int]:
    return [1] * n


def q_closed(chosen: frozenset[str]) -> bool:
    selected_masks = {mask for mask in range(8) if f"M{mask}" in chosen}

    # Boundary quotient rules.
    for mask in selected_masks:
        if any(f"a{i}" not in chosen for i in subset(mask)):
            return False
    if HIGHEST in chosen and any(a not in chosen for a in RESIDUAL):
        return False

    # Boolean mesh predecessor conjunctions.
    for left in selected_masks:
        for right in selected_masks:
            if (left | right) not in selected_masks:
                return False

    # Rank-two mesh and highest-root exits.
    if all(f"M{1 << (i - 1)}" in chosen for i in ARMS) and HIGHEST not in chosen:
        return False
    if HIGHEST in chosen and any(f"M{mask}" not in chosen for mask in (3, 5, 6)):
        return False
    return True


def s_closed(chosen: frozenset[str]) -> bool:
    selected_masks = {mask for mask in range(8) if f"M{mask}" in chosen}

    # Boolean down-closure.
    for mask in selected_masks:
        submask = mask
        while True:
            if submask not in selected_masks:
                return False
            if submask == 0:
                break
            submask = (submask - 1) & mask

    # Highest-root lower entries and repeated-copy/binary cogeneration clauses.
    if HIGHEST in chosen and any(f"M{mask}" not in chosen for mask in (0, 1, 2, 4)):
        return False
    if "M7" in chosen and HIGHEST not in chosen:
        return False
    selected_pairs = sum(f"M{mask}" in chosen for mask in (3, 5, 6))
    if selected_pairs >= 2 and HIGHEST not in chosen:
        return False
    return True


def enumerate_closed(predicate):
    closed = []
    for bits in itertools.product((0, 1), repeat=len(VERTICES)):
        chosen = frozenset(v for v, bit in zip(VERTICES, bits) if bit)
        if predicate(chosen):
            closed.append(chosen)
    return closed


def profile(closed: list[frozenset[str]]) -> list[int]:
    return [sum(len(chosen) == degree for chosen in closed) for degree in range(13)]


def packet_fibers(closed: list[frozenset[str]]) -> dict[int, list[int]]:
    fibers = {}
    packet_set = frozenset(PACKET)
    for base_bits in range(8):
        base = frozenset(
            f"a{i}" for i in ARMS if base_bits & (1 << (i - 1))
        )
        poly = [0] * 10
        for chosen in closed:
            if chosen - packet_set == base:
                poly[len(chosen & packet_set)] += 1
        fibers[base_bits] = poly
    return fibers


def main() -> None:
    print(f"conventions: {CONVENTIONS}")
    print(f"scope: {SCOPE}")
    q_sets = enumerate_closed(q_closed)
    s_sets = enumerate_closed(s_closed)
    q_profile = profile(q_sets)
    s_profile = profile(s_sets)
    q_fibers = packet_fibers(q_sets)
    s_fibers = packet_fibers(s_sets)

    expected_fibers = {
        0: [1, 1],
        1: [1, 2, 1],
        2: [1, 4, 5, 3, 1],
        3: [1, 8, 19, 27, 28, 23, 16, 9, 4, 1],
    }
    fiber_checks = {
        base_bits: q_fibers[base_bits][: len(expected_fibers[base_bits.bit_count()])]
        == expected_fibers[base_bits.bit_count()]
        and not any(q_fibers[base_bits][len(expected_fibers[base_bits.bit_count()]):])
        for base_bits in range(8)
    }
    s_packet = [1, 1, 3, 3, 4, 4, 3, 3, 1, 1]
    s_fiber_checks = {
        base_bits: s_fibers[base_bits] == s_packet for base_bits in range(8)
    }

    f0, f1, f2, f3 = (expected_fibers[r] for r in range(4))
    c0 = f0
    c1 = poly_add(f1, poly_scale(f0, -1))
    c2 = poly_add(poly_add(f2, poly_scale(f1, -2)), f0)
    c3 = poly_add(
        poly_add(f3, poly_scale(f2, -3)),
        poly_add(poly_scale(f1, 3), poly_scale(f0, -1)),
    )
    newton_coefficients = [c0, c1, c2, c3]

    q_from_fibers = [0]
    for r, fiber in enumerate((f0, f1, f2, f3)):
        multiplicity = (1, 3, 3, 1)[r]
        q_from_fibers = poly_add(
            q_from_fibers, poly_scale(poly_shift(fiber, r), multiplicity)
        )
    s_from_fiber = poly_mul(poly_mul(poly_mul([1], [1, 1]), [1, 1]), [1, 1])
    s_from_fiber = poly_mul(s_from_fiber, s_packet)
    poincare_product = poly_mul(
        poly_mul(q_integer(2), poly_mul(q_integer(4), q_integer(4))),
        q_integer(6),
    )

    payload = {
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M JST"),
        "command": "bash tools/uv-run python experiments/op-invariance/"
        "d4_rejective_packet_horn_certificate.py",
        "conventions": CONVENTIONS,
        "scope": SCOPE,
        "q_closed_count": len(q_sets),
        "s_closed_count": len(s_sets),
        "q_profile": q_profile,
        "s_profile": s_profile,
        "profiles_equal": q_profile == s_profile,
        "expected_q_packet_fibers_by_base_size": expected_fibers,
        "q_packet_fibers_by_base_bits": q_fibers,
        "all_q_fiber_checks_pass": all(fiber_checks.values()),
        "s_packet_fiber": s_packet,
        "all_s_fibers_equal": all(s_fiber_checks.values()),
        "newton_membership_coefficients": newton_coefficients,
        "q_aggregate_from_fibers": q_from_fibers,
        "s_aggregate_from_fiber": s_from_fiber,
        "poincare_product_2_4_4_6": poincare_product,
        "all_polynomial_checks_pass": (
            q_profile
            == s_profile
            == q_from_fibers
            == s_from_fiber
            == poincare_product
        ),
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")
    OUT_MD.write_text(
        "\n".join(
            [
                "# D4 central rejective-packet Horn certificate",
                "",
                f"Date: {payload['created_at']}",
                "",
                "Script: `experiments/op-invariance/d4_rejective_packet_horn_certificate.py`.",
                "",
                f"Scope: {payload['scope']}.",
                "",
                f"Conventions: {payload['conventions']}.",
                "",
                f"Q-closed sets: **{payload['q_closed_count']}**.",
                f"S-closed sets: **{payload['s_closed_count']}**.",
                f"All eight Q packet-fiber checks pass: **{payload['all_q_fiber_checks_pass']}**.",
                f"All eight S packet fibers equal the predicted local factor: **{payload['all_s_fibers_equal']}**.",
                f"Full Q/S profiles agree: **{payload['profiles_equal']}**.",
                f"All packet-assembly and `[2][4]^2[6]` checks pass: **{payload['all_polynomial_checks_pass']}**.",
                "",
                "Full common profile:",
                "",
                f"`{payload['q_profile']}`.",
                "",
                "This is an exact enumeration of the proved Horn systems,",
                "not a computational proof of the Hom/trace classification",
                "from which those systems were derived.",
                "",
            ]
        )
    )
    print(f"Q count={len(q_sets)} S count={len(s_sets)}")
    print(f"profile={q_profile}")
    print(f"Q fibers pass={payload['all_q_fiber_checks_pass']}")
    print(f"S fibers pass={payload['all_s_fibers_equal']}")
    print(f"polynomial checks pass={payload['all_polynomial_checks_pass']}")
    print(f"wrote {OUT_JSON}")
    print(f"wrote {OUT_MD}")


if __name__ == "__main__":
    main()
