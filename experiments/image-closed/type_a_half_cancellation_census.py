#!/usr/bin/env python3
"""Exact field-independent half-cancellation profile census for oriented A_n.

It uses Claim 49's source/sink-cover model, represented by bit masks, and
vectorizes over all 2^(n(n+1)/2)
interval subsets.  A mask Z is image-closed iff every outside interval fails
at least one of its q-source and s-sink cover tests.  For a closed Z,

    sp(Z) = {Y in Z: some q-source of Y is uncovered by Z-Y},
    si(Z) = {Y in Z: some s-sink of Y is uncovered by Z-Y}.

Every half cancellation is Z -> D=Z-X for X in sp(Z) union si(Z).  We record
side recruits sp(D)-sp(Z), si(D)-si(Z), as well as genuinely new uncoloured
extremes (sp(D) union si(D)) - ((sp(Z) union si(Z))-X).
"""

from __future__ import annotations

import argparse
import itertools
import json
import random
import time
from collections import Counter
from functools import lru_cache
from pathlib import Path

import numpy as np

from subcat.type_a_image_closure import (
    interval_modules,
    requirement_support,
    root_requirements,
)


POPCOUNT16 = np.array([x.bit_count() for x in range(1 << 16)], dtype=np.uint8)


def words(n: int):
    yield from map("".join, itertools.product("RL", repeat=max(0, n - 1)))


def arrows(orientation: str) -> list[tuple[int, int]]:
    return [
        (i, i + 1) if direction == "R" else (i + 1, i)
        for i, direction in enumerate(orientation)
    ]


def popcount(values: np.ndarray) -> np.ndarray:
    return POPCOUNT16[values & 0xFFFF] + POPCOUNT16[values >> 16]


def fmt_set(mask: int, modules: tuple[tuple[int, int], ...]) -> list[str]:
    return [f"[{a},{b}]" for i, (a, b) in enumerate(modules) if mask >> i & 1]


def coverage_masks(orientation: str):
    modules = interval_modules(len(orientation) + 1)
    q_masks: list[tuple[int, ...]] = []
    s_masks: list[tuple[int, ...]] = []
    for root in modules:
        requirements = root_requirements(root, orientation)
        masks = {}
        for requirement in requirements:
            mask = 0
            for i, premise in enumerate(modules):
                if requirement in requirement_support(premise, root, orientation):
                    mask |= 1 << i
            masks[requirement] = mask
        q_masks.append(tuple(masks[r] for r in sorted(requirements) if r[0] == "q"))
        s_masks.append(tuple(masks[r] for r in sorted(requirements) if r[0] == "s"))
    return modules, q_masks, s_masks


def full_cover(masks: np.ndarray, requirement_masks: tuple[int, ...]) -> np.ndarray:
    answer = np.ones(len(masks), dtype=np.bool_)
    for candidate_mask in requirement_masks:
        answer &= (masks & candidate_mask) != 0
    return answer


def closed_and_extremes(orientation: str):
    modules, q_masks, s_masks = coverage_masks(orientation)
    nind = len(modules)
    if nind > 21:
        raise ValueError(
            "the exhaustive subset census supports A_n only through n=6; "
            "use --random-paths or the MILP optimizer in larger rank"
        )
    total = 1 << nind
    masks = np.arange(total, dtype=np.uint32)
    closed = np.ones(total, dtype=np.bool_)
    for i in range(nind):
        forced = full_cover(masks, q_masks[i]) & full_cover(masks, s_masks[i])
        closed &= ((masks & (1 << i)) != 0) | ~forced
    closed_masks = masks[closed]
    del closed, masks

    sp = np.zeros(len(closed_masks), dtype=np.uint32)
    si = np.zeros(len(closed_masks), dtype=np.uint32)
    for i in range(nind):
        bit = 1 << i
        present = (closed_masks & bit) != 0
        sp[present & ~full_cover(closed_masks, q_masks[i])] |= bit
        si[present & ~full_cover(closed_masks, s_masks[i])] |= bit

    # Indexed by the actual subset mask, for O(1) vectorized lower-end lookup.
    sp_lookup = np.zeros(total, dtype=np.uint32)
    si_lookup = np.zeros(total, dtype=np.uint32)
    sp_lookup[closed_masks] = sp
    si_lookup[closed_masks] = si
    return modules, closed_masks, sp, si, sp_lookup, si_lookup


def orientation_census(orientation: str, witness_cap: int = 4) -> dict:
    started = time.perf_counter()
    modules, closed, sp, si, sp_lookup, si_lookup = closed_and_extremes(orientation)
    nind = len(modules)
    fullmask = (1 << nind) - 1
    profile_counts: Counter[tuple[int, int, int, int, int]] = Counter()
    status_counts: Counter[str] = Counter()
    maxima = {
        "q_side_recruits": -1,
        "s_side_recruits": -1,
        "side_union_recruits": -1,
        "genuine_uncoloured_recruits": -1,
    }
    witnesses: dict[str, list[dict]] = {key: [] for key in maxima}
    cover_count = 0

    for x in range(nind):
        xb = np.uint32(1 << x)
        eligible = ((sp | si) & xb) != 0
        if not eligible.any():
            continue
        z = closed[eligible]
        spz = sp[eligible]
        siz = si[eligible]
        d = z ^ xb
        spd = sp_lookup[d]
        sid = si_lookup[d]
        rq = spd & (~spz & np.uint32(fullmask))
        rs = sid & (~siz & np.uint32(fullmask))
        old_union_without_x = (spz | siz) & (~xb & np.uint32(fullmask))
        genuine = (spd | sid) & (~old_union_without_x & np.uint32(fullmask))
        side_union = rq | rs

        cq = popcount(rq)
        cs = popcount(rs)
        cu = popcount(side_union)
        cg = popcount(genuine)
        old_status = ((spz & xb) != 0).astype(np.uint8) + 2 * (
            (siz & xb) != 0
        ).astype(np.uint8)
        # profile is (old status 1=q,2=s,3=both; |Rq|,|Rs|,|Rq union Rs|,|genuine|)
        packed = np.stack([old_status, cq, cs, cu, cg], axis=1)
        unique, counts = np.unique(packed, axis=0, return_counts=True)
        for row, count in zip(unique.tolist(), counts.tolist()):
            profile_counts[tuple(map(int, row))] += int(count)
        cover_count += len(z)
        for status, count in zip(*np.unique(old_status, return_counts=True)):
            status_counts[{1: "q_only", 2: "s_only", 3: "both"}[int(status)]] += int(count)

        values_by_name = {
            "q_side_recruits": cq,
            "s_side_recruits": cs,
            "side_union_recruits": cu,
            "genuine_uncoloured_recruits": cg,
        }
        for name, values in values_by_name.items():
            local_max = int(values.max())
            if local_max > maxima[name]:
                maxima[name] = local_max
                witnesses[name].clear()
            if local_max == maxima[name] and len(witnesses[name]) < witness_cap:
                indices = np.flatnonzero(values == local_max)
                for j in indices[: witness_cap - len(witnesses[name])]:
                    status = int(old_status[j])
                    witnesses[name].append(
                        {
                            "Z": fmt_set(int(z[j]), modules),
                            "X": fmt_set(int(xb), modules)[0],
                            "X_status": {1: "q_only", 2: "s_only", 3: "both"}[status],
                            "D": fmt_set(int(d[j]), modules),
                            "sp_Z": fmt_set(int(spz[j]), modules),
                            "si_Z": fmt_set(int(siz[j]), modules),
                            "sp_D": fmt_set(int(spd[j]), modules),
                            "si_D": fmt_set(int(sid[j]), modules),
                            "Rq": fmt_set(int(rq[j]), modules),
                            "Rs": fmt_set(int(rs[j]), modules),
                            "side_union": fmt_set(int(side_union[j]), modules),
                            "genuine_uncoloured": fmt_set(int(genuine[j]), modules),
                        }
                    )

    assert sum(profile_counts.values()) == cover_count
    return {
        "n": len(orientation) + 1,
        "orientation": orientation,
        "indecomposable_count": nind,
        "closed_count": len(closed),
        "half_cancellation_count": cover_count,
        "deleted_status_counts": dict(sorted(status_counts.items())),
        "maxima": maxima,
        "profiles": [
            {
                "deleted_status": {1: "q_only", 2: "s_only", 3: "both"}[profile[0]],
                "q_side_recruits": profile[1],
                "s_side_recruits": profile[2],
                "side_union_recruits": profile[3],
                "genuine_uncoloured_recruits": profile[4],
                "count": count,
            }
            for profile, count in sorted(profile_counts.items())
        ],
        "witnesses": witnesses,
        "seconds": round(time.perf_counter() - started, 6),
    }


def random_path_census(
    orientation: str, path_count: int, rng: random.Random, witness_cap: int = 4
) -> dict:
    """Sample legal top-down half cancellations; this is not exhaustive."""
    started = time.perf_counter()
    modules, q_masks, s_masks = coverage_masks(orientation)
    nind = len(modules)
    fullmask = (1 << nind) - 1

    @lru_cache(maxsize=None)
    def extremes(z: int) -> tuple[int, int]:
        p = i = 0
        for y in range(nind):
            bit = 1 << y
            if not z & bit:
                continue
            if not all(z & candidate_mask for candidate_mask in q_masks[y]):
                p |= bit
            if not all(z & candidate_mask for candidate_mask in s_masks[y]):
                i |= bit
        return p, i

    profile_counts: Counter[tuple[int, int, int, int, int]] = Counter()
    max_genuine = -1
    witnesses: list[dict] = []
    cover_count = 0
    for _ in range(path_count):
        z = fullmask
        while z:
            spz, siz = extremes(z)
            extreme_indices = [x for x in range(nind) if (spz | siz) >> x & 1]
            x = rng.choice(extreme_indices)
            xb = 1 << x
            d = z ^ xb
            spd, sid = extremes(d)
            rq = spd & ~spz & fullmask
            rs = sid & ~siz & fullmask
            side_union = rq | rs
            genuine = (spd | sid) & ~((spz | siz) & ~xb) & fullmask
            status = (1 if spz & xb else 0) + (2 if siz & xb else 0)
            profile = (
                status,
                rq.bit_count(),
                rs.bit_count(),
                side_union.bit_count(),
                genuine.bit_count(),
            )
            profile_counts[profile] += 1
            if profile[-1] > max_genuine:
                max_genuine = profile[-1]
                witnesses.clear()
            if profile[-1] == max_genuine and len(witnesses) < witness_cap:
                witnesses.append(
                    {
                        "Z": fmt_set(z, modules),
                        "X": fmt_set(xb, modules)[0],
                        "X_status": {1: "q_only", 2: "s_only", 3: "both"}[status],
                        "D": fmt_set(d, modules),
                        "sp_Z": fmt_set(spz, modules),
                        "si_Z": fmt_set(siz, modules),
                        "sp_D": fmt_set(spd, modules),
                        "si_D": fmt_set(sid, modules),
                        "Rq": fmt_set(rq, modules),
                        "Rs": fmt_set(rs, modules),
                        "side_union": fmt_set(side_union, modules),
                        "genuine_uncoloured": fmt_set(genuine, modules),
                    }
                )
            cover_count += 1
            z = d

    return {
        "n": len(orientation) + 1,
        "orientation": orientation,
        "indecomposable_count": nind,
        "random_path_count": path_count,
        "sampled_half_cancellation_count": cover_count,
        "distinct_closed_states_visited": extremes.cache_info().currsize,
        "maxima": {
            "q_side_recruits": max(profile[1] for profile in profile_counts),
            "s_side_recruits": max(profile[2] for profile in profile_counts),
            "side_union_recruits": max(profile[3] for profile in profile_counts),
            "genuine_uncoloured_recruits": max_genuine,
        },
        "profiles": [
            {
                "deleted_status": {1: "q_only", 2: "s_only", 3: "both"}[profile[0]],
                "q_side_recruits": profile[1],
                "s_side_recruits": profile[2],
                "side_union_recruits": profile[3],
                "genuine_uncoloured_recruits": profile[4],
                "count": count,
            }
            for profile, count in sorted(profile_counts.items())
        ],
        "witnesses": {"genuine_uncoloured_recruits": witnesses},
        "seconds": round(time.perf_counter() - started, 6),
    }


def gf2_crosscheck(max_n: int = 4) -> dict:
    """Independent first-principles agreement for every subset through A4."""
    from subcat.gf2rep import GenCogenEngine, build_type_a

    orientation_count = subset_count = closed_count = 0
    for n in range(1, max_n + 1):
        for orientation in words(n):
            modules, closed, sp, si, _, _ = closed_and_extremes(orientation)
            engine = GenCogenEngine(
                build_type_a(f"A{n}_{orientation or 'point'}", n, arrows(orientation))
            )
            q, s, h = engine.closures()
            direct_closed = np.array(
                [mask for mask, closure in enumerate(h) if mask == closure],
                dtype=np.uint32,
            )
            assert np.array_equal(closed, direct_closed)
            direct_sp = []
            direct_si = []
            for z in direct_closed.tolist():
                p = i = 0
                for x in range(len(modules)):
                    bit = 1 << x
                    if z & bit and not q[z ^ bit] & bit:
                        p |= bit
                    if z & bit and not s[z ^ bit] & bit:
                        i |= bit
                direct_sp.append(p)
                direct_si.append(i)
            assert np.array_equal(sp, np.array(direct_sp, dtype=np.uint32))
            assert np.array_equal(si, np.array(direct_si, dtype=np.uint32))
            orientation_count += 1
            subset_count += len(h)
            closed_count += len(closed)
    return {
        "max_n": max_n,
        "orientation_count": orientation_count,
        "subset_count": subset_count,
        "closed_state_count": closed_count,
        "comparison": "h-fixed masks and every sp/si mask",
        "status": "exact agreement",
    }


def compact_payload(payload: dict) -> dict:
    """Retain complete orientation maxima and rank totals, not all profiles."""
    compact_rows = []
    for row in payload["rows"]:
        compact_rows.append(
            {
                key: value
                for key, value in row.items()
                if key not in {"profiles", "witnesses"}
            }
            | {
                "genuine_maximum_witness": row["witnesses"][
                    "genuine_uncoloured_recruits"
                ][0]
            }
        )
    rank_summaries = []
    for n in sorted({row["n"] for row in compact_rows}):
        rows = [row for row in compact_rows if row["n"] == n]
        rank_summaries.append(
            {
                "n": n,
                "orientation_count": len(rows),
                "closed_state_count": sum(row["closed_count"] for row in rows),
                "half_cancellation_count": sum(
                    row["half_cancellation_count"] for row in rows
                ),
                "maxima": {
                    key: max(row["maxima"][key] for row in rows)
                    for key in payload["global_maxima"]
                },
            }
        )
    return payload | {"rows": compact_rows, "rank_summaries": rank_summaries}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-n", type=int, default=6)
    parser.add_argument("--min-n", type=int, default=1)
    parser.add_argument("--orientation")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--crosscheck-small", action="store_true")
    parser.add_argument("--random-paths", type=int, default=0)
    parser.add_argument("--seed", type=int, default=20260720)
    parser.add_argument(
        "--compact",
        action="store_true",
        help="omit full profile tables while retaining every orientation maximum",
    )
    args = parser.parse_args()
    orientations = (
        [args.orientation]
        if args.orientation is not None
        else [w for n in range(args.min_n, args.max_n + 1) for w in words(n)]
    )
    rows = []
    rng = random.Random(args.seed)
    started = time.perf_counter()
    for orientation in orientations:
        row = (
            random_path_census(orientation, args.random_paths, rng)
            if args.random_paths
            else orientation_census(orientation)
        )
        rows.append(row)
        print(
            f"A{row['n']} {orientation or '-'}: "
            f"states={row.get('closed_count', row.get('distinct_closed_states_visited'))} "
            f"covers={row.get('half_cancellation_count', row.get('sampled_half_cancellation_count'))} "
            f"max={row['maxima']} "
            f"({row['seconds']}s)",
            flush=True,
        )
    payload = {
        "schema": "type_a_half_cancellation_profiles_v1",
        "command": " ".join(__import__("sys").argv),
        "scope": {
            "min_n": min(row["n"] for row in rows),
            "max_n": max(row["n"] for row in rows),
            "orientation": args.orientation,
            "orientation_count": len(rows),
        },
        "method": (
            "field-independent source/sink-cover random legal deletion paths"
            if args.random_paths
            else "field-independent source/sink-cover exhaustive subset census"
        ),
        "rows": rows,
        "global_maxima": {
            key: max(row["maxima"][key] for row in rows)
            for key in rows[0]["maxima"]
        },
        "seconds": round(time.perf_counter() - started, 6),
    }
    if args.crosscheck_small:
        payload["gf2_crosscheck"] = gf2_crosscheck()
    if args.compact and not args.random_paths:
        payload = compact_payload(payload)
    if args.output:
        args.output.write_text(json.dumps(payload, indent=2) + "\n")
        print(f"wrote {args.output}")
    else:
        print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
