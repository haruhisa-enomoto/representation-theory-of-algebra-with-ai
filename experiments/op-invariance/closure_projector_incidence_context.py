"""Audit canonical incidence operators between the two closure projectors.

For a fixed common-core raw semilattice F_K, linearize the commuting closure
maps c,d.  After removing the common top projector, test the first external
incidence operators (upper/lower zeta and lower Möbius) as possible cross
maps between the c-only and d-only simultaneous eigenspaces.

Run at repository root:

    uv run python experiments/op-invariance/closure_projector_incidence_context.py
"""

from __future__ import annotations

from collections import Counter
from datetime import datetime
from fractions import Fraction
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "data/op-invariance/fixed_sandwich_shadow_compatibility.json"
SOURCE_SLICE_FIELDS = (
    "case",
    "core",
    "Q_states",
    "S_states",
    "Q_extreme_masks",
    "S_extreme_masks",
)
SOURCE_SLICE_SHA256 = (
    "ce235d18c4a0826ac7cab606441e76cc7d33c9546b66f6cef67115329b8a22d3"
)
OUT_JSON = ROOT / "data/op-invariance/closure_projector_incidence_context.json"
OUT_MD = ROOT / "results/op-invariance/closure_projector_incidence_context.md"
COMMAND = (
    "uv run python "
    "experiments/op-invariance/closure_projector_incidence_context.py"
)
CONVENTIONS = (
    "right-module OP coordinates; zero-based indecomposable bitmasks; "
    "F_K={R:jR=K} ordered by subset inclusion and graded by popcount; "
    "c,d are the exact quotient/submodule coordinate closures reconstructed "
    "from their Boolean extreme-point cells; all matrix ranks are exact over Q"
)
EXPECTED = {
    1991: {
        "case": "loop_two_exits",
        "raw_size": 144,
        "relative_dimensions": [7, 7],
        "relative_rank_profile": {"5": 1, "6": 3, "7": 3},
        "lower_zeta_cross_ranks": [2, 1],
        "lower_mobius_cross_ranks": [0, 0],
    },
    519186: {
        "case": "D5_hereditary",
        "raw_size": 720,
        "relative_dimensions": [41, 41],
        "relative_rank_profile": {
            "4": 1,
            "5": 5,
            "6": 10,
            "7": 12,
            "8": 9,
            "9": 4,
        },
        "lower_zeta_cross_ranks": [8, 8],
        "lower_mobius_cross_ranks": [8, 8],
    },
}


def subsets_between(lower: int, upper: int):
    """Yield the Boolean interval [lower,upper], assuming lower <= upper."""

    assert lower & ~upper == 0
    free = upper & ~lower
    subset = free
    while True:
        yield lower | subset
        if subset == 0:
            break
        subset = (subset - 1) & free


def reconstruct_owner(states, extremes):
    """Reconstruct a closure map from its disjoint Boolean closure cells."""

    owner = {}
    for state, extreme in zip(states, extremes, strict=True):
        for raw in subsets_between(extreme, state):
            assert raw not in owner, (raw, owner.get(raw), state)
            owner[raw] = state
    return owner


def rank_over_q(matrix):
    """Exact Gaussian rank over Q."""

    rows = [list(map(Fraction, row)) for row in matrix]
    if not rows:
        return 0
    rank = 0
    for column in range(len(rows[0])):
        pivot = next(
            (index for index in range(rank, len(rows)) if rows[index][column]),
            None,
        )
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        value = rows[rank][column]
        rows[rank] = [entry / value for entry in rows[rank]]
        for index in range(len(rows)):
            if index == rank or not rows[index][column]:
                continue
            value = rows[index][column]
            rows[index] = [
                entry - value * pivot_entry
                for entry, pivot_entry in zip(rows[index], rows[rank], strict=True)
            ]
        rank += 1
        if rank == len(rows):
            break
    return rank


def mobius_column(top, raw_states):
    """Return mu_F(-,top) for the induced subset poset F."""

    below = sorted(
        (state for state in raw_states if state & ~top == 0),
        key=lambda state: state.bit_count(),
        reverse=True,
    )
    values = {}
    for state in below:
        if state == top:
            values[state] = 1
        else:
            values[state] = -sum(
                value
                for upper, value in values.items()
                if state & ~upper == 0
            )
    return values


def zeta_cross(source_closed, target_closed, source_owner, raw_states, top):
    """Matrix of P_source Z_down P_target in the relative closed bases."""

    source_fibers = {
        state: [raw for raw in raw_states if source_owner[raw] == state]
        for state in source_closed
    }
    return [
        [
            sum(raw & ~target == 0 for raw in source_fibers[source])
            - len(source_fibers[source])
            for target in target_closed
        ]
        for source in source_closed
    ]


def upper_zeta_cross(
    source_closed,
    target_closed,
    source_owner,
    raw_states,
    top,
):
    """Matrix of P_source Z_up P_target in the relative closed bases."""

    return [
        [
            sum(
                target & ~raw == 0 and source_owner[raw] == source
                for raw in raw_states
            )
            - sum(
                top & ~raw == 0 and source_owner[raw] == source
                for raw in raw_states
            )
            for target in target_closed
        ]
        for source in source_closed
    ]


def mobius_cross(
    source_closed,
    target_closed,
    source_owner,
    raw_states,
    top,
):
    """Matrix of P_source Mu_down P_target in relative closed bases."""

    columns = {
        state: mobius_column(state, raw_states)
        for state in set(target_closed) | {top}
    }
    return [
        [
            sum(
                value
                for raw, value in columns[target].items()
                if source_owner[raw] == source
            )
            - sum(
                value
                for raw, value in columns[top].items()
                if source_owner[raw] == source
            )
            for target in target_closed
        ]
        for source in source_closed
    ]


def profile(states):
    return {
        str(rank): count
        for rank, count in sorted(Counter(state.bit_count() for state in states).items())
    }


def analyze(row):
    top = row["core"]
    c_owner = reconstruct_owner(row["Q_states"], row["Q_extreme_masks"])
    d_owner = reconstruct_owner(row["S_states"], row["S_extreme_masks"])
    raw_states = tuple(sorted(c_owner))
    assert set(raw_states) == set(d_owner)
    assert all(
        c_owner[d_owner[raw]] == d_owner[c_owner[raw]] == top
        for raw in raw_states
    )

    c_relative = tuple(state for state in row["Q_states"] if state != top)
    d_relative = tuple(state for state in row["S_states"] if state != top)

    c_zeta_d = zeta_cross(
        c_relative, d_relative, c_owner, raw_states, top
    )
    d_zeta_c = zeta_cross(
        d_relative, c_relative, d_owner, raw_states, top
    )
    c_upper_d = upper_zeta_cross(
        c_relative, d_relative, c_owner, raw_states, top
    )
    d_upper_c = upper_zeta_cross(
        d_relative, c_relative, d_owner, raw_states, top
    )
    c_mobius_d = mobius_cross(
        c_relative, d_relative, c_owner, raw_states, top
    )
    d_mobius_c = mobius_cross(
        d_relative, c_relative, d_owner, raw_states, top
    )

    result = {
        "case": row["case"],
        "core": top,
        "raw_size": len(raw_states),
        "relative_dimensions": [len(c_relative), len(d_relative)],
        "c_relative_rank_profile": profile(c_relative),
        "d_relative_rank_profile": profile(d_relative),
        "upper_zeta_cross_ranks": [
            rank_over_q(c_upper_d),
            rank_over_q(d_upper_c),
        ],
        "lower_zeta_cross_ranks": [
            rank_over_q(c_zeta_d),
            rank_over_q(d_zeta_c),
        ],
        "lower_mobius_cross_ranks": [
            rank_over_q(c_mobius_d),
            rank_over_q(d_mobius_c),
        ],
        "lower_zeta_cross_matrices": {
            "c_from_d": c_zeta_d,
            "d_from_c": d_zeta_c,
        },
        "lower_mobius_cross_matrices": {
            "c_from_d": c_mobius_d,
            "d_from_c": d_mobius_c,
        },
    }
    assert result["upper_zeta_cross_ranks"] == [0, 0]
    return result


def render(payload):
    lines = [
        "# Closure-projector incidence-context audit",
        "",
        f"Date: {payload['date']}",
        f"Command: `{payload['command']}`",
        f"Conventions: {payload['conventions']}",
        "Scope: the fixed loop core 1991 and mixed hereditary-D5 core 519186, "
        "reconstructed from the exact Boolean closure cells in the cited "
        "fixed-sandwich artifact. This is a mechanism discriminator, not a census.",
        "",
        "| case/core | raw states | relative c/d | rank profile | upper zeta c/d | lower zeta c/d | lower Mobius c/d |",
        "|---|---:|---:|---|---:|---:|---:|",
    ]
    for row in payload["cases"]:
        rank_profile = ", ".join(
            f"{rank}:{count}"
            for rank, count in row["c_relative_rank_profile"].items()
        )
        lines.append(
            f"| `{row['case']}`/{row['core']} | {row['raw_size']} | "
            f"{row['relative_dimensions'][0]}/{row['relative_dimensions'][1]} | "
            f"{rank_profile} | "
            f"{row['upper_zeta_cross_ranks'][0]}/{row['upper_zeta_cross_ranks'][1]} | "
            f"{row['lower_zeta_cross_ranks'][0]}/{row['lower_zeta_cross_ranks'][1]} | "
            f"{row['lower_mobius_cross_ranks'][0]}/{row['lower_mobius_cross_ranks'][1]} |"
        )
    lines.extend(
        [
            "",
            "The upper-zeta operator is filtered for the descending rank "
            "filtration, but both cross corners vanish formally. The lower "
            "zeta and its Mobius inverse are external, nonfiltered incidence "
            "operators; their displayed exact ranks are still strictly below "
            "7 and 41 on both mandatory controls. Thus none supplies the "
            "partial inverse needed for a weak, much less filtered graded, "
            "Morita context between the relative closure projectors.",
            "",
            "The full exact matrices are stored in the JSON. Their deficiency "
            "does not rule out a representation-labelled higher-channel "
            "operator; it rules out the canonical unlabelled zeta/Mobius choices.",
        ]
    )
    return "\n".join(lines) + "\n"


def main():
    source_bytes = SOURCE.read_bytes()
    source_sha256 = hashlib.sha256(source_bytes).hexdigest()
    source = json.loads(source_bytes)
    selected = [
        row for row in source["cases"] if row["core"] in EXPECTED
    ]
    assert {row["core"] for row in selected} == set(EXPECTED)
    source_slice = [
        {field: row[field] for field in SOURCE_SLICE_FIELDS}
        for row in selected
    ]
    source_slice_bytes = json.dumps(
        source_slice, sort_keys=True, separators=(",", ":")
    ).encode()
    source_slice_sha256 = hashlib.sha256(source_slice_bytes).hexdigest()
    assert source_slice_sha256 == SOURCE_SLICE_SHA256
    rows = [analyze(row) for row in selected]
    for row in rows:
        expected = EXPECTED[row["core"]]
        assert row["case"] == expected["case"]
        assert row["raw_size"] == expected["raw_size"]
        assert row["relative_dimensions"] == expected["relative_dimensions"]
        assert row["c_relative_rank_profile"] == expected["relative_rank_profile"]
        assert row["d_relative_rank_profile"] == expected["relative_rank_profile"]
        assert row["lower_zeta_cross_ranks"] == expected["lower_zeta_cross_ranks"]
        assert row["lower_mobius_cross_ranks"] == expected["lower_mobius_cross_ranks"]

    payload = {
        "name": "closure_projector_incidence_context",
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": COMMAND,
        "conventions": CONVENTIONS,
        "source": str(SOURCE.relative_to(ROOT)),
        "source_sha256": source_sha256,
        "source_slice_fields": SOURCE_SLICE_FIELDS,
        "source_slice_sha256": source_slice_sha256,
        "scope": {
            "cores": sorted(EXPECTED),
            "broad_census": False,
            "rank_field": "Q",
        },
        "cases": rows,
        "conclusion": {
            "upper_zeta_filtered_cross_corners_vanish": True,
            "lower_zeta_or_mobius_supplies_full_cross_map": False,
            "representation_labelled_external_operator_remains_open": True,
        },
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    OUT_MD.write_text(render(payload))
    print(CONVENTIONS)
    for row in rows:
        print(
            row["case"],
            row["core"],
            "relative", row["relative_dimensions"],
            "upper-zeta", row["upper_zeta_cross_ranks"],
            "lower-zeta", row["lower_zeta_cross_ranks"],
            "lower-mobius", row["lower_mobius_cross_ranks"],
        )


if __name__ == "__main__":
    main()
