#!/usr/bin/env python3
"""Verify the dense unbounded genuine-recruit family in oriented type A.

For m>=2 put n=2m+1 and orient edge e by L for e mod 4 in {0,1} and R
otherwise.  The turns are v_j=2j.  At each turn include its length-three
interval Y_j and two arms; between consecutive turns include the bridge
simple.  Deleting the full interval [1,n] recruits all m intervals Y_j.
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
        "L" if edge % 4 in (0, 1) else "R" for edge in range(1, 2 * m + 1)
    )


def closure(selected: set[Interval], word: str, n: int) -> set[Interval]:
    answer = set(selected)
    for root in interval_modules(n):
        covered = set().union(
            *(requirement_support(premise, root, word) for premise in selected)
        )
        requirements = root_requirements(root, word)
        q = {requirement for requirement in requirements if requirement[0] == "q"}
        s = {requirement for requirement in requirements if requirement[0] == "s"}
        if q <= covered and s <= covered:
            answer.add(root)
    return answer


def extremes(selected: set[Interval], word: str) -> tuple[set[Interval], set[Interval]]:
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
        q = {requirement for requirement in requirements if requirement[0] == "q"}
        s = {requirement for requirement in requirements if requirement[0] == "s"}
        if not q <= covered:
            sp.add(root)
        if not s <= covered:
            si.add(root)
    return sp, si


def serial(intervals: set[Interval]) -> list[list[int]]:
    return [list(interval) for interval in sorted(intervals)]


def verify(m: int) -> dict:
    assert m >= 2
    n = 2 * m + 1
    word = orientation(m)
    y = {j: (2 * j - 1, 2 * j + 1) for j in range(1, m + 1)}
    left_arm = {j: (2 * j - 1, 2 * j) for j in range(1, m + 1)}
    right_arm = {j: (2 * j, 2 * j + 1) for j in range(1, m + 1)}
    bridges = {(2 * j + 1, 2 * j + 1) for j in range(1, m)}
    arms = set(left_arm.values()) | set(right_arm.values())
    D = set(y.values()) | arms | bridges
    X = (1, n)
    Z = D | {X}

    assert closure(Z, word, n) == Z
    assert closure(D, word, n) == D
    sp_Z, si_Z = extremes(Z, word)
    sp_D, si_D = extremes(D, word)

    odd_y = {interval for j, interval in y.items() if j % 2 == 1}
    even_y = set(y.values()) - odd_y
    odd_arms = {
        interval
        for j in range(1, m + 1)
        if j % 2 == 1
        for interval in (left_arm[j], right_arm[j])
    }
    even_arms = arms - odd_arms
    assert sp_Z == {X} | even_arms
    assert si_Z == {X} | odd_arms
    assert sp_D == even_arms | odd_y
    assert si_D == odd_arms | even_y

    rq = sp_D - sp_Z
    rs = si_D - si_Z
    genuine = (sp_D | si_D) - ((sp_Z | si_Z) - {X})
    assert rq == odd_y
    assert rs == even_y
    assert genuine == set(y.values())
    return {
        "m": m,
        "n": n,
        "orientation": word,
        "X": list(X),
        "Z": serial(Z),
        "D": serial(D),
        "bridge_simples": serial(bridges),
        "sp_Z": serial(sp_Z),
        "si_Z": serial(si_Z),
        "sp_D": serial(sp_D),
        "si_D": serial(si_D),
        "q_side_recruits": serial(rq),
        "s_side_recruits": serial(rs),
        "genuine_uncoloured_recruits": serial(genuine),
        "genuine_recruit_count": len(genuine),
        "asserted_formula": "m=(n-1)/2",
        "Z_and_D_image_closed": True,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-m", type=int, default=15)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    rows = [verify(m) for m in range(2, args.max_m + 1)]
    payload = {
        "schema": "type_a_dense_unbounded_genuine_recruits_v1",
        "command": " ".join(__import__("sys").argv),
        "scope": {"m_min": 2, "m_max": args.max_m},
        "method": (
            "field-independent oriented interval source/sink-cover theorem; "
            "all roots tested for Z,D and all extremal sets recomputed"
        ),
        "family_formula": {
            "n": "2m+1",
            "orientation": "edge e is L for e mod 4 in {0,1}, R otherwise",
            "deleted_interval": "[1,n]",
            "genuine_recruit_count": "m=(n-1)/2",
            "q_side": "Y_j for odd j",
            "s_side": "Y_j for even j",
            "even_n_extension": (
                "embed the A_(n-1) example as the vertex-deletion quotient, "
                "giving floor((n-1)/2) recruits"
            ),
        },
        "rows": rows,
    }
    if args.output:
        args.output.write_text(json.dumps(payload, indent=2) + "\n")
        print(f"wrote {args.output}")
    else:
        print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
