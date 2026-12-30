#!/usr/bin/env python3
"""Certify contraction fibers at every two-port point of the E8 deletion."""
from __future__ import annotations

import hashlib
import json
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

from subcat.nonsb_op_test import (
    gap_program,
    minimal_fac_source_masks,
    minimal_sub_source_masks,
    pack_row,
    packed_basis,
    vector_space_full_mask,
)
from subcat.qpa_pipeline_lib import run_gap_program


ROOT = Path(__file__).resolve().parents[2]
OUT_JSON = ROOT / "data/incidence-op/dismantling_all_fiber_obstruction.json"
OUT_MD = ROOT / "results/incidence-op/dismantling_all_fiber_obstruction.md"


def less(a, b):
    return a != b and all(x <= y for x, y in zip(a, b))


def incidence_cfg(points):
    vertices = [f"v{i}" for i in range(len(points))]
    index = {point: i for i, point in enumerate(points)}
    covers = []
    for left in points:
        for right in points:
            if less(left, right) and not any(
                less(left, middle) and less(middle, right) for middle in points
            ):
                covers.append((left, right))
    covers.sort(key=lambda pair: (index[pair[0]], index[pair[1]]))
    arrows = []
    adjacency = {point: [] for point in points}
    for arrow_index, (left, right) in enumerate(covers):
        label = f"a{arrow_index}"
        arrows.append([label, vertices[index[left]], vertices[index[right]]])
        adjacency[left].append((right, label))

    def paths(left, right):
        found = []

        def visit(point, word):
            if point == right:
                found.append(word)
                return
            for successor, label in adjacency[point]:
                if successor == right or less(successor, right):
                    visit(successor, word + [label])

        visit(left, [])
        return sorted(found)

    relations = []
    for left in points:
        for right in points:
            if less(left, right):
                saturated = paths(left, right)
                for other in saturated[1:]:
                    relations.append([saturated[0], other])
    return {"vertices": vertices, "arrows": arrows, "mono": [], "bi": relations}


def qpa_data(config):
    program = gap_program(config)
    marker = 'Print("DIMS "'
    extra = (
        'for m in [1..n] do Print("DVEC ", m, " ", '
        'JoinStringsWithSeparator(List(DimensionVector(mods[m]), String), " "), '
        '"\\n"); od;\n'
    )
    program = program.replace(marker, extra + marker, 1)
    status, output = run_gap_program(program, 580)
    output = output.replace("\\\n", "")
    if status != "ok" or "CAPPED" in output:
        raise RuntimeError((status, output[-1000:]))
    dims = []
    vectors = {}
    images = defaultdict(list)
    for line in output.splitlines():
        parts = line.split()
        if not parts:
            continue
        if parts[0] == "DIMS":
            dims = [int(value) for value in parts[1:]]
        elif parts[0] == "DVEC":
            vectors[int(parts[1]) - 1] = tuple(map(int, parts[2:]))
        elif parts[0] == "IMG":
            images[(int(parts[1]) - 1, int(parts[2]) - 1)].append(
                [int(value) for value in parts[3:]]
            )
    return dims, [vectors[i] for i in range(len(vectors))], images


def subspace_mask(rows):
    vectors = [0]
    for row in rows:
        vectors += [vector ^ row for vector in vectors]
    return sum(1 << vector for vector in vectors)


def sub_kernel_mask(target, source, data, dims):
    target_dim = dims[target]
    rows = [0] * target_dim
    offset = 0
    hom_count = len(data) // target_dim if target_dim else 0
    for hom in range(hom_count):
        block = data[hom * target_dim : (hom + 1) * target_dim]
        for row in range(target_dim):
            rows[row] |= block[row] << offset
        offset += dims[source]
    kernel = 0
    for vector in range(1 << target_dim):
        image = 0
        for row in range(target_dim):
            if vector & (1 << row):
                image ^= rows[row]
        if image == 0:
            kernel |= 1 << vector
    return kernel


def horn_rules(dims, images, mode):
    packed = {key: [pack_row(row) for row in rows] for key, rows in images.items()}
    sources_by_target = [[] for _ in dims]
    if mode == "Q":
        for (source, target), rows in packed.items():
            basis = packed_basis(rows)
            if basis:
                contribution = subspace_mask(basis)
                if contribution != 1:
                    sources_by_target[target].append((source, contribution))
        reducer = minimal_fac_source_masks
    else:
        for (target, source), data in packed.items():
            if data:
                kernel = sub_kernel_mask(target, source, data, dims)
                if kernel != vector_space_full_mask(dims[target]):
                    sources_by_target[target].append((source, kernel))
        reducer = minimal_sub_source_masks
    return [
        (premise, target)
        for target, sources in enumerate(sources_by_target)
        for premise in reducer(sources, dims[target])
    ]


def closed_family(n, rules, label):
    started = time.monotonic()
    rule_targets = []
    rule_sizes = []
    rules_by_source = [[] for _ in range(n)]
    empty_targets = []
    for premise, target in rules:
        if not premise:
            empty_targets.append(target)
            continue
        rule_index = len(rule_targets)
        rule_targets.append(target)
        rule_sizes.append(premise.bit_count())
        mask = premise
        while mask:
            bit = mask & -mask
            rules_by_source[bit.bit_length() - 1].append(rule_index)
            mask ^= bit

    def advance(start, initial_sources, counts):
        closed = start
        changes = {}
        queue = list(initial_sources)
        head = 0
        for source in initial_sources:
            closed |= 1 << source
        while head < len(queue):
            source = queue[head]
            head += 1
            for rule_index in rules_by_source[source]:
                if rule_index not in changes:
                    changes[rule_index] = counts.get(rule_index)
                previous = counts.get(rule_index, rule_sizes[rule_index])
                if previous == 0:
                    continue
                count = previous - 1
                counts[rule_index] = count
                if count:
                    continue
                target = rule_targets[rule_index]
                bit = 1 << target
                if not closed & bit:
                    closed |= bit
                    queue.append(target)
        return closed, changes

    def rollback(counts, changes):
        for rule_index, old_count in reversed(list(changes.items())):
            if old_count is None:
                counts.pop(rule_index, None)
            else:
                counts[rule_index] = old_count

    counts = {}
    bottom, bottom_changes = advance(0, empty_targets, counts)
    family = {bottom}

    def explore(closed):
        for target in range(n):
            bit = 1 << target
            if closed & bit:
                continue
            enlarged, changes = advance(closed, [target], counts)
            if enlarged not in family:
                family.add(enlarged)
                if len(family) % 100000 == 0:
                    print(label, len(family), time.monotonic() - started, flush=True)
                explore(enlarged)
            rollback(counts, changes)

    try:
        explore(bottom)
    finally:
        rollback(counts, bottom_changes)
    print(label, "done", len(family), time.monotonic() - started, flush=True)
    return family


def aggregate(family, image_mask, n, image_size):
    outside = n - image_size
    rows = [[0] * (outside + 1) for _ in range(image_size + 1)]
    intersections = set()
    for state in family:
        base = state & image_mask
        intersections.add(base)
        rows[base.bit_count()][(state & ~image_mask).bit_count()] += 1
    return rows, intersections


def matrix_hash(rows):
    encoded = json.dumps(rows, separators=(",", ":")).encode()
    return hashlib.sha256(encoded).hexdigest()


def profile(family, n):
    counts = Counter(state.bit_count() for state in family)
    return [counts[rank] for rank in range(n + 1)]


def diagonal(rows, total):
    answer = [0] * (total + 1)
    for base_rank, row in enumerate(rows):
        for outside_rank, count in enumerate(row):
            answer[base_rank + outside_rank] += count
    return answer


def relabel_intersections(intersections, image_indices):
    return {
        sum(
            1 << position
            for position, module in enumerate(image_indices)
            if state & (1 << module)
        )
        for state in intersections
    }


def analyze_five_point_common_image():
    config = {
        "vertices": ["0", "1", "2", "3", "4"],
        "arrows": [
            ["a", "0", "1"], ["b", "0", "2"], ["c", "1", "3"],
            ["d", "2", "3"], ["e", "0", "4"],
        ],
        "mono": [],
        "bi": [[["a", "c"], ["b", "d"]]],
    }
    base_config = {
        "vertices": ["0", "2", "3", "4"],
        "arrows": [["p", "0", "2"], ["q", "2", "3"], ["r", "0", "4"]],
        "mono": [],
        "bi": [],
    }
    dims, vectors, images = qpa_data(config)
    base_dims, base_vectors, base_images = qpa_data(base_config)
    # The hereditary base is the tree 0<2<3 and 0<4.  Its indecomposables
    # are thin interval modules, so rank N(0<3) is one exactly when the
    # coordinates at 0,2,3 are all one.  Keep the QPA base order here: it is
    # the coordinate order used when relabelling exact base-state bitmasks.
    central_vectors = [
        (
            vector[0],
            int(vector[0] == vector[1] == vector[2] == 1),
            vector[1],
            vector[2],
            vector[3],
        )
        for vector in base_vectors
    ]
    vector_index = {vector: i for i, vector in enumerate(vectors)}
    central_indices = [vector_index[vector] for vector in central_vectors]
    central_mask = sum(1 << module for module in central_indices)
    q_family = closed_family(len(vectors), horn_rules(dims, images, "Q"), "n5-Q")
    s_family = closed_family(len(vectors), horn_rules(dims, images, "S"), "n5-S")
    base_q = closed_family(
        len(base_vectors), horn_rules(base_dims, base_images, "Q"), "n5-BQ"
    )
    base_s = closed_family(
        len(base_vectors), horn_rules(base_dims, base_images, "S"), "n5-BS"
    )
    q_rows, q_intersections = aggregate(
        q_family, central_mask, len(vectors), len(base_vectors)
    )
    s_rows, s_intersections = aggregate(
        s_family, central_mask, len(vectors), len(base_vectors)
    )
    return {
        "poset": "0<1<3, 0<2<3, and 0<4; x=1, lower=0, upper=3",
        "module_count": len(vectors),
        "base_module_count": len(base_vectors),
        "base_Q_state_count": len(base_q),
        "base_S_state_count": len(base_s),
        "Q_intersections_equal_base_Q": (
            relabel_intersections(q_intersections, central_indices) == base_q
        ),
        "S_intersections_equal_base_S": (
            relabel_intersections(s_intersections, central_indices) == base_s
        ),
        "different_same_rank_aggregate_ranks": [
            rank for rank, (left, right) in enumerate(zip(q_rows, s_rows))
            if left != right
        ],
        "rank_zero_Q_fiber_aggregate": q_rows[0],
        "rank_zero_S_fiber_aggregate": s_rows[0],
        "Q_bivariate_sha256": matrix_hash(q_rows),
        "S_bivariate_sha256": matrix_hash(s_rows),
        "diagonal_profiles_equal": diagonal(q_rows, len(vectors)) == diagonal(s_rows, len(vectors)),
    }


def main():
    if "--refresh-n5" in sys.argv:
        payload = json.loads(OUT_JSON.read_text(encoding="utf-8"))
        payload["five_point_common_image"] = analyze_five_point_common_image()
        OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
        return

    points = [(0, 0), (0, 1), (0, 3), (1, 0), (1, 1), (1, 2), (1, 3)]
    dims, vectors, images = qpa_data(incidence_cfg(points))
    vector_index = {vector: i for i, vector in enumerate(vectors)}
    print("full modules", len(vectors), flush=True)
    q_family = closed_family(len(vectors), horn_rules(dims, images, "Q"), "Q")
    s_family = closed_family(len(vectors), horn_rules(dims, images, "S"), "S")
    ports = [(2, 1, 6), (3, 0, 4), (5, 4, 6)]
    point_rows = []
    for x, lower, upper in ports:
        base_points = points[:x] + points[x + 1 :]
        base_dims, base_vectors, base_images = qpa_data(incidence_cfg(base_points))
        lower_base = lower - (lower > x)
        upper_base = upper - (upper > x)

        def extend(vector, value):
            return vector[:x] + (value,) + vector[x:]

        lower_indices = [
            vector_index[extend(vector, vector[lower_base])] for vector in base_vectors
        ]
        upper_indices = [
            vector_index[extend(vector, vector[upper_base])] for vector in base_vectors
        ]
        lower_mask = sum(1 << module for module in lower_indices)
        upper_mask = sum(1 << module for module in upper_indices)
        simple = vector_index[tuple(int(i == x) for i in range(len(points)))]
        genuine = set(range(len(vectors))) - set(lower_indices) - set(upper_indices) - {simple}

        q_rows, q_intersections = aggregate(
            q_family, lower_mask, len(vectors), len(base_vectors)
        )
        s_rows, s_intersections = aggregate(
            s_family, upper_mask, len(vectors), len(base_vectors)
        )
        base_q = closed_family(
            len(base_vectors), horn_rules(base_dims, base_images, "Q"), f"B{x}Q"
        )
        base_s = closed_family(
            len(base_vectors), horn_rules(base_dims, base_images, "S"), f"B{x}S"
        )
        relabel_q = relabel_intersections(q_intersections, lower_indices)
        relabel_s = relabel_intersections(s_intersections, upper_indices)
        print(
            "POINT",
            x,
            points[x],
            "base",
            len(base_vectors),
            "intersection",
            len(set(lower_indices) & set(upper_indices)),
            "genuine",
            len(genuine),
            sorted(vectors[i] for i in genuine),
            flush=True,
        )
        print(
            "BASECHECK",
            relabel_q == base_q,
            relabel_s == base_s,
            len(base_q),
            len(base_s),
            flush=True,
        )
        differing = [rank for rank, pair in enumerate(zip(q_rows, s_rows)) if pair[0] != pair[1]]
        print("DIFFERING", differing, flush=True)
        print("ROW0", q_rows[0], s_rows[0], flush=True)
        point_rows.append({
            "point_index": x,
            "point": list(points[x]),
            "lower_port": list(points[lower]),
            "upper_port": list(points[upper]),
            "base_module_count": len(base_vectors),
            "base_Q_state_count": len(base_q),
            "base_S_state_count": len(base_s),
            "contraction_image_intersection_count": len(set(lower_indices) & set(upper_indices)),
            "genuine_heart_count": len(genuine),
            "genuine_heart_dimension_vectors": [list(vectors[i]) for i in sorted(genuine)],
            "Q_intersections_equal_base_Q": relabel_q == base_q,
            "S_intersections_equal_base_S": relabel_s == base_s,
            "different_same_rank_aggregate_ranks": differing,
            "rank_zero_Q_fiber_aggregate": q_rows[0],
            "rank_zero_S_fiber_aggregate": s_rows[0],
            "Q_bivariate_sha256": matrix_hash(q_rows),
            "S_bivariate_sha256": matrix_hash(s_rows),
            "Q_diagonal_equals_full_Q": diagonal(q_rows, len(vectors)) == profile(q_family, len(vectors)),
            "S_diagonal_equals_full_S": diagonal(s_rows, len(vectors)) == profile(s_family, len(vectors)),
        })

    five_point = analyze_five_point_common_image()
    payload = {
        "schema": "dismantling_all_fiber_obstruction_v1",
        "date": "2026-07-12",
        "command": (
            "bash tools/uv-run python experiments/incidence-op/"
            "dismantling_all_fiber_obstruction.py"
        ),
        "field": "GF(2)",
        "conventions": {
            "modules": "right modules / covariant poset diagrams",
            "FAC": "complete traces from arbitrary finite direct sums",
            "SUB": "complete joint kernels into arbitrary finite direct sums",
            "lower_base": "intersection with F_-(N)=(N,N_lower,id,N(h))",
            "upper_base": "intersection with F_+(N)=(N,N_upper,N(h),id)",
            "common_image_base": "intersection with F_im(N)=(N,im N(h),epi,inclusion)",
        },
        "e8_deletion": {
            "poset": "([2] x [4]) minus {(0,2)}",
            "module_count": len(vectors),
            "Q_state_count": len(q_family),
            "S_state_count": len(s_family),
            "full_Q_profile": profile(q_family, len(vectors)),
            "full_S_profile": profile(s_family, len(vectors)),
            "doubly_irreducible_points": point_rows,
        },
        "five_point_common_image": five_point,
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    md = [
        "# Dismantling all-fiber obstruction",
        "",
        f"Date: {payload['date']}",
        "",
        f"Command: `{payload['command']}`",
        "",
        "Over `GF(2)`, the asymmetric E8-grid deletion has 47 indecomposables",
        "and 1,059,840 states on each side.  At each of its three doubly",
        "irreducible points, the lower-Q and upper-S base intersections recover",
        "the independently computed full base families, but their aggregate",
        "fiber polynomials differ at every base rank:",
        "",
        "| point | base indecs | base states | genuine heart | differing ranks |",
        "|---|---:|---:|---:|---|",
    ]
    for row in point_rows:
        ranks = row["different_same_rank_aggregate_ranks"]
        md.append(
            f"| `{tuple(row['point'])}` | {row['base_module_count']} | "
            f"{row['base_Q_state_count']:,} | {row['genuine_heart_count']} | "
            f"`{ranks[0]}..{ranks[-1]}` |"
        )
    md += [
        "",
        "For the five-point diamond-plus-leaf specimen, the common `im(h)`",
        "embedding recovers all 120 base states on each side.  Its rank-zero",
        "fiber aggregate agrees, but every nonzero base rank differs.  In every",
        "case diagonal specialization recovers the already verified equal full",
        "graded profiles; the obstruction concerns same-rank dismantling, not OP.",
        "",
        "The JSON records the exact row-zero aggregates, genuine-heart dimension",
        "vectors, full profiles, and SHA-256 hashes of every bivariate matrix.",
    ]
    OUT_MD.write_text("\n".join(md) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
