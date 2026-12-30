#!/usr/bin/env python3
"""Sperner and bottom-heavy probe for the image-closed lattices L_I.

Reads the closed-set masks computed by the census
(data/image-closed/li_small_census.json, schema v4) and checks, per case:

  * BH-I: bottom-heaviness of the rank profile, a_k >= a_{n-k} for all
    k <= n/2 (the L_I analogue of the bh-campaign bottom-heavy law for L_Q;
    note the opposite-symmetry analogue of OP is automatic for L_I, thread
    ledger row 6, so BH/unimodality/Sperner carry the content).
  * S-I: the Sperner property, width(L_I) = max rank size, for cases with
    |L_I| <= CAP. Width is computed exactly by Dilworth's theorem: minimum
    chain cover = |L| - (maximum matching in the strict-comparability
    bipartite graph), via Kuhn's augmenting-path algorithm on the transitive
    (subset) relation of the closed masks.

Conventions: as in the census; ranks = cardinalities of closed sets
(grading of the convex geometry, ledger row 1).

Usage:  bash tools/uv-run python experiments/image-closed/li_sperner_bh_probe.py
"""

from __future__ import annotations

import json
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
CENSUS = REPO_ROOT / "data/image-closed/li_small_census.json"
DATA_OUT = REPO_ROOT / "data/image-closed/li_sperner_bh_probe.json"
RESULTS_OUT = REPO_ROOT / "results/image-closed/li_sperner_bh_probe.md"

RUN_DATE = "2026-07-12"
CAP = 800


def width_dilworth(masks: list[int]) -> int:
    """Poset width of the masks under strict inclusion (Dilworth + Kuhn)."""
    order = sorted(masks, key=lambda m: bin(m).count("1"))
    n = len(order)
    adj: list[list[int]] = []
    for i, u in enumerate(order):
        row = [j for j in range(i + 1, n) if u & ~order[j] == 0 and u != order[j]]
        adj.append(row)
    match_right = [-1] * n

    def try_augment(i: int, seen: list[bool]) -> bool:
        for j in adj[i]:
            if not seen[j]:
                seen[j] = True
                if match_right[j] == -1 or try_augment(match_right[j], seen):
                    match_right[j] = i
                    return True
        return False

    import sys

    sys.setrecursionlimit(100000)
    matching = 0
    for i in range(n):
        if try_augment(i, [False] * n):
            matching += 1
    return n - matching


def main() -> None:
    census = json.loads(CENSUS.read_text())
    assert census["schema"] == "image_closed_li_small_census_v4"
    rows, all_bh, all_sperner = [], True, True
    for r in census["reports"]:
        profile = r["rank_profile"]
        n = r["n_ind"]
        bh = all(profile[k] >= profile[n - k] for k in range(n // 2 + 1))
        all_bh = all_bh and bh
        width = sperner = None
        if r["LI_count"] <= CAP:
            width = width_dilworth(r["closed_masks"])
            sperner = width == max(profile)
            all_sperner = all_sperner and sperner
        rows.append(
            {
                "case": r["case"],
                "LI_count": r["LI_count"],
                "max_level": max(profile),
                "bottom_heavy": bh,
                "width": width,
                "sperner": sperner,
            }
        )
        print(f"{r['case']:22} BH={bh} width={width} max_level={max(profile)} sperner={sperner}")

    payload = {
        "schema": "image_closed_li_sperner_bh_probe_v1",
        "date": RUN_DATE,
        "command": "bash tools/uv-run python experiments/image-closed/li_sperner_bh_probe.py",
        "census_schema": census["schema"],
        "cap_for_width": CAP,
        "conventions": __doc__,
        "rows": rows,
        "all_bottom_heavy": all_bh,
        "all_sperner_where_computed": all_sperner,
    }
    DATA_OUT.write_text(json.dumps(payload, indent=1))

    lines = [
        "# L_I Sperner / bottom-heavy probe",
        "",
        f"Date: {RUN_DATE}. Script: `experiments/image-closed/li_sperner_bh_probe.py`;",
        "input: the census closed-set masks (schema v4).",
        "",
        "Command: `bash tools/uv-run python experiments/image-closed/li_sperner_bh_probe.py`",
        "",
        "```",
        (__doc__ or "").strip(),
        "```",
        "",
        "| case | L_I count | max level | bottom-heavy | width | Sperner |",
        "|---|---|---|---|---|---|",
    ]
    for row in rows:
        lines.append(
            f"| {row['case']} | {row['LI_count']} | {row['max_level']} "
            f"| {row['bottom_heavy']} | {row['width']} | {row['sperner']} |"
        )
    lines += [
        "",
        f"All bottom-heavy: **{all_bh}**.",
        f"All Sperner where width computed (|L_I| <= {CAP}): **{all_sperner}**.",
    ]
    RESULTS_OUT.write_text("\n".join(lines) + "\n")
    print(f"all_bottom_heavy = {all_bh}; all_sperner_where_computed = {all_sperner}")


if __name__ == "__main__":
    main()
