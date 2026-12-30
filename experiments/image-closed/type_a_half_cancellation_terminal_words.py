#!/usr/bin/env python3
"""Verify the even-rank maximal family with one terminal colour repetition.

For m>=3 put n=2m+2 and orient edges periodically by RRLL.  The family in
claim 65 deletes X=[2,n] and genuinely recruits a left singleton followed by
the shifted dense type-A chain, with colour word qqsqs....
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from subcat.type_a_image_closure import (
    interval_modules,
    requirement_support,
    root_requirements,
)


Interval = tuple[int, int]


def orientation(m: int) -> str:
    return "".join(
        "R" if edge % 4 in (1, 2) else "L"
        for edge in range(1, 2 * m + 2)
    )


def closure(selected: set[Interval], word: str, n: int) -> set[Interval]:
    answer = set(selected)
    for root in interval_modules(n):
        covered = set().union(
            *(requirement_support(premise, root, word) for premise in selected)
        )
        requirements = root_requirements(root, word)
        q = {item for item in requirements if item[0] == "q"}
        s = {item for item in requirements if item[0] == "s"}
        if q <= covered and s <= covered:
            answer.add(root)
    return answer


def extremes(
    selected: set[Interval], word: str
) -> tuple[set[Interval], set[Interval]]:
    sp: set[Interval] = set()
    si: set[Interval] = set()
    for root in selected:
        covered = set().union(
            *(
                requirement_support(premise, root, word)
                for premise in selected - {root}
            )
        )
        requirements = root_requirements(root, word)
        q = {item for item in requirements if item[0] == "q"}
        s = {item for item in requirements if item[0] == "s"}
        if not q <= covered:
            sp.add(root)
        if not s <= covered:
            si.add(root)
    return sp, si


def serial(intervals: set[Interval]) -> list[list[int]]:
    return [list(interval) for interval in sorted(intervals)]


def verify(m: int) -> dict:
    assert m >= 3
    n = 2 * m + 2
    word = orientation(m)
    x = (2, n)
    recruits = [(2, 2)] + [(2 * i, 2 * i + 2) for i in range(2, m + 1)]

    d_left = {(2, 2), (1, 2)}
    d_right = {
        interval
        for i in range(2, m + 1)
        for interval in (
            (2 * i, 2 * i + 1),
            (2 * i + 1, 2 * i + 2),
            (2 * i, 2 * i + 2),
        )
    }
    d_right.update((2 * i, 2 * i) for i in range(3, m + 1))
    d = d_left | d_right
    z = d | {x}

    assert closure(d, word, n) == d
    assert closure(z, word, n) == z
    sp_z, si_z = extremes(z, word)
    sp_d, si_d = extremes(d, word)
    assert x in sp_z and x in si_z

    genuine = (sp_d | si_d) - ((sp_z | si_z) - {x})
    assert genuine == set(recruits)
    colours = "".join(
        "q" if interval in sp_d and interval not in si_d else
        "s" if interval in si_d and interval not in sp_d else "?"
        for interval in recruits
    )
    expected = "qq" + "".join(
        "s" if i % 2 else "q" for i in range(3, m + 1)
    )
    assert colours == expected

    return {
        "m": m,
        "n": n,
        "orientation": word,
        "X": list(x),
        "D": serial(d),
        "Z": serial(z),
        "sp_Z": serial(sp_z),
        "si_Z": serial(si_z),
        "sp_D": serial(sp_d),
        "si_D": serial(si_d),
        "genuine_recruits": serial(genuine),
        "colour_word": colours,
        "genuine_recruit_count": len(genuine),
        "asserted_formula": "m=floor((n-1)/2)",
        "D_and_Z_image_closed": True,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-m", type=int, default=15)
    parser.add_argument("--compact", action="store_true")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    rows = [verify(m) for m in range(3, args.max_m + 1)]
    if args.compact:
        rows = [
            {
                "m": row["m"],
                "n": row["n"],
                "orientation": row["orientation"],
                "X": row["X"],
                "genuine_recruits": row["genuine_recruits"],
                "colour_word": row["colour_word"],
                "genuine_recruit_count": row["genuine_recruit_count"],
                "D_size": len(row["D"]),
                "Z_size": len(row["Z"]),
                "D_and_Z_image_closed": row["D_and_Z_image_closed"],
            }
            for row in rows
        ]
    payload = {
        "schema": "type_a_terminal_repeat_maximal_words_v1",
        "command": " ".join(__import__("sys").argv),
        "scope": {"m_min": 3, "m_max": args.max_m},
        "method": (
            "field-independent oriented interval source/sink-cover theorem; "
            "all roots tested for D,Z and all extremal sets recomputed"
        ),
        "family_formula": {
            "n": "2m+2",
            "orientation": "edge e is R for e mod 4 in {1,2}, L otherwise",
            "deleted_interval": "[2,n]",
            "genuine_recruit_count": "m=floor((n-1)/2)",
            "colour_word": "qqsqs...",
            "other_words": "duality and reflection give the other three",
        },
        "rows": rows,
    }
    if args.output:
        encoded = (
            json.dumps(payload, separators=(",", ":"))
            if args.compact
            else json.dumps(payload, indent=2)
        )
        args.output.write_text(encoded + "\n")
        print(f"wrote {args.output}")
    else:
        print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
