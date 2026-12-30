#!/usr/bin/env python3
"""Exact binary-plus-ternary transfer for top-boundary matching kernels.

Claim 69 reduces image closure of a boundary matching to avoidance of one
binary and one ternary chord pattern.  Scanning chord endpoints from left to
right gives an exact positive transfer on open chords decorated by their
opening direction and a prefix-barrier length.  This script evaluates the
bipartite specialization through rank fourteen.

Run from the repository root:

    bash tools/uv-run python \
      experiments/type-a-pretorsion-combinatorics/top_boundary_decorated_transfer.py
"""

from __future__ import annotations

import json
import platform
from collections import defaultdict
from pathlib import Path


REPO = Path(__file__).resolve().parents[2]
DATA = REPO / "data/type-a-pretorsion-combinatorics/top_boundary_decorated_transfer_v1.json"
RESULTS = REPO / "results/type-a-pretorsion-combinatorics/top_boundary_decorated_transfer_v1.md"
COMMAND = (
    "bash tools/uv-run python "
    "experiments/type-a-pretorsion-combinatorics/"
    "top_boundary_decorated_transfer.py"
)
MAX_RANK = 14

# A state lists the open chords by increasing opener.  Each entry records
# (opening direction, barrier length).  A barrier h means that all surviving
# openers in the first h positions must close before this chord may close with
# direction opposite to its opening direction.
State = tuple[tuple[str, int], ...]


def close_transition(state: State, close_direction: str, index: int) -> State | None:
    """Close the chord at ``index``, or reject a forbidden pattern."""
    opening_direction, own_barrier = state[index]

    # Claim 69's binary pattern: every later opener makes a crossing with
    # this chord, so none may have the current closing direction.
    if any(
        direction == close_direction for direction, _ in state[index + 1 :]
    ):
        return None

    alternating_type = opening_direction != close_direction
    # If this chord has alternating endpoint type, a surviving blocker would
    # be an enclosing chord completing Claim 69's ternary pattern.
    if alternating_type and own_barrier:
        return None

    updated = list(state)
    if alternating_type and index:
        # This closing chord and every later opener now form the first two
        # chords of a possible ternary pattern.  Every older surviving opener
        # is a potential enclosing chord, so add the prefix as a barrier.
        for later in range(index + 1, len(updated)):
            direction, barrier = updated[later]
            updated[later] = direction, max(barrier, index)

    del updated[index]
    # Deleting position ``index`` shortens precisely those prefix barriers
    # which formerly contained it.
    return tuple(
        (direction, barrier - int(barrier > index))
        for direction, barrier in updated
    )


def transfer_records(word: str) -> list[dict[str, int]]:
    """Return the empty-state counts after every even prefix of ``word``."""
    states: dict[State, int] = {(): 1}
    records: list[dict[str, int]] = []
    for position, direction in enumerate(word, start=1):
        next_states: dict[State, int] = defaultdict(int)
        for state, multiplicity in states.items():
            # Open a new chord.
            next_states[state + ((direction, 0),)] += multiplicity

            # Or close any currently open chord allowed by both patterns.
            for index in range(len(state)):
                target = close_transition(state, direction, index)
                if target is not None:
                    next_states[target] += multiplicity
        states = next_states
        if position % 2 == 0:
            records.append(
                {
                    "rank": position // 2,
                    "image_closed_matchings": states.get((), 0),
                    "reachable_decorated_states": len(states),
                }
            )
    return records


def render(records: list[dict[str, int]]) -> str:
    lines = [
        "# Top-boundary decorated transfer through rank fourteen",
        "",
        "Exact positive transfer from Claim 69's binary and ternary forbidden",
        "chord patterns; no matching enumeration or sampling is used.",
        "",
        "| rank | bipartite image-closed matchings | reachable decorated states |",
        "|---:|---:|---:|",
    ]
    lines.extend(
        "| {rank} | {image_closed_matchings} | {reachable_decorated_states} |".format(
            **record
        )
        for record in records
    )
    lines.extend(["", "Command:", "", f"`{COMMAND}`", ""])
    return "\n".join(lines)


def main() -> None:
    word = "LR" * MAX_RANK
    records = transfer_records(word)
    expected = [1, 3, 12, 56, 289, 1600, 9330]
    assert [
        record["image_closed_matchings"] for record in records[: len(expected)]
    ] == expected

    payload = {
        "name": "top_boundary_decorated_transfer_v1",
        "date": "2026-08-12",
        "command": COMMAND,
        "python": platform.python_version(),
        "scope": f"bipartite top-boundary matching kernels, 1<=r<={MAX_RANK}",
        "method": "Claim 69 exact binary-plus-ternary decorated opener transfer",
        "orientation_word": word,
        "records": records,
    }
    DATA.parent.mkdir(parents=True, exist_ok=True)
    RESULTS.parent.mkdir(parents=True, exist_ok=True)
    DATA.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    RESULTS.write_text(render(records), encoding="utf-8")
    print(f"wrote {DATA}")
    print(f"wrote {RESULTS}")


if __name__ == "__main__":
    main()

