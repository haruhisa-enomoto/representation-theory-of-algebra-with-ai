#!/usr/bin/env python3
"""Fixed-cap hostile test of mesh principal-pivot/ladder reciprocity.

The immutable scope and resource limits are recorded in
``threads/op-invariance/notes/2026-07-16-230543-valid-mesh-falsification-cap-freeze.md``.
Run at repository root:

    uv run python experiments/op-invariance/capped_valid_mesh_falsification.py
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations
import hashlib
import json
from pathlib import Path
import random
import resource
import subprocess
import sys
import time


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib/python"))

from subcat.mesh_reciprocity import (  # noqa: E402
    complementary_basis_profile,
    determinant_bareiss,
    inverse_exact,
    knit_valued_translation_quiver,
    ladder_profile,
    numerical_closure_polynomials,
    unvalued_mesh_matrix,
    validate_valued_translation_quiver,
)


DATA = ROOT / "data/op-invariance/capped_valid_mesh_falsification.json"
RESULT = ROOT / "results/op-invariance/capped_valid_mesh_falsification.md"
COMMAND = (
    "uv run python experiments/op-invariance/"
    "capped_valid_mesh_falsification.py"
)
N = 6
SPECIMEN_CAP = 2_000_000
UNVALUED_SECONDS = 1_800
TOTAL_SECONDS = 2_000
RSS_CAP_KIB = 4 * 1024 * 1024
VALUED_SEED = 20260717
VALUED_TARGET = 2_000
VALUED_RAW_CAP = 300_000
VALUED_VERTEX_CAP = 11


class ReciprocityFailure(Exception):
    def __init__(self, sector, payload):
        super().__init__(f"reciprocity failure in {sector}")
        self.sector = sector
        self.payload = payload


def json_tau(tau):
    return {str(vertex): image for vertex, image in sorted(tau.items())}


def transpose(matrix):
    return [list(row) for row in zip(*matrix)]


def mask_transform(mask, pair_permutation):
    result = 0
    while mask:
        low = mask & -mask
        result |= 1 << pair_permutation[low.bit_length() - 1]
        mask ^= low
    return result


def all_partial_injections(n):
    for size in range(n + 1):
        for domain in combinations(range(n), size):
            for image in permutations(range(n), size):
                yield dict(zip(domain, image))


def tau_mask(tau, n):
    return sum(1 << (vertex * n + image) for vertex, image in tau.items())


def decode_tau(mask, n):
    result = {}
    while mask:
        low = mask & -mask
        position = low.bit_length() - 1
        result[position // n] = position % n
        mask ^= low
    return result


def decode_arrows(mask, n):
    arrows = []
    while mask:
        low = mask & -mask
        position = low.bit_length() - 1
        arrows.append((position // n, position % n))
        mask ^= low
    return arrows


def pair_permutations(n):
    return [
        [perm[source] * n + perm[target]
         for source in range(n) for target in range(n)]
        for perm in permutations(range(n))
    ]


def tau_classes(n, pair_perms):
    canonical = {}
    for tau in all_partial_injections(n):
        mask = tau_mask(tau, n)
        representative = min(mask_transform(mask, perm) for perm in pair_perms)
        canonical.setdefault(representative, decode_tau(representative, n))
    return [
        (mask, canonical[mask])
        for mask in sorted(
            canonical,
            key=lambda value: (-len(canonical[value]), value),
        )
    ]


def sigma_components(n, tau):
    parent = list(range(n * n))

    def find(value):
        while parent[value] != value:
            parent[value] = parent[parent[value]]
            value = parent[value]
        return value

    for target, translated in tau.items():
        for source in range(n):
            left = find(source * n + target)
            right = find(translated * n + source)
            if left != right:
                parent[left] = right
    components = {}
    for position in range(n * n):
        root = find(position)
        components[root] = components.get(root, 0) | (1 << position)
    return sorted(components.values())


def subset_transform(bits, component_permutation):
    result = 0
    while bits:
        low = bits & -bits
        result |= 1 << component_permutation[low.bit_length() - 1]
        bits ^= low
    return result


def resource_reason(start, total_start, processed):
    if processed >= SPECIMEN_CAP:
        return "specimen_cap"
    if time.perf_counter() - start >= UNVALUED_SECONDS:
        return "unvalued_wall_clock_cap"
    if time.perf_counter() - total_start >= TOTAL_SECONDS:
        return "total_wall_clock_cap"
    if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss >= RSS_CAP_KIB:
        return "rss_cap"
    return None


def check_unvalued_specimen(tau, arrow_mask, stats, stream_hash):
    arrows = decode_arrows(arrow_mask, N)
    tq = {"n": N, "arrows": arrows, "tau": tau}
    valid, reason = validate_valued_translation_quiver(tq)
    if not valid:
        raise AssertionError(f"enumerator violated translation incidence: {reason}")
    stream_hash.update(
        json.dumps([json_tau(tau), arrow_mask], separators=(",", ":")).encode()
    )
    stats["processed"] += 1
    matrix = unvalued_mesh_matrix(tq)
    determinant = determinant_bareiss(matrix)
    if abs(determinant) != 1:
        return
    stats["unimodular"] += 1
    hom = inverse_exact(matrix)
    if hom is None or any(entry.denominator != 1 for row in hom for entry in row):
        raise AssertionError("unimodular mesh failed integral inversion")
    q_profile, s_profile = numerical_closure_polynomials(hom)
    stats["reciprocity_checked"] += 1
    if q_profile != s_profile:
        stats["failures"] += 1
        raise ReciprocityFailure(
            "unvalued_n6",
            {
                "tq": {"n": N, "arrows": arrows, "tau": json_tau(tau)},
                "mesh_matrix": matrix,
                "determinant": determinant,
                "q_profile": q_profile,
                "s_profile": s_profile,
            },
        )


def nonempty_tau_stream(tau_mask_value, tau, pair_perms):
    components = sigma_components(N, tau)
    by_mask = {mask: index for index, mask in enumerate(components)}
    stabilizer = [
        perm
        for perm in pair_perms
        if mask_transform(tau_mask_value, perm) == tau_mask_value
    ]
    component_permutations = []
    for perm in stabilizer:
        component_permutations.append(
            [by_mask[mask_transform(mask, perm)] for mask in components]
        )
    count = 1 << len(components)
    visited = bytearray((count + 7) // 8)
    for bits in range(count):
        if visited[bits >> 3] >> (bits & 7) & 1:
            continue
        orbit = {
            subset_transform(bits, component_perm)
            for component_perm in component_permutations
        }
        for image in orbit:
            visited[image >> 3] |= 1 << (image & 7)
        representative = min(orbit)
        arrow_mask = 0
        cursor = representative
        while cursor:
            low = cursor & -cursor
            arrow_mask |= components[low.bit_length() - 1]
            cursor ^= low
        yield arrow_mask, len(components), len(stabilizer)


def empty_tau_stream():
    geng = subprocess.Popen(
        ["nauty-geng", "-q", str(N)], stdout=subprocess.PIPE
    )
    directg = subprocess.Popen(
        ["nauty-directg", "-q"], stdin=geng.stdout, stdout=subprocess.PIPE
    )
    geng.stdout.close()
    vcolg = subprocess.Popen(
        ["nauty-vcolg", "-T", "-q", "-m2"],
        stdin=directg.stdout,
        stdout=subprocess.PIPE,
        text=True,
    )
    directg.stdout.close()
    try:
        for line in vcolg.stdout:
            fields = list(map(int, line.split()))
            n, edge_count = fields[:2]
            if n != N:
                raise AssertionError(fields)
            colors = fields[2:2 + N]
            edge_data = fields[2 + N:]
            if len(edge_data) != 2 * edge_count:
                raise AssertionError(fields)
            mask = sum(1 << (vertex * N + vertex)
                       for vertex, color in enumerate(colors) if color)
            for position in range(0, len(edge_data), 2):
                source, target = edge_data[position:position + 2]
                mask |= 1 << (source * N + target)
            yield mask, N * N, None
    finally:
        for process in (vcolg, directg, geng):
            if process.poll() is None:
                process.terminate()
        for process in (vcolg, directg, geng):
            try:
                process.wait(timeout=2)
            except subprocess.TimeoutExpired:
                process.kill()


def run_unvalued(total_start, checkpoint):
    start = time.perf_counter()
    stats = Counter(processed=0, unimodular=0, reciprocity_checked=0, failures=0)
    stream_hash = hashlib.sha256()
    pair_perms = pair_permutations(N)
    classes = tau_classes(N, pair_perms)
    completed = []
    current = None
    stop_reason = None
    for class_index, (mask, tau) in enumerate(classes):
        class_start = stats["processed"]
        iterator = (
            empty_tau_stream()
            if not tau
            else nonempty_tau_stream(mask, tau, pair_perms)
        )
        current = {
            "class_index": class_index,
            "tau": json_tau(tau),
            "tau_domain_size": len(tau),
            "processed_prefix": 0,
            "complete": False,
        }
        for arrow_mask, component_count, stabilizer_size in iterator:
            check_unvalued_specimen(tau, arrow_mask, stats, stream_hash)
            current["processed_prefix"] = stats["processed"] - class_start
            current["sigma_components"] = component_count
            current["stabilizer_size"] = stabilizer_size
            if stats["processed"] % 5_000 == 0:
                stop_reason = resource_reason(
                    start, total_start, stats["processed"]
                )
                checkpoint(
                    {
                        "status": "running",
                        "stats": dict(stats),
                        "completed_classes": completed,
                        "current_class": current,
                        "stream_sha256": stream_hash.hexdigest(),
                    }
                )
                print(
                    f"n=6 processed={stats['processed']:,} "
                    f"unimodular={stats['unimodular']:,} "
                    f"classes={len(completed)} elapsed={time.perf_counter()-start:.1f}s",
                    flush=True,
                )
                if stop_reason:
                    break
        if stop_reason:
            break
        current["complete"] = True
        completed.append(current)
        current = None
    if stop_reason is None:
        stop_reason = "exhausted"
    return {
        "status": "complete" if stop_reason == "exhausted" else "capped",
        "stop_reason": stop_reason,
        "elapsed_seconds": round(time.perf_counter() - start, 2),
        "stats": dict(stats),
        "tau_classes_total": len(classes),
        "completed_classes": completed,
        "current_class": current,
        "stream_sha256": stream_hash.hexdigest(),
    }


def valued_signature(tq):
    return (
        tuple(tq["vertex_weights"]),
        tuple(sorted(tuple(row) for row in tq["valued_arrows"])),
        tuple(sorted(tq["tau"].items())),
    )


def run_valued():
    start = time.perf_counter()
    rng = random.Random(VALUED_SEED)
    specimens = {}
    trials = 0
    while len(specimens) < VALUED_TARGET and trials < VALUED_RAW_CAP:
        trials += 1
        tq = knit_valued_translation_quiver(
            rng, rng.randint(6, VALUED_VERTEX_CAP)
        )
        if not any(
            (d, dprime) != (1, 1)
            for _source, _target, d, dprime in tq["valued_arrows"]
        ):
            continue
        specimens.setdefault(valued_signature(tq), tq)
    comparisons = []
    failures = []
    nonterminating = []
    profile_hash = hashlib.sha256()
    by_size = Counter()
    for signature in sorted(specimens)[:VALUED_TARGET]:
        tq = specimens[signature]
        valid, reason = validate_valued_translation_quiver(tq)
        if not valid:
            raise AssertionError(reason)
        forward, forward_nonterm = ladder_profile(tq)
        backward, backward_nonterm = ladder_profile(tq, reverse=True)
        record = {
            "tq": tq,
            "forward_profile": forward,
            "reverse_profile": backward,
            "nontermination": [forward_nonterm, backward_nonterm],
        }
        profile_hash.update(
            json.dumps(record, sort_keys=True, separators=(",", ":")).encode()
        )
        by_size[tq["n"]] += 1
        if forward_nonterm or backward_nonterm:
            nonterminating.append(record)
        elif forward != backward:
            failures.append(record)
        comparisons.append(record)
    return {
        "seed": VALUED_SEED,
        "raw_trials": trials,
        "target": VALUED_TARGET,
        "sample_size": len(comparisons),
        "by_n": dict(sorted(by_size.items())),
        "asymmetries": failures,
        "nonterminating": nonterminating,
        "profile_sha256": profile_hash.hexdigest(),
        "specimens": comparisons,
        "elapsed_seconds": round(time.perf_counter() - start, 2),
    }


def periodic_repetition_quiver(rank, period):
    vertices = [
        (position, arm)
        for position in range(period)
        for arm in range(rank)
    ]
    index = {vertex: number for number, vertex in enumerate(vertices)}
    arrows = []
    for position in range(period):
        for arm in range(rank - 1):
            arrows.append((index[position, arm], index[position, arm + 1]))
            arrows.append(
                (index[position, arm + 1], index[(position + 1) % period, arm])
            )
    tau = {
        index[position, arm]: index[(position - 1) % period, arm]
        for position in range(period)
        for arm in range(rank)
    }
    return {"n": len(vertices), "arrows": arrows, "tau": tau}


def run_periodic():
    start = time.perf_counter()
    rows = []
    for rank in (2, 3, 4):
        for period in range(1, 7):
            if rank * period > 12:
                continue
            tq = periodic_repetition_quiver(rank, period)
            valid, reason = validate_valued_translation_quiver(tq)
            if not valid:
                raise AssertionError(reason)
            matrix = unvalued_mesh_matrix(tq)
            determinant = determinant_bareiss(matrix)
            row = {
                "family": f"ZA{rank}/<tau^{period}>",
                "rank": rank,
                "period": period,
                "n": tq["n"],
                "determinant": determinant,
            }
            if determinant == 0:
                row["status"] = "singular_full_mesh_skipped"
            else:
                q_profile, q_singular = complementary_basis_profile(matrix)
                s_profile, s_singular = complementary_basis_profile(
                    transpose(matrix)
                )
                row.update(
                    {
                        "status": "checked",
                        "q_profile": q_profile,
                        "s_profile": s_profile,
                        "singular_complementary_bases": [
                            q_singular, s_singular
                        ],
                        "reciprocal": q_profile == s_profile,
                    }
                )
            rows.append(row)
    return {
        "family": "Z A_m / <tau^r>",
        "parameter_range": "m in {2,3,4}, 1<=r<=6, mr<=12",
        "rows": rows,
        "elapsed_seconds": round(time.perf_counter() - start, 2),
    }


def render(document):
    valued = document["valued"]
    periodic = document["periodic"]
    unvalued = document["unvalued"]
    lines = [
        "# Capped hostile valid-mesh falsification",
        "",
        f"Date: {document['date']}",
        f"Command: `{COMMAND}`",
        "",
        "Conventions: right-module mesh columns; unvalued reciprocity is the exact numerical Q/S Hom-matrix criterion on every unimodular `K`; valued reciprocity is deleted-ladder profile versus formal valued reversal; periodic stress uses direct inverse-positive complementary bases for `K` and `K^T`.",
        "",
        "## Outcome",
        "",
        f"Unvalued `n=6`: status `{unvalued['status']}`, stop `{unvalued['stop_reason']}`; processed {unvalued['stats']['processed']:,} canonical valid translation quivers, including {unvalued['stats']['unimodular']:,} unimodular reciprocity checks, with {unvalued['stats']['failures']} failures. Completed translation classes: {len(unvalued['completed_classes'])}/{unvalued['tau_classes_total']}.",
        "",
        f"Valued fixed sample: {valued['sample_size']:,} distinct genuinely valued specimens from {valued['raw_trials']:,} fixed-seed trials; {len(valued['asymmetries'])} terminating asymmetries and {len(valued['nonterminating'])} specimens with nontermination on at least one shore.",
        "",
        f"Periodic family: {sum(row.get('status') == 'checked' for row in periodic['rows'])} invertible full meshes checked, {sum(row.get('status') == 'singular_full_mesh_skipped' for row in periodic['rows'])} singular full meshes skipped, and {sum(row.get('status') == 'checked' and not row['reciprocal'] for row in periodic['rows'])} transpose-profile mismatches.",
        "",
        "A clean cap is falsification evidence only. It is not an exhaustive six-vertex theorem and does not prove OP or valid-mesh reciprocity.",
        "",
        "## Frozen caps",
        "",
        f"- unvalued: {SPECIMEN_CAP:,} specimens, {UNVALUED_SECONDS}s, {RSS_CAP_KIB // 1024 // 1024} GiB RSS",
        f"- valued: seed {VALUED_SEED}, target {VALUED_TARGET:,}, raw cap {VALUED_RAW_CAP:,}, vertex cap {VALUED_VERTEX_CAP}",
        "- periodic: `Z A_m/<tau^r>`, `m in {2,3,4}`, `1<=r<=6`, `mr<=12`",
        f"- whole experiment: {TOTAL_SECONDS}s",
        "",
        "## Exact unvalued prefix",
        "",
        f"Stream SHA-256: `{unvalued['stream_sha256']}`",
        "",
    ]
    if unvalued["current_class"]:
        lines.append(
            "Terminal class prefix: `"
            + json.dumps(unvalued["current_class"], sort_keys=True)
            + "`."
        )
    else:
        lines.append("No partial terminal class; every entered class completed.")
    lines.extend(["", "## Periodic rows", "", "| family | n | det K | status | reciprocal | singular complementary bases |", "|---|---:|---:|---|---|---|"])
    for row in periodic["rows"]:
        lines.append(
            f"| `{row['family']}` | {row['n']} | {row['determinant']} | {row['status']} | {row.get('reciprocal', 'n/a')} | {row.get('singular_complementary_bases', 'n/a')} |"
        )
    return "\n".join(lines) + "\n"


def main():
    total_start = time.perf_counter()
    document = {
        "schema": "op_capped_valid_mesh_falsification_v1",
        "command": COMMAND,
        "date": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "cap_note": "2026-07-16-230543-valid-mesh-falsification-cap-freeze.md",
        "failure": None,
    }

    def checkpoint(unvalued):
        snapshot = {**document, "unvalued": unvalued}
        DATA.parent.mkdir(parents=True, exist_ok=True)
        DATA.write_text(json.dumps(snapshot, indent=2, sort_keys=True) + "\n")

    try:
        document["valued"] = run_valued()
        print(
            f"valued sample={document['valued']['sample_size']} "
            f"asymmetries={len(document['valued']['asymmetries'])}",
            flush=True,
        )
        document["periodic"] = run_periodic()
        print("periodic family complete", flush=True)
        document["unvalued"] = run_unvalued(total_start, checkpoint)
    except ReciprocityFailure as failure:
        document["failure"] = {
            "sector": failure.sector,
            "payload": failure.payload,
        }
        if "unvalued" not in document:
            document["unvalued"] = {
                "status": "stopped_on_failure",
                "stop_reason": "counterexample",
                "stats": {"processed": 0, "unimodular": 0,
                          "reciprocity_checked": 0, "failures": 1},
                "completed_classes": [], "tau_classes_total": 0,
                "current_class": None, "stream_sha256": "",
            }
    document["elapsed_seconds"] = round(time.perf_counter() - total_start, 2)
    DATA.write_text(json.dumps(document, indent=2, sort_keys=True) + "\n")
    RESULT.parent.mkdir(parents=True, exist_ok=True)
    RESULT.write_text(render(document))
    print(
        f"done status={document['unvalued']['status']} "
        f"processed={document['unvalued']['stats']['processed']:,} "
        f"elapsed={document['elapsed_seconds']:.1f}s",
        flush=True,
    )
    return int(document["failure"] is not None)


if __name__ == "__main__":
    raise SystemExit(main())
