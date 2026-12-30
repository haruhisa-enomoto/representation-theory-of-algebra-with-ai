#!/usr/bin/env python3
"""Exact closure-lattice audit of the general image-middle theorem.

For an additive support Z in mod A,

    Z is image-closed  <=>  Gen(Z) intersect Cogen(Z) = Z.

The stored QPA censuses contain the complete L_Q and L_S closure systems
and the complete pretorsion relation.  This probe compares all image-closed
supports with all realized overlaps and checks the intrinsic maximal safe
halves in every fixed-Z fiber.

No new module enumeration is performed; the nonhereditary cases are reused
only as existing regression controls, in accordance with the thread ledger.
"""

from __future__ import annotations

import json
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from typing import Any

from subcat.qpa_pipeline_lib import REPO_ROOT


INPUTS = (
    REPO_ROOT / "data/pretorsion_residual_qpa.json",
    REPO_ROOT / "data/pretorsion_residual_qpa_a5_linear.json",
    REPO_ROOT / "data/pretorsion-partner/pretorsion_census_dynkin_d.json",
)
OUTPUT = (
    REPO_ROOT / "data/pretorsion-partner/pretorsion_image_middle_general_probe.json"
)
MARKDOWN = (
    REPO_ROOT / "results/pretorsion-partner/pretorsion_image_middle_general_probe.md"
)


def closure(mask: int, closed_sets: list[int], full: int) -> int:
    result = full
    found = False
    for closed in closed_sets:
        if mask & ~closed == 0:
            result &= closed
            found = True
    if not found:
        raise RuntimeError("closure system does not contain the full set")
    return result


def greatest(masks: list[int]) -> list[int]:
    return [
        candidate
        for candidate in masks
        if all(other & ~candidate == 0 for other in masks)
    ]


def analyze(case: dict[str, Any]) -> dict[str, Any]:
    n = case["module_count"]
    full = (1 << n) - 1
    qclosed = sorted(int(mask) for mask in case["partner_relation"]["phi_masks"])
    sclosed = sorted(int(mask) for mask in case["partner_relation"]["psi_masks"])
    pairs = [
        (int(row["T_mask"]), int(row["F_mask"]))
        for row in case["pretorsion_pairs"]
    ]
    if len(qclosed) != case["qclosed_count"]:
        raise RuntimeError(f"incomplete L_Q system for {case['case']}")
    if len(sclosed) != case["sclosed_count"]:
        raise RuntimeError(f"incomplete L_S system for {case['case']}")

    qclosed_set = set(qclosed)
    sclosed_set = set(sclosed)
    qclosure: dict[int, int] = {}
    sclosure: dict[int, int] = {}
    image_closed = set()
    for z_mask in range(1 << n):
        qcl = closure(z_mask, qclosed, full)
        scl = closure(z_mask, sclosed, full)
        if qcl not in qclosed_set or scl not in sclosed_set:
            raise RuntimeError(f"closure-system integrity failure for {case['case']}")
        qclosure[z_mask] = qcl
        sclosure[z_mask] = scl
        if qcl & scl == z_mask:
            image_closed.add(z_mask)

    realized = {t_mask & f_mask for t_mask, f_mask in pairs}
    pairs_by_z: dict[int, list[tuple[int, int]]] = defaultdict(list)
    pair_keys = set()
    for t_mask, f_mask in pairs:
        z_mask = t_mask & f_mask
        pairs_by_z[z_mask].append((t_mask, f_mask))
        pair_keys.add((t_mask, f_mask))

    endpoint_failures = []
    for z_mask in sorted(image_closed):
        cogen_z = sclosure[z_mask]
        safe_t = [
            t_mask
            for t_mask in qclosed
            if z_mask & ~t_mask == 0 and t_mask & cogen_z == z_mask
        ]
        top_t = greatest(safe_t)

        gen_z = qclosure[z_mask]
        safe_f = [
            f_mask
            for f_mask in sclosed
            if z_mask & ~f_mask == 0 and f_mask & gen_z == z_mask
        ]
        top_f = greatest(safe_f)

        fiber = pairs_by_z.get(z_mask, [])
        fiber_max_t = greatest([t_mask for t_mask, _ in fiber])
        fiber_max_f = greatest([f_mask for _, f_mask in fiber])
        t_pair_exists = len(top_t) == 1 and any(
            t_mask == top_t[0] for t_mask, _ in fiber
        )
        f_pair_exists = len(top_f) == 1 and any(
            f_mask == top_f[0] for _, f_mask in fiber
        )
        if (
            len(top_t) != 1
            or len(top_f) != 1
            or fiber_max_t != top_t
            or fiber_max_f != top_f
            or not t_pair_exists
            or not f_pair_exists
        ):
            endpoint_failures.append(
                {
                    "Z_mask": z_mask,
                    "safe_T_greatest": top_t,
                    "safe_F_greatest": top_f,
                    "fiber_max_T": fiber_max_t,
                    "fiber_max_F": fiber_max_f,
                    "T_endpoint_pair_exists": t_pair_exists,
                    "F_endpoint_pair_exists": f_pair_exists,
                }
            )

    missing = sorted(image_closed - realized)
    extra = sorted(realized - image_closed)
    return {
        "case": case["case"],
        "field": case.get("field", "GF(2)"),
        "module_count": n,
        "qclosed_count": len(qclosed),
        "sclosed_count": len(sclosed),
        "pretorsion_count": len(pairs),
        "image_closed_count": len(image_closed),
        "realized_middle_count": len(realized),
        "image_closed_not_realized": missing,
        "realized_not_image_closed": extra,
        "endpoint_failures": endpoint_failures,
        "exact_middle_equality": not missing and not extra,
        "all_endpoint_checks_pass": not endpoint_failures,
    }


def load_cases() -> list[dict[str, Any]]:
    cases = []
    for path in INPUTS:
        payload = json.loads(path.read_text(encoding="utf-8"))
        cases.extend(payload["cases"])
    names = [case["case"] for case in cases]
    if len(names) != len(set(names)):
        raise RuntimeError("duplicate case names across inputs")
    return cases


def render(payload: dict[str, Any]) -> str:
    lines = [
        "# General image-closed middle audit from stored closure lattices",
        "",
        f"Generated: {payload['generated_at']}",
        "",
        "Exact command:",
        "`bash tools/uv-run python experiments/pretorsion-partner/pretorsion_image_middle_general_probe.py`",
        "",
        "No new module enumeration is performed. `Gen(Z)` and `Cogen(Z)`",
        "are computed as closed-set intersections in the complete stored QPA",
        "lattices. Thus arbitrary direct sums and arbitrary morphisms are",
        "included, not merely indecomposable or basis maps.",
        "",
        "| case | indecs | image-closed Z | realized Z | equality | endpoints |",
        "|---|---:|---:|---:|---|---|",
    ]
    for case in payload["cases"]:
        lines.append(
            f"| {case['case']} | {case['module_count']} | "
            f"{case['image_closed_count']} | {case['realized_middle_count']} | "
            f"{'pass' if case['exact_middle_equality'] else 'FAIL'} | "
            f"{'pass' if case['all_endpoint_checks_pass'] else 'FAIL'} |"
        )
    return "\n".join(lines) + "\n"


def main() -> None:
    cases = [analyze(case) for case in load_cases()]
    if not all(case["exact_middle_equality"] for case in cases):
        raise RuntimeError("an image-middle equality check failed")
    if not all(case["all_endpoint_checks_pass"] for case in cases):
        raise RuntimeError("an endpoint check failed")
    payload = {
        "schema": "pretorsion_image_middle_general_probe_v1",
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "criterion": "Z image-closed iff Gen(Z) intersect Cogen(Z) equals Z",
        "endpoint_criterion": {
            "T_plus": "greatest T in L_Q containing Z with T intersect Cogen(Z) = Z",
            "F_plus": "greatest F in L_S containing Z with F intersect Gen(Z) = Z",
        },
        "inputs": [str(path.relative_to(REPO_ROOT)) for path in INPUTS],
        "command": "bash tools/uv-run python experiments/pretorsion-partner/pretorsion_image_middle_general_probe.py",
        "cases": cases,
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    MARKDOWN.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    summary = render(payload)
    MARKDOWN.write_text(summary, encoding="utf-8")
    print(summary, end="")


if __name__ == "__main__":
    main()
