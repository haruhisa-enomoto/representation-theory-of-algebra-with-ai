from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from collections import Counter
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any, Iterator

from loguru import logger
from tqdm import tqdm

from subcat.minimal_monomial_counterexample_search_general import (
    Arrow,
    canonical_relabelings,
    connected_underlying,
    generate_arrow_multisets,
)
from subcat.qpa_pipeline_lib import REPO_ROOT, monomial_string_certificate
from subcat import nonsb_op_test


PROFILE_DONE_STATUS = "done"
SELF_OPPOSITE_SKIP_STATUS = "theorem_skipped_self_opposite"
VERIFIED_STATUSES = {PROFILE_DONE_STATUS, SELF_OPPOSITE_SKIP_STATUS}
TERMINAL_RESUME_STATUSES = {*VERIFIED_STATUSES, "A_error", "op_error"}
PathIdx = tuple[int, ...]


@dataclass(frozen=True)
class LoewyStringCase:
    case: str
    vertices: int
    arrows: tuple[Arrow, ...]
    relations: tuple[PathIdx, ...]


class GenerationLimitExceeded(RuntimeError):
    pass


def progress_iter(iterable, *, desc: str, unit: str):
    return tqdm(
        iterable,
        desc=desc,
        unit=unit,
        dynamic_ncols=True,
        disable=not sys.stderr.isatty(),
    )


def parse_optional_timeout(value: str) -> int | None:
    normalized = value.strip().lower()
    if normalized in {"none", "no", "off", "unlimited"}:
        return None
    timeout = int(value)
    if timeout < 0:
        raise argparse.ArgumentTypeError("timeout must be nonnegative or 'none'")
    return timeout


def parse_positive_int(value: str) -> int:
    parsed = int(value)
    if parsed < 1:
        raise argparse.ArgumentTypeError("value must be at least 1")
    return parsed


def path_indices(arrows: tuple[Arrow, ...], length: int) -> list[PathIdx]:
    if length < 1:
        return []
    paths: list[PathIdx] = []

    def extend(prefix: PathIdx) -> None:
        if len(prefix) == length:
            paths.append(prefix)
            return
        target = arrows[prefix[-1]][1]
        for index, (source, _target) in enumerate(arrows):
            if source == target:
                extend(prefix + (index,))

    for index in range(len(arrows)):
        extend((index,))
    return paths


def path_contains_relation(path: PathIdx, relations: tuple[PathIdx, ...]) -> bool:
    for relation in relations:
        if len(relation) > len(path):
            continue
        for start in range(len(path) - len(relation) + 1):
            if path[start : start + len(relation)] == relation:
                return True
    return False


def path_contains_subpath(path: PathIdx, subpath: PathIdx) -> bool:
    if len(subpath) > len(path):
        return False
    for start in range(len(path) - len(subpath) + 1):
        if path[start : start + len(subpath)] == subpath:
            return True
    return False


def length_two_paths(arrows: tuple[Arrow, ...]) -> list[PathIdx]:
    return [
        (first, second)
        for first, (_source, middle) in enumerate(arrows)
        for second, (second_source, _second_target) in enumerate(arrows)
        if second_source == middle
    ]


def string_vertex_condition(arrows: tuple[Arrow, ...]) -> bool:
    incoming: dict[int, int] = {}
    outgoing: dict[int, int] = {}
    for source, target in arrows:
        outgoing[source] = outgoing.get(source, 0) + 1
        incoming[target] = incoming.get(target, 0) + 1
    return all(count <= 2 for count in incoming.values()) and all(
        count <= 2 for count in outgoing.values()
    )


def immediate_zero_constraints(arrows: tuple[Arrow, ...]) -> tuple[list[tuple[PathIdx, PathIdx]], bool]:
    """Constraints forcing at most one immediate nonzero continuation.

    Each pair in the return value says that at least one of the two length-2
    paths must be a zero relation.  This is the special-biserial/string
    condition, not the stronger gentle condition.
    """
    constraints: list[tuple[PathIdx, PathIdx]] = []
    seen: set[tuple[PathIdx, PathIdx]] = set()

    for first, (_source, middle) in enumerate(arrows):
        successors = [
            second
            for second, (second_source, _second_target) in enumerate(arrows)
            if second_source == middle
        ]
        if len(successors) > 2:
            return [], False
        if len(successors) == 2:
            pair = tuple(sorted(((first, successors[0]), (first, successors[1]))))
            if pair not in seen:
                seen.add(pair)
                constraints.append(pair)

        predecessors = [
            predecessor
            for predecessor, (_pre_source, pre_target) in enumerate(arrows)
            if pre_target == arrows[first][0]
        ]
        if len(predecessors) > 2:
            return [], False
        if len(predecessors) == 2:
            pair = tuple(sorted(((predecessors[0], first), (predecessors[1], first))))
            if pair not in seen:
                seen.add(pair)
                constraints.append(pair)

    return constraints, True


def enumerate_length2_relation_sets(arrows: tuple[Arrow, ...]) -> Iterator[tuple[PathIdx, ...]]:
    paths = length_two_paths(arrows)
    constraints, ok = immediate_zero_constraints(arrows)
    if not ok:
        return
    path_index = {path: index for index, path in enumerate(paths)}
    constraint_masks: list[int] = []
    for first, second in constraints:
        constraint_masks.append((1 << path_index[first]) | (1 << path_index[second]))

    total = 1 << len(paths)
    for mask in range(total):
        if all(mask & constraint for constraint in constraint_masks):
            yield tuple(path for index, path in enumerate(paths) if mask & (1 << index))


def nonzero_paths_by_length(
    arrows: tuple[Arrow, ...],
    relations: tuple[PathIdx, ...],
    *,
    max_length: int,
) -> dict[int, list[PathIdx]]:
    by_length: dict[int, list[PathIdx]] = {}
    current = [(index,) for index in range(len(arrows))]
    by_length[1] = current
    for length in range(2, max_length + 1):
        next_paths: list[PathIdx] = []
        for path in current:
            target = arrows[path[-1]][1]
            for index, (source, _target) in enumerate(arrows):
                if source != target:
                    continue
                candidate = path + (index,)
                if not path_contains_relation(candidate, relations):
                    next_paths.append(candidate)
        by_length[length] = next_paths
        current = next_paths
    return by_length


def enumerate_long_relation_sets(
    arrows: tuple[Arrow, ...],
    r2: tuple[PathIdx, ...],
    *,
    max_loewy: int,
) -> Iterator[tuple[PathIdx, ...]]:
    by_length = nonzero_paths_by_length(arrows, r2, max_length=max_loewy)
    candidates = [
        path
        for length in range(3, max_loewy + 1)
        for path in by_length.get(length, [])
    ]
    candidates.sort(key=lambda path: (len(path), path))
    targets = by_length.get(max_loewy, [])
    target_index = {path: index for index, path in enumerate(targets)}
    all_targets = (1 << len(targets)) - 1

    covers: list[int] = []
    for candidate in candidates:
        mask = 0
        for target, index in target_index.items():
            if path_contains_subpath(target, candidate):
                mask |= 1 << index
        covers.append(mask)

    suffix_cover = [0] * (len(candidates) + 1)
    for index in range(len(candidates) - 1, -1, -1):
        suffix_cover[index] = suffix_cover[index + 1] | covers[index]

    selected: list[PathIdx] = []

    def rec(index: int, covered: int) -> Iterator[tuple[PathIdx, ...]]:
        if targets and (covered | suffix_cover[index]) != all_targets:
            return
        if index == len(candidates):
            if not targets or covered == all_targets:
                yield tuple(selected)
            return

        candidate = candidates[index]

        yield from rec(index + 1, covered)

        if not any(path_contains_subpath(candidate, old) for old in selected):
            selected.append(candidate)
            yield from rec(index + 1, covered | covers[index])
            selected.pop()

    yield from rec(0, 0)


def relation_candidates(
    arrows: tuple[Arrow, ...],
    *,
    max_loewy: int,
) -> Iterator[tuple[PathIdx, ...]]:
    for r2 in enumerate_length2_relation_sets(arrows):
        for longer in enumerate_long_relation_sets(arrows, r2, max_loewy=max_loewy):
            relations = tuple(sorted(r2 + longer, key=lambda path: (len(path), path)))
            yield relations


def actual_loewy_length(
    arrows: tuple[Arrow, ...],
    relations: tuple[PathIdx, ...],
    *,
    max_loewy: int,
) -> int:
    by_length = nonzero_paths_by_length(arrows, relations, max_length=max_loewy)
    max_nonzero = 0
    for length, paths in by_length.items():
        if paths:
            max_nonzero = max(max_nonzero, length)
    return max_nonzero + 1


def string_presentation_certificate(
    arrows: tuple[Arrow, ...],
    relations: tuple[PathIdx, ...],
    *,
    max_loewy: int,
) -> dict[str, Any]:
    vertex_ok = string_vertex_condition(arrows)
    length_ok = all(2 <= len(path) <= max_loewy for path in relations)
    antichain_ok = True
    for i, left in enumerate(relations):
        for j, right in enumerate(relations):
            if i != j and path_contains_subpath(left, right):
                antichain_ok = False

    r2 = tuple(path for path in relations if len(path) == 2)
    constraints, local_ok = immediate_zero_constraints(arrows)
    r2_set = set(r2)
    for first, second in constraints:
        if first not in r2_set and second not in r2_set:
            local_ok = False

    loewy_ok = not nonzero_paths_by_length(arrows, relations, max_length=max_loewy).get(max_loewy, [])
    return {
        "string_vertex_condition": vertex_ok,
        "relation_length_le_max_loewy": length_ok,
        "minimal_relation_antichain": antichain_ok,
        "special_biserial_immediate_condition": local_ok,
        "rad_power_zero": loewy_ok,
        "rad_power_checked": max_loewy,
        "string_presentation": vertex_ok and length_ok and antichain_ok and local_ok and loewy_ok,
    }


def canonical_key_long(
    vertices: int,
    arrows: tuple[Arrow, ...],
    relations: tuple[PathIdx, ...],
) -> Any:
    best = None
    for permuted_arrows, old_to_new in canonical_relabelings(vertices, arrows):
        permuted_relations = tuple(
            sorted(tuple(old_to_new[index] for index in relation) for relation in relations)
        )
        key = (permuted_arrows, permuted_relations)
        if best is None or key < best:
            best = key
    return best


def canonical_key_info(case: LoewyStringCase) -> dict[str, Any]:
    key = canonical_key_long(case.vertices, case.arrows, case.relations)
    canonical_json = json.dumps(
        {"vertices": case.vertices, "canonical_key": key},
        separators=(",", ":"),
        sort_keys=True,
    )
    return {
        "canonical_key": json.loads(canonical_json)["canonical_key"],
        "canonical_key_json": canonical_json,
        "canonical_key_hash": hashlib.sha256(canonical_json.encode("utf-8")).hexdigest(),
    }


def generate_cases(
    *,
    min_vertices: int,
    max_vertices: int,
    min_arrows: int,
    max_arrows: int | None,
    allow_loops: bool,
    max_parallel: int,
    max_loewy: int,
    connected_only: bool,
    max_cases: int | None,
) -> tuple[list[LoewyStringCase], dict[str, int]]:
    cases: list[LoewyStringCase] = []
    seen: set[Any] = set()
    stats = Counter()

    if max_arrows is None:
        max_arrows = 2 * max_vertices

    for vertices in range(min_vertices, max_vertices + 1):
        local_max_arrows = min(max_arrows, 2 * vertices)
        for arrows in generate_arrow_multisets(
            vertices=vertices,
            min_arrows=min_arrows,
            max_arrows=local_max_arrows,
            allow_loops=allow_loops,
            max_parallel=max_parallel,
            enforce_string_vertex=True,
        ):
            stats["raw_quivers"] += 1
            if connected_only and not connected_underlying(vertices, arrows):
                stats["disconnected_skipped"] += 1
                continue
            if not string_vertex_condition(arrows):
                stats["string_vertex_skipped"] += 1
                continue
            for relations in relation_candidates(arrows, max_loewy=max_loewy):
                stats["raw_cases"] += 1
                key = (vertices, canonical_key_long(vertices, arrows, relations))
                if key in seen:
                    stats["isomorphic_skipped"] += 1
                    continue
                seen.add(key)
                cases.append(
                    LoewyStringCase(
                        case=f"loewy_m{vertices}_{len(cases) + 1:05d}",
                        vertices=vertices,
                        arrows=arrows,
                        relations=relations,
                    )
                )
                if max_cases is not None and len(cases) > max_cases:
                    raise GenerationLimitExceeded(
                        f"case generation exceeded --max-generated-cases={max_cases}"
                    )
    stats["unique_cases"] = len(cases)
    return cases, dict(stats)


def make_config(case: LoewyStringCase) -> dict[str, Any]:
    arrow_names = {index: f"a{index + 1}" for index in range(len(case.arrows))}
    return {
        "case": case.case,
        "family": "loewy_bounded_monomial_string",
        "field": "GF(2)",
        "vertices": case.vertices,
        "arrows": [
            {"source": source, "target": target, "name": arrow_names[index]}
            for index, (source, target) in enumerate(case.arrows)
        ],
        "relations": [
            {
                "name": "_".join(arrow_names[index] for index in relation),
                "path": [arrow_names[index] for index in relation],
            }
            for relation in case.relations
        ],
        "generator": {
            "vertices": case.vertices,
            "arrows": [list(arrow) for arrow in case.arrows],
            "relation_paths": [list(path) for path in case.relations],
            "max_relation_length": max((len(path) for path in case.relations), default=0),
            "allows_loops_or_parallel": True,
        },
    }


def op_cfg_from_case(case: LoewyStringCase) -> dict[str, Any]:
    arrow_names = {index: f"a{index + 1}" for index in range(len(case.arrows))}
    return {
        "vertices": [str(v) for v in range(1, case.vertices + 1)],
        "arrows": [
            (arrow_names[index], str(source), str(target))
            for index, (source, target) in enumerate(case.arrows)
        ],
        "mono": [
            [arrow_names[index] for index in relation]
            for relation in case.relations
        ],
        "bi": [],
    }


def opposite_case(case: LoewyStringCase) -> LoewyStringCase:
    return LoewyStringCase(
        case=f"{case.case}__op",
        vertices=case.vertices,
        arrows=tuple((target, source) for source, target in case.arrows),
        relations=tuple(tuple(reversed(path)) for path in case.relations),
    )


def row_base(
    index: int,
    case: LoewyStringCase,
    *,
    max_loewy: int,
    presentation_cert: dict[str, Any],
    string_cert: dict[str, Any],
    module_count: int,
    case_qpa_cap: int,
    key_info: dict[str, Any],
    op_key_info: dict[str, Any],
) -> dict[str, Any]:
    return {
        "case": case.case,
        "index": index,
        "vertices_count": case.vertices,
        "arrows_count": len(case.arrows),
        "relations_count": len(case.relations),
        "max_relation_length": max((len(path) for path in case.relations), default=0),
        "actual_loewy_length": actual_loewy_length(case.arrows, case.relations, max_loewy=max_loewy),
        "max_loewy_bound": max_loewy,
        "generator_arrows": [list(arrow) for arrow in case.arrows],
        "generator_relations": [list(path) for path in case.relations],
        "string_presentation_certificate": presentation_cert,
        "monomial_string_certificate": string_cert,
        "string_module_count": module_count,
        "qpa_cap_used": case_qpa_cap,
        "canonical_key_hash": key_info["canonical_key_hash"],
        "canonical_key": key_info["canonical_key"],
        "op_canonical_key_hash": op_key_info["canonical_key_hash"],
        "op_canonical_key": op_key_info["canonical_key"],
    }


def write_text_atomic(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f"{path.name}.tmp")
    tmp.write_text(text, encoding="utf-8")
    tmp.replace(path)


def write_json(path: Path, payload: dict[str, Any]) -> None:
    write_text_atomic(path, json.dumps(payload, indent=2))


def load_profile_cache(path: Path) -> dict[str, Any]:
    if path.exists():
        payload = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(payload, dict) and isinstance(payload.get("entries"), dict):
            return payload
    return {
        "schema": "loewy_string_q_profile_cache_v1",
        "created_at": datetime.now().isoformat(timespec="seconds"),
        "updated_at": datetime.now().isoformat(timespec="seconds"),
        "entries": {},
    }


def write_profile_cache(path: Path, payload: dict[str, Any]) -> None:
    payload["updated_at"] = datetime.now().isoformat(timespec="seconds")
    write_json(path, payload)


def load_resume_rows(path: Path) -> dict[str, dict[str, Any]]:
    if not path.exists():
        return {}
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as err:
        logger.warning("cannot resume from invalid JSON {}: {}", path, err)
        return {}
    rows = payload.get("rows", []) if isinstance(payload, dict) else []
    resumed: dict[str, dict[str, Any]] = {}
    for row in rows:
        if not isinstance(row, dict):
            continue
        case_name = row.get("case")
        status = row.get("status")
        if isinstance(case_name, str) and status in TERMINAL_RESUME_STATUSES:
            resumed[case_name] = row
    return resumed


def summarize(rows: list[dict[str, Any]], generation_stats: dict[str, int], scan_stats: Counter) -> dict[str, Any]:
    done = [row for row in rows if row.get("status") == PROFILE_DONE_STATUS]
    theorem_skipped = [row for row in rows if row.get("status") == SELF_OPPOSITE_SKIP_STATUS]
    verified = [
        row
        for row in rows
        if row.get("status") in VERIFIED_STATUSES
        and row.get("op_ok")
        and (row.get("dual_ok") is not False)
    ]
    matched = [
        row
        for row in done
        if row.get("op_ok") and (row.get("dual_ok") is not False)
    ]
    mismatched = [
        row
        for row in done
        if not (row.get("op_ok") and (row.get("dual_ok") is not False))
    ]
    return {
        "generated_unique_cases": generation_stats.get("unique_cases", 0),
        "string_presentations": scan_stats.get("string_presentation", 0),
        "rep_finite_string_no_band": scan_stats.get("rep_finite_string_no_band", 0),
        "skipped_rep_infinite_or_not_string": scan_stats.get("not_rep_finite_string", 0),
        "attempted_profile_records": len(done),
        "done": len(done),
        "profiled_done": len(done),
        "theorem_skipped_self_opposite": len(theorem_skipped),
        "verified": len(verified),
        "matched": len(verified),
        "profile_matched": len(matched),
        "mismatched": len(mismatched),
        "failed_or_timeout": len([row for row in rows if row.get("status") not in VERIFIED_STATUSES]),
        "max_indec_matched": max((int(row.get("n_indec", 0) or 0) for row in verified), default=0),
        "max_profile_sum_matched": max((int(row.get("profile_sum", 0) or 0) for row in matched), default=0),
        "status_counts": dict(Counter(row.get("status") for row in rows)),
    }


def write_payload(
    path: Path,
    *,
    started_at: str,
    args: argparse.Namespace,
    rows: list[dict[str, Any]],
    generation_stats: dict[str, int],
    scan_stats: Counter,
) -> None:
    payload = {
        "created_at": started_at,
        "updated_at": datetime.now().isoformat(timespec="seconds"),
        "field": "GF(2)",
        "backend": "QPA AR-knitting plus Rust quotient-profile enumeration",
        "scope": {
            "min_vertices": args.min_vertices,
            "max_vertices": args.max_vertices,
            "min_arrows": args.min_arrows,
            "max_arrows": args.max_arrows,
            "max_arrows_note": "omitted means the forced string bound 2*vertices",
            "allow_loops": args.allow_loops,
            "allow_disconnected": args.allow_disconnected,
            "max_parallel": args.max_parallel,
            "max_loewy": args.max_loewy,
            "loewy_convention": "rad^max_loewy A = 0, so Loewy length is at most max_loewy",
            "connected_only": not args.allow_disconnected,
            "qpa_cap": args.qpa_cap,
            "qpa_margin": args.qpa_margin,
            "resume": args.resume,
            "profile_algo": args.profile_algo,
            "profile_threads": args.profile_threads,
            "profile_max_subspace_dim": args.profile_max_subspace_dim,
            "horn_workers": args.horn_workers,
            "timeout": args.timeout,
            "skip_self_opposite": args.skip_self_opposite,
        },
        "generation_stats": generation_stats,
        "scan_stats": dict(scan_stats),
        "summary": summarize(rows, generation_stats, scan_stats),
        "rows": rows,
    }
    write_json(path, payload)


def write_markdown(
    path: Path,
    *,
    payload_path: Path,
    args: argparse.Namespace,
    rows: list[dict[str, Any]],
    generation_stats: dict[str, int],
    scan_stats: Counter,
) -> None:
    summary = summarize(rows, generation_stats, scan_stats)
    done = [row for row in rows if row.get("status") == PROFILE_DONE_STATUS]
    verified = [
        row
        for row in rows
        if row.get("status") in VERIFIED_STATUSES
        and row.get("op_ok")
        and (row.get("dual_ok") is not False)
    ]
    matched = [
        row
        for row in done
        if row.get("op_ok") and (row.get("dual_ok") is not False)
    ]
    mismatched = [
        row
        for row in done
        if not (row.get("op_ok") and (row.get("dual_ok") is not False))
    ]
    failures = [row for row in rows if row.get("status") not in VERIFIED_STATUSES]

    by_loewy = Counter(str(row.get("actual_loewy_length")) for row in verified)
    by_indec = Counter(str(row.get("n_indec")) for row in verified)
    bucket_rows = [
        "| bucket | matched |",
        "|---|---:|",
        *[f"| Loewy length={key} | {value} |" for key, value in sorted(by_loewy.items(), key=lambda kv: int(kv[0]))],
        *[f"| indecomposables={key} | {value} |" for key, value in sorted(by_indec.items(), key=lambda kv: int(kv[0]))],
    ]

    largest = sorted(
        matched,
        key=lambda row: (int(row.get("n_indec", 0) or 0), int(row.get("profile_sum", 0) or 0)),
        reverse=True,
    )[:10]
    largest_rows = [
        "| case | vertices | arrows | relations | Loewy | indecs | profile sum |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for row in largest:
        largest_rows.append(
            f"| `{row['case']}` | {row.get('vertices_count')} | {row.get('arrows_count')} | "
            f"{row.get('relations_count')} | {row.get('actual_loewy_length')} | "
            f"{row.get('n_indec')} | {row.get('profile_sum')} |"
        )

    mismatch_text = "None." if not mismatched else "\n".join(
        f"- `{row['case']}`: Q(A)={row.get('profile_Q_A')} Q(Aop)={row.get('profile_Q_op')}"
        for row in mismatched
    )
    failure_text = "None." if not failures else "\n".join(
        f"- `{row['case']}`: {row.get('status')} {row.get('error', '')}".rstrip()
        for row in failures[:50]
    )

    text = f"""# Systematic Loewy-Bounded String OP Census

Date: {datetime.now().date().isoformat()}

Machine-readable output: `{payload_path.as_posix()}`

## Scope

This census enumerates canonical connected monomial string/no-band presentations
inside the stated Loewy bound and checks

```text
R_Q(A) = R_Q(A^op)
```

using the QPA AR-knitting backend over `GF(2)` and the Rust quotient-profile
enumerator.

- Vertices: `{args.min_vertices}` to `{args.max_vertices}`
- Loops allowed: `{args.allow_loops}`
- Max parallel arrows per ordered pair: `{args.max_parallel}`
- Connected only: `{not args.allow_disconnected}`
- Loewy bound: `rad^{args.max_loewy} A = 0`
- User max-arrows flag: `{args.max_arrows}`
- QPA base cap / margin: `{args.qpa_cap}` / `{args.qpa_margin}`
- Profile algorithm: `{args.profile_algo}`
- Profile max subspace dim: `{args.profile_max_subspace_dim}`
- Skip self-opposite by theorem: `{args.skip_self_opposite}`

The visible mathematical bound is the Loewy bound.  The QPA cap is an emergency
guard; reaching it is treated as an error, not as a successful truncated case.

## Summary

- Arrow multisets emitted before connected/relation filters: `{generation_stats.get("raw_quivers", 0)}`
- Unique quiver/relation cases before prefilter: `{generation_stats.get("unique_cases", 0)}`
- String presentations: `{scan_stats.get("string_presentation", 0)}`
- Representation-finite string/no-band cases: `{scan_stats.get("rep_finite_string_no_band", 0)}`
- Completed profile cases: `{summary["done"]}`
- Self-opposite theorem skips: `{summary["theorem_skipped_self_opposite"]}`
- OP verified cases: `{summary["verified"]}`
- OP profile matches: `{summary["profile_matched"]}`
- Mismatches: `{summary["mismatched"]}`
- Failed/timeouts: `{summary["failed_or_timeout"]}`
- Largest matched indecomposable count: `{summary["max_indec_matched"]}`
- Largest matched profile sum: `{summary["max_profile_sum_matched"]}`

## Matched Buckets

{chr(10).join(bucket_rows)}

## Largest Matched Cases

{chr(10).join(largest_rows)}

## Mismatches

{mismatch_text}

## Failed Or Timed Out

{failure_text}
"""
    write_text_atomic(path, text)


def ensure_quotient_profile(
    record: dict[str, Any],
    *,
    profile_cache: dict[str, Any],
    profile_cache_path: Path,
    args: argparse.Namespace,
) -> tuple[list[int] | None, str, str | None]:
    key_hash = record["key_info"]["canonical_key_hash"]
    entries = profile_cache.setdefault("entries", {})
    cached = entries.get(key_hash)
    if isinstance(cached, dict) and isinstance(cached.get("profile_Q"), list):
        return [int(value) for value in cached["profile_Q"]], "cache", None

    nonsb_op_test.CAP = int(record["qpa_cap_used"])
    pq, _ps, err = nonsb_op_test.profiles(record["cfg"], want_sub=False, timeout=args.timeout)
    if pq is None:
        return None, "error", err

    entry = {
        "key_hash": key_hash,
        "canonical_key": record["key_info"]["canonical_key"],
        "case": record["case"].case,
        "case_index": record["index"],
        "vertices_count": record["case"].vertices,
        "arrows_count": len(record["case"].arrows),
        "relations_count": len(record["case"].relations),
        "generator_arrows": [list(arrow) for arrow in record["case"].arrows],
        "generator_relations": [list(path) for path in record["case"].relations],
        "profile_Q": pq,
        "profile_sum": sum(pq),
        "n_indec": len(pq) - 1,
        "string_module_count": record.get("string_module_count"),
        "qpa_cap_used": record["qpa_cap_used"],
        "computed_at": datetime.now().isoformat(timespec="seconds"),
        "profile_algo": args.profile_algo,
        "profile_threads": args.profile_threads,
        "source": record.get("profile_source", "generated_case"),
    }
    entries[key_hash] = entry
    write_profile_cache(profile_cache_path, profile_cache)
    return pq, "computed", None


def run_census(
    *,
    args: argparse.Namespace,
    cases: list[LoewyStringCase],
    generation_stats: dict[str, int],
    out: Path,
    result_out: Path,
    started_at: str,
) -> None:
    profile_cache_path = Path(args.profile_cache)
    profile_cache = load_profile_cache(profile_cache_path)
    profile_cache["last_requested_algo"] = args.profile_algo
    profile_cache["last_requested_threads"] = args.profile_threads
    os.environ["OP_PROFILE_ALGO"] = args.profile_algo
    if args.profile_threads is not None:
        os.environ["OP_PROFILE_THREADS"] = str(args.profile_threads)
    if args.profile_log_every is not None:
        os.environ["OP_PROFILE_LOG_EVERY"] = str(args.profile_log_every)
    os.environ["NONS_B_OP_HORN_WORKERS"] = str(args.horn_workers)
    if args.profile_max_subspace_dim is not None:
        os.environ["NONS_B_OP_MAX_SUBSPACE_DIM"] = str(args.profile_max_subspace_dim)
    if args.profile_stats:
        os.environ["NONS_B_OP_STATS"] = "1"

    resumed_rows = load_resume_rows(out) if args.resume else {}
    rows: list[dict[str, Any]] = list(resumed_rows.values())
    if resumed_rows:
        logger.info("resuming from {} terminal rows in {}", len(resumed_rows), out)

    active_records: list[dict[str, Any]] = []
    finite_records_by_key: dict[str, dict[str, Any]] = {}
    scan_stats: Counter = Counter()
    write_payload(
        out,
        started_at=started_at,
        args=args,
        rows=rows,
        generation_stats=generation_stats,
        scan_stats=scan_stats,
    )

    for index, case in enumerate(progress_iter(cases, desc="scan cases", unit="case"), start=args.start):
        presentation_cert = string_presentation_certificate(case.arrows, case.relations, max_loewy=args.max_loewy)
        if not presentation_cert["string_presentation"]:
            scan_stats["not_string_presentation"] += 1
            scan_stats["not_rep_finite_string"] += 1
            continue
        scan_stats["string_presentation"] += 1

        config_for_certificate = make_config(case)
        string_cert = monomial_string_certificate(config_for_certificate)
        if not string_cert.get("representation_finite_by_string_no_band"):
            scan_stats["string_but_band_or_infinite"] += 1
            scan_stats["not_rep_finite_string"] += 1
            continue
        scan_stats["rep_finite_string_no_band"] += 1

        module_count = string_cert.get("string_module_count")
        if module_count is None:
            scan_stats["missing_string_module_count"] += 1
            continue
        module_count = int(module_count)
        case_qpa_cap = max(args.qpa_cap, module_count + args.qpa_margin)

        key_info = canonical_key_info(case)
        op = opposite_case(case)
        op_key_info = canonical_key_info(op)
        base = row_base(
            index,
            case,
            max_loewy=args.max_loewy,
            presentation_cert=presentation_cert,
            string_cert=string_cert,
            module_count=module_count,
            case_qpa_cap=case_qpa_cap,
            key_info=key_info,
            op_key_info=op_key_info,
        )
        record = {
            "case": case,
            "index": index,
            "cfg": op_cfg_from_case(case),
            "key_info": key_info,
            "op_key_info": op_key_info,
            "base_row": base,
            "string_module_count": module_count,
            "qpa_cap_used": case_qpa_cap,
            "profile_source": "generated_case",
        }
        finite_records_by_key.setdefault(key_info["canonical_key_hash"], record)

        resumed_status = resumed_rows.get(case.case, {}).get("status")
        if resumed_status in VERIFIED_STATUSES:
            scan_stats[f"resumed_{resumed_status}_skipped"] += 1
            continue
        active_records.append(record)

    for record in finite_records_by_key.values():
        op_record = finite_records_by_key.get(record["op_key_info"]["canonical_key_hash"])
        record["op_record"] = op_record
        record["op_case"] = op_record["case"].case if op_record is not None else None
    for row in rows:
        op_record = finite_records_by_key.get(row.get("op_canonical_key_hash"))
        if op_record is not None:
            row["op_case"] = op_record["case"].case

    write_payload(
        out,
        started_at=started_at,
        args=args,
        rows=rows,
        generation_stats=generation_stats,
        scan_stats=scan_stats,
    )

    active_records.sort(key=lambda record: (record["string_module_count"], record["index"]))
    for record in progress_iter(active_records, desc="profile records", unit="alg"):
        base = dict(record["base_row"])
        base["check_mode"] = "quotient_op_cache"
        base["op_case"] = record.get("op_case")
        logger.info(
            "{} {} start cert_n={} op_case={}",
            record["index"],
            record["case"].case,
            record["string_module_count"],
            record.get("op_case"),
        )

        if (
            args.skip_self_opposite
            and record["key_info"]["canonical_key_hash"] == record["op_key_info"]["canonical_key_hash"]
        ):
            base.update(
                {
                    "status": SELF_OPPOSITE_SKIP_STATUS,
                    "check_mode": "self_opposite_theorem_skip",
                    "profile_source_A": "not_computed_self_opposite_theorem_skip",
                    "profile_source_op": "self_opposite",
                    "n_indec": record["string_module_count"],
                    "n_indec_source": "certified_string_module_count",
                    "op_ok": True,
                    "dual_ok": None,
                    "dual_status": "self_opposite_duality",
                    "theorem_reason": "A is isomorphic to A^op, so OP equality follows by duality.",
                }
            )
            rows.append(base)
            scan_stats["self_opposite_theorem_skipped"] += 1
            write_payload(
                out,
                started_at=started_at,
                args=args,
                rows=rows,
                generation_stats=generation_stats,
                scan_stats=scan_stats,
            )
            logger.info(
                "{} {} {} v={} a={} r={} Loewy={} cert_n={} op=True reason=self_opposite",
                record["index"],
                record["case"].case,
                base["status"],
                record["case"].vertices,
                len(record["case"].arrows),
                len(record["case"].relations),
                base.get("actual_loewy_length"),
                record["string_module_count"],
            )
            continue

        profile_a, source_a, err_a = ensure_quotient_profile(
            record,
            profile_cache=profile_cache,
            profile_cache_path=profile_cache_path,
            args=args,
        )
        if profile_a is None:
            base.update({"status": "A_error", "error": err_a, "profile_source_A": source_a})
            rows.append(base)
            write_payload(
                out,
                started_at=started_at,
                args=args,
                rows=rows,
                generation_stats=generation_stats,
                scan_stats=scan_stats,
            )
            logger.error("{} {} A_error {}", record["index"], record["case"].case, err_a)
            continue

        if record["key_info"]["canonical_key_hash"] == record["op_key_info"]["canonical_key_hash"]:
            profile_op = profile_a
            source_op = "self_opposite"
            err_op = None
        else:
            op_record = record.get("op_record")
            if op_record is None:
                op = opposite_case(record["case"])
                op_record = {
                    "case": op,
                    "index": None,
                    "cfg": nonsb_op_test.op_cfg(record["cfg"]),
                    "key_info": record["op_key_info"],
                    "op_key_info": record["key_info"],
                    "string_module_count": record["string_module_count"],
                    "qpa_cap_used": record["qpa_cap_used"],
                    "profile_source": "explicit_opposite",
                }
            profile_op, source_op, err_op = ensure_quotient_profile(
                op_record,
                profile_cache=profile_cache,
                profile_cache_path=profile_cache_path,
                args=args,
            )

        if profile_op is None:
            base.update(
                {
                    "status": "op_error",
                    "error": err_op,
                    "profile_Q_A": profile_a,
                    "profile_source_A": source_a,
                    "profile_source_op": source_op,
                    "n_indec": len(profile_a) - 1,
                }
            )
        else:
            base.update(
                {
                    "status": "done",
                    "profile_Q_A": profile_a,
                    "profile_Q_op": profile_op,
                    "profile_source_A": source_a,
                    "profile_source_op": source_op,
                    "n_indec": len(profile_a) - 1,
                    "op_ok": profile_a == profile_op,
                    "dual_ok": None,
                    "dual_status": "not_computed_mathematically_redundant",
                    "profile_sum": sum(profile_a),
                }
            )
        rows.append(base)
        write_payload(
            out,
            started_at=started_at,
            args=args,
            rows=rows,
            generation_stats=generation_stats,
            scan_stats=scan_stats,
        )
        logger.info(
            "{} {} {} v={} a={} r={} Loewy={} cert_n={} cap={} n={} op={} A_source={} op_source={}",
            record["index"],
            record["case"].case,
            base["status"],
            record["case"].vertices,
            len(record["case"].arrows),
            len(record["case"].relations),
            base.get("actual_loewy_length"),
            record["string_module_count"],
            record["qpa_cap_used"],
            base.get("n_indec"),
            base.get("op_ok"),
            base.get("profile_source_A"),
            base.get("profile_source_op"),
        )

    write_payload(
        out,
        started_at=started_at,
        args=args,
        rows=rows,
        generation_stats=generation_stats,
        scan_stats=scan_stats,
    )
    write_markdown(
        result_out,
        payload_path=out,
        args=args,
        rows=rows,
        generation_stats=generation_stats,
        scan_stats=scan_stats,
    )
    write_profile_cache(profile_cache_path, profile_cache)
    logger.info("SUMMARY {}", summarize(rows, generation_stats, scan_stats))
    logger.info("WROTE {}", out)
    logger.info("WROTE {}", result_out)
    logger.info("WROTE {}", profile_cache_path)


def main() -> None:
    parser = argparse.ArgumentParser(description="Loewy-bounded OP census for monomial string algebras.")
    parser.add_argument("--min-vertices", type=int, default=1)
    parser.add_argument("--max-vertices", type=int, default=2)
    parser.add_argument("--min-arrows", type=int, default=0)
    parser.add_argument("--max-arrows", type=int, default=None)
    parser.add_argument("--allow-loops", action="store_true")
    parser.add_argument("--allow-disconnected", action="store_true")
    parser.add_argument("--max-parallel", type=int, default=2)
    parser.add_argument("--max-loewy", type=int, required=True)
    parser.add_argument("--qpa-cap", type=int, default=512)
    parser.add_argument("--qpa-margin", type=int, default=20)
    parser.add_argument("--timeout", type=parse_optional_timeout, default=None)
    parser.add_argument("--limit", type=int, default=None)
    parser.add_argument("--start", type=int, default=0)
    parser.add_argument("--max-generated-cases", type=int, default=None)
    parser.add_argument("--out", default=None)
    parser.add_argument("--result-out", default=None)
    parser.add_argument("--profile-cache", default=None)
    parser.add_argument("--resume", action="store_true")
    parser.add_argument("--log-level", default="INFO")
    parser.add_argument(
        "--horn-workers",
        type=parse_positive_int,
        default=parse_positive_int(os.environ.get("NONS_B_OP_HORN_WORKERS", "1")),
    )
    parser.add_argument("--profile-algo", default=os.environ.get("OP_PROFILE_ALGO", "delete-layer-par"))
    parser.add_argument(
        "--profile-threads",
        type=parse_positive_int,
        default=(
            parse_positive_int(os.environ["OP_PROFILE_THREADS"])
            if os.environ.get("OP_PROFILE_THREADS")
            else None
        ),
    )
    parser.add_argument(
        "--profile-log-every",
        type=parse_positive_int,
        default=(
            parse_positive_int(os.environ["OP_PROFILE_LOG_EVERY"])
            if os.environ.get("OP_PROFILE_LOG_EVERY")
            else None
        ),
    )
    parser.add_argument(
        "--profile-max-subspace-dim",
        type=parse_positive_int,
        default=(
            parse_positive_int(os.environ["NONS_B_OP_MAX_SUBSPACE_DIM"])
            if os.environ.get("NONS_B_OP_MAX_SUBSPACE_DIM")
            else None
        ),
        help="Optional hard guard for Horn/Rust subspace masks; omitted means no dimension cutoff.",
    )
    parser.add_argument("--profile-stats", action="store_true")
    parser.add_argument(
        "--skip-self-opposite",
        action="store_true",
        help="Record self-opposite algebras as verified by duality without computing their quotient profile.",
    )
    args = parser.parse_args()

    if args.max_loewy < 2:
        raise SystemExit("--max-loewy must be at least 2 for a bound quiver algebra census")

    logger.remove()
    logger.add(sys.stderr, level=args.log_level)
    if args.profile_cache is None:
        stamp_for_cache = datetime.now().strftime("%Y-%m-%d-%H%M%S")
        args.profile_cache = str(REPO_ROOT / "data" / f"profile_cache_loewy_string_{stamp_for_cache}.json")

    cases, generation_stats = generate_cases(
        min_vertices=args.min_vertices,
        max_vertices=args.max_vertices,
        min_arrows=args.min_arrows,
        max_arrows=args.max_arrows,
        allow_loops=args.allow_loops,
        max_parallel=args.max_parallel,
        max_loewy=args.max_loewy,
        connected_only=not args.allow_disconnected,
        max_cases=args.max_generated_cases,
    )
    cases = cases[args.start :]
    if args.limit is not None:
        cases = cases[: args.limit]

    stamp = datetime.now().strftime("%Y-%m-%d-%H%M%S")
    out = Path(args.out) if args.out else REPO_ROOT / "data" / f"systematic_loewy_string_op_census_{stamp}.json"
    result_out = (
        Path(args.result_out)
        if args.result_out
        else REPO_ROOT / "results" / f"systematic_loewy_string_op_census_{stamp}.md"
    )
    started_at = datetime.now().isoformat(timespec="seconds")
    run_census(
        args=args,
        cases=cases,
        generation_stats=generation_stats,
        out=out,
        result_out=result_out,
        started_at=started_at,
    )


if __name__ == "__main__":
    main()
