"""Exact ORT certificate for the one-step two-walk bilinear identity.

For an oriented type-A overlap on e vertices, compare the two hereditary
one-vertex extensions whose boundary arrows point in opposite directions.
The Oppermann--Reiten--Thomas c-sorting dictionary enumerates each line's
quotient-closed subcategories by S_{e+2}.  We restrict every category to the
overlap and contract the two normalized graded fiber vectors.  The claimed
answer is [e+2]!_q^2/[e+1]!_q.

This is an exact integer calculation; it does not enumerate field-valued maps.
The fixed scope is every orientation on e <= 5 overlap vertices.  Detailed
rank-sliced certificates are retained for the first genuinely mixed cases
e=3, RL and LR.

Run from repository root:
  bash tools/uv-run python \
    experiments/op-invariance/mixed_overlap_ort_bilinear_certificate.py
"""

from __future__ import annotations

import itertools
import json
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "lib" / "python"))

from subcat.ort_linear_a import (  # noqa: E402
    length,
    ort_slots,
    sink_first_order,
    sorting_positions,
)

OUT_JSON = REPO_ROOT / "data" / "op-invariance" / "mixed_overlap_ort_bilinear_certificate.json"
OUT_MD = REPO_ROOT / "results" / "op-invariance" / "mixed_overlap_ort_bilinear_certificate.md"


def poly_add_at(poly: list[int], degree: int, coefficient: int = 1) -> None:
    if degree >= len(poly):
        poly.extend([0] * (degree + 1 - len(poly)))
    poly[degree] += coefficient


def poly_mul(left: list[int], right: list[int]) -> list[int]:
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return result


def q_factorial(n: int) -> list[int]:
    result = [1]
    for factor in range(1, n + 1):
        result = poly_mul(result, [1] * factor)
    return result


def exact_poly_quotient(dividend: list[int], divisor: list[int]) -> list[int]:
    quotient = [0] * (len(dividend) - len(divisor) + 1)
    remainder = dividend[:]
    for degree in range(len(quotient) - 1, -1, -1):
        coefficient = remainder[degree + len(divisor) - 1] // divisor[-1]
        quotient[degree] = coefficient
        for j, value in enumerate(divisor):
            remainder[degree + j] -= coefficient * value
    if any(remainder):
        raise RuntimeError("non-exact polynomial quotient")
    return quotient


def normalized_fibers(overlap_orientation: str, boundary_orientation: str):
    """Return E -> sum_C q^(|C|-|E|) for one hereditary extension.

    Vertices are boundary,z1,...,ze.  R on the boundary edge is the entering
    extension boundary -> z1; L is the leaving extension z1 -> boundary.
    ORT's selected c-sorting slots are the missing indecomposables.
    """
    orientation = boundary_orientation + overlap_orientation
    vertex_count = len(orientation) + 1
    c_order = sink_first_order(vertex_count, orientation)
    slots = ort_slots(vertex_count, c_order)
    all_roots = set(slots.values())
    indecomposable_count = vertex_count * (vertex_count + 1) // 2
    fibers: dict[frozenset[tuple[int, int]], list[int]] = defaultdict(list)

    for permutation in itertools.permutations(range(1, vertex_count + 2)):
        missing_positions = sorting_positions(permutation, c_order)
        kept_roots = all_roots - {slots[position] for position in missing_positions}
        # Shift the terminal overlap [2,e+1] to its own interval labels [1,e].
        state = frozenset(
            (left - 1, right - 1)
            for left, right in kept_roots
            if left >= 2
        )
        normalized_degree = indecomposable_count - length(permutation) - len(state)
        poly_add_at(fibers[state], normalized_degree)

    return dict(fibers)


def contraction(overlap_orientation: str):
    direct = normalized_fibers(overlap_orientation, "R")
    inverse = normalized_fibers(overlap_orientation, "L")
    if set(direct) != set(inverse):
        raise RuntimeError("the two line restrictions have different overlap states")

    result: list[int] = []
    rank_slices: dict[int, list[int]] = defaultdict(list)
    for state in direct:
        product = poly_mul(direct[state], inverse[state])
        for degree, coefficient in enumerate(product):
            poly_add_at(result, degree + len(state), coefficient)
            poly_add_at(rank_slices[len(state)], degree, coefficient)
    return result, dict(sorted(rank_slices.items())), direct, inverse


def target_polynomial(overlap_vertices: int) -> list[int]:
    numerator = poly_mul(
        q_factorial(overlap_vertices + 2),
        q_factorial(overlap_vertices + 2),
    )
    return exact_poly_quotient(numerator, q_factorial(overlap_vertices + 1))


def main() -> None:
    rows = []
    detailed = {}
    for overlap_vertices in range(1, 6):
        for letters in itertools.product("RL", repeat=overlap_vertices - 1):
            overlap = "".join(letters)
            actual, rank_slices, direct, inverse = contraction(overlap)
            target = target_polynomial(overlap_vertices)
            row = {
                "overlap_vertices": overlap_vertices,
                "overlap_orientation": overlap,
                "overlap_states": len(direct),
                "direct_line_categories": sum(sum(poly) for poly in direct.values()),
                "inverse_line_categories": sum(sum(poly) for poly in inverse.values()),
                "identity": actual == target,
                "profile": actual,
            }
            rows.append(row)
            if overlap_vertices == 3 and overlap in {"RL", "LR"}:
                detailed[overlap] = {
                    "rank_slices_before_overlap_shift": {
                        str(rank): poly for rank, poly in rank_slices.items()
                    },
                    "contracted_profile": actual,
                }
            print(
                f"e={overlap_vertices} overlap={overlap or '(point)'} "
                f"states={len(direct)} identity={actual == target}"
            )

    payload = {
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M JST"),
        "command": "bash tools/uv-run python experiments/op-invariance/"
        "mixed_overlap_ort_bilinear_certificate.py",
        "conventions": (
            "right modules; ORT complement convention |C_w|=D-length(w); "
            "R boundary is boundary->z1, L boundary is z1->boundary; "
            "fiber exponent normalized by subtracting the overlap-state size"
        ),
        "scope": "all 31 oriented type-A overlaps on 1<=e<=5 vertices",
        "all_pass": all(row["identity"] for row in rows),
        "rows": rows,
        "first_mixed_certificates": detailed,
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")

    mixed_profile = detailed["RL"]["contracted_profile"]
    md = [
        "# Mixed-overlap ORT bilinear certificate",
        "",
        f"Date: {payload['created_at']}",
        "",
        "Script: `experiments/op-invariance/mixed_overlap_ort_bilinear_certificate.py`.",
        "",
        f"Scope: {payload['scope']}. Conventions: {payload['conventions']}.",
        "",
        f"All exact identities pass: **{payload['all_pass']}**.",
        "",
        "For each overlap orientation `omega`, the checked identity is",
        "",
        "```text",
        "sum_E q^|E| G_R(E;q)G_L(E;q) = [e+2]!_q^2/[e+1]!_q,",
        "```",
        "",
        "where the two fibers are enumerated by the exact ORT c-sorting",
        "dictionary for the hereditary lines with orientations `R+omega` and",
        "`L+omega`. The first genuinely mixed overlaps `RL` and `LR` (e=3)",
        "both have contracted profile",
        "",
        f"`{mixed_profile}`.",
        "",
        "The JSON retains every profile and rank-sliced contractions for RL/LR.",
        "This is a bounded exact Weyl-group certificate, not a proof for",
        "arbitrary overlap length.",
        "",
    ]
    OUT_MD.write_text("\n".join(md))
    print(f"wrote {OUT_JSON}")
    print(f"wrote {OUT_MD}")


if __name__ == "__main__":
    main()
